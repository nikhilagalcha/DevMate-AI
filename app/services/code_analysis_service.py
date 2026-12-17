
import ast


RISKY_FUNCTIONS = {
    "eval",
    "exec",
    "os.system",
    "subprocess.Popen",
    "pickle.loads",
}


def get_call_name(node):
    """Extract a function name from an AST call."""

    if isinstance(node, ast.Name):
        return node.id

    if isinstance(node, ast.Attribute):
        parent = get_call_name(node.value)
        return f"{parent}.{node.attr}"

    return ""


def analyze_python_code(code: str):

    result = {
        "status": "success",
        "language": "Python",
        "lines_of_code": len(code.splitlines()),
        "imports": [],
        "functions": [],
        "classes": [],
        "risky_patterns": [],
        "syntax_error": None
    }

    try:
        tree = ast.parse(code)

    except SyntaxError as error:
        result["status"] = "error"
        result["syntax_error"] = {
            "message": error.msg,
            "line": error.lineno
        }
        return result

    for node in ast.walk(tree):

        # Detect imports
        if isinstance(node, ast.Import):
            for item in node.names:
                result["imports"].append(item.name)

        elif isinstance(node, ast.ImportFrom):
            result["imports"].append(node.module or "")

        # Detect functions
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            result["functions"].append(node.name)

        # Detect classes
        elif isinstance(node, ast.ClassDef):
            result["classes"].append(node.name)

        # Detect potentially risky function calls
        elif isinstance(node, ast.Call):
            function_name = get_call_name(node.func)

            if function_name in RISKY_FUNCTIONS:
                result["risky_patterns"].append({
                    "function": function_name,
                    "line": node.lineno,
                    "warning": "Review this potentially risky operation."
                })

    return result
