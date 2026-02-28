"""
LLM Comparison Runner: runs the full pipeline with both GPT-4o and
Llama 3 70B, then compares results side-by-side.
"""
import json
from datetime import datetime
from pathlib import Path

from src.agents.graph import run_pipeline
from src.config import OUTPUTS_DIR


def run_comparison():
    """
    Run the exam generation pipeline with both LLMs and produce
    a comparison report.
    """
    print("\n" + "=" * 70)
    print("  DUAL-LLM COMPARISON RUN")
    print("=" * 70)

    results = {}

    # ── Run with GPT-4o ──────────────────────────────────────────────────
    print("\n\n>>> RUNNING WITH GPT-4o (OpenAI) <<<\n")
    try:
        results["openai"] = run_pipeline(provider="openai")
    except Exception as e:
        print(f"OpenAI pipeline error: {e}")
        results["openai"] = {"error": str(e)}

    # ── Run with Llama 3 70B ─────────────────────────────────────────────
    print("\n\n>>> RUNNING WITH Llama 3 70B (Ollama) <<<\n")
    try:
        results["ollama"] = run_pipeline(provider="ollama")
    except Exception as e:
        print(f"Ollama pipeline error: {e}")
        results["ollama"] = {"error": str(e)}

    # ── Generate comparison report ───────────────────────────────────────
    report = _generate_comparison_report(results)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_path = OUTPUTS_DIR / f"comparison_report_{timestamp}.txt"
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(report)

    json_path = OUTPUTS_DIR / f"comparison_data_{timestamp}.json"
    with open(json_path, "w", encoding="utf-8") as f:
        # Serialize what we can
        serializable = {}
        for provider, result in results.items():
            if isinstance(result, dict):
                serializable[provider] = {
                    k: v for k, v in result.items()
                    if isinstance(v, (str, int, float, bool, list, dict, type(None)))
                }
            else:
                serializable[provider] = str(result)
        json.dump(serializable, f, indent=2, ensure_ascii=False, default=str)

    print(f"\nComparison report saved to {report_path}")
    print(f"Comparison data saved to {json_path}")

    return results


def _generate_comparison_report(results: dict) -> str:
    """Build a human-readable comparison report."""
    lines = [
        "=" * 70,
        "  EXAM GENERATION — LLM COMPARISON REPORT",
        f"  Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "=" * 70,
        "",
    ]

    for provider in ["openai", "ollama"]:
        label = "GPT-4o (OpenAI)" if provider == "openai" else "Llama 3 70B (Ollama)"
        result = results.get(provider, {})

        lines.append(f"\n{'─' * 70}")
        lines.append(f"  {label}")
        lines.append(f"{'─' * 70}")

        if "error" in result and isinstance(result["error"], str):
            lines.append(f"  ERROR: {result['error']}")
            continue

        # Evaluation scores
        evaluation = result.get("evaluation", {})
        if evaluation:
            lines.append(f"\n  EVALUATION SCORES:")
            for key in [
                "bloom_coverage_score",
                "topic_coverage_score",
                "structural_score",
                "quality_score",
                "originality_score",
                "answer_guide_score",
                "overall_score",
            ]:
                score = evaluation.get(key, "N/A")
                lines.append(f"    {key:30s}: {score}/10")

            lines.append(f"\n  STRENGTHS:")
            for s in evaluation.get("strengths", []):
                lines.append(f"    + {s}")

            lines.append(f"\n  WEAKNESSES:")
            for w in evaluation.get("weaknesses", []):
                lines.append(f"    - {w}")

            feedback = evaluation.get("detailed_feedback", "")
            if feedback:
                lines.append(f"\n  DETAILED FEEDBACK:")
                lines.append(f"    {feedback}")
        else:
            lines.append("  No evaluation data available.")

    # Side-by-side summary
    openai_eval = results.get("openai", {}).get("evaluation", {})
    ollama_eval = results.get("ollama", {}).get("evaluation", {})

    if openai_eval and ollama_eval:
        lines.append(f"\n\n{'=' * 70}")
        lines.append("  SIDE-BY-SIDE COMPARISON")
        lines.append(f"{'=' * 70}")
        lines.append(f"\n  {'Metric':<30s} {'GPT-4o':>10s} {'Llama 3':>10s} {'Delta':>10s}")
        lines.append(f"  {'─' * 60}")

        for key in [
            "bloom_coverage_score",
            "topic_coverage_score",
            "structural_score",
            "quality_score",
            "originality_score",
            "answer_guide_score",
            "overall_score",
        ]:
            gpt_score = openai_eval.get(key, 0)
            llama_score = ollama_eval.get(key, 0)
            try:
                delta = float(gpt_score) - float(llama_score)
                lines.append(
                    f"  {key:<30s} {gpt_score:>10} {llama_score:>10} {delta:>+10.1f}"
                )
            except (TypeError, ValueError):
                lines.append(
                    f"  {key:<30s} {gpt_score!s:>10} {llama_score!s:>10} {'N/A':>10}"
                )

    lines.append(f"\n{'=' * 70}")
    lines.append("END OF REPORT")
    lines.append(f"{'=' * 70}")

    return "\n".join(lines)


def run_single(provider: str = "openai"):
    """Run the pipeline with a single LLM provider."""
    print(f"\n>>> Running with {provider.upper()} <<<\n")
    result = run_pipeline(provider=provider)
    return result


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == "--compare":
        run_comparison()
    elif len(sys.argv) > 1:
        run_single(provider=sys.argv[1])
    else:
        run_single(provider="openai")
