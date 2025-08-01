import os

# Simulated model response – no API needed
def call_model(messages):
    tech_stack = messages[0]["content"]

    # Simulate extracting relevant tech terms for mock question generation
    stack_keywords = tech_stack.lower().split(",") if "," in tech_stack else [tech_stack]
    stack_keywords = [s.strip().capitalize() for s in stack_keywords]

    # Create mock questions
    questions = []
    for tech in stack_keywords:
        questions.extend([
            f"What are some key features of {tech}?",
            f"How do you handle errors or exceptions in {tech}?",
            f"What are best practices for using {tech} in production?"
        ])
        if len(questions) >= 5:
            break  # Only return 3–5 total questions

    return "\n".join(f"{i+1}. {q}" for i, q in enumerate(questions[:5]))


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
