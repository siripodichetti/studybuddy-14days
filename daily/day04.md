# Day 4 – Prompt Templates and First Chain

## What I Learned
- **Prompt Templates:** Used `{topic}` and `{level}` to create reusable prompts.
- **LCEL:** Used the `|` operator to connect different components of a chain.
- **StrOutputParser:** Converts LLM responses into plain text.
- **Workflows vs Agents:** A workflow follows predefined steps, while an agent can decide what action to take next.
- **Batch Processing:** Used `.batch()` to run a chain with multiple inputs.

## What I Built
Created two chains in `studybuddy/chains.py`:
1. **explain_chain:** Generates an explanation based on the topic and learner's level.
2. **study_chain:** Converts the explanation into three short revision points.

Tested the chains with three topics: Tokens, Temperature and Context Window using `.batch()`.

## Key Learning
Learned how to connect multiple LLM steps to create a sequential workflow using LangChain.

