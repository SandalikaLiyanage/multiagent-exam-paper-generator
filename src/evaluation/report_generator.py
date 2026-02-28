"""
Report Generator
Produces comprehensive evaluation reports combining all metrics:
Bloom's classification, semantic similarity, ROUGE, structural compliance,
and LLM-based evaluation.
"""
import json
from datetime import datetime
from pathlib import Path

from src.config import OUTPUTS_DIR
from src.evaluation.bloom_classifier import evaluate_bloom_coverage
from src.evaluation.similarity_scorer import compute_all_similarity_metrics
from src.evaluation.structural_validator import validate_structure


def generate_full_report(
    exam_paper: dict,
    llm_evaluation: dict,
    provider: str,
) -> dict:
    """
    Generate a comprehensive evaluation report combining all metrics.

    Args:
        exam_paper: The generated exam paper dict (with 'questions' key)
        llm_evaluation: Evaluation from the Evaluator agent
        provider: LLM provider name ("openai" or "ollama")

    Returns:
        Complete evaluation report dict
    """
    questions = exam_paper.get("questions", [])

    # 1. Bloom's taxonomy analysis
    print("  Computing Bloom's taxonomy coverage...")
    bloom_report = evaluate_bloom_coverage(questions)

    # 2. Structural validation
    print("  Validating exam structure...")
    structure_report = validate_structure(exam_paper)

    # 3. Semantic similarity & ROUGE
    print("  Computing similarity metrics...")
    similarity_report = compute_all_similarity_metrics(questions)

    # 4. Combine everything
    report = {
        "metadata": {
            "provider": provider,
            "generated_at": exam_paper.get("generated_at", "unknown"),
            "evaluated_at": datetime.now().isoformat(),
            "module": exam_paper.get("module_code", "SENG 44212"),
        },
        "scores_summary": {
            "bloom_coverage_score": bloom_report.get("coverage_score", 0),
            "structural_compliance_score": structure_report.get("compliance_score", 0),
            "semantic_similarity": similarity_report
            .get("semantic_similarity", {})
            .get("avg_similarity", 0),
            "rouge1": similarity_report
            .get("rouge_scores", {})
            .get("avg_rouge1", 0),
            "rougeL": similarity_report
            .get("rouge_scores", {})
            .get("avg_rougeL", 0),
            "llm_overall_score": llm_evaluation.get("overall_score", 0),
            "llm_quality_score": llm_evaluation.get("quality_score", 0),
            "llm_originality_score": llm_evaluation.get("originality_score", 0),
        },
        "bloom_analysis": bloom_report,
        "structural_validation": structure_report,
        "similarity_analysis": similarity_report,
        "llm_evaluation": llm_evaluation,
    }

    return report


def save_report(report: dict, provider: str) -> Path:
    """Save the evaluation report as JSON and a human-readable text file."""
    OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    # JSON report
    json_path = OUTPUTS_DIR / f"full_evaluation_{provider}_{timestamp}.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False, default=str)

    # Text report
    text_path = OUTPUTS_DIR / f"full_evaluation_{provider}_{timestamp}.txt"
    with open(text_path, "w", encoding="utf-8") as f:
        f.write(_format_text_report(report))

    print(f"  Report saved: {json_path}")
    print(f"  Report saved: {text_path}")

    return json_path


def _format_text_report(report: dict) -> str:
    """Format the evaluation report as readable text."""
    lines = [
        "=" * 70,
        "  COMPREHENSIVE EVALUATION REPORT",
        f"  Provider: {report['metadata']['provider'].upper()}",
        f"  Evaluated: {report['metadata']['evaluated_at']}",
        "=" * 70,
        "",
        "SCORES SUMMARY",
        "-" * 40,
    ]

    scores = report.get("scores_summary", {})
    for key, value in scores.items():
        label = key.replace("_", " ").title()
        lines.append(f"  {label:<35s}: {value}")

    # Bloom's analysis
    lines.append("")
    lines.append("BLOOM'S TAXONOMY ANALYSIS")
    lines.append("-" * 40)
    bloom = report.get("bloom_analysis", {})
    for level, count in bloom.get("bloom_counts", {}).items():
        marks = bloom.get("bloom_marks", {}).get(level, 0)
        lines.append(f"  {level:<15s}: {count} parts, {marks} marks")
    lines.append(
        f"  Heuristic accuracy: {bloom.get('accuracy_vs_heuristic', 0):.1%}"
    )
    lines.append(
        f"  Lower/Mid/Higher: {bloom.get('lower_order_count', 0)}/"
        f"{bloom.get('mid_order_count', 0)}/{bloom.get('higher_order_count', 0)}"
    )

    # Structural validation
    lines.append("")
    lines.append("STRUCTURAL VALIDATION")
    lines.append("-" * 40)
    struct = report.get("structural_validation", {})
    lines.append(
        f"  Passed: {struct.get('passed_checks', 0)}/{struct.get('total_checks', 0)}"
    )
    lines.append(f"  Valid: {struct.get('is_valid', False)}")
    for issue in struct.get("issues", []):
        lines.append(f"  ! {issue}")

    # Similarity
    lines.append("")
    lines.append("SIMILARITY ANALYSIS")
    lines.append("-" * 40)
    sem = report.get("similarity_analysis", {}).get("semantic_similarity", {})
    lines.append(f"  Avg semantic similarity: {sem.get('avg_similarity', 0):.4f}")
    lines.append(f"  Interpretation: {sem.get('interpretation', 'N/A')}")

    rouge = report.get("similarity_analysis", {}).get("rouge_scores", {})
    lines.append(f"  ROUGE-1: {rouge.get('avg_rouge1', 0):.4f}")
    lines.append(f"  ROUGE-L: {rouge.get('avg_rougeL', 0):.4f}")

    # LLM evaluation
    lines.append("")
    lines.append("LLM-BASED EVALUATION")
    lines.append("-" * 40)
    llm_eval = report.get("llm_evaluation", {})
    for key in ["strengths", "weaknesses"]:
        items = llm_eval.get(key, [])
        if items:
            lines.append(f"  {key.title()}:")
            for item in items:
                symbol = "+" if key == "strengths" else "-"
                lines.append(f"    {symbol} {item}")

    feedback = llm_eval.get("detailed_feedback", "")
    if feedback:
        lines.append(f"\n  Detailed Feedback:\n  {feedback}")

    lines.append("")
    lines.append("=" * 70)
    lines.append("END OF REPORT")

    return "\n".join(lines)


def generate_comparison_report(
    openai_report: dict,
    ollama_report: dict,
) -> Path:
    """
    Generate a side-by-side comparison report for both LLMs.
    """
    lines = [
        "=" * 70,
        "  DUAL-LLM COMPARISON — COMPREHENSIVE EVALUATION",
        f"  Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "=" * 70,
        "",
        f"{'Metric':<35s} {'GPT-4o':>12s} {'Llama 3':>12s} {'Delta':>10s}",
        "-" * 70,
    ]

    openai_scores = openai_report.get("scores_summary", {})
    ollama_scores = ollama_report.get("scores_summary", {})

    all_keys = set(list(openai_scores.keys()) + list(ollama_scores.keys()))
    for key in sorted(all_keys):
        gpt_val = openai_scores.get(key, 0)
        llama_val = ollama_scores.get(key, 0)
        try:
            delta = float(gpt_val) - float(llama_val)
            lines.append(
                f"  {key:<33s} {gpt_val:>12} {llama_val:>12} {delta:>+10.3f}"
            )
        except (TypeError, ValueError):
            lines.append(
                f"  {key:<33s} {str(gpt_val):>12} {str(llama_val):>12} {'N/A':>10}"
            )

    lines.append("")
    lines.append("=" * 70)

    OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = OUTPUTS_DIR / f"comparison_evaluation_{timestamp}.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    # Also save as JSON
    json_path = OUTPUTS_DIR / f"comparison_evaluation_{timestamp}.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(
            {"openai": openai_report, "ollama": ollama_report},
            f,
            indent=2,
            ensure_ascii=False,
            default=str,
        )

    print(f"Comparison report saved to {path}")
    return path
