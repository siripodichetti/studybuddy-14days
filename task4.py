
#test_chain.py
#from studybuddy.chains import explain_chain

#result = explain_chain.invoke({
#   "level": "school",
#    "topic": "embeddings"
#})

#print(result)
from studybuddy.chains import study_chain

topics = [
    {"level": "college", "topic": t}
    for t in ["tokens", "temperature", "context window"]
]

for result in study_chain.batch(topics):
    print(result, "\n---")