from langchain_community.llms import Ollama
import time

# Connect to local Ollama model
llm = Ollama(model="llama3")

print("🌍 Free Climate AI Agent Running...")
print("Type 'exit' to stop.\n")

while True:
    user_input = input("You: ")
    
    if user_input.lower() == "exit":
        print("Goodbye!")
        break
    
    response = llm.invoke(user_input)
    print("AI:", response)
    time.sleep(1)