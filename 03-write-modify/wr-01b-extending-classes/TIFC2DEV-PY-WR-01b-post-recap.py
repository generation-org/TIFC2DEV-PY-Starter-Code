# TIFC2DEV-PY-WR-01b-post-recap.py
# Opening recap: the Post class learners built in WR-01a.

class Post:
    def __init__(self, author, content):
        self.author = author
        self.content = content
        self.likes = 0

    def add_like(self):
        self.likes += 1


p1 = Post("alex", "Hello world")
p1.add_like()
print(p1.author, p1.likes)
