
"""
SHIVA - Music Launcher

Description: Opens approved songs on YouTube.
"""

import webbrowser


SONGS = {
    "gehra hua": (
        "Gehra Hua",
        "https://www.youtube.com/watch?v=GX9x62kFsVU",
    ),
    "gehra hua song": (
        "Gehra Hua",
        "https://www.youtube.com/watch?v=GX9x62kFsVU",
    ),
    "romantic song": (
        "Gehra Hua",
        "https://www.youtube.com/watch?v=GX9x62kFsVU",
    ),
    "a romantic song": (
        "Gehra Hua",
        "https://www.youtube.com/watch?v=GX9x62kFsVU",
    ),
}



def play_song(song_request: str) -> str:
    """Open an approved song on YouTube."""

    if not isinstance(song_request, str):
        raise TypeError("Song request must be a string.")

    song_request = " ".join(song_request.strip().lower().split())
    song_request = song_request.rstrip("?!.,").strip()

    # Handle incomplete commands.
    if song_request in ("play", "listen to"):
        return "Please specify a song."

    # Remove command prefixes.
    for prefix in ("listen to ", "play "):
        if song_request.startswith(prefix):
            song_request = song_request[len(prefix):].strip()
            break

    if not song_request:
        return "Please specify a song."

    song = SONGS.get(song_request)

    if song is None:
        return "Sorry, this song is not in my approved music list."

    display_name, url = song

    try:
        opened = webbrowser.open(url, new=2)

    except (webbrowser.Error, OSError):
        return f"I couldn't play {display_name}."

    if not opened:
        return f"I couldn't play {display_name}."

    return f"Opening {display_name} on YouTube."



if __name__ == "__main__":
    print("SHIVA MUSIC LAUNCHER TEST")
    print(play_song("play a romantic song"))
