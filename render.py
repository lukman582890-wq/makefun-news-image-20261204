#!/usr/bin/env python3
"""Draw entry.png: one image summing up Friday 4 December 2026's world news.

Newspaper style, 1024x1024, drawn with Pillow. All story text is embedded
below from the day's wire reports (Reuters world summary, Meteo-France,
public news wires, 4 December 2026).
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 40

PAPER = (247, 243, 234)   # #f7f3ea
CARD = (255, 253, 246)    # near-white card
INK = (20, 33, 61)        # #14213d navy
RED = (193, 18, 31)       # #c1121f
GOLD = (201, 162, 39)     # #c9a227
GREY = (90, 88, 80)
SKY = (28, 45, 82)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
REG = os.path.join(FONT_DIR, "DejaVuSans.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap using real text measurements."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_centered(draw, y, text, fnt, fill, spacing=0):
    """Draw text centered on the page; optional extra letter spacing."""
    if spacing:
        total = sum(draw.textlength(ch, font=fnt) + spacing for ch in text) - spacing
        x = (W - total) / 2
        for ch in text:
            draw.text((x, y), ch, font=fnt, fill=fill)
            x += draw.textlength(ch, font=fnt) + spacing
        return total
    w = draw.textlength(text, font=fnt)
    draw.text(((W - w) / 2, y), text, font=fnt, fill=fill)
    return w


# ---------------------------------------------------------------- icons
def icon_chip(d, x, y, s):
    d.rounded_rectangle([x + 8, y + 8, x + s - 8, y + s - 8], radius=6,
                        outline=INK, width=4, fill=(232, 222, 190))
    d.rectangle([x + s // 2 - 9, y + s // 2 - 9, x + s // 2 + 9, y + s // 2 + 9],
                fill=RED)
    for i in range(3):
        px = x + 18 + i * 14
        d.line([(px, y + 2), (px, y + 8)], fill=INK, width=3)
        d.line([(px, y + s - 8), (px, y + s - 2)], fill=INK, width=3)
        py = y + 18 + i * 14
        d.line([(x + 2, py), (x + 8, py)], fill=INK, width=3)
        d.line([(x + s - 8, py), (x + s - 2, py)], fill=INK, width=3)


def icon_shield(d, x, y, s):
    cx, cy = x + s // 2, y + s // 2
    pts = [(cx, y + 4), (x + s - 4, y + 14), (x + s - 6, cy + 12),
           (cx, y + s - 4), (x + 6, cy + 12), (x + 4, y + 14)]
    d.polygon(pts, outline=INK, fill=(232, 222, 190))
    d.line([(cx - 12, cy + 1), (cx - 3, cy + 10), (cx + 13, cy - 11)],
           fill=RED, width=5, joint="curve")


def icon_flags(d, x, y, s):
    d.line([(x + 14, y + 6), (x + 14, y + s - 4)], fill=INK, width=4)
    d.line([(x + s - 14, y + 14), (x + s - 14, y + s - 4)], fill=INK, width=4)
    d.polygon([(x + 14, y + 6), (x + s // 2 + 2, y + 12), (x + 14, y + 20)],
              fill=RED)
    d.polygon([(x + s - 14, y + 14), (x + s // 2 + 6, y + 20),
               (x + s - 14, y + 28)], fill=GOLD)


def icon_thermo(d, x, y, s):
    cx = x + s // 2
    d.rounded_rectangle([cx - 8, y + 6, cx + 8, y + s - 18], radius=8,
                        outline=INK, width=4, fill=(255, 255, 255))
    d.rectangle([cx - 4, y + s // 2, cx + 4, y + s - 22], fill=RED)
    d.ellipse([cx - 15, y + s - 32, cx + 15, y + s - 2], fill=RED,
              outline=INK, width=3)
    for i in range(3):
        ty = y + 14 + i * 10
        d.line([(cx + 8, ty), (cx + 16, ty)], fill=INK, width=3)


def icon_gavel(d, x, y, s):
    d.rounded_rectangle([x + 8, y + 14, x + s - 8, y + 30], radius=5, fill=INK)
    d.line([(x + s // 2, y + 30), (x + s // 2 - 12, y + s - 16)],
           fill=INK, width=6)
    d.rounded_rectangle([x + 12, y + s - 18, x + s - 12, y + s - 8],
                        radius=4, fill=GOLD)


def draw_skyline(d, x0, y0, x1, y1):
    """Simple dark skyline silhouette along the bottom of the lead panel."""
    d.rectangle([x0, y0, x1, y1], fill=SKY)
    import random
    rng = random.Random(4)
    bx = x0
    while bx < x1 - 10:
        bw = rng.randint(28, 62)
        bh = rng.randint(18, y1 - y0 - 6)
        top = y1 - bh
        d.rectangle([bx, top, min(bx + bw, x1), y1], fill=INK)
        # lit windows
        for wy in range(top + 6, y1 - 6, 12):
            for wx in range(bx + 5, min(bx + bw, x1) - 5, 12):
                if rng.random() < 0.35:
                    d.rectangle([wx, wy, wx + 4, wy + 5], fill=GOLD)
        bx += bw + rng.randint(2, 8)
    # red flash mark over one building
    d.ellipse([x0 + 640, y1 - 58, x0 + 664, y1 - 34], fill=RED)


# ---------------------------------------------------------------- stories
LEAD = {
    "tag": "EUROPE  ·  UKRAINE WAR",
    "headline": "Russian strike hits Kyiv mall — 4 killed",
    "summary": ("A Russian strike on a Kyiv shopping mall killed four people "
                "on Thursday, after days of heavy attacks on the capital."),
}

CARDS = [
    {"tag": "TECH  ·  US–CHINA", "icon": icon_chip,
     "headline": "Senators grill Nvidia chief over China chips",
     "summary": ("US senators grilled Nvidia CEO Jensen Huang over chips "
                 "reaching China.")},
    {"tag": "AMERICAS  ·  SECURITY", "icon": icon_shield,
     "headline": "Haiti, El Salvador forces retake gang-held base",
     "summary": ("Haitian and Salvadoran troops retook a power plant and "
                 "coast-guard HQ.")},
    {"tag": "ASIA  ·  DIPLOMACY", "icon": icon_flags,
     "headline": "Kim returns home after first state visit to China",
     "summary": ("Kim Jong Un flew home Friday, saying ties with China "
                 "reached a new stage.")},
    {"tag": "CLIMATE  ·  EUROPE", "icon": icon_thermo,
     "headline": "France records its hottest year ever",
     "summary": ("France logged its hottest year on record in 2026, "
                 "averaging 15°C.")},
    {"tag": "ASIA  ·  POLITICS", "icon": icon_gavel,
     "headline": "Philippine VP Duterte to testify at impeachment trial",
     "summary": ("VP Sara Duterte is expected to take the stand Friday to refute "
                 "claims of unexplained wealth.")},
]


def draw_card(d, x0, y0, x1, y1, story):
    d.rounded_rectangle([x0, y0, x1, y1], radius=10, fill=CARD,
                        outline=INK, width=2)
    d.line([(x0 + 14, y0 + 46), (x1 - 14, y0 + 46)], fill=GOLD, width=2)
    tag_f = font(BOLD, 19)
    d.text((x0 + 16, y0 + 14), story["tag"], font=tag_f, fill=RED)
    icon = story["icon"]
    icon(d, x1 - 78, y0 + 56, 64)
    head_f = font(BOLD, 30)
    max_w = (x1 - x0) - 32 - 78
    lines = wrap(d, story["headline"], head_f, max_w)
    y = y0 + 56
    for ln in lines[:2]:
        d.text((x0 + 16, y), ln, font=head_f, fill=INK)
        y += 36
    sum_f = font(REG, 21)
    max_sw = (x1 - x0) - 32
    slines = wrap(d, story["summary"], sum_f, max_sw)
    y = y0 + 56 + 2 * 36 + 6
    for ln in slines[:2]:
        d.text((x0 + 16, y), ln, font=sum_f, fill=INK)
        y += 27


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead
    draw_centered(d, 30, "THE WORLD IN ONE DAY", font(BOLD, 30), RED, spacing=6)
    date_size = 72
    date_f = font(BOLD, date_size)
    while d.textlength("FRIDAY, 4 DECEMBER 2026", font=date_f) > W - 2 * MARGIN \
            and date_size > 40:
        date_size -= 2
        date_f = font(BOLD, date_size)
    draw_centered(d, 66, "FRIDAY, 4 DECEMBER 2026", date_f, INK)
    d.line([(MARGIN, 158), (W - MARGIN, 158)], fill=INK, width=4)
    d.line([(MARGIN, 166), (W - MARGIN, 166)], fill=GOLD, width=2)

    # ---- lead story panel
    lx0, ly0, lx1, ly1 = MARGIN, 184, W - MARGIN, 428
    d.rounded_rectangle([lx0, ly0, lx1, ly1], radius=10, fill=CARD,
                        outline=INK, width=2)
    d.text((lx0 + 20, ly0 + 14), LEAD["tag"], font=font(BOLD, 22), fill=RED)
    head_f = font(BOLD, 40)
    lines = wrap(d, LEAD["headline"], head_f, (lx1 - lx0) - 40)
    y = ly0 + 48
    for ln in lines:
        d.text((lx0 + 20, y), ln, font=head_f, fill=INK)
        y += 50
    sum_f = font(REG, 22)
    slines = wrap(d, LEAD["summary"], sum_f, (lx1 - lx0) - 40)
    y += 4
    for ln in slines:
        d.text((lx0 + 20, y), ln, font=sum_f, fill=INK)
        y += 29
    draw_skyline(d, lx0 + 2, ly1 - 44, lx1 - 2, ly1 - 2)

    # ---- four cards in a 2x2 grid
    cw = (W - 2 * MARGIN - 16) // 2
    rows = [(440, 632), (646, 838)]
    positions = [(MARGIN, rows[0][0]), (MARGIN + cw + 16, rows[0][0]),
                 (MARGIN, rows[1][0]), (MARGIN + cw + 16, rows[1][0])]
    for (cx, cy), story in zip(positions, CARDS[:4]):
        draw_card(d, cx, cy, cx + cw, cy + 194, story)

    # ---- fifth story as a full-width card
    fx0, fy0, fx1, fy1 = MARGIN, 852, W - MARGIN, 972
    story = CARDS[4]
    d.rounded_rectangle([fx0, fy0, fx1, fy1], radius=10, fill=CARD,
                        outline=INK, width=2)
    story["icon"](d, fx0 + 18, fy0 + 26, 68)
    tx = fx0 + 104
    d.text((tx, fy0 + 12), story["tag"], font=font(BOLD, 19), fill=RED)
    head_f = font(BOLD, 29)
    hlines = wrap(d, story["headline"], head_f, (fx1 - tx) - 16)
    y = fy0 + 38
    for ln in hlines[:1]:
        d.text((tx, y), ln, font=head_f, fill=INK)
        y += 35
    sum_f = font(REG, 20)
    slines = wrap(d, story["summary"], sum_f, (fx1 - tx) - 16)
    for ln in slines[:2]:
        d.text((tx, y), ln, font=sum_f, fill=INK)
        y += 25

    # ---- footer
    foot_f = font(REG, 17)
    draw_centered(d, 984, "Sources: Reuters, Meteo-France, public news wires — 4 December 2026",
                  foot_f, GREY)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, img.size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
