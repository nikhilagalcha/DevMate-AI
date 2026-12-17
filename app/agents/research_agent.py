
from app.rag.retrieval_service import search_documents


class ResearchAgent:

    def __init__(self):
        self.name = "Research Agent"

    def run(self, question: str):

        if not question or not question.strip():
            return {
                "agent": self.name,
                "status": "error",
                "message": "Please enter a question."
            }

        try:
            documents = search_documents(question, top_k=3)

            if not documents:
                return {
                    "agent": self.name,
                    "status": "success",
                    "message": "No documents found. Please add documents to the knowledge base.",
                    "total_results": 0,
                    "results": []
                }

            return {
                "agent": self.name,
                "status": "success",
                "question": question,
                "total_results": len(documents),
                "results": documents
            }

        except Exception as error:
            return {
                "agent": self.name,
                "status": "error",
                "message": str(error)
            }
