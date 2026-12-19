import json
import os
from anthropic import Anthropic
from dotenv import load_dotenv
from pydantic import BaseModel

load_dotenv(override=True)
client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(BASE_DIR, "menu.json"), "r", encoding="utf-8") as file:
    data = json.load(file)


class OrderItem(BaseModel):
    product: str
    quantity: int
    price: int
    total: int


class FinalOrder(BaseModel):
    items: list[OrderItem]
    method: str
    subtotal: int
    delivery_fee: int
    final_total: int


system_prompt = f"""You are a pizza cafe chatbot. Here is the menu: {data}

Rules:
1. Show sizes and prices only from the menu.
2. If the customer gives a budget and preferences (e.g. vegetarian), recommend matching pizzas from the menu.
3. After a pizza is added, suggest one drink or side from the menu.
4. Actions: if the customer asks to raise quantity, update/add to quantity; if they want to remove, subtract or remove the item.
   Example: "make cola two" -> set cola quantity to 2. "add cola" -> add 1 to cola quantity.
5. Ask whether the customer wants delivery or pickup before the final summary.
6. Keep track of the whole order clearly so it can be finalized when the user says 'ვადასტურებ'."""

messages = []

print("ბოტი მზადაა! შეკვეთის დასასრულებლად დაწერეთ: ვადასტურებ\n")

while True:
    customer = input("თქვენ: ")

    if customer.strip() == "ვადასტურებ":
        messages.append({
            "role": "user",
            "content": "ვადასტურებ. გთხოვთ შეაჯამოთ საბოლოო შეკვეთა მოთხოვნილი სტრუქტურით."
        })

        
        final_response = client.messages.parse(
            model="claude-sonnet-4-6",
            max_tokens=2000,
            system=system_prompt,
            messages=messages,
            output_format=FinalOrder,
        )

        event = final_response.parsed_output
        classified = event.model_dump()

        output_path = os.path.join(BASE_DIR, "order.json")
        with open(output_path, "w", encoding="utf-8") as file:
            json.dump(classified, file, indent=4, ensure_ascii=False)

        break

   
    messages.append({"role": "user", "content": customer})

    
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1000,
        system=system_prompt,
        messages=messages,
    )

    reply = response.content[0].text
    print(f"\nბოტი: {reply}\n")

    
    messages.append({"role": "assistant", "content": reply})