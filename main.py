from openai import OpenAI

client = OpenAI(
    base_url="http://127.0.0.1:1234/v1",
    api_key="lm-studio"
)

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    response = client.chat.completions.create(
        model="qwen2.5-coder-7b-instruct",
        messages=[
            {
                "role": "system",
                "content": "You are a personal offline AI assistant."
            },
            {
                "role": "user",
                "content": user_input
            }
        ],
        temperature=0.7
    )

    print("\nAssistant:", response.choices[0].message.content)