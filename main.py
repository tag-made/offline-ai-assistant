import json
import os
from openai import OpenAI

MEMORY_FILE = "memory.json"

client = OpenAI(
    base_url="http://127.0.0.1:1234/v1",
    api_key="lm-studio"
)

# Load memory
if os.path.exists(MEMORY_FILE):
    with open(MEMORY_FILE, "r") as f:
        messages = json.load(f)
else:
    messages = []

# Add system prompt if missing
if not messages:
    messages.append({
        "role": "system",
        "content": "You are a personal offline AI assistant."
    })

while True:
    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        break

    if user_input.lower() == "clear":
        messages = [
            {
                "role": "system",
                "content": "You are a personal offline AI assistant."
            }
        ]

        with open(MEMORY_FILE, "w") as f:
            json.dump(messages, f, indent=2)

        print("\nMemory cleared.")
        continue

    messages.append({
        "role": "user",
        "content": user_input
    })

    response = client.chat.completions.create(
        model="qwen2.5-coder-7b-instruct",
        messages=messages,
        temperature=0.7
    )

    assistant_reply = response.choices[0].message.content

    print("\nAssistant:", assistant_reply)

    messages.append({
        "role": "assistant",
        "content": assistant_reply
    })

    messages = messages[-20:]

    # Save memory
    with open(MEMORY_FILE, "w") as f:
        json.dump(messages, f, indent=2)