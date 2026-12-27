
"""
SHIVA - Command Handler Tests

Tests the command processing functionality.
"""

import re
import pytest

from shiva.core.command_handler import process_command


# Test greetings and conversational commands
@pytest.mark.parametrize(
    "user_input, expected",
    [
        ("hello", "Hello! How can I help you?"),
        ("hi", "Hello! How can I help you?"),
        ("hey", "Hello! How can I help you?"),
        ("hii", "Hello! How can I help you?"),
        ("hiii", "Hello! How can I help you?"),
        ("how are you", "I am doing great! Thanks for asking."),
        ("who are you", "I am SHIVA, your personal virtual assistant."),
        ("thanks", "You're welcome! Always happy to help."),
    ]
)
def test_conversational_commands(user_input, expected):
    assert process_command(user_input) == expected


# Test capitalization
def test_case_insensitive_command():
    assert process_command("HELLO") == "Hello! How can I help you?"


# Test extra spaces and punctuation
def test_command_normalization():
    assert process_command("  HOW   ARE   YOU?  ") == (
        "I am doing great! Thanks for asking."
    )


# Test time response
def test_time_command():
    response = process_command("time")

    assert re.fullmatch(
        r"The current time is \d{2}:\d{2}:\d{2} (AM|PM)\.",
        response
    )


# Test date response
def test_date_command():
    response = process_command("date")

    assert response.startswith("Today's date is ")
    assert response.endswith(".")


# Test help command
def test_help_command():
    response = process_command("help")

    assert "hello" in response
    assert "how are you" in response
    assert "who are you" in response
    assert "time" in response
    assert "date" in response
    assert "exit, quit, bye" in response


# Test unknown command
def test_unknown_command():
    response = process_command("play music")

    assert response == (
        "Sorry, I don't understand that command yet."
    )


# Test empty and whitespace-only inputs
@pytest.mark.parametrize(
    "user_input",
    ["", " ", "\t", "\n"]
)
def test_empty_or_whitespace_command(user_input):
    response = process_command(user_input)

    assert response == (
        "Sorry, I don't understand that command yet."
    )
