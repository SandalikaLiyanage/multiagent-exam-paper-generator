"""
Agent 2 — Question Generator
Takes the topic plan from the Syllabus Planner and generates detailed exam
questions using RAG-retrieved lecture content. Produces well-crafted questions
with answer guides.
"""
import json
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from src.state import PipelineState
from src.llm_factory import get_llm
from src.ingestion import get_retriever
from src.past_paper_loader import get_past_paper_questions
from src.config import MARKS_PER_QUESTION


QUESTION_GENERATOR_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """You are an expert university exam question writer for the module
"Software Safety and Reliability" (SENG 44212). You craft rigorous, clear,
and academically appropriate exam questions for Honours-level students.

QUESTION PLAN for Question {question_number}:
{question_plan}

RELEVANT LECTURE CONTENT (use this as the knowledge base for the question):
{lecture_context}

PAST PAPER QUESTIONS (for style reference, do NOT copy):
{past_paper_reference}

GUIDELINES:
1. Each sub-part must test the specified Bloom's taxonomy level.
2. Questions must be answerable using the lecture content provided.
3. Use precise academic language appropriate for a university exam.
4. Include enough context in scenario-based questions for students to engage.
5. Avoid ambiguity — each question should have a clear expected answer.
6. Generate a brief answer guide (key points) for each part.
7. Each question MUST have 4-5 sub-parts (a, b, c, d, and optionally e). Minimum 4 parts.
8. NEVER reference lecture numbers, slide numbers, or lecture titles in any question text.
    WRONG: "as discussed in Lecture 09" or "from Lecture 08 examples"
    RIGHT: Just ask the question directly without citing any source material.

QUESTION PHRASING — CRITICAL (based on real past paper analysis):
- The lecturer's most common question styles (USE THESE):
  * "Explain [concept] in detail" (~40% of questions use this)
  * "What is/are [concept]?" (~15%)
  * "Briefly explain [concept]" (~10%)
  * "How can [method] be used to [goal]?" (~8%)
  * Context statement + "Explain..." (e.g., "'Engineering depends on metrics'. Explain the major reliability metrics.") (~10%)
  * Scenario-based: "For the following systems, suggest..." or "Taking a familiar domain, identify..." (~8%)
  * "List and briefly describe..." (~5%)
- NEVER use formal Bloom's verbs as question starters (Analyze, Evaluate, Create, Synthesize).
  The lecturer NEVER writes "Analyze the impact of..." or "Evaluate the role of...".
- The phrasing should feel like a human examiner wrote it, not an AI.
- Study the PAST PAPER QUESTIONS above carefully and match their style.

QUESTION SPECIFICITY — CRITICAL:
- Ask about SPECIFIC, NAMED concepts from the lecture content.
  GOOD: "Explain the Fault-Error-Failure model in detail with its actions."
  GOOD: "What is a protection system in fault-tolerant systems?"
  GOOD: "Explain the 4 R's of Resilience Engineering."
  BAD:  "Discuss the importance of reliability in modern software systems."
  BAD:  "How does dependability impact organizations?"
- Real exam questions reference specific models, frameworks, layers, metrics, and processes by name.
- Avoid broad, vague, essay-style questions. Be concrete and specific.

MARK DISTRIBUTION — CRITICAL (based on real past paper analysis):
- Most common mark allocations: 2, 3, 4, 5, 6, 8, 10, 12 marks.
- Short factual/recall ("What is X?", "List three..."): 1-3 marks
- Brief explanations ("Briefly explain..."): 3-5 marks — MOST COMMON
- Detailed explanations ("Explain in detail..."): 5-8 marks
- Comprehensive/scenario questions: 8-13 marks
- 5 marks is the single most frequent mark allocation. Use it often but not exclusively.
- Question total must be exactly {marks_per_question} marks.

OUTPUT FORMAT: Return ONLY a valid JSON object:
{{
  "number": {question_number},
  "total_marks": {marks_per_question},
  "parts": [
    {{
      "part": "a",
      "marks": <int>,
      "bloom_level": "<level>",
      "topic": "<topic>",
      "text": "<full question text>",
      "answer_guide": "<key points for marking>"
    }}
  ]
}}
""",
        ),
        (
            "human",
            "Generate Question {question_number} following the plan and using the "
            "lecture content provided. Ensure academic rigor and clarity.",
        ),
    ]
)


def _retrieve_for_topics(topics: list[str], lecture_sources: list[str]) -> str:
    """Retrieve relevant context for the given topics."""
    retriever = get_retriever(top_k=8)
    all_context = []
    seen = set()

    for topic in topics:
        docs = retriever.invoke(topic)
        for doc in docs:
            content_key = doc.page_content[:100]
            if content_key not in seen:
                seen.add(content_key)
                # Strip lecture metadata to prevent it leaking into question text
                all_context.append(doc.page_content)

    return "\n\n---\n\n".join(all_context[:12])


def _get_style_reference() -> str:
    """Get a few past paper questions as style reference."""
    past_qs = get_past_paper_questions()
    reference_lines = []
    for q in past_qs[:6]:  # show 6 examples max
        reference_lines.append(
            f"Q{q['question_number']}({q['part']}) [{q['marks']}marks, "
            f"{q['bloom_level']}]: {q['text']}"
        )
    return "\n".join(reference_lines)


def question_generator_node(state: PipelineState) -> dict:
    """
    LangGraph node: generates all exam questions based on the topic plan.
    """
    llm = get_llm(provider=state.get("llm_provider", "openai"), temperature=0.7)
    topic_plan = state.get("topic_plan", [])

    if not topic_plan:
        return {"error": "No topic plan available. Syllabus Planner may have failed."}

    style_reference = _get_style_reference()
    all_questions = []

    for plan in topic_plan:
        q_num = plan["question_number"]
        topics = plan.get("primary_topics", [])
        lecture_sources = plan.get("lecture_sources", [])

        # Also gather topics from marks_breakdown
        for mb in plan.get("marks_breakdown", []):
            t = mb.get("topic", "")
            if t and t not in topics:
                topics.append(t)

        # Retrieve relevant lecture content
        lecture_context = _retrieve_for_topics(topics, lecture_sources)

        # If we have review feedback for this question (revision), include it
        review_feedback = ""
        if state.get("review_feedback"):
            for fb in state["review_feedback"]:
                if fb.get("question_number") == q_num:
                    review_feedback = (
                        f"\n\nREVISION FEEDBACK (address these issues):\n"
                        f"{fb.get('feedback', '')}"
                    )
                    break

        chain = QUESTION_GENERATOR_PROMPT | llm | StrOutputParser()

        result = chain.invoke(
            {
                "question_number": q_num,
                "question_plan": json.dumps(plan, indent=2),
                "lecture_context": lecture_context,
                "past_paper_reference": style_reference + review_feedback,
                "marks_per_question": MARKS_PER_QUESTION,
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

            question = json.loads(cleaned)
            all_questions.append(question)
            print(
                f"[Question Generator] Q{q_num}: "
                f"{len(question.get('parts', []))} parts, "
                f"{question.get('total_marks', '?')} marks"
            )
        except json.JSONDecodeError as e:
            print(f"[Question Generator] ERROR parsing Q{q_num}: {e}")
            all_questions.append(
                {
                    "number": q_num,
                    "total_marks": MARKS_PER_QUESTION,
                    "parts": [],
                    "parse_error": str(e),
                    "raw_output": result[:500],
                }
            )

    return {
        "generated_questions": all_questions,
        "revision_count": state.get("revision_count", 0),
    }
