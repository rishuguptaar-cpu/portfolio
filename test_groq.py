from groq import Groq
import os

key = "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"
client = Groq(api_key=key)

models = ["llama-3.3-70b-versatile", "llama-3.1-8b-instant", "mixtral-8x7b-32768"]

for model in models:
    try:
        print(f"Testing model: {model}")
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "user",
                    "content": "Hello",
                }
            ],
            model=model,
        )
        print(f"Success with {model}: {chat_completion.choices[0].message.content}")
        break  # stop on first success
    except Exception as e:
        print(f"Failed with {model}: {e}")
