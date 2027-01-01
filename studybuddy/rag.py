from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from studybuddy.llm import get_llm
from studybuddy.kb import get_retriever


retriever = get_retriever()

rag_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "Answer only from the context below. "
        "If the answer is not in it, say "
        "\"I don't know from these notes.\" "
        "End with the sources you used.\n\n"
        "Context:\n{context}"
    ),
    ("human", "{question}"),
])


def format_docs(docs):
    return "\n\n".join(
        f"[{d.metadata.get('source')} "
        f"p.{d.metadata.get('page', 0) + 1}]\n"
        f"{d.page_content}"
        for d in docs
    )


rag_chain = (
    {
        "context": retriever | format_docs,
        "question": RunnablePassthrough()
    }
    | rag_prompt
    | get_llm()
    | StrOutputParser()
)


if __name__ == "__main__":
    question = "What is a transformer?"
    answer = rag_chain.invoke(question)

    print("Question:", question)
    print("\nAnswer:", answer)