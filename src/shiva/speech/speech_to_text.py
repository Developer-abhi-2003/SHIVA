
"""
SHIVA - Speech-to-Text Module

Converts recorded WAV audio into text using Vosk.
"""

import json
import wave
from pathlib import Path

from vosk import Model, KaldiRecognizer


# Project directory
PROJECT_ROOT = Path(__file__).resolve().parents[3]

# Vosk model directory
MODEL_PATH = (
    PROJECT_ROOT / "models" / "vosk-model-small-en-in-0.4"
)


def transcribe_audio(audio_path: str | Path) -> str:
    """
    Convert a WAV audio file into text using Vosk.

    Supports mono, 16-bit PCM WAV recordings.
    """

    audio_path = Path(audio_path)

    # Check audio file
    if not audio_path.is_file():
        raise FileNotFoundError(
            f"Audio file not found: {audio_path}"
        )

    # Check model directory
    if not MODEL_PATH.is_dir():
        raise FileNotFoundError(
            f"Vosk model not found: {MODEL_PATH}"
        )

    with wave.open(str(audio_path), "rb") as audio_file:

        channels = audio_file.getnchannels()
        sample_width = audio_file.getsampwidth()
        sample_rate = audio_file.getframerate()

        if channels != 1:
            raise ValueError("Audio must be mono.")

        if sample_width != 2:
            raise ValueError("Audio must use 16-bit PCM.")

        if sample_rate <= 0:
            raise ValueError("Invalid audio sample rate.")

        # Load the Vosk model
        model = Model(str(MODEL_PATH))

        recognizer = KaldiRecognizer(
            model,
            sample_rate
        )

        recognized_parts = []

        print("SHIVA: Recognizing your voice...")

        # Read audio in smaller chunks
        while True:

            audio_data = audio_file.readframes(4000)

            if not audio_data:
                break

            if recognizer.AcceptWaveform(audio_data):

                result = json.loads(recognizer.Result())

                text = result.get("text", "")

                if text:
                    recognized_parts.append(text)

        # Get the final recognition result
        final_result = json.loads(recognizer.FinalResult())

        final_text = final_result.get("text", "")

        if final_text:
            recognized_parts.append(final_text)

        return " ".join(recognized_parts).strip()


# Manual speech recognition test
def main():

    print("=" * 45)
    print("       SHIVA SPEECH RECOGNITION")
    print("=" * 45)

    audio_file = (
        PROJECT_ROOT / "recordings" / "first_voice_test.wav"
    )

    try:

        recognized_text = transcribe_audio(audio_file)

        print("\nSHIVA: Recognition completed.")

        if recognized_text:
            print(f"Recognized Text: {recognized_text}")
        else:
            print("SHIVA: No speech was recognized.")

    except (FileNotFoundError, ValueError) as error:
        print(f"SHIVA: {error}")

    except wave.Error as error:
        print(f"SHIVA: Invalid WAV file: {error}")

    except Exception:
        print("SHIVA: Speech recognition encountered an error.")
        raise


if __name__ == "__main__":
    main()
