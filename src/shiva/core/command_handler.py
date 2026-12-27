
"""
SHIVA - Command Handler
Handles user commands and generates responses.
"""

from datetime import datetime


def process_command(command: str) -> str:
    """Process a command and return the appropriate response."""

    command = command.strip().lower()

    if command in ("hello", "hi", "hey"):
        return "Hello! How can I help you?"

    elif command == "time":
        current_time = datetime.now().strftime("%I:%M:%S %p")
        return f"The current time is {current_time}."

    elif command == "date":
        current_date = datetime.now().strftime("%d %B %Y")
        return f"Today's date is {current_date}."

    elif command == "help":
        return (
            "Available commands:\n"
            "  hello - Greet SHIVA\n"
            "  time  - Check current time\n"
            "  date  - Check today's date\n"
            "  help  - Display available commands\n"
            "  exit  - Close SHIVA"
        )

    else:
        return "Sorry, I don't understand that command yet."

