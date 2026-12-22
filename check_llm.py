from studybuddy.llm import get_llm

llm = get_llm()

reply = llm.invoke([
    ("system", "You are a helpful Java tutor."),
    ("human", "Explain what a Java class is in 2 simple lines.")
])

print(reply.content)