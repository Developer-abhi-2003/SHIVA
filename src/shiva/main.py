
"""
SHIVA - Smart Human Interaction & Voice Assistant

Version: 0.1
Description: Basic command-line personal assistant.
"""

from shiva.core.command_handler import process_command
from shiva.utils.logger import setup_logging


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

    logger = setup_logging()
    logger.info("SHIVA started.")

    welcome()

    while True:

        try:
            user_input = input("You: ")

        except (KeyboardInterrupt, EOFError):
            print("\nSHIVA: Goodbye! Have a great day.")
            logger.info("SHIVA stopped by user interruption.")
            break

        if user_input.strip().lower() in ("exit", "quit", "bye"):
            print("SHIVA: Goodbye! Have a great day.")
            logger.info("SHIVA shut down normally.")
            break

        if not user_input.strip():
            continue

        try:
            response = process_command(user_input)

        except Exception:
            logger.exception("Command processing failed.")
            print("SHIVA: Something went wrong. Please try again.\n")
            continue

        print(f"SHIVA: {response}\n")


if __name__ == "__main__":
    main()
