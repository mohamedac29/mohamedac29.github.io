# -*- coding: utf-8 -*-
"""Generates favicon, apple-touch-icon and the social sharing card."""
import os
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(OUT, "assets")
os.makedirs(ASSETS, exist_ok=True)

SERIF = r"C:\Windows\Fonts\georgia.ttf"
SANS = r"C:\Windows\Fonts\segoeui.ttf"
SANS_B = r"C:\Windows\Fonts\segoeuib.ttf"
SANS_SB = r"C:\Windows\Fonts\segoeuib.ttf"


def tracked(draw, xy, text, font, fill, tracking=0.0):
    """Draw text with letter spacing (tracking in px)."""
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill)
        x += draw.textlength(ch, font=font) + tracking
    return x


def vertical_gradient(size, top, bottom):
    w, h = size
    base = Image.new("RGB", (1, h))
    px = base.load()
    for y in range(h):
        t = y / max(1, h - 1)
        px[0, y] = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
    return base.resize((w, h), Image.BILINEAR)


# ---------------------------------------------------------------- favicon.svg
favicon = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="Mohammed A. M. Elhassan">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#2b4bb5"/>
      <stop offset="1" stop-color="#4338ca"/>
    </linearGradient>
  </defs>
  <rect width="64" height="64" rx="15" fill="url(#g)"/>
  <path d="M18 45V20l9 13 9-13v25" fill="none" stroke="#fff" stroke-width="5"
        stroke-linecap="round" stroke-linejoin="round"/>
</svg>
"""
with open(os.path.join(ASSETS, "favicon.svg"), "w", encoding="utf-8", newline="\n") as f:
    f.write(favicon)

# ------------------------------------------------------------ apple-touch-icon
size = 180
icon = vertical_gradient((size, size), (43, 75, 181), (67, 56, 202)).convert("RGBA")
mask = Image.new("L", (size, size), 0)
ImageDraw.Draw(mask).rounded_rectangle([0, 0, size - 1, size - 1], radius=40, fill=255)
icon.putalpha(mask)
d = ImageDraw.Draw(icon)
s = size / 64.0
points = [(18 * s, 45 * s), (18 * s, 20 * s), (27 * s, 33 * s), (36 * s, 20 * s), (36 * s, 45 * s)]
d.line(points, fill="#ffffff", width=int(5 * s), joint="curve")
for p in points:
    d.ellipse([p[0] - 2.5 * s, p[1] - 2.5 * s, p[0] + 2.5 * s, p[1] + 2.5 * s], fill="#ffffff")
icon.save(os.path.join(ASSETS, "apple-touch-icon.png"), optimize=True)

# ------------------------------------------------------------------ og image
W, H = 1200, 630
card = vertical_gradient((W, H), (13, 20, 38), (23, 37, 84)).convert("RGBA")

# soft light bloom, top right
bloom = Image.new("RGBA", (W, H), (0, 0, 0, 0))
bd = ImageDraw.Draw(bloom)
for i in range(60, 0, -1):
    r = 34 * i
    a = int(1.15 * (60 - i))
    bd.ellipse([W - 120 - r, -160 - r, W - 120 + r, -160 + r], fill=(120, 155, 255, a))
card = Image.alpha_composite(card, bloom.filter(__import__("PIL.ImageFilter", fromlist=["GaussianBlur"]).GaussianBlur(60)))

draw = ImageDraw.Draw(card)
f_kicker = ImageFont.truetype(SANS_SB, 21)
f_name = ImageFont.truetype(SERIF, 92)
f_sub = ImageFont.truetype(SANS, 25)
f_url = ImageFont.truetype(SANS, 21)

M = 88
tracked(draw, (M, 96), "RESEARCHER  ·  XIAMEN XIANYUE HOSPITAL", f_kicker, (150, 172, 226), 2.4)
draw.text((M, 150), "Mohammed A. M.", font=f_name, fill=(248, 250, 255))
draw.text((M, 246), "Elhassan", font=f_name, fill=(248, 250, 255))

draw.rectangle([M, 372, M + 64, 377], fill=(138, 176, 255))
draw.text((M, 408), "Real-time computer vision  ·  medical imaging  ·  animal behaviour",
          font=ImageFont.truetype(SANS, 23), fill=(199, 210, 240))

draw.text((M, H - 92), "mohamedac29.github.io", font=f_url, fill=(146, 164, 208))

card.convert("RGB").save(os.path.join(ASSETS, "og-image.png"), optimize=True)
print("images written to", ASSETS)
