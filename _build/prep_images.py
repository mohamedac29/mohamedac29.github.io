# -*- coding: utf-8 -*-
"""Prepare publication figures and the portrait for the web."""
import os
from PIL import Image, ImageFilter, ImageDraw
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "assets")
FIG = os.path.join(A, "figures")
os.makedirs(FIG, exist_ok=True)

MAXW = 1500


def save_jpg(im, path, quality=84):
    im = im.convert("RGB")
    im.save(path, "JPEG", quality=quality, optimize=True, progressive=True)
    print("%-40s %s %dx%d %d KB" % (os.path.basename(path), im.mode, im.size[0], im.size[1],
                                    os.path.getsize(path) // 1024))


def fit(im, maxw=MAXW):
    w, h = im.size
    if w <= maxw:
        return im
    return im.resize((maxw, round(h * maxw / w)), Image.LANCZOS)


# --- publication figures ---------------------------------------------------
jobs = [
    (r"F:\github\assets\CSNet\CSNet.png", "csnet.jpg"),
    (r"F:\github\assets\P2AT\P2AT.jpg", "p2at.jpg"),
    (r"F:\github\assets\TSP_Fusion.jpg", "tspfusion.jpg"),
    (r"F:\github\assets\SFGNet.jpg", "sfgnet.jpg"),
]
for src, dst in jobs:
    im = Image.open(src)
    if im.mode == "CMYK":
        im = im.convert("RGB")
    if im.mode == "RGBA":
        bg = Image.new("RGB", im.size, (255, 255, 255))
        bg.paste(im, mask=im.split()[-1])
        im = bg
    im = fit(im).convert("RGB")
    save_jpg(im, os.path.join(FIG, dst))

# --- portrait --------------------------------------------------------------
src = Image.open(os.path.join(A, "Mohammed.png")).convert("RGB")
arr = np.asarray(src).astype(int)
R, G, B = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2]

redness = R - np.maximum(G, B)
bg_mask = (redness > 45) & (R > 100)          # flat red backdrop
subject = Image.fromarray((~bg_mask * 255).astype("uint8"), "L")

# pull the subject edge in a little so the white fringe around the hair goes too
subject = subject.filter(ImageFilter.MinFilter(7))
subject = subject.filter(ImageFilter.GaussianBlur(1.2))

w, h = src.size
grad = Image.new("RGB", (w, h))
d = ImageDraw.Draw(grad)
top, bottom = (26, 38, 74), (37, 61, 138)      # site navy → royal blue
for y in range(h):
    t = y / max(1, h - 1)
    d.line([(0, y), (w, y)], fill=tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3)))

composite = Image.composite(src, grad, subject)

# crop to 4:5 around the face, then resize for the card
cw, ch = w, int(w * 5 / 4)
if ch > h:
    cw, ch = int(h * 4 / 5), h
left = (w - cw) // 2
top_y = max(0, int(h * 0.02))
composite = composite.crop((left, top_y, left + cw, top_y + ch)).resize((640, 800), Image.LANCZOS)
save_jpg(composite, os.path.join(A, "profile.jpg"), quality=88)

# keep an untouched red-background version for comparison
plain = src.crop((left, top_y, left + cw, top_y + ch)).resize((640, 800), Image.LANCZOS)
save_jpg(plain, os.path.join(ROOT, "_preview", "portrait-red.jpg"), quality=88)
