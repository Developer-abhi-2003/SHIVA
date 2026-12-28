
import webbrowser
from unittest.mock import patch

import pytest

from shiva.skills.website_launcher import open_website


@pytest.mark.parametrize(
    "command, expected_name, expected_url",
    [
        ("google", "Google", "https://www.google.com"),
        ("open google", "Google", "https://www.google.com"),
        ("launch youtube", "YouTube", "https://www.youtube.com"),
        ("go to you tube", "YouTube", "https://www.youtube.com"),
        ("visit github.com", "GitHub", "https://github.com"),
        ("start chat gpt", "ChatGPT", "https://chatgpt.com"),
        ("open wikipedia.org", "Wikipedia", "https://www.wikipedia.org"),
        (" OPEN    GOOGLE? ", "Google", "https://www.google.com"),
    ],
)
def test_open_approved_website(command, expected_name, expected_url):
    with patch(
        "shiva.skills.website_launcher.webbrowser.open",
        return_value=True,
    ) as mock_open:
        response = open_website(command)

    mock_open.assert_called_once_with(expected_url, new=2)
    assert response == f"Opening {expected_name}."


def test_unknown_website():
    with patch("shiva.skills.website_launcher.webbrowser.open") as mock_open:
        response = open_website("unknown website")

    assert response == (
        "Sorry, this website is not in my approved website list."
    )
    mock_open.assert_not_called()


@pytest.mark.parametrize("command", ["", "   ", "open", "go to"])
def test_empty_website_name(command):
    with patch("shiva.skills.website_launcher.webbrowser.open") as mock_open:
        response = open_website(command)

    assert response == "Please specify a website name."
    mock_open.assert_not_called()


def test_browser_returns_false():
    with patch(
        "shiva.skills.website_launcher.webbrowser.open",
        return_value=False,
    ):
        response = open_website("google")

    assert response == "I couldn't open Google in your browser."


@pytest.mark.parametrize(
    "error",
    [webbrowser.Error("Browser error"), OSError("System error")],
)
def test_browser_error(error):
    with patch(
        "shiva.skills.website_launcher.webbrowser.open",
        side_effect=error,
    ):
        response = open_website("google")

    assert response == "I couldn't open Google in your browser."


def test_invalid_input_type():
    with pytest.raises(TypeError):
        open_website(123)