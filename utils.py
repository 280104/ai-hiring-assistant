import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("OPENROUTER_API_KEY")
print("📂 .env loaded:", bool(API_KEY))
print("🔑 OpenRouter Key Loaded:", bool(API_KEY))

API_URL = "https://openrouter.ai/api/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

def call_model(messages):
    formatted_messages = [
        {"role": msg["role"], "content": msg["content"]}
        for msg in messages
    ]

    payload = {
        "model": "mistralai/mistral-7b-instruct",
        "messages": formatted_messages
    }

    try:
        response = requests.post(API_URL, headers=headers, json=payload)
        response.raise_for_status()
        reply = response.json()
        return reply["choices"][0]["message"]["content"]
    except Exception as e:
        return f"❌ Error calling model: {str(e)}"

def initial_greeting():
    return """👋 Hi there! Welcome to TalentScout, your AI Hiring Assistant.

I'm here to collect some basic information about you and ask a few technical questions based on your skills.

Shall we begin? (Type 'exit' anytime to stop.)"""

def generate_questions_prompt(tech_stack):
    return f"""
The candidate is applying for a tech role and mentioned they are experienced in the following technologies: {tech_stack}.

Generate 3-5 technical interview questions to assess their skills. Be direct, job-relevant, and include various difficulty levels.
"""

exit_keywords = ["exit", "quit", "bye", "thank you", "stop"]

def check_exit(user_input):
    return user_input.lower() in exit_keywords

def end_conversation(name):
    return f"""✅ Thanks, {name}! Your responses have been recorded. Our team will review your submission and get back to you soon. Have a great day! 🙌"""
