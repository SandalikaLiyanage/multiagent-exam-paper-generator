"""
Structural Validator
Validates exam paper structure: mark totals, question count, sub-part
formatting, and compliance with the exam schema.
"""
from src.config import TOTAL_MARKS, NUM_QUESTIONS, MARKS_PER_QUESTION


def validate_structure(exam_paper: dict) -> dict:
    """
    Validate the structural compliance of a generated exam paper.
    Returns a detailed validation report.
    """
    questions = exam_paper.get("questions", [])
    issues = []
    checks = {}

    # 1. Number of questions
    num_q = len(questions)
    checks["num_questions"] = {
        "expected": NUM_QUESTIONS,
        "actual": num_q,
        "pass": num_q == NUM_QUESTIONS,
    }
    if num_q != NUM_QUESTIONS:
        issues.append(f"Expected {NUM_QUESTIONS} questions, got {num_q}")

    # 2. Total marks
    total = sum(q.get("total_marks", 0) for q in questions)
    checks["total_marks"] = {
        "expected": TOTAL_MARKS,
        "actual": total,
        "pass": total == TOTAL_MARKS,
    }
    if total != TOTAL_MARKS:
        issues.append(f"Total marks = {total}, expected {TOTAL_MARKS}")

    # 3. Individual question marks
    for q in questions:
        q_num = q.get("number", "?")
        q_marks = q.get("total_marks", 0)
        parts_marks = sum(p.get("marks", 0) for p in q.get("parts", []))

        checks[f"q{q_num}_marks"] = {
            "expected": MARKS_PER_QUESTION,
            "actual": q_marks,
            "parts_sum": parts_marks,
            "pass": q_marks == MARKS_PER_QUESTION and parts_marks == q_marks,
        }

        if q_marks != MARKS_PER_QUESTION:
            issues.append(
                f"Q{q_num}: total_marks = {q_marks}, expected {MARKS_PER_QUESTION}"
            )
        if parts_marks != q_marks:
            issues.append(
                f"Q{q_num}: sum of part marks ({parts_marks}) != "
                f"total_marks ({q_marks})"
            )

    # 4. Sub-part structure
    for q in questions:
        q_num = q.get("number", "?")
        parts = q.get("parts", [])
        num_parts = len(parts)

        checks[f"q{q_num}_parts_count"] = {
            "count": num_parts,
            "pass": 4 <= num_parts <= 5,
        }

        if num_parts < 4:
            issues.append(f"Q{q_num}: too few sub-parts ({num_parts}), need at least 4")
        elif num_parts > 5:
            issues.append(f"Q{q_num}: too many sub-parts ({num_parts})")

        # Check each part has required fields
        for part in parts:
            required_fields = ["part", "marks", "bloom_level", "topic", "text"]
            for field in required_fields:
                if not part.get(field):
                    issues.append(
                        f"Q{q_num}({part.get('part', '?')}): "
                        f"missing field '{field}'"
                    )

    # 5. Bloom's taxonomy validity
    valid_levels = {"Remember", "Understand", "Apply", "Analyze", "Evaluate", "Create"}
    for q in questions:
        q_num = q.get("number", "?")
        for part in q.get("parts", []):
            level = part.get("bloom_level", "")
            if level not in valid_levels:
                issues.append(
                    f"Q{q_num}({part.get('part', '?')}): "
                    f"invalid Bloom's level '{level}'"
                )

    # Calculate compliance score
    total_checks = len([v for v in checks.values() if isinstance(v, dict) and "pass" in v])
    passed_checks = len(
        [v for v in checks.values() if isinstance(v, dict) and v.get("pass")]
    )
    compliance_score = (passed_checks / total_checks * 10) if total_checks > 0 else 0

    return {
        "compliance_score": round(compliance_score, 2),
        "total_checks": total_checks,
        "passed_checks": passed_checks,
        "issues": issues,
        "checks": checks,
        "is_valid": len(issues) == 0,
    }
