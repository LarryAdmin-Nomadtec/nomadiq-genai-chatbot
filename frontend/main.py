import streamlit as st
from backend import chatbot as backend

LOGO_PATH = "assets/nomadtec_logo.png"

st.set_page_config(
    page_title="NomadIQ Bedrock Assistant",
    page_icon="🐪",
    layout="wide",
)

st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #f7fbff 0%, #ffffff 50%, #edf6ff 100%);
    }

    .block-container {
        padding-top: 2.5rem;
        padding-left: 3rem;
        padding-right: 3rem;
        max-width: 1500px;
    }

    section[data-testid="stSidebar"] {
        background: #ffffff;
        border-right: 4px solid #0b66d8;
        box-shadow: 8px 0 28px rgba(15, 23, 42, 0.05);
    }

    section[data-testid="stSidebar"] img {
        margin-top: 30px;
        margin-bottom: 25px;
        transform: scale(1.15);
    }

    section[data-testid="stSidebar"] button {
        border-radius: 14px;
        border: 1px solid #cfe0f6;
        background: linear-gradient(135deg, #eef6ff 0%, #ffffff 100%);
        color: #0b4fb3;
        font-weight: 700;
        height: 48px;
        box-shadow: 0 4px 14px rgba(15, 23, 42, 0.04);
    }

    section[data-testid="stSidebar"] button:hover {
        border-color: #0b66d8;
        color: #0b66d8;
        background: #e8f2ff;
    }

    .sidebar-card {
        background: #ffffff;
        border: 1px solid #dbe7f6;
        border-radius: 18px;
        padding: 22px;
        margin-top: 20px;
        box-shadow: 0 8px 24px rgba(15, 23, 42, 0.06);
        line-height: 1.65;
    }

    .hero {
        margin-top: 35px;
        margin-bottom: 25px;
    }

    .title {
        font-size: 56px;
        line-height: 1.05;
        font-weight: 900;
        color: #10213d;
        letter-spacing: -1.6px;
        margin-bottom: 16px;
    }

    .subtitle {
        font-size: 20px;
        color: #0b66d8;
        font-weight: 600;
        margin-bottom: 10px;
    }

    .description {
        font-size: 17px;
        color: #475569;
        max-width: 920px;
        line-height: 1.7;
        margin-bottom: 28px;
    }

    .badge {
        display: inline-block;
        padding: 13px 24px;
        border-radius: 16px;
        border: 1px solid #dbe7f6;
        background: rgba(255, 255, 255, 0.92);
        margin: 7px 12px 7px 0;
        font-weight: 750;
        color: #10213d;
        box-shadow: 0 6px 18px rgba(15, 23, 42, 0.05);
    }

    .section-line {
        border-top: 2px solid #0b66d8;
        margin: 34px 0 26px 0;
        width: 100%;
    }

    .chat-shell {
        background: rgba(255, 255, 255, 0.65);
        border: 1px solid #dbe7f6;
        border-radius: 24px;
        padding: 24px;
        box-shadow: 0 10px 34px rgba(15, 23, 42, 0.06);
        min-height: 420px;
    }

    [data-testid="stChatMessage"] {
        background: #ffffff;
        border: 1px solid #e0ecfa;
        border-radius: 20px;
        padding: 18px;
        box-shadow: 0 6px 20px rgba(15, 23, 42, 0.05);
        margin-bottom: 16px;
    }

    [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) {
        background: linear-gradient(135deg, #e8f2ff 0%, #ffffff 100%);
        border: 1px solid #cfe0f6;
    }

    [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]) {
        background: #ffffff;
        border: 1px solid #e6eef8;
    }

    div[data-testid="stChatInput"] {
        margin-top: 24px;
    }

    div[data-testid="stChatInput"] textarea {
        border-radius: 18px;
        border: 2px solid #0b66d8;
        background: #ffffff;
        box-shadow: 0 8px 24px rgba(15, 23, 42, 0.08);
    }

    .empty-state {
        border: 1px dashed #b8d4f5;
        border-radius: 20px;
        padding: 32px;
        background: linear-gradient(135deg, #f8fbff 0%, #ffffff 100%);
        color: #475569;
        line-height: 1.7;
        margin-bottom: 20px;
    }

    .privacy {
        text-align: center;
        color: #64748b;
        margin-top: 28px;
        font-size: 14px;
        font-weight: 500;
    }

    .footer {
        text-align: center;
        color: #64748b;
        margin-top: 12px;
        font-size: 14px;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

if "memory" not in st.session_state:
    st.session_state.memory = backend.demo_memory()

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

with st.sidebar:
    st.image(LOGO_PATH, use_container_width=True)

    st.divider()

    if st.button("💬 New Chat", use_container_width=True):
        st.session_state.chat_history = []
        st.session_state.memory = backend.demo_memory()
        st.rerun()

    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state.chat_history = []
        st.rerun()

    with st.expander("ℹ️ About NomadIQ", expanded=True):
        st.write(
            "Enterprise AI assistant leveraging Amazon Bedrock, LangChain, "
            "and Streamlit to provide secure conversational AI experiences."
        )

    st.markdown(
        """
        <div class="sidebar-card">
            <h4>🌐 NomadTec</h4>
            <p>Transforming Vision into Digital Reality</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="sidebar-card">
            <h4>Powered by</h4>
            <p>Amazon Bedrock<br>LangChain<br>Streamlit<br>AWS</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

left, main, right = st.columns([0.05, 4.7, 0.05])

with main:
    st.markdown(
        """
        <div class="hero">
            <div class="title">NomadIQ Bedrock Assistant</div>
            <div class="subtitle">✨ Enterprise AI assistant powered by Amazon Bedrock, LangChain, and AWS.</div>
            <div class="description">
                Enterprise AI Assistant for knowledge retrieval, intelligent conversations,
                and AWS-powered Generative AI experiences.
            </div>
            <span class="badge">📦 Amazon Bedrock</span>
            <span class="badge">🔗 LangChain</span>
            <span class="badge">👑 Streamlit</span>
            <span class="badge">☁️ AWS</span>
        </div>
        <div class="section-line"></div>
        """,
        unsafe_allow_html=True,
    )

    if not st.session_state.chat_history:
        st.markdown(
            """
            <div class="empty-state">
                <strong>Welcome to NomadIQ.</strong><br>
                Ask a question to start a secure AI-powered conversation.
            </div>
            """,
            unsafe_allow_html=True,
        )

    for message in st.session_state.chat_history:
        with st.chat_message(message["role"]):
            st.markdown(message["text"])

    input_text = st.chat_input("Ask NomadIQ anything...")

    if input_text:
        with st.chat_message("user"):
            st.markdown(input_text)

        st.session_state.chat_history.append({"role": "user", "text": input_text})

        with st.chat_message("assistant"):
            with st.spinner("NomadIQ is thinking..."):
                chat_response = backend.demo_conversation(
                    input_text=input_text,
                    memory=st.session_state.memory,
                )
                st.markdown(chat_response)

        st.session_state.chat_history.append(
            {"role": "assistant", "text": chat_response}
        )

    st.markdown(
        """
        <div class="privacy">🔒 Your conversations are private and secure.</div>
        <div class="footer">Powered by NomadTec • Amazon Bedrock • LangChain • AWS</div>
        """,
        unsafe_allow_html=True,
    )