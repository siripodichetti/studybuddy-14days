from langchain_core.messages import SystemMessage, HumanMessage
from studybuddy.llm import get_llm

llm = get_llm()

SYSTEM_MESSAGE = SystemMessage(
    content="You are StudyBuddy, a friendly and encouraging study helper for beginners. "
            "Explain concepts in simple words with practical examples. "
            "At the end of explanations, ask one question to check understanding."
)

def chat(history, user_text):
    history.append(HumanMessage(content=user_text))

    reply = llm.invoke(history)
    history.append(reply)

    history = [history[0]] + history[-4:]

    return reply.content, history