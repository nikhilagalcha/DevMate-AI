
from app.core.agent_orchestrator import run_devmate


def main():

    sample_code = """
def add_item(item, items=[]):
    items.append(item)
    return items


def calculate(a, b):
    return eval("a + b")


def test_add():
    assert 2 + 2 == 4
"""

    print("===================================")
    print("          DevMate AI")
    print("      Multi-Agent System")
    print("===================================")

    print("\nStarting LangGraph workflow...")

    result = run_devmate(
        code=sample_code,
        question="Why are mutable default arguments dangerous?",
        run_tests=False
    )

    print("\n========== CODE ANALYSIS ==========")
    print(result["code_analysis"])

    print("\n========== BUG DETECTION ==========")
    print(result["bug_report"])

    print("\n========== CODE FIXES =============")
    print(result["fix_suggestions"])

    print("\n========== CODE REVIEW ============")
    print(result["review_report"])

    print("\n========== RESEARCH ===============")
    print(result["research_results"])

    print("\n========== TESTING ================")
    print(result.get("test_results", "Testing skipped"))
     
    print("\n========== AI EXPLANATION ==========")
    print(result.get("explanation_report"))
    
    print("\n===================================")
    print("      WORKFLOW COMPLETED")
    print("===================================")


if __name__ == "__main__":
    main()
