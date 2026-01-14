import os
from dotenv import load_dotenv
from openai import OpenAI

# ✅ Load variables from .env file
load_dotenv("api.env")

# ✅ Print to confirm it's loaded
print("API KEY FOUND:", os.getenv("OPENAI_API_KEY") is not None)

# Initialize client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

response = client.chat.completions.create(
    model="gpt-5-nano",
    messages=[
        {"role": "system", "content": "You are a assistant."},
        {"role": "user", "content": "write an english poem."}
    ]
)

print("\nAssistant Reply:\n")
print(response.choices[0].message.content)