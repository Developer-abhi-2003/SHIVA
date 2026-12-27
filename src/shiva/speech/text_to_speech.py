
"""
SHIVA - Text-to-Speech Module

Description: Converts text into spoken audio using pyttsx3.
"""

import pyttsx3


_engine = None


def initialize_engine():
    """Initialize the Windows SAPI5 speech engine."""

    global _engine

    if _engine is None:
        _engine = pyttsx3.init(driverName="sapi5")

        # Configure speech properties.
        _engine.setProperty("rate", 170)
        _engine.setProperty("volume", 1.0)

    return _engine


def speak_text(text: str) -> None:
    """Convert the supplied text into speech."""

    if not isinstance(text, str):
        raise TypeError("Speech input must be a string.")

    text = text.strip()

    if not text:
        return

    engine = initialize_engine()
    engine.say(text)
    engine.runAndWait()


def main():
    """Test SHIVA's text-to-speech capability."""

    print("=" * 45)
    print("       SHIVA TEXT-TO-SPEECH TEST")
    print("=" * 45)

    try:
        print("SHIVA: Speaking...")
        speak_text(
            "Hello! I am SHIVA, your personal virtual assistant. "
            "I can now speak with you."
        )
        print("SHIVA: Speech test completed.")

    except Exception:
        print("SHIVA: Text-to-speech encountered an error.")
        raise


if __name__ == "__main__":
    main()