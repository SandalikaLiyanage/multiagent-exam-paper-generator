"""
Ground Truth Evaluation — Compares generated exam papers against
a real held-out exam paper (e.g., 2023/2024) that was NOT used
during generation.

This provides the strongest evidence of quality:
- Structural similarity to a real, unseen paper
- Topic overlap with what the real examiner chose
- Bloom's distribution match
- ROUGE / semantic similarity at question level

Usage:
    python -m src.evaluation.ground_truth_eval
"""
import json
import statistics
from pathlib import Path
from typing import Optional

from src.config import OUTPUTS_DIR

# ═══════════════════════════════════════════════════════════════════════════════
# ENTER THE 2023/2024 REAL EXAM PAPER HERE (ground truth)
# This paper was NOT used in RAG or past paper reference — held out on purpose.
# ═══════════════════════════════════════════════════════════════════════════════

GROUND_TRUTH_PAPER = {
    "year": "2023/2024",
    "total_marks": 100,
    "num_questions": 5,
    "marks_per_question": 20,
    "questions": [
        # ── QUESTION 1 ──
        {
            "question_number": 1,
            "total_marks": 20,
            "parts": [
                {
                    "part": "a",
                    "marks": 10,
                    "bloom_level": "Understand",
                    "topic": "Dependability properties",
                    "text": "Explain five (05) dependability properties."
                },
                {
                    "part": "b",
                    "marks": 5,
                    "bloom_level": "Understand",
                    "topic": "Software dependability",
                    "text": "What is software dependability and how can software achieve it?"
                },
                {
                    "part": "c",
                    "marks": 5,
                    "bloom_level": "Analyze",
                    "topic": "Cost vs Dependability",
                    "text": "Explain and justify the following graph showing how Cost increases exponentially as Dependability moves from Low to High/Very High."
                },
            ]
        },
        # ── QUESTION 2 ──
        {
            "question_number": 2,
            "total_marks": 20,
            "parts": [
                {
                    "part": "a",
                    "marks": 3,
                    "bloom_level": "Understand",
                    "topic": "Sociotechnical systems",
                    "text": "Explain the two (02) elements of socio-technical systems."
                },
                {
                    "part": "b",
                    "marks": 7,
                    "bloom_level": "Understand",
                    "topic": "Sociotechnical system layers",
                    "text": "How many layers are there in socio-technical systems? Explain three (03) layers."
                },
                {
                    "part": "c",
                    "marks": 5,
                    "bloom_level": "Understand",
                    "topic": "Regulations and compliance",
                    "text": "In software safety and reliability, why are regulations and compliance considered important? Explain in detail."
                },
                {
                    "part": "d",
                    "marks": 5,
                    "bloom_level": "Understand",
                    "topic": "Redundancy and diversity",
                    "text": "Explain redundancy and diversity in detail."
                },
            ]
        },
        # ── QUESTION 3 ──
        {
            "question_number": 3,
            "total_marks": 20,
            "parts": [
                {
                    "part": "a",
                    "marks": 5,
                    "bloom_level": "Understand",
                    "topic": "Dependable processes",
                    "text": "What are dependable processes and explain three (03) attributes of them?"
                },
                {
                    "part": "b",
                    "marks": 3,
                    "bloom_level": "Remember",
                    "topic": "Dependable processes objectives",
                    "text": "What is the main object of dependable processes?"
                },
                {
                    "part": "c",
                    "marks": 8,
                    "bloom_level": "Understand",
                    "topic": "Dependable process activities",
                    "text": "Explain four (04) activities of dependable processes."
                },
                {
                    "part": "d",
                    "marks": 4,
                    "bloom_level": "Understand",
                    "topic": "Dependable process characteristics",
                    "text": "Explain two (02) characteristics of dependable processes."
                },
            ]
        },
        # ── QUESTION 4 ──
        {
            "question_number": 4,
            "total_marks": 20,
            "parts": [
                {
                    "part": "a",
                    "marks": 4,
                    "bloom_level": "Understand",
                    "topic": "Formal methods",
                    "text": "Explain two (02) formal approaches."
                },
                {
                    "part": "b",
                    "marks": 2,
                    "bloom_level": "Remember",
                    "topic": "Formal methods advantages",
                    "text": "Explain the advantages of formal methods."
                },
                {
                    "part": "c",
                    "marks": 5,
                    "bloom_level": "Understand",
                    "topic": "Fault-Error-Failure model",
                    "text": "Explain the fault-error-failure model in detail."
                },
                {
                    "part": "d",
                    "marks": 5,
                    "bloom_level": "Apply",
                    "topic": "Fault tolerance and reliability",
                    "text": "How can fault avoidance, fault detection, correction, and fault tolerance be used to improve software reliability?"
                },
                {
                    "part": "e",
                    "marks": 4,
                    "bloom_level": "Understand",
                    "topic": "Availability and reliability",
                    "text": "Explain availability and reliability in detail."
                },
            ]
        },
        # ── QUESTION 5 ──
        {
            "question_number": 5,
            "total_marks": 20,
            "parts": [
                {
                    "part": "a",
                    "marks": 3,
                    "bloom_level": "Remember",
                    "topic": "Protection systems",
                    "text": "What is a protection system in fault-tolerant systems?"
                },
                {
                    "part": "b",
                    "marks": 5,
                    "bloom_level": "Remember",
                    "topic": "Fault reduction guidelines",
                    "text": "State five (05) out of the 8 universal guidelines to reduce faults in the system."
                },
                {
                    "part": "c",
                    "marks": 4,
                    "bloom_level": "Understand",
                    "topic": "Safety-critical systems",
                    "text": "What is a safety-critical system and what are the two classes of it?"
                },
                {
                    "part": "d",
                    "marks": 2,
                    "bloom_level": "Remember",
                    "topic": "Hazards and accidents",
                    "text": "What is a hazard and what is an accident?"
                },
                {
                    "part": "e",
                    "marks": 6,
                    "bloom_level": "Understand",
                    "topic": "Hazard analysis process",
                    "text": "Explain the following process: Hazard identification, Hazard assessment, Hazard analysis, and Risk reduction, including the associated elements of Hazard register, Hazard probability and acceptance, Fault tree analysis, and Safety requirements."
                },
            ]
        },
    ],
}


def _flatten_parts(paper_questions: list[dict]) -> list[dict]:
    """Flatten questions into a list of individual parts."""
    parts = []
    for q in paper_questions:
        for p in q.get("parts", []):
            parts.append({
                "question_number": q.get("question_number", q.get("number", 0)),
                "part": p.get("part", p.get("part_label", "")),
                "marks": p.get("marks", 0),
                "bloom_level": p.get("bloom_level", ""),
                "topic": p.get("topic", ""),
                "text": p.get("text", p.get("question_text", "")),
            })
    return parts


def structural_comparison(generated_paper: dict) -> dict:
    """Compare structural properties of generated vs ground truth paper."""
    gt = GROUND_TRUTH_PAPER
    gen_questions = generated_paper.get("questions", [])

    gt_parts = _flatten_parts(gt["questions"])
    gen_parts = _flatten_parts(gen_questions)

    # Question count
    gt_q_count = len(gt["questions"])
    gen_q_count = len(gen_questions)

    # Parts per question
    gt_parts_per_q = [len(q.get("parts", [])) for q in gt["questions"]]
    gen_parts_per_q = [len(q.get("parts", [])) for q in gen_questions]

    # Mark distributions
    gt_mark_dist = sorted([p["marks"] for p in gt_parts])
    gen_mark_dist = sorted([p["marks"] for p in gen_parts])

    # Bloom's distribution
    gt_bloom = {}
    for p in gt_parts:
        lvl = p["bloom_level"]
        gt_bloom[lvl] = gt_bloom.get(lvl, 0) + 1

    gen_bloom = {}
    for p in gen_parts:
        lvl = p["bloom_level"]
        gen_bloom[lvl] = gen_bloom.get(lvl, 0) + 1

    # Topic overlap
    gt_topics = set(p["topic"].lower().strip() for p in gt_parts if p["topic"])
    gen_topics = set(p["topic"].lower().strip() for p in gen_parts if p["topic"])
    topic_overlap = gt_topics & gen_topics
    topic_jaccard = len(topic_overlap) / len(gt_topics | gen_topics) if (gt_topics | gen_topics) else 0

    return {
        "question_count_match": gen_q_count == gt_q_count,
        "gt_question_count": gt_q_count,
        "gen_question_count": gen_q_count,
        "gt_parts_per_question": gt_parts_per_q,
        "gen_parts_per_question": gen_parts_per_q,
        "avg_parts_match": abs(
            statistics.mean(gt_parts_per_q) - statistics.mean(gen_parts_per_q)
        ) if gen_parts_per_q else float("inf"),
        "gt_mark_distribution": gt_mark_dist,
        "gen_mark_distribution": gen_mark_dist,
        "gt_bloom_distribution": gt_bloom,
        "gen_bloom_distribution": gen_bloom,
        "topic_jaccard_similarity": round(topic_jaccard, 4),
        "gt_topics": sorted(gt_topics),
        "gen_topics": sorted(gen_topics),
        "overlapping_topics": sorted(topic_overlap),
    }


def question_level_similarity(generated_paper: dict) -> dict:
    """Compute ROUGE and semantic similarity between generated and ground truth questions."""
    try:
        from rouge_score import rouge_scorer
    except ImportError:
        return {"error": "Install rouge-score: pip install rouge-score"}

    try:
        from sentence_transformers import SentenceTransformer, util
        embed_model = SentenceTransformer("all-MiniLM-L6-v2")
        has_embeddings = True
    except ImportError:
        has_embeddings = False

    scorer = rouge_scorer.RougeScorer(["rouge1", "rouge2", "rougeL"], use_stemmer=True)

    gt_parts = _flatten_parts(GROUND_TRUTH_PAPER["questions"])
    gen_parts = _flatten_parts(generated_paper.get("questions", []))

    gt_texts = [p["text"] for p in gt_parts]
    gen_texts = [p["text"] for p in gen_parts]

    if not gt_texts or not gen_texts:
        return {"error": "No questions to compare"}

    # ROUGE scores — compare each generated question to its closest ground truth match
    rouge_scores = {"rouge1": [], "rouge2": [], "rougeL": []}

    for gen_text in gen_texts:
        best_r1, best_r2, best_rl = 0, 0, 0
        for gt_text in gt_texts:
            scores = scorer.score(gt_text, gen_text)
            best_r1 = max(best_r1, scores["rouge1"].fmeasure)
            best_r2 = max(best_r2, scores["rouge2"].fmeasure)
            best_rl = max(best_rl, scores["rougeL"].fmeasure)
        rouge_scores["rouge1"].append(best_r1)
        rouge_scores["rouge2"].append(best_r2)
        rouge_scores["rougeL"].append(best_rl)

    result = {
        "avg_rouge1": round(statistics.mean(rouge_scores["rouge1"]), 4),
        "avg_rouge2": round(statistics.mean(rouge_scores["rouge2"]), 4),
        "avg_rougeL": round(statistics.mean(rouge_scores["rougeL"]), 4),
    }

    # Semantic similarity
    if has_embeddings:
        gt_embeddings = embed_model.encode(gt_texts)
        gen_embeddings = embed_model.encode(gen_texts)

        # Best-match semantic similarity for each generated question
        sim_scores = []
        for gen_emb in gen_embeddings:
            sims = util.cos_sim(gen_emb, gt_embeddings)[0]
            sim_scores.append(float(sims.max()))

        result["avg_semantic_similarity"] = round(statistics.mean(sim_scores), 4)
        result["max_semantic_similarity"] = round(max(sim_scores), 4)
        result["min_semantic_similarity"] = round(min(sim_scores), 4)

    return result


def bloom_distribution_distance(generated_paper: dict) -> dict:
    """
    Compare Bloom's distribution between generated and ground truth.
    Lower distance = better match to real examiner's cognitive level preferences.
    """
    gt_parts = _flatten_parts(GROUND_TRUTH_PAPER["questions"])
    gen_parts = _flatten_parts(generated_paper.get("questions", []))

    all_levels = ["Remember", "Understand", "Apply", "Analyze", "Evaluate", "Create"]

    gt_total = len(gt_parts) or 1
    gen_total = len(gen_parts) or 1

    gt_dist = {lvl: sum(1 for p in gt_parts if p["bloom_level"] == lvl) / gt_total for lvl in all_levels}
    gen_dist = {lvl: sum(1 for p in gen_parts if p["bloom_level"] == lvl) / gen_total for lvl in all_levels}

    # L1 distance (Manhattan distance between distributions)
    l1_distance = sum(abs(gt_dist[lvl] - gen_dist[lvl]) for lvl in all_levels)

    return {
        "gt_bloom_proportions": {k: round(v, 3) for k, v in gt_dist.items()},
        "gen_bloom_proportions": {k: round(v, 3) for k, v in gen_dist.items()},
        "bloom_l1_distance": round(l1_distance, 4),
        "bloom_match_score": round(1 - l1_distance / 2, 4),  # normalized 0-1
    }


def full_ground_truth_evaluation(generated_paper: dict, label: str = "") -> dict:
    """
    Run all ground truth comparisons and return a comprehensive report.
    """
    if not GROUND_TRUTH_PAPER["questions"]:
        return {
            "error": "Ground truth paper not entered yet. "
                     "Edit src/evaluation/ground_truth_eval.py and fill in GROUND_TRUTH_PAPER."
        }

    structural = structural_comparison(generated_paper)
    similarity = question_level_similarity(generated_paper)
    bloom = bloom_distribution_distance(generated_paper)

    report = {
        "label": label,
        "ground_truth_year": GROUND_TRUTH_PAPER["year"],
        "structural_comparison": structural,
        "question_similarity": similarity,
        "bloom_distribution": bloom,
        "summary_scores": {
            "topic_jaccard": structural["topic_jaccard_similarity"],
            "bloom_match": bloom["bloom_match_score"],
            "avg_rouge1": similarity.get("avg_rouge1", 0),
            "avg_rougeL": similarity.get("avg_rougeL", 0),
            "avg_semantic_similarity": similarity.get("avg_semantic_similarity", 0),
        },
    }

    return report


def evaluate_all_generated_papers():
    """Find all generated papers and compare each to ground truth."""
    if not GROUND_TRUTH_PAPER["questions"]:
        print("\n  Ground truth paper not entered yet!")
        print("  Edit: src/evaluation/ground_truth_eval.py")
        print("  Fill in GROUND_TRUTH_PAPER with the 2023/2024 exam paper questions.\n")
        return

    json_files = sorted(OUTPUTS_DIR.glob("exam_data_*.json"))

    if not json_files:
        print("  No generated exam papers found in data/outputs/")
        return

    print(f"\n{'='*70}")
    print(f"  GROUND TRUTH EVALUATION vs {GROUND_TRUTH_PAPER['year']} PAPER")
    print(f"{'='*70}")

    all_reports = []

    for json_file in json_files:
        with open(json_file, "r", encoding="utf-8") as f:
            paper = json.load(f)

        label = json_file.stem
        report = full_ground_truth_evaluation(paper, label)
        all_reports.append(report)

        scores = report["summary_scores"]
        print(f"\n  {label}:")
        print(f"    Topic Jaccard:      {scores['topic_jaccard']:.4f}")
        print(f"    Bloom Match:        {scores['bloom_match']:.4f}")
        print(f"    ROUGE-1:            {scores['avg_rouge1']:.4f}")
        print(f"    ROUGE-L:            {scores['avg_rougeL']:.4f}")
        print(f"    Semantic Similarity: {scores['avg_semantic_similarity']:.4f}")

    # Save all reports
    out_path = OUTPUTS_DIR / "ground_truth_evaluation.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(all_reports, f, indent=2, ensure_ascii=False)

    print(f"\n  Full report saved to: {out_path}")
    print(f"{'='*70}\n")


if __name__ == "__main__":
    evaluate_all_generated_papers()
