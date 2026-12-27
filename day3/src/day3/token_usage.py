import os
from pathlib import Path

from dotenv import load_dotenv
from groq import Groq


project_env = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(project_env)
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY was not found in day3/.env")

client = Groq(api_key=api_key)
model = "openai/gpt-oss-20b"
prompts = [
    "Hi!",
    "Explain time travel in detail, but under 100 words.",
    "Write a 1000-word essay on machine learning.",
]

for prompt in prompts:
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=5000,
    )
    usage = response.usage
    print(
        f"Prompt: {prompt}\n"
        f"Prompt tokens: {usage.prompt_tokens}; "
        f"completion tokens: {usage.completion_tokens}; "
        f"total tokens: {usage.total_tokens}; "
        f"finish reason: {response.choices[0].finish_reason}\n"
    )
