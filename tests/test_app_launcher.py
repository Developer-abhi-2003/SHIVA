
import subprocess
from unittest.mock import patch

import pytest

from shiva.skills.app_launcher import open_application


@pytest.mark.parametrize(
    "command, expected_name, expected_executable",
    [
        ("notepad", "Notepad", "notepad.exe"),
        ("open notepad", "Notepad", "notepad.exe"),
("open note pad", "Notepad", "notepad.exe"),
        ("launch calculator", "Calculator", "calc.exe"),
        ("start paint", "Paint", "mspaint.exe"),
        ("text editor", "Notepad", "notepad.exe"),
        ("calc", "Calculator", "calc.exe"),
        ("mspaint", "Paint", "mspaint.exe"),
    ],
)
def test_open_approved_application(
    command, expected_name, expected_executable
):
    with patch("shiva.skills.app_launcher.subprocess.Popen") as mock_popen:
        response = open_application(command)

    mock_popen.assert_called_once_with(
        [expected_executable], shell=False
    )
    assert response == f"Opening {expected_name}."


def test_unknown_application():
    with patch("shiva.skills.app_launcher.subprocess.Popen") as mock_popen:
        response = open_application("unknown app")

    assert response == (
        "Sorry, this application is not "
        "in my approved application list."
    )
    mock_popen.assert_not_called()


def test_empty_application_name():
    with patch("shiva.skills.app_launcher.subprocess.Popen") as mock_popen:
        response = open_application("   ")

    assert response == "Please specify an application name."
    mock_popen.assert_not_called()


def test_application_not_found():
    with patch(
        "shiva.skills.app_launcher.subprocess.Popen",
        side_effect=FileNotFoundError
    ):
        response = open_application("notepad")

    assert response == "I couldn't find Notepad on this computer."


def test_application_os_error():
    with patch(
        "shiva.skills.app_launcher.subprocess.Popen",
        side_effect=OSError
    ):
        response = open_application("notepad")

    assert response == "I couldn't open Notepad."


def test_invalid_input_type():
    with pytest.raises(TypeError):
        open_application(123)
