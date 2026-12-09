# drill-add-a-method-stubs.py
# PY-WR-01B | Segment 4 Drill — Add a Method
#
# Work through exercises 1–3 in order.
# Exercise 4 is a stretch — attempt it only if you finish Exercise 3.
# Stop wherever you are when time is called.


# ══════════════════════════════════════════════════════════════════════
# Exercise 1 — return a value
# ══════════════════════════════════════════════════════════════════════

class Message:
    def __init__(self, sender, body):
        self.sender = sender
        self.body = body

    # ── Add a method ──────────────────────────────────────────────────
    # Method name:         word_count
    # What should it do:   count how many words are in self.body
    # What goes in:        no parameters other than self
    # What comes out:      an integer — the number of words
    # What could go wrong: len(self.body) gives the character count,
    #                      not the word count — check what .split() returns


# ══════════════════════════════════════════════════════════════════════
# Exercise 2 — modify an attribute
# ══════════════════════════════════════════════════════════════════════

class Post:
    def __init__(self, author, content):
        self.author = author
        self.content = content
        self.likes = 0
        self.is_pinned = False

    # ── Add a method ──────────────────────────────────────────────────
    # Method name:         pin
    # What should it do:   mark this post as pinned
    # What goes in:        no parameters other than self
    # What comes out:      nothing — no return value needed
    # What could go wrong: writing is_pinned = True without self.
    #                      creates a local variable that disappears
    #                      when the method returns


# ══════════════════════════════════════════════════════════════════════
# Exercise 3 — return based on a condition
# ══════════════════════════════════════════════════════════════════════

class Post:
    def __init__(self, author, content):
        self.author = author
        self.content = content
        self.likes = 0

    # ── Add a method ──────────────────────────────────────────────────
    # Method name:         is_popular
    # What should it do:   report whether this post has more than 10 likes
    # What goes in:        no parameters other than self
    # What comes out:      True or False
    # What could go wrong: wrapping the comparison in an if/else when you
    #                      can return the result directly — check what
    #                      self.likes > 10 evaluates to on its own


# ══════════════════════════════════════════════════════════════════════
# Exercise 4 (stretch) — take another object as a parameter
# ══════════════════════════════════════════════════════════════════════

class Comment:
    def __init__(self, author, body):
        self.author = author
        self.body = body


class Post:
    def __init__(self, author, content):
        self.author = author
        self.content = content
        self.likes = 0
        self.comments = []

    # ── Add a method ──────────────────────────────────────────────────
    # Method name:         add_comment
    # What should it do:   add a Comment object to this post's comments list
    # What goes in:        a Comment object — call the parameter 'comment'
    # What comes out:      nothing — no return value needed
    # What could go wrong: accessing comment.author or comment.body inside
    #                      the method — add_comment only needs to append
    #                      the whole Comment, not inspect its contents
