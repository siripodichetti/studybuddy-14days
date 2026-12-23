# 1. Install Ollama, then in a terminal:  ollama pull llama3.2
# 2. pip install langchain-ollama
#import time
#from langchain_ollama import ChatOllama
#from studybuddy.llm import get_llm

#models = {"groq": get_llm(), "local": ChatOllama(model="llama3.2")}
#for name, model in models.items():
 #   start = time.time()
  #  answer = model.invoke("What is generative AI? Answer in one line.").content
   # print(f"{name}: {time.time() - start:.1f}s -> {answer}")
    



import time
from langchain_ollama import ChatOllama
#from studybuddy.llm import get_llm, get_small_llm
from studybuddy.llm import get_groq_large_llm, get_small_llm

models = {
    ""Groq Large - GPT OSS 120B": get_groq_large_llm(),
    "Groq Small - GPT OSS 20B": get_small_llm(),
    "Ollama Local - Llama 3.2": ChatOllama(model="llama3.2")
}


prompts = {
    "AI": "What is generative AI? Answer clearly.",
    "Average Calculation": "A student scored 60, 70 and 80 in three tests. Calculate the average and explain the steps.",
    "Prime Number": "Write a simple Java program to check whether a number is prime."
}

for prompt_name, prompt in prompts.items():
    print(f"PROMPT: {prompt_name}")
    
    for model_name, model in models.items():
        start = time.time()
        answer = model.invoke(prompt).content
        elapsed = time.time() - start

        print(f"\n{model_name} ({elapsed:.2f} seconds):")
        print(answer)
