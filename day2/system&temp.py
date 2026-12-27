import os
from pathlib import Path

from dotenv import load_dotenv
from groq import Groq


load_dotenv(Path(__file__).with_name(".env"))
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY was not found in day2/.env")

client = Groq(api_key=GROQ_API_KEY)

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {
            "role": "system",
            "content": (
                "You are a brand manager. Suggest one name for a clothing company. "
                "The name must be one word. Give only the name."
            ),
        },
        {
            "role": "user",
            "content": "Suggest a name for my clothing company",
        },
    ],
    temperature=0,
)

print(response.choices[0].message.content)
