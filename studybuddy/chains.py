
from langchain_text_splitters import RecursiveCharacterTextSplitter
from studybuddy.loaders import load_all
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, QuizSet


llm = get_llm()


# Prompt template
explain_prompt = ChatPromptTemplate.from_messages([
    ("system", "You explain topics to a {level} learner in under 120 words."),
    ("human", "Explain {topic}.")
])


# Create the chain
explain_chain = explain_prompt | llm | StrOutputParser()


# Prompt template for revision points
points_prompt = ChatPromptTemplate.from_template(
    "Turn this explanation into 3 short and accurate revision bullet points. "
    "Keep the meaning specific to the given topic. "
    "Do not introduce unrelated concepts:\n\n{text}"
)


# Create the study chain
study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | points_prompt
    | llm
    | StrOutputParser()
)


def make_flashcards(topic):
    card_maker = llm.with_structured_output(
        FlashcardSet,
        method="json_mode"
    )

    return card_maker.invoke(
        f"Create exactly 5 beginner flashcards about {topic}. "
        "Return a JSON object with exactly these keys: "
        "'topic' and 'cards'. "
        "'cards' must be a list of 5 objects. "
        "Each object must contain exactly 'question' and 'answer'. "
        "Do not use the key 'flashcards'."
    )


def make_quiz(topic):
    quiz_maker = llm.with_structured_output(QuizSet)
    return quiz_maker.invoke(
        f"Create exactly 3 beginner quiz questions about {topic}. "
        "Each question must have exactly 4 options and a correct index from 0 to 3."
    )


# Day 8: Document summarisation
summarise_prompt = ChatPromptTemplate.from_template(
    "Summarise the following study notes for a beginner. "
    "Use clear and simple language. "
    "Include the important points without adding unrelated information:\n\n{text}"
)

summarise_chain = summarise_prompt | llm | StrOutputParser()
