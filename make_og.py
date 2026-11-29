#!/usr/bin/env python3
"""make_og.py — og.png 1200x630 share card for NAWA (Hallandale Beach FL).
After-dark indigo field with a lantern-glow radial under the wordmark, the
chochin lantern line mark (ribbed body + caps + cord + gold spark — same motifs
as the on-site SVG) above, a small-caps subline, and a vermilion noren rail with
hanging panels along the bottom. Shop identity only — no builder tokens. Hard fit
assertions."""
import os, math
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "public", "og.png")

W, H = 1200, 630
INDIGO = (18, 26, 43)
INDIGO2 = (22, 33, 58)
WASHI = (245, 241, 232)
GOLD = (201, 162, 75)
GOLD3 = (226, 194, 117)
VERM = (194, 69, 45)

def SERIF(size):
    cands = [
        "/System/Library/Fonts/Supplemental/Iowan Old Style Bold.ttf",
        "/System/Library/Fonts/Supplemental/Georgia Bold.ttf",
        "/System/Library/Fonts/Times.ttc",
    ]
    for c in cands:
        if os.path.exists(c):
            try:
                return ImageFont.truetype(c, size)
            except OSError:
                continue
    return ImageFont.load_default()

def SANS(size):
    cands = [
        "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
        "/System/Library/Fonts/Supplemental/Helvetica Bold.ttf",
    ]
    for c in cands:
        if os.path.exists(c):
            try:
                return ImageFont.truetype(c, size)
            except OSError:
                continue
    return ImageFont.load_default()

img = Image.new("RGB", (W, H), INDIGO)
dr = ImageDraw.Draw(img)

# vertical indigo gradient
for y in range(H):
    t = y / max(1, H - 1)
    r = int(INDIGO[0] + (INDIGO2[0] - INDIGO[0]) * t)
    g = int(INDIGO[1] + (INDIGO2[1] - INDIGO[1]) * t)
    b = int(INDIGO[2] + (INDIGO2[2] - INDIGO[2]) * t)
    dr.line([(0, y), (W, y)], fill=(r, g, b))

# lantern glow centered under the wordmark line
GX, GY, GR = W // 2, 400, 540
for y in range(H):
    dy = y - GY
    if abs(dy) > GR:
        continue
    rowfall = (1 - (dy / GR) ** 2) ** 1.4
    span = int(GR * 1.55 * rowfall)
    xa, xb = max(0, GX - span), min(W, GX + span)
    for x in range(xa, xb):
        dx = (x - GX) / span if span else 1
        f = rowfall * (1 - dx * dx) ** 1.6
        if f <= 0.01:
            continue
        base = img.getpixel((x, y))
        nr = int(min(255, base[0] + (GOLD3[0] - base[0]) * f * 0.30))
        ng = int(min(255, base[1] + (GOLD3[1] - base[1]) * f * 0.24))
        nb = int(min(255, base[2] + (GOLD3[2] - base[2]) * f * 0.16))
        img.putpixel((x, y), (nr, ng, nb))

dr = ImageDraw.Draw(img)

def lantern(cx_unit, cy_mid, s):
    """Draw the chochin lantern in the 44x48 mark grid mapped so unit (22, 23.5)
    — the belly center — lands at (cx_unit, cy_mid); s = px per unit."""
    col = GOLD
    lw = max(3, int(2.2 * s))
    def m(x, y):
        return (cx_unit + (x - 22) * s, cy_mid + (y - 23.5) * s)
    # hanging cord
    a = m(22, 1.5); b = m(22, 8)
    dr.line([a, b], fill=col, width=max(2, int(1.8 * s)))
    # top cap
    a = m(15, 9.5); b = m(29, 9.5)
    dr.line([a, b], fill=col, width=lw)
    # ribbed body ellipse
    x0, y0 = m(8.5, 11); x1, y1 = m(35.5, 36)
    dr.ellipse([x0, y0, x1, y1], outline=col, width=lw)
    # three belly ribs (fainter)
    ribw = max(2, int(1.5 * s))
    for yy in (18.5, 23.5, 28.5):
        half = 13.5 * math.sqrt(max(0.0, 1 - ((yy - 23.5) / 12.5) ** 2))
        a = m(22 - half, yy); b = m(22 + half, yy)
        dr.line([a, b], fill=(160, 128, 62), width=ribw)
    # bottom cap
    a = m(15, 36.5); b = m(29, 36.5)
    dr.line([a, b], fill=col, width=lw)
    # tassel line
    a = m(22, 37.5); b = m(22, 44)
    dr.line([a, b], fill=col, width=max(2, int(1.8 * s)))
    # gold spark at the right (same coords as the SVG mark)
    star = [m(x, y) for x, y in [
        (38, 12.5), (39.2, 15.4), (42.1, 16.6), (39.2, 17.8),
        (38, 20.7), (36.8, 17.8), (33.9, 16.6), (36.8, 15.4)]]
    star.append(star[0])
    dr.polygon(star, fill=GOLD3)

lantern(W // 2, 168, 3.9)

# wordmark — hard fit
WORD = "NAWA"
size = 210
while size > 80:
    f = SERIF(size)
    bb = dr.textbbox((0, 0), WORD, font=f)
    tw = bb[2] - bb[0]
    if tw <= W - 360:
        break
    size -= 8
assert tw <= W - 360, f"wordmark {tw}px does not fit"
# letterspaced by drawing glyph runs apart for the wide-tracking look
def spaced_text(dr, pos_x, pos_y, text, font, fill, extra_px):
    x = pos_x
    for ch in text:
        bb = dr.textbbox((0, 0), ch, font=font)
        cw = bb[2] - bb[0]
        dr.text((x - bb[0], pos_y), ch, font=font, fill=fill)
        adv = font.getlength(ch) if hasattr(font, "getlength") else cw
        x += adv + extra_px
    return x
letter_extra = 26
tw_total = 0
for ch in WORD:
    tw_total += (dr.textbbox((0,0), ch, font=f)[2]-dr.textbbox((0,0), ch, font=f)[0])
tw_total += letter_extra * (len(WORD) - 1) + 4 * len(WORD)  # advance padding estimate
assert tw_total <= W - 120, f"letterspaced wordmark {tw_total}px does not fit"
spaced_text(dr, (W - tw_total) // 2, 280, WORD, f, WASHI, letter_extra)

# subline — hard fit shrink
SUB = "A KOSHER JAPANESE IZAKAYA \u00b7 ATLANTIC VILLAGE \u00b7 HALLANDALE BEACH, FL \u00b7 OPENS DEC 1, 2026"
ss = 33
while ss > 18:
    fs = SANS(ss)
    bb2 = dr.textbbox((0, 0), SUB, font=fs)
    sw = bb2[2] - bb2[0]
    if sw <= W - 160:
        break
    ss -= 2
assert sw <= W - 160, f"subline {sw}px does not fit"
dr.text(((W - sw) // 2 - bb2[0], 280 + (bb[3] - bb[1]) + 52), SUB, font=fs, fill=GOLD3)

# noren rail + hanging panels along the bottom (echoes the on-site noren band)
rail_y = 545
dr.line([(110, rail_y), (W - 110, rail_y)], fill=GOLD, width=3)
panels = [
    (255, 365, 44), (378, 518, 40), (531, 669, 44), (682, 822, 40), (835, 945, 44),
]
for px0, px1, drop in panels:
    dr.rounded_rectangle([px0, rail_y, px1, rail_y + 44 + drop], radius=10, fill=INDIGO2)
    mid = (px0 + px1) // 2
    dr.line([(px0 + 28, rail_y + 6), (px0 + 28, rail_y + 30)], fill=WASHI, width=2)
    dr.line([(px1 - 28, rail_y + 6), (px1 - 28, rail_y + 30)], fill=WASHI, width=2)

img.save(OUT, "PNG", optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "bytes", img.size)
