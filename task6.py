#from langchain_core.messages import SystemMessage, HumanMessage
#from studybuddy.llm import get_llm

#llm = get_llm()
#history = [SystemMessage("You are StudyBuddy, a friendly study helper for beginners.")]

#while True:
   # text = input("You: ")
  #  if text.lower() in {"quit", "exit"}:
   #     break
  #  history.append(HumanMessage(text))
  #  reply = llm.invoke(history)
  #  history.append(reply)  # the AI reply goes back into history

   # history = [history[0]] + history[-4:]# keep system message + last 4 messages

  #  print("Messages kept:", len(history))  # ADD THIS LINE

  #  print("StudyBuddy:", reply.content)

from studybuddy.chat import chat, SYSTEM_MESSAGE

history = [SYSTEM_MESSAGE]

while True:
    user_text = input("You: ")

    if user_text.lower() in {"quit", "exit"}:
        break

    reply, history = chat(history, user_text)

    print("Messages kept:", len(history))
    print("StudyBuddy:", reply)