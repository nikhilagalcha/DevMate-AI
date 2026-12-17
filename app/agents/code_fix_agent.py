
import ast


class CodeFixAgent:
    def __init__(self):
        self.name = "Code Fix Agent"

    def run(self, code: str, bug_report: dict):
        if not code.strip():
            return {
                "agent": self.name,
                "status": "error",
                "message": "No code provided."
            }

        suggestions = []

        try:
            tree = ast.parse(code)
        except SyntaxError as error:
            return {
                "agent": self.name,
                "status": "error",
                "message": f"Cannot suggest fixes because of a syntax error: {error}"
            }

        for node in ast.walk(tree):

            # Fix 1: Mutable default arguments
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                defaults = node.args.defaults
                positional_args = node.args.args
                first_default_index = len(positional_args) - len(defaults)

                for index, default in enumerate(defaults):
                    if isinstance(default, (ast.List, ast.Dict, ast.Set)):
                        argument = positional_args[first_default_index + index]

                        args = [arg.arg for arg in positional_args]

                        signature = ", ".join(
                            f"{arg}=None" if arg == argument.arg else arg
                            for arg in args
                        )

                        example = (
                            f"def {node.name}({signature}):\n"
                            f"    if {argument.arg} is None:\n"
                            f"        {argument.arg} = []"
                        )

                        suggestions.append({
                            "issue": "Mutable default argument",
                            "line": node.lineno,
                            "explanation": (
                                "Mutable default values are shared between "
                                "function calls."
                            ),
                            "suggestion": (
                                f"Replace the mutable default for "
                                f"'{argument.arg}' with None."
                            ),
                            "example": example
                        })

            # Fix 2: eval() and exec()
            if isinstance(node, ast.Call):
                if isinstance(node.func, ast.Name):
                    if node.func.id in ("eval", "exec"):
                        suggestions.append({
                            "issue": f"Unsafe use of {node.func.id}()",
                            "line": node.lineno,
                            "explanation": (
                                "eval() and exec() can execute arbitrary code."
                            ),
                            "suggestion": (
                                "Avoid dynamic code execution. Use safer "
                                "alternatives such as ast.literal_eval() "
                                "when appropriate."
                            ),
                            "example": "import ast\nvalue = ast.literal_eval(user_input)"
                        })

            # Fix 3: Bare except
            if isinstance(node, ast.ExceptHandler):
                if node.type is None:
                    suggestions.append({
                        "issue": "Bare except block",
                        "line": node.lineno,
                        "explanation": (
                            "A bare except catches almost every exception, "
                            "including exceptions that should not be swallowed."
                        ),
                        "suggestion": (
                            "Catch a specific exception type."
                        ),
                        "example": (
                            "try:\n"
                            "    result = 10 / 2\n"
                            "except ZeroDivisionError:\n"
                            "    print('Cannot divide by zero')"
                        )
                    })

        return {
            "agent": self.name,
            "status": "success",
            "total_suggestions": len(suggestions),
            "suggestions": suggestions
        }
