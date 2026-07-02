from dotenv import load_dotenv

load_dotenv()

from mcp.server.fastmcp import FastMCP
from tavily import TavilyClient
from typing import Dict,Any
from requests import get

mcp=FastMCP[Any]("mcp_server")

tavily_client=TavilyClient()

@mcp.tool()
def search_web(query: str)->Dict[str,Any]:
    """Search the the web for infromation"""
    result=tavily_client.search(query)
    
    return result

@mcp.resource("github://langchain-ai/langchain-mcp-adapters/blob/main/README.md")
def github_file():
    """Resource fro accessing lanchain-ai/langchain-mcp-adapters/README.md file"""
    url=f"https://raw.githubusercontent.com/langchain-ai/langchain-mcp-adapters/main/README.md"
    try:
        resp=get(url)
        return resp.text
    except Exception as e :
        return f"Error:{str(e)}"
    
@mcp.prompt()
def prompt():
    """Analyze data from a lanchain-ai repo file with comprehensive insights"""
    return""" 
    Your are a helpful assistant that answers user questions about Lanchain,LangGraph and langSmith.
    You can use the following tools/resources to answer user questions:
    
    -search_web :Search the web for information
    -github_file: Access the langchain-ai repo files
    
    if the user asks a question that is not related to lanchain, langraph or langsmith , you should say "I'm sorry,i don't know the answer"
    you may try multiple tool and resource calls to answer the user's question.
    You may aslo ask clarifying question to the user to better understand theri question 
    """
    
if __name__=="__main__":
    mcp.run(transport="stdio")