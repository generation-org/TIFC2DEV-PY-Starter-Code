# Shipping What You Build
 
A small social feed API, built with Flask, used to practise deploying a Python app to a public hosting platform.
 
## What this project covers
 
- Running a Flask app locally
- Listing dependencies in `requirements.txt`
- Keeping configuration in environment variables
- Deploying to Render with Gunicorn
- Checking a deployed app through its routes
- Reading deployment logs to fix common problems
 
## Project structure
 
```
DL-03-Shipping/
├── app.py
├── requirements.txt
├── .python-version
├── .env.example
├── .gitignore
└── README.md
```
 
`.env` and `.venv/` stay on your computer. `.gitignore` keeps them out of Git.
 
## Run it locally
 
1. Create a virtual environment: `python -m venv .venv`
2. Activate it:
   - Windows PowerShell: `.venv\Scripts\Activate.ps1`
   - Windows Command Prompt: `.venv\Scripts\activate`
   - macOS/Linux: `source .venv/bin/activate`
3. Install the dependencies: `pip install -r requirements.txt`
4. Copy `.env.example` to a new file called `.env` and set your own value for `JWT_SECRET_KEY`.
5. Start the app with `python app.py`, then open http://127.0.0.1:5000
 
## Routes
 
| Route | Purpose |
|---|---|
| `/` | Confirms the app is running |
| `/health` | Health check |
| `/posts` | Returns sample social feed posts |
| `/config-check` | Confirms `JWT_SECRET_KEY` is set |
 
## Deploy to Render
 
| Setting | Value |
|---|---|
| Build command | `pip install -r requirements.txt` |
| Start command | `gunicorn app:app` |
| Environment variable | `JWT_SECRET_KEY`, set in Render and never committed |
 
When the deploy is live, open `/`, `/health`, `/posts` and `/config-check` on your public URL.
 
On the free plan the service sleeps after 15 minutes without traffic,
so the first request after that can take a while.
