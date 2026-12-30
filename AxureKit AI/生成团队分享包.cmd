@echo off
setlocal
python -X utf8 "%~dp0share.py"
if errorlevel 1 (pause & exit /b 1)
pause
