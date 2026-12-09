# =============================================================================
# TIFC2DEV-PY-WR-03-pair_practice_starter.py
# Practice: Phase 1 (on your own), Phase 2 (in pairs), Phase 3 (on your own).
# posts.csv must be in the same folder as this file.
#
# Set PHASE to the phase you are working on, save, then run the file.
# =============================================================================
import csv
import json

PHASE = 1


class Message:
    def __init__(self, sender, body):
        self.sender = sender
        self.body = body


# ── PHASE 1: Plain text file (on your own, 8 minutes) ───────────────────────
# 1. Complete save_senders(): write each sender's name to senders.txt,
#    one name per line. Start with mode "w".
# 2. Complete load_senders(): read senders.txt and return a list of names.
# 3. Run the file twice. Note how many senders print each time.
# 4. Predict, then test: switch "w" to "a" and run twice more.

sample_messages = [
    Message("Ama", "Are we still meeting at 6?"),
    Message("Kojo", "Running 10 minutes late"),
    Message("Sara", "Saving you both a seat"),
]


def save_senders(messages):
    # Your code here: open senders.txt and write one sender per line
    pass


def load_senders():
    senders = []
    # Your code here: open senders.txt, read each line, strip it, add it to senders
    return senders


if PHASE == 1:
    save_senders(sample_messages)
    senders = load_senders()
    print(f"{len(senders)} senders in the file: {senders}")


# ── PHASE 2: Save and load messages with JSON (in pairs, 15 minutes) ────────
# 1. Complete save_messages(): copy each Message into a dict, then save the
#    list to messages.json with json.dump().
# 2. Complete load_messages(): load messages.json and rebuild Message objects.
#    If the file does not exist yet, return an empty list instead of crashing.
# 3. Run the file three times and fill in the run table in the handout.

def save_messages(messages):
    # Your code here
    pass


def load_messages():
    inbox = []
    # Your code here
    return inbox


if PHASE == 2:
    inbox = load_messages()
    print(f"Loaded {len(inbox)} saved messages")

    inbox.append(Message("Ama", f"Message number {len(inbox) + 1}"))
    save_messages(inbox)

    for message in inbox:
        print(f"  {message.sender}: {message.body}")


# ── PHASE 3: CSV (on your own, 7 minutes) ───────────────────────────────────
# Complete save_low_engagement(): read posts.csv and write every post with
# fewer than 5 likes to low_engagement.csv, keeping the same three columns.
# Return how many posts you wrote.

def save_low_engagement():
    low = []
    # Your code here: read posts.csv with csv.DictReader

    # Your code here: write low_engagement.csv with csv.DictWriter

    return len(low)


if PHASE == 3:
    count = save_low_engagement()
    print(f"Wrote {count} posts to low_engagement.csv")
