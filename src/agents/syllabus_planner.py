"""
Agent 1 — Syllabus Planner
Analyzes the lecture content and past paper structure to produce a balanced
topic plan for a new exam paper. Ensures coverage across lectures, Bloom's
taxonomy levels, and appropriate mark allocation.
"""
import json
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from src.state import PipelineState
from src.llm_factory import get_llm
from src.ingestion import get_retriever
from src.past_paper_loader import (
    get_exam_schema,
    get_topic_distribution,
    get_bloom_distribution,
    get_past_paper_questions,
)
from src.config import BLOOMS_LEVELS, NUM_QUESTIONS, MARKS_PER_QUESTION


SYLLABUS_PLANNER_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """You are an expert university exam syllabus planner for the module 
"Software Safety and Reliability" (SENG 44212). Your job is to create a 
balanced topic plan for a new exam paper.

EXAM STRUCTURE:
{exam_schema}

PAST PAPER TOPIC DISTRIBUTION (marks):
{past_topic_dist}

PAST PAPER BLOOM'S DISTRIBUTION (marks):
{past_bloom_dist}

COMPLETE LECTURE SYLLABUS (all 11 lectures — you MUST cover topics from ALL):
  Lecture 01: Introduction to Software Safety and Reliability
  Lecture 02: Software Safety and Reliability (dependability, properties, importance)
  Lecture 03: Sociotechnical Systems, Regulations, Redundancy and Diversity
  Lecture 04: Dependable Software Processes and Formal Methods
  Lecture 05: Reliability Engineering — Fault Models, Availability
  Lecture 06: Reliability Requirements, Metrics, and Operational Profiles
  Lecture 07: Fault Tolerance, Architectural Patterns, Dependable Programming
  Lecture 08: Safety Engineering (hazard analysis, safety cases, safety-critical systems)
  Lecture 09: Security Engineering (security dimensions, threats, controls, design guidelines)
  Lecture 10: Risk Assessment and Secure Systems Design
  Lecture 11: Resilience Engineering (Swiss cheese model, 4 R's, cyber-resilience)

LECTURE CONTENT OVERVIEW (retrieved from course materials):
{retrieved_context}

BLOOM'S TAXONOMY LEVELS: {blooms_levels}

REQUIREMENTS:
1. Plan exactly {num_questions} questions, each worth {marks_per_question} marks.
2. Each question MUST have 4-5 sub-parts (minimum 4 parts per question).
3. Ensure broad topic coverage across all lectures (11 lectures total).
4. Distribute Bloom's taxonomy levels to MATCH REAL EXAM PATTERNS:
   - ~50% of parts should be Understand (10-12 parts out of ~22 total)
   - ~15% Remember (3-4 parts)
   - ~15% Apply (3-4 parts)
   - ~15% Analyze (3-4 parts)
   - ~5% Evaluate/Create combined (0-2 parts) — use these SPARINGLY
   - Real exams from this lecturer are heavily Understand-weighted. DO NOT force
     an even distribution across all 6 Bloom's levels.
5. Avoid repeating the exact same topics as the past paper.
6. Each sub-part should specify: topic, bloom_level, marks, and which lectures it draws from.
7. MARK DISTRIBUTION: Sub-part marks must vary realistically (1-12 marks range).
   - Some parts should be short factual recall (1-3 marks)
   - Some parts should be detailed analysis/design (8-12 marks)
   - Do NOT make every sub-part 4-6 marks. Real exams have wide variation.

OUTPUT FORMAT: Return ONLY a valid JSON array of question plans. Each element:
{{
  "question_number": <int>,
  "primary_topics": [<list of topic strings>],
  "bloom_levels": [<list of bloom levels for each part>],
  "marks_breakdown": [
    {{"part": "a", "marks": <int>, "topic": "<topic>", "bloom_level": "<level>", "lecture_sources": ["<lecture_num>"]}}
  ],
  "lecture_sources": [<list of lecture numbers used>]
}}
""",
        ),
        (
            "human",
            "Create a balanced and comprehensive topic plan for a new exam paper. "
            "Ensure it tests different topics than the past paper while covering the full syllabus.",
        ),
    ]
)


def syllabus_planner_node(state: PipelineState) -> dict:
    """
    LangGraph node: generates a topic plan for the exam paper.
    """
    llm = get_llm(provider=state.get("llm_provider", "openai"), temperature=0.4)

    # Retrieve broad context from all lecture areas
    retriever = get_retriever(top_k=15)
    overview_queries = [
        "course syllabus overview safety reliability dependability properties",
        "fault tolerance redundancy diversity availability N-version programming",
        "safety engineering hazard analysis safety cases safety-critical systems",
        "security engineering security dimensions threats vulnerabilities controls",
        "dependable processes formal methods verification validation",
        "risk assessment secure systems design risk management strategies",
        "resilience engineering Swiss cheese model cyber-resilience 4 R's recovery",
        "sociotechnical systems regulations compliance layers",
        "reliability requirements metrics operational profiles POFOD ROCOF MTTF",
    ]

    all_context = []
    for query in overview_queries:
        docs = retriever.invoke(query)
        for doc in docs:
            snippet = (
                f"[Lecture {doc.metadata.get('lecture_number', '?')}, "
                f"{doc.metadata.get('source_type', '?')}] "
                f"{doc.page_content[:500]}"
            )
            if snippet not in all_context:
                all_context.append(snippet)

    retrieved_context = "\n\n".join(all_context[:25])  # limit context size

    # Build the chain
    chain = SYLLABUS_PLANNER_PROMPT | llm | StrOutputParser()

    result = chain.invoke(
        {
            "exam_schema": json.dumps(get_exam_schema(), indent=2),
            "past_topic_dist": json.dumps(get_topic_distribution(), indent=2),
            "past_bloom_dist": json.dumps(get_bloom_distribution(), indent=2),
            "retrieved_context": retrieved_context,
            "blooms_levels": ", ".join(BLOOMS_LEVELS),
            "num_questions": NUM_QUESTIONS,
            "marks_per_question": MARKS_PER_QUESTION,
        }
    )

    # Parse JSON from response
    try:
        # Strip markdown code fences if present
        cleaned = result.strip()
        if cleaned.startswith("```"):
            cleaned = cleaned.split("\n", 1)[1]
        if cleaned.endswith("```"):
            cleaned = cleaned.rsplit("```", 1)[0]
        cleaned = cleaned.strip()
        if cleaned.startswith("json"):
            cleaned = cleaned[4:].strip()

        topic_plan = json.loads(cleaned)
    except json.JSONDecodeError as e:
        return {
            "topic_plan": [],
            "retrieved_context": all_context[:20],
            "error": f"Syllabus Planner JSON parse error: {e}\nRaw output: {result[:500]}",
        }

    print(f"[Syllabus Planner] Generated plan for {len(topic_plan)} questions")
    return {
        "topic_plan": topic_plan,
        "retrieved_context": all_context[:20],
    }
