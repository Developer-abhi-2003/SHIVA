
"""
SHIVA - Main Application Tests
"""

from pathlib import Path

from shiva import main as shiva_main


def test_main_handles_command_processing_error(monkeypatch, capsys):

    # Simulate an unexpected command-processing error
    def raise_test_error(command):
        raise RuntimeError("simulated test error")

    monkeypatch.setattr(
        shiva_main,
        "process_command",
        raise_test_error
    )

    # Provide two inputs: one causes an error, one exits
    inputs = iter(["trigger error", "exit"])

    monkeypatch.setattr(
        "builtins.input",
        lambda prompt: next(inputs)
    )

    # Run SHIVA
    shiva_main.main()

    # Capture terminal output
    captured = capsys.readouterr()

    assert "Something went wrong. Please try again." in captured.out

    # Verify that the exception was recorded in the log
    log_file = (
        Path(__file__).resolve().parents[1]
        / "logs"
        / "shiva.log"
    )

    log_content = log_file.read_text(encoding="utf-8")

    assert "Command processing failed." in log_content
    assert "RuntimeError: simulated test error" in log_content
