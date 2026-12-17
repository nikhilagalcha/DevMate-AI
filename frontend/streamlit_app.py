
import streamlit as st
import requests
import json
from datetime import datetime


# =========================================================
# CONFIGURATION
# =========================================================

API_URL = "http://127.0.0.1:8000"

AGENT_NAMES = [
    "Code Analyzer",
    "Bug Detection",
    "Code Fix",
    "Code Review",
    "Research Agent",
    "AI Explanation"
]

AGENT_ICONS = {
    "Code Analyzer": "🔍",
    "Bug Detection": "🐞",
    "Code Fix": "🛠️",
    "Code Review": "📋",
    "Research Agent": "📚",
    "AI Explanation": "✨"
}

AGENT_DESCRIPTIONS = {
    "Code Analyzer": "Understands code structure and risky patterns.",
    "Bug Detection": "Identifies common programming issues.",
    "Code Fix": "Provides practical code improvement suggestions.",
    "Code Review": "Checks code quality and best practices.",
    "Research Agent": "Retrieves knowledge from your RAG database.",
    "AI Explanation": "Generates explanations using Gemini."
}

st.set_page_config(
    page_title="DevMate AI | Intelligent Development",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

/* GLOBAL BACKGROUND */

.stApp {
    background:
        radial-gradient(ellipse at 5% 5%,
            rgba(124, 58, 237, 0.22), transparent 32%),
        radial-gradient(ellipse at 95% 75%,
            rgba(6, 182, 212, 0.15), transparent 32%),
        linear-gradient(135deg, #080d1b, #10172b 55%, #100d25);
    color: #e2e8f0;
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* SIDEBAR */

section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #10172b, #17132f);
    border-right: 1px solid rgba(139, 92, 246, 0.25);
}

section[data-testid="stSidebar"] * {
    color: #dbeafe;
}

/* HEADINGS */

h1, h2, h3, h4 {
    color: #f8fafc !important;
    font-weight: 700 !important;
}

p, label {
    color: #cbd5e1;
}

/* HERO */

.hero-card {
    position: relative;
    overflow: hidden;
    padding: 38px 34px;
    border-radius: 22px;
    background:
        radial-gradient(circle at 85% 20%,
            rgba(6, 182, 212, 0.20), transparent 35%),
        linear-gradient(120deg,
            rgba(124, 58, 237, 0.25),
            rgba(30, 41, 70, 0.75),
            rgba(8, 145, 178, 0.14));
    border: 1px solid rgba(139, 92, 246, 0.42);
    box-shadow: 0 15px 45px rgba(0, 0, 0, 0.25);
    margin-bottom: 25px;
}

.hero-label {
    color: #67e8f9;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 3px;
    margin-bottom: 14px;
}

.hero-title {
    font-size: 43px;
    line-height: 1.2;
    font-weight: 850;
    color: #ffffff;
    margin-bottom: 12px;
}

.hero-subtitle {
    color: #cbd5e1;
    font-size: 15px;
    line-height: 1.8;
    max-width: 720px;
}

.hero-tag {
    display: inline-block;
    margin-top: 22px;
    padding: 7px 13px;
    border-radius: 30px;
    background: rgba(103, 232, 249, 0.10);
    border: 1px solid rgba(103, 232, 249, 0.28);
    color: #67e8f9;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 1px;
}

/* SECTION LABEL */

.section-label {
    color: #67e8f9;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2.5px;
    margin-bottom: 8px;
}

/* METRIC CARDS */

div[data-testid="stMetric"] {
    background: linear-gradient(
        145deg,
        rgba(35, 48, 79, 0.92),
        rgba(19, 28, 51, 0.90)
    );
    border: 1px solid rgba(139, 92, 246, 0.30);
    border-radius: 17px;
    padding: 19px;
    box-shadow: 0 9px 25px rgba(0, 0, 0, 0.20);
    transition: all 0.25s ease;
}

div[data-testid="stMetric"]:hover {
    transform: translateY(-4px);
    border-color: #8b5cf6;
    box-shadow: 0 10px 30px rgba(124, 58, 237, 0.20);
}

div[data-testid="stMetricValue"] {
    color: #67e8f9 !important;
    font-weight: 800;
}

div[data-testid="stMetricLabel"] {
    color: #cbd5e1 !important;
}

/* BUTTONS */

.stButton > button,
.stDownloadButton > button {
    background: linear-gradient(100deg, #7c3aed, #2563eb);
    color: #ffffff !important;
    border: 1px solid rgba(167, 139, 250, 0.35);
    border-radius: 12px;
    min-height: 44px;
    font-weight: 700;
    transition: all 0.25s ease;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background: linear-gradient(100deg, #9333ea, #0891b2);
    box-shadow: 0 0 22px rgba(124, 58, 237, 0.40);
    transform: translateY(-2px);
}

/* INPUTS */

.stTextArea textarea,
.stTextInput input {
    background: rgba(12, 20, 39, 0.96) !important;
    color: #e2e8f0 !important;
    border: 1px solid #394968 !important;
    border-radius: 12px !important;
}

.stTextArea textarea:focus,
.stTextInput input:focus {
    border-color: #8b5cf6 !important;
    box-shadow: 0 0 12px rgba(139, 92, 246, 0.20);
}

/* TABS */

button[data-baseweb="tab"] {
    color: #aebed4 !important;
    font-weight: 650;
}

button[data-baseweb="tab"][aria-selected="true"] {
    color: #67e8f9 !important;
    border-bottom-color: #8b5cf6 !important;
}

/* EXPANDERS */

div[data-testid="stExpander"] {
    background: rgba(30, 41, 70, 0.50);
    border: 1px solid rgba(139, 92, 246, 0.25);
    border-radius: 13px;
}

/* CODE */

.stCodeBlock {
    border: 1px solid rgba(103, 232, 249, 0.25);
    border-radius: 12px;
}

/* DIVIDERS */

hr {
    border-color: rgba(148, 163, 184, 0.18);
}

/* ALERTS */

div[data-testid="stAlert"] {
    border-radius: 12px;
}

/* AGENT CARDS */

.agent-card {
    background: linear-gradient(
        145deg,
        rgba(31, 42, 72, 0.85),
        rgba(17, 24, 45, 0.90)
    );
    border: 1px solid rgba(103, 232, 249, 0.17);
    border-radius: 15px;
    padding: 17px;
    min-height: 125px;
    margin-bottom: 8px;
}

.agent-icon {
    font-size: 25px;
    margin-bottom: 9px;
}

.agent-name {
    color: #f8fafc;
    font-size: 14px;
    font-weight: 750;
}

.agent-description {
    color: #94a3b8;
    font-size: 11px;
    margin-top: 6px;
}

/* WORKFLOW MONITOR */

.workflow-card {
    background: linear-gradient(
        145deg,
        rgba(31, 42, 72, 0.85),
        rgba(17, 24, 45, 0.95)
    );
    border: 1px solid rgba(139, 92, 246, 0.30);
    border-radius: 15px;
    padding: 17px;
    margin-bottom: 8px;
}

.workflow-agent {
    color: #f8fafc;
    font-size: 14px;
    font-weight: 700;
}

.workflow-status {
    font-size: 12px;
    font-weight: 700;
}

/* FOOTER */

.footer {
    text-align: center;
    padding: 24px 10px;
    color: #94a3b8;
    font-size: 12px;
    line-height: 2;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# HELPER FUNCTIONS
# =========================================================

def get_issue_list(data):

    if isinstance(data, list):
        return data

    if isinstance(data, dict):

        for key in ("issues", "review", "findings"):

            value = data.get(key)

            if isinstance(value, list):
                return value

    return []


def get_severity_count(issues, severity):

    return sum(
        1 for issue in issues
        if isinstance(issue, dict)
        and str(issue.get("severity", "")).upper() == severity
    )


def show_json(title, data):

    st.markdown(f"### {title}")

    if data:
        st.json(data)
    else:
        st.info("No data available.")


def render_agent_status(name, status):

    icon = AGENT_ICONS.get(name, "🤖")

    st.markdown(
        f"""
        <div class="workflow-card">
            <div class="workflow-agent">
                {icon} {name}
            </div>
            <div class="workflow-status">
                {status}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown("## 🤖 DevMate AI")
    st.caption("INTELLIGENT DEVELOPMENT PLATFORM")

    st.divider()

    st.markdown("### 🖥️ System Status")

    try:

        health_response = requests.get(
            f"{API_URL}/health",
            timeout=5
        )

        if health_response.ok:

            health_data = health_response.json()

            st.success("Backend Connected")

            st.caption(
                f"Workflow: {health_data.get('workflow', 'LangGraph')}"
            )

            st.caption(
                f"AI Model: {health_data.get('ai_model', 'Gemini')}"
            )

        else:
            st.error("Backend Error")

    except requests.RequestException:

        st.error("Backend Offline")
        st.caption("Start FastAPI in another terminal.")

    st.divider()

    st.markdown("### 🧠 AI Agent Network")

    for name in AGENT_NAMES:
        st.markdown(
            f"{AGENT_ICONS[name]}  {name}"
        )

    st.divider()

    st.markdown("### ⚡ Technology Stack")

    st.markdown("""
    - 🐍 Python
    - ⚡ FastAPI
    - 🔗 LangGraph
    - 🧠 Gemini
    - 📚 ChromaDB
    - 🎨 Streamlit
    """)

    st.divider()

    if st.button(
        "🗑️ Clear Results",
        use_container_width=True
    ):

        for key in (
            "devmate_results",
            "devmate_code",
            "devmate_question"
        ):
            st.session_state.pop(key, None)

        st.rerun()

    st.caption("DevMate AI | Portfolio Project")


# =========================================================
# HERO SECTION
# =========================================================

st.html("""
<div class="hero-card">

    <div class="hero-label">
        INTELLIGENT DEVELOPMENT PLATFORM
    </div>

    <div class="hero-title">
        🤖 DevMate AI
    </div>

    <div class="hero-subtitle">
        Your AI-powered software development assistant.
        Analyze source code, detect bugs, generate fix suggestions,
        review code quality and understand programming concepts
        with an intelligent multi-agent system.
    </div>

    <div class="hero-tag">
        ✦ MULTI-AGENT AI &nbsp; • &nbsp;
        LANGGRAPH &nbsp; • &nbsp;
        GEMINI POWERED
    </div>

</div>
""")


# =========================================================
# AGENT NETWORK OVERVIEW
# =========================================================

st.markdown(
    '<div class="section-label">YOUR AI DEVELOPMENT TEAM</div>',
    unsafe_allow_html=True
)

st.header("Meet Your AI Agents")

agent_columns = st.columns(3)

for index, name in enumerate(AGENT_NAMES):

    with agent_columns[index % 3]:

        st.markdown(
            f"""
            <div class="agent-card">
                <div class="agent-icon">
                    {AGENT_ICONS[name]}
                </div>
                <div class="agent-name">
                    {name}
                </div>
                <div class="agent-description">
                    {AGENT_DESCRIPTIONS[name]}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


# =========================================================
# CODE WORKSPACE
# =========================================================

st.divider()

st.markdown(
    '<div class="section-label">CODE INTELLIGENCE WORKSPACE</div>',
    unsafe_allow_html=True
)

st.header("📝 Analyze Your Python Code")

st.caption(
    "Submit your Python source code to the DevMate AI multi-agent workflow."
)

default_code = '''def add_item(item, items=[]):
    items.append(item)
    return items

def calculate(a, b):
    return eval("a + b")
'''

code = st.text_area(
    "Python Source Code",
    value=default_code,
    height=280,
    key="code_input"
)

question = st.text_input(
    "💬 Ask the Research Agent (optional)",
    placeholder="Example: How do mutable default arguments work in Python?"
)

run_button = st.button(
    "🚀 Run AI Code Analysis",
    type="primary",
    use_container_width=True
)


# =========================================================
# LIVE WORKFLOW EXECUTION
# =========================================================

if run_button:

    if not code.strip():

        st.warning("Please enter Python code first.")

    else:

        payload = {
            "code": code,
            "question": question,
            "run_tests": False
        }

        st.divider()

        st.subheader("⚡ Live Workflow Monitor")

        progress_bar = st.progress(0)

        progress_text = st.empty()

        completed_count = st.empty()

        status_columns = st.columns(3)

        status_placeholders = {}

        for index, name in enumerate(AGENT_NAMES):

            with status_columns[index % 3]:

                status_placeholders[name] = st.empty()

                status_placeholders[name].markdown(
                    f"⏳ **{name}** — Waiting"
                )

        progress_text.info(
            "🤖 Connecting to DevMate AI..."
        )

        completed_agents = set()
        final_response = None
        workflow_error = None

        current_event = None

        try:

            with requests.post(
                f"{API_URL}/run-workflow-stream",
                json=payload,
                stream=True,
                timeout=(10, 600)
            ) as response:

                response.raise_for_status()

                # Read Server-Sent Events
                for line in response.iter_lines(
                    decode_unicode=True
                ):

                    if not line:
                        current_event = None
                        continue

                    if isinstance(line, bytes):
                        line = line.decode("utf-8")

                    if line.startswith("event:"):

                        current_event = line[6:].strip()

                    elif line.startswith("data:"):

                        event_data = line[5:].strip()

                        if not event_data:
                            continue

                        event = json.loads(event_data)

                        # ---------------------------------
                        # PROGRESS EVENT
                        # ---------------------------------

                        if current_event == "progress":

                            status = event.get("status")

                            if status == "started":

                                progress_text.info(
                                    "🚀 DevMate AI workflow started..."
                                )

                            elif status == "completed":

                                agent_name = event.get("agent")

                                if agent_name in status_placeholders:

                                    completed_agents.add(agent_name)

                                    status_placeholders[
                                        agent_name
                                    ].markdown(
                                        f"✅ **{agent_name}** — Completed"
                                    )

                                progress = event.get(
                                    "progress_percent", 0
                                )

                                progress_bar.progress(
                                    min(int(progress), 100)
                                )

                                completed_count.metric(
                                    "Agents Completed",
                                    f"{event.get('completed_agents', 0)} / "
                                    f"{event.get('total_agents', 6)}"
                                )

                                progress_text.info(
                                    f"⚡ {agent_name} completed"
                                )

                            elif status == "failed":

                                progress_text.error(
                                    event.get(
                                        "message",
                                        "Workflow failed."
                                    )
                                )

                        # ---------------------------------
                        # WORKFLOW COMPLETED
                        # ---------------------------------

                        elif current_event == "workflow_completed":

                            final_response = event

                        # ---------------------------------
                        # WORKFLOW ERROR
                        # ---------------------------------

                        elif current_event == "workflow_error":

                            workflow_error = event.get(
                                "message",
                                "Unknown workflow error."
                            )

            # ---------------------------------------------
            # DISPLAY FINAL RESULT
            # ---------------------------------------------

            if workflow_error:

                st.error(
                    f"Workflow failed: {workflow_error}"
                )

            elif final_response:

                if final_response.get("status") == "success":

                    results = final_response.get("results", {})

                    st.session_state["devmate_results"] = results

                    st.session_state["devmate_code"] = code

                    st.session_state["devmate_question"] = question

                    progress_bar.progress(100)

                    progress_text.success(
                        "🎉 All workflow agents completed successfully!"
                    )

                    st.success(
                        "DevMate AI analysis completed successfully!"
                    )

                else:

                    st.error(
                        "The workflow did not complete successfully."
                    )

            else:

                st.error(
                    "No final workflow result was received from the backend."
                )

        except requests.exceptions.Timeout:

            st.error(
                "Request timed out. Please check the backend and try again."
            )

        except requests.exceptions.RequestException as error:

            st.error(
                f"Backend connection failed: {error}"
            )

        except json.JSONDecodeError:

            st.error(
                "Could not read a progress event from the backend."
            )

        except Exception as error:

            st.error(
                f"Unexpected error: {error}"
            )


# =========================================================
# RESULTS DASHBOARD
# =========================================================

if "devmate_results" in st.session_state:

    results = st.session_state["devmate_results"]

    analysis = results.get("code_analysis", {})
    bug_report = results.get("bug_report", {})
    fix_report = results.get("fix_suggestions", {})
    review_report = results.get("review_report", {})
    research = results.get("research_results", {})
    explanation = results.get("explanation_report", {})

    bugs = get_issue_list(bug_report)

    suggestions = fix_report.get("suggestions", [])

    review_issues = get_issue_list(review_report)

    bug_count = bug_report.get(
        "total_issues",
        len(bugs)
    )

    fix_count = fix_report.get(
        "total_suggestions",
        len(suggestions)
    )

    review_count = review_report.get(
        "total_issues",
        len(review_issues)
    )

    rag_results = research.get("results", [])

    rag_count = research.get(
        "total_results",
        len(rag_results)
    )

    # -----------------------------------------------------
    # METRICS
    # -----------------------------------------------------

    st.divider()

    st.markdown(
        '<div class="section-label">LIVE ANALYSIS RESULTS</div>',
        unsafe_allow_html=True
    )

    st.header("📊 Development Insights")

    metric1, metric2, metric3, metric4 = st.columns(4)

    metric1.metric("🐞 Bugs Detected", bug_count)

    metric2.metric("🛠️ Fix Suggestions", fix_count)

    metric3.metric("📋 Review Issues", review_count)

    metric4.metric("📚 RAG Results", rag_count)

    # -----------------------------------------------------
    # SEVERITY
    # -----------------------------------------------------

    st.divider()

    st.subheader("🚦 Bug Severity Analysis")

    high = get_severity_count(bugs, "HIGH")

    medium = get_severity_count(bugs, "MEDIUM")

    low = get_severity_count(bugs, "LOW")

    sev1, sev2, sev3 = st.columns(3)

    sev1.metric("🔴 HIGH", high)

    sev2.metric("🟠 MEDIUM", medium)

    sev3.metric("🟢 LOW", low)

    # -----------------------------------------------------
    # AGENT OUTPUTS
    # -----------------------------------------------------

    st.divider()

    st.markdown(
        '<div class="section-label">INTELLIGENT AGENT OUTPUT</div>',
        unsafe_allow_html=True
    )

    st.header("🤖 Multi-Agent Analysis")

    tabs = st.tabs([
        "📈 Code Analysis",
        "🐞 Bug Detection",
        "🛠️ Fix Suggestions",
        "📋 Code Review",
        "📚 RAG Research",
        "✨ Gemini AI"
    ])

    # CODE ANALYSIS
    with tabs[0]:

        show_json(
            "Code Analyzer Agent",
            analysis
        )

    # BUG DETECTION
    with tabs[1]:

        st.subheader("Bug Detection Agent")

        if bugs:

            for index, issue in enumerate(bugs, start=1):

                if not isinstance(issue, dict):

                    st.write(issue)
                    continue

                severity = str(
                    issue.get("severity", "UNKNOWN")
                ).upper()

                issue_name = (
                    issue.get("issue")
                    or issue.get("type")
                    or issue.get("message")
                    or f"Issue {index}"
                )

                if severity == "HIGH":

                    st.error(
                        f"🔴 HIGH | {issue_name}"
                    )

                elif severity == "MEDIUM":

                    st.warning(
                        f"🟠 MEDIUM | {issue_name}"
                    )

                else:

                    st.info(
                        f"🟢 {severity} | {issue_name}"
                    )

                st.json(issue)

        else:

            st.success("No bugs detected.")

        with st.expander("View complete bug report"):

            st.json(bug_report)

    # FIX SUGGESTIONS
    with tabs[2]:

        st.subheader("Code Fix Agent")

        if suggestions:

            for index, item in enumerate(
                suggestions,
                start=1
            ):

                if not isinstance(item, dict):
                    st.write(item)
                    continue

                with st.expander(
                    f"Suggestion {index}: "
                    f"{item.get('issue', 'Improvement')}",
                    expanded=True
                ):

                    st.write(
                        item.get("explanation", "")
                    )

                    st.markdown(
                        "**Recommended Improvement**"
                    )

                    st.info(
                        item.get("suggestion", "")
                    )

                    if item.get("example"):

                        st.markdown("**Example Code**")

                        st.code(
                            item["example"],
                            language="python"
                        )

        else:

            st.success("No fix suggestions available.")

    # CODE REVIEW
    with tabs[3]:

        show_json(
            "Code Review Agent",
            review_report
        )

    # RAG RESEARCH
    with tabs[4]:

        st.subheader(
            "Research Agent - Retrieval Augmented Generation"
        )

        st.caption(
            "Retrieved knowledge from your local documentation database."
        )

        show_json(
            "RAG Retrieval Results",
            research
        )

    # GEMINI EXPLANATION
    with tabs[5]:

        st.subheader(
            "Gemini AI Explanation Agent"
        )

        if explanation.get("status") == "success":

            st.success(
                "Gemini explanation generated successfully."
            )

            st.markdown(
                explanation.get("explanation", "")
            )

        else:

            st.warning(
                "AI explanation is unavailable."
            )

            st.json(explanation)

    # -----------------------------------------------------
    # EXPORT REPORT
    # -----------------------------------------------------

    st.divider()

    st.markdown(
        '<div class="section-label">REPORT MANAGEMENT</div>',
        unsafe_allow_html=True
    )

    st.header("📥 Export Analysis")

    report = {
        "project": "DevMate AI",
        "generated_at": datetime.now().isoformat(),
        "code": st.session_state.get(
            "devmate_code", ""
        ),
        "question": st.session_state.get(
            "devmate_question", ""
        ),
        "results": results
    }

    report_json = json.dumps(
        report,
        indent=4,
        ensure_ascii=False,
        default=str
    )

    st.download_button(
        "⬇️ Download Analysis Report",
        data=report_json,
        file_name="devmate_analysis_report.json",
        mime="application/json",
        use_container_width=True
    )


# =========================================================
# EMPTY DASHBOARD STATE
# =========================================================

else:

    st.divider()

    st.html("""
    <div class="hero-card">

        <div class="hero-label">
            READY TO ANALYZE
        </div>

        <div style="
            font-size:23px;
            font-weight:750;
            color:#ffffff;
            margin-bottom:10px;
        ">
            Your intelligent coding workspace is ready.
        </div>

        <div class="hero-subtitle">
            Enter your Python code above and launch the
            multi-agent workflow to receive intelligent
            code analysis, bug detection and AI recommendations.
        </div>

    </div>
    """)


# =========================================================
# FOOTER
# =========================================================

st.html("""
<div class="footer">

    <strong style="color:#67e8f9;">
        🤖 DevMate AI
    </strong>

    <br>

    Multi-Agent AI Software Development Assistant

    <br>

    Built with Python • FastAPI • LangGraph • Gemini • ChromaDB • Streamlit

    <br>

    © 2026 DevMate AI | Intelligent Development Platform

</div>
""")
