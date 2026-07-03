import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient


client=MultiServerMCPClient({
    "local_server":{
        "transport":"stdio",
        "command":"python",
        "args":["mcp_server.py"],
    }
}
)
async def main():
    prompt_messages = await client.get_prompt("local_server", "prompt")
    system_prompt = prompt_messages[0].content
    print(system_prompt)
    
asyncio.run(main())