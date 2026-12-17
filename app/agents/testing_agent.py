
import subprocess
import sys
import tempfile
from pathlib import Path


class TestingAgent:

    def __init__(self):
        self.name = "Testing Agent"

    def run(self, code: str):

        if not code or not code.strip():
            return {
                "agent": self.name,
                "status": "error",
                "message": "Please provide Python code."
            }

        temp_path = None

        try:
            # Create a temporary Python file.
            with tempfile.NamedTemporaryFile(
                mode="w",
                prefix="test_",
                suffix=".py",
                encoding="utf-8",
                delete=False
            ) as temp_file:

                temp_file.write(code)
                temp_path = Path(temp_file.name)

            # Run pytest against the temporary file.
            result = subprocess.run(
                [
                    sys.executable,
                    "-m",
                    "pytest",
                    "-q",
                    str(temp_path)
                ],
                capture_output=True,
                text=True,
                timeout=30
            )

            if result.returncode == 0:
                status = "passed"
            elif result.returncode == 1:
                status = "failed"
            else:
                status = "error"

            return {
                "agent": self.name,
                "status": status,
                "return_code": result.returncode,
                "output": result.stdout,
                "errors": result.stderr
            }

        except subprocess.TimeoutExpired:
            return {
                "agent": self.name,
                "status": "error",
                "message": "Testing timed out after 30 seconds."
            }

        except Exception as error:
            return {
                "agent": self.name,
                "status": "error",
                "message": str(error)
            }

        finally:
            if temp_path and temp_path.exists():
                temp_path.unlink()
