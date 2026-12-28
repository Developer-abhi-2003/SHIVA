
from unittest.mock import Mock

import pytest

from shiva.core import command_handler


@pytest.mark.parametrize(
    "user_input, expected_argument",
    [
        ("play a romantic song", "play a romantic song"),
        ("play romantic song", "play romantic song"),
        ("play gehra hua", "play gehra hua"),
        ("play gehra hua song", "play gehra hua song"),
        ("listen to gehra hua", "listen to gehra hua"),
        ("gehra hua", "gehra hua"),
        ("PLAY A ROMANTIC SONG?", "play a romantic song"),
    ],
)
def test_music_commands_are_routed(
    monkeypatch, user_input, expected_argument
):
    mock_music = Mock(return_value="Opening Gehra Hua on YouTube.")
    mock_website = Mock()
    mock_application = Mock()

    monkeypatch.setattr(
        command_handler, "play_song", mock_music
    )
    monkeypatch.setattr(
        command_handler, "open_website", mock_website
    )
    monkeypatch.setattr(
        command_handler, "open_application", mock_application
    )

    response = command_handler.process_command(user_input)

    assert response == "Opening Gehra Hua on YouTube."
    mock_music.assert_called_once_with(expected_argument)
    mock_website.assert_not_called()
    mock_application.assert_not_called()


@pytest.mark.parametrize("command", ["play", "listen to"])
def test_incomplete_music_commands(monkeypatch, command):
    mock_music = Mock(return_value="Please specify a song.")

    monkeypatch.setattr(
        command_handler, "play_song", mock_music
    )

    response = command_handler.process_command(command)

    assert response == "Please specify a song."
    mock_music.assert_called_once_with(command)


def test_help_includes_music_commands():
    response = command_handler.process_command("help")

    assert "play <song>" in response
    assert "play a romantic song" in response
    assert "Gehra Hua" in response