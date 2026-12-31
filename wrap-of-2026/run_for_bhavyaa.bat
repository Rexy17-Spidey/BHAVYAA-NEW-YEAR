@echo off
title Wrap of 2026 Mosaic for Bhavya
cd /d "%~dp0"
echo Rendering Wrap of 2026 Mosaic (Gift 14) with all 9 photos (3,618 tiles)...
if exist "song.mp3" (
  py -3.11 wrap2026.py --photos ..\photos --face ..\photos\07_couple_collage_smiling.jpg --music song.mp3 --out ..\films\wrap_of_2026.mp4
) else (
  echo No song.mp3 found in wrap-of-2026; rendering at 152 bpm without audio. Drop song.mp3 here to add music!
  py -3.11 wrap2026.py --photos ..\photos --face ..\photos\07_couple_collage_smiling.jpg --out ..\films\wrap_of_2026.mp4
)
if errorlevel 1 (
  echo Trying default python...
  python wrap2026.py --photos ..\photos --face ..\photos\07_couple_collage_smiling.jpg --out ..\films\wrap_of_2026.mp4
)
echo Done! Output saved to ..\films\wrap_of_2026.mp4
pause
