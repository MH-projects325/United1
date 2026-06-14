import webbrowser
import os
from datetime import datetime
from urllib.parse import quote


def run_command(command):

    command = command.lower()

    # TIME
    if "time" in command:
        return f"The time is {datetime.now().strftime('%H:%M')}"

    # YOUTUBE SEARCH
    if "play" in command:
        search = quote(command.replace("play", "").strip())
        webbrowser.open(f"https://www.youtube.com/results?search_query={search}")
        return "Searching YouTube."

    # OPEN YOUTUBE
    if "open youtube" in command:
        webbrowser.open("https://youtube.com")
        return "Opening YouTube."

    # OPEN GOOGLE
    if "search for" in command:
        search = quote(command.replace("search for", "").strip())
        webbrowser.open(f"https://google.com/search?q={search}")
        return "Searching Google."

    # SPOTIFY
    if "spotify" in command:
        os.system("start spotify")
        return "Opening Spotify."

    return None