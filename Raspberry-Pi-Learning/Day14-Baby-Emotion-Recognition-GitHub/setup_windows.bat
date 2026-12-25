@echo off
setlocal
py -3.10 --version
if errorlevel 1 (
  echo Python 3.10 was not found. Install 64-bit Python 3.10 and enable the Python launcher.
  pause
  exit /b 1
)
py -3.10 -m venv .venv
call .venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
echo.
echo Setup complete. Run run_project.bat to start the demo.
pause
