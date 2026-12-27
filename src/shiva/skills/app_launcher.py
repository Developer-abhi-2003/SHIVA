
"""
SHIVA - Windows Application Launcher

Description: Opens approved Windows applications.
"""

import subprocess


# Only applications listed here can be launched.
APPLICATIONS = {
    "notepad": ("Notepad", "notepad.exe"),
"note pad": ("Notepad", "notepad.exe"),
    "text editor": ("Notepad", "notepad.exe"),
    "calculator": ("Calculator", "calc.exe"),
    "calc": ("Calculator", "calc.exe"),
    "paint": ("Paint", "mspaint.exe"),
    "mspaint": ("Paint", "mspaint.exe"),
}


def open_application(app_name: str) -> str:
    """Open an approved Windows application."""

    if not isinstance(app_name, str):
        raise TypeError("Application name must be a string.")

    app_name = " ".join(app_name.strip().lower().split())

    # Accept common command prefixes.
    for prefix in ("open ", "launch ", "start "):
        if app_name.startswith(prefix):
            app_name = app_name[len(prefix):]
            break

    if not app_name:
        return "Please specify an application name."

    application = APPLICATIONS.get(app_name)

    if application is None:
        return (
            "Sorry, this application is not "
            "in my approved application list."
        )

    display_name, executable = application

    try:
        subprocess.Popen([executable], shell=False)

    except FileNotFoundError:
        return f"I couldn't find {display_name} on this computer."

    except OSError:
        return f"I couldn't open {display_name}."

    return f"Opening {display_name}."


if __name__ == "__main__":
    print("SHIVA APPLICATION LAUNCHER TEST")
    print(open_application("notepad"))
