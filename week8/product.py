from cart import PRODUCTS
import json
import os
from anthropic import Anthropic
from dotenv import load_dotenv
from pydantic import BaseModel
from langchain.agents import create_agent


load_dotenv()

cart=[]




def find_product(product_id:str)->str:
    """search for  product in store and return information about it"""
    for product in PRODUCTS:
        if product_id.strip().upper() == product['id']:
            return product['name'], product['price']
        
    return "პროდუქტი ვერ მოიძებნა"


def add_to_cart(id:str, quantity:int, unit_price:int):
    """yoy get an ID and if the customer  asks to raise quantity, update/add to quantity;Example: "make/add Samsung Galaxy S25 256 GB two" -> set Samsung Galaxy S25 256 GB quantity to 2."""
    new_item={
        "id":id,
        "quantity":quantity,
        "unit_price":unit_price,
        }
    cart.append(new_item)
    return  new_item ,"item added"
    

def clear_cart():
    """clear cart"""
    cart.clear()
    return "cart cleard"


def remove_from_cart(id:str):
    """you get an ID and if the customer asks  to remove product form cart , subtract or remove the item."""


    return cart ,"item removed"

def get_cart():
    """summarise what in the cart, find total of each product (each product quantity*unit_price ) then subtotal. return subtotal , add all the information to the cart."""
    
    return cart


def get_promocodes(code:str):
    """if customer gives you a correct promocode , give 10% discount"""
    if code.strip().upper()=="PYTHON2026":
        return "discount approved"
    return "wrong promocode"

   



agent = create_agent(
    model="anthropic:claude-sonnet-4-6",
    tools=[
        {
            "type": "web_search_20250305",
            "name": "web_search",
            "max_uses": 5, 
        },
        find_product,
        add_to_cart,
        clear_cart,
        remove_from_cart,
        get_cart,
        get_promocodes,
    ],
    system_prompt="You are a helpful supermarket assistant. only talk about supermarket, nothing else",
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



