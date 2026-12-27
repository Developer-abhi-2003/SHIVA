
"""
SHIVA - Smart Human Interaction & Voice Assistant

Version: 0.2
Description: Text and voice-controlled personal assistant.
"""

from pathlib import Path

from shiva.core.command_handler import process_command
from shiva.speech.microphone import record_audio
from shiva.speech.speech_to_text import transcribe_audio
from shiva.speech.text_to_speech import speak_text
from shiva.utils.logger import setup_logging


PROJECT_ROOT = Path(__file__).resolve().parents[2]
VOICE_RECORDING_PATH = PROJECT_ROOT / "recordings" / "voice_command.wav"


def welcome():
    """Display SHIVA's welcome message."""

    print("=" * 45)
    print("       SHIVA PERSONAL ASSISTANT")
    print("  Smart Human Interaction & Voice Assistant")
    print("=" * 45)
    print("SHIVA: Hello! I am ready to assist you.")
    print("Type 'help' to see available commands.")
    print("Type 'voice' or 'listen' to speak.\n")


def get_voice_command(logger) -> str:
    """Record and transcribe a voice command."""

    try:
        record_audio(VOICE_RECORDING_PATH, duration=5)
        recognized_text = transcribe_audio(VOICE_RECORDING_PATH)

    except Exception:
        logger.exception("Voice input failed.")
        print("SHIVA: I couldn't process your voice. Please try again.\n")
        return ""

    if not recognized_text:
        print("SHIVA: I couldn't recognize your speech. Please try again.\n")
        return ""

    print(f"You (voice): {recognized_text}")
    return recognized_text


def speak_response(message: str, logger) -> None:
    """Speak SHIVA's response without interrupting text output."""

    try:
        speak_text(message)

    except Exception:
        logger.exception("Text-to-speech failed.")

def main():
    """Main application loop."""

    logger = setup_logging()
    logger.info("SHIVA started.")

    welcome()

    while True:

        try:
            user_input = input("You (type 'voice' to speak): ").strip()

        except (KeyboardInterrupt, EOFError):
            print("\nSHIVA: Goodbye! Have a great day.")
            logger.info("SHIVA stopped by user interruption.")
            break

        if not user_input:
            continue

        if user_input.lower() in ("voice", "listen"):
            user_input = get_voice_command(logger)

            if not user_input:
                continue

        if user_input.strip().lower() in ("exit", "quit", "bye"):
            print("SHIVA: Goodbye! Have a great day.")
            logger.info("SHIVA shut down normally.")
            break
        try:
            response = process_command(user_input)

        except Exception:
            logger.exception("Command processing failed.")
            print("SHIVA: Something went wrong. Please try again.\n")
            continue

        print(f"SHIVA: {response}\n")
        speak_response(response, logger)


if __name__ == "__main__":
    main()
