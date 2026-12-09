class User:
    def __init__(self, username, bio):
        self.username = username
        self.bio = bio
        self.follower_count = 0
        self.posts = []

    def follow(self):
        self.follower_count = self.follower_count + 1

    def add_post(self, content):
        self.posts.append(content)

    def latest_post(self):
        return self.posts[-1]

    def post_count(self):
        return len(self.posts)

    def display_name(self):
        return "@" + self.username
