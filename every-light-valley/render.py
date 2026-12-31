"""
Save Every Light Was Waiting as a polished MP4 and poster image.
    py -3.11 render.py                    -> ../films/every_light_was_waiting.mp4 (1080 x 1350)
    py -3.11 render.py 2.0 7.5 13.0       -> stills
crafted by Rahul for Bhavya
"""
import os
import shutil
import subprocess
import sys
import time as _t
import moderngl
from PIL import Image, ImageDraw, ImageFont
from valley import Valley, DURATION

HERE = os.path.dirname(os.path.abspath(__file__))
FILMS_DIR = os.path.normpath(os.path.join(HERE, "..", "films"))
OUT_MP4 = os.path.join(FILMS_DIR, "every_light_was_waiting.mp4")
OUT_POSTER = os.path.join(FILMS_DIR, "every_light_poster.jpg")
DEDICATION = "For Bhavya, a little light that will never fade."

W, H, FPS = 1080, 1350, 30


def find_ffmpeg():
    exe = shutil.which("ffmpeg")
    if exe:
        return exe
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception as exc:
        raise SystemExit(f"FFmpeg not found. Install ffmpeg or imageio-ffmpeg: {exc}")


def load_serif(size):
    candidates = [
        r"C:\Windows\Fonts\georgiai.ttf",
        r"C:\Windows\Fonts\georgia.ttf",
        r"C:\Windows\Fonts\timesi.ttf",
        r"C:\Windows\Fonts\times.ttf",
    ]
    for path in candidates:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                pass
    return ImageFont.load_default()


FONT_MAIN = load_serif(46)
FONT_HEART = load_serif(34)


def draw_heart(draw, cx, cy, size, fill):
    pts = []
    for i in range(60):
        a = (i / 60.0) * 6.2831853
        x = 16 * ( __import__("math").sin(a) ** 3 )
        y = -(13 * __import__("math").cos(a) - 5 * __import__("math").cos(2 * a) - 2 * __import__("math").cos(3 * a) - __import__("math").cos(4 * a))
        pts.append((cx + x * size / 16.0, cy + y * size / 16.0))
    draw.polygon(pts, fill=fill)


def add_dedication(im, t):
    """Fade in the closing dedication smoothly over the final 3.2 seconds."""
    start = DURATION - 3.2
    if t < start:
        return im
    k = min(1.0, max(0.0, (t - start) / 1.1))
    alpha = int(245 * (k * k * (3 - 2 * k)))
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for y in range(int(H * 0.72), H):
        f = (y - H * 0.72) / (H * 0.28)
        d.line([(0, y), (W, y)], fill=(7, 22, 16, int(135 * f * k)))
    bbox = d.textbbox((0, 0), DEDICATION, font=FONT_MAIN)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    tx, ty = (W - tw) // 2, int(H * 0.84) - th // 2
    d.text((tx + 2, ty + 3), DEDICATION, font=FONT_MAIN, fill=(10, 18, 12, int(alpha * 0.7)))
    d.text((tx, ty), DEDICATION, font=FONT_MAIN, fill=(247, 243, 232, alpha))
    draw_heart(d, W // 2, ty + th + 34, 15, (216, 190, 138, alpha))
    return Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")


def main():
    os.makedirs(FILMS_DIR, exist_ok=True)
    try:
        ctx = moderngl.create_standalone_context(backend="egl")
    except Exception:
        ctx = moderngl.create_standalone_context()
    t0 = _t.time()
    world = Valley(ctx, W, H)
    print(f"built world in {_t.time() - t0:.1f}s", flush=True)
    out_tex = ctx.texture((W, H), 3)
    out_fbo = ctx.framebuffer(color_attachments=[out_tex])

    def frame(t):
        world.render(t, out_fbo)
        im = Image.frombytes("RGB", (W, H), out_fbo.read(components=3)).transpose(Image.FLIP_TOP_BOTTOM)
        return add_dedication(im, t)

    args = sys.argv[1:]
    if args and args[0] != "--part":
        for a in args:
            s = _t.time()
            frame(float(a)).save(os.path.join(HERE, f"still_{a}.png"))
            print("still", a, f"{_t.time() - s:.2f}s", flush=True)
        return

    ffmpeg = find_ffmpeg()
    start, end = 0, int(DURATION * FPS)
    target = OUT_MP4
    if args and args[0] == "--part":
        start, end, target = int(args[1]), int(args[2]), args[3]
    tmp_path = target + ".tmp.mp4"
    if os.path.exists(tmp_path):
        os.remove(tmp_path)

    ff = subprocess.Popen(
        [
            ffmpeg, "-v", "error", "-y",
            "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
            "-c:v", "libx264", "-crf", "17", "-preset", "veryfast",
            "-pix_fmt", "yuv420p", "-movflags", "+faststart", tmp_path,
        ],
        stdin=subprocess.PIPE,
    )
    poster_frame = int(min(end - 1, round(DURATION * 0.62 * FPS)))
    for f in range(start, end):
        im = frame(f / FPS)
        if f == poster_frame and target == OUT_MP4:
            im.save(OUT_POSTER, quality=92)
            print("saved poster", OUT_POSTER, flush=True)
        ff.stdin.write(im.tobytes())
        if f % 30 == 0 or f == end - 1:
            print(f"frame {f + 1}/{end}", flush=True)
    ff.stdin.close()
    rc = ff.wait()
    if rc != 0:
        raise SystemExit(f"ffmpeg exited with status {rc}")
    os.replace(tmp_path, target)
    print(f"saved {target} ({os.path.getsize(target) / 1024 / 1024:.2f} MB)", flush=True)


if __name__ == "__main__":
    main()
