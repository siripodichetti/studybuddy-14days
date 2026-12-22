from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=1
)

question = "Explain what an LLM is."

system_messages = [
    "You are a patient teacher for absolute beginners.",
    "You are a strict examiner. Give a precise and formal answer.",
    "You are a friendly friend. Explain using cricket examples."
]

for message in system_messages:
    print("SYSTEM MESSAGE:", message)

    reply = llm.invoke([
        ("system", message),
        ("human", question)
    ])

    print("RESPONSE:", reply.content)