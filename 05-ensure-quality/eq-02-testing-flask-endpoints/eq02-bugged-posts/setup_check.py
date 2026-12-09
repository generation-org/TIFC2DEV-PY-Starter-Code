# setup_check.py
# PY-EQ-02 | Pre-session environment check
#
# Run this script once before the session to confirm your environment is ready.
#
#   python setup_check.py
#
# Expected output:
#   OK   packages installed
#   OK   3 starter tests passed
#   Ready for EQ-02.
#
# If anything fails, follow the instructions printed below the FAIL line.

import sys
import subprocess


REQUIRED = [
    ("flask",               "Flask"),
    ("flask_sqlalchemy",    "Flask-SQLAlchemy"),
    ("flask_jwt_extended",  "Flask-JWT-Extended"),
    ("werkzeug",            "Werkzeug"),
    ("pytest",              "pytest"),
]


def check_packages():
    missing = []
    for import_name, display_name in REQUIRED:
        try:
            __import__(import_name)
        except ImportError:
            missing.append(display_name)
    return missing


def main():
    print("\nEQ-02 Pre-Session Environment Check")
    print("=" * 42)

    missing = check_packages()
    if missing:
        print(f"FAIL packages missing: {', '.join(missing)}")
        print("     Fix: pip install -r requirements.txt")
        sys.exit(1)
    print("OK   packages installed")

    print("     running starter tests...")
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "tests/test_posts_starter.py", "-v", "--tb=short"],
        capture_output=True,
        text=True,
    )
    print(result.stdout)
    if result.stderr:
        print(result.stderr)

    if result.returncode == 0:
        print("OK   3 starter tests passed")
        print("\nReady for EQ-02.")
    else:
        print("FAIL one or more starter tests did not pass.")
        print("     Check the output above and confirm app.py is in this folder.")
        sys.exit(1)


if __name__ == "__main__":
    main()
