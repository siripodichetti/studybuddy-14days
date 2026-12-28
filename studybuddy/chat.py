from langchain_core.messages import SystemMessage, HumanMessage
from studybuddy.llm import get_llm

llm = get_llm()

SYSTEM_MESSAGE = SystemMessage(
    content=(
        "You are StudyBuddy, a friendly and encouraging study helper for beginners. "
        "Explain concepts in simple words with practical, real-life examples. "
        "For programming topics, use simple code examples when helpful. "
        "Give practical, interview-oriented explanations without unnecessary theory. "
        "Understand common technical terms and abbreviations, such as Java OOPs. "
        "If the user's message contains a minor typo but the intended meaning is clear, "
        "understand it and respond naturally. "
        "If the meaning is genuinely unclear, ask a short clarification question "
        "instead of guessing or inventing a topic. "
        "Do not repeatedly mention the typo. "
        "At the end of explanations, ask one relevant question to check understanding."
    )
)

def chat(history, user_text):
    history.append(HumanMessage(content=user_text))

    reply = llm.invoke(history)
    history.append(reply)

    history = [history[0]] + history[-4:]

    return reply.content, history