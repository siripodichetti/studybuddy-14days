
import streamlit as st
from studybuddy.rag import rag_chain, retriever
from studybuddy.chat import chat, SYSTEM_MESSAGE
from studybuddy.chains import study_chain, make_flashcards, summarise_chain
from studybuddy.loaders import load_all
st.markdown("""
<style>
.stApp {
    background-color: #F7F5FF;
}

.block-container {
    padding-top: 2rem;
    max-width: 1100px;
}

h1, h2, h3 {
    color: #302653;
}

.stButton > button {
    background-color: #6D5AE6;
    color: white;
    border: none;
    border-radius: 10px;
    padding: 0.5rem 1rem;
    font-weight: 600;
}

.stButton > button:hover {
    background-color: #5744C6;
    color: white;
    border: none;
}

.stTextInput input, .stChatInput textarea {
    border-radius: 10px;
}

[data-testid="stSidebar"] {
    background-color: #EFECFF;
}

[data-testid="stExpander"] {
    background-color: white;
    border-radius: 12px;
    border: 1px solid #E5E0FF;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div style="text-align:center; padding: 20px 0 30px 0;">
    <h1 style="font-size: 42px; color: #302653;">
        📚 StudyBuddy
    </h1>
    <p style="font-size: 17px; color: #77718D;">
        Learn smarter. Understand better. Remember longer.
    </p>
    <p style="font-size: 14px; color: #8A82A8;">
        Your personal AI-powered learning companion
    </p>
</div>
""", unsafe_allow_html=True)

# Initialize session state
if "history" not in st.session_state:
    st.session_state.history = [SYSTEM_MESSAGE]

if "messages" not in st.session_state:
    st.session_state.messages = []

if "explanation" not in st.session_state:
    st.session_state.explanation = None

if "flashcards" not in st.session_state:
    st.session_state.flashcards = None

if "document_summary" not in st.session_state:
    st.session_state.document_summary = None

# Sidebar
st.sidebar.title("Study Tools")

topic = st.sidebar.text_input("Enter a topic")

if st.sidebar.button("Explain"):
    if topic.strip():
        st.session_state.explanation = study_chain.invoke({
            "topic": topic,
            "level": "beginner"
        })
        st.session_state.flashcards = None
    else:
        st.sidebar.warning("Please enter a topic.")

if st.sidebar.button("Flashcards"):
    if topic.strip():
        try:
            with st.spinner("Generating flashcards..."):
                result = make_flashcards(topic)

            st.session_state.flashcards = result
            st.session_state.explanation = None

            st.success(f"Generated {len(result.cards)} flashcards!")

        except Exception as e:
            st.error(f"Flashcard generation failed: {e}")
    else:
        st.sidebar.warning("Please enter a topic.")
if st.sidebar.button("Summarise my notes"):
    documents = load_all("data")
    text = "\n\n".join(doc.page_content for doc in documents)
    st.session_state.document_summary = summarise_chain.invoke({
        "text": text[:12000]
    })
# Display explanation
if st.session_state.explanation:
    st.subheader("Topic Explanation")
    st.write(st.session_state.explanation)

# Display flashcards
if st.session_state.flashcards is not None:
    st.subheader("Your Flashcards")

    for i, card in enumerate(st.session_state.flashcards.cards, 1):
        with st.expander(f"Flashcard {i}: {card.question}"):
            st.write(card.answer)
if st.session_state.document_summary:
    st.subheader("Document Summary")
    st.write(st.session_state.document_summary)

# Ask my notes (RAG)
st.markdown("## 📖 Ask my notes")

question = st.text_input(
    "Ask a question from your uploaded notes",
    key="rag_question"
)

if st.button("Ask my notes"):
    if question.strip():
        with st.spinner("Searching your notes..."):
            answer = rag_chain.invoke(question)
            documents = retriever.invoke(question)

        st.subheader("Answer")
        st.write(answer)

        with st.expander("View source passages"):
            for doc in documents:
                source = doc.metadata.get("source", "Unknown file")
                page = doc.metadata.get("page", 0) + 1

                st.caption(f"{source} — Page {page}")
                st.write(doc.page_content)
                st.divider()
    else:
        st.warning("Please enter a question.")
# Chat section
st.markdown("""
<h2 style="text-align: center; color: #302653; margin-top: 30px;">
    💬 Chat with StudyBuddy
</h2>
<p style="text-align: center; color: #77718D;">
    Ask questions, clear doubts and learn something new.
</p>
""", unsafe_allow_html=True)

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

if prompt := st.chat_input("Ask me anything you are studying..."):

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.write(prompt)

    reply, st.session_state.history = chat(
        st.session_state.history,
        prompt
    )

    st.session_state.messages.append({
        "role": "assistant",
        "content": reply
    })

    with st.chat_message("assistant"):
        st.write(reply)
