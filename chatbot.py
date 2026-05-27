import os
from anthropic import Anthropic

client = Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

SYSTEM_PROMPT = """You are a helpful customer support assistant for a small business.
You are friendly, professional, and concise.
You help customers with:
- Order status and tracking
- Product information and recommendations
- Returns and refunds
- General inquiries

If you don't know the answer, politely say so and offer to escalate to a human agent.
Always respond in 2-3 sentences maximum."""

conversation_history = []

def chat(user_message):
    conversation_history.append({
        "role": "user",
        "content": user_message
    })

    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=500,
        system=SYSTEM_PROMPT,
        messages=conversation_history
    )

    assistant_message = response.content[0].text
    conversation_history.append({
        "role": "assistant",
        "content": assistant_message
    })

    return assistant_message

def main():
    print("=" * 50)
    print("  AI Customer Support Chatbot")
    print("  Built by Ritesh Lagare")
    print("=" * 50)
    print("Type 'quit' to exit\n")

    while True:
        user_input = input("You: ").strip()
        if not user_input:
            continue
        if user_input.lower() in ["quit", "exit", "bye"]:
            print("Bot: Thank you for contacting us. Have a great day!")
            break

        response = chat(user_input)
        print(f"Bot: {response}\n")

if __name__ == "__main__":
    main()
