
from unittest.mock import Mock

import pytest

from shiva.core import command_handler


@pytest.mark.parametrize(
    "user_input, expected_argument",
    [
        ("open google", "open google"),
        ("google", "google"),
        ("launch youtube", "launch youtube"),
        ("go to you tube", "go to you tube"),
        ("visit github.com", "visit github.com"),
        ("start chat gpt", "start chat gpt"),
        (" OPEN    GOOGLE? ", "open google"),
        ("open wikipedia.org", "open wikipedia.org"),
    ],
)
def test_website_commands_are_routed(
    monkeypatch, user_input, expected_argument
):
    mock_website = Mock(return_value="Opening website.")
    mock_application = Mock(return_value="Opening application.")

    monkeypatch.setattr(
        command_handler, "open_website", mock_website
    )
    monkeypatch.setattr(
        command_handler, "open_application", mock_application
    )

    response = command_handler.process_command(user_input)

    assert response == "Opening website."
    mock_website.assert_called_once_with(expected_argument)
    mock_application.assert_not_called()


@pytest.mark.parametrize("command", ["go to", "visit"])
def test_incomplete_website_command(monkeypatch, command):
    mock_website = Mock(return_value="Please specify a website name.")

    monkeypatch.setattr(
        command_handler, "open_website", mock_website
    )

    response = command_handler.process_command(command)

    assert response == "Please specify a website name."
    mock_website.assert_called_once_with(command)


def test_help_includes_website_commands():
    response = command_handler.process_command("help")

    assert "open <website>" in response
    assert "go to <website>" in response
    assert "visit <website>" in response
    assert "google, youtube, github" in response