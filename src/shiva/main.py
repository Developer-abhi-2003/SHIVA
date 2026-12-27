
"""
SHIVA - Smart Human Interaction & Voice Assistant

Version: 0.1
Description: Basic command-line personal assistant.
"""

from shiva.core.command_handler import process_command


def welcome():
    """Display SHIVA's welcome message."""

    print("=" * 45)
    print("       SHIVA PERSONAL ASSISTANT")
    print("  Smart Human Interaction & Voice Assistant")
    print("=" * 45)
    print("SHIVA: Hello! I am ready to assist you.")
    print("Type 'help' to see available commands.\n")


def main():
    """Main application loop."""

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


if __name__ == "__main__":
    main()
