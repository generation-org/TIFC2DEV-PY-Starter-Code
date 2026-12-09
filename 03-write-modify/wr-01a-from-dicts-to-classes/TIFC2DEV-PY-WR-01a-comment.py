class Comment:
    def __init__(self, author, text, post_id):
        self.author = author
        self.text = text
        self.post_id = post_id
        self.likes = 0
        self.is_pinned = False

    def like(self):
        self.likes = self.likes + 1

    def pin(self):
        self.is_pinned = True

    def unpin(self):
        self.is_pinned = False

    def preview(self):
        return self.text[:80]

    def label(self):
        return self.author + " on post " + self.post_id
