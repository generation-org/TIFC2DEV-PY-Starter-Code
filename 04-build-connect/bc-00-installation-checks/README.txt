PYTHON PROGRAMME PRE-LAB SETUP BUNDLE - FINAL

Prerequisites installed before the session:
- Git
- Visual Studio Code
- Python 3.12

Windows:
1. Open PowerShell in this extracted folder.
2. Run: Set-ExecutionPolicy -Scope Process Bypass
3. Run: .\setup-windows.ps1
4. Restart VS Code.
5. Run: .\programme-env\Scripts\python.exe verify-setup.py

macOS/Linux:
1. On macOS, first open VS Code Command Palette and run:
   Shell Command: Install 'code' command in PATH
2. Open Terminal in this extracted folder.
3. Run: chmod +x setup-unix.sh
4. Run: ./setup-unix.sh
5. Restart VS Code.
6. Run: ./programme-env/bin/python verify-setup.py

Expected result: READY FOR THE PROGRAMME

CI NOTE:
This bundle intentionally contains no ci.yml. Each lab must use its own repository workflow and requirements.txt. EQ-04 supplies its own workflow, and DL-01 depends on CI installing from the lab repository's requirements.txt.
