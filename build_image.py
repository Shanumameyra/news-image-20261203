#!/usr/bin/env python3
"""Build entry.png for make.fun news-image-20261203.

Draws a 1024x1024 newspaper-style front page summing up Thursday
3 December 2026 in five stories, using Pillow + DejaVu fonts only.
Everything is drawn programmatically (no copied photos/artwork), so the
output is deterministic: same script -> same bytes.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

NAVY = (20, 33, 61)
NAVY_DARK = (13, 24, 46)
GOLD = (217, 164, 65)
RED = (155, 34, 38)
CREAM = (247, 243, 234)
PAPER = (252, 250, 244)
INK = (24, 28, 38)
GREY = (90, 96, 110)
WHITE = (255, 255, 255)
BLUE = (46, 110, 166)
TEAL = (42, 157, 143)
SLATE = (31, 42, 68)
CHARCOAL = (38, 38, 44)
ORANGE = (232, 126, 40)
YELLOW = (244, 196, 66)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(d, lines, x, y, fnt, fill, leading):
    for line in lines:
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def kicker(d, x, y, text, fill=GOLD, size=21):
    d.text((x, y), text, font=font(SANS_B, size), fill=fill)


def skyline(d, x0, y_base, x1, color):
    """Simple city silhouette with lit windows."""
    import random
    rng = random.Random(20261203)
    x = x0
    while x < x1:
        bw = rng.randint(34, 66)
        bh = rng.randint(24, 58)
        d.rectangle([x, y_base - bh, min(x + bw, x1), y_base], fill=color)
        for _ in range(bw * bh // 260):
            wx = rng.randint(x + 4, max(x + 5, x + bw - 8))
            wy = rng.randint(y_base - bh + 5, y_base - 8)
            d.rectangle([wx, wy, wx + 3, wy + 4], fill=(244, 196, 66))
        x += bw + rng.randint(2, 10)


def starburst(d, cx, cy, r, fill):
    import math
    pts = []
    for i in range(24):
        ang = math.pi * i / 12
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=fill)


def chart_icon(d, x, y, w, h, color):
    pts = [(x, y + h), (x + w * 0.25, y + h * 0.72), (x + w * 0.45, y + h * 0.8),
           (x + w * 0.65, y + h * 0.45), (x + w * 0.85, y + h * 0.5),
           (x + w, y + h * 0.12)]
    d.line(pts, fill=color, width=7, joint="curve")
    d.polygon([(x + w, y + h * 0.12), (x + w - 16, y + h * 0.12 + 2),
               (x + w - 2, y + h * 0.12 + 16)], fill=color)
    for px, py in pts[1:-1]:
        d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=color)


def clapper_icon(d, x, y, w, h):
    d.rounded_rectangle([x, y + 22, x + w, y + h], radius=8, fill=(20, 20, 26))
    d.polygon([(x, y + 22), (x + w, y + 22), (x + w, y), (x, y)], fill=(20, 20, 26))
    for i in range(5):
        sx = x + i * (w // 5)
        d.polygon([(sx, y + 22), (sx + 18, y + 22), (sx + 34, y),
                   (sx + 16, y)], fill=WHITE)
    d.ellipse([x + 16, y + 44, x + 34, y + 62], outline=WHITE, width=3)
    d.line([x + 44, y + 53, x + w - 16, y + 53], fill=WHITE, width=3)


def train_icon(d, x, y, w, h):
    d.rounded_rectangle([x, y, x + w, y + h], radius=12, fill=WHITE)
    d.rounded_rectangle([x, y, x + w, y + 26], radius=12, fill=(200, 40, 48))
    d.rectangle([x, y + 13, x + w, y + 26], fill=(200, 40, 48))
    for i in range(4):
        wx = x + 14 + i * ((w - 28) // 4)
        d.rectangle([wx, y + 40, wx + 26, y + 66], fill=NAVY)
    d.ellipse([x + 18, y + h - 16, x + 38, y + h + 4], fill=NAVY)
    d.ellipse([x + w - 38, y + h - 16, x + w - 18, y + h + 4], fill=NAVY)
    d.line([x - 8, y + h + 14, x + w + 8, y + h + 14], fill=WHITE, width=4)


def globe_icon(d, cx, cy, r):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=WHITE, width=4)
    d.ellipse([cx - r * 0.55, cy - r, cx + r * 0.55, cy + r], outline=WHITE, width=3)
    d.line([cx - r, cy, cx + r, cy], fill=WHITE, width=3)
    d.arc([cx - r, cy - r * 0.45, cx + r, cy + r * 0.45], 0, 360, fill=WHITE, width=3)
    d.arc([cx - r, cy + r * 0.25, cx + r, cy + r * 1.35], 180, 360, fill=WHITE, width=3)


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # ---- Masthead ----
    d.rectangle([0, 0, W, 168], fill=NAVY)
    d.rectangle([0, 168, W, 172], fill=GOLD)
    d.text((28, 22), "T H E   W O R L D   I N   O N E   D A Y",
           font=font(SANS_B, 22), fill=GOLD)
    d.text((26, 56), "THURSDAY 3 DECEMBER 2026",
           font=font(SERIF_B, 52), fill=WHITE)
    d.text((28, 124), "Five stories that defined the day  —  from Kyiv to Beijing",
           font=font(SANS, 23), fill=(205, 210, 222))

    # ---- Hero: Kyiv strikes ----
    hx0, hy0, hx1, hy1 = 28, 192, 996, 470
    d.rounded_rectangle([hx0, hy0, hx1, hy1], radius=10, fill=SLATE)
    skyline(d, hx0 + 10, hy1 - 8, hx1 - 10, NAVY_DARK)
    starburst(d, 880, 268, 62, ORANGE)
    starburst(d, 880, 268, 38, YELLOW)
    starburst(d, 760, 300, 30, (200, 90, 40))
    d.ellipse([700, 330, 760, 372], fill=(120, 124, 132))
    d.ellipse([830, 340, 900, 388], fill=(120, 124, 132))
    kicker(d, hx0 + 26, hy0 + 22, "KYIV  •  WAR IN UKRAINE")
    d.text((hx0 + 26, hy0 + 52), "RUSSIAN STRIKES KILL 25",
           font=font(SANS_B, 46), fill=WHITE)
    d.text((hx0 + 26, hy0 + 104), "ACROSS UKRAINE",
           font=font(SANS_B, 46), fill=WHITE)
    sub = wrap(d, "German embassy in Kyiv damaged as drones hit the capital. "
                  "Rubio warns the war risks spreading beyond Ukraine.",
               font(SANS, 24), hx1 - hx0 - 52)
    draw_lines(d, sub, hx0 + 26, hy0 + 168, font(SANS, 24),
               (215, 220, 232), 32)

    # ---- Row 2 ----
    ry0, ry1 = 490, 700
    # Buffett (left, cream card)
    d.rounded_rectangle([28, ry0, 502, ry1], radius=10, fill=PAPER,
                        outline=(210, 204, 188), width=2)
    kicker(d, 52, ry0 + 18, "OMAHA  •  BUSINESS", fill=(150, 105, 20))
    d.text((52, ry0 + 48), "Buffett dies at 96",
           font=font(SANS_B, 37), fill=INK)
    sub = wrap(d, "The \u201cOracle of Omaha\u201d built Berkshire Hathaway "
                  "into a $1.2 trillion empire.",
               font(SANS, 22), 502 - 52 - 170)
    draw_lines(d, sub, 52, ry0 + 100, font(SANS, 22), (58, 62, 76), 29)
    chart_icon(d, 350, ry0 + 108, 120, 78, GOLD)
    # Caine (right, charcoal card)
    d.rounded_rectangle([522, ry0, 996, ry1], radius=10, fill=CHARCOAL)
    kicker(d, 548, ry0 + 18, "LONDON  •  CULTURE")
    d.text((548, ry0 + 48), "Michael Caine dies at 93",
           font=font(SANS_B, 30), fill=WHITE)
    sub = wrap(d, "Two-time Oscar winner, star of more than 130 films "
                  "over eight decades.",
               font(SANS, 22), 996 - 548 - 170)
    draw_lines(d, sub, 548, ry0 + 100, font(SANS, 22),
               (205, 208, 216), 29)
    clapper_icon(d, 850, ry0 + 108, 118, 78)

    # ---- Row 3 ----
    ry0, ry1 = 720, 930
    # Kim in Beijing (left, red card)
    d.rounded_rectangle([28, ry0, 502, ry1], radius=10, fill=RED)
    kicker(d, 52, ry0 + 18, "BEIJING  •  ASIA", fill=(255, 214, 170))
    d.text((52, ry0 + 48), "Kim's first state visit",
           font=font(SANS_B, 36), fill=WHITE)
    d.text((52, ry0 + 90), "to China",
           font=font(SANS_B, 36), fill=WHITE)
    sub = wrap(d, "North Korea's leader pledges closer ties with Xi.",
               font(SANS, 22), 320)
    draw_lines(d, sub, 52, ry0 + 140, font(SANS, 22),
               (255, 226, 214), 29)
    train_icon(d, 366, ry0 + 158, 116, 38)
    # UN Lebanon report (right, blue card)
    d.rounded_rectangle([522, ry0, 996, ry1], radius=10, fill=BLUE)
    kicker(d, 548, ry0 + 18, "GENEVA  •  MIDDLE EAST", fill=(190, 220, 245))
    d.text((548, ry0 + 48), "UN: Israel committed",
           font=font(SANS_B, 34), fill=WHITE)
    d.text((548, ry0 + 88), "war crimes in Lebanon",
           font=font(SANS_B, 34), fill=WHITE)
    sub = wrap(d, "188-page report finds murder and forcible transfer; "
                  "Hezbollah also cited.",
               font(SANS, 21), 996 - 548 - 120)
    draw_lines(d, sub, 548, ry0 + 128, font(SANS, 21),
               (214, 230, 242), 26)
    globe_icon(d, 930, 895, 26)

    # ---- Ticker ----
    d.rectangle([0, 950, W, 1000], fill=NAVY)
    ticker = ("ALSO:  Mexico shaken by 6.8 quake  \u2022  Pantone \u201cAqua Splash\u201d "
              "is 2027 colour  \u2022  Spotify Wrapped lands")
    tsize = 19
    while d.textlength(ticker, font=font(SANS_B, tsize)) > W - 56 and tsize > 12:
        tsize -= 1
    d.text((28, 963), ticker, font=font(SANS_B, tsize), fill=WHITE)
    d.text((28, 1006), "3 December 2026 — the day in world news",
           font=font(SANS, 15), fill=GREY)

    img.save(OUT, "PNG", optimize=True)
    print("saved", OUT)


if __name__ == "__main__":
    main()
