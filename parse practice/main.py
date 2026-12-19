import json
import os
from anthropic import Anthropic
from dotenv import load_dotenv
from pydantic import BaseModel

load_dotenv(override=True)
client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(BASE_DIR, "employees.json"), "r", encoding="utf-8") as file:
    data = json.load(file)

class Employ(BaseModel):
    name:str
    age: int 
     

class ListEmploy(BaseModel):
    srted: list[Employ]

instruction=f''' look into {data} and return every female employ age and name.'''

response = client.messages.parse(
    model="claude-sonnet-4-6",
    messages=[
        {
            "role": "user",
            "content": "Classify the employees."
        }
    ],
    system=instruction,
    output_format=ListEmploy,
    max_tokens=400
)

event=response.parsed_output
clasified=event.model_dump()

with open("genderclasification.json", "w", encoding="utf-8") as file:
    json.dump(clasified, file, indent=4,ensure_ascii=False)
