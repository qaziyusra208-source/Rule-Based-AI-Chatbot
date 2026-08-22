# Project 1: Rule-Based AI Chatbot

**Author:** Yusra Qazi  
**Program:** Artificial Intelligence Industrial Training Kit  
**Batch:** 2026

## Project goal

Create a simple chatbot that responds to predefined user inputs using rule-based logic, handles greetings and exit commands, and runs continuously until the user ends the conversation.

## Requirements completed

- Handles greetings such as `hello`, `hi`, and `hey`
- Handles exit commands: `bye`, `exit`, `quit`, and `goodbye`
- Uses deterministic decision-making logic
- Runs inside a continuous `while` loop
- Normalizes uppercase letters, punctuation, and extra spaces
- Contains more than five conversational intents
- Provides a fallback response for unknown questions
- Handles blank input and keyboard interruption safely
- Includes automated tests

## How the chatbot works

1. The program receives a message from the user.
2. `normalize()` converts it to lowercase and removes punctuation and extra spaces.
3. `get_response()` checks whether the message is an exit command.
4. Otherwise, it searches the response dictionary for an exact rule.
5. It returns a fallback message if no rule matches.
6. The loop continues until an exit command is entered.

## Run the project

Python 3.9 or newer is recommended. No third-party packages are required.

```bash
python main.py
```

Example:

```text
Nova: Hello! Type 'help' for options or 'bye' to exit.
You: hello
Nova: Hello! I am Nova. How can I help you?
You: what can you do?
Nova: I can greet you, explain what I am, offer help, and end our chat politely.
You: bye
Nova: Goodbye! Thank you for chatting with me.
```

## Run the tests

```bash
python -m unittest discover -s tests -v
```

## File structure

```text
Yusra-Qazi-Project-1-Rule-Based-AI-Chatbot/
├── main.py
├── README.md
├── LICENSE
├── .gitignore
└── tests/
    └── test_chatbot.py
```

## Learning outcomes

- Control flow and continuous loops
- String cleaning and input validation
- Dictionary-based rule lookup
- Functions and separation of concerns
- Basic automated testing
- Foundations of deterministic AI systems

