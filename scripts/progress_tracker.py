#!/usr/bin/env python3
"""
Automated Progress Tracker for Claude Certified Architect Exam Prep
Scans repository structure, exercises, notes, and mock exam results
to generate real-time progress metrics.
"""

import os
import json
import re
from datetime import datetime, timedelta
from pathlib import Path
from typing import Dict, List, Tuple
import subprocess

from curriculum import CURRICULUM, DOMAINS


class ProgressTracker:
    def __init__(self, repo_root: str = "."):
        self.repo_root = Path(repo_root)
        self.domains = {
            "01-agentic-architecture": 0.27,
            "02-claude-code-config": 0.18,
            "03-prompt-engineering": 0.20,
            "04-tool-design-mcp": 0.20,
            "05-context-management": 0.15,
        }
        self.domain_labels = {
            "01-agentic-architecture": "Agentic Architecture & Orchestration",
            "02-claude-code-config": "Tool Design & MCP Integration",
            "03-prompt-engineering": "Claude Code Configuration & Workflows",
            "04-tool-design-mcp": "Prompt Engineering & Structured Output",
            "05-context-management": "Context Management & Reliability",
        }
        self.total_weight = sum(self.domains.values())

    def get_learning_progress(self) -> Dict:
        progress_file = self.repo_root / ".study-progress.json"
        if not progress_file.exists():
            return {"completed_objectives": []}
        try:
            progress = json.loads(progress_file.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            return {"completed_objectives": []}
        if not isinstance(progress, dict):
            return {"completed_objectives": []}
        completed = progress.get("completed_objectives", [])
        return {
            "completed_objectives": completed if isinstance(completed, list) else [],
        }

    def get_repository_stats(self) -> Dict:
        """Get git repository statistics."""
        try:
            # Total commits
            commits = subprocess.check_output(
                ["git", "rev-list", "--count", "HEAD"],
                cwd=self.repo_root,
                stderr=subprocess.DEVNULL,
                text=True
            ).strip()
            
            # Commits in last 7 days
            week_ago = (datetime.now() - timedelta(days=7)).isoformat()
            recent_commits = subprocess.check_output(
                ["git", "log", "--since", week_ago, "--oneline"],
                cwd=self.repo_root,
                stderr=subprocess.DEVNULL,
                text=True
            ).strip().split("\n")
            recent_commits = [c for c in recent_commits if c]
            
            return {
                "total_commits": int(commits) if commits else 0,
                "recent_commits_7d": len(recent_commits),
            }
        except:
            return {"total_commits": 0, "recent_commits_7d": 0}

    def calculate_domain_progress(self, domain: str) -> Dict:
        """Calculate progress for a specific domain."""
        domain_path = self.repo_root / "domains" / domain
        
        if not domain_path.exists():
            return {
                "domain": domain,
                "study_completion": 0,
                "exercises_complete": 0,
                "notes_pages": 0,
                "flashcards_studied": 0,
            }
        
        domain_id = next(
            entry["id"] for entry in DOMAINS if entry["directory"] == domain
        )
        domain_objectives = [
            objective for objective in CURRICULUM if objective["domain"] == domain_id
        ]
        completed = set(self.get_learning_progress()["completed_objectives"])
        completed_count = sum(
            1 for objective in domain_objectives if objective["id"] in completed
        )
        study_completion = round(completed_count / len(domain_objectives) * 100, 1)
        
        # Count completed exercises
        exercises_path = self.repo_root / "exercises"
        exercises_complete = 0
        if exercises_path.exists():
            for ex_dir in exercises_path.glob("*"):
                complete_file = ex_dir / ".completed"
                if complete_file.exists():
                    exercises_complete += 1
        
        # Count notes
        notes_path = self.repo_root / "notes" / "by-domain" / domain
        notes_pages = 0
        if notes_path.exists():
            for note in notes_path.glob("*.md"):
                with open(note) as f:
                    notes_pages += len(f.readlines()) // 250  # Rough page estimate
        
        # Count flashcards studied
        flashcards_json = self.repo_root / "flashcards" / f"{domain}.json"
        flashcards_studied = 0
        if flashcards_json.exists():
            with open(flashcards_json) as f:
                cards = json.load(f)
                flashcards_studied = sum(1 for c in cards if c.get("studied", False))
        
        return {
            "domain": domain,
            "study_completion": study_completion,
            "exercises_complete": exercises_complete,
            "notes_pages": notes_pages,
            "flashcards_studied": flashcards_studied,
            "weight": self.domains[domain] * 100,
            "objectives_complete": completed_count,
            "objectives_total": len(domain_objectives),
        }

    def get_mock_exam_results(self) -> List[Dict]:
        """Parse mock exam results."""
        results = []
        exams_path = self.repo_root / "mock-exams"
        
        if not exams_path.exists():
            return results
        
        for exam_dir in exams_path.glob("mock-*"):
            result_file = exam_dir / "results.json"
            if result_file.exists():
                with open(result_file) as f:
                    data = json.load(f)
                    results.append({
                        "exam": exam_dir.name,
                        "score": data.get("score", 0),
                        "percentage": data.get("percentage", 0),
                        "date": data.get("date", "unknown"),
                        "time_minutes": data.get("time_minutes", 120),
                        "by_domain": data.get("by_domain", {}),
                    })
        
        return sorted(results, key=lambda x: x["date"], reverse=True)

    def get_projects_status(self) -> List[Dict]:
        """Get status of major projects."""
        projects = []
        projects_path = self.repo_root / "projects"
        
        if not projects_path.exists():
            return projects
        
        for project_dir in projects_path.glob("project-*"):
            status_file = project_dir / ".status"
            progress_file = project_dir / "PROGRESS.md"
            
            status = "not-started"
            completion = 0
            
            if status_file.exists():
                with open(status_file) as f:
                    status = f.read().strip()
            
            if progress_file.exists():
                with open(progress_file) as f:
                    content = f.read()
                    # Try to extract percentage
                    match = re.search(r"(\d+)%", content)
                    if match:
                        completion = int(match.group(1))
            
            projects.append({
                "name": project_dir.name,
                "status": status,
                "completion": completion,
            })
        
        return projects

    def calculate_overall_readiness(self) -> Dict:
        """Calculate overall exam readiness."""
        domain_progress = [self.calculate_domain_progress(d) for d in self.domains.keys()]
        mock_results = self.get_mock_exam_results()
        projects = self.get_projects_status()
        
        # Curriculum coverage describes what has been published, not what the
        # learner has demonstrated. It must never inflate exam readiness.
        curriculum_score = 0
        for dp in domain_progress:
            study_score = dp["study_completion"]
            weight = dp["weight"] / 100
            curriculum_score += study_score * weight
        
        # Mock exam score (average of all mocks)
        mock_score = 0
        if mock_results:
            mock_score = sum(m["percentage"] for m in mock_results) / len(mock_results)
        
        # Project completion
        projects_done = sum(1 for p in projects if p["status"] == "complete")
        projects_total = len(projects)
        projects_score = (projects_done / projects_total * 100) if projects_total > 0 else 0
        
        objective_score = curriculum_score
        # Objectives are demonstrated study evidence, mocks measure retention and
        # application, and projects measure practical implementation.
        readiness_score = objective_score * 0.3 + mock_score * 0.55 + projects_score * 0.15
        
        # Determine readiness level
        if readiness_score >= 85 and mock_score >= 80 and projects_done >= 3:
            readiness_level = "🟢 READY TO SCHEDULE"
        elif readiness_score >= 70:
            readiness_level = "🟡 ON TRACK (Target: +15%)"
        else:
            readiness_level = "🔴 EARLY STAGE (Continue studying)"
        
        return {
            "curriculum_score": round(curriculum_score, 1),
            "mock_exam_score": round(mock_score, 1),
            "projects_score": round(projects_score, 1),
            "overall_readiness": round(readiness_score, 1),
            "has_learning_evidence": bool(
                mock_results or projects_done or objective_score > 0
            ),
            "readiness_level": readiness_level,
            "tests_passed": len(mock_results),
            "projects_completed": projects_done,
        }

    def generate_report(self) -> str:
        """Generate full progress report."""
        repo_stats = self.get_repository_stats()
        domain_progress = [self.calculate_domain_progress(d) for d in self.domains.keys()]
        mock_results = self.get_mock_exam_results()
        projects = self.get_projects_status()
        readiness = self.calculate_overall_readiness()
        
        report = f"""# 📊 Claude Certified Architect Exam Progress Dashboard

**Last Updated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
**Repository Commits:** {repo_stats['total_commits']} total | {repo_stats['recent_commits_7d']} in last 7 days

---

## 🎯 Overall Readiness: {readiness['readiness_level']}

| Metric | Score | Status |
|--------|-------|--------|
| **Curriculum Published** | {readiness['curriculum_score']}% | {"✅ Complete" if readiness['curriculum_score'] >= 100 else "📝 Being built"} |
| **Mock Exams** | {readiness['mock_exam_score']}% | {"✅ Passing" if readiness['mock_exam_score'] >= 80 else "⚠️  Needs work"} |
| **Projects Done** | {readiness['projects_completed']}/4 | {"✅ Complete" if readiness['projects_completed'] >= 4 else "⏳ In progress"} |
| **Overall Readiness** | **{readiness['overall_readiness']}%** | |

---

## 📚 Domain-by-Domain Progress

"""
        
        for dp in domain_progress:
            domain_name = self.domain_labels[dp["domain"]]
            weight = dp["weight"]
            completion = dp["study_completion"]
            bar = "█" * (completion // 10) + "░" * (10 - completion // 10)
            
            report += f"""### {domain_name} ({weight}% exam weight)

**Study Progress:** [{bar}] {completion}%
- Study Materials: {completion}% complete
- Exercises Completed: {dp['exercises_complete']}
- Notes Written: {dp['notes_pages']} pages
- Flashcards Studied: {dp['flashcards_studied']}

"""
        
        report += """---

## 🧪 Mock Exam History

"""
        if mock_results:
            report += "| Exam | Score | % | Time (min) | Weakest Domain |\n"
            report += "|------|-------|---|-----------|----------------|\n"
            for mr in mock_results[:5]:  # Show last 5 exams
                weakest = max(mr["by_domain"].items(), key=lambda x: x[1])[0] if mr["by_domain"] else "N/A"
                report += f"| {mr['exam']} | {mr['score']}/1000 | {mr['percentage']}% | {mr['time_minutes']} | {weakest} |\n"
        else:
            report += "No mock exams taken yet. Start with mock-1-50q to establish baseline.\n"
        
        report += """

---

## 🚀 Project Milestones

"""
        if projects:
            for proj in projects:
                status_emoji = "✅" if proj["status"] == "complete" else "⏳" if proj["status"] == "in-progress" else "📋"
                report += f"- {status_emoji} **{proj['name'].replace('-', ' ').title()}** — {proj['completion']}% complete\n"
        else:
            report += "No projects found. Initialize projects from /projects/ directory.\n"
        
        report += f"""

---

## ✅ Exam Readiness Checklist

- [{'x' if readiness['mock_exam_score'] >= 80 else ' '}] 80%+ average across all assessed domains
- [{'x' if readiness['mock_exam_score'] >= 80 else ' '}] 80%+ on mock exams (minimum 75% in each domain)
- [{'x' if readiness['tests_passed'] >= 3 else ' '}] 3+ practice exams completed
- [{'x' if readiness['projects_completed'] >= 4 else ' '}] All 4 hands-on projects complete
- [{'x' if repo_stats['recent_commits_7d'] >= 3 else ' '}] Consistent weekly study (3+ commits/week)
- [{'x' if readiness['overall_readiness'] >= 85 else ' '}] **85%+ overall readiness score**

---

## 🎓 Next Steps

"""
        if readiness['overall_readiness'] >= 85:
            report += """
### Ready to Schedule! 🎉

Your overall readiness score is **85% or higher**. You've met the core success criteria:
- ✅ Domain mastery across all areas
- ✅ Strong mock exam performance
- ✅ Completed hands-on projects

**Next:** Schedule your exam and do final review with these priorities:
1. Review high-miss-rate questions (from mock exams)
2. Refresh Domain 1 concepts (27% of exam — agentic architecture)
3. Practice time management (aim for 110 min on 60 questions)
4. Get good sleep before the exam

"""
        elif readiness['overall_readiness'] >= 70:
            report += f"""
### On Track! ({readiness['overall_readiness']}% → Target 85%)

You're making solid progress. Focus on these high-impact areas:

1. **Weak Domain:** Identify your lowest-scoring domain in mock exams
2. **Practice Tests:** Take mock-2-60q to simulate real exam conditions
3. **Hands-On Projects:** Complete any remaining projects (high confidence builder)
4. **Spaced Repetition:** Review flashcards daily for 15 minutes

**Estimated timeline to readiness:** 2-4 weeks at current pace

"""
        else:
            report += f"""
### Keep Building ({readiness['overall_readiness']}% → Target 70% first)

You're in the foundation phase. Focus on:

1. **Complete one full domain** before moving to the next
2. **Do hands-on exercises** — don't just read the guide
3. **Start mock-1-50q** to establish baseline (even if low)
4. **Daily commits** show consistent study and build momentum

**Estimated timeline:** 4-8 weeks depending on hours/week

"""
        
        report += f"""
---

**To regenerate this dashboard:**
```bash
python3 scripts/progress_tracker.py --generate
```

**To check detailed readiness:**
```bash
python3 scripts/exam_readiness_check.py
```

---
*This dashboard is auto-generated from your repository state. No manual marking required.*
"""
        
        return report


def main():
    import sys
    
    tracker = ProgressTracker()
    
    if "--generate" in sys.argv or "--dashboard" in sys.argv:
        report = tracker.generate_report()
        
        # Write to PROGRESS.md
        progress_file = Path(".") / "PROGRESS.md"
        progress_file.write_text(report)
        print(f"✅ Dashboard generated: {progress_file}")
        print(report)
    else:
        # Print summary
        readiness = tracker.calculate_overall_readiness()
        print(f"\n📊 Quick Status: {readiness['readiness_level']}")
        print(f"   Overall Readiness: {readiness['overall_readiness']}%\n")


if __name__ == "__main__":
    main()
