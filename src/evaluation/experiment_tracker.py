"""
Experiment Tracker — Automatically logs every pipeline run to CSV for research analysis.
Tracks all evaluation metrics across runs for statistical analysis.
"""
import csv
import json
import statistics
from pathlib import Path
from datetime import datetime
from typing import Optional

from src.config import OUTPUTS_DIR


EXPERIMENT_LOG = OUTPUTS_DIR / "experiment_log.csv"

CSV_HEADERS = [
    "run_id",
    "timestamp",
    "provider",
    "model",
    "approach",          # "multi-agent" or "single-agent"
    "bloom_coverage_score",
    "structural_compliance_score",
    "semantic_similarity",
    "rouge1",
    "rougel",
    "llm_overall_score",
    "llm_quality_score",
    "llm_originality_score",
    "bloom_heuristic_accuracy",
    "bloom_lower",
    "bloom_mid",
    "bloom_higher",
    "structural_checks_passed",
    "structural_checks_total",
    "num_questions",
    "total_marks",
    "exam_paper_file",
    "evaluation_file",
    "notes",
]


def _ensure_csv():
    """Create CSV with headers if it doesn't exist."""
    if not EXPERIMENT_LOG.exists():
        OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)
        with open(EXPERIMENT_LOG, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(CSV_HEADERS)


def log_experiment(
    report: dict,
    provider: str,
    model: str,
    approach: str = "multi-agent",
    exam_paper_file: str = "",
    evaluation_file: str = "",
    notes: str = "",
) -> str:
    """
    Log a single experiment run to the CSV tracker.
    
    Args:
        report: The full evaluation report dict from report_generator
        provider: LLM provider used (e.g., "openai", "ollama")
        model: Model name (e.g., "gpt-4o-mini")
        approach: "multi-agent" or "single-agent"
        exam_paper_file: Path to saved exam paper
        evaluation_file: Path to saved evaluation report
        notes: Any additional notes
    
    Returns:
        run_id: Unique identifier for this run
    """
    _ensure_csv()

    timestamp = datetime.now().isoformat()
    run_id = f"{approach}_{provider}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

    scores = report.get("scores_summary", {})
    bloom = report.get("bloom_analysis", {})
    structural = report.get("structural_validation", {})

    # Extract bloom level counts
    bloom_counts = bloom.get("bloom_counts", {})
    bloom_lower = sum(bloom_counts.get(lvl, 0) for lvl in ["Remember", "Understand"])
    bloom_mid = sum(bloom_counts.get(lvl, 0) for lvl in ["Apply", "Analyze"])
    bloom_higher = sum(bloom_counts.get(lvl, 0) for lvl in ["Evaluate", "Create"])

    row = [
        run_id,
        timestamp,
        provider,
        model,
        approach,
        scores.get("bloom_coverage_score", ""),
        scores.get("structural_compliance_score", ""),
        scores.get("semantic_similarity", ""),
        scores.get("rouge1", ""),
        scores.get("rougel", ""),
        scores.get("llm_overall_score", ""),
        scores.get("llm_quality_score", ""),
        scores.get("llm_originality_score", ""),
        bloom.get("accuracy_vs_heuristic", ""),
        bloom_lower,
        bloom_mid,
        bloom_higher,
        structural.get("passed", ""),
        structural.get("total", ""),
        structural.get("num_questions", len(report.get("questions", []))),
        structural.get("total_marks", ""),
        exam_paper_file,
        evaluation_file,
        notes,
    ]

    import time

    for attempt in range(5):
        try:
            with open(EXPERIMENT_LOG, "a", newline="", encoding="utf-8") as f:
                writer = csv.writer(f)
                writer.writerow(row)
            break
        except PermissionError:
            if attempt < 4:
                print(f"  [Tracker] CSV locked, retrying in 2s... (attempt {attempt + 1}/5)")
                time.sleep(2)
            else:
                # Save to a fallback file so data isn't lost
                fallback = EXPERIMENT_LOG.with_suffix(f".{run_id}.csv")
                with open(fallback, "w", newline="", encoding="utf-8") as f:
                    writer = csv.writer(f)
                    writer.writerow(CSV_HEADERS)
                    writer.writerow(row)
                print(f"  [Tracker] CSV locked — saved to fallback: {fallback.name}")
                print(f"  [Tracker] Close experiment_log.csv (e.g. in Excel) and merge manually.")

    print(f"  [Tracker] Logged run {run_id} → {EXPERIMENT_LOG.name}")
    return run_id


def get_summary_statistics(provider: Optional[str] = None, approach: Optional[str] = None) -> dict:
    """
    Calculate summary statistics across logged experiments.
    
    Args:
        provider: Filter by provider (None = all)
        approach: Filter by approach — "multi-agent" or "single-agent" (None = all)
    
    Returns:
        Dict with mean, std, min, max for each numeric metric
    """
    if not EXPERIMENT_LOG.exists():
        return {"error": "No experiments logged yet. Run the pipeline first."}

    rows = []
    with open(EXPERIMENT_LOG, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if provider and row.get("provider") != provider:
                continue
            if approach and row.get("approach") != approach:
                continue
            rows.append(row)

    if not rows:
        filters = []
        if provider:
            filters.append(f"provider={provider}")
        if approach:
            filters.append(f"approach={approach}")
        return {"error": f"No experiments found ({', '.join(filters) or 'no filters'})"}

    numeric_fields = [
        "bloom_coverage_score",
        "structural_compliance_score",
        "semantic_similarity",
        "rouge1",
        "rougel",
        "llm_overall_score",
        "llm_quality_score",
        "llm_originality_score",
    ]

    stats = {
        "total_runs": len(rows),
        "provider": provider or "all",
        "approach": approach or "all",
    }

    for field in numeric_fields:
        values = []
        for row in rows:
            try:
                val = float(row[field])
                values.append(val)
            except (ValueError, KeyError, TypeError):
                continue

        if values:
            stats[field] = {
                "mean": round(statistics.mean(values), 4),
                "std": round(statistics.stdev(values), 4) if len(values) > 1 else 0.0,
                "min": round(min(values), 4),
                "max": round(max(values), 4),
                "count": len(values),
            }

    return stats


def print_summary(provider: Optional[str] = None, approach: Optional[str] = None):
    """Print a formatted summary of experiment statistics."""
    stats = get_summary_statistics(provider, approach)

    if "error" in stats:
        print(f"\n  {stats['error']}")
        return

    label = f"{stats['total_runs']} runs"
    if stats["provider"] != "all":
        label += f", provider={stats['provider']}"
    if stats["approach"] != "all":
        label += f", approach={stats['approach']}"

    print(f"\n{'='*70}")
    print(f"  EXPERIMENT SUMMARY — {label}")
    print(f"{'='*70}")

    display_fields = [
        ("bloom_coverage_score", "Bloom Coverage"),
        ("structural_compliance_score", "Structural Compliance"),
        ("semantic_similarity", "Semantic Similarity"),
        ("rouge1", "ROUGE-1"),
        ("rougel", "ROUGE-L"),
        ("llm_overall_score", "LLM Overall"),
        ("llm_quality_score", "LLM Quality"),
        ("llm_originality_score", "LLM Originality"),
    ]

    print(f"  {'Metric':<25} {'Mean':>8} {'± Std':>8} {'Min':>8} {'Max':>8} {'N':>4}")
    print(f"  {'-'*25} {'-'*8} {'-'*8} {'-'*8} {'-'*8} {'-'*4}")

    for field, label_name in display_fields:
        if field in stats:
            s = stats[field]
            print(
                f"  {label_name:<25} {s['mean']:>8.4f} {s['std']:>8.4f} "
                f"{s['min']:>8.4f} {s['max']:>8.4f} {s['count']:>4}"
            )

    print(f"{'='*70}\n")


def print_comparison_summary():
    """Print side-by-side comparison of multi-agent vs single-agent stats."""
    multi = get_summary_statistics(approach="multi-agent")
    single = get_summary_statistics(approach="single-agent")

    if "error" in multi and "error" in single:
        print(f"\n  Not enough data. {multi.get('error', '')} | {single.get('error', '')}")
        return

    print(f"\n{'='*78}")
    print(f"  MULTI-AGENT vs SINGLE-AGENT COMPARISON")
    print(f"{'='*78}")

    display_fields = [
        ("bloom_coverage_score", "Bloom Coverage"),
        ("structural_compliance_score", "Structural Compliance"),
        ("semantic_similarity", "Semantic Similarity"),
        ("rouge1", "ROUGE-1"),
        ("rougel", "ROUGE-L"),
        ("llm_overall_score", "LLM Overall"),
        ("llm_quality_score", "LLM Quality"),
        ("llm_originality_score", "LLM Originality"),
    ]

    m_runs = multi.get("total_runs", 0) if "error" not in multi else 0
    s_runs = single.get("total_runs", 0) if "error" not in single else 0

    print(f"  Multi-agent runs: {m_runs} | Single-agent runs: {s_runs}")
    print(f"\n  {'Metric':<25} {'Multi (μ±σ)':>16} {'Single (μ±σ)':>16} {'Δ Mean':>8}")
    print(f"  {'-'*25} {'-'*16} {'-'*16} {'-'*8}")

    multi_wins = 0
    single_wins = 0

    for field, label_name in display_fields:
        m = multi.get(field, {})
        s = single.get(field, {})

        m_str = f"{m['mean']:.3f}±{m['std']:.3f}" if m else "N/A"
        s_str = f"{s['mean']:.3f}±{s['std']:.3f}" if s else "N/A"

        if m and s:
            delta = m["mean"] - s["mean"]
            sign = "+" if delta > 0 else ""
            d_str = f"{sign}{delta:.4f}"
            if delta > 0:
                multi_wins += 1
            elif delta < 0:
                single_wins += 1
        else:
            d_str = "N/A"

        print(f"  {label_name:<25} {m_str:>16} {s_str:>16} {d_str:>8}")

    print(f"\n  Multi-agent wins: {multi_wins} | Single-agent wins: {single_wins}")
    if multi_wins > single_wins:
        print(f"  → Multi-agent approach outperforms single-agent")
    elif single_wins > multi_wins:
        print(f"  → Single-agent approach outperforms multi-agent")
    else:
        print(f"  → Both approaches perform similarly")

    print(f"{'='*78}\n")
