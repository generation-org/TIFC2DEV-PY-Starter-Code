# demo_a_first_app.py
# PY-BC-02 | Content: Set Up and Run a Flask Application
#
# Instructor builds this live, line by line.
# Walk through each line before running:
#   1. from flask import Flask          — import the library
#   2. app = Flask(__name__)            — create this program's Flask app
#   3. @app.route('/hello')             — label: this function handles /hello
#   4. def hello():                     — the handler function
#   5. return {"message": "Hello"}      — returning a dict sends JSON
#   6. app.run(debug=True)              — start the server; auto-reloads on save
#
# After running: open http://localhost:5000/hello in the browser.
# The terminal will show "Running on http://127.0.0.1:5000" — the server is
# waiting normally, not frozen.

from flask import Flask

app = Flask(__name__)


@app.route('/hello')
def hello():
    return {"message": "Hello"}


app.run(debug=True)
