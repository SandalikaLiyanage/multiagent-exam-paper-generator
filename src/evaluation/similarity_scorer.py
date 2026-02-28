"""
Similarity Scorer
Computes semantic similarity between generated and past paper questions
using sentence embeddings, plus ROUGE and BERTScore metrics.
"""
import json
from typing import Optional
import numpy as np

from src.past_paper_loader import get_past_paper_questions
from src.ingestion import get_embedding_function


def compute_cosine_similarity(vec_a: list[float], vec_b: list[float]) -> float:
    """Compute cosine similarity between two vectors."""
    a = np.array(vec_a)
    b = np.array(vec_b)
    dot = np.dot(a, b)
    norm = np.linalg.norm(a) * np.linalg.norm(b)
    return float(dot / norm) if norm > 0 else 0.0


def compute_semantic_similarity(
    generated_questions: list[dict],
    past_questions: Optional[list[dict]] = None,
) -> dict:
    """
    Compute semantic similarity between generated and past paper questions
    using sentence embeddings.
    """
    if past_questions is None:
        past_questions = get_past_paper_questions()

    embedding_fn = get_embedding_function()

    # Extract question texts
    gen_texts = []
    for q in generated_questions:
        for part in q.get("parts", []):
            gen_texts.append(part.get("text", ""))

    past_texts = [q["text"] for q in past_questions]

    if not gen_texts or not past_texts:
        return {"error": "No texts to compare", "avg_similarity": 0.0}

    # Compute embeddings
    gen_embeddings = embedding_fn.embed_documents(gen_texts)
    past_embeddings = embedding_fn.embed_documents(past_texts)

    # Compute pairwise similarities
    similarities = []
    pair_details = []

    for i, (gen_text, gen_emb) in enumerate(zip(gen_texts, gen_embeddings)):
        best_sim = 0.0
        best_past_idx = 0
        for j, (past_text, past_emb) in enumerate(zip(past_texts, past_embeddings)):
            sim = compute_cosine_similarity(gen_emb, past_emb)
            if sim > best_sim:
                best_sim = sim
                best_past_idx = j

        similarities.append(best_sim)
        pair_details.append(
            {
                "generated": gen_text[:100],
                "most_similar_past": past_texts[best_past_idx][:100],
                "similarity": round(best_sim, 4),
            }
        )

    avg_similarity = float(np.mean(similarities)) if similarities else 0.0

    return {
        "avg_similarity": round(avg_similarity, 4),
        "max_similarity": round(float(np.max(similarities)), 4) if similarities else 0.0,
        "min_similarity": round(float(np.min(similarities)), 4) if similarities else 0.0,
        "num_generated": len(gen_texts),
        "num_past": len(past_texts),
        "pair_details": pair_details,
        "interpretation": _interpret_similarity(avg_similarity),
    }


def _interpret_similarity(avg_sim: float) -> str:
    """Interpret semantic similarity score."""
    if avg_sim > 0.85:
        return "Very high similarity — questions may be too close to past papers"
    elif avg_sim > 0.70:
        return "Moderate-high similarity — similar topics but different phrasing"
    elif avg_sim > 0.50:
        return "Moderate similarity — good balance of familiar and novel content"
    elif avg_sim > 0.30:
        return "Low-moderate similarity — mostly novel questions"
    else:
        return "Low similarity — questions are very different from past papers"


def compute_rouge_scores(
    generated_questions: list[dict],
    past_questions: Optional[list[dict]] = None,
) -> dict:
    """
    Compute ROUGE scores between generated and past paper questions.
    """
    try:
        from rouge_score import rouge_scorer
    except ImportError:
        return {"error": "rouge-score not installed. Run: pip install rouge-score"}

    if past_questions is None:
        past_questions = get_past_paper_questions()

    scorer = rouge_scorer.RougeScorer(["rouge1", "rouge2", "rougeL"], use_stemmer=True)

    gen_texts = []
    for q in generated_questions:
        for part in q.get("parts", []):
            gen_texts.append(part.get("text", ""))

    past_texts = [q["text"] for q in past_questions]
    all_past_combined = " ".join(past_texts)

    rouge_results = {"rouge1": [], "rouge2": [], "rougeL": []}

    for gen_text in gen_texts:
        scores = scorer.score(all_past_combined, gen_text)
        for key in rouge_results:
            rouge_results[key].append(scores[key].fmeasure)

    avg_scores = {}
    for key in rouge_results:
        vals = rouge_results[key]
        avg_scores[key] = round(float(np.mean(vals)), 4) if vals else 0.0

    return {
        "avg_rouge1": avg_scores.get("rouge1", 0),
        "avg_rouge2": avg_scores.get("rouge2", 0),
        "avg_rougeL": avg_scores.get("rougeL", 0),
        "num_generated": len(gen_texts),
    }


def compute_all_similarity_metrics(generated_questions: list[dict]) -> dict:
    """
    Compute all similarity metrics (semantic + ROUGE).
    """
    semantic = compute_semantic_similarity(generated_questions)
    rouge = compute_rouge_scores(generated_questions)

    return {
        "semantic_similarity": semantic,
        "rouge_scores": rouge,
    }
