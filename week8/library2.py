import json
import os
from anthropic import Anthropic
from dotenv import load_dotenv
from pydantic import BaseModel
from langchain.agents import create_agent


load_dotenv(override=True)
client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

books = [
    {
        "id": 1,
        "title": "The Hitchhiker's Guide to the Galaxy",
        "author": "Douglas Adams",
        "genre": "Sci-Fi",
        "year": 1979,
        "available": True,
    },
    {
        "id": 2,
        "title": "Alice's Adventures in Wonderland",
        "author": "Lewis Carroll",
        "genre": "Fantasy",
        "year": 1865,
        "available": True,
    },
    {
        "id": 3,
        "title": "Verity",
        "author": "Colleen Hoover",
        "genre": "Thriller",
        "year": 2018,
        "available": False,
    },
    {
        "id": 4,
        "title": "1984",
        "author": "George Orwell",
        "genre": "Dystopian",
        "year": 1949,
        "available": True,
    },
    {
        "id": 5,
        "title": "ვეფხისტყაოსანი",
        "author": "შოთა რუსთაველი",
        "genre": "Epic Poetry",
        "year": 1200,
        "available": True,
    },
    {
        "id": 6,
        "title": "Dune",
        "author": "Frank Herbert",
        "genre": "Sci-Fi",
        "year": 1965,
        "available": False,
    },
    {
        "id": 7,
        "title": "Clean Code",
        "author": "Robert C. Martin",
        "genre": "Programming",
        "year": 2008,
        "available": True,
    },
    {
        "id": 8,
        "title": "სამოსელი პირველი",
        "author": "გურამ დოჩანაშვილი",
        "genre": "Novel",
        "year": 1975,
        "available": True,
    },
]


def get_books():
    """this function gets all the books from the library"""
    return books


agent = create_agent(
    model="anthropic:claude-sonnet-4-6",
    tools=[get_books],
    system_prompt="You are a helpful library assistant.You should answer the user questions based on the library database. customer wiil give you a book name , you should find it and give information about it, if you dont have one say you dont have",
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
