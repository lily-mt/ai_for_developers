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


def get_books(title: str) -> str:
    """Search for a book in the library by its title and return brief info and availability."""
    for book in books:
        if title.strip().lower() in book["title"].lower():
            return (
                f"სათაური: {book['title']}, ხელმისაწვდომობა: {book['available']}, "
                f"ჟანრი: {book['genre']}, წელი: {book['year']}, ავტორი: {book['author']}"
            )
    return f"წიგნი სათაურით '{title}' ვერ მოიძებნა."

def get_authors(name:str) -> str:
    """Search for an Author  in the library  and return books name."""
    for person in books:
        if name.strip().lower() in person["author"].lower():
            return (
                f"სათაური: {person['title']}, ხელმისაწვდომობა: {person['available']}, "
                
            )
    return f"წიგნი ავტორით '{name}' ვერ მოიძებნა."



agent = create_agent(
    model="anthropic:claude-sonnet-4-6",
    tools=[get_books, get_authors],
    system_prompt="You are a helpful library assistant.",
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
