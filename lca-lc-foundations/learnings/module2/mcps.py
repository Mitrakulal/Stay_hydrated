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

# @mcp.resource2