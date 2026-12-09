class Notification:
    def __init__(self, user_id, message, kind, created_at):
        self.user_id = user_id
        self.message = message
        self.kind = kind
        self.created_at = created_at
        self.is_read = False
        self.tags = []

    def mark_read(self):
        self.is_read = True

    def add_tag(self, tag):
        if tag not in self.tags:
            self.tags.append(tag)

    def has_tag(self, tag):
        return tag in self.tags

    def is_urgent(self):
        return self.kind == "alert"

    def get_display(self):
        if self.is_read:
            prefix = "[READ]"
        else:
            prefix = "[UNREAD]"
        return prefix + " " + self.message

    def first_tag(self):
        return self.tags[0]
