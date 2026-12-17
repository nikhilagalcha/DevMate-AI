
from app.agents.code_review_agent import CodeReviewAgent

def main():

    agent = CodeReviewAgent()

    sample_code = """
def CalculateTotal(price, quantity):
    result = eval("price * quantity")
    try:
        print(result)
    except:
        pass
    return result

def greet(name):
    print("Hello", name)
"""

    print("===================================")
    print("          DevMate AI")
    print("          Code Review Agent")
    print("===================================")

    result = agent.run(sample_code)

    print("\nCode Review Results")
    print("-----------------------------------")

    print("Agent:", result["agent"])
    print("Status:", result["status"])

    if result["status"] == "success":

        print("Total Issues:", result["total_issues"])

        for index, issue in enumerate(result["review"], start=1):

            print(f"\nIssue {index}")
            print("Category:", issue["category"])
            print("Severity:", issue["severity"])
            print("Line:", issue["line"])
            print("Issue:", issue["issue"])
            print("Suggestion:", issue["suggestion"])

        print("\nSummary:", result["summary"])

    else:
        print("Error:", result["message"])

if __name__ == "__main__":
    main()