# Day 3 – Open and Closed Models: Groq, Ollama and LangChain

## 1. Understanding AI Models

An AI model is a program trained using large amounts of data to understand questions and generate responses.

For example, when we ask an AI model to explain Java, it processes our question and generates an answer based on what it learned during training.

## 2. Open-Weight Models

Open-weight models are AI models whose trained weights are publicly available. Developers can download and run them locally or on cloud servers, depending on the model's licence and hardware requirements.

**Examples:**
- **Llama** – Developed by Meta.
- **Gemma** – Developed by Google.
- **Mistral** – Developed by Mistral AI.

**Advantages:**
- Can be downloaded and run locally.
- Allow more control over customisation.
- When run locally, prompts can stay on our computer.

## 3. Closed Models

Closed models are AI models whose trained weights are not publicly available for independent download.

They are generally accessed through websites or APIs provided by their developers.

**Examples:**
- **GPT** – OpenAI.
- **Gemini** – Google.
- **Claude** – Anthropic.

**Advantages:**
- Easy to access through websites and APIs.
- No need to download or manage model weights.
- The provider manages the infrastructure.

## 4. Open-Weight vs Closed Models

| Feature | Open-Weight Models | Closed Models |
|---|---|---|
| Model weights | Publicly available | Not publicly available |
| Download | Possible, depending on licence | Generally not possible |
| Local execution | Possible | Generally unavailable |
| Customisation | More control | Depends on provider |
| Examples | Llama, Gemma, Mistral | GPT, Gemini, Claude |

**Note:** Open-weight does not always mean completely open-source. Training data and training code may not be publicly available.

## 5. Groq vs Ollama

### Groq

Groq is a cloud-based AI inference platform. It allows developers to run AI models through APIs.

- Requires an internet connection.
- Model processing happens on cloud infrastructure.
- Provides access to different AI models.
- Usage may have free limits or paid pricing.

### Ollama

Ollama is a tool that allows developers to download and run AI models on their own computers.

- Models run using local computer resources.
- Internet is not required after downloading the model.
- Prompts can stay on the local machine.
- No per-request cloud API fee, but local hardware resources are required.

### Comparison

| Feature | Groq | Ollama |
|---|---|---|
| Execution | Cloud | Local |
| Internet | Required | Not required after download |
| Hardware | Cloud infrastructure | Own computer |
| Privacy | Prompts are sent to cloud service | Prompts can stay local |
| Cost | Depends on usage and plan | No per-request API fee for local inference |
| Performance | Depends on cloud service and model | Depends on local hardware and model |

**Important:** Groq is a cloud inference platform, Ollama is a local model runner, and Llama is an AI model that can run using Ollama.

## 6. LangChain Ecosystem

LangChain is a framework that helps developers connect language models with applications.

Important components:

- **langchain-core:** Provides basic building blocks and interfaces.
- **langchain:** Provides the main framework for building LLM applications.
- **langchain-groq:** Connects LangChain applications to Groq models.
- **langchain-ollama:** Connects LangChain applications to local Ollama models.
- **LangGraph:** Helps build multi-step workflows and manage application state.
- **LangSmith:** Helps trace, monitor and evaluate LLM applications.

### Model Swapping

One useful feature of LangChain is that we can switch between different model providers without rewriting the entire application.

For example, StudyBuddy can use Groq for cloud-based responses or Ollama for local responses by changing the model configuration.

## 7. Model Comparison Experiment

### Objective

Compare the responses and speed of three models:

1. Groq Large – GPT OSS 120B
2. Groq Small – GPT OSS 20B
3. Ollama Local – Llama 3.2

I used the same three prompts for all models to make the comparison fair.

### Test Prompts

**Prompt 1 – Generative AI Explanation**

What is generative AI? Answer clearly.

**Prompt 2 – Average Calculation**

A student scored 60, 70 and 80 in three tests. Calculate the average and explain the steps.

**Prompt 3 – Coding**

Write a simple Java program to check whether a number is prime.

### Initial Test

Before the main comparison, I tested Groq and Ollama using the same question.

**Prompt:** What is Generative AI? Answer in one line.

| Model | Model Name | Response Time |
|---|---|---:|
| Groq | GPT OSS 120B | 0.6 sec |
| Ollama | Llama 3.2 | 9.4 sec |

**Observation:**
- Groq responded faster in this initial test.
- Ollama successfully generated a response locally.
- Both models explained Generative AI correctly.
- The first local response can take longer because the model needs to load.

This was an initial test with one prompt, separate from the main comparison.

### Main Comparison – Actual Results

The following results were recorded by running all three prompts on all three models.

**Response Time (seconds)**

| Prompt | Groq Large 120B | Groq Small 20B | Ollama Llama 3.2 |
|---|---:|---:|---:|
| Generative AI | 1.80 | 0.91 | 25.95 |
| Average calculation | 1.46 | 2.48 | 5.43 |
| Prime number program | 1.22 | 5.85 | 14.52 |
| **Total** | **4.48** | **9.24** | **45.90** |
| **Average** | **1.49** | **3.08** | **15.30** |

**Quality Evaluation (1–5)**

| Prompt | Groq Large | Groq Small | Ollama |
|---|---:|---:|---:|
| Generative AI | 5 | 5 | 4 |
| Average calculation | 5 | 5 | 5 |
| Prime number program | 5 | 5 | 5 |
| **Total** | **15/15** | **15/15** | **14/15** |

The quality scores are my evaluation based on the correctness, clarity and usefulness of the responses.

## 8. Observations and Conclusion

- Groq Large was the fastest, with an average response time of 1.49 seconds.
- Groq Small also performed well.
- Ollama was slower on my laptop but successfully ran locally.
- All three models generated correct answers for the calculation and coding prompts.

**Conclusion:** Groq Large was the most suitable model for StudyBuddy based on this experiment because of its speed and response quality.

## 9. Key Learnings

- Understood open-weight and closed models.
- Learned to use Groq and Ollama with LangChain.
- Downloaded and tested Llama 3.2 locally.
- Compared three models based on speed and answer quality.

## 10. Tools and Technologies Used

- Python
- LangChain
- Groq API
- Ollama (Llama 3.2)
- VS Code