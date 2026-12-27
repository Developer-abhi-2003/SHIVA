
"""
SHIVA - Smart Human Interaction & Voice Assistant

Version: 0.1
Description: Basic command-line personal assistant.
"""

from datetime import datetime


# Display the welcome message
def welcome():
    print("=" * 45)
    print("       SHIVA PERSONAL ASSISTANT")
    print("  Smart Human Interaction & Voice Assistant")
    print("=" * 45)
    print("SHIVA: Hello! I am ready to assist you.")
    print("Type 'help' to see available commands.\n")


# Process the user's command
def process_command(command: str) -> str:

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


# Main application
def main():

    welcome()

    while True:

        try:
            user_input = input("You: ")

        except (KeyboardInterrupt, EOFError):
            print("\nSHIVA: Goodbye! Have a great day.")
            break

        if user_input.strip().lower() in ("exit", "quit", "bye"):
            print("SHIVA: Goodbye! Have a great day.")
            break

        if not user_input.strip():
            continue

        response = process_command(user_input)

        print(f"SHIVA: {response}\n")


# Program entry point
if __name__ == "__main__":
    main()
