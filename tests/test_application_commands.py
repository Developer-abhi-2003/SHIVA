
from unittest.mock import Mock

import pytest

from shiva.core import command_handler


@pytest.mark.parametrize(
    "user_input, expected_argument",
    [
        ("open notepad", "open notepad"),
        ("launch calculator", "launch calculator"),
        ("start paint", "start paint"),
        ("notepad", "notepad"),
        (" OPEN    NOTEPAD? ", "open notepad"),
    ],
)
def test_application_commands_are_routed(
    monkeypatch, user_input, expected_argument
):
    mock_launcher = Mock(return_value="Opening application.")

    monkeypatch.setattr(
        command_handler,
        "open_application",
        mock_launcher
    )

    response = command_handler.process_command(user_input)

    assert response == "Opening application."
    mock_launcher.assert_called_once_with(expected_argument)


def test_incomplete_application_command(monkeypatch):
    mock_launcher = Mock()

    monkeypatch.setattr(
        command_handler,
        "open_application",
        mock_launcher
    )

    response = command_handler.process_command("open")

    assert response == "Please specify an application name."
    mock_launcher.assert_not_called()


def test_help_includes_application_commands():
    response = command_handler.process_command("help")

    assert "open <application>" in response
    assert "notepad, calculator, paint" in response
