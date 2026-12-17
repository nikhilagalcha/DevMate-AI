
import ast


class BugDetectorAgent:

    def __init__(self):
        self.name = "Bug Detection Agent"

    def run(self, code: str):

        if not code.strip():
            return {
                "status": "error",
                "message": "Please provide Python code."
            }

        try:
            tree = ast.parse(code)

        except SyntaxError as error:
            return {
                "agent": self.name,
                "status": "error",
                "message": "Python syntax error",
                "issues": [
                    {
                        "type": "Syntax Error",
                        "line": error.lineno,
                        "description": error.msg,
                        "severity": "HIGH"
                    }
                ]
            }

        issues = []

        # 1. Detect dangerous evaluation functions
        for node in ast.walk(tree):

            if isinstance(node, ast.Call):

                if isinstance(node.func, ast.Name):
                    if node.func.id in ["eval", "exec"]:
                        issues.append({
                            "type": "Dangerous Function",
                            "line": node.lineno,
                            "description": (
                                f"Use of {node.func.id}() "
                                "can execute dynamic code."
                            ),
                            "severity": "HIGH",
                            "recommendation": (
                                "Avoid dynamic code execution. "
                                "Use safer alternatives."
                            )
                        })

            # 2. Detect bare except blocks
            if isinstance(node, ast.ExceptHandler):
                if node.type is None:
                    issues.append({
                        "type": "Bare Exception",
                        "line": node.lineno,
                        "description": (
                            "Bare except catches all exceptions."
                        ),
                        "severity": "MEDIUM",
                        "recommendation": (
                            "Catch specific exception types."
                        )
                    })

            # 3. Detect mutable default arguments
            if isinstance(
                node,
                (ast.FunctionDef, ast.AsyncFunctionDef)
            ):
                for default in node.args.defaults:
                    if isinstance(
                        default,
                        (ast.List, ast.Dict, ast.Set)
                    ):
                        issues.append({
                            "type": "Mutable Default Argument",
                            "line": node.lineno,
                            "description": (
                                f"Function '{node.name}' "
                                "uses a mutable default argument."
                            ),
                            "severity": "MEDIUM",
                            "recommendation": (
                                "Use None as the default and "
                                "create the mutable object inside."
                            )
                        })

                # 4. Detect functions containing only pass
                body = node.body

                meaningful_body = [
                    statement for statement in body
                    if not (
                        isinstance(statement, ast.Expr)
                        and isinstance(
                            statement.value,
                            ast.Constant
                        )
                        and isinstance(statement.value.value, str)
                    )
                ]

                if meaningful_body and all(
                    isinstance(statement, ast.Pass)
                    for statement in meaningful_body
                ):
                    issues.append({
                        "type": "Empty Function",
                        "line": node.lineno,
                        "description": (
                            f"Function '{node.name}' "
                            "contains only pass."
                        ),
                        "severity": "LOW",
                        "recommendation": (
                            "Implement the function or remove it "
                            "if it is unnecessary."
                        )
                    })

        return {
            "agent": self.name,
            "status": "success",
            "total_issues": len(issues),
            "issues": issues
        }
