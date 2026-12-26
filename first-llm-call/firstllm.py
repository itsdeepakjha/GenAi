from groq import Groq

client = Groq()

response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",

    messages=[
        {
            "role": "system",
            "content": "You are a helpful AI teacher."
        },
        {
            "role": "user",
            "content": "Explain Artificial Intelligence."
        }
    ],

    temperature=0.7,
    max_tokens=500
)

print(response.choices[0].message.content)