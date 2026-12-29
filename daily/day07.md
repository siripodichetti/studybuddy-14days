
# Day 7 – Building a StudyBuddy App with Streamlit

## What I Learned

- What Streamlit is and how it helps build simple web applications using Python.
- How to create buttons, text inputs and chat interfaces.
- How to use session state to maintain information between interactions.
- How to connect LangChain chains with a Streamlit application.
- How to display AI-generated responses in a user-friendly interface.

## Tasks Completed

1. Created a Streamlit application for StudyBuddy.
2. Added a topic input to enter a subject.
3. Added an Explain button to generate simple topic explanations.
4. Added a Flashcards button to generate five flashcards.
5. Connected the chatbot with conversation history.
6. Designed a simple lavender-and-white interface.
7. Tested the application successfully.

## Challenges Faced

- Ollama initially returned an unexpected JSON structure while generating flashcards.
- Fixed the issue by using JSON mode and giving the model clear instructions about the required output structure.
- Improved the chatbot instructions to handle unclear questions and minor typing mistakes.

## Project Update

StudyBuddy now provides:

- Topic explanations.
- AI-generated flashcards.
- A chatbot for asking questions and clearing doubts.
- Conversation history during a chat session.

## Key Takeaway

I learned how to turn the LangChain features I built in previous days into a working application using Streamlit.
