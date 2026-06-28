from langchain.tools import tool
from langchain.agents import create_agent
from langchain.chat_models import init_chat_model
from langchain.messages import HumanMessage
from typing import Dict,Any
from tavily import TavilyClient
from dotenv import load_dotenv
load_dotenv()
@tool
def tool1(x:float)->float:
    """caluclate the square root of  a number"""
    return x**0.5

Tavily_Client=TavilyClient()
@tool
def web_search(query :str)-> Dict[str,Any]:
    """Search the web for information"""
    return Tavily_Client.search(query)

model=init_chat_model("gemma4:e4b",
                     temperature=0.8,
                      model_provider="ollama",
                      )
agent=create_agent(model=model,
                   tools=[tool1,web_search],
                   system_prompt="""
You are a mathematician.do not think much 
Always use the provided tools when performing calculations,websearch.
Do not calculate answers yourself.
""")
question=HumanMessage(content=" when was the re-neet exam conducted in india in 2026 ?")

response=agent.invoke({"messages":[question]})
# print(response)
print(response['messages'][-1].content)
# print(response['messages'][1].tool_calls)