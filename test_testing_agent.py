
from app.agents.testing_agent import TestingAgent


def main():

    agent = TestingAgent()

    sample_code = """
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def test_add():
    assert add(5, 3) == 8


def test_subtract():
    assert subtract(10, 4) == 6


def test_add_wrong():
    assert add(2, 2) == 4
"""

    print("===================================")
    print("          DevMate AI")
    print("          Testing Agent")
    print("===================================")

    result = agent.run(sample_code)

    print("\nTesting Results")
    print("-----------------------------------")

    print("Agent:", result["agent"])
    print("Status:", result["status"])

    if "return_code" in result:
        print("Return Code:", result["return_code"])

    print("\nPytest Output:")
    print(result.get("output", ""))

    if result.get("errors"):
        print("\nErrors:")
        print(result["errors"])

    if result.get("message"):
        print("\nMessage:", result["message"])


if __name__ == "__main__":
    main()
