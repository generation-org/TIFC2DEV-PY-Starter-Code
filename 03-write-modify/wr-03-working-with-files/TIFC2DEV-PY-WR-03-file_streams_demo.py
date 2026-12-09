# =============================================================================
# TIFC2DEV-PY-WR-03-file_streams_demo.py
# Instructor demo: text files, modes, reading line by line, and file paths.
#
# Set RUN_DEMO to the demo you want, save, then run the file.
# Keep VS Code Explorer open so learners can watch announcements.txt change.
# =============================================================================
from pathlib import Path

RUN_DEMO = 1


# DEMO 1: Write a file with 'with' and 'w'
# After running, refresh Explorer: announcements.txt appears in this folder.
if RUN_DEMO == 1:
    with open("announcements.txt", "w", encoding="utf-8") as file:
        file.write("¡Hola José! 👋 Welcome to the group.\n")
    print("announcements.txt written. Refresh Explorer.")


# DEMO 2: 'w' empties the file the moment it opens
# Ask learners to predict what the file will contain before you run it.
if RUN_DEMO == 2:
    with open("announcements.txt", "w", encoding="utf-8") as file:
        file.write("Maintenance starts at 18:00.\n")

    with open("announcements.txt", "r", encoding="utf-8") as file:
        print(file.read())


# DEMO 3: 'a' adds to the end and keeps what is already there
if RUN_DEMO == 3:
    with open("announcements.txt", "a", encoding="utf-8") as file:
        file.write("Reply STOP to mute these alerts.\n")

    with open("announcements.txt", "r", encoding="utf-8") as file:
        print(file.read())


# DEMO 4: Reading line by line (and the double-spacing surprise)
if RUN_DEMO == 4:
    with open("announcements.txt", "r", encoding="utf-8") as file:
        for line in file:
            print(line)

    print("--- with strip() ---")
    with open("announcements.txt", "r", encoding="utf-8") as file:
        for line in file:
            print(line.strip())


# DEMO 5: Build the path from the script's own folder
# Works even when the terminal is running from a different folder.
if RUN_DEMO == 5:
    BASE_DIR = Path(__file__).parent
    file_path = BASE_DIR / "announcements.txt"

    with open(file_path, "r", encoding="utf-8") as file:
        print(file.read())
