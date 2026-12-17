
from typing import TypedDict, Any, Callable

from langgraph.graph import StateGraph, START, END

from app.agents.code_analyzer import CodeAnalyzerAgent
from app.agents.bug_detector import BugDetectorAgent
from app.agents.code_fix_agent import CodeFixAgent
from app.agents.code_review_agent import CodeReviewAgent
from app.agents.research_agent import ResearchAgent
from app.agents.testing_agent import TestingAgent
from app.agents.ai_explanation_agent import AIExplanationAgent


# =========================================================
# SHARED WORKFLOW STATE
# =========================================================

class DevMateState(TypedDict, total=False):
    code: str
    question: str
    run_tests: bool

    code_analysis: dict[str, Any]
    bug_report: dict[str, Any]
    fix_suggestions: dict[str, Any]
    review_report: dict[str, Any]
    research_results: dict[str, Any]
    test_results: dict[str, Any]
    explanation_report: dict[str, Any]


# =========================================================
# INITIALIZE AGENTS
# =========================================================

code_analyzer = CodeAnalyzerAgent()
bug_detector = BugDetectorAgent()
code_fixer = CodeFixAgent()
code_reviewer = CodeReviewAgent()
research_agent = ResearchAgent()
testing_agent = TestingAgent()
ai_explanation_agent = AIExplanationAgent()


# =========================================================
# AGENT NODES
# =========================================================

def analyze_code_node(state: DevMateState):
    result = code_analyzer.run(state["code"])
    return {"code_analysis": result}


def detect_bugs_node(state: DevMateState):
    result = bug_detector.run(state["code"])
    return {"bug_report": result}


def fix_code_node(state: DevMateState):
    result = code_fixer.run(
        code=state["code"],
        bug_report=state.get("bug_report", {})
    )
    return {"fix_suggestions": result}


def review_code_node(state: DevMateState):
    result = code_reviewer.run(state["code"])
    return {"review_report": result}


def research_node(state: DevMateState):
    question = (
        state.get("question")
        or "Python code quality and best practices"
    )

    result = research_agent.run(question)
    return {"research_results": result}


def explain_code_node(state: DevMateState):
    result = ai_explanation_agent.run(
        code=state["code"],
        bug_report=state.get("bug_report", {}),
        fix_suggestions=state.get("fix_suggestions", {}),
        review_report=state.get("review_report", {}),
        research_results=state.get("research_results", {})
    )

    return {"explanation_report": result}


def testing_node(state: DevMateState):
    result = testing_agent.run(state["code"])
    return {"test_results": result}


# =========================================================
# CONDITIONAL TESTING
# =========================================================

def should_run_tests(state: DevMateState):
    if state.get("run_tests", False):
        return "testing"

    return "end"


# =========================================================
# BUILD LANGGRAPH WORKFLOW
# =========================================================

workflow = StateGraph(DevMateState)

workflow.add_node("code_analyzer", analyze_code_node)
workflow.add_node("bug_detector", detect_bugs_node)
workflow.add_node("code_fixer", fix_code_node)
workflow.add_node("code_reviewer", review_code_node)
workflow.add_node("research_agent", research_node)
workflow.add_node("ai_explanation_agent", explain_code_node)
workflow.add_node("testing_agent", testing_node)


# Define execution order
workflow.add_edge(START, "code_analyzer")
workflow.add_edge("code_analyzer", "bug_detector")
workflow.add_edge("bug_detector", "code_fixer")
workflow.add_edge("code_fixer", "code_reviewer")
workflow.add_edge("code_reviewer", "research_agent")
workflow.add_edge("research_agent", "ai_explanation_agent")

workflow.add_conditional_edges(
    "ai_explanation_agent",
    should_run_tests,
    {
        "testing": "testing_agent",
        "end": END
    }
)

workflow.add_edge("testing_agent", END)


# Compile workflow
app = workflow.compile()


# =========================================================
# AGENT DISPLAY INFORMATION
# =========================================================

AGENT_NAMES = {
    "code_analyzer": "Code Analyzer",
    "bug_detector": "Bug Detection",
    "code_fixer": "Code Fix",
    "code_reviewer": "Code Review",
    "research_agent": "Research Agent",
    "ai_explanation_agent": "AI Explanation",
    "testing_agent": "Testing Agent"
}


# =========================================================
# PUBLIC WORKFLOW FUNCTION
# WITH ACTUAL PROGRESS TRACKING
# =========================================================

def run_devmate(
    code: str,
    question: str = "",
    run_tests: bool = False,
    progress_callback: Callable[[dict[str, Any]], None] | None = None
):

    if not code or not code.strip():
        raise ValueError("Please provide Python code.")

    initial_state: DevMateState = {
        "code": code,
        "question": question,
        "run_tests": run_tests
    }

    total_agents = 6 + (1 if run_tests else 0)

    completed_agents = []
    progress_events = []

    # Store final state as nodes execute.
    result = dict(initial_state)

    # Initial progress event
    start_event = {
        "status": "started",
        "agent": None,
        "message": "DevMate AI workflow started.",
        "completed_agents": 0,
        "total_agents": total_agents,
        "progress_percent": 0
    }

    if progress_callback:
        progress_callback(start_event)

    try:

        # Stream actual LangGraph execution updates.
        # Each agent executes only once.
        for update in app.stream(
            initial_state,
            stream_mode="updates"
        ):

            for node_name, node_output in update.items():

                # Preserve output from each executed node.
                result.update(node_output)

                agent_name = AGENT_NAMES.get(
                    node_name,
                    node_name
                )

                completed_agents.append(agent_name)

                progress_percent = int(
                    len(completed_agents) / total_agents * 100
                )

                progress_event = {
                    "status": "completed",
                    "agent": agent_name,
                    "node": node_name,
                    "message": (
                        f"{agent_name} completed successfully."
                    ),
                    "completed_agents": len(completed_agents),
                    "total_agents": total_agents,
                    "progress_percent": progress_percent
                }

                progress_events.append(progress_event)

                # Notify the caller about actual completion.
                if progress_callback:
                    progress_callback(progress_event)

        # Attach workflow metadata.
        result["workflow_progress"] = progress_events
        result["workflow_status"] = "completed"

        return result

    except Exception as error:

        failure_event = {
            "status": "failed",
            "agent": None,
            "message": str(error),
            "completed_agents": len(completed_agents),
            "total_agents": total_agents,
            "progress_percent": int(
                len(completed_agents) / total_agents * 100
            )
        }

        if progress_callback:
            progress_callback(failure_event)

        raise
