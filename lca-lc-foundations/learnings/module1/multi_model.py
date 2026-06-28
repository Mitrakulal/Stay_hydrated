import base64
from langchain.messages import HumanMessage

with open("","rb")as f:    
    image_bytes= f.read()
    
image_b64= base64.b64encode(image_bytes).decode("utf-8")

question=HumanMessage({"type":"message",})