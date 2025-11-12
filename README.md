# Multi-Tool AI Assistant

A smart chatbot that uses different tools to help answer questions - it can do math, run Python code, tell the time, and share jokes.

## What It Does

This project shows how AI agents work by letting them pick the right tool for each task. When you ask a question, the agent thinks about which tool to use, executes it, and gives you an answer.

**Tools available:**
- Calculator for math problems
- Python code runner for data tasks
- Time checker
- Joke generator

## Setup

1. Clone this repo and create a virtual environment
2. Install requirements from requirements.txt
3. Get a free API key from https://ai.google.dev and add it to a `.env` file:
```
GOOGLE_API_KEY=your_key_here
```

4. Run it:
```bash
streamlit run app.py
```

## How to Use

Open the app and try asking:
- "What's 234 times 567?"
- "Generate 10 random numbers and find their average"
- "What time is it?"
- "Tell me a joke"

You can turn tools on/off in the sidebar and see how the agent thinks through problems.

## Tech tools
- Python
- LangChain for the agent logic
- Google Gemini 2.5 Flash (free API)
- Streamlit for the interface
