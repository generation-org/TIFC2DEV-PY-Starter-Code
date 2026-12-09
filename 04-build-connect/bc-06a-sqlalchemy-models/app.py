# app.py
# This file lets the "flask db" commands find the application.
# Do not change this file. Write your models in TIFC2DEV-PY-BC-06a_models.py.
from pathlib import Path
import runpy

_models = runpy.run_path(str(Path(__file__).with_name("TIFC2DEV-PY-BC-06a_models.py")), run_name="models")
app = _models["app"]
