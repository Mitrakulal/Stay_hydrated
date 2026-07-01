import base64
from pathlib import Path

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage

model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key="",
    temperature=0,
)

image_path = Path(__file__).parent / "ashgem.jpeg"

with open(image_path, "rb") as f:
    image_b64 = base64.b64encode(f.read()).decode()

message = HumanMessage(
    content=[
        {
            "type": "text",
            "text": "Describe this image."
        },
        {
            "type": "image",
            "source_type": "base64",
            "data": image_b64,
            "mime_type": "image/jpeg",
        },
    ]
)

response = model.invoke([message])

print(response.content)