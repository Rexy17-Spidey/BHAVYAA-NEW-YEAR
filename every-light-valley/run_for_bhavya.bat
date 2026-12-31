@echo off
title Every Light Was Waiting for Bhavya
cd /d "%~dp0"
echo Rendering Every Light Was Waiting (Gift 13) for Bhavya...
py -3.11 render.py
if errorlevel 1 (
  echo Trying default python...
  python render.py
)
echo Done! Output saved to ..\films\every_light_was_waiting.mp4
pause
