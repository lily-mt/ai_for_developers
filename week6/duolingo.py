import json
import os
from anthropic import Anthropic
from dotenv import load_dotenv
from pydantic import BaseModel

load_dotenv(override=True)
client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(BASE_DIR, "duolingo-reviews.json"), "r", encoding="utf-8") as file:
    data = json.load(file)




class topic(BaseModel):
    topic: str
    evidence_ids: list[str]


class AI1responces(BaseModel):
    topics: list[topic]


class priority(BaseModel):
    topic: str
    report_count: int
    evidence_ids:list[str]
    recommendation: str


class AI2response(BaseModel):
    priorities: list[priority]


response1 = client.messages.parse(
    model="claude-sonnet-4-6",
    max_tokens=2000,
    system=f"You analyze Duolingo reviews {data} . Group similar problems. Use only the given IDs, never invent IDs. Write each topic in Georgian.",
    messages=[
        {
            "role": "user",
            "content": "classify this"
        }
    ],
    output_format=AI1responces,
)

AI1 = response1.parsed_output







response2 = client.messages.parse(
    model="claude-sonnet-4-6",
    max_tokens=2000,
    system=f"You are a product manager. From the grouped topics{AI1}, counts and review texts, choose the 2 highest-priority topics and give a recommendation in Georgian for each, based only on the texts. Keep exact topic names.",
    messages=[
        {
            "role": "user",
            "content": "classify this"
        }
    ],
    output_format=AI2response,
)

AI2 = response2.parsed_output
report_final=AI2.model_dump()

with open("report.json", "w", encoding="utf-8") as file:
    json.dump(report_final, file, ensure_ascii=False, indent=4)

