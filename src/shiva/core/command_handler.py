
"""
SHIVA - Command Handler
Handles user commands and conversational responses.
"""

from datetime import datetime


def process_command(command: str) -> str:
    """Process user input and return an appropriate response."""

    # Normalize user input
    command = " ".join(command.strip().lower().split())
    command = command.rstrip("?!.,")
    
    # Greetings
    if command in ("hello", "hi", "hey", "hii", "hiii"):
        return "Hello! How can I help you?"

    # General conversation
    elif command in ("how are you", "how are you doing"):
        return "I am doing great! Thanks for asking."

    elif command in ("who are you", "what is your name"):
        return "I am SHIVA, your personal virtual assistant."

    elif command in ("thank you", "thanks", "thankyou"):
        return "You're welcome! Always happy to help."

    # Date and time
    elif command == "time":
        current_time = datetime.now().strftime("%I:%M:%S %p")
        return f"The current time is {current_time}."

    elif command == "date":
        current_date = datetime.now().strftime("%d %B %Y")
        return f"Today's date is {current_date}."

    # Help
    elif command == "help":
        return (
            "Available commands:\n"
            "  hello       - Greet SHIVA\n"
            "  how are you - Ask how SHIVA is doing\n"
            "  who are you - Know about SHIVA\n"
            "  thank you   - Thank SHIVA\n"
            "  time        - Check current time\n"
            "  date        - Check today's date\n"
            "  help        - Display available commands\n"
            "  exit        - Close SHIVA"
        )

    # Unknown commands
    else:
        return "Sorry, I don't understand that command yet."
