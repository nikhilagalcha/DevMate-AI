
import json
import queue
import threading

from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse

from app.agents.code_analyzer import CodeAnalyzerAgent
from app.agents.bug_detector import BugDetectorAgent
from app.models.schemas import CodeAnalysisRequest, DevMateRequest
from app.core.agent_orchestrator import run_devmate


# =========================================================
# FASTAPI CONFIGURATION
# =========================================================

app = FastAPI(
    title="DevMate AI",
    description="Multi-Agent AI Software Development Assistant",
    version="2.1.0"
)

code_analyzer = CodeAnalyzerAgent()
bug_detector = BugDetectorAgent()


# =========================================================
# AGENT INFORMATION
# =========================================================

AGENT_LIST = [
    "Code Analyzer Agent",
    "Bug Detection Agent",
    "Code Fix Agent",
    "Code Review Agent",
    "Research Agent",
    "AI Explanation Agent"
]


# =========================================================
# HOME
# =========================================================

@app.get("/")
def home():
    return {
        "message": "Welcome to DevMate AI!",
        "status": "Application is running",
        "project": "DevMate AI"
    }


# =========================================================
# HEALTH CHECK
# =========================================================

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "project": "DevMate AI",
        "workflow": "LangGraph",
        "ai_model": "Gemini",
        "progress_tracking": True
    }


# =========================================================
# CODE ANALYSIS
# =========================================================

@app.post("/analyze-code")
def analyze_code(request: CodeAnalysisRequest):
    return code_analyzer.run(request.code)


# =========================================================
# BUG DETECTION
# =========================================================

@app.post("/detect-bugs")
def detect_bugs(request: CodeAnalysisRequest):
    return bug_detector.run(request.code)


# =========================================================
# NORMAL WORKFLOW ENDPOINT
# =========================================================

@app.post("/run-workflow")
def run_workflow(request: DevMateRequest):

    try:

        result = run_devmate(
            code=request.code,
            question=request.question,
            run_tests=request.run_tests
        )

        agents_executed = AGENT_LIST.copy()

        if request.run_tests:
            agents_executed.append("Testing Agent")

        return {
            "status": "success",
            "project": "DevMate AI",
            "workflow": "completed",
            "agents_executed": agents_executed,
            "results": result
        }

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail=f"Workflow execution failed: {str(error)}"
        )


# =========================================================
# LIVE WORKFLOW PROGRESS ENDPOINT
# =========================================================

@app.post("/run-workflow-stream")
def run_workflow_stream(request: DevMateRequest):

    # Queue transfers progress events from the worker
    # to the streaming HTTP response.
    event_queue = queue.Queue()

    def workflow_worker():

        try:

            def progress_callback(event):

                event_queue.put({
                    "event": "progress",
                    "data": event
                })

            result = run_devmate(
                code=request.code,
                question=request.question,
                run_tests=request.run_tests,
                progress_callback=progress_callback
            )

            agents_executed = AGENT_LIST.copy()

            if request.run_tests:
                agents_executed.append("Testing Agent")

            final_response = {
                "status": "success",
                "project": "DevMate AI",
                "workflow": "completed",
                "agents_executed": agents_executed,
                "results": result
            }

            event_queue.put({
                "event": "workflow_completed",
                "data": final_response
            })

        except ValueError as error:

            event_queue.put({
                "event": "workflow_error",
                "data": {
                    "status": "error",
                    "message": str(error)
                }
            })

        except Exception as error:

            event_queue.put({
                "event": "workflow_error",
                "data": {
                    "status": "error",
                    "message": str(error)
                }
            })

        finally:
            event_queue.put(None)

    def event_stream():

        while True:

            event = event_queue.get()

            if event is None:
                break

            event_name = event["event"]

            event_data = json.dumps(
                event["data"],
                ensure_ascii=False,
                default=str
            )

            yield f"event: {event_name}\n"
            yield f"data: {event_data}\n\n"

    # Start workflow in a background thread.
    worker = threading.Thread(
        target=workflow_worker,
        daemon=True
    )

    worker.start()

    return StreamingResponse(
        event_stream(),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "X-Accel-Buffering": "no"
        }
    )
