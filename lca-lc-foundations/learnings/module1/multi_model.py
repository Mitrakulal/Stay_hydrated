import base64
from pathlib import Path
from langchain.messages import HumanMessage
from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from dotenv import load_dotenv

load_dotenv()

model=init_chat_model(model="gemma4:e4b",
                      temperature=1,
                      model_provider="ollama")

agent=create_agent(model=model
                   
                   )
image_path = Path(__file__).parent / "ashgem.jpeg"
with open(image_path,"rb")as f:    
    image_bytes= f.read()
    
image_b64= base64.b64encode(image_bytes).decode("utf-8")

# question=HumanMessage(content=[{"type":"text","text":"Tell me about this photo"},
#                                {"type":"image","base64":image_b64,"mime_type":"image/jpeg"}])
# question = HumanMessage(
#     content=[
#         {"type": "text", "text": "Describe this image."},
#         {
#             "type": "image",
#             "source_type": "base64",
#             "data": image_b64,
#             "mime_type": "image/jpeg",
#         },
#     ]
# )
from langchain.messages import HumanMessage

question = HumanMessage(
    content=[
        {
            "type": "text",
            "text": "Describe this image."
        },
        {
            "type": "image_url",
            "image_url": {
                "url": f"data:image/jpeg;base64,{image_b64}"
            }
        }
    ]
)

response = model.invoke([question])

print(response.content)
response = model.invoke([question])

print(response.content)
# response=agent.invoke({"messages":[question]})

# print(response['messages'][-1].content)
# print(image_b64[:50])