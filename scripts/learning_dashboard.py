#!/usr/bin/env python3
"""Local browser dashboard for the Claude Certified Architect learning plan."""

import json
import mimetypes
import sys
from datetime import datetime
from http import HTTPStatus
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, unquote, urlparse

from progress_tracker import ProgressTracker
from score_mock_exam import MockExamScorer


REPO_ROOT = Path(__file__).resolve().parent.parent
DASHBOARD_ROOT = REPO_ROOT / "dashboard"
CONTENT_ROOTS = ("domains", "exercises", "projects", "README.md", "QUICKSTART.md", "READINESS.md")


def safe_path(relative_path: str) -> Path | None:
    """Resolve a dashboard content path without allowing traversal outside the repo."""
    candidate = (REPO_ROOT / relative_path).resolve()
    if candidate == REPO_ROOT or REPO_ROOT in candidate.parents:
        return candidate
    return None


def study_documents() -> list[dict]:
    documents = []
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
    }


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
            exam_name = query.get("exam", ["mock-1-50q"])[0]
            exam_file = safe_path(f"mock-exams/{exam_name}/questions.json")
            if not exam_file or not exam_file.is_file():
                self.send_json({"error": "Mock exam not found"}, HTTPStatus.NOT_FOUND)
                return
            self.send_json(json.loads(exam_file.read_text(encoding="utf-8")))
            return

        super().do_GET()

    def do_POST(self):
        request = urlparse(self.path)
        if request.path != "/api/mock-exam/submit":
            self.send_json({"error": "Endpoint not found"}, HTTPStatus.NOT_FOUND)
            return

        try:
            content_length = int(self.headers.get("Content-Length", "0"))
            payload = json.loads(self.rfile.read(content_length))
            exam_name = payload.get("exam_name", "mock-1-50q")
            answers = payload.get("answers", {})
            elapsed_seconds = max(0, int(payload.get("elapsed_seconds", 0)))
            answer_file = safe_path(f"mock-exams/{exam_name}/my_answers.json")
            key_file = safe_path(f"mock-exams/{exam_name}/answer_key.json")
            if not answer_file or not key_file or not key_file.is_file():
                raise FileNotFoundError("Mock exam answer key not found")

            answer_file.write_text(json.dumps(answers, indent=2) + "\n", encoding="utf-8")
            scorer = MockExamScorer()
            results = scorer.score_exam(str(answer_file), str(key_file))
            results["time_minutes"] = round(elapsed_seconds / 60, 1)
            results["exam_name"] = exam_name
            results_file = answer_file.parent / "results.json"
            results_file.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
            self.send_json(results)
        except (ValueError, TypeError, json.JSONDecodeError, FileNotFoundError) as error:
            self.send_json({"error": str(error)}, HTTPStatus.BAD_REQUEST)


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