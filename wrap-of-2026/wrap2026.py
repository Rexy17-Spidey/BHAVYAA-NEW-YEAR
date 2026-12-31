"""
wrap of 2026  —  your year, built tile by tile
made with love by Rahul for Bhavya

Transforms our 9 photographs into 3,618 tiny 3D tiles (54 x 67)
that assemble into our couple collage with optional beat synced music.
Output: ../films/wrap_of_2026.mp4 (1080 x 1920) + ../films/wrap_2026_poster.jpg
"""
import argparse
import glob
import math
import os
import random
import shutil
import subprocess
import numpy as np
import cv2
import moderngl
from PIL import Image, ImageDraw, ImageFont, ImageOps

W, H, FPS = 1080, 1920, 30
CW, CH = 54, 67           # 54 x 67 = 3,618 tiles
TS = 48
INTRO_DUR = 4.5           # 9 photos * 0.5s opening showcase
CLOSING_TEXT = "Our little pieces of 2026. Our beginning of so many more memories."


def sstep(a, b, t):
    x = min(max((t - a) / (b - a), 0.0), 1.0)
    return x * x * (3 - 2 * x)


def eio(x):
    x = min(max(x, 0.0), 1.0)
    return 4 * x ** 3 if x < 0.5 else 1 - (-2 * x + 2) ** 3 / 2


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
    for path in (
        r"C:\Windows\Fonts\georgiai.ttf",
        r"C:\Windows\Fonts\georgia.ttf",
        r"C:\Windows\Fonts\timesi.ttf",
    ):
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                pass
    return ImageFont.load_default()


FONT_CLOSE = load_serif(38)
FONT_HEART = load_serif(34)


def load_photos(folder):
    files = sorted(
        f for f in glob.glob(os.path.join(folder, "*"))
        if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp"))
    )
    out = []
    for f in files:
        im = ImageOps.exif_transpose(Image.open(f)).convert("RGB")
        im.thumbnail((1200, 1200))
        out.append(np.asarray(im))
        print(f"  photo: {os.path.basename(f)} {im.size}", flush=True)
    if not out:
        raise SystemExit(f"no photos found in {folder}")
    print(f"loaded {len(out)} memories", flush=True)
    return out


def random_crops(photos, rng, per_photo=18):
    crops = []
    for i, p in enumerate(photos):
        h, w = p.shape[:2]
        m = min(w, h)
        for _ in range(per_photo):
            side = m / rng.uniform(1.0, 2.2)
            cx = rng.uniform(side / 2, w - side / 2)
            cy = rng.uniform(side / 2, h - side / 2)
            crops.append((i, cx, cy, side))
    return crops


def cut(photos, c, size):
    i, cx, cy, side = c
    s = side / 2
    return cv2.resize(
        photos[i][int(cy - s):int(cy + s), int(cx - s):int(cx + s)],
        (size, size),
        interpolation=cv2.INTER_AREA,
    )


def to_lab(a):
    return cv2.cvtColor(np.clip(a, 0, 255).astype("u1").reshape(-1, 1, 3), cv2.COLOR_RGB2LAB).reshape(-1, 3).astype("f4")


def build_mosaic(photos, face, seed=2026):
    rng = random.Random(seed)
    fh, fw = face.shape[:2]
    # Preserve the FULL couple collage horizontally (no cropped faces!) framed in deep emerald
    tw_px, th_px = CW * 16, CH * 16
    target = np.full((th_px, tw_px, 3), [10, 30, 22], dtype="u1")
    scale = min((tw_px - 32) / fw, (th_px - 32) / fh)
    nw, nh = int(fw * scale), int(fh * scale)
    resized = cv2.resize(face, (nw, nh), interpolation=cv2.INTER_AREA)
    x0, y0 = (tw_px - nw) // 2, (th_px - nh) // 2
    target[y0:y0 + nh, x0:x0 + nw] = resized
    crops = random_crops(photos, rng)
    mean = np.array([cut(photos, c, 8).reshape(-1, 3).mean(0) for c in crops], "f4")
    cell = cv2.resize(target, (CW, CH), interpolation=cv2.INTER_AREA).astype("f4")
    clab = to_lab(mean)
    tlab = to_lab(cell.reshape(-1, 3)).reshape(CH, CW, 3)
    used = np.zeros(len(crops))
    pick = -np.ones((CH, CW), int)
    photo_of = np.array([c[0] for c in crops])
    used_photo = np.zeros(len(photos))
    order = [(j, i) for j in range(CH) for i in range(CW)]
    rng.shuffle(order)
    for j, i in order:
        d = np.sum((clab - tlab[j, i]) ** 2, 1) + used * 180.0
        d += used_photo[photo_of] * 90.0
        for dj in (-1, 0, 1):
            for di in (-1, 0, 1):
                jj, ii = j + dj, i + di
                if 0 <= jj < CH and 0 <= ii < CW and pick[jj, ii] >= 0:
                    d[pick[jj, ii]] += 4000
        k = int(np.argmin(d))
        pick[j, i] = k
        used[k] += 1
        used_photo[photo_of[k]] += 1
    atlas = np.zeros((CH * TS, CW * TS, 3), "f4")
    raw = np.zeros_like(atlas)
    for j in range(CH):
        for i in range(CW):
            t = cut(photos, crops[pick[j, i]], TS).astype("f4")
            raw[j * TS:(j + 1) * TS, i * TS:(i + 1) * TS] = np.power(t / 255, 0.78) * 1.06 * 255
            atlas[j * TS:(j + 1) * TS, i * TS:(i + 1) * TS] = t + (cell[j, i] - mean[pick[j, i]]) * 0.5
    big = cv2.resize(target, (CW * TS, CH * TS), interpolation=cv2.INTER_AREA)
    u8 = lambda a: np.clip(a, 0, 255).astype("u1")
    print(f"mosaic ready: {CW}x{CH} = {CW * CH} tiles", flush=True)
    return u8(atlas), u8(raw), big


def find_beats(music, seconds):
    if music and os.path.exists(music):
        try:
            import librosa
            y, sr = librosa.load(music, sr=22050, duration=seconds)
            _, beats = librosa.beat.beat_track(y=y, sr=sr, units="time")
            env = librosa.onset.onset_strength(y=y, sr=sr)
            times = librosa.times_like(env, sr=sr)
            strength = np.array([env[np.argmin(np.abs(times - b))] for b in beats])
            hits = sorted(beats[np.argsort(strength)[-4:]])
            print(f"{len(beats)} beats found from {music}", flush=True)
            return list(beats), list(hits)
        except Exception as e:
            print("could not read beats, using 152 bpm:", e, flush=True)
    beats = list(np.arange(0.2, seconds, 60 / 152))
    return beats, beats[8::12][:4]


def schedule(beats, hits, t_build0, t_flat, eye):
    rng = random.Random(7)
    land = np.full((CH, CW), 1e9)
    inner = [b for b in beats if t_build0 < b < t_flat - 0.1]
    bl = float(np.median(np.diff(beats))) if len(beats) > 1 else 0.4
    cells = [(j, i) for j in range(CH) for i in range(CW)]
    cells.sort(key=lambda c: math.hypot(c[0] - eye[0], (c[1] - eye[1]) * 1.1) * (0.75 + 0.5 * rng.random()))
    singles, rest = cells[:6], cells[6:]
    for k, c in enumerate(singles):
        if k < len(inner):
            land[c] = inner[k]
    idx = 0
    for bi in range(len(singles), len(inner)):
        b = inner[bi]
        x = (b - inner[len(singles)]) / max(inner[-1] - inner[len(singles)], 1e-3)
        n = max(1, int(1 + 300 * x ** 2.8))
        if bi == len(inner) - 1:
            n = len(rest) - idx
        hit = any(abs(b - h) < 0.05 for h in hits)
        if hit:
            n = int(n * 2.2)
        for m in range(n):
            if idx >= len(rest):
                break
            land[rest[idx]] = b + (0 if n <= 2 else (m / n) * bl * (0.35 if hit else 0.95))
            idx += 1
    while idx < len(rest):
        land[rest[idx]] = t_flat - 0.15
        idx += 1
    return land


TILE_VS = """
#version 330
uniform mat4 vp; uniform float t, flatk;
in vec3 p; in vec3 n; in float isfront;
in vec2 cell; in float lt; in vec4 rnd;
out vec3 wn; out vec3 lp; out vec2 uv; out float front, age;
mat3 rot(vec3 a, float g){ a = normalize(a); float s = sin(g), c = cos(g), o = 1.-c;
  return mat3(o*a.x*a.x+c, o*a.x*a.y+a.z*s, o*a.z*a.x-a.y*s, o*a.x*a.y-a.z*s, o*a.y*a.y+c, o*a.y*a.z+a.x*s,
              o*a.z*a.x+a.y*s, o*a.y*a.z-a.x*s, o*a.z*a.z+c); }
void main(){
  float zoff = rnd.w * 2.6 * (1. - flatk);
  vec3 q = vec3(p.x*0.93+0.035, p.y*0.93+0.035, (p.z - 1.)*0.45 + zoff);
  lp = p; vec3 nn = n;
  float a = t - lt, fly = 0.55;
  float e = 1. - pow(1. - clamp((a + fly)/fly, 0., 1.), 3.);
  vec3 c = vec3(0.5, 0.5, zoff);
  mat3 R = rot(rnd.xyz*2.-1. + vec3(0.01), (1.-e)*4.0);
  q = R*(q - c) + c; nn = R*nn;
  vec2 dir = normalize(vec2(rnd.x-.5, rnd.y-.5) + vec2(0.001));
  q += vec3(dir*(9. + rnd.z*8.), 3. + rnd.z*4.) * (1.-e);
  if (a < -fly) q = vec3(-9999.);
  wn = nn; uv = (cell + p.xy) / vec2(54., 67.); front = isfront; age = a;
  gl_Position = vp * vec4(q + vec3(cell, 0.), 1.);
}"""

TILE_FS = """
#version 330
uniform sampler2D atlas, targ, raw; uniform float ov, tk;
in vec3 wn; in vec3 lp; in vec2 uv; in float front, age;
out vec4 o;
void main(){
  vec3 L = normalize(vec3(-0.45, 0.65, 0.8)); vec3 N = normalize(wn);
  float dif = 0.55 + 0.45*max(dot(N, L), 0.);
  vec3 col;
  if (front > 0.5){
    col = mix(mix(texture(raw, uv).rgb, texture(atlas, uv).rgb, tk), texture(targ, uv).rgb, ov);
    vec2 g = min(lp.xy, 1.-lp.xy);
    col *= mix(0.76, 1.0, smoothstep(0.0, 0.06, min(g.x, g.y)));
    col *= mix(dif, 1.0, 0.6);
  } else {
    col = textureLod(raw, uv, 5.).rgb * 0.36 * dif + vec3(0.02,0.06,0.04);
    float e = (abs(N.x) > 0.5) ? min(lp.y, 1.-lp.y) : min(lp.x, 1.-lp.x);
    col += vec3(0.85, 0.74, 0.54) * smoothstep(0.06, 0.0, e) * 0.28;
  }
  col += vec3(0.95, 0.84, 0.62) * exp(-max(age, 0.)/0.22) * step(0., age) * 0.55;
  o = vec4(col, 1.);
}"""


def cube():
    F = []
    def quad(a, b, c, d, n, f):
        for v in (a, b, c, a, c, d):
            F.extend([*v, *n, f])
    quad((0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1), (0, 0, 1), 1)
    quad((1, 0, 0), (1, 0, 1), (1, 1, 1), (1, 1, 0), (1, 0, 0), 0)
    quad((0, 0, 1), (0, 0, 0), (0, 1, 0), (0, 1, 1), (-1, 0, 0), 0)
    quad((0, 1, 1), (1, 1, 1), (1, 1, 0), (0, 1, 0), (0, 1, 0), 0)
    quad((0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1), (0, -1, 0), 0)
    return np.array(F, "f4")


def persp(fovy, aspect, near, far):
    f = 1 / math.tan(math.radians(fovy) / 2)
    return np.array([[f / aspect, 0, 0, 0], [0, f, 0, 0], [0, 0, (far + near) / (near - far), 2 * far * near / (near - far)], [0, 0, -1, 0]], "f4")


def look(eye, tgt):
    eye, tgt = np.array(eye, "f4"), np.array(tgt, "f4")
    f = tgt - eye
    f /= np.linalg.norm(f)
    s = np.cross(f, np.array((0, 1, 0), "f4"))
    s /= np.linalg.norm(s)
    u = np.cross(s, f)
    m = np.eye(4, dtype="f4")
    m[0, :3], m[1, :3], m[2, :3] = s, u, -f
    m[:3, 3] = -m[:3, :3] @ eye
    return m


def emerald_backdrop():
    """Deep emerald conservatory backdrop with champagne gold and muted crimson bokeh."""
    yy, xx = np.mgrid[0:H, 0:W].astype("f4")
    v = yy / H
    bg = np.array([7, 27, 20], "f4") * (1 - v[..., None]) + np.array([16, 44, 32], "f4") * v[..., None]
    bg += np.exp(-(((xx - W * 0.5) / (W * 0.7)) ** 2 + ((yy - H * 0.42) / (H * 0.44)) ** 2))[..., None] * np.array([18, 38, 28], "f4")
    for ang, wd, a in ((0.42, 70, 0.28), (0.54, 115, 0.2), (0.64, 58, 0.22)):
        d = (xx - 120) * math.cos(ang) - (yy + 200) * math.sin(ang)
        bg += (np.exp(-(d / wd) ** 2) * np.clip(1 - yy / (H * 0.95), 0, 1))[..., None] * np.array([216, 190, 138], "f4") * a * 0.34
    lay = np.zeros((H // 2, W // 2, 3), "f4")
    rs = np.random.RandomState(11)
    cols = [(216, 190, 138), (184, 205, 186), (168, 50, 67), (224, 184, 179), (235, 222, 192)]
    for _ in range(36):
        x, y, r = rs.rand() * W / 2, rs.rand() * H / 2, 6 + rs.rand() ** 2 * 40
        c = np.array(cols[rs.randint(len(cols))], "f4") * (0.09 + 0.2 * rs.rand())
        tmp = np.zeros_like(lay)
        cv2.circle(tmp, (int(x), int(y)), int(r), tuple(float(k) for k in c), -1, lineType=cv2.LINE_AA)
        cv2.circle(tmp, (int(x), int(y)), int(r), tuple(float(k) * 1.35 for k in c), 2, lineType=cv2.LINE_AA)
        lay = np.maximum(lay, cv2.GaussianBlur(tmp, (0, 0), 1.5 + rs.rand() * 4))
    bg += cv2.resize(lay, (W, H))
    rs = np.random.RandomState(5)
    for _ in range(420):
        b = rs.rand() ** 3 * 190 + 20
        cv2.circle(bg, (int(rs.rand() * W), int(rs.rand() * H)), 1, (b, b * 0.95, b * 0.85), -1, lineType=cv2.LINE_AA)
    vig = 1 - 0.52 * (((xx - W / 2) / W) ** 2 + ((yy - H / 2) / H) ** 2) * 2.2
    return np.clip(bg * vig[..., None], 0, 255)


def bloom(a, thresh=195, sigma=22, strength=0.42):
    lum = a.mean(axis=2, keepdims=True)
    b = np.clip(a * np.clip((lum - thresh) / (255 - thresh), 0, 1), 0, 1e9)
    sm = cv2.GaussianBlur(cv2.resize(b, (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), sigma / 4)
    return np.clip(a + cv2.resize(sm, (W, H)) * strength, 0, 255)


def wrap_lines(draw, text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        test = f"{cur} {w}".strip()
        if draw.textbbox((0, 0), test, font=font)[2] <= max_w:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_heart(draw, cx, cy, size, fill):
    pts = []
    for i in range(60):
        a = (i / 60.0) * math.tau
        x = 16 * (math.sin(a) ** 3)
        y = -(13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))
        pts.append((cx + x * size / 16.0, cy + y * size / 16.0))
    draw.polygon(pts, fill=fill)


def overlay_closing(arr, k):
    if k <= 0:
        return arr
    im = Image.fromarray(arr.astype("u1")).convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for y in range(int(H * 0.72), H):
        f = (y - H * 0.72) / (H * 0.28)
        d.line([(0, y), (W, y)], fill=(7, 27, 20, int(190 * f * k)))
    lines = wrap_lines(d, CLOSING_TEXT, FONT_CLOSE, int(W * 0.84))
    y = int(H * 0.82)
    alpha = int(245 * k)
    for line in lines:
        bw = d.textbbox((0, 0), line, font=FONT_CLOSE)[2]
        tx = (W - bw) // 2
        d.text((tx + 2, y + 2), line, font=FONT_CLOSE, fill=(5, 16, 12, int(alpha * 0.7)))
        d.text((tx, y), line, font=FONT_CLOSE, fill=(247, 243, 232, alpha))
        y += 52
    draw_heart(d, W // 2, y + 22, 16, (216, 190, 138, alpha))
    return np.asarray(Image.alpha_composite(im, ov).convert("RGB"))


def intro_frame(photos, sky, t):
    """Display each original photograph individually inside an ivory frame before the tile burst."""
    n = len(photos)
    slot = INTRO_DUR / n
    idx = min(n - 1, int(t / slot))
    local = (t - idx * slot) / slot
    alpha = sstep(0.0, 0.2, local) * (1.0 - sstep(0.8, 1.0, local))
    bg = sky.astype("f4")
    p = photos[idx]
    ph, pw = p.shape[:2]
    max_w, max_h = int(W * 0.76), int(H * 0.56)
    sc = min(max_w / pw, max_h / ph)
    nw, nh = int(pw * sc), int(ph * sc)
    resized = cv2.resize(p, (nw, nh), interpolation=cv2.INTER_AREA).astype("f4")
    # Warm ivory archival mount
    pad, pad_b = 26, 62
    fw, fh = nw + pad * 2, nh + pad + pad_b
    card = np.full((fh, fw, 3), [247, 243, 232], dtype="f4")
    card[pad:pad + nh, pad:pad + nw] = resized
    # Gentle scale drift
    x0 = (W - fw) // 2
    y0 = (H - fh) // 2 - 20
    roi = bg[y0:y0 + fh, x0:x0 + fw]
    bg[y0:y0 + fh, x0:x0 + fw] = roi * (1 - alpha) + card * alpha
    if t < 0.35:
        bg *= t / 0.35
    return np.clip(bg, 0, 255).astype("u1")


class Wrap:
    def __init__(self, photos, face, music, seconds):
        self.photos = photos
        self.T = seconds
        self.mosaic_T = max(8.0, seconds - INTRO_DUR)
        atlas, raw, target = build_mosaic(photos, face)
        beats, self.hits = find_beats(music, self.mosaic_T)
        self.t_flat = self.mosaic_T - 4.2
        eye = (int(CH * 0.38), int(CW * 0.5))
        self.land = schedule(beats, self.hits, 0.5, self.t_flat, eye)
        self.ex, self.ey = eye[1] + 0.5, CH - 1 - eye[0] + 0.5
        ctx = self.ctx = moderngl.create_standalone_context(backend="egl") if os.name != "nt" else moderngl.create_standalone_context()
        self.ms = ctx.framebuffer(color_attachments=[ctx.renderbuffer((W, H), 4, samples=4)], depth_attachment=ctx.depth_renderbuffer((W, H), samples=4))
        self.fbo = ctx.framebuffer(color_attachments=[ctx.texture((W, H), 4)])

        def tex(a):
            t = ctx.texture((a.shape[1], a.shape[0]), 3, np.ascontiguousarray(a[::-1]).tobytes())
            t.build_mipmaps()
            t.filter = (moderngl.LINEAR_MIPMAP_LINEAR, moderngl.LINEAR)
            t.anisotropy = 16
            return t

        self.ta, self.tt, self.tr = tex(atlas), tex(target), tex(raw)
        inst = []
        for j in range(CH):
            for i in range(CW):
                r = random.Random(j * 131 + i)
                inst.append((i, CH - 1 - j, self.land[j, i], r.random(), r.random(), r.random(), r.random()))
        self.prog = ctx.program(vertex_shader=TILE_VS, fragment_shader=TILE_FS)
        self.vao = ctx.vertex_array(
            self.prog,
            [
                (ctx.buffer(cube().tobytes()), "3f 3f 1f", "p", "n", "isfront"),
                (ctx.buffer(np.array(inst, "f4").tobytes()), "2f 1f 4f/i", "cell", "lt", "rnd"),
            ],
        )
        self.sky = emerald_backdrop()
        cx, cy = CW / 2, CH / 2 - 4.0
        df = (CW / 2 + 1.5) / (W / H) / math.tan(math.radians(15))
        M, ex, ey = self.mosaic_T, self.ex, self.ey
        self.keys = [
            (0.0, (ex + 0.5, ey - 0.5, 5.8), (ex, ey, 0), 52),
            (M * 0.22, (ex + 2.0, ey - 1.5, 9.0), (ex - 0.5, ey - 0.5, 0), 50),
            (M * 0.40, (ex + 6, ey - 4, 15), (ex - 1.5, ey - 2.0, 0), 48),
            (M * 0.55, (ex - 5, ey - 8, 22), (ex - 2.5, ey - 6, 0), 46),
            (M * 0.68, (cx - 12, cy - 2, 36), (cx - 1, cy, 0), 42),
            (self.t_flat + 0.5, (cx, cy, df), (cx, cy, 0), 30),
            (M, (cx, cy, df * 0.96), (cx, cy, 0), 30),
        ]

    def cam(self, t):
        K = self.keys
        for a, b in zip(K, K[1:]):
            if a[0] <= t <= b[0]:
                u = (t - a[0]) / (b[0] - a[0])
                u = eio(u) * 0.6 + u * 0.4
                mix = lambda p, q: np.array(p) * (1 - u) + np.array(q) * u
                return mix(a[1], b[1]), mix(a[2], b[2]), a[3] * (1 - u) + b[3] * u
        return np.array(K[-1][1]), np.array(K[-1][2]), K[-1][3]

    def frame(self, t_global):
        if t_global < INTRO_DUR:
            return intro_frame(self.photos, self.sky, t_global)
        t = t_global - INTRO_DUR
        eye, tgt, fov = self.cam(t)
        vp = persp(fov, W / H, 0.3, 800) @ look(eye, tgt)
        self.ms.use()
        self.ctx.clear(0, 0, 0, 0)
        self.ctx.enable(moderngl.DEPTH_TEST)
        p = self.prog
        p["vp"].write(vp.T.tobytes())
        p["t"].value = t
        p["flatk"].value = eio((t - self.t_flat) / 0.75)
        p["tk"].value = sstep(self.t_flat - 1.0, self.t_flat + 0.5, t)
        p["ov"].value = 0.56 * sstep(self.t_flat + 0.35, self.t_flat + 1.6, t)
        p["atlas"].value = 0
        p["targ"].value = 1
        p["raw"].value = 2
        self.ta.use(0)
        self.tt.use(1)
        self.tr.use(2)
        self.vao.render(moderngl.TRIANGLES, instances=CW * CH)
        self.ctx.copy_framebuffer(self.fbo, self.ms)
        rgba = np.frombuffer(self.fbo.color_attachments[0].read(), "u1").reshape(H, W, 4)[::-1].astype("f4")
        a = np.clip(rgba[..., 3:4] / 255 * 4, 0, 1)
        sky = np.roll(self.sky, -int(t * 5), axis=0)
        out = sky * (1 - a) + rgba[..., :3] * a
        fl = sum(math.exp(-max(t - h, 0) / 0.18) * (t >= h) for h in self.hits)
        out = bloom(out * (1 + 0.12 * fl), 195, 22, 0.4 + 0.32 * fl)
        out_u8 = np.clip(out, 0, 255).astype("u1")
        close_k = sstep(self.t_flat + 1.5, self.t_flat + 2.6, t)
        return overlay_closing(out_u8, close_k)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    films_dir = os.path.normpath(os.path.join(here, "..", "films"))
    os.makedirs(films_dir, exist_ok=True)
    ap = argparse.ArgumentParser(description="wrap of 2026: your year, built tile by tile")
    ap.add_argument("--photos", required=True, help="folder with your photos")
    ap.add_argument("--face", required=True, help="target couple collage photo")
    ap.add_argument("--music", help="optional song for beat sync (mp3/wav)")
    ap.add_argument("--seconds", type=float, default=18.0)
    ap.add_argument("--out", default=os.path.join(films_dir, "wrap_of_2026.mp4"))
    ap.add_argument("--still", type=float, help="save one frame at this second instead of the video")
    a = ap.parse_args()

    # Auto detect user supplied song inside wrap-of-2026/ only if --music not passed
    music = a.music
    if not music:
        for ext in ("*.mp3", "*.wav", "*.m4a"):
            hits = glob.glob(os.path.join(here, ext))
            if hits:
                music = hits[0]
                print(f"auto detected music: {music}", flush=True)
                break
    if not music:
        print("no music file supplied; rendering cleanly without audio (152 bpm pacing)", flush=True)

    photos = load_photos(a.photos)
    face = np.asarray(ImageOps.exif_transpose(Image.open(a.face)).convert("RGB"))
    film = Wrap(photos, face, music, a.seconds)

    if a.still is not None:
        Image.fromarray(film.frame(a.still)).save(os.path.join(here, f"still_{a.still}.png"))
        return

    ffmpeg = find_ffmpeg()
    tmp_out = a.out + ".tmp.mp4"
    if os.path.exists(tmp_out):
        os.remove(tmp_out)

    cmd = [ffmpeg, "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
    if music and os.path.exists(music):
        fade_out_start = max(0.0, a.seconds - 1.8)
        cmd += [
            "-i", music, "-map", "0:v", "-map", "1:a",
            "-af", f"afade=t=in:st=0:d=1.2,afade=t=out:st={fade_out_start:.2f}:d=1.8",
            "-c:a", "aac", "-shortest",
        ]
    cmd += ["-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-movflags", "+faststart", tmp_out]

    pipe = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    n = int(a.seconds * FPS)
    poster_idx = int(min(n - 1, round((a.seconds - 1.6) * FPS)))
    poster_path = os.path.join(films_dir, "wrap_2026_poster.jpg")
    for i in range(n):
        fr = film.frame(i / FPS)
        if i == poster_idx:
            Image.fromarray(fr).save(poster_path, quality=92)
            print("saved poster", poster_path, flush=True)
        pipe.stdin.write(fr.tobytes())
        if i % 60 == 0 or i == n - 1:
            print(f"frame {i + 1}/{n}", flush=True)
    pipe.stdin.close()
    rc = pipe.wait()
    if rc != 0:
        raise SystemExit(f"ffmpeg exited with status {rc}")
    os.replace(tmp_out, a.out)
    print(f"saved {a.out} ({os.path.getsize(a.out) / 1024 / 1024:.2f} MB)", flush=True)


if __name__ == "__main__":
    main()
