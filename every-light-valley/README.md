# Every Light Was Waiting (Gift 13)

A cinematic sunset valley film created with Python and ModernGL for Bhavya: 72,000 flowers, 800 golden lotus, and 420 rising lanterns above a mirrored river, closing with *"For Bhavya, a little light that will never fade. ♥"*.

## Render the film
Double click `run_for_bhavya.bat` or run:

```powershell
py -3.11 render.py
```

Outputs:
- Video: `../films/every_light_was_waiting.mp4` (1080 × 1350, 30 fps)
- Poster: `../films/every_light_poster.jpg`

## Watch interactively
```powershell
py -3.11 main.py
```

Keys: `Space` pause/play, `R` restart, `F` fullscreen, `← →` jump 2 seconds, `Esc` close.

## Requirements
```powershell
py -3.11 -m pip install -r requirements.txt imageio-ffmpeg
```
`render.py` automatically finds `ffmpeg` on PATH or via `imageio-ffmpeg`.
