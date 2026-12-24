from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm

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