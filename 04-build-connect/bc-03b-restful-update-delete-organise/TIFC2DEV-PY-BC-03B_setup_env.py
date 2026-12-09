"""
TIFC2DEV-PY-BC-03B_setup_env.py: environment setup for the flask-app folder
Run from inside the flask-app folder: python TIFC2DEV-PY-BC-03B_setup_env.py

What this script does:
  1. Creates a virtual environment called `venv` inside flask-app/ (if it does not exist).
  2. Installs Flask from TIFC2DEV-PY-BC-03B_requirements.txt into that venv.
  3. Verifies the Flask import.
  4. Prints the activation command and run commands for each demo file.

Learners who already set up a venv with Flask in Read and Create can activate
that one instead and confirm Flask is available before starting.

After running this script, follow the printed instructions to activate the venv
and start Flask. VS Code will detect the venv automatically when you select the
interpreter (Ctrl+Shift+P → Python: Select Interpreter → ./flask-app/venv).
"""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent   # always flask-app/, regardless of where script is invoked
VENV = HERE / "venv"
REQUIREMENTS = HERE / "TIFC2DEV-PY-BC-03B_requirements.txt"

# ── Step 1: Create the virtual environment ────────────────────────────────────

if VENV.exists():
    print(f"Virtual environment already exists at: {VENV}")
else:
    print("Creating virtual environment...")
    subprocess.run([sys.executable, "-m", "venv", str(VENV)], check=True)
    print(f"Virtual environment created at: {VENV}")

# ── Step 2: Locate pip and python inside the venv ─────────────────────────────

if sys.platform == "win32":
    pip_path    = VENV / "Scripts" / "pip.exe"
    python_path = VENV / "Scripts" / "python.exe"
    activate_cmd = r"flask-app\venv\Scripts\activate"
else:
    pip_path    = VENV / "bin" / "pip"
    python_path = VENV / "bin" / "python"
    activate_cmd = "source flask-app/venv/bin/activate"

# ── Step 3: Install Flask ─────────────────────────────────────────────────────

print("\nInstalling packages...")
subprocess.run([str(pip_path), "install", "-r", str(REQUIREMENTS)], check=True)
print("Packages installed.")

# ── Step 4: Verify Flask import ───────────────────────────────────────────────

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

# ── Step 5: Print run instructions ────────────────────────────────────────────

print(f"""
─────────────────────────────────────────────────────────────────
Setup complete. To run the session demos:

1. Open a terminal in the folder that contains flask-app and activate the venv:
   {activate_cmd}

2. Change into the flask-app folder:
   cd flask-app

3. Starting point: Read and Create end state (catch-up if you fell behind):
   python TIFC2DEV-PY-BC-03B_app.py

4. Trap demonstration: shows broken PUT patterns:
   python TIFC2DEV-PY-BC-03B_naive_put.py

5. Code-along reference: full CRUD with safe PUT and DELETE:
   python TIFC2DEV-PY-BC-03B_put_delete.py

6. Blueprint fallback (only if your own Blueprint split breaks):
   cd blueprint-fallback
   python TIFC2DEV-PY-BC-03B_app_blueprint.py

To stop Flask at any time: press Ctrl+C in the terminal.

VS Code tip: Ctrl+Shift+P → Python: Select Interpreter → ./flask-app/venv
─────────────────────────────────────────────────────────────────
""")
