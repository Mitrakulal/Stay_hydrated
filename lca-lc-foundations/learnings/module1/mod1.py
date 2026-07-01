import base64
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from langchain.messages import HumanMessage
from langgraph.checkpoint.memory import InMemorySaver
from tavily import TavilyClient
from pathlib import Path
from langchain.tools import tool
from typing import Dict ,Any
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

Tal_client=TavilyClient()
checkpoint=InMemorySaver()

@tool
def web_search(query:str)->Dict[str,Any]:
    "Search the web for information"
    return Tal_client.search(query)

configure={
    "configurable":{"thread_id":"1"}
}
# model=init_chat_model(model="gemma4:e4b",
#                       temperature=1,
#                       model_provider="ollama")
model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key="",
    temperature=0,
)

agent=create_agent(model=model,
                   system_prompt="""You are ChefAI.
                   use the websearch tool for given querry and 

                    When the user uploads food images:
                    - Identify all visible ingredients.
                    - Suggest recipes using only those ingredients.
                    - Mention any missing ingredients separately.
                    - Give brief step-by-step cooking instructions.
                    - If an ingredient is uncertain, say so instead of guessing.
                    - Keep responses concise and well-structured.""",
                   checkpointer=checkpoint,
                   tools=[web_search]
                   )

uploaded_images = [
    Path("chicken.png"),
    Path("egg.png"),
    Path("bread.png")
]
content=[{"type":"text","text":"Find the highest-rated chicken recipes on the internet. for these ingredient"}]

for path in uploaded_images:
    image_path = Path(__file__).parent / path
    image_b64 = base64.b64encode(image_path.read_bytes()).decode()
    mime = "image/png" if path.suffix.lower() == ".png" else "image/jpeg"
    content.append({
    "type":"image",
    "source_type":"base64",
    "data":image_b64,
    "mime_type":mime,
    })



question=HumanMessage(content=content)

response=agent.invoke( {
        "messages": [question]
    },
    config=configure)
# print(response['messages'][-1].content)
# print(response)

from langchain_core.messages import AIMessage, ToolMessage

for msg in response["messages"]:
    print(type(msg).__name__)

    if isinstance(msg, AIMessage):
        print("Content:", msg.content)
        print("Tool calls:", msg.tool_calls)

    if isinstance(msg, ToolMessage):
        print("Tool output:", msg.content)



