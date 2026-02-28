"""
Agent 3 — Quality Reviewer
Reviews generated questions against academic quality criteria: Bloom's
taxonomy accuracy, mark-appropriateness, clarity, answerability from
lecture content, and structural compliance.
"""
import json
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from src.state import PipelineState
from src.llm_factory import get_llm
from src.config import MARKS_PER_QUESTION, NUM_QUESTIONS, BLOOMS_LEVELS

MAX_REVISIONS = 2


QUALITY_REVIEWER_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """You are a senior academic quality reviewer for university examinations.
You review exam questions for the module "Software Safety and Reliability" 
(SENG 44212, Honours level).

EXAM REQUIREMENTS:
- {num_questions} questions, each worth {marks_per_question} marks
- Total: 100 marks
- Duration: 2 hours
- Bloom's taxonomy levels: {blooms_levels}

REVIEW CRITERIA:
1. **Bloom's Accuracy**: Does each part genuinely test the stated Bloom's level?
   - Remember: recall facts/definitions
   - Understand: explain concepts in own words
   - Apply: use knowledge in new situations
   - Analyze: break down, compare, contrast
   - Evaluate: judge, critique, justify
   - Create: design, propose, construct

2. **Mark Appropriateness**: Is the expected answer depth proportional to marks?
   - 1-3 marks ≈ brief recall, definition, or yes/no with justification
   - 3-5 marks ≈ short explanation, 2-3 key points
   - 5-8 marks ≈ detailed discussion, analysis, 3-5 key points
   - 8-12 marks ≈ in-depth essay, scenario analysis, multiple perspectives
   Mark distribution should VARY (1-12 range). Flag if ALL parts are 4-6 marks.

3. **Sub-part Count**: Each question MUST have 4-5 sub-parts (minimum 4).

4. **No Source References**: Questions must NEVER reference lecture numbers,
   slide numbers, or lecture titles. Flag any question containing "Lecture X",
   "as discussed in", "from Lecture", etc. as REVISE.

5. **Lecturer-Style Phrasing**: Questions should match the lecturer's real style:
   - Primary: "Explain [concept] in detail" (~40% of questions)
   - "What is/are [concept]?" (~15%)
   - "Briefly explain [concept]" (~10%)
   - "How can [method] be used to [goal]?" (~8%)
   - NEVER start with formal Bloom's verbs (Analyze, Evaluate, Create, Synthesize).
   - Questions should reference SPECIFIC named concepts, models, and frameworks.
   - Flag if questions are vague/broad (e.g., "Discuss the importance of...").

6. **Bloom's Distribution**: The paper should be ~50% Understand, ~15% each for
   Remember/Apply/Analyze, and very few (0-2) Evaluate/Create questions.
   Flag papers that force even distribution across all 6 levels.

7. **Answerability**: Can students answer from the course content?

8. **Academic Rigor**: Is the question at Honours level?

9. **Mark Totals**: Each question must total exactly {marks_per_question} marks.

10. **Coverage**: Questions should test different topics (no excessive overlap).

QUESTIONS TO REVIEW:
{questions_json}

CURRENT REVISION: {revision_count} (max allowed: {max_revisions})

OUTPUT FORMAT: Return ONLY a valid JSON object:
{{
  "decision": "APPROVE" or "REVISE",
  "overall_score": <float 0-10>,
  "feedback": [
    {{
      "question_number": <int>,
      "score": <float 0-10>,
      "issues": ["<issue 1>", "<issue 2>"],
      "feedback": "<detailed feedback for revision>"
    }}
  ],
  "summary": "<overall assessment>"
}}

Use "APPROVE" only if overall_score >= 7.0 and all questions score >= 6.0.
Use "REVISE" if any question has critical issues.
If this is revision {max_revisions}, you MUST use "APPROVE" with your feedback.
""",
        ),
        (
            "human",
            "Review these exam questions thoroughly against all criteria.",
        ),
    ]
)


def quality_reviewer_node(state: PipelineState) -> dict:
    """
    LangGraph node: reviews generated questions and decides
    APPROVE or REVISE.
    """
    llm = get_llm(provider=state.get("llm_provider", "openai"), temperature=0.2)
    questions = state.get("generated_questions", [])
    revision_count = state.get("revision_count", 0)

    if not questions:
        return {
            "review_decision": "APPROVE",
            "review_feedback": [],
            "error": "No questions to review.",
        }

    chain = QUALITY_REVIEWER_PROMPT | llm | StrOutputParser()

    result = chain.invoke(
        {
            "num_questions": NUM_QUESTIONS,
            "marks_per_question": MARKS_PER_QUESTION,
            "blooms_levels": ", ".join(BLOOMS_LEVELS),
            "questions_json": json.dumps(questions, indent=2),
            "revision_count": revision_count,
            "max_revisions": MAX_REVISIONS,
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

        review = json.loads(cleaned)
    except json.JSONDecodeError as e:
        print(f"[Quality Reviewer] JSON parse error: {e}")
        # On parse failure, approve to avoid infinite loop
        return {
            "review_decision": "APPROVE",
            "review_feedback": [],
            "revision_count": revision_count,
        }

    decision = review.get("decision", "APPROVE")
    feedback = review.get("feedback", [])
    overall_score = review.get("overall_score", 0)

    # Force approve after max revisions
    if revision_count >= MAX_REVISIONS:
        decision = "APPROVE"

    print(
        f"[Quality Reviewer] Decision: {decision} | "
        f"Score: {overall_score}/10 | Revision: {revision_count}/{MAX_REVISIONS}"
    )

    new_revision_count = revision_count + 1 if decision == "REVISE" else revision_count

    return {
        "review_decision": decision,
        "review_feedback": feedback,
        "revision_count": new_revision_count,
    }
