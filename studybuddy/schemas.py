from pydantic import BaseModel, Field


class Flashcard(BaseModel):
    question: str = Field(description="A short question about the topic")
    answer: str = Field(description="A clear one-line answer")


class FlashcardSet(BaseModel):
    topic: str
    cards: list[Flashcard]

class QuizQuestion(BaseModel):
    question: str = Field(description="A multiple-choice question")
    options: list[str] = Field(
        description="Exactly four answer options",
        min_length=4,
        max_length=4
    )
    correct_index: int = Field(
        description="Zero-based index of the correct answer",
        ge=0,
        le=3
    )

class QuizSet(BaseModel):
    topic: str
    questions: list[QuizQuestion]