import streamlit as st
from chain import load_graph, load_chain

st.set_page_config(
    page_title="GraphChat — ComixCanal",
    page_icon="💥",
    layout="centered",
    initial_sidebar_state="expanded"
)

st.markdown("""
<link href="https://fonts.googleapis.com/css2?family=Bangers&family=Comic+Neue:wght@400;700&display=swap" rel="stylesheet">

<style>
/* ── Base reset ── */
*, *::before, *::after { box-sizing: border-box; }

/* ── Halftone dot background ── */
[data-testid="stAppViewContainer"] {
    background-color: #1a0a00;
    background-image: radial-gradient(circle, #ff6b0055 1px, transparent 1px);
    background-size: 22px 22px;
}

[data-testid="stHeader"] { background: transparent !important; }

/* ── Main container ── */
[data-testid="stMain"] > div {
    padding-top: 1rem;
}

/* ── Hide default streamlit chrome ── */
#MainMenu, footer { visibility: hidden; }


/* ── HEADER ── */
.comic-header {
    text-align: center;
    padding: 2rem 1rem 1.2rem;
    position: relative;
}

.comic-title-wrap {
    display: inline-block;
    position: relative;
}

.comic-zap {
    position: absolute;
    font-family: 'Bangers', cursive;
    font-size: 1.1rem;
    color: #fff;
    background: #e63946;
    border: 3px solid #1a0a00;
    border-radius: 50%;
    width: 52px;
    height: 52px;
    display: flex;
    align-items: center;
    justify-content: center;
    transform: rotate(-15deg);
    top: -18px;
    right: -40px;
    animation: zapPulse 1.8s ease-in-out infinite;
    box-shadow: 3px 3px 0 #1a0a00;
}

@keyframes zapPulse {
    0%, 100% { transform: rotate(-15deg) scale(1); }
    50%       { transform: rotate(-15deg) scale(1.12); }
}

.comic-title {
    font-family: 'Bangers', cursive;
    font-size: 5rem;
    letter-spacing: 6px;
    color: #FFD60A;
    -webkit-text-stroke: 4px #1a0a00;
    text-shadow: 6px 6px 0 #e63946, 10px 10px 0 #1a0a00;
    line-height: 1;
    animation: titleFlicker 4s ease-in-out infinite;
}

@keyframes titleFlicker {
    0%, 90%, 100% { opacity: 1; }
    92%            { opacity: 0.85; }
    94%            { opacity: 1; }
}

.comic-caption {
    display: inline-block;
    background: #FFD60A;
    border: 3px solid #1a0a00;
    color: #1a0a00;
    font-family: 'Comic Neue', cursive;
    font-weight: 700;
    font-size: 0.95rem;
    padding: 5px 18px;
    margin-top: 10px;
    transform: rotate(-1deg);
    box-shadow: 3px 3px 0 #1a0a00;
    letter-spacing: 0.5px;
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: #12000a !important;
    border-right: 4px solid #FFD60A !important;
}

[data-testid="stSidebar"] > div {
    padding-top: 1.5rem;
}

.sidebar-title {
    font-family: 'Bangers', cursive;
    font-size: 1.6rem;
    letter-spacing: 3px;
    color: #FFD60A;
    -webkit-text-stroke: 1px #1a0a00;
    text-align: center;
    background: #e63946;
    border: 3px solid #FFD60A;
    padding: 8px 0;
    margin-bottom: 1rem;
    text-shadow: 2px 2px 0 #1a0a00;
}

/* sidebar buttons */
[data-testid="stSidebar"] .stButton > button {
    background: #1a0a00 !important;
    color: #FFD60A !important;
    border: 2.5px solid #FFD60A !important;
    border-radius: 0 !important;
    font-family: 'Comic Neue', cursive !important;
    font-weight: 700 !important;
    font-size: 0.82rem !important;
    text-align: left !important;
    width: 100% !important;
    padding: 8px 12px !important;
    margin-bottom: 6px !important;
    transition: all 0.15s !important;
    box-shadow: 3px 3px 0 #FFD60A !important;
}

[data-testid="stSidebar"] .stButton > button:hover {
    background: #FFD60A !important;
    color: #1a0a00 !important;
    transform: translate(-2px, -2px) !important;
    box-shadow: 5px 5px 0 #e63946 !important;
}

/* clear button override */
[data-testid="stSidebar"] .stButton:last-child > button {
    background: #e63946 !important;
    color: #fff !important;
    border-color: #fff !important;
    box-shadow: 3px 3px 0 #fff !important;
    text-align: center !important;
}

[data-testid="stSidebar"] .stButton:last-child > button:hover {
    background: #fff !important;
    color: #e63946 !important;
}

/* ── Chat messages ── */
[data-testid="stChatMessage"] {
    background: transparent !important;
    border: none !important;
    padding: 0.3rem 0 !important;
}

/* User bubble */
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) .stMarkdown {
    background: #FFD60A;
    color: #1a0a00;
    border: 3px solid #1a0a00;
    border-radius: 18px 18px 4px 18px;
    padding: 12px 18px;
    font-family: 'Comic Neue', cursive;
    font-weight: 700;
    font-size: 1rem;
    box-shadow: 4px 4px 0 #1a0a00;
    display: inline-block;
    max-width: 85%;
    float: right;
}

/* Assistant bubble */
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]) .stMarkdown {
    background: #fff;
    color: #1a0a00;
    border: 3px solid #1a0a00;
    border-radius: 18px 18px 18px 4px;
    padding: 12px 18px;
    font-family: 'Comic Neue', cursive;
    font-weight: 400;
    font-size: 1rem;
    box-shadow: 4px 4px 0 #e63946;
    display: inline-block;
    max-width: 85%;
}

/* ── Chat input ── */
[data-testid="stChatInput"] textarea {
    background: #1a0a00 !important;
    color: #FFD60A !important;
    border: 3px solid #FFD60A !important;
    border-radius: 0 !important;
    font-family: 'Comic Neue', cursive !important;
    font-size: 1rem !important;
    box-shadow: 4px 4px 0 #e63946 !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #ff6b00aa !important;
}

[data-testid="stChatInput"] button {
    background: #e63946 !important;
    border-radius: 0 !important;
    border: 2px solid #FFD60A !important;
}

/* ── Expander (Cypher) ── */
[data-testid="stExpander"] {
    background: #12000a !important;
    border: 2px dashed #FFD60A !important;
    border-radius: 0 !important;
}

[data-testid="stExpander"] summary {
    color: #FFD60A !important;
    font-family: 'Comic Neue', cursive !important;
    font-weight: 700 !important;
}

/* ── Spinner ── */
[data-testid="stSpinner"] p {
    font-family: 'Bangers', cursive !important;
    font-size: 1.3rem !important;
    letter-spacing: 3px !important;
    color: #FFD60A !important;
}

/* ── Divider ── */
hr {
    border-color: #FFD60A55 !important;
}

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 8px; }
::-webkit-scrollbar-track { background: #1a0a00; }
::-webkit-scrollbar-thumb { background: #FFD60A; border-radius: 0; }
</style>
""", unsafe_allow_html=True)


# ── Header ──
st.markdown("""
<div class="comic-header">
    <div class="comic-title-wrap">
        <div class="comic-zap">POW!</div>
        <div class="comic-title">GRAPHCHAT</div>
    </div>
    <br>
    <span class="comic-caption">⚡ Powered by the ComixCanal Knowledge Graph ⚡</span>
</div>
""", unsafe_allow_html=True)


# ── Chain init ──
@st.cache_resource
def init_chain():
    graph = load_graph()
    return load_chain(graph)

chain = init_chain()

if "messages" not in st.session_state:
    st.session_state.messages = []

# ── Sidebar ──
with st.sidebar:
    st.markdown('<div class="sidebar-title">📖 ISSUE INDEX</div>', unsafe_allow_html=True)

    EXAMPLES = [
        "Who are the top authors at ComixCanal Press?",
        "Which comics belong to the Horror genre?",
        "What is the highest rated comic?",
        "List all comics published by ComixCanal Press",
        "Which author wrote the most comics?",
        "Show me all Fantasy comics",
        "Which British authors are in the graph?",
    ]

    for q in EXAMPLES:
        if st.button(q, use_container_width=True):
            st.session_state.pending_question = q

    st.divider()
    if st.button("💥 CLEAR CHAT", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

# ── Render history ──
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg["role"] == "assistant" and msg.get("cypher"):
            with st.expander("🔍 View Generated Cypher"):
                st.code(msg["cypher"], language="cypher")

# ── Handle input ──
question = st.chat_input("Ask anything about ComixCanal...")

if "pending_question" in st.session_state:
    question = st.session_state.pop("pending_question")

if question:
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("THINKING..."):
            try:
                result = chain.invoke({"query": question})
                answer = result.get("result", "I couldn't find an answer.")
                steps = result.get("intermediate_steps", [])
                cypher = steps[0].get("query", "") if steps else ""

                st.markdown(answer)
                if cypher:
                    with st.expander("🔍 View Generated Cypher"):
                        st.code(cypher, language="cypher")

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "cypher": cypher,
                })

            except Exception as e:
                err = f"Something went wrong: {str(e)}"
                st.error(err)
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": err,
                    "cypher": "",
                })
