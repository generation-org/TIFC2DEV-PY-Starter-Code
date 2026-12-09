"""
TIFC2DEV-PY-BC-06a
SQLAlchemy ORM: Models and Relationships

Learner starter file.

The Flask, SQLAlchemy, and Flask-Migrate setup is provided.
Your task is to define the models and their relationship.

Run this file first to confirm the setup loads.
Use Flask-Migrate later to create and apply the database migration.
"""

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate


# ---------------------------------------------------------
# Flask + database setup — PROVIDED
# ---------------------------------------------------------
# This setup is already done for you so you can focus on
# the SQLAlchemy models rather than repeating application setup.

app = Flask(__name__)

# SQLite stores the database in this project.
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///social_media.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)
migrate = Migrate(app, db)


# ---------------------------------------------------------
# Post model — YOU BUILD THIS
# ---------------------------------------------------------
# A SQLAlchemy model is a Python class that represents
# a database table.
#
# TODO:
# - Define a Post model.
# - Add an id primary key.
# - Add an author column.
# - Add a content column.
# - Add a likes column with a default of 0.
#
# Think back to the SQL CREATE TABLE structure:
# each db.Column represents a database column.


# ---------------------------------------------------------
# Comment model — YOU BUILD THIS
# ---------------------------------------------------------
# TODO:
# - Define a Comment model.
# - Add an id primary key.
# - Add a content column.
# - Add a post_id foreign key that references Post.id.
#
# The ForeignKey belongs on Comment because Comment is the
# "many" side: one Post can have many Comments.


# ---------------------------------------------------------
# Relationship — YOU BUILD THIS
# ---------------------------------------------------------
# TODO:
# Add relationship() on both models.
#
# Post.comments should let Python navigate from a Post
# to that post's comments.
#
# Comment.post should let Python navigate from a Comment
# back to its Post.
#
# back_populates connects these two relationship attributes.
#
# Remember:
# ForeignKey      = stores the database connection
# relationship()  = provides Python-side navigation
# back_populates  = connects the two relationship attributes


if __name__ == "__main__":
    with app.app_context():
        print("SQLAlchemy models loaded successfully.")
