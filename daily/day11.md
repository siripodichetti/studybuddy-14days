# Day 11 – Build a RAG Chatbot With Sources

## Objective
Build a Retrieval-Augmented Generation (RAG) chatbot that answers questions using uploaded study notes and displays the sources.

## What I Learned
- RAG stands for Retrieval-Augmented Generation.
- Retrieval finds relevant information from documents.
- Augmentation adds the retrieved information to the prompt.
- Generation uses the LLM to create an answer based on the context.
- Grounding helps the chatbot answer using the provided documents.
- Source references help users verify answers.

## Implementation
- Created `studybuddy/rag.py`.
- Used ChromaDB as the vector store.
- Used FastEmbed for document embeddings.
- Used a retriever to find relevant document chunks.
- Used LangChain prompt templates and an LLM to generate answers.
- Added an **Ask my notes** feature to the Streamlit application.
- Displayed retrieved source passages with PDF page numbers.

## Testing

### Answerable Questions

| Question | Retrieved Sources |
|---|---|
| What is a transformer? | PDF pages 73, 86, 74 |
| What is a Large Language Model? | PDF page 2 |
| How are LLMs trained? | PDF pages 111, 156, 90 |
| What are the applications of LLMs? | PDF pages 139, 16 |
| What are the limitations of LLMs? | PDF pages 176, 177 |

### Unanswerable Questions

1. Who won the FIFA World Cup in 2022?
2. How do I bake a chocolate cake?

For both questions, StudyBuddy responded:

"I don't know from these notes."

## Streamlit Integration
Added the **Ask my notes** section to the existing StudyBuddy application. Users can enter a question, view the generated answer and expand the retrieved source passages.

## Key Takeaway
Today I learned how RAG connects document retrieval with LLMs. It helps a chatbot answer questions using specific documents instead of relying only on the model's general knowledge.