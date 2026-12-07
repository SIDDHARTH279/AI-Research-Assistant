import html
import time
import streamlit as st

import sys
from pathlib import Path

# Get project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Add project root to Python module search path
sys.path.insert(0, str(PROJECT_ROOT))


# =====================================================================
# Connect your existing LangGraph application here
# Example:
#   from graph import app as research_graph
# =====================================================================
from app.graph.workflow import build_research_graph

research_graph = build_research_graph()



def run_research(topic: str) -> dict:

    start_time = time.perf_counter()

    initial_state = {
        "query": topic,
        "is_valid_query": False,
        "validation_message": "",
        "search_results": [],
        "is_relevant": False,
        "relevance_message": "",
        "analysis": "",
        "report": ""
    }

    # Execute actual LangGraph workflow
    state = research_graph.invoke(initial_state)

    elapsed_ms = int(
        (time.perf_counter() - start_time) * 1000
    )

    return {
        "topic": topic,
        "report": state["report"],
        "sources": [
            {
                "id": f"SR-{idx}",
                "title": result.get("title", "Untitled"),
                "url": result.get("url", ""),
                "snippet": result.get("content", "")[:220]
            }
            for idx, result in enumerate(
                state["search_results"], start=1
            )
        ],
        "elapsed_ms": elapsed_ms
    }



# =====================================================================
# Page Configuration & Custom Dark UI Styling
# =====================================================================
st.set_page_config(
    page_title="Research RAG — AI Research Assistant",
    page_icon="📘",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
        /* Global Dark Theme */
        .stApp {
            background-color: #0b0f19;
            color: #e2e8f0;
        }
        header[data-testid="stHeader"] {
            background: transparent;
        }
        .block-container {
            padding-top: 1.5rem;
            padding-bottom: 2rem;
            max-width: 1400px;
        }

        /* Sidebar Styling */
        section[data-testid="stSidebar"] {
            background-color: #090d16;
            border-right: 1px solid #1e293b;
        }
        section[data-testid="stSidebar"] * {
            color: #cbd5e1;
        }

        /* Bordered Containers as Sleek Dark Cards */
        div[data-testid="stVerticalBlockBorderWrapper"] {
            background-color: #111827;
            border: 1px solid #1e293b !important;
            border-radius: 14px !important;
            padding: 0.4rem;
        }

        /* Text Area / Input Styling */
        .stTextArea textarea, .stTextInput input {
            background-color: #0b1120 !important;
            color: #f8fafc !important;
            border: 1px solid #1e293b !important;
            border-radius: 10px !important;
            font-size: 0.98rem !important;
        }
        .stTextArea textarea:focus, .stTextInput input:focus {
            border-color: #3b82f6 !important;
            box-shadow: 0 0 0 1px #3b82f6 !important;
        }

        /* Primary Research Button */
        div.stButton > button[kind="primary"] {
            background: linear-gradient(135deg, #2563eb, #1d4ed8);
            color: #ffffff;
            border: none;
            border-radius: 10px;
            padding: 0.55rem 1.4rem;
            font-weight: 600;
            transition: all 0.2s ease;
        }
        div.stButton > button[kind="primary"]:hover {
            background: linear-gradient(135deg, #3b82f6, #2563eb);
            box-shadow: 0 4px 14px rgba(37, 99, 235, 0.4);
        }

        /* Secondary Sidebar Buttons */
        section[data-testid="stSidebar"] div.stButton > button {
            background-color: #131c2e;
            border: 1px solid #1e293b;
            border-radius: 10px;
            text-align: left;
            justify-content: flex-start;
            color: #cbd5e1;
        }
        section[data-testid="stSidebar"] div.stButton > button:hover {
            border-color: #3b82f6;
            background-color: #172554;
            color: #ffffff;
        }

        /* Top Header Bar */
        .top-bar {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding-bottom: 1.1rem;
            margin-bottom: 1.2rem;
            border-bottom: 1px solid #1e293b;
        }
        .brand-wrap {
            display: flex;
            align-items: center;
            gap: 12px;
        }
        .brand-icon {
            width: 38px;
            height: 38px;
            border-radius: 10px;
            background: linear-gradient(135deg, #2563eb, #1d4ed8);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.2rem;
            box-shadow: 0 4px 12px rgba(37, 99, 235, 0.35);
        }
        .brand-title {
            font-size: 1.15rem;
            font-weight: 700;
            color: #f8fafc;
            margin: 0;
            line-height: 1.2;
        }
        .brand-sub {
            font-size: 0.75rem;
            color: #64748b;
            margin: 0;
        }
        .status-pill {
            background-color: #0f172a;
            border: 1px solid #1e293b;
            border-radius: 999px;
            padding: 6px 14px;
            font-size: 0.72rem;
            font-weight: 600;
            letter-spacing: 0.05em;
            color: #94a3b8;
            display: flex;
            align-items: center;
            gap: 8px;
        }
        .status-dot {
            width: 8px;
            height: 8px;
            background-color: #22c55e;
            border-radius: 50%;
            display: inline-block;
        }

        /* Synthesis Header & Metadata Badges */
        .synthesis-header {
            display: flex;
            align-items: center;
            gap: 12px;
            padding-bottom: 1rem;
            margin-bottom: 1rem;
            border-bottom: 1px solid #1e293b;
        }
        .quote-badge {
            background-color: #172554;
            color: #60a5fa;
            border-radius: 8px;
            padding: 6px 10px;
            font-weight: 700;
            font-size: 0.85rem;
        }
        .meta-row {
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
            align-items: center;
            font-size: 0.75rem;
            color: #64748b;
            margin-top: 2px;
        }
        .tag-pill {
            background-color: #1e293b;
            color: #93c5fd;
            padding: 2px 8px;
            border-radius: 6px;
            font-size: 0.72rem;
            font-weight: 600;
        }

        /* Citation Cards */
        .section-label {
            font-size: 0.75rem;
            font-weight: 700;
            letter-spacing: 0.08em;
            color: #64748b;
            text-transform: uppercase;
            margin-bottom: 0.75rem;
        }
        .citation-card {
            background-color: #111827;
            border: 1px solid #1e3a8a;
            border-radius: 12px;
            padding: 1rem;
            margin-bottom: 0.85rem;
            transition: border-color 0.2s ease;
        }
        .citation-card:hover {
            border-color: #3b82f6;
        }
        .citation-top {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 0.45rem;
        }
        .sr-badge {
            background-color: #172554;
            color: #60a5fa;
            font-size: 0.7rem;
            font-weight: 700;
            padding: 2px 8px;
            border-radius: 5px;
        }
        .citation-title {
            font-size: 0.88rem;
            font-weight: 600;
            color: #f1f5f9;
            margin-bottom: 0.5rem;
            word-break: break-word;
        }
        .citation-snippet {
            background-color: #0b0f19;
            border-left: 2px solid #2563eb;
            padding: 0.55rem 0.7rem;
            border-radius: 6px;
            font-size: 0.78rem;
            font-style: italic;
            color: #94a3b8;
            margin-bottom: 0.65rem;
        }
        .citation-link {
            display: inline-block;
            font-size: 0.78rem;
            font-weight: 600;
            color: #60a5fa !important;
            text-decoration: none;
        }
        .citation-link:hover {
            text-decoration: underline;
        }

        /* Sidebar Stats Card */
        .stats-box {
            background-color: #111827;
            border: 1px solid #1e293b;
            border-radius: 12px;
            padding: 0.9rem 1rem;
            margin-top: 1.5rem;
        }
        .stats-row {
            display: flex;
            justify-content: space-between;
            font-size: 0.8rem;
            margin-top: 0.45rem;
            color: #94a3b8;
        }
        .stats-val {
            background-color: #0b0f19;
            color: #f8fafc;
            padding: 1px 8px;
            border-radius: 6px;
            font-weight: 600;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# =====================================================================
# Session State Initialization
# =====================================================================
if "history" not in st.session_state:
    st.session_state.history = []
if "active_index" not in st.session_state:
    st.session_state.active_index = None

# =====================================================================
# Sidebar — Workspaces / Research History & Metrics
# =====================================================================
with st.sidebar:
    st.markdown('<div class="section-label">WORKSPACES & HISTORY</div>', unsafe_allow_html=True)

    if st.button("＋ New Research Topic", use_container_width=True):
        st.session_state.active_index = None

    if st.session_state.history:
        for idx, item in enumerate(reversed(st.session_state.history)):
            real_idx = len(st.session_state.history) - 1 - idx
            short_title = item["topic"][:28] + ("..." if len(item["topic"]) > 28 else "")
            if st.button(f"📁 {short_title}", key=f"hist_{real_idx}", use_container_width=True):
                st.session_state.active_index = real_idx
    else:
        st.caption("No research runs yet. Enter a topic to begin.")

    total_runs = len(st.session_state.history)
    total_sources = sum(len(r["sources"]) for r in st.session_state.history)

    st.markdown(
        f"""
        <div class="stats-box">
            <div class="section-label" style="margin-bottom:0.4rem;">WORKSPACE PERFORMANCE</div>
            <div class="stats-row">
                <span>Total Reports</span>
                <span class="stats-val">{total_runs}</span>
            </div>
            <div class="stats-row">
                <span>Source Citations</span>
                <span class="stats-val">{total_sources}</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# =====================================================================
# Top Header
# =====================================================================
engine_status = "LANGGRAPH CONNECTED" if research_graph is not None else "DEMO MODE (CONNECT GRAPH)"
st.markdown(
    f"""
    <div class="top-bar">
        <div class="brand-wrap">
            <div class="brand-icon">📘</div>
            <div>
                <p class="brand-title">Research RAG</p>
                <p class="brand-sub">LangGraph Autonomous Research Interface</p>
            </div>
        </div>
        <div class="status-pill">
            <span class="status-dot"></span> {engine_status}
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# =====================================================================
# Topic Input & Research Trigger
# =====================================================================
input_col, scope_col = st.columns([2.6, 1])

with input_col:
    with st.container(border=True):
        topic_input = st.text_area(
            "Research Topic",
            placeholder="Enter a research topic (e.g., Photometric Redshift Estimation in Astrophysics)...",
            height=95,
            label_visibility="collapsed",
        )
        btn_spacer, btn_col = st.columns([4, 1.2])
        with btn_col:
            start_research = st.button("➤ Ask AI", type="primary", use_container_width=True)

with scope_col:
    with st.container(border=True):
        st.markdown('<div class="section-label">RESEARCH SCOPE</div>', unsafe_allow_html=True)
        st.caption("🌐 Live Web & Document Retrieval")
        st.caption("🧠 Multi-Node LangGraph Synthesis")
        st.caption("🔗 Verified Original Source Links")

# =====================================================================
# Execute Research While Waiting
# =====================================================================
if start_research:
    cleaned_topic = topic_input.strip()
    if not cleaned_topic:
        st.warning("Please enter a research topic before clicking Ask AI.")
    else:
        with st.spinner("AI is researching your topic and compiling the report..."):
            result = run_research(cleaned_topic)
            st.session_state.history.append(result)
            st.session_state.active_index = len(st.session_state.history) - 1

# =====================================================================
# Display Generated Report & Original Source Links
# =====================================================================
if (
    st.session_state.active_index is not None
    and 0 <= st.session_state.active_index < len(st.session_state.history)
):
    current = st.session_state.history[st.session_state.active_index]
    report_col, sources_col = st.columns([2.3, 1])

    with report_col:
        with st.container(border=True):
            st.markdown(
                f"""
                <div class="synthesis-header">
                    <div class="quote-badge">❞</div>
                    <div>
                        <div style="font-weight:700; font-size:0.95rem; color:#f8fafc;">AI SYNTHESIS</div>
                        <div class="meta-row">
                            <span>⚡ LangGraph Agent</span>
                            <span>⏱ {current['elapsed_ms']} ms</span>
                            <span class="tag-pill">{len(current['sources'])} sources linked</span>
                        </div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.markdown(current["report"])

    with sources_col:
        st.markdown('<div class="section-label">SOURCE CITATIONS</div>', unsafe_allow_html=True)
        if current["sources"]:
            for src in current["sources"]:
                safe_id = html.escape(str(src["id"]))
                safe_title = html.escape(str(src["title"]))
                safe_snippet = html.escape(str(src["snippet"]))
                safe_url = html.escape(str(src["url"]), quote=True)

                st.markdown(
                    f"""
                    <div class="citation-card">
                        <div class="citation-top">
                            <span class="sr-badge">{safe_id}</span>
                            <span style="font-size:0.7rem; color:#64748b;">VERIFIED SOURCE</span>
                        </div>
                        <div class="citation-title">{safe_title}</div>
                        <div class="citation-snippet">"{safe_snippet}"</div>
                        <a class="citation-link" href="{safe_url}" target="_blank" rel="noopener noreferrer">
                            ↗ Open Original Source
                        </a>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
        else:
            st.info("No external source links were returned for this topic.")