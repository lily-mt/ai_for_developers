import json
import os
from anthropic import Anthropic
from dotenv import load_dotenv
from pydantic import BaseModel
from langchain.agents import create_agent


load_dotenv(override=True)
client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

BASE_DIR = os.path.dirname(os.path.abspath(__file__))




def get_weather(city: str) -> str:
    """Get weather for a given city."""
    return f"It's always sunny in {city}!"


agent = create_agent(
    model="anthropic:claude-sonnet-4-6",
    tools=[get_weather],
    system_prompt="You are a helpful assistant, recall function ones its nedeed",
)

messages = []

while True:
    user_text = input("შენ: ")
    if user_text.lower() == "exit":
        break
    
    messages.append({"role": "user", "content": user_text})

    result = agent.invoke({"messages": messages})
    messages = result["messages"]

    print(result["messages"][-1].content_blocks[-1]['text'])


