"""
setup_env.py — PY-BC-02 environment setup
Run from inside the flask-app folder: python setup_env.py

What this script does:
  1. Creates a virtual environment called `venv` inside flask-app/ (if it does not exist).
  2. Installs Flask from requirements.txt into that venv.
  3. Verifies the Flask import.
  4. Prints the activation command and run commands for each demo file.

After running this script, follow the printed instructions to activate the venv
and start Flask. VS Code will detect the venv automatically when you select the
interpreter (Ctrl+Shift+P → Python: Select Interpreter → ./flask-app/venv).
"""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent   # always flask-app/, regardless of where script is invoked
VENV = HERE / "venv"
REQUIREMENTS = HERE / "TIFC2DEV-PY-BC-03a_requirements.txt"

# ── Step 1: Create the virtual environment ────────────────────────────────────

if VENV.exists():
    print(f"Virtual environment already exists at: {VENV}")
else:
    print("Creating virtual environment...")
    subprocess.run([sys.executable, "-m", "venv", str(VENV)], check=True)
    print(f"Virtual environment created at: {VENV}")

# ── Step 2: Locate pip and python inside the venv ────────────────────────────

if sys.platform == "win32":
    pip_path = VENV / "Scripts" / "pip.exe"
    python_path = VENV / "Scripts" / "python.exe"
    activate_cmd = r"flask-app\venv\Scripts\activate"
else:
    pip_path = VENV / "bin" / "pip"
    python_path = VENV / "bin" / "python"
    activate_cmd = "source flask-app/venv/bin/activate"

# ── Step 3: Install Flask ─────────────────────────────────────────────────────

print("\nInstalling packages...")
subprocess.run([str(pip_path), "install", "-r", str(REQUIREMENTS)], check=True)
print("Packages installed.")

# ── Step 4: Verify Flask import ──────────────────────────────────────────────

result = subprocess.run(
    [str(python_path), "-c", "from flask import Flask; print('Flask OK')"],
    capture_output=True,
    text=True,
)
if result.returncode == 0:
    print(result.stdout.strip())
else:
    print("Flask import check failed:")
    print(result.stderr)
    sys.exit(1)

# ── Step 5: Print run instructions ───────────────────────────────────────────

print(f"""
─────────────────────────────────────────────────────────
Setup complete. To run the session demos:

1. Open a terminal in the folder that contains flask-app and activate the venv:
   {activate_cmd}

2. Change into the flask-app folder:
   cd flask-app

3. Run the starter app (Content: Set Up — code-along):
   python TIFC2DEV-PY-BC-03a_first_app.py
   → Open http://localhost:5000/hello in the browser.

4. Run the posts routes demo (Content: Posts — code-along):
   python TIFC2DEV-PY-BC-03a_posts_routes.py
   → Test: /posts  |  /posts/1  |  /posts/999

5. Give learners the drill starter (Practice: Users):
   python TIFC2DEV-PY-BC-03a_users_drill.py
   → Learners add /users and /users/<id> routes themselves.

To stop Flask at any time: press Ctrl+C in the terminal.

VS Code tip: Ctrl+Shift+P → Python: Select Interpreter → ./flask-app/venv
─────────────────────────────────────────────────────────
""")
