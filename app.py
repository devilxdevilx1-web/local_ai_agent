

import streamlit as st
import os
from main_controller import process_query
from llm.local_llm import check_ollama_status
from memory.memory_manager import clear_history

# ==============================
# PAGE CONFIG
# ==============================
st.set_page_config(
    page_title="Local AI Agent",
    page_icon="🤖",
    layout="wide"
)

# ==============================
# SESSION STATE
# ==============================
if "messages" not in st.session_state:
    st.session_state.messages = []

if "session_id" not in st.session_state:
    import uuid
    st.session_state.session_id = str(uuid.uuid4())[:8]

if "processing" not in st.session_state:
    st.session_state.processing = False

# ==============================
# SIDEBAR
# ==============================
with st.sidebar:
    st.title("🤖 Local AI Agent")
    st.markdown("---")

    st.subheader("Python curriculum")

    from knowledge.knowledge_search import list_all_topics
    from knowledge.python_knowledge_base import CATEGORIES

    selected_cat = st.selectbox(
        "Category",
        ["all"] + list(CATEGORIES.keys())
    )

    topics = list_all_topics()
    if selected_cat != "all":
        topics = [t for t in topics if t["category"] == selected_cat]

    difficulty_colors = {
        "beginner": "🟢",
        "intermediate": "🟡",
        "advanced": "🔴"
    }

    for t in topics:
        emoji = difficulty_colors.get(t["difficulty"], "⚪")
        if st.button(f"{emoji} {t['topic']}", key=f"topic_{t['id']}", use_container_width=True):
            st.session_state.messages.append({
                "role": "user",
                "content": f"teach me {t['topic']}"
            })
            st.rerun()

    st.markdown("---")

    # STATUS
    st.subheader("System Status")
    status = check_ollama_status()

    if status["running"]:
        st.success("✅ Ollama is running")
    else:
        st.error("❌ Ollama is not running")
        st.code("ollama serve", language="bash")

    st.markdown("---")

    st.subheader("Session")
    st.caption(f"Session ID: {st.session_state.session_id}")

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        clear_history(st.session_state.session_id)
        st.rerun()

# ==============================
# CHAT UI
# ==============================
st.title("Chat")

# Show chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

        if msg.get("steps"):
            with st.expander("📋 Show steps"):
                for step in msg["steps"]:
                    st.text(step)

        # ✅ SAFE IMAGE RENDER
        if msg.get("plot_path") and os.path.exists(msg["plot_path"]):
            st.image(msg["plot_path"], use_container_width=True)

        if msg.get("engine_used") and msg["role"] == "assistant":
            engine_colors = {
                "math": "🔢",
                "python": "🐍",
                "combined": "🔗",
                "general": "💬"
            }
            st.caption(f"{engine_colors.get(msg['engine_used'], '🤖')} Engine: {msg['engine_used']}")

# ==============================
# INPUT
# ==============================
if prompt := st.chat_input("Ask me anything..."):

    # Prevent double execution
    if st.session_state.processing:
        st.stop()

    st.session_state.processing = True

    # Show user message
    with st.chat_message("user"):
        st.markdown(prompt)

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    # Assistant response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            result = process_query(prompt, st.session_state.session_id)

        st.markdown(result["response"])

        if result.get("steps"):
            with st.expander("📋 Show steps"):
                for step in result["steps"]:
                    st.text(step)

        # ✅ SAFE PLOT DISPLAY
        plot_path = result.get("plot_path")
        if plot_path and os.path.exists(plot_path):
            st.image(plot_path, use_container_width=True)

        engine_colors = {
            "math": "🔢",
            "python": "🐍",
            "combined": "🔗",
            "general": "💬"
        }
        st.caption(f"{engine_colors.get(result.get('engine_used'), '🤖')} Engine: {result.get('engine_used')}")

    # Save response
    st.session_state.messages.append({
        "role": "assistant",
        "content": result["response"],
        "steps": result.get("steps", []),
        "plot_path": result.get("plot_path"),
        "engine_used": result.get("engine_used")
    })

    st.session_state.processing = False