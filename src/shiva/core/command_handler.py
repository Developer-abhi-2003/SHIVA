
"""
SHIVA - Command Handler
Handles commands through a structured command registry.
"""

from datetime import datetime
from dataclasses import dataclass
from collections.abc import Callable
from shiva.skills.app_launcher import APPLICATIONS, open_application
from shiva.skills.website_launcher import WEBSITES, open_website
from shiva.skills.music_launcher import SONGS, play_song

# Define the structure of a command
@dataclass(frozen=True)
class Command:
    handler: Callable[[], str]
    description: str
    aliases: tuple[str, ...] = ()


# Greeting handler
def handle_greeting() -> str:
    return "Hello! How can I help you?"


# Conversation handlers
def handle_how_are_you() -> str:
    return "I am doing great! Thanks for asking."


def handle_identity() -> str:
    return "I am SHIVA, your personal virtual assistant."


def handle_thank_you() -> str:
    return "You're welcome! Always happy to help."


# Time handler
def handle_time() -> str:
    current_time = datetime.now().strftime("%I:%M:%S %p")
    return f"The current time is {current_time}."


# Date handler
def handle_date() -> str:
    current_date = datetime.now().strftime("%d %B %Y")
    return f"Today's date is {current_date}."


# Help handler
def handle_help() -> str:
    lines = ["Available commands:"]

    for name, command in COMMAND_REGISTRY.items():
        aliases = ""

        if command.aliases:
            aliases = f" ({', '.join(command.aliases)})"

        lines.append(
            f"  {name}{aliases} - {command.description}"
        )

    lines.append("  exit, quit, bye - Close SHIVA")

    lines.append(
        "  open <application> - Open an approved Windows application"
    )
    lines.append(
        "  Approved applications: notepad, calculator, paint"
    )
    lines.append("  open <website> - Open an approved website")
    lines.append("  go to <website> - Navigate to an approved website")
    lines.append("  visit <website> - Open an approved website")
    lines.append(
        "  Approved websites: google, youtube, github, chatgpt, wikipedia"
    )

    lines.append("  play <song> - Play an approved song on YouTube")
    lines.append("  play a romantic song - Play Gehra Hua")
    lines.append("  Approved songs: Gehra Hua")
    return "\n".join(lines)


# Central command registry
COMMAND_REGISTRY: dict[str, Command] = {

    "hello": Command(
        handler=handle_greeting,
        description="Greet SHIVA",
        aliases=("hi", "hey", "hii", "hiii")
    ),

    "how are you": Command(
        handler=handle_how_are_you,
        description="Ask SHIVA how it is doing",
        aliases=("how are you doing",)
    ),

    "who are you": Command(
        handler=handle_identity,
        description="Know about SHIVA",
        aliases=("what is your name",)
    ),

    "thank you": Command(
        handler=handle_thank_you,
        description="Thank SHIVA",
        aliases=("thanks", "thankyou")
    ),

    "time": Command(
    handler=handle_time,
    description="Check current time",
    aliases=("what time is it", "tell me the time")
),

    "date": Command(
        handler=handle_date,
        description="Check today's date"
    ),

    "help": Command(
        handler=handle_help,
        description="Display available commands"
    )
}


# Build command lookup dictionary
def build_command_lookup() -> dict[str, Callable[[], str]]:

    lookup = {}

    for name, command in COMMAND_REGISTRY.items():

        lookup[name] = command.handler

        for alias in command.aliases:
            lookup[alias] = command.handler

    return lookup


# Create the lookup dictionary
COMMAND_LOOKUP = build_command_lookup()


# Process user commands



def process_command(command: str) -> str:
    """Normalize and process user commands."""

    command = " ".join(command.strip().lower().split())
    command = command.rstrip("?!.,")

    # Handle incomplete music commands.
    if command in ("play", "listen to"):
        return play_song(command)

    # Handle direct approved song names.
    if command in SONGS:
        return play_song(command)

    # Handle approved songs with command prefixes.
    song_request = ""

    if command.startswith("play "):
        song_request = command[len("play "):].strip()

    elif command.startswith("listen to "):
        song_request = command[len("listen to "):].strip()

    if song_request in SONGS:
        return play_song(command)

    # Handle incomplete application commands.
    if command in ("open", "launch", "start"):
        return "Please specify an application name."

    # Handle incomplete website commands.
    if command in ("go to", "visit"):
        return open_website(command)

    # Handle direct website names.
    if command in WEBSITES:
        return open_website(command)

    # Handle website navigation prefixes.
    if command.startswith(("go to ", "visit ")):
        return open_website(command)

    # Handle open, launch and start commands.
    if command.startswith(("open ", "launch ", "start ")):
        target = command.split(maxsplit=1)[1]

        if target in WEBSITES:
            return open_website(command)

        return open_application(command)

    # Handle direct application names.
    if command in APPLICATIONS:
        return open_application(command)

    # Handle existing registered commands.
    handler = COMMAND_LOOKUP.get(command)

    if handler is not None:
        return handler()

    return "Sorry, I don't understand that command yet."
