from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///social_media.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    author = db.Column(db.String(80), nullable=False)
    content = db.Column(db.Text, nullable=False)
    likes = db.Column(db.Integer, default=0)

    comments = db.relationship("Comment", back_populates="post")


class Comment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.Text, nullable=False)
    post_id = db.Column(db.Integer, db.ForeignKey("post.id"), nullable=False)

    post = db.relationship("Post", back_populates="comments")


posts = [
    ("priya", "Just joined!", 5),
    ("priya", "Learning SQL today.", 12),
    ("alex", "Hello everyone!", 3),
    ("sam", "Working on my first app.", 7),
]


with app.app_context():
    # Reset existing seed data so the demo starts from a known state.
    # The database schema itself is created by the migration from 06a.
    db.session.query(Comment).delete()
    db.session.query(Post).delete()

    for author, content, likes in posts:
        db.session.add(
            Post(author=author, content=content, likes=likes)
        )

    db.session.commit()

    print("Seeded posts:")
    for post in Post.query.order_by(Post.id).all():
        print(
            f"{post.id}: {post.author} | "
            f"{post.content} | likes={post.likes}"
        )

print("\nsocial_media.db is ready for the 06b demo.")
