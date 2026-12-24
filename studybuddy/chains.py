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
    "Keep the meaning specific to AI and Large Language Models:\n\n{text}"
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
    card_maker = llm.with_structured_output(FlashcardSet)
    return card_maker.invoke(
        f"Create exactly 5 beginner flashcards about {topic}."
    )


def make_quiz(topic):
    quiz_maker = llm.with_structured_output(QuizSet)
    return quiz_maker.invoke(
        f"Create exactly 3 beginner quiz questions about {topic}. "
        "Each question must have exactly 4 options and a correct index from 0 to 3."
    )