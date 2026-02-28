"""
Main entry point for the Exam Question Generator system.

Usage:
    python main.py ingest               # Ingest lecture materials into ChromaDB
    python main.py generate             # Generate exam paper (multi-agent)
    python main.py generate-single      # Generate exam paper (single-agent baseline)
    python main.py compare-approaches   # Compare multi-agent vs single-agent
    python main.py compare              # Compare two LLMs (both multi-agent)
    python main.py stats                # Show summary statistics across all runs
    python main.py stats openai         # Show stats for a specific provider
    python main.py ground-truth         # Compare all generated papers to held-out real paper
    python main.py evaluate <json>      # Evaluate a previously generated paper
"""
import sys
import json
from pathlib import Path


def cmd_ingest():
    """Ingest all lecture materials into ChromaDB."""
    from src.ingestion import ingest_all

    ingest_all()


def cmd_generate(provider: str = "openai"):
    """Generate an exam paper with multi-agent pipeline."""
    from src.agents.graph import run_pipeline
    from src.evaluation.report_generator import generate_full_report, save_report
    from src.evaluation.experiment_tracker import log_experiment
    from src.llm_factory import get_openai_llm

    result = run_pipeline(provider=provider)

    exam_paper = result.get("exam_paper", {})
    llm_evaluation = result.get("evaluation", {})

    if exam_paper:
        print("\n\nRunning comprehensive evaluation...")
        report = generate_full_report(exam_paper, llm_evaluation, provider)
        saved_path = save_report(report, provider)

        # Get model name for tracking
        model_name = "gpt-4o" if provider == "openai" else "llama3:70b"

        log_experiment(
            report=report,
            provider=provider,
            model=model_name,
            approach="multi-agent",
            exam_paper_file=str(saved_path),
            evaluation_file=str(saved_path),
            notes="multi-agent pipeline",
        )
    else:
        print("No exam paper generated. Check errors above.")


def cmd_generate_single(provider: str = "openai"):
    """Generate an exam paper with single-agent baseline (one prompt, one call)."""
    from src.agents.single_agent import run_single_agent_pipeline
    from src.agents.evaluator import evaluate_paper
    from src.evaluation.report_generator import generate_full_report, save_report
    from src.evaluation.experiment_tracker import log_experiment

    result = run_single_agent_pipeline(provider=provider)

    exam_paper = result.get("exam_paper", {})

    if exam_paper:
        # Run LLM evaluation on single-agent paper (same as multi-agent gets)
        print("\n  Running LLM evaluation on single-agent paper...")
        llm_evaluation = evaluate_paper(exam_paper, provider=provider)

        print("\n\nRunning comprehensive evaluation...")
        provider_label = f"{provider}_single"
        report = generate_full_report(exam_paper, llm_evaluation, provider_label)
        saved_path = save_report(report, provider_label)

        model_name = "gpt-4o" if provider == "openai" else "llama3:70b"

        log_experiment(
            report=report,
            provider=provider,
            model=model_name,
            approach="single-agent",
            exam_paper_file=str(saved_path),
            evaluation_file=str(saved_path),
            notes="single-agent baseline",
        )
    else:
        print("No exam paper generated. Check errors above.")


def cmd_compare_approaches(provider: str = "openai"):
    """Run multi-agent and single-agent back-to-back, then compare."""
    from src.agents.graph import run_pipeline
    from src.agents.single_agent import run_single_agent_pipeline
    from src.evaluation.report_generator import generate_full_report, save_report
    from src.evaluation.experiment_tracker import log_experiment
    from src.config import OUTPUTS_DIR

    results = {}
    model_name = "gpt-4o" if provider == "openai" else "llama3:70b"

    # ---- Multi-Agent ----
    print(f"\n{'='*70}")
    print(f"  APPROACH 1: MULTI-AGENT PIPELINE ({provider})")
    print(f"{'='*70}\n")

    multi_result = run_pipeline(provider=provider)
    multi_paper = multi_result.get("exam_paper", {})

    if multi_paper:
        multi_report = generate_full_report(
            multi_paper, multi_result.get("evaluation", {}), f"{provider}_multi"
        )
        multi_saved = save_report(multi_report, f"{provider}_multi")
        log_experiment(
            report=multi_report, provider=provider, model=model_name,
            approach="multi-agent",
            exam_paper_file=str(multi_saved),
            evaluation_file=str(multi_saved),
            notes="multi-agent (comparison run)",
        )
        results["multi-agent"] = multi_report
    else:
        print("  Multi-agent pipeline produced no output.")

    # ---- Single-Agent ----
    print(f"\n{'='*70}")
    print(f"  APPROACH 2: SINGLE-AGENT BASELINE ({provider})")
    print(f"{'='*70}\n")

    single_result = run_single_agent_pipeline(provider=provider)
    single_paper = single_result.get("exam_paper", {})

    if single_paper:
        # Run LLM evaluation on single-agent paper too
        from src.agents.evaluator import evaluate_paper
        print("  Running LLM evaluation on single-agent paper...")
        single_llm_eval = evaluate_paper(single_paper, provider=provider)

        single_report = generate_full_report(
            single_paper, single_llm_eval, f"{provider}_single"
        )
        single_saved = save_report(single_report, f"{provider}_single")
        log_experiment(
            report=single_report, provider=provider, model=model_name,
            approach="single-agent",
            exam_paper_file=str(single_saved),
            evaluation_file=str(single_saved),
            notes="single-agent (comparison run)",
        )
        results["single-agent"] = single_report
    else:
        print("  Single-agent baseline produced no output.")

    # ---- Side-by-Side Comparison ----
    if len(results) == 2:
        comparison = _format_approach_comparison(results)
        comp_path = OUTPUTS_DIR / "approach_comparison.txt"
        comp_path.write_text(comparison, encoding="utf-8")
        print(comparison)
        print(f"\n  Comparison saved to {comp_path}")
    else:
        print("\n  Could not compare — one or both approaches failed.")


def _format_approach_comparison(results: dict) -> str:
    """Format a side-by-side comparison of multi-agent vs single-agent."""
    lines = []
    lines.append("=" * 70)
    lines.append("  MULTI-AGENT vs SINGLE-AGENT COMPARISON")
    lines.append("=" * 70)

    metrics = [
        ("bloom_coverage_score", "Bloom Coverage"),
        ("structural_compliance_score", "Structural Compliance"),
        ("semantic_similarity", "Semantic Similarity"),
        ("rouge1", "ROUGE-1"),
        ("rougel", "ROUGE-L"),
        ("llm_overall_score", "LLM Overall"),
        ("llm_quality_score", "LLM Quality"),
        ("llm_originality_score", "LLM Originality"),
    ]

    lines.append(f"\n  {'Metric':<28} {'Multi-Agent':>12} {'Single-Agent':>12} {'Delta':>8}")
    lines.append(f"  {'-'*28} {'-'*12} {'-'*12} {'-'*8}")

    multi_scores = results["multi-agent"].get("scores_summary", {})
    single_scores = results["single-agent"].get("scores_summary", {})

    multi_wins = 0
    single_wins = 0

    for key, label in metrics:
        m_val = multi_scores.get(key, 0)
        s_val = single_scores.get(key, 0)
        try:
            m_f = float(m_val)
            s_f = float(s_val)
            delta = m_f - s_f
            sign = "+" if delta > 0 else ""
            lines.append(f"  {label:<28} {m_f:>12.4f} {s_f:>12.4f} {sign}{delta:>7.4f}")
            if m_f > s_f:
                multi_wins += 1
            elif s_f > m_f:
                single_wins += 1
        except (TypeError, ValueError):
            lines.append(f"  {label:<28} {str(m_val):>12} {str(s_val):>12} {'N/A':>8}")

    lines.append(f"\n{'='*70}")
    lines.append(f"  Multi-agent wins: {multi_wins}/{len(metrics)} metrics")
    lines.append(f"  Single-agent wins: {single_wins}/{len(metrics)} metrics")

    if multi_wins > single_wins:
        lines.append(f"\n  CONCLUSION: Multi-agent approach outperforms single-agent")
    elif single_wins > multi_wins:
        lines.append(f"\n  CONCLUSION: Single-agent approach outperforms multi-agent")
    else:
        lines.append(f"\n  CONCLUSION: Both approaches perform similarly")

    lines.append("=" * 70)
    return "\n".join(lines)


def cmd_compare():
    """Run both LLMs and generate comparison report."""
    from src.agents.graph import run_pipeline
    from src.evaluation.report_generator import (
        generate_full_report,
        save_report,
        generate_comparison_report,
    )
    from src.evaluation.experiment_tracker import log_experiment

    reports = {}

    for provider in ["openai", "ollama"]:
        print(f"\n\n{'='*70}")
        print(f"  Running pipeline with {provider.upper()}")
        print(f"{'='*70}\n")

        try:
            result = run_pipeline(provider=provider)
            exam_paper = result.get("exam_paper", {})
            llm_evaluation = result.get("evaluation", {})

            if exam_paper:
                report = generate_full_report(exam_paper, llm_evaluation, provider)
                saved_path = save_report(report, provider)
                reports[provider] = report

                model_name = "gpt-4o" if provider == "openai" else "llama3:70b"
                log_experiment(
                    report=report,
                    provider=provider,
                    model=model_name,
                    approach="multi-agent",
                    exam_paper_file=str(saved_path),
                    evaluation_file=str(saved_path),
                )
            else:
                print(f"  [{provider}] No exam paper generated.")

        except Exception as e:
            print(f"  [{provider}] Pipeline failed: {e}")

    if len(reports) == 2:
        if "error" not in reports.get("openai", {}) and "error" not in reports.get("ollama", {}):
            generate_comparison_report(reports["openai"], reports["ollama"])


def cmd_stats(provider: str = None, approach: str = None):
    """Show summary statistics for all experiments."""
    from src.evaluation.experiment_tracker import print_summary, print_comparison_summary

    if approach:
        print_summary(provider=provider, approach=approach)
    elif provider:
        print_summary(provider=provider)
    else:
        # Show overall + comparison if both approaches have data
        print_summary()
        print_comparison_summary()


def cmd_evaluate(json_path: str):
    """Evaluate a previously generated exam paper from JSON."""
    from src.evaluation.report_generator import generate_full_report, save_report
    from src.evaluation.experiment_tracker import log_experiment

    path = Path(json_path)
    if not path.exists():
        print(f"File not found: {json_path}")
        return

    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    exam_paper = data if "questions" in data else data.get("exam_paper", {})
    provider = data.get("llm_provider", "unknown")

    report = generate_full_report(exam_paper, {}, provider)
    saved_path = save_report(report, provider)

    log_experiment(
        report=report,
        provider="re-evaluation",
        model="N/A",
        approach="re-evaluation",
        exam_paper_file=str(path),
        evaluation_file=str(saved_path),
        notes=f"Re-evaluated from {path.name}",
    )


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return

    command = sys.argv[1].lower()

    if command == "ingest":
        cmd_ingest()
    elif command == "generate":
        provider = sys.argv[2] if len(sys.argv) > 2 else "openai"
        cmd_generate(provider)
    elif command == "generate-single":
        provider = sys.argv[2] if len(sys.argv) > 2 else "openai"
        cmd_generate_single(provider)
    elif command == "compare-approaches":
        provider = sys.argv[2] if len(sys.argv) > 2 else "openai"
        cmd_compare_approaches(provider)
    elif command == "compare":
        cmd_compare()
    elif command == "stats":
        # python main.py stats [provider] [approach]
        provider = sys.argv[2] if len(sys.argv) > 2 else None
        approach = sys.argv[3] if len(sys.argv) > 3 else None
        cmd_stats(provider, approach)
    elif command == "evaluate":
        if len(sys.argv) < 3:
            print("Usage: python main.py evaluate <path_to_exam_json>")
            return
        cmd_evaluate(sys.argv[2])
    elif command == "ground-truth":
        from src.evaluation.ground_truth_eval import evaluate_all_generated_papers
        evaluate_all_generated_papers()
    else:
        print(f"Unknown command: {command}")
        print(__doc__)


if __name__ == "__main__":
    main()
