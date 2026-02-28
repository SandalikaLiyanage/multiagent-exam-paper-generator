"""
Analyze human evaluation results after receiving the completed rubric.

After the lecturer returns the filled evaluation form,
enter the scores here and run this script to generate analysis.

Usage:
    python -m human_evaluation.analyze_results
"""
import json
import statistics
from pathlib import Path

HUMAN_EVAL_DIR = Path("human_evaluation")
MAPPING_FILE = HUMAN_EVAL_DIR / "SEALED_mapping.json"

# ═══════════════════════════════════════════════════════════════════════════════
# ENTER THE LECTURER'S SCORES HERE AFTER RECEIVING THE EVALUATION
# ═══════════════════════════════════════════════════════════════════════════════

# For each paper label (Paper A, Paper B, etc.), enter the section averages
# from the rubric (1-10 scale)

HUMAN_SCORES = {
    # Example — replace with actual scores from the lecturer:
    #
    # "Paper A": {
    #     "content_accuracy": 8.0,       # Section 1 average
    #     "bloom_alignment": 7.5,        # Section 2 average
    #     "structural_compliance": 9.0,  # Section 3 average
    #     "question_quality": 7.0,       # Section 4 average
    #     "answer_guide_quality": 6.5,   # Section 5 average
    #     "originality": 8.0,            # Section 6 average
    #     "overall_score": 7.5,          # Overall score
    #     "usable_as_is": "with_minor_edits",  # "yes", "with_minor_edits", "with_major_edits", "no"
    #     "questions_unchanged": 3,       # out of 5
    #     "questions_minor_edit": 1,      # out of 5
    #     "questions_rewrite": 1,         # out of 5
    # },
    #
    # "Paper B": {
    #     "content_accuracy": 6.0,
    #     "bloom_alignment": 5.5,
    #     ...
    # },
}

# Comparative ranking from Part 2 (best to worst)
RANKING = [
    # "Paper A",  # 1st place
    # "Paper B",  # 2nd place
    # ...
]

# General feedback from Part 3
GENERAL_FEEDBACK = {
    "comparison_to_human": "",  # "better", "comparable", "slightly_below", "significantly_below"
    "common_issues": "",
    "suggested_improvements": "",
    "additional_comments": "",
}

# ═══════════════════════════════════════════════════════════════════════════════


SECTION_WEIGHTS = {
    "content_accuracy": 0.25,
    "bloom_alignment": 0.20,
    "structural_compliance": 0.15,
    "question_quality": 0.20,
    "answer_guide_quality": 0.10,
    "originality": 0.10,
}


def load_mapping() -> dict:
    """Load the sealed mapping to reveal which approach generated which paper."""
    if not MAPPING_FILE.exists():
        print(f"Mapping file not found: {MAPPING_FILE}")
        print("Run 'python -m human_evaluation.prepare_blind_papers' first.")
        return {}

    with open(MAPPING_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def compute_weighted_score(scores: dict) -> float:
    """Compute weighted overall score from section scores."""
    total = 0.0
    for section, weight in SECTION_WEIGHTS.items():
        total += scores.get(section, 0) * weight
    return round(total, 2)


def analyze():
    """Run the full analysis."""
    if not HUMAN_SCORES:
        print("=" * 60)
        print("  No human scores entered yet!")
        print()
        print("  Steps:")
        print("  1. Send the evaluation package to the lecturer")
        print("  2. Receive the completed rubric")
        print("  3. Enter scores in HUMAN_SCORES dict in this file")
        print("  4. Run this script again")
        print("=" * 60)
        return

    mapping = load_mapping()

    print("=" * 70)
    print("  HUMAN EVALUATION ANALYSIS")
    print("=" * 70)

    # ── Per-Paper Results ──
    results_by_approach = {"multi-agent": [], "single-agent": []}

    for label, scores in HUMAN_SCORES.items():
        approach = mapping.get(label, {}).get("approach", "unknown")
        provider = mapping.get(label, {}).get("provider", "unknown")
        weighted = compute_weighted_score(scores)

        print(f"\n  {label} → {approach} ({provider})")
        print(f"  {'─' * 50}")

        for section, weight in SECTION_WEIGHTS.items():
            val = scores.get(section, "N/A")
            print(f"    {section:<25} {val:>6} (weight: {weight:.0%})")

        print(f"    {'─' * 40}")
        print(f"    {'Weighted Score':<25} {weighted:>6}")
        print(f"    {'Overall (lecturer)':<25} {scores.get('overall_score', 'N/A'):>6}")
        print(f"    {'Usable as exam?':<25} {scores.get('usable_as_is', 'N/A'):>6}")
        print(f"    {'Unchanged questions':<25} {scores.get('questions_unchanged', 'N/A'):>6}/5")

        if approach in results_by_approach:
            results_by_approach[approach].append({
                "label": label,
                "weighted_score": weighted,
                "overall_score": scores.get("overall_score", 0),
                "scores": scores,
            })

    # ── Approach Comparison ──
    print(f"\n{'=' * 70}")
    print(f"  MULTI-AGENT vs SINGLE-AGENT (HUMAN EVALUATION)")
    print(f"{'=' * 70}")

    for approach, results in results_by_approach.items():
        if not results:
            print(f"\n  {approach}: No papers evaluated")
            continue

        weighted_scores = [r["weighted_score"] for r in results]
        overall_scores = [r["overall_score"] for r in results]

        print(f"\n  {approach.upper()} (n={len(results)})")
        print(f"    Weighted Score:  mean={statistics.mean(weighted_scores):.2f}", end="")
        if len(weighted_scores) > 1:
            print(f", std={statistics.stdev(weighted_scores):.2f}", end="")
        print()
        print(f"    Overall Score:   mean={statistics.mean(overall_scores):.2f}", end="")
        if len(overall_scores) > 1:
            print(f", std={statistics.stdev(overall_scores):.2f}", end="")
        print()

        # Per-section averages
        for section in SECTION_WEIGHTS:
            vals = [r["scores"].get(section, 0) for r in results]
            print(f"    {section:<25} mean={statistics.mean(vals):.2f}")

    # ── Summary ──
    multi = results_by_approach.get("multi-agent", [])
    single = results_by_approach.get("single-agent", [])

    if multi and single:
        m_mean = statistics.mean([r["weighted_score"] for r in multi])
        s_mean = statistics.mean([r["weighted_score"] for r in single])
        delta = m_mean - s_mean

        print(f"\n{'=' * 70}")
        print(f"  CONCLUSION (Human Evaluation)")
        print(f"{'=' * 70}")
        print(f"  Multi-agent weighted mean:  {m_mean:.2f}")
        print(f"  Single-agent weighted mean: {s_mean:.2f}")
        print(f"  Delta: {'+' if delta > 0 else ''}{delta:.2f}")

        if delta > 0.5:
            print(f"\n  → Multi-agent approach is BETTER according to human expert")
        elif delta < -0.5:
            print(f"\n  → Single-agent approach is BETTER according to human expert")
        else:
            print(f"\n  → Both approaches are COMPARABLE according to human expert")

    # ── Ranking ──
    if RANKING:
        print(f"\n  Expert Ranking (best → worst): {' > '.join(RANKING)}")

    # ── General Feedback ──
    if GENERAL_FEEDBACK.get("comparison_to_human"):
        print(f"\n  Compared to human-written papers: {GENERAL_FEEDBACK['comparison_to_human']}")

    # ── Save report ──
    report = {
        "human_scores": HUMAN_SCORES,
        "mapping": mapping,
        "results_by_approach": {
            k: [{"label": r["label"], "weighted": r["weighted_score"], "overall": r["overall_score"]}
                for r in v]
            for k, v in results_by_approach.items()
        },
        "ranking": RANKING,
        "general_feedback": GENERAL_FEEDBACK,
    }

    report_path = HUMAN_EVAL_DIR / "human_evaluation_analysis.json"
    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)

    print(f"\n  Full analysis saved to: {report_path}")
    print(f"{'=' * 70}")


if __name__ == "__main__":
    analyze()
