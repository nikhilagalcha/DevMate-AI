
from app.agents.ai_explanation_agent import AIExplanationAgent


agent = AIExplanationAgent()

code = """
def add_item(item, items=[]):
    items.append(item)
    return items

def calculate(a, b):
    return eval('a + b')
"""

bug_report = {
    "total_issues": 2,
    "issues": [
        {
            "type": "Mutable Default Argument",
            "severity": "MEDIUM",
            "line": 2
        },
        {
            "type": "Dangerous Function",
            "severity": "HIGH",
            "line": 7
        }
    ]
}

fix_suggestions = {
    "total_suggestions": 2,
    "suggestions": [
        {
            "issue": "Mutable default argument",
            "suggestion": "Replace [] with None."
        },
        {
            "issue": "Unsafe use of eval()",
            "suggestion": "Avoid dynamic code execution."
        }
    ]
}

review_report = {
    "total_issues": 2,
    "review": [
        {"issue": "Missing docstring"},
        {"issue": "Use of eval() detected"}
    ]
}

research_results = {
    "results": [
        {
            "content": (
                "Mutable default arguments are evaluated "
                "when the function is defined."
            )
        },
        {
            "content": (
                "Use None as the default and create a new "
                "list inside the function."
            )
        }
    ]
}

result = agent.run(
    code=code,
    bug_report=bug_report,
    fix_suggestions=fix_suggestions,
    review_report=review_report,
    research_results=research_results
)

print("\n========== GEMINI AI RESULT ==========")
print(result)
