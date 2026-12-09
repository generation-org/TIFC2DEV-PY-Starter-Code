#!/usr/bin/env bash
set -euo pipefail

echo "Checking pre-installed tools..."
command -v git >/dev/null || { echo "Git is required before this session."; exit 1; }
git --version
command -v python3 >/dev/null || { echo "Python 3.12 is required before this session."; exit 1; }
python3 -c 'import sys; assert sys.version_info[:2] == (3,12), "Python 3.12 is required"'

if ! command -v code >/dev/null; then
  echo "The VS Code 'code' command is not available."
  if [ "$(uname -s)" = "Darwin" ]; then
    echo "Open VS Code, open the Command Palette, run: Shell Command: Install 'code' command in PATH, then rerun this script."
  fi
  exit 1
fi
code --version | head -n 1

[ -n "$(git config --global user.name || true)" ] || echo "WARNING: set Git name with git config --global user.name 'Your Name'"
[ -n "$(git config --global user.email || true)" ] || echo "WARNING: set Git email with git config --global user.email 'you@example.com'"

if [ "$(uname -s)" = "Darwin" ]; then
  command -v brew >/dev/null || { echo "Install Homebrew first, then rerun."; exit 1; }
  brew install node@20 sqlite
  BREW_PREFIX="$(brew --prefix)"
  export PATH="$BREW_PREFIX/opt/node@20/bin:$PATH"
  PROFILE="$HOME/.zprofile"
  grep -Fq 'opt/node@20/bin' "$PROFILE" 2>/dev/null || echo "export PATH=\"$BREW_PREFIX/opt/node@20/bin:\$PATH\"" >> "$PROFILE"
elif command -v apt-get >/dev/null; then
  sudo apt-get update
  sudo apt-get install -y ca-certificates curl gnupg sqlite3 python3-venv
  sudo mkdir -p /etc/apt/keyrings
  curl -fsSL https://deb.nodesource.com/gpgkey/nodesource-repo.gpg.key | sudo gpg --dearmor --yes -o /etc/apt/keyrings/nodesource.gpg
  echo "deb [signed-by=/etc/apt/keyrings/nodesource.gpg] https://deb.nodesource.com/node_20.x nodistro main" | sudo tee /etc/apt/sources.list.d/nodesource.list >/dev/null
  sudo apt-get update
  sudo apt-get install -y nodejs
else
  echo "Unsupported package manager. Install Node.js 20.19 or later and sqlite3, then rerun."
  exit 1
fi

code --install-extension ms-python.python --force
code --install-extension postman.postman-for-vscode --force
python3 -m venv programme-env
./programme-env/bin/python -m pip install --upgrade pip
./programme-env/bin/python -m pip install -r requirements-programme.txt
./programme-env/bin/python -m pip check

echo "Setup complete. Restart VS Code, then run: ./programme-env/bin/python verify-setup.py"
