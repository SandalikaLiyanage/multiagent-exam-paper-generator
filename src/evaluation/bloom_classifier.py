"""
Bloom's Taxonomy Classifier
Classifies exam questions by Bloom's taxonomy level using LLM-based
classification and keyword heuristics.
"""
import json
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from src.llm_factory import get_llm
from src.config import BLOOMS_LEVELS


# Keyword heuristics for Bloom's levels
BLOOM_KEYWORDS = {
    "Remember": [
        "define", "list", "state", "identify", "name", "recall",
        "describe", "label", "recognize", "what is", "what are",
    ],
    "Understand": [
        "explain", "summarize", "paraphrase", "classify", "discuss",
        "interpret", "compare", "contrast", "illustrate", "differentiate",
    ],
    "Apply": [
        "apply", "demonstrate", "calculate", "solve", "use",
        "implement", "show how", "execute", "construct",
    ],
    "Analyze": [
        "analyze", "examine", "compare and contrast", "distinguish",
        "break down", "investigate", "categorize", "relate",
    ],
    "Evaluate": [
        "evaluate", "justify", "assess", "critique", "judge",
        "argue", "defend", "recommend", "prioritize",
    ],
    "Create": [
        "design", "create", "propose", "develop", "formulate",
        "plan", "construct", "compose", "devise", "build",
    ],
}


def classify_bloom_heuristic(question_text: str) -> str:
    """Classify Bloom's level using keyword matching (fast heuristic)."""
    text_lower = question_text.lower()

    # Check from highest to lowest order (prefer higher matches)
    for level in reversed(BLOOMS_LEVELS):
        keywords = BLOOM_KEYWORDS.get(level, [])
        for kw in keywords:
            if kw in text_lower:
                return level

    return "Understand"  # default fallback


def classify_bloom_llm(question_text: str, marks: int, provider: str = "openai") -> dict:
    """
    Use LLM to classify Bloom's taxonomy level with confidence.
    """
    llm = get_llm(provider=provider, temperature=0.0)

    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                """You are an expert in Bloom's taxonomy classification for academic 
exam questions. Classify the following question into ONE Bloom's taxonomy level.

LEVELS:
- Remember: Recall facts, definitions, basic concepts
- Understand: Explain ideas, interpret, summarize
- Apply: Use knowledge in new situations, solve problems
- Analyze: Break down information, find patterns, compare
- Evaluate: Justify decisions, critique, assess, judge
- Create: Design new solutions, propose, construct

Consider:
1. The action verb used in the question
2. The cognitive demand required
3. The mark allocation (higher marks often = higher Bloom's)
4. The depth of thinking required

OUTPUT: Return ONLY a valid JSON:
{{"level": "<level>", "confidence": <float 0-1>, "reasoning": "<brief reason>"}}
""",
            ),
            (
                "human",
                "Question ({marks} marks): {question_text}",
            ),
        ]
    )

    chain = prompt | llm | StrOutputParser()
    result = chain.invoke({"question_text": question_text, "marks": marks})

    try:
        cleaned = result.strip().strip("`").strip()
        if cleaned.startswith("json"):
            cleaned = cleaned[4:].strip()
        return json.loads(cleaned)
    except json.JSONDecodeError:
        return {
            "level": classify_bloom_heuristic(question_text),
            "confidence": 0.5,
            "reasoning": "Fallback to heuristic due to parse error",
        }


def evaluate_bloom_coverage(questions: list[dict]) -> dict:
    """
    Evaluate Bloom's taxonomy distribution across all questions.
    Returns a coverage report.
    """
    bloom_counts = {level: 0 for level in BLOOMS_LEVELS}
    bloom_marks = {level: 0 for level in BLOOMS_LEVELS}
    parts_analysis = []

    for q in questions:
        for part in q.get("parts", []):
            stated_level = part.get("bloom_level", "Understand")
            actual_level = classify_bloom_heuristic(part.get("text", ""))
            marks = part.get("marks", 0)

            bloom_counts[stated_level] = bloom_counts.get(stated_level, 0) + 1
            bloom_marks[stated_level] = bloom_marks.get(stated_level, 0) + marks

            parts_analysis.append(
                {
                    "question": q.get("number", "?"),
                    "part": part.get("part", "?"),
                    "stated_level": stated_level,
                    "heuristic_level": actual_level,
                    "match": stated_level == actual_level,
                    "marks": marks,
                }
            )

    total_parts = len(parts_analysis)
    matches = sum(1 for p in parts_analysis if p["match"])
    accuracy = matches / total_parts if total_parts > 0 else 0

    # Check coverage of lower/mid/higher
    lower = bloom_counts.get("Remember", 0) + bloom_counts.get("Understand", 0)
    mid = bloom_counts.get("Apply", 0) + bloom_counts.get("Analyze", 0)
    higher = bloom_counts.get("Evaluate", 0) + bloom_counts.get("Create", 0)

    return {
        "bloom_counts": bloom_counts,
        "bloom_marks": bloom_marks,
        "accuracy_vs_heuristic": round(accuracy, 3),
        "lower_order_count": lower,
        "mid_order_count": mid,
        "higher_order_count": higher,
        "parts_analysis": parts_analysis,
        "coverage_score": min(10.0, (lower > 0) * 2 + (mid > 0) * 4 + (higher > 0) * 4),
    }
