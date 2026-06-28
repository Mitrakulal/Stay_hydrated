from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain.messages import HumanMessage
from pydantic import BaseModel

class jokes(BaseModel):
    joke1:str
    joke2:str
    


model=init_chat_model("gemma4:e4b",
                     temperature=0.1,
                      model_provider="ollama"
                      )

# response=model.invoke("what's the capital of the mars")

# print(response.content)

agent=create_agent(model=model,
                   system_prompt="""Your an expert joke teller based on dark humour and who keeps it short at and dark
                                    """,
                    response_format=jokes
)
question=HumanMessage(content="tell me joke")

response=agent.invoke({"messages":[question]})

# print(response[)

print(response['messages'][1].content)