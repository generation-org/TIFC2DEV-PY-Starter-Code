$ErrorActionPreference = "Stop"
Write-Host "Checking pre-installed tools..."
git --version
if ($LASTEXITCODE -ne 0) { throw "Git is required before this session." }
code --version | Select-Object -First 1
if ($LASTEXITCODE -ne 0) { throw "The VS Code 'code' command is not available." }

$pythonCommand = $null
if (Get-Command py -ErrorAction SilentlyContinue) {
  & py -3.12 --version
  if ($LASTEXITCODE -eq 0) { $pythonCommand = @('py','-3.12') }
}
if (-not $pythonCommand -and (Get-Command python -ErrorAction SilentlyContinue)) {
  & python -c "import sys; raise SystemExit(0 if sys.version_info[:2] == (3,12) else 1)"
  if ($LASTEXITCODE -eq 0) { $pythonCommand = @('python') }
}
if (-not $pythonCommand) { throw "Python 3.12 was not found. Install or repair Python 3.12, then rerun this script." }

if (-not (git config --global user.name)) { Write-Warning "Set Git name: git config --global user.name 'Your Name'" }
if (-not (git config --global user.email)) { Write-Warning "Set Git email: git config --global user.email 'you@example.com'" }
if (-not (Get-Command winget -ErrorAction SilentlyContinue)) { throw "winget is required to automate Node.js and SQLite installation." }

winget install --id OpenJS.NodeJS.LTS -e --accept-package-agreements --accept-source-agreements
if ($LASTEXITCODE -ne 0) { throw "Node.js installation failed." }
winget install --id SQLite.SQLite -e --accept-package-agreements --accept-source-agreements
if ($LASTEXITCODE -ne 0) { throw "SQLite installation failed." }
code --install-extension ms-python.python --force
code --install-extension postman.postman-for-vscode --force

if ($pythonCommand.Count -eq 2) { & $pythonCommand[0] $pythonCommand[1] -m venv programme-env }
else { & $pythonCommand[0] -m venv programme-env }
if ($LASTEXITCODE -ne 0) { throw "Could not create programme-env." }
& .\programme-env\Scripts\python.exe -m pip install --upgrade pip
& .\programme-env\Scripts\python.exe -m pip install -r requirements-programme.txt
& .\programme-env\Scripts\python.exe -m pip check
if ($LASTEXITCODE -ne 0) { throw "Python package verification failed." }
Write-Host "Setup complete. Restart VS Code, then run: .\\programme-env\\Scripts\\python.exe verify-setup.py"
