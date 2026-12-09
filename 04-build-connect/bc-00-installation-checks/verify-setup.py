from importlib import import_module
from importlib.metadata import version
import re, shutil, subprocess, sys

ready = True

def fail(message):
    global ready
    ready = False
    print("FAIL:", message)

def command_version(label, command):
    path = shutil.which(command[0])
    if not path:
        fail(f"{label} not found")
        return ""
    try:
        value = subprocess.check_output(command, text=True, stderr=subprocess.STDOUT).strip().splitlines()[0]
        print(f"{label}: {value}")
        return value
    except Exception as error:
        fail(f"{label} check failed: {error}")
        return ""

print(f"Python: {sys.version.split()[0]}")
if sys.version_info[:2] != (3, 12): fail("Python 3.12 is required")
command_version("Git", ["git", "--version"])
command_version("VS Code", ["code", "--version"])
node_text = command_version("Node.js", ["node", "--version"])
command_version("npm", ["npm", "--version"])
command_version("sqlite3 CLI", ["sqlite3", "--version"])

match = re.search(r"v?(\d+)\.(\d+)\.(\d+)", node_text)
if not match:
    fail("Could not read the Node.js version")
elif tuple(map(int, match.groups())) < (20, 19, 0):
    fail("Node.js 20.19.0 or later is required")

try:
    sqlite3 = import_module("sqlite3")
    print(f"sqlite3 module: {sqlite3.sqlite_version}")
except Exception as error:
    fail(f"sqlite3 module unavailable: {error}")

modules = ["pytest", "requests", "flask", "flask_sqlalchemy", "flask_migrate", "flask_jwt_extended", "dotenv", "flask_cors", "streamlit", "gunicorn"]
for module in modules:
    try:
        import_module(module)
        print(f"{module}: OK")
    except Exception as error:
        fail(f"{module} unavailable: {error.__class__.__name__}")

try:
    streamlit_version = version("streamlit")
    print(f"Streamlit version: {streamlit_version}")
    if streamlit_version != "1.39.0": fail("Streamlit 1.39.0 is required")
except Exception as error:
    fail(f"Could not read Streamlit version: {error}")

for key in ["user.name", "user.email"]:
    try: value = subprocess.check_output(["git", "config", "--global", key], text=True).strip()
    except Exception: value = ""
    print(f"git {key}: {value or 'NOT SET'}")
    if not value: ready = False

print("READY FOR THE PROGRAMME" if ready else "SETUP NEEDS ATTENTION")
raise SystemExit(0 if ready else 1)
