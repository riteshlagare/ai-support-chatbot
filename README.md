# AI Customer Support Chatbot 🤖

A smart AI-powered customer support chatbot built with Python and Claude AI.
Designed for small businesses to automate customer support and save time.

## Features
- Natural language understanding
- Multi-turn conversation memory
- Handles orders, returns, product queries
- Easy to customize for any business
- Clean terminal interface

## Tech Stack
- Python 3.8+
- Anthropic Claude API
- Conversation history management

## Setup

1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/ai-support-chatbot.git
cd ai-support-chatbot
```

2. Install dependencies
```bash
pip install -r requirements.txt
```

3. Set your API key
```bash
export ANTHROPIC_API_KEY=your_api_key_here
```

4. Run the chatbot
```bash
python chatbot.py
```

## Example Conversation
```
You: Hi, I want to return my order
Bot: I'd be happy to help you with your return! Could you please provide your order number so I can look into this for you?

You: My order number is #12345
Bot: Thank you! I've located order #12345. Our return process is simple — just ship the item back within 30 days and we'll process your refund within 3-5 business days.
```

## Customization
Edit the `SYSTEM_PROMPT` in `chatbot.py` to customize the bot for your specific business needs.

## Built By
**Ritesh Lagare** — Python Developer & AI Automation Specialist
- Upwork: https://www.upwork.com/freelancers/~0102862d2c84a768d9
