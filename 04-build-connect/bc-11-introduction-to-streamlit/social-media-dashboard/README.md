# TIFC2DEV-PY-BC-11 Streamlit Starter

This starter project supports the **Introduction to Streamlit** asynchronous session and matches the environment used by the SAC client application.

## Required environment

- Python 3.12
- Streamlit 1.39.0

Check your Python version before installing the project:

```bash
python --version
```

The result should begin with `Python 3.12`.

## Project files

- `streamlit_app.py`: Starts the application and displays the interface.
- `analytics.py`: Loads post data and contains a function for calculating metrics.
- `data/posts.json`: Stores sample social media records.
- `requirements.txt`: Pins the required Streamlit version.

## Run the application

1. Extract the ZIP file.
2. Open the extracted `social-media-dashboard` folder in VS Code.
3. Open a terminal from that project folder.
4. Install the required package:

```bash
python -m pip install -r requirements.txt
```

5. Start the application:

```bash
python -m streamlit run streamlit_app.py
```

The application should open in a browser. If it does not open automatically, use the local address displayed in the terminal.

> Run the commands from the project folder. Relative paths such as `data/posts.json` are resolved from the current working directory. Running the application from another folder can cause a `FileNotFoundError`.

## Learning workflow

Use the same `streamlit_app.py` file throughout the session:

- Run and inspect the application during the concept introduction.
- Experiment with Streamlit display commands.
- Continue in the same file during the guided practice.
- In the guided practice, load the starter records with:

```python
from analytics import load_posts

posts = load_posts()
```

- Trace the data flow: `streamlit_app.py` calls `load_posts()`, `analytics.py` reads `data/posts.json`, and the returned list is used by the dashboard.
- Extend the dashboard with a form and Session State during the independent practice.

The starter project reads `data/posts.json` but does not write changes back to it. A new post must be written to a file or database if it needs to survive an application restart.
