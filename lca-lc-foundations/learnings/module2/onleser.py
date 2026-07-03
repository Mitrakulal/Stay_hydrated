from dotenv import load_dotenv
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain.messages import HumanMessage
import asyncio


load_dotenv()


client = MultiServerMCPClient(
    {
        "time": {
            "transport": "stdio",
            "command": "uvx",
            "args": [
                "mcp-server-time",
                "--local-timezone=America/New_York"
            ]
        }
    }
)

model=init_chat_model(model="gemma4:e4b",
                      temperature=1,
                      model_provider="ollama")

async def main():
    tools = await client.get_tools()

    agent = create_agent(
        model=model,
        tools=tools
    )

    question = HumanMessage(content="What time is it udupi,india?")

    response = await agent.ainvoke(
        {"messages": [question]}
    )

    print(response)

asyncio.run(main())