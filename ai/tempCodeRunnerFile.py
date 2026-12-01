from openai import OpenAI

client = OpenAI()

# First API request
response = client.responses.create(
    model="gpt-6-luna",
    input="Write a one-sentence bedtime story about a unicorn.",
)

print(response.output_text)