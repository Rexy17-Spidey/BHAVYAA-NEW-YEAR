# Happy New Year 2027, Bhavya ♥
### Fourteen little worlds, one very special person.

**Author:** Rahul Vinay Kumar

A personal New Year 2027 digital gift collection crafted for Bhavya: fourteen interactive creative coding worlds, a botanical editorial landing hub, an interactive 3D flower garden with a glowing sky name and hidden love letter, a nine photograph memory archive, and two rendered Python and OpenGL short films.

---

## Previews

| Botanical Gift Journal Hub | Bloom Valley Secret Letter |
| :---: | :---: |
| *Emerald Conservatory default theme with fourteen invitations and nine framed memories* | *Tap the glowing name `Bhavya` above the sunset meadow to open the ivory paper letter* |

| Gift 13: Every Light Was Waiting | Gift 14: Wrap of 2026 Mosaic |
| :---: | :---: |
| ![Every Light Was Waiting poster](./films/every_light_poster.jpg) | ![Wrap of 2026 Mosaic poster](./films/wrap_2026_poster.jpg) |

---

## Technology Stack

- **Main Hub:** HTML5, centralized CSS custom properties (`themes.css`), vanilla JavaScript, Google Fonts (`Cormorant Garamond`, `Libre Baskerville`, `Manrope`)
- **Interactive Web Gifts (1 to 11):** Canvas 2D, Three.js, React Three Fiber standalone bundles, custom GLSL shaders
- **Bloom Valley (Gift 12):** React 18, Vite 5, Three.js, React Three Fiber, Drei, Postprocessing, GSAP, Zustand, bundled Fontsource typography
- **Desktop Films (Gifts 13 & 14):** Python 3.11, ModernGL (OpenGL 3.3), NumPy, Pillow, OpenCV, Pygame, Librosa, FFmpeg (via PATH or `imageio-ffmpeg`)

---

## Four Botanical Themes

All four themes are defined centrally inside [`themes.css`](./themes.css) and mirrored in [`her-garden/src/styles.css`](./her-garden/src/styles.css). Selection persists across both local ports (`127.0.0.1:5173` and `127.0.0.1:5174`) via a shared `bhavya_theme` cookie with `?theme=` fallback and `focus` / `visibilitychange` synchronization.

| Theme | Name | Mood | Primary Background | Primary Accent |
| :---: | :--- | :--- | :---: | :---: |
| A | **Emerald Conservatory** *(default)* | Deep evening botanical glasshouse | `#071B14` | `#155C43` / `#D8BE8A` |
| B | **Ivory and Crimson** | Warm daytime stationery | `#F8F4EA` | `#244735` / `#6E1F2B` |
| C | **White Garden** | Soft minimal garden paper | `#FAF9F4` | `#244A37` / `#B52E40` |
| D | **Forest and Rose** | Rich woodland dusk and dusty rose | `#10251B` | `#31543D` / `#762638` |

> **Developer Theme Preview:** Append `?preview=themes` to either local dev URL (`http://127.0.0.1:5173/?preview=themes` or `http://127.0.0.1:5174/?preview=themes`) to show the live no refresh theme switcher toolbar. Clean URLs and production builds never display development controls.

---

## All Fourteen Gift Experiences

| # | Gift | Path | Description |
| :---: | :--- | :--- | :--- |
| 01 | **Pull a String, Wake the Rose** | [`rose-strings/`](./rose-strings/) | Twelve pluckable musical strings holding memories and notes that awaken a dried rose into crimson bloom. |
| 02 | **Code Sakura** | [`code-sakura/`](./code-sakura/code-sakura.html) | A 3D cherry blossom tree growing from glowing lines into bark, pink blooms, and drifting petals. |
| 03 | **The Language of Love** | [`love-words-flower/`](./love-words-flower/love-flower-standalone.html) | A peony rose formed from thousands of love phrases in 117 languages above a dark reflective mirror. |
| 04 | **Particle Rose Bouquet** | [`particle-rose-bouquet/`](./particle-rose-bouquet/rose-bouquet-standalone.html) | Thirty six crimson roses blooming from tiny buds into a glowing bouquet of particles. |
| 05 | **I Love You, in Flowers** | [`i-love-you-flowers/`](./i-love-you-flowers/) | Thousands of tiny 3D lilies spelling love in space inside an infinite zoom loop. |
| 06 | **Floating Flower Garden** | [`floating-flower-garden/`](./floating-flower-garden/) | A heart shaped fairy light night garden that spirals down and lifts into `photos/02_fairy_lights_smile_red.jpg`. |
| 07 | **Golden Gypsophila** | [`gypsophila-golden/`](./gypsophila-golden/) | Delicate baby's breath opening from the bottom up under warm golden light above a reflective floor. |
| 08 | **Love Letter Portrait** | [`love-letter-portrait/`](./love-letter-portrait/) | `photos/03_floral_kurta_daylight.jpg` rewritten in love phrases across twelve languages; hover to reveal colour. |
| 09 | **I Miss You Universe** | [`i-miss-you-universe/`](./i-miss-you-universe/) | Orbits of longing around a glowing sun alongside our 21:58 late night call (`photos/05_video_call_together.jpg`). |
| 10 | **One Tree, Four Seasons** | [`one-tree-four-seasons/`](./one-tree-four-seasons/) | Interactive lantern tree cycling through Spring, Summer, Autumn, and Winter waves on click or `Space`. |
| 11 | **Love Heart** | [`love-heart-td/`](./love-heart-td/) | Four thousand wireframe birds dissolve into glowing dust forming a turning heart in 117 languages. |
| 12 | **Bloom Valley** | [`her-garden/`](./her-garden/) | Interactive React and Three.js flower valley with a glowing sky name (`Bhavya`) opening a secret ivory love letter. |
| 13 | **Every Light Was Waiting** | [`every-light-valley/`](./every-light-valley/) | Rendered sunset valley short film with 72,000 flowers, 800 golden lotus, and 420 lanterns over a mirrored river. |
| 14 | **Wrap of 2026 Mosaic** | [`wrap-of-2026/`](./wrap-of-2026/) | All nine photographs showcased individually, then transformed into 3,618 tiles (`54 × 67`) revealing our couple collage. |

---

## Bloom Valley and the Secret Letter

Located in [`her-garden/`](./her-garden/), Bloom Valley preserves its colourful 3D flower field and warm sunset atmosphere while adapting all interface controls and accents to the selected botanical theme.

- Above the horizon, the glowing name **`Bhavya`** appears as a real keyboard accessible `<button>` with warm champagne and soft rose shimmer, gentle sparkles, and a subtle prompt below it.
- Tapping or activating **`Bhavya`** softly dims the garden, settles the camera, drifts glowing rose petals across the screen, and opens the warm ivory archival letter ([`SecretLetter.jsx`](./her-garden/src/ui/SecretLetter.jsx)) with staggered paragraph reveal.
- The letter never auto opens; press **`Back to our garden ♥`** or `Escape` to close and restore the garden, and tap the name again anytime to reopen.

---

## Memory Wall

The Hub features nine original photographs preserved untouched in [`photos/`](./photos/), mounted on warm ivory archival cards with gentle rotations and an accessible lightbox supporting `Previous`, `Next`, `Close`, arrow keys, and `Escape`.

---

## Desktop Films (Gifts 13 and 14)

Both completed films are committed directly inside [`films/`](./films/) and play right inside the Hub's cinematic video viewer (with playback controls, **Replay**, **Fullscreen**, poster previews, and graceful fallback):

| Film | Video File | Poster File | Specs | Audio |
| :--- | :--- | :--- | :--- | :--- |
| Gift 13: Every Light Was Waiting | [`films/every_light_was_waiting.mp4`](./films/every_light_was_waiting.mp4) | [`films/every_light_poster.jpg`](./films/every_light_poster.jpg) | `1080×1350`, `30 fps`, `14.00 s` (~35.54 MB) | Visual film |
| Gift 14: Wrap of 2026 Mosaic | [`films/wrap_of_2026.mp4`](./films/wrap_of_2026.mp4) | [`films/wrap_2026_poster.jpg`](./films/wrap_2026_poster.jpg) | `1080×1920`, `30 fps`, `18.00 s` (~21.46 MB) | Silent *(ready for `song.mp3`)* |

> **Adding music to Gift 14 later:** No audio file was supplied during release, so `wrap_of_2026.mp4` preserves a clean silent render with 152 BPM pacing (no copyrighted or substitute music added). To add your song, place it at `wrap-of-2026/song.mp3` and run `wrap-of-2026/run_for_bhavyaa.bat`. The script automatically detects beats with `librosa` and applies smooth audio fade in and fade out.

---

## Project Structure

```text
.
├── index.html                  # Main Botanical Gift Journal Hub (Gifts 1-14 + Memory Wall + Video Viewers)
├── themes.css                  # Centralized 4-theme CSS custom properties
├── films/                      # Rendered MP4 films and poster images for Gifts 13 & 14
│   ├── every_light_was_waiting.mp4
│   ├── every_light_poster.jpg
│   ├── wrap_of_2026.mp4
│   └── wrap_2026_poster.jpg
├── photos/                     # 9 original photographs used across the Memory Wall, gifts & mosaic
├── her-garden/                 # Gift 12: Bloom Valley (React + Vite + Three.js + Secret Letter)
├── every-light-valley/         # Gift 13: Python + ModernGL sunset valley renderer & launcher
├── wrap-of-2026/               # Gift 14: Python + ModernGL 3,618-tile mosaic renderer & launcher
├── rose-strings/               # Gift 01
├── code-sakura/                # Gift 02
├── love-words-flower/          # Gift 03
├── particle-rose-bouquet/      # Gift 04
├── i-love-you-flowers/         # Gift 05
├── floating-flower-garden/     # Gift 06
├── gypsophila-golden/          # Gift 07
├── love-letter-portrait/       # Gift 08
├── i-miss-you-universe/        # Gift 09
├── one-tree-four-seasons/      # Gift 10
├── love-heart-td/              # Gift 11
├── .gitignore
└── README.md
```

---

## Windows Installation and Running Guide

### 1. Run the Main Hub (port `5173`)
From the repository root:

```powershell
python -m http.server 5173 --bind 127.0.0.1
```

Open **http://127.0.0.1:5173/** in Chrome or Edge.
*(For the dev theme switcher bar, open http://127.0.0.1:5173/?preview=themes.)*

### 2. Run Bloom Valley (port `5174`)
Requires **Node.js 18+**. Inside `her-garden/`:

```powershell
cd her-garden
npm.cmd install
npm.cmd run dev -- --port 5174 --host 127.0.0.1
```

*(If PowerShell allows script execution, `npm install` and `npm run dev` work as well.)*

Open **http://127.0.0.1:5174/** in Chrome or Edge.

Available scripts in `her-garden/package.json`:
- `npm run start` — installs dependencies and launches Vite with `--open`
- `npm run dev` — starts the local Vite dev server
- `npm run build` — creates the production build in `dist/`
- `npm run build:single` — builds a single-file bundle in `dist-single/`
- `npm run preview` — previews the production build locally

### 3. Python Environment Setup (only needed to regenerate Gifts 13 and 14)
Python **3.11** is recommended on Windows for prebuilt ModernGL, OpenCV, Pygame, and Librosa wheels:

```powershell
py -3.11 -m pip install -r every-light-valley/requirements.txt imageio-ffmpeg
py -3.11 -m pip install -r wrap-of-2026/requirements.txt imageio-ffmpeg
```

Both render scripts automatically find `ffmpeg` on `PATH` or fall back to the bundled binary from `imageio-ffmpeg`.

### 4. Regenerate the Films
- **Gift 13 (`every-light-valley`):** double click `every-light-valley/run_for_bhavya.bat` or run `py -3.11 render.py` inside `every-light-valley/`. To explore interactively in a desktop window, run `py -3.11 main.py`.
- **Gift 14 (`wrap-of-2026`):** double click `wrap-of-2026/run_for_bhavyaa.bat` or run:
  ```powershell
  cd wrap-of-2026
  py -3.11 wrap2026.py --photos ..\photos --face ..\photos\07_couple_collage_smiling.jpg --out ..\films\wrap_of_2026.mp4
  ```
  Drop `song.mp3` inside `wrap-of-2026/` before launching to enable beat synced music with fade in and fade out.

---

## Troubleshooting

- **PowerShell blocks `npm`:** Run `npm.cmd` instead of `npm` (for example, `npm.cmd run build`).
- **Bloom Valley button on Hub doesn't open:** Make sure the Vite server inside `her-garden/` is running on `http://127.0.0.1:5174/`.
- **Film viewer shows "not been rendered yet":** Confirm `films/every_light_was_waiting.mp4` and `films/wrap_of_2026.mp4` exist and that the Hub is served over HTTP (not opened via `file://`).
- **Python package install fails on Python 3.15:** Use `py -3.11` as shown above.
- **Privacy note before publishing:** Original photographs, personal dedications, rendered videos, and the secret letter are intentional project assets. Review the repository privately before changing its visibility to public.

---

## Credits

Crafted with love by **Rahul Vinay Kumar** for **Bhavya**.
Inspired by creative coding works from **Arpita Tech AI**, customized and redesigned into a personal New Year 2027 botanical experience.
