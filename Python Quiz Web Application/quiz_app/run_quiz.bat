@echo off
REM Navigate to the folder of this script
cd /d %~dp0

REM Activate the virtual environment
call .venv\Scripts\activate

REM Run the Flask app
python app.py

REM Keep the window open
pause
