#!/usr/bin/env python3
"""Local browser dashboard for the Claude Certified Architect learning plan."""

import json
import mimetypes
import sys
import tempfile
from datetime import datetime, timedelta, timezone
from http import HTTPStatus
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlparse

from curriculum import curriculum_payload
from progress_tracker import ProgressTracker
from score_mock_exam import MockExamScorer


REPO_ROOT = Path(__file__).resolve().parent.parent
DASHBOARD_ROOT = REPO_ROOT / "dashboard"
STUDY_PLAN = "Claude Certified Architect – Foundations 9-Hour Study Plan.md"
OFFICIAL_GUIDE_PATH = (
    Path.home()
    / "Downloads"
    / "Claude_Certified_Architect_-_Foundations_Exam_Guide_(v1.2).pdf"
)
CONTENT_ROOTS = ("domains", "exercises", "projects", "README.md", "QUICKSTART.md", "READINESS.md", STUDY_PLAN)
PROGRESS_FILE = REPO_ROOT / ".study-progress.json"
PRACTICE_SETS = [
    {"name": "objective-starter-5q", "label": "Five-Domain Starter", "questions": 5, "minutes": 10, "description": "One baseline question for each domain."},
    {"name": "official-sample-concepts-12q", "label": "Official Sample Concepts", "questions": 12, "minutes": 25, "description": "Original drills for the twelve concepts demonstrated by the guide's sample questions."},
    {"name": "objective-review-30q", "label": "Objective Review", "questions": 30, "minutes": 60, "description": "One question for every v1.2 task statement."},
    {"name": "mock-2-60q", "label": "Full Timed Mock", "questions": 60, "minutes": 120, "description": "Two original questions for every objective, in exam time."},
]


def safe_path(relative_path: str) -> Path | None:
    """Resolve a dashboard content path without allowing traversal outside the repo."""
    candidate = (REPO_ROOT / relative_path).resolve()
    if candidate == REPO_ROOT or REPO_ROOT in candidate.parents:
        return candidate
    return None


def study_documents() -> list[dict]:
    documents = [{
        "path": STUDY_PLAN,
        "title": "Dated 9-Hour Study Plan",
        "group": "Plan",
    }]
    for directory in ("domains", "exercises", "projects"):
        root = REPO_ROOT / directory
        if not root.exists():
            continue
        for path in sorted(root.rglob("*.md")):
            relative_path = path.relative_to(REPO_ROOT).as_posix()
            title_source = path.parent.name if path.name == "README.md" else path.stem
            title = title_source.replace("-", " ").replace("_", " ").title()
            documents.append({
                "path": relative_path,
                "title": title,
                "group": directory.title(),
            })
    return documents


def overview() -> dict:
    tracker = ProgressTracker(str(REPO_ROOT))
    domain_progress = [tracker.calculate_domain_progress(domain) for domain in tracker.domains]
    projects = tracker.get_projects_status()
    return {
        "readiness": tracker.calculate_overall_readiness(),
        "repository": tracker.get_repository_stats(),
        "domains": domain_progress,
        "projects": projects,
        "mock_results": tracker.get_mock_exam_results(),
        "documents": study_documents(),
        "study_plan": STUDY_PLAN,
        "official_guide": f"/official-guide.pdf",
        "curriculum": curriculum_payload(load_learning_progress()),
        "practice_sets": PRACTICE_SETS,
    }


def load_learning_progress() -> dict:
    if not PROGRESS_FILE.exists():
        return {"completed_objectives": []}
    try:
        data = json.loads(PROGRESS_FILE.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return {"completed_objectives": []}
    if not isinstance(data, dict) or not isinstance(data.get("completed_objectives"), list):
        return {"completed_objectives": []}
    return data


class DashboardHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(DASHBOARD_ROOT), **kwargs)

    def log_message(self, format, *args):
        print(f"[{self.log_date_time_string()}] {format % args}")

    def send_json(self, payload: dict | list, status: int = HTTPStatus.OK):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        request = urlparse(self.path)
        query = parse_qs(request.query)

        if request.path == "/api/overview":
            self.send_json(overview())
            return

        if request.path == "/api/document":
            relative_path = unquote(query.get("path", [""])[0])
            allowed = relative_path in CONTENT_ROOTS or any(
                relative_path.startswith(f"{root}/") for root in CONTENT_ROOTS if "/" not in root
            )
            path = safe_path(relative_path)
            if not allowed or not path or not path.is_file() or path.suffix != ".md":
                self.send_json({"error": "Document not found"}, HTTPStatus.NOT_FOUND)
                return
            self.send_json({"path": relative_path, "content": path.read_text(encoding="utf-8")})
            return

        if request.path == "/api/mock-exam":
            exam_name = query.get("exam", ["objective-starter-5q"])[0]
            if exam_name == "due-review":
                self.send_json(build_due_review())
                return
            exam_file = safe_path(f"mock-exams/{exam_name}/questions.json")
            if not exam_file or not exam_file.is_file():
                self.send_json({"error": "Mock exam not found"}, HTTPStatus.NOT_FOUND)
                return
            data = json.loads(exam_file.read_text(encoding="utf-8"))
            data["questions"] = [public_question(question) for question in data.get("questions", [])]
            self.send_json(data)
            return

        if request.path == "/api/curriculum":
            self.send_json(curriculum_payload(load_learning_progress()))
            return

        if request.path == "/official-guide.pdf":
            guide = OFFICIAL_GUIDE_PATH
            if not guide.is_file():
                self.send_json(
                    {"error": "Version 1.2 guide was not found in the Downloads folder"},
                    HTTPStatus.NOT_FOUND,
                )
                return
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", "application/pdf")
            self.send_header("Content-Length", str(guide.stat().st_size))
            self.send_header("Content-Disposition", 'inline; filename="official-exam-guide.pdf"')
            self.end_headers()
            with guide.open("rb") as stream:
                self.copyfile(stream, self.wfile)
            return

        super().do_GET()

    def do_POST(self):
        request = urlparse(self.path)
        if request.path == "/api/curriculum/complete":
            try:
                content_length = int(self.headers.get("Content-Length", "0"))
                payload = json.loads(self.rfile.read(content_length))
                objective_id = str(payload.get("objective_id", ""))
                known_ids = {entry["id"] for entry in curriculum_payload({"completed_objectives": []})["objectives"]}
                if objective_id not in known_ids:
                    raise ValueError("Unknown objective")
                progress = load_learning_progress()
                completed = set(progress.get("completed_objectives", []))
                if payload.get("complete", True):
                    completed.add(objective_id)
                else:
                    completed.discard(objective_id)
                progress["completed_objectives"] = sorted(completed)
                PROGRESS_FILE.write_text(json.dumps(progress, indent=2) + "\n", encoding="utf-8")
                self.send_json(curriculum_payload(progress))
            except (ValueError, TypeError, json.JSONDecodeError) as error:
                self.send_json({"error": str(error)}, HTTPStatus.BAD_REQUEST)
            return

        if request.path != "/api/mock-exam/submit":
            self.send_json({"error": "Endpoint not found"}, HTTPStatus.NOT_FOUND)
            return

        try:
            content_length = int(self.headers.get("Content-Length", "0"))
            payload = json.loads(self.rfile.read(content_length))
            exam_name = payload.get("exam_name", "objective-starter-5q")
            answers = payload.get("answers", {})
            elapsed_seconds = max(0, int(payload.get("elapsed_seconds", 0)))
            scorer = MockExamScorer()
            if exam_name == "due-review":
                selected_numbers = {str(number) for number in payload.get("question_numbers", [])}
                source_key = json.loads(
                    (REPO_ROOT / "mock-exams" / "objective-review-30q" / "answer_key.json").read_text(encoding="utf-8")
                )
                selected_key = [entry for entry in source_key if str(entry["question_number"]) in selected_numbers]
                with tempfile.TemporaryDirectory() as temp_dir:
                    answer_file = Path(temp_dir) / "answers.json"
                    key_file = Path(temp_dir) / "key.json"
                    answer_file.write_text(json.dumps(answers), encoding="utf-8")
                    key_file.write_text(json.dumps(selected_key), encoding="utf-8")
                    results = scorer.score_exam(str(answer_file), str(key_file))
                results_file = None
            else:
                answer_file = safe_path(f"mock-exams/{exam_name}/my_answers.json")
                key_file = safe_path(f"mock-exams/{exam_name}/answer_key.json")
                if not answer_file or not key_file or not key_file.is_file():
                    raise FileNotFoundError("Mock exam answer key not found")
                answer_file.write_text(json.dumps(answers, indent=2) + "\n", encoding="utf-8")
                results = scorer.score_exam(str(answer_file), str(key_file))
                results_file = answer_file.parent / "results.json"
            results["time_minutes"] = round(elapsed_seconds / 60, 1)
            results["exam_name"] = exam_name
            if results_file:
                results_file.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
            update_review_schedule(results.get("missed_objectives", []), list(results.get("by_objective", {})))
            self.send_json(results)
        except (ValueError, TypeError, json.JSONDecodeError, FileNotFoundError) as error:
            self.send_json({"error": str(error)}, HTTPStatus.BAD_REQUEST)


def public_question(question):
    return {key: value for key, value in question.items() if key not in {"correct_answer", "explanation"}}


def build_due_review():
    progress = load_learning_progress()
    schedule = progress.get("review_schedule", {})
    now = datetime.now(timezone.utc)
    due = []
    for objective, record in schedule.items():
        try:
            due_at = datetime.fromisoformat(record["due_at"])
        except (KeyError, TypeError, ValueError):
            continue
        if due_at <= now:
            due.append(objective)
    source = REPO_ROOT / "mock-exams" / "objective-review-30q" / "questions.json"
    data = json.loads(source.read_text(encoding="utf-8"))
    if due:
        selected = [question for question in data["questions"] if question.get("objective") in due]
    else:
        completed = set(progress.get("completed_objectives", []))
        selected = [question for question in data["questions"] if question.get("objective") not in completed][:5]
        if not selected:
            selected = data["questions"][:5]
    return {
        "exam_name": "due-review",
        "total_questions": len(selected),
        "time_limit_minutes": max(10, len(selected) * 2),
        "questions": [public_question(question) for question in selected],
        "due_objectives": due,
    }


def update_review_schedule(missed_objectives, tested_objectives):
    progress = load_learning_progress()
    schedule = progress.setdefault("review_schedule", {})
    now = datetime.now(timezone.utc)
    missed = set(missed_objectives)
    for objective in missed_objectives:
        review_count = int(schedule.get(objective, {}).get("review_count", 0)) + 1
        delay = 1 if review_count == 1 else 3 if review_count == 2 else 7
        schedule[objective] = {
            "due_at": (now + timedelta(days=delay)).isoformat(),
            "review_count": review_count,
            "correct_streak": 0,
            "last_missed_at": now.isoformat(),
        }
    for objective in set(tested_objectives) - missed:
        if objective not in schedule:
            continue
        streak = int(schedule[objective].get("correct_streak", 0)) + 1
        if streak >= 2:
            del schedule[objective]
        else:
            schedule[objective]["correct_streak"] = streak
            schedule[objective]["due_at"] = (now + timedelta(days=7)).isoformat()
            schedule[objective]["last_correct_at"] = now.isoformat()
    progress["completed_objectives"] = progress.get("completed_objectives", [])
    PROGRESS_FILE.write_text(json.dumps(progress, indent=2) + "\n", encoding="utf-8")


def main():
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    server = ThreadingHTTPServer(("127.0.0.1", port), DashboardHandler)
    print(f"Learning dashboard running at http://127.0.0.1:{port}")
    print("Press Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nDashboard stopped.")


if __name__ == "__main__":
    main()