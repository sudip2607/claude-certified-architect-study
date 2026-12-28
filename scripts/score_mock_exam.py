#!/usr/bin/env python3
"""
Mock Exam Scoring and Analysis Tool
Automatically scores mock exams and tracks progress by domain
"""

import json
from datetime import datetime
from pathlib import Path
from typing import Dict, List

class MockExamScorer:
    def __init__(self):
        self.domains = {
            "01": "Agentic Architecture & Orchestration",
            "02": "Tool Design & MCP Integration",
            "03": "Claude Code Configuration & Workflows",
            "04": "Prompt Engineering & Structured Output",
            "05": "Context Management & Reliability",
        }
    
    def score_exam(self, answers_file: str, answer_key_file: str) -> Dict:
        """Score a mock exam against answer key."""
        
        with open(answers_file) as f:
            user_answers = json.load(f)
        if "your_answers" in user_answers:
            user_answers = user_answers["your_answers"]
        
        with open(answer_key_file) as f:
            answer_key = json.load(f)
        
        total_correct = 0
        by_domain = {}
        by_objective = {}
        missed_objectives = []
        
        for question in answer_key:
            q_num = question["question_number"]
            domain = question["domain"]
            objective = question.get("objective")
            correct_answer = question.get("correct_answer", question.get("correct_answers"))
            user_answer = user_answers.get(str(q_num))
            
            if domain not in by_domain:
                by_domain[domain] = {"correct": 0, "total": 0}
            
            by_domain[domain]["total"] += 1
            if objective:
                by_objective.setdefault(objective, {"correct": 0, "total": 0})
                by_objective[objective]["total"] += 1
            
            if user_answer == correct_answer:
                total_correct += 1
                by_domain[domain]["correct"] += 1
                if objective:
                    by_objective[objective]["correct"] += 1
            elif objective:
                missed_objectives.append(objective)
        
        total_questions = len(answer_key)
        percentage = (total_correct / total_questions * 100) if total_questions > 0 else 0
        
        # Convert scaled score (0-1000)
        scaled_score = int((percentage / 100) * 1000)
        
        # Calculate domain percentages
        domain_scores = {}
        for domain, scores in by_domain.items():
            if scores["total"] > 0:
                domain_scores[domain] = {
                    "percentage": round(scores["correct"] / scores["total"] * 100, 1),
                    "correct": scores["correct"],
                    "total": scores["total"]
                }
        
        return {
            "date": datetime.now().isoformat(),
            "total_correct": total_correct,
            "total_questions": total_questions,
            "percentage": round(percentage, 1),
            "scaled_score": scaled_score,
            "by_domain": domain_scores,
            "by_objective": by_objective,
            "missed_objectives": sorted(set(missed_objectives)),
            "passing": scaled_score >= 720,
        }
    
    def save_results(self, exam_name: str, results: Dict):
        """Save exam results to file."""
        exam_dir = Path(f"mock-exams/{exam_name}")
        exam_dir.mkdir(parents=True, exist_ok=True)
        
        results_file = exam_dir / "results.json"
        with open(results_file, "w") as f:
            json.dump(results, f, indent=2)
        
        # Generate report
        report = self._generate_report(exam_name, results)
        report_file = exam_dir / "REPORT.md"
        with open(report_file, "w") as f:
            f.write(report)
        
        print(f"✅ Results saved to {exam_dir}/")
        print(report)
    
    def _generate_report(self, exam_name: str, results: Dict) -> str:
        """Generate markdown report."""
        
        status = "🟢 PASSING" if results["passing"] else "🔴 NEEDS WORK"
        
        report = f"""# Mock Exam Results: {exam_name}

**Date:** {results['date']}
**Status:** {status}

## Overall Score

| Metric | Value |
|--------|-------|
| Score | {results['scaled_score']}/1000 |
| Percentage | {results['percentage']}% |
| Passing | {'✅ Yes' if results['passing'] else '❌ No (need 720+)'} |
| Questions | {results['total_correct']}/{results['total_questions']} correct |

## Domain Breakdown

"""
        
        for domain, scores in results["by_domain"].items():
            domain_name = self.domains.get(domain, domain)
            bar = "█" * int(scores["percentage"] / 10) + "░" * (10 - int(scores["percentage"] / 10))
            
            status_emoji = "✅" if scores["percentage"] >= 80 else "⚠️" if scores["percentage"] >= 70 else "❌"
            
            report += f"""### {status_emoji} {domain_name}

**Score:** {scores['percentage']}% ({scores['correct']}/{scores['total']})  
**Progress:** [{bar}]

"""
        
        report += """## Next Steps

"""
        
        if results["percentage"] >= 85:
            report += """
✅ **Excellent progress!** You're on track for exam day.
- Continue drilling weak domains
- Take another mock in 3-5 days
- Focus on time management (120 min for 60 questions)

"""
        elif results["percentage"] >= 70:
            report += f"""
⚠️ **Good foundation, keep going.** Current: {results['percentage']}% → Target: 85%

Priority areas:
1. Identify weakest domain from breakdown above
2. Review those domain study materials
3. Redo hands-on exercises in that domain
4. Take another mock after 1 week of focused study

"""
        else:
            report += f"""
🔴 **Early stage.** Current: {results['percentage']}% → Target: 70% first

Action items:
1. Re-read domain 1 (highest weight, 27%)
2. Complete all hands-on exercises
3. Don't move to next domain until 75%+ on current
4. Take another mock after 2 weeks

"""
        
        return report


def main():
    import sys
    
    if len(sys.argv) < 3:
        print("Usage: python3 score_mock_exam.py <answers_file> <answer_key_file> <exam_name>")
        print("\nExample:")
        print("  python3 score_mock_exam.py mock-exams/mock-1/my_answers.json mock-exams/mock-1/answer_key.json mock-1-50q")
        return
    
    answers_file = sys.argv[1]
    answer_key_file = sys.argv[2]
    exam_name = sys.argv[3]
    
    scorer = MockExamScorer()
    results = scorer.score_exam(answers_file, answer_key_file)
    scorer.save_results(exam_name, results)


if __name__ == "__main__":
    main()
