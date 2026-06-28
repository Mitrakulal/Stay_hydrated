from langgraph.checkpoint.memory import InMemorySaver
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain.messages import HumanMessage

checkpoint=InMemorySaver()


model=init_chat_model(model="gemma4:e4b",
                      temperature=1,
                      model_provider="ollama")

agent=create_agent(model=model,
                   checkpointer=checkpoint
                   )
confiure={
    "configurable":{"thread_id":"1"}
}
question=HumanMessage("my name is mitra and  u should cally daddy")

agent.invoke({"messages":[question]},
             config=confiure)

response=agent.invoke({"messages":"what is my name ?? "},config=confiure)
print(response['messages'][-1].content)