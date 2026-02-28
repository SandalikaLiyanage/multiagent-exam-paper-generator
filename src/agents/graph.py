"""
LangGraph orchestration: defines the multi-agent pipeline as a state graph.

Flow:
  START → Syllabus Planner → Question Generator → Quality Reviewer
       ↙ (if REVISE & under max)           ↘ (if APPROVE)
  Question Generator ←──────────────────  Paper Assembler → Evaluator → END
"""
from langgraph.graph import StateGraph, END

from src.state import PipelineState
from src.agents.syllabus_planner import syllabus_planner_node
from src.agents.question_generator import question_generator_node
from src.agents.quality_reviewer import quality_reviewer_node
from src.agents.paper_assembler import paper_assembler_node
from src.agents.evaluator import evaluator_node


def _review_router(state: PipelineState) -> str:
    """
    Conditional edge: route based on Quality Reviewer's decision.
    - REVISE → go back to Question Generator
    - APPROVE → proceed to Paper Assembler
    """
    decision = state.get("review_decision", "APPROVE")
    if decision == "REVISE":
        print("[Router] Decision: REVISE → regenerating questions")
        return "question_generator"
    else:
        print("[Router] Decision: APPROVE → assembling paper")
        return "paper_assembler"


def build_graph() -> StateGraph:
    """
    Build and compile the multi-agent LangGraph pipeline.
    """
    graph = StateGraph(PipelineState)

    # Add nodes
    graph.add_node("syllabus_planner", syllabus_planner_node)
    graph.add_node("question_generator", question_generator_node)
    graph.add_node("quality_reviewer", quality_reviewer_node)
    graph.add_node("paper_assembler", paper_assembler_node)
    graph.add_node("evaluator", evaluator_node)

    # Define edges
    graph.set_entry_point("syllabus_planner")

    graph.add_edge("syllabus_planner", "question_generator")
    graph.add_edge("question_generator", "quality_reviewer")

    # Conditional edge: reviewer decides next step
    graph.add_conditional_edges(
        "quality_reviewer",
        _review_router,
        {
            "question_generator": "question_generator",
            "paper_assembler": "paper_assembler",
        },
    )

    graph.add_edge("paper_assembler", "evaluator")
    graph.add_edge("evaluator", END)

    return graph.compile()


def run_pipeline(provider: str = "openai") -> dict:
    """
    Run the full exam generation pipeline with the specified LLM provider.

    Args:
        provider: "openai" for GPT-4o, "ollama" for Llama 3 70B

    Returns:
        Final pipeline state dict
    """
    print("=" * 70)
    print(f"  EXAM GENERATION PIPELINE — LLM: {provider.upper()}")
    print("=" * 70)

    app = build_graph()

    initial_state: PipelineState = {
        "llm_provider": provider,
        "revision_count": 0,
    }

    # Run with streaming to see progress
    final_state = {}
    for step in app.stream(initial_state, {"recursion_limit": 15}):
        node_name = list(step.keys())[0]
        print(f"\n{'─' * 50}")
        print(f"  Completed: {node_name}")
        print(f"{'─' * 50}")
        # Accumulate all node outputs into final_state
        final_state.update(step[node_name])

    print("\n" + "=" * 70)
    print("  PIPELINE COMPLETE")
    print("=" * 70)

    return final_state


if __name__ == "__main__":
    result = run_pipeline(provider="openai")
