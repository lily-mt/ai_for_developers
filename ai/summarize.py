from openai import OpenAI

client = OpenAI()

MODEL_NAME = "gpt-6-luna"  
SYSTEM_PROMPT = (
    "შეაჯამე მოწოდებული ტექსტი ქართულად, მაქსიმუმ ორ წინადადებაში."
)


def summarize_text(text: str) -> str | None:
    cleaned = text.strip()
    if not cleaned:
        print("ტექსტი ცარიელია — მოთხოვნა API-ზე არ გაიგზავნა.")
        return None

    response = client.responses.create(
        model=MODEL_NAME,
        instructions=SYSTEM_PROMPT,
        input=cleaned,
    )
    return response.output_text


if __name__ == "__main__":
    user_text = input("შეიყვანეთ შესაჯამებელი ტექსტი: ")

    summary = summarize_text(user_text)
    if summary:
        print("\nშეჯამება:")
        print(summary)