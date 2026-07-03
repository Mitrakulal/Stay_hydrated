from langchain_mcp_adapters.client import MultiServerMCPClient
import asyncio
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain.messages import HumanMessage
from langgraph.checkpoint.memory import InMemorySaver
from pprint import pprint
from dotenv import load_dotenv

load_dotenv()

model=init_chat_model(model="gemma4:e4b",
                      temperature=0,
                      model_provider="ollama")


client=MultiServerMCPClient({
    "local_server":{
        "transport":"stdio",
        "command":"python",
        "args":["mcp_server.py"],
    }
}
)

async def main():
    tools = await client.get_tools()

    resources = await client.get_resources("local_server")

    prompt = await client.get_prompt("local_server", "prompt")
    
    agent=create_agent(
    model=model,
    tools=tools,
    system_prompt=prompt[0].content

    )
    config={"configurable":{"thread_id":"1"}}
    
    question=HumanMessage(content="tell me about the lanchain-mcp-adapter library and also explain what is mcp in internt definition")
    
    response= await agent.ainvoke({"messages":[question]},config=config)
    
    pprint(response)

   
    
asyncio.run(main())