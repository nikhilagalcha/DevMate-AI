
from app.agents.code_fix_agent import CodeFixAgent


def main():

    agent = CodeFixAgent()

    sample_code = """
def add_item(item, items=[]):
    items.append(item)
    return items

def calculate(a, b):
    return eval("a + b")

try:
    print("Hello")
except:
    pass
"""

    print("===================================")
    print("          DevMate AI")
    print("          Code Fix Agent")
    print("===================================")

    print("\nOriginal Code:")
    print(sample_code)

    result = agent.run(sample_code)

    print("\nCode Fix Results")
    print("-----------------------------------")

    print("Agent:", result["agent"])
    print("Status:", result["status"])

    if result["status"] == "success":

        print("Total fixes suggested:", result["total_fixes_suggested"])

        for index, fix in enumerate(result["fixes"], start=1):

            print(f"\nFix {index}")
            print("Issue:", fix["issue"])
            print("Line:", fix["line"])
            print("Suggestion:", fix["suggestion"])

            if "example" in fix:
                print("Example:")
                print(fix["example"])

        print("\nNote:", result["note"])

    else:
        print("Error:", result["message"])


if __name__ == "__main__":
    main()
