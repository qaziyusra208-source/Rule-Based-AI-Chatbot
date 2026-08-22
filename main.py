"""A simple, deterministic rule-based chatbot.

Author: Yusra Qazi
"""

from __future__ import annotations

import re


BOT_NAME = "Nova"

RESPONSES = {
    "hello": f"Hello! I am {BOT_NAME}. How can I help you?",
    "hi": f"Hi! I am {BOT_NAME}. How can I help you?",
    "hey": f"Hey! I am {BOT_NAME}. What would you like to know?",
    "good morning": "Good morning! I hope you have a productive day.",
    "good evening": "Good evening! How can I assist you?",
    "how are you": "I am functioning well, thank you. How are you?",
    "what is your name": f"My name is {BOT_NAME}, a rule-based AI chatbot.",
    "who are you": f"I am {BOT_NAME}, a chatbot created by Yusra Qazi.",
    "what can you do": "I can greet you, explain what I am, offer help, and end our chat politely.",
    "help": "Try: hello, how are you, who are you, what can you do, thank you, or bye.",
    "thank you": "You are welcome!",
    "thanks": "You are welcome!",
}

EXIT_COMMANDS = {"bye", "exit", "quit", "goodbye"}
EXIT_RESPONSE = "Goodbye! Thank you for chatting with me."
FALLBACK_RESPONSE = "I do not understand that yet. Type 'help' to see what I can answer."


def normalize(text: str) -> str:
    """Return lowercase text without punctuation or repeated whitespace."""
    cleaned = re.sub(r"[^a-z0-9\s]", " ", text.lower())
    return " ".join(cleaned.split())


def get_response(user_input: str) -> tuple[str, bool]:
    """Return `(response, should_exit)` for a user message."""
    cleaned = normalize(user_input)
    if cleaned in EXIT_COMMANDS:
        return EXIT_RESPONSE, True
    return RESPONSES.get(cleaned, FALLBACK_RESPONSE), False


def run_chatbot() -> None:
    """Run the chatbot until the user enters an exit command."""
    print(f"{BOT_NAME}: Hello! Type 'help' for options or 'bye' to exit.")
    while True:
        try:
            user_input = input("You: ")
        except (EOFError, KeyboardInterrupt):
            print(f"\n{BOT_NAME}: {EXIT_RESPONSE}")
            break

        if not user_input.strip():
            print(f"{BOT_NAME}: Please enter a message.")
            continue

        response, should_exit = get_response(user_input)
        print(f"{BOT_NAME}: {response}")
        if should_exit:
            break


if __name__ == "__main__":
    run_chatbot()

