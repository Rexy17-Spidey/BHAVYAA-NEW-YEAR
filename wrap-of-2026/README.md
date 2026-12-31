# Wrap of 2026 Mosaic (Gift 14)

All 9 original photographs appear individually inside warm ivory archival mounts, then break into **3,618 tiny 3D tiles** (54 × 67) that tumble across an emerald conservatory backdrop and assemble into our couple collage (`07_couple_collage_smiling.jpg`), closing with *"Our little pieces of 2026. Our beginning of so many more memories. ♥"*.

## Render the film
Double click `run_for_bhavyaa.bat` or run:

```powershell
py -3.11 wrap2026.py --photos ..\photos --face ..\photos\07_couple_collage_smiling.jpg --out ..\films\wrap_of_2026.mp4
```

### Adding music
Drop your chosen song as `song.mp3` inside `wrap-of-2026/` and run `run_for_bhavyaa.bat` again — the script will sync the tile landings to its beats with smooth audio fade in and fade out.

Outputs:
- Video: `../films/wrap_of_2026.mp4` (1080 × 1920, 30 fps)
- Poster: `../films/wrap_2026_poster.jpg`

## Requirements
```powershell
py -3.11 -m pip install -r requirements.txt imageio-ffmpeg
```
`wrap2026.py` automatically finds `ffmpeg` on PATH or via `imageio-ffmpeg`.
