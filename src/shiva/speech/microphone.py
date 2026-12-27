
"""
SHIVA - Microphone Module

Captures audio from the default microphone
and saves it as a WAV audio file.
"""

from pathlib import Path
import wave

import sounddevice as sd


def record_audio(
    output_path: str | Path,
    duration: int = 5,
    sample_rate: int = 16000
) -> Path:
    """Record microphone audio and save it as a WAV file."""

    if duration <= 0:
        raise ValueError("Recording duration must be positive.")

    if sample_rate <= 0:
        raise ValueError("Sample rate must be positive.")

    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    print(f"Recording for {duration} seconds...")

    # Capture audio from the default microphone
    audio = sd.rec(
        frames=duration * sample_rate,
        samplerate=sample_rate,
        channels=1,
        dtype="int16"
    )

    # Wait until recording finishes
    sd.wait()

    # Save recorded audio as a WAV file
    with wave.open(str(output_path), "wb") as wav_file:
        wav_file.setnchannels(1)
        wav_file.setsampwidth(2)
        wav_file.setframerate(sample_rate)
        wav_file.writeframes(audio.tobytes())

    print("Recording completed successfully.")

    return output_path


# Manual microphone test
def main():

    print("=" * 45)
    print("       SHIVA MICROPHONE TEST")
    print("=" * 45)

    input("Press Enter when you are ready to speak...")

    output_file = Path("recordings") / "first_voice_test.wav"

    try:
        saved_file = record_audio(output_file)

        print(f"Audio saved successfully: {saved_file}")

    except sd.PortAudioError as error:
        print(f"Microphone error: {error}")


if __name__ == "__main__":
    main()