# TIFC2DEV-PY-BC-03B_app_blueprint.py
# Blueprints: refactored app entry point
#
# This file is one half of the pre-split starter project.
# Share it in the chat alongside posts.py as the fallback if a learner's
# Blueprint refactor breaks their server. Both files must sit in the same folder.
#
# What changed from TIFC2DEV-PY-BC-03B_app.py:
#   - The posts list and all /posts routes moved to posts.py
#   - posts_bp is imported from posts.py
#   - app.register_blueprint(posts_bp) wires all the routes in
#
# Run this file to start the server (not posts.py):
#   python TIFC2DEV-PY-BC-03B_app_blueprint.py

from flask import Flask

from posts import posts_bp

app = Flask(__name__)
app.register_blueprint(posts_bp)

app.run(debug=True)
