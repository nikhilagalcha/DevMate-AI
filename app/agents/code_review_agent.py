
import ast


class CodeReviewAgent:

    def __init__(self):
        self.name = "Code Review Agent"

    def run(self, code: str):

        if not code or not code.strip():
            return {
                "agent": self.name,
                "status": "error",
                "message": "Please provide Python code."
            }

        try:
            tree = ast.parse(code)

        except SyntaxError as error:
            return {
                "agent": self.name,
                "status": "error",
                "message": "Code contains a syntax error.",
                "line": error.lineno,
                "details": error.msg
            }

        review_issues = []
        lines = code.splitlines()

        # Check function definitions
        for node in ast.walk(tree):

            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):

                # Missing docstring
                if ast.get_docstring(node) is None:
                    review_issues.append({
                        "category": "Documentation",
                        "severity": "LOW",
                        "line": node.lineno,
                        "issue": f"Function '{node.name}' has no docstring.",
                        "suggestion": "Add a short docstring explaining the function."
                    })

                # Function name convention
                if not node.name.islower() or not node.name.replace("_", "").isalnum():
                    review_issues.append({
                        "category": "Naming",
                        "severity": "LOW",
                        "line": node.lineno,
                        "issue": f"Function '{node.name}' does not follow snake_case.",
                        "suggestion": "Use lowercase words separated by underscores."
                    })

                # Long function
                function_length = node.end_lineno - node.lineno + 1

                if function_length > 30:
                    review_issues.append({
                        "category": "Maintainability",
                        "severity": "MEDIUM",
                        "line": node.lineno,
                        "issue": f"Function '{node.name}' is {function_length} lines long.",
                        "suggestion": "Consider splitting it into smaller functions."
                    })

            # Risky function calls
            if isinstance(node, ast.Call):

                if isinstance(node.func, ast.Name) and node.func.id in {"eval", "exec"}:
                    review_issues.append({
                        "category": "Security",
                        "severity": "HIGH",
                        "line": node.lineno,
                        "issue": f"Use of {node.func.id}() detected.",
                        "suggestion": "Avoid executing arbitrary strings as Python code."
                    })

            # Bare except
            if isinstance(node, ast.ExceptHandler) and node.type is None:
                review_issues.append({
                    "category": "Error Handling",
                    "severity": "MEDIUM",
                    "line": node.lineno,
                    "issue": "Bare except block detected.",
                    "suggestion": "Catch specific exceptions instead."
                })

        # Check very long source lines
        for line_number, line in enumerate(lines, start=1):

            if len(line) > 100:
                review_issues.append({
                    "category": "Readability",
                    "severity": "LOW",
                    "line": line_number,
                    "issue": "Line exceeds 100 characters.",
                    "suggestion": "Break the line into smaller readable sections."
                })

        return {
            "agent": self.name,
            "status": "success",
            "total_issues": len(review_issues),
            "review": review_issues,
            "summary": (
                "Code review completed. "
                "Suggestions are based on static analysis."
            )
        }
