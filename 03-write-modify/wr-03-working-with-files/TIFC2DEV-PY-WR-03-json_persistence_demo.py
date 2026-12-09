# =============================================================================
# TIFC2DEV-PY-WR-03-json_persistence_demo.py
# Instructor demo: saving objects to JSON, loading them back, and the first run.
#
# Set RUN_DEMO to the demo you want, save, then run the file.
# =============================================================================
import json

RUN_DEMO = 1


class Message:
    def __init__(self, sender, body):
        self.sender = sender
        self.body = body


messages = [
    Message("Ama", "Are we still meeting at 6?"),
    Message("Kojo", "Running 10 minutes late"),
]


# DEMO 1: Passing objects straight to json.dump()
# Ask learners to predict first. This crashes on purpose.
# Side effect: "w" has already emptied messages.json, so the file is left
# holding one character: [   (used again in the debrief).
if RUN_DEMO == 1:
    with open("messages.json", "w", encoding="utf-8") as file:
        json.dump(messages, file)


# DEMO 2: Save: copy each object's attributes into a dict first
if RUN_DEMO == 2:
    records = []
    for message in messages:
        records.append({"sender": message.sender, "body": message.body})

    with open("messages.json", "w", encoding="utf-8") as file:
        json.dump(records, file, indent=2)
    print("messages.json saved. Open it in Explorer.")


# DEMO 3: Load: read the dicts back and rebuild Message objects
if RUN_DEMO == 3:
    with open("messages.json", "r", encoding="utf-8") as file:
        records = json.load(file)

    inbox = []
    for item in records:
        inbox.append(Message(item["sender"], item["body"]))

    print(f"Loaded {len(inbox)} messages")
    for message in inbox:
        print(f"{message.sender}: {message.body}")


# DEMO 4: The first run: no file yet
# Delete messages.json in Explorer before running this demo.
if RUN_DEMO == 4:
    try:
        with open("messages.json", "r", encoding="utf-8") as file:
            records = json.load(file)
    except FileNotFoundError:
        records = []

    print(f"Loaded {len(records)} records")
