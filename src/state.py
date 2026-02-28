"""
Shared state schema for the LangGraph multi-agent pipeline.
All agents read from and write to this typed state.
"""
from __future__ import annotations

from typing import TypedDict, Optional, Literal
from pydantic import BaseModel, Field


# ── Pydantic models for structured data ───────────────────────────────────────


class QuestionPart(BaseModel):
    """A single sub-part of an exam question."""
    part: str = Field(description="Part label, e.g. 'a', 'b', 'c'")
    marks: int = Field(description="Marks allocated to this part")
    bloom_level: str = Field(description="Bloom's taxonomy level")
    topic: str = Field(description="Topic area being tested")
    text: str = Field(description="The question text")
    answer_guide: str = Field(
        default="", description="Key points expected in a model answer"
    )


class ExamQuestion(BaseModel):
    """A complete exam question with sub-parts."""
    number: int = Field(description="Question number (1-5)")
    total_marks: int = Field(default=20, description="Total marks for this question")
    parts: list[QuestionPart] = Field(description="Sub-parts of the question")
    review_feedback: str = Field(default="", description="Feedback from quality reviewer")
    revision_count: int = Field(default=0, description="Number of revisions")


class SyllabusTopicPlan(BaseModel):
    """A topic assignment for exam question generation."""
    question_number: int
    primary_topics: list[str]
    bloom_levels: list[str]
    marks_breakdown: list[dict]
    lecture_sources: list[str]


class ExamPaper(BaseModel):
    """A complete exam paper."""
    module_code: str = "SENG 44212"
    module_name: str = "Software Safety and Reliability"
    year: str = "Generated"
    duration: str = "2 hours"
    total_marks: int = 100
    instructions: str = "Answer ALL questions."
    questions: list[ExamQuestion] = Field(default_factory=list)


class EvaluationResult(BaseModel):
    """Evaluation metrics for a generated exam paper."""
    bloom_coverage: dict = Field(default_factory=dict)
    topic_coverage: float = 0.0
    similarity_to_past_papers: float = 0.0
    structural_compliance: float = 0.0
    average_quality_score: float = 0.0
    detailed_feedback: str = ""


# ── LangGraph State ──────────────────────────────────────────────────────────


class PipelineState(TypedDict, total=False):
    """
    The shared state passed between agents in the LangGraph pipeline.
    """
    # Input configuration
    llm_provider: str  # "openai" or "ollama"

    # Syllabus Planner output
    topic_plan: list[dict]  # list of SyllabusTopicPlan dicts

    # Question Generator output
    generated_questions: list[dict]  # list of ExamQuestion dicts

    # Quality Reviewer output
    review_decision: str  # "APPROVE" or "REVISE"
    review_feedback: list[dict]
    revision_count: int

    # Paper Assembler output
    exam_paper: dict  # ExamPaper dict

    # Evaluator output
    evaluation: dict  # EvaluationResult dict

    # Retrieved context (shared across agents)
    retrieved_context: list[str]

    # Error tracking
    error: str
