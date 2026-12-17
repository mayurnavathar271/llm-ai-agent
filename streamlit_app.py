
import os
import streamlit as st

from dotenv import load_dotenv
from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate

# ==========================================
# 1. LOAD ENVIRONMENT VARIABLES
# ==========================================

load_dotenv()

# ==========================================
# 2. STREAMLIT PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="LLM AI Chatbot",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# 3. CUSTOM CSS
# ==========================================

st.markdown("""
<style>
    .main {
        background-color: #f5f7fb;
    }

    .block-container {
        padding-top: 2rem;
        max-width: 1100px;
    }

    .main-title {
        text-align: center;
        font-size: 38px;
        font-weight: 700;
        color: #1e3a8a;
        margin-bottom: 5px;
    }

    .sub-title {
        text-align: center;
        font-size: 16px;
        color: #64748b;
        margin-bottom: 25px;
    }

    [data-testid="stChatMessage"] {
        border-radius: 12px;
        padding: 12px;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# 4. HEADER
# ==========================================

st.markdown(
    '<div class="main-title">🤖 AI Chat Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">'
    'Powered by Ollama | Llama 2 | LangChain | LangSmith'
    '</div>',
    unsafe_allow_html=True
)

st.divider()

# ==========================================
# 5. LOAD OLLAMA MODEL
# ==========================================

@st.cache_resource
def load_model():

    return OllamaLLM(
        model="llama2",
        temperature=0.7,
        base_url=os.getenv(
            "OLLAMA_BASE_URL",
            "http://127.0.0.1:11434"
        )
    )


# ==========================================
# 6. INITIALIZE MODEL
# ==========================================

try:
    llm = load_model()

except Exception as e:
    st.error(f"Could not initialize Ollama: {e}")
    st.stop()


# ==========================================
# 7. PROMPT TEMPLATE
# ==========================================

prompt = PromptTemplate(
    input_variables=["chat_history", "question"],

    template="""
You are a helpful AI assistant.

Answer the user's questions clearly,
accurately, and in simple language.

Previous Conversation:
{chat_history}

Current User Question:
{question}

AI Response:
"""
)

# ==========================================
# 8. CREATE LANGCHAIN CHAIN
# ==========================================

chain = prompt | llm

# ==========================================
# 9. SESSION STATE
# ==========================================

if "messages" not in st.session_state:
    st.session_state.messages = []

# ==========================================
# 10. SIDEBAR
# ==========================================

with st.sidebar:

    st.title("⚙️ AI Settings")

    st.markdown("### Model Information")

    st.info("Model: Llama 2")
    st.info("LLM Runtime: Ollama")
    st.info("Framework: LangChain")
    st.info("Monitoring: LangSmith")

    st.divider()

    st.markdown("### Chat Controls")

    if st.button(
        "🗑️ Clear Chat History",
        use_container_width=True
    ):
        st.session_state.messages = []
        st.rerun()

    st.divider()

    st.caption("LLM-Based AI Agent Project")
    st.caption("Developed using Python and Streamlit")


# ==========================================
# 11. DISPLAY CHAT HISTORY
# ==========================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# ==========================================
# 12. CHAT INPUT
# ==========================================

user_query = st.chat_input(
    "Ask me anything..."
)

# ==========================================
# 13. GENERATE RESPONSE
# ==========================================

if user_query:

    # Display and store user message

    st.session_state.messages.append({
        "role": "user",
        "content": user_query
    })

    with st.chat_message("user"):
        st.markdown(user_query)

    # Prepare previous conversation

    previous_messages = st.session_state.messages[:-1]

    chat_history = ""

    for message in previous_messages:

        role = message["role"].capitalize()

        chat_history += (
            f"{role}: {message['content']}\n"
        )

    # Generate AI response

    with st.chat_message("assistant"):

        with st.spinner("🤔 Llama 2 is thinking..."):

            try:

                response = chain.invoke({
                    "chat_history": chat_history,
                    "question": user_query
                })

                st.markdown(response)

                # Save assistant response

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response
                })

            except Exception as e:

                st.error(
                    "Unable to generate a response. "
                    "Please check whether Ollama is running "
                    "and the Llama 2 model is installed."
                )

                with st.expander("Technical error details"):
                    st.code(str(e))

