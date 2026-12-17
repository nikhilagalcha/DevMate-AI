
from app.services.code_analysis_service import analyze_python_code


class CodeAnalyzerAgent:

    def __init__(self):
        self.name = "Code Analyzer Agent"

    def run(self, code: str):

        if not code.strip():
            return {
                "status": "error",
                "message": "Please provide Python code."
            }

        analysis = analyze_python_code(code)

        return {
            "agent": self.name,
            "analysis": analysis
        }
