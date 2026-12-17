
from app.agents.research_agent import ResearchAgent


def main():

    research_agent = ResearchAgent()

    print("===================================")
    print("       DevMate AI Research Agent")
    print("===================================")

    while True:

        question = input("\nEnter your Python question (or type exit): ")

        if question.lower().strip() == "exit":
            print("Research Agent stopped.")
            break

        result = research_agent.run(question)

        print("\nResearch Results")
        print("-------------------------------")

        if result["status"] == "error":
            print("Error:", result["message"])
            continue

        print("Agent:", result["agent"])
        print("Total results:", result["total_results"])

        for index, document in enumerate(result["results"], start=1):

            print(f"\nResult {index}")
            print("Source:", document["metadata"]["source"])
            print("Page:", document["metadata"]["page"])
            print("Distance:", round(document["distance"], 4))
            print("Content:")
            print(document["content"][:500])


if __name__ == "__main__":
    main()
