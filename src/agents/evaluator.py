"""
Agent 5 — Evaluator
Evaluates the generated exam paper against academic quality metrics:
Bloom's taxonomy coverage, topic coverage, structural compliance,
and semantic similarity to past papers.
"""
import json
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from src.state import PipelineState
from src.llm_factory import get_llm
from src.past_paper_loader import (
    get_past_paper_questions,
    get_topic_distribution,
    get_bloom_distribution,
    get_exam_schema,
)
from src.config import BLOOMS_LEVELS, MARKS_PER_QUESTION, NUM_QUESTIONS, TOTAL_MARKS


EVALUATOR_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """You are an expert exam paper evaluator for university-level assessments.
Evaluate the generated exam paper against the following criteria.

REFERENCE EXAM SCHEMA:
{exam_schema}

PAST PAPER BLOOM'S DISTRIBUTION: {past_bloom_dist}
PAST PAPER TOPIC DISTRIBUTION: {past_topic_dist}
PAST PAPER QUESTIONS (for comparison):
{past_paper_questions}

GENERATED EXAM PAPER:
{generated_paper}

EVALUATION CRITERIA (score each 0-10):

1. **Bloom's Taxonomy Coverage** (bloom_coverage_score):
   - Are all 6 levels represented?
   - Is the distribution appropriate for Honours level?
   - Give breakdown per level.

2. **Topic Coverage** (topic_coverage_score):
   - How many distinct lecture topics are covered?
   - Are all major syllabus areas represented?
   - Is there good breadth without superficiality?

3. **Structural Compliance** (structural_score):
   - Exactly {num_questions} questions?
   - Each question totals {marks_per_question} marks?
   - Overall total = {total_marks} marks?
   - Appropriate sub-part structure?

4. **Question Quality** (quality_score):
   - Are questions clear and unambiguous?
   - Do higher-mark questions require deeper thinking?
   - Are scenario-based questions realistic and engaging?
   - Is the difficulty appropriate for the level?

5. **Originality vs Past Papers** (originality_score):
   - Are questions distinct from past papers?
   - Is there creative variation in testing approaches?

6. **Answer Guide Quality** (answer_guide_score):
   - Are answer guides comprehensive enough for marking?
   - Do they align with the question requirements?

OUTPUT FORMAT: Return ONLY a valid JSON object:
{{
  "bloom_coverage": {{
    "Remember": <count>,
    "Understand": <count>,
    "Apply": <count>,
    "Analyze": <count>,
    "Evaluate": <count>,
    "Create": <count>
  }},
  "bloom_coverage_score": <float 0-10>,
  "topic_coverage_score": <float 0-10>,
  "topics_covered": [<list of topics>],
  "structural_score": <float 0-10>,
  "quality_score": <float 0-10>,
  "originality_score": <float 0-10>,
  "answer_guide_score": <float 0-10>,
  "overall_score": <float 0-10>,
  "strengths": ["<strength 1>", "<strength 2>"],
  "weaknesses": ["<weakness 1>", "<weakness 2>"],
  "detailed_feedback": "<comprehensive evaluation paragraph>"
}}
""",
        ),
        (
            "human",
            "Evaluate this exam paper thoroughly and provide detailed scores and feedback.",
        ),
    ]
)


def evaluator_node(state: PipelineState) -> dict:
    """
    LangGraph node: evaluates the assembled exam paper.
    """
    llm = get_llm(provider=state.get("llm_provider", "openai"), temperature=0.1)
    exam_paper = state.get("exam_paper", {})

    if not exam_paper:
        return {"error": "No exam paper to evaluate."}

    # Prepare past paper reference
    past_qs = get_past_paper_questions()
    past_ref_lines = []
    for q in past_qs:
        past_ref_lines.append(
            f"Q{q['question_number']}({q['part']}) [{q['marks']}m, "
            f"{q['bloom_level']}]: {q['text']}"
        )

    chain = EVALUATOR_PROMPT | llm | StrOutputParser()

    result = chain.invoke(
        {
            "exam_schema": json.dumps(get_exam_schema(), indent=2),
            "past_bloom_dist": json.dumps(get_bloom_distribution(), indent=2),
            "past_topic_dist": json.dumps(get_topic_distribution(), indent=2),
            "past_paper_questions": "\n".join(past_ref_lines),
            "generated_paper": json.dumps(exam_paper.get("questions", []), indent=2),
            "num_questions": NUM_QUESTIONS,
            "marks_per_question": MARKS_PER_QUESTION,
            "total_marks": TOTAL_MARKS,
        }
    )

    # Parse JSON
    try:
        cleaned = result.strip()
        if cleaned.startswith("```"):
            cleaned = cleaned.split("\n", 1)[1]
        if cleaned.endswith("```"):
            cleaned = cleaned.rsplit("```", 1)[0]
        cleaned = cleaned.strip()
        if cleaned.startswith("json"):
            cleaned = cleaned[4:].strip()

        evaluation = json.loads(cleaned)
    except json.JSONDecodeError as e:
        print(f"[Evaluator] JSON parse error: {e}")
        evaluation = {
            "error": f"Parse error: {e}",
            "raw_output": result[:1000],
        }

    # Save evaluation
    from src.config import OUTPUTS_DIR
    from datetime import datetime

    provider = state.get("llm_provider", "openai")
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    eval_path = OUTPUTS_DIR / f"evaluation_{provider}_{timestamp}.json"
    with open(eval_path, "w", encoding="utf-8") as f:
        json.dump(evaluation, f, indent=2, ensure_ascii=False)
    print(f"[Evaluator] Evaluation saved to {eval_path}")

    overall = evaluation.get("overall_score", "N/A")
    print(f"[Evaluator] Overall Score: {overall}/10")

    return {"evaluation": evaluation}


def evaluate_paper(exam_paper: dict, provider: str = "openai") -> dict:
    """
    Standalone evaluator — same LLM evaluation as evaluator_node but without
    requiring a LangGraph PipelineState. Use this for single-agent papers.

    Args:
        exam_paper: dict with 'questions' key (normalized to multi-agent format)
        provider: 'openai' or 'ollama'

    Returns:
        dict with evaluation scores (overall_score, quality_score, originality_score, etc.)
    """
    from datetime import datetime

    llm = get_llm(provider=provider, temperature=0.1)

    if not exam_paper or not exam_paper.get("questions"):
        return {"error": "No exam paper to evaluate.", "overall_score": 0}

    past_qs = get_past_paper_questions()
    past_ref_lines = [
        f"Q{q['question_number']}({q['part']}) [{q['marks']}m, "
        f"{q['bloom_level']}]: {q['text']}"
        for q in past_qs
    ]

    chain = EVALUATOR_PROMPT | llm | StrOutputParser()

    result = chain.invoke(
        {
            "exam_schema": json.dumps(get_exam_schema(), indent=2),
            "past_bloom_dist": json.dumps(get_bloom_distribution(), indent=2),
            "past_topic_dist": json.dumps(get_topic_distribution(), indent=2),
            "past_paper_questions": "\n".join(past_ref_lines),
            "generated_paper": json.dumps(exam_paper.get("questions", []), indent=2),
            "num_questions": NUM_QUESTIONS,
            "marks_per_question": MARKS_PER_QUESTION,
            "total_marks": TOTAL_MARKS,
        }
    )

    try:
        cleaned = result.strip()
        if cleaned.startswith("```"):
            cleaned = cleaned.split("\n", 1)[1]
        if cleaned.endswith("```"):
            cleaned = cleaned.rsplit("```", 1)[0]
        cleaned = cleaned.strip()
        if cleaned.startswith("json"):
            cleaned = cleaned[4:].strip()
        evaluation = json.loads(cleaned)
    except json.JSONDecodeError as e:
        print(f"[Evaluator] JSON parse error: {e}")
        evaluation = {
            "error": f"Parse error: {e}",
            "raw_output": result[:1000],
            "overall_score": 0,
            "quality_score": 0,
            "originality_score": 0,
        }

    from src.config import OUTPUTS_DIR

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    eval_path = OUTPUTS_DIR / f"evaluation_{provider}_single_{timestamp}.json"
    with open(eval_path, "w", encoding="utf-8") as f:
        json.dump(evaluation, f, indent=2, ensure_ascii=False)
    print(f"[Evaluator] Single-agent evaluation saved to {eval_path}")

    overall = evaluation.get("overall_score", "N/A")
    print(f"[Evaluator] Single-Agent Overall Score: {overall}/10")

    return evaluation
