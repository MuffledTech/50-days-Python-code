from openai import OpenAI

# Initialize client
client = OpenAI(api_key="YOUR_API_KEY")

messages = [
    {"role": "system", "content": "You are an intelligent assistant."}
]

while True:
    message = input("User: ")
    if message.lower() in ["exit", "quit"]:
        print("Exiting chat...")
        break

    messages.append({"role": "user", "content": message})

    # Create chat completion
    chat = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=messages
    )

    reply = chat.choices[0].message.content
    print(f"ChatGPT: {reply}")

    messages.append({"role": "assistant", "content": reply})
