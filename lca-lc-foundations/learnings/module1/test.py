from langchain.chat_models import init_chat_model
from langgraph.checkpoint.memory import InMemorySaver 

model = init_chat_model(
    "gemma4:e4b",
    model_provider="ollama"
)

response = model.invoke("What is the square root of 16? do not think much")
print(response.content)