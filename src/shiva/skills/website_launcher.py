
"""
SHIVA - Website Launcher

Description: Opens approved websites in the default browser.
"""

import webbrowser


# Approved websites and their aliases.
WEBSITES = {
    "google": ("Google", "https://www.google.com"),
    "google.com": ("Google", "https://www.google.com"),

    "youtube": ("YouTube", "https://www.youtube.com"),
    "you tube": ("YouTube", "https://www.youtube.com"),
    "youtube.com": ("YouTube", "https://www.youtube.com"),

    "github": ("GitHub", "https://github.com"),
    "github.com": ("GitHub", "https://github.com"),

    "chatgpt": ("ChatGPT", "https://chatgpt.com"),
    "chat gpt": ("ChatGPT", "https://chatgpt.com"),

    "wikipedia": ("Wikipedia", "https://www.wikipedia.org"),
    "wikipedia.org": ("Wikipedia", "https://www.wikipedia.org"),
}


def open_website(website_name: str) -> str:
    """Open an approved website in the default browser."""

    if not isinstance(website_name, str):
        raise TypeError("Website name must be a string.")

    website_name = " ".join(website_name.strip().lower().split())
    website_name = website_name.rstrip("?!.,").strip()

    # Accept common command prefixes.
    prefixes = ("open", "launch", "start", "go to", "visit")

    for prefix in prefixes:
        if website_name == prefix:
            website_name = ""
            break

        if website_name.startswith(prefix + " "):
            website_name = website_name[len(prefix):].strip()
            break

    if not website_name:
        return "Please specify a website name."

    website = WEBSITES.get(website_name)

    if website is None:
        return "Sorry, this website is not in my approved website list."

    display_name, url = website

    try:
        opened = webbrowser.open(url, new=2)

    except (webbrowser.Error, OSError):
        return f"I couldn't open {display_name} in your browser."

    if not opened:
        return f"I couldn't open {display_name} in your browser."

    return f"Opening {display_name}."


if __name__ == "__main__":
    print("SHIVA WEBSITE LAUNCHER TEST")
    print(open_website("google"))