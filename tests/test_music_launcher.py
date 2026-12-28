
import webbrowser
from unittest.mock import patch

import pytest

from shiva.skills.music_launcher import play_song


SONG_URL = "https://www.youtube.com/watch?v=GX9x62kFsVU"


@pytest.mark.parametrize(
    "command",
    [
        "gehra hua",
        "play gehra hua",
        "play gehra hua song",
        "play romantic song",
        "play a romantic song",
        "listen to gehra hua",
        "PLAY A ROMANTIC SONG?",
    ],
)
def test_play_gehra_hua(command):
    with patch(
        "shiva.skills.music_launcher.webbrowser.open",
        return_value=True,
    ) as mock_open:
        response = play_song(command)

    mock_open.assert_called_once_with(SONG_URL, new=2)
    assert response == "Opening Gehra Hua on YouTube."


def test_unknown_song():
    with patch("shiva.skills.music_launcher.webbrowser.open") as mock_open:
        response = play_song("unknown song")

    assert response == "Sorry, this song is not in my approved music list."
    mock_open.assert_not_called()


@pytest.mark.parametrize(
    "command",
    ["", "   ", "play", "listen to"],
)
def test_empty_song_request(command):
    with patch("shiva.skills.music_launcher.webbrowser.open") as mock_open:
        response = play_song(command)

    assert response == "Please specify a song."
    mock_open.assert_not_called()


def test_browser_failure():
    with patch(
        "shiva.skills.music_launcher.webbrowser.open",
        return_value=False,
    ):
        response = play_song("gehra hua")

    assert response == "I couldn't play Gehra Hua."


def test_invalid_input_type():
    with pytest.raises(TypeError):
        play_song(123)
