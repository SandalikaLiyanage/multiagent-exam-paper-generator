"""
Single-Agent Baseline — Generates an exam paper with ONE LLM call.
Used as the control group to compare against the multi-agent pipeline.

This baseline uses the same RAG retrieval and past paper reference but
sends everything in a single prompt without planning, review, or assembly agents.
"""
import json
from datetime import datetime

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from src.llm_factory import get_llm
from src.ingestion import get_retriever
from src.past_paper_loader import get_exam_schema, get_past_paper_questions
from src.config import (
    NUM_QUESTIONS,
    MARKS_PER_QUESTION,
    EXAM_DURATION,
    MODULE_CODE,
    MODULE_NAME,
    UNIVERSITY,
    FACULTY,
    DEGREE,
)


SINGLE_AGENT_PROMPT = ChatPromptTemplate.from_messages([
    ("system", """You are a university exam paper generator for the module 
{module_code} — {module_name}, {university}.

Generate a COMPLETE exam paper with {num_questions} questions, each worth {marks_per_question} marks.
Total: {total_marks} marks, Duration: {duration}.

REQUIREMENTS:
1. Each question MUST have 4-5 sub-parts (a, b, c, d, and optionally e) with individual mark allocations
2. Sub-part marks must sum to exactly {marks_per_question} per question
3. Cover different topics from the lecture content provided
4. Bloom's taxonomy distribution should MATCH REAL EXAM PATTERNS:
   - ~50% Understand, ~15% Remember, ~15% Apply, ~15% Analyze
   - Use Evaluate and Create SPARINGLY (0-2 parts total)
   - This lecturer heavily favors Understand-level questions
5. MARK DISTRIBUTION must match real exam patterns:
   - Short factual/recall ("What is X?"): 1-3 marks
   - Brief explanations: 3-5 marks — MOST COMMON (5 marks is the most frequent)
   - Detailed explanations: 5-8 marks
   - Comprehensive/scenario questions: 8-13 marks
   - Do NOT make every sub-part 4-6 marks. Vary them like real exams.
6. Include an answer guide with marking criteria for each part
7. NEVER reference lecture numbers, slide numbers, or lecture titles in questions.
   WRONG: "as discussed in Lecture 09" or "examples from Lecture 08"
   RIGHT: Ask the question directly without citing source material

QUESTION PHRASING — CRITICAL (based on real past paper analysis):
- The lecturer's most common question styles (USE THESE):
  * "Explain [concept] in detail" (~40% of questions use this)
  * "What is/are [concept]?" (~15%)
  * "Briefly explain [concept]" (~10%)
  * "How can [method] be used to [goal]?" (~8%)
  * Context statement + "Explain..." (e.g., "'Engineering depends on metrics'. Explain...") (~10%)
  * Scenario-based: "For the following systems, suggest..." (~8%)
  * "List and briefly describe..." (~5%)
- NEVER use formal Bloom's verbs as question starters (Analyze, Evaluate, Create, Synthesize).
- Make it sound like a human examiner wrote it, not formulaic AI text.

QUESTION SPECIFICITY — CRITICAL:
- Ask about SPECIFIC, NAMED concepts from the lecture content.
  GOOD: "Explain the Fault-Error-Failure model in detail."
  GOOD: "What is a protection system in fault-tolerant systems?"
  BAD:  "Discuss the importance of reliability in modern software systems."
- Reference specific models, frameworks, layers, metrics, and processes by name.
- Avoid broad, vague, essay-style questions.

REFERENCE EXAM FORMAT:
{exam_schema}

SAMPLE PAST PAPER QUESTIONS (match this style):
{past_questions}

LECTURE CONTENT (use this as knowledge base for questions):
{lecture_content}

OUTPUT FORMAT — Return valid JSON only, no other text:
{{
  "metadata": {{
    "university": "{university}",
    "faculty": "{faculty}",
    "degree": "{degree}",
    "module_code": "{module_code}",
    "module_name": "{module_name}",
    "duration": "{duration}",
    "total_marks": {total_marks},
    "date_generated": "{date}"
  }},
  "questions": [
    {{
      "question_number": 1,
      "topic": "topic name",
      "total_marks": {marks_per_question},
      "parts": [
        {{
          "part_label": "a",
          "question_text": "the full question text",
          "marks": 5,
          "bloom_level": "Remember",
          "answer_guide": "detailed expected answer and marking criteria"
        }}
      ]
    }}
  ]
}}"""),
    ("human", "Generate the complete exam paper now. Return ONLY valid JSON.")
])


def run_single_agent_pipeline(provider: str = "openai") -> dict:
    """
    Generate an exam paper using a single LLM call (no agents, no review loop).
    This serves as the baseline for comparison against the multi-agent system.
    
    Returns:
        dict with keys: exam_paper, raw_output, approach
    """
    print("\n" + "=" * 70)
    print("  SINGLE-AGENT BASELINE — ONE PROMPT, ONE CALL")
    print("=" * 70 + "\n")

    llm = get_llm(provider=provider)
    retriever = get_retriever()

    # Retrieve broad lecture content (same breadth as multi-agent)
    queries = [
        "software safety and reliability overview dependability properties",
        "fault tolerance redundancy diversity N-version programming error handling",
        "safety critical systems hazard analysis safety cases safety engineering",
        "sociotechnical systems compliance regulation standards layers",
        "reliability engineering metrics availability POFOD ROCOF MTTF operational profiles",
        "security engineering security dimensions threats vulnerabilities controls design guidelines",
        "risk assessment secure systems design risk management strategies",
        "resilience engineering Swiss cheese model cyber-resilience 4 R's recovery",
        "formal methods dependable processes verification validation",
    ]

    all_chunks = []
    seen = set()
    for query in queries:
        docs = retriever.invoke(query)
        for doc in docs[:3]:
            chunk_id = doc.page_content[:100]
            if chunk_id not in seen:
                seen.add(chunk_id)
                all_chunks.append(doc.page_content[:500])

    lecture_content = "\n\n---\n\n".join(all_chunks[:18])
    print(f"  Retrieved {len(all_chunks)} unique chunks, using top 18")

    # Get past paper reference
    past_questions = get_past_paper_questions()
    past_q_text = "\n".join(
        f"  Q{q['question_number']}({q['part']}) [{q['marks']}m, {q['bloom_level']}]: {q['text']}"
        for q in past_questions[:6]
    )

    exam_schema = json.dumps(get_exam_schema(), indent=2)
    total_marks = NUM_QUESTIONS * MARKS_PER_QUESTION

    # Single LLM call
    chain = SINGLE_AGENT_PROMPT | llm | StrOutputParser()

    print("  Sending single prompt to LLM...")
    raw_output = chain.invoke({
        "num_questions": NUM_QUESTIONS,
        "marks_per_question": MARKS_PER_QUESTION,
        "total_marks": total_marks,
        "duration": EXAM_DURATION,
        "module_code": MODULE_CODE,
        "module_name": MODULE_NAME,
        "university": UNIVERSITY,
        "faculty": FACULTY,
        "degree": DEGREE,
        "exam_schema": exam_schema,
        "past_questions": past_q_text,
        "lecture_content": lecture_content,
        "date": datetime.now().strftime("%Y-%m-%d"),
    })

    print(f"  [Single-Agent] Raw output length: {len(raw_output)} chars")

    # Parse JSON output
    exam_paper = _parse_json_output(raw_output)

    if exam_paper:
        # Normalize field names to match multi-agent format for evaluation
        exam_paper = _normalize_to_multi_agent_format(exam_paper)

        q_count = len(exam_paper.get("questions", []))
        total = sum(q.get("total_marks", 0) for q in exam_paper.get("questions", []))
        print(f"  [Single-Agent] Generated {q_count} questions, {total} total marks")

        # Save formatted exam paper and answer guide (same as multi-agent output)
        _save_single_agent_paper(exam_paper, provider)
    else:
        print("  [Single-Agent] WARNING: Failed to parse output as JSON")
        print(f"  [Single-Agent] First 500 chars: {raw_output[:500]}")

    return {
        "exam_paper": exam_paper,
        "raw_output": raw_output,
        "approach": "single-agent",
    }


def _parse_json_output(raw: str) -> dict:
    """Try to extract JSON from LLM output, handling various formats."""
    # Direct parse
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        pass

    # Extract from ```json ... ``` block
    if "```json" in raw:
        try:
            start = raw.index("```json") + 7
            end = raw.index("```", start)
            return json.loads(raw[start:end].strip())
        except (json.JSONDecodeError, ValueError):
            pass

    # Extract from ``` ... ``` block
    if "```" in raw:
        try:
            start = raw.index("```") + 3
            newline = raw.index("\n", start)
            end = raw.index("```", newline)
            return json.loads(raw[newline:end].strip())
        except (json.JSONDecodeError, ValueError):
            pass

    # Find outermost JSON object
    try:
        start = raw.index("{")
        end = raw.rindex("}") + 1
        return json.loads(raw[start:end])
    except (ValueError, json.JSONDecodeError):
        pass


def _normalize_to_multi_agent_format(exam_paper: dict) -> dict:
    """
    Normalize single-agent JSON output to match multi-agent field names.

    Single-agent LLM produces:  question_number, part_label, question_text, topic (at Q level)
    Multi-agent evaluators expect: number, part, text, topic (at part level)
    """
    questions = exam_paper.get("questions", [])
    normalized_questions = []

    for q in questions:
        q_topic = q.get("topic", "General")

        normalized_parts = []
        for p in q.get("parts", []):
            normalized_parts.append({
                "part": p.get("part_label", p.get("part", "?")),
                "marks": p.get("marks", 0),
                "bloom_level": p.get("bloom_level", "Understand"),
                "topic": p.get("topic", q_topic),  # fall back to question-level topic
                "text": p.get("question_text", p.get("text", "")),
                "answer_guide": p.get("answer_guide", ""),
            })

        normalized_questions.append({
            "number": q.get("question_number", q.get("number", 0)),
            "total_marks": q.get("total_marks", 20),
            "parts": normalized_parts,
        })

    # Preserve metadata if present, update questions
    result = dict(exam_paper)
    result["questions"] = normalized_questions
    return result


def _save_single_agent_paper(exam_paper: dict, provider: str):
    """Save the single-agent paper in the same format as multi-agent (txt + json + answer guide)."""
    from src.config import OUTPUTS_DIR, MODULE_CODE, MODULE_NAME, UNIVERSITY, FACULTY, DEGREE, EXAM_DURATION

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    label = f"{provider}_single_{timestamp}"

    questions = exam_paper.get("questions", [])

    # ── Formatted exam paper ──
    lines = [
        "=" * 70,
        UNIVERSITY,
        FACULTY,
        f"BSc (Honours) in Software Engineering",
        "",
        f"Module: {MODULE_CODE} — {MODULE_NAME}",
        f"Duration: {EXAM_DURATION}",
        f"Total Marks: {exam_paper.get('metadata', {}).get('total_marks', 100)}",
        "",
        "Instructions: Answer ALL questions.",
        "=" * 70,
        "",
    ]

    for q in questions:
        q_num = q.get("number", q.get("question_number", "?"))
        q_marks = q.get("total_marks", 20)
        lines.append(f"QUESTION {q_num}                                     [{q_marks} marks]")
        lines.append("-" * 70)

        for p in q.get("parts", []):
            part_label = p.get("part", p.get("part_label", "?"))
            marks = p.get("marks", 0)
            text = p.get("text", p.get("question_text", ""))
            lines.append(f"  ({part_label}) {text}")
            lines.append(f"      [{marks} marks]")
            lines.append("")

        lines.append("")

    lines.extend([
        "=" * 70,
        "END OF PAPER",
        "=" * 70,
        "",
        f"Generated by: {provider.upper()} (Single-Agent) | {datetime.now().strftime('%Y-%m-%d %H:%M')}",
    ])

    paper_path = OUTPUTS_DIR / f"exam_paper_{label}.txt"
    paper_path.write_text("\n".join(lines), encoding="utf-8")

    # ── JSON data ──
    json_path = OUTPUTS_DIR / f"exam_data_{label}.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(exam_paper, f, indent=2, ensure_ascii=False)

    # ── Answer guide ──
    guide_lines = [
        f"ANSWER GUIDE — {MODULE_CODE} (Single-Agent Generated)",
        "=" * 70,
        "",
    ]

    for q in questions:
        q_num = q.get("number", q.get("question_number", "?"))
        guide_lines.append(f"QUESTION {q_num}")
        guide_lines.append("-" * 40)

        for p in q.get("parts", []):
            part_label = p.get("part", p.get("part_label", "?"))
            marks = p.get("marks", 0)
            guide = p.get("answer_guide", "No answer guide provided.")
            guide_lines.append(f"  ({part_label}) [{marks} marks]")
            guide_lines.append(f"      {guide}")
            guide_lines.append("")

        guide_lines.append("")

    guide_path = OUTPUTS_DIR / f"answer_guide_{label}.txt"
    guide_path.write_text("\n".join(guide_lines), encoding="utf-8")

    print(f"  [Single-Agent] Exam paper saved: {paper_path.name}")
    print(f"  [Single-Agent] Exam data saved:  {json_path.name}")
    print(f"  [Single-Agent] Answer guide saved: {guide_path.name}")

    return {}
