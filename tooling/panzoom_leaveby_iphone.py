"""Pan-and-zoom clips from real Leave By iPhone screenshots (leaveby-13, leaveby-14).
Usage: python panzoom.py <src_dir> <out_dir>
"""
import math, subprocess, sys
from pathlib import Path
from PIL import Image, ImageFilter
import imageio_ffmpeg

SRC, OUT = Path(sys.argv[1]), Path(sys.argv[2])
OUT.mkdir(parents=True, exist_ok=True)
W, H, FPS = 1080, 1920, 30
PAD = 1200

def blurred(img, boxes):
    img = img.convert("RGB")
    for b in boxes:
        region = img.crop(b).filter(ImageFilter.GaussianBlur(16))
        img.paste(region, b[:2])
    return img

def padded(img):
    bg = img.getpixel((20, 300))
    canvas = Image.new("RGB", (img.width + 2 * PAD, img.height + 2 * PAD), bg)
    canvas.paste(img, (PAD, PAD))
    return canvas

def ease(t):
    return 0.5 - 0.5 * math.cos(math.pi * t)

def render(name, img, keys):
    """keys: list of (time_s, cx, cy, w) in source coords; holds between equal keys."""
    canvas = padded(img)
    total = keys[-1][0]
    n = int(round(total * FPS))
    ff = imageio_ffmpeg.get_ffmpeg_exe()
    out = OUT / f"{name}.mp4"
    p = subprocess.Popen([ff, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264",
                          "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "slow",
                          "-movflags", "+faststart", str(out)], stdin=subprocess.PIPE)
    for i in range(n):
        t = i / FPS
        for (t0, *a), (t1, *b) in zip(keys, keys[1:]):
            if t0 <= t <= t1:
                k = ease((t - t0) / (t1 - t0)) if t1 > t0 else 0
                cx, cy, w = (x + (y - x) * k for x, y in zip(a, b))
                break
        h = w * H / W
        box = (cx - w / 2 + PAD, cy - h / 2 + PAD, cx + w / 2 + PAD, cy + h / 2 + PAD)
        frame = canvas.resize((W, H), Image.BICUBIC, box=box, reducing_gap=2.0)
        p.stdin.write(frame.tobytes())
    p.stdin.close(); p.wait()
    print(out, n / FPS, "s")

FULL = (660, 1434, 1614)

today = blurred(Image.open(SRC / "iphone-01-today.png"),
                [(120, 1312, 760, 1376), (120, 1372, 395, 1434), (150, 2150, 990, 2218)])
render("leaveby-13-today-chained", today, [
    (0.0, *FULL), (1.2, *FULL),
    (3.0, 660, 1150, 1240), (5.6, 660, 1150, 1240),      # 53 min to go, On track, Leave at 4:23 PM
    (7.6, 660, 1766, 1240), (10.4, 660, 1766, 1240),     # Team lunch: Leave 6:03 PM from Client strategy session
    (11.8, *FULL), (12.6, *FULL),
])

detail = blurred(Image.open(SRC / "iphone-02-how-we-got-there.png"),
                 [(55, 450, 940, 512)])
render("leaveby-14-how-we-got-there", detail, [
    (0.0, *FULL), (1.2, *FULL),
    (3.0, 660, 1150, 1240), (5.6, 660, 1150, 1240),      # LEAVE BY 6:03 PM, chained, first rows
    (7.6, 660, 1766, 1240), (10.4, 660, 1766, 1240),     # HOW WE GOT THERE rows to Total lead time 22 min
    (11.8, *FULL), (12.6, *FULL),
])
