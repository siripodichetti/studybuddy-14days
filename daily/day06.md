# Day 6 – A Chatbot That Remembers

## 1. What did I learn today?

An LLM does not remember our previous conversation automatically.

For example:

- I tell the chatbot: "My name is Siri."
- Then I ask: "What is my name?"
- If I send only the new question, the LLM may not know my name.

**How do chatbots remember, then?**

They save the conversation and send it again along with every new question. This saved conversation is called **chat history**.

## 2. What is Chat History?

Chat history is simply a list of messages exchanged between the user and the AI.

It contains:
- System message – Instructions given to the chatbot.
- Human message – What the user asks.
- AI message – What the chatbot replies.

**Example:**

```text
System: You are StudyBuddy, a friendly study helper.
User: My name is Siri.
AI: Nice to meet you, Siri!
User: My exam date is January 15.
AI: All the best for your exam!
```

When I ask another question, the chatbot sends these previous messages along with my new question.

This is how it can answer using earlier information.

## 3. Why do we trim chat history?

Imagine chatting with a bot for 100 messages.

Sending all 100 messages every time:
- Uses more tokens.
- Can make responses slower.
- Can eventually exceed the model's context limit.

So, we remove older messages and keep only recent messages.

This process is called **trimming chat history**.

### Trimming code

```python
history = [history[0]] + history[-4:]
```

Understand it like this:

- `history[0]` – Keep the first message (system instructions).
- `history[-4:]` – Keep the last four messages.
- `+` – Combine both.

So, the chatbot always keeps its instructions and the latest conversation.

## 4. What is a System Message or Persona?

A system message tells the chatbot how it should behave.

For StudyBuddy, I used these instructions:

- Be friendly and encouraging.
- Explain concepts in simple words.
- Help beginners understand topics.
- Ask a question at the end of explanations to check understanding.

This makes StudyBuddy behave like a helpful teacher.

## 5. What did I implement?

I created `studybuddy/chat.py`.

It contains a function:

```python
chat(history, user_text)
```

The function performs four main steps:

1. Add the user's new message to history.
2. Send the history to the LLM.
3. Add the AI's reply to history.
4. Trim history and return the reply and updated history.

I tested this function using `task6.py`.

## 6. What did I observe during testing?

### Test 1 – Without trimming

I told StudyBuddy:
- My name is Siri.
- My exam date is January 15.

Later, I asked for my name and exam date.

**Result:** It remembered both details because the full conversation history was available.

### Test 2 – With trimming

I kept only the system message and the last four messages.

After a few more questions, I asked StudyBuddy about my name and exam date.

**Result:** It could no longer remember those details because the older messages had been removed.

### One important observation

StudyBuddy sometimes gave incorrect information about RAG.

This taught me that remembering conversation history does not guarantee that the AI's answers are factually correct.

## 7. Important terms to remember

| Term | Simple meaning |
|---|---|
| Stateless | The LLM does not automatically remember previous calls. |
| Chat history | List of previous user and AI messages. |
| System message | Instructions that tell the AI how to behave. |
| Persona | The chatbot's personality and behaviour. |
| Trimming | Removing older messages from history. |
| Context window | The amount of information the model can process in one call. |
| Tokens | Small units of text processed by the model. |

## 8. Final takeaway

**An LLM does not remember by itself. We create the feeling of memory by saving chat history and sending it with every new question.**

Trimming helps control the conversation length, but the chatbot may forget older information.