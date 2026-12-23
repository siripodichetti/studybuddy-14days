from studybuddy.llm import get_llm

llm = get_llm()

reply = llm.invoke([
    ("system", "You are a helpful Java tutor."),
    ("human", "Explain what a LLM is in 4 simple lines.")
])

print(reply.content)