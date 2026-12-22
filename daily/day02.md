# Day 2 – Connecting to an LLM using LangChain

## 1. What I learned
- Created a Python virtual environment.
- Installed LangChain, LangChain-Groq and python-dotenv.
- Learned to store API keys in a .env file.
- Understood system and human messages.
- Connected Python to a Groq LLM using LangChain.

## 2. First LLM Response

Successfully connected Python to Groq using LangChain.

**Question:** Explain what an LLM is in 3 short lines.

**Result:** Received a successful response from the model.

## 3. System Message Experiments

Tested the same question using three system messages:

1. Patient teacher – beginner-friendly explanation.
2. Strict examiner – formal and precise explanation.
3. Friendly friend – explanation using cricket examples.

**Observation:** System messages influence the tone, style and level of detail in the response.

## 4. Temperature Experiment

Tested the model with:
- Temperature 0
- Temperature 1

**Observation:** Temperature affects the randomness and variation in generated responses.

## 5. Reusable LLM Connection

Created `studybuddy/llm.py` with a reusable `get_llm()` function.

Tested it using `check_llm.py`.

**Result:** Successfully received a Java class explanation from the LLM.

## 6. Key Takeaways

- LangChain helps Python applications communicate with LLMs.
- System messages guide the model's behaviour.
- Temperature controls response variation.
- A reusable function avoids repeating connection code.

**Status:** Day 2 practice and project setup completed.