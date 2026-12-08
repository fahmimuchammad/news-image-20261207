#!/usr/bin/env python3
"""Build the 7 December 2026 world-news infographic (1024x1024 PNG).

Draws a clean news infographic with PIL only: title band plus six story
cards, each with a tag, a punchy headline, a one-line subline and a small
flat vector icon drawn from shapes. No network, no randomness.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (11, 18, 32)        # dark navy canvas
CARD = (255, 255, 255)   # white cards
INK = (17, 24, 39)       # headline ink
SUB = (75, 85, 99)       # subline grey
YELLOW = (255, 210, 31)  # title accent
ICON_BG = (238, 242, 247)

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap to a max pixel width."""
    words = text.split()
    lines = []
    cur = ""
    for w in words:
        test = (cur + " " + w).strip()
        if draw.textlength(test, font=fnt) <= max_w:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


# ---------------- icons (drawn in a 72x72 box centred on cx, cy) ----------------

def icon_gov(d, cx, cy, c):
    # parliament building: triangular roof, three columns, base
    d.polygon([(cx - 28, cy - 6), (cx + 28, cy - 6), (cx, cy - 24)], fill=c)
    for x0 in (cx - 20, cx - 3, cx + 14):
        d.rectangle([x0, cy - 4, x0 + 6, cy + 14], fill=c)
    d.rectangle([cx - 28, cy + 14, cx + 28, cy + 22], fill=c)


def icon_dome(d, cx, cy, c):
    # capitol dome with spire
    d.line([cx, cy - 30, cx, cy - 38], fill=c, width=3)
    d.ellipse([cx - 3, cy - 42, cx + 3, cy - 36], fill=c)
    d.pieslice([cx - 24, cy - 30, cx + 24, cy + 8], 180, 360, fill=c)
    d.rectangle([cx - 24, cy - 4, cx + 24, cy + 10], fill=c)
    d.rectangle([cx - 28, cy + 10, cx + 28, cy + 20], fill=c)


def icon_tanker(d, cx, cy, c):
    # oil tanker with flames rising from the deck
    d.polygon([(cx - 14, cy - 10), (cx - 11, cy - 24), (cx - 8, cy - 10)],
              fill=(220, 38, 38))
    d.polygon([(cx + 6, cy - 10), (cx + 9, cy - 26), (cx + 12, cy - 10)],
              fill=(234, 88, 12))
    d.rectangle([cx - 18, cy - 10, cx - 6, cy - 2], fill=c)
    d.rectangle([cx + 4, cy - 10, cx + 16, cy - 2], fill=c)
    d.rectangle([cx - 24, cy - 2, cx + 24, cy + 8], fill=c)
    d.polygon([(cx - 30, cy + 8), (cx + 30, cy + 8),
               (cx + 22, cy + 22), (cx - 22, cy + 22)], fill=c)


def icon_missile(d, cx, cy, c):
    # vertical missile with fins and exhaust flame
    d.polygon([(cx - 8, cy - 22), (cx + 8, cy - 22), (cx, cy - 36)], fill=c)
    d.rectangle([cx - 8, cy - 22, cx + 8, cy + 12], fill=c)
    d.polygon([(cx - 8, cy + 12), (cx - 18, cy + 22), (cx - 8, cy + 18)], fill=c)
    d.polygon([(cx + 8, cy + 12), (cx + 18, cy + 22), (cx + 8, cy + 18)], fill=c)
    d.polygon([(cx - 5, cy + 20), (cx + 5, cy + 20), (cx, cy + 30)],
              fill=(234, 88, 12))


def icon_asteroid(d, cx, cy, c):
    # cratered asteroid with an orbit ring
    d.ellipse([cx - 32, cy - 20, cx + 32, cy + 20],
              outline=(180, 190, 210), width=2)
    d.ellipse([cx - 20, cy - 18, cx + 20, cy + 18], fill=c)
    dark = tuple(max(0, v - 40) for v in c)
    d.ellipse([cx - 12, cy - 8, cx - 2, cy + 2], fill=dark)
    d.ellipse([cx + 4, cy + 4, cx + 12, cy + 12], fill=dark)
    d.ellipse([cx - 4, cy - 16, cx + 4, cy - 8], fill=dark)


def icon_pin(d, cx, cy, c):
    # map pin
    d.ellipse([cx - 16, cy - 24, cx + 16, cy + 8], fill=c)
    d.polygon([(cx - 16, cy + 2), (cx + 16, cy + 2), (cx, cy + 28)], fill=c)
    d.ellipse([cx - 7, cy - 15, cx + 7, cy - 1], fill=(255, 255, 255))


# ---------------- stories ----------------
# (tag, headline, subline, accent colour, icon function)
STORIES = [
    ("ISRAEL", "Eisenkot Unites the Opposition",
     "A confidence vote could end Netanyahu's 19-year rule",
     (37, 99, 235), icon_gov),
    ("USA", "Trump: Troops Home If Shutdown",
     "Warns Ukraine aid stops if funding lapses Friday",
     (220, 38, 38), icon_dome),
    ("HORMUZ", "Three Tankers Ablaze in Strait",
     "Iran says the ships hit naval mines in the strait",
     (234, 88, 12), icon_tanker),
    ("UKRAINE", "Zelenskyy Wins Storm Shadows",
     "London pledges missiles as Russia strikes Kharkiv",
     (202, 138, 4), icon_missile),
    ("CHINA", "China Grabs Asteroid Sample",
     "Tianwen-2 makes China the third nation to do it",
     (124, 58, 237), icon_asteroid),
    ("PAPUA", "Papua Unrest Leaves 62 Dead",
     "11,000 displaced as civilians are flown to safety",
     (22, 163, 74), icon_pin),
]


def draw_card(d, x, y, w, h, tag, head, sub, accent, icon_fn):
    d.rounded_rectangle([x, y, x + w, y + h], radius=14, fill=CARD)
    # left accent bar
    d.rectangle([x, y + 14, x + 8, y + h - 14], fill=accent)

    # tag pill
    f_tag = font(BOLD, 19)
    tw = d.textlength(tag, font=f_tag)
    pw = int(tw) + 24
    ph = 32
    px, py = x + 22, y + 18
    d.rounded_rectangle([px, py, px + pw, py + ph], radius=16, fill=accent)
    d.text((px + pw // 2, py + ph // 2), tag, font=f_tag,
           fill=(255, 255, 255), anchor="mm")

    # icon in a light circle, top-right
    icx, icy = x + w - 58, y + 54
    d.ellipse([icx - 36, icy - 36, icx + 36, icy + 36], fill=ICON_BG)
    icon_fn(d, icx, icy, accent)

    # headline (bold, up to 2 lines)
    f_head = font(BOLD, 36)
    max_w = w - 44
    lines = wrap(d, head, f_head, max_w)[:2]
    hy = y + 100
    for ln in lines:
        d.text((x + 22, hy), ln, font=f_head, fill=INK)
        hy += 44

    # subline (regular, up to 2 lines)
    f_sub = font(REG, 22)
    slines = wrap(d, sub, f_sub, max_w)[:2]
    sy = y + 100 + len(lines) * 44 + 10
    for ln in slines:
        d.text((x + 22, sy), ln, font=f_sub, fill=SUB)
        sy += 30


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # ---- title band ----
    f_title = font(BOLD, 62)
    d.text((32, 30), "7 DECEMBER 2026", font=f_title, fill=(255, 255, 255))

    f_badge = font(BOLD, 26)
    label = "WORLD NEWS"
    tw = d.textlength(label, font=f_badge)
    pw = int(tw) + 36
    ph = 44
    px1, py1 = 992 - pw, 36
    d.rounded_rectangle([px1, py1, 992, py1 + ph], radius=22, fill=YELLOW)
    d.text((px1 + pw // 2, py1 + ph // 2), label, font=f_badge,
           fill=BG, anchor="mm")

    d.rectangle([32, 116, 992, 120], fill=YELLOW)

    # ---- story grid: 2 columns x 3 rows ----
    top, left, gutter = 150, 16, 12
    cw, ch = 490, 278
    for i, (tag, head, sub, accent, icon_fn) in enumerate(STORIES):
        col, row = i % 2, i // 2
        x = left + col * (cw + gutter)
        y = top + row * (ch + gutter)
        draw_card(d, x, y, cw, ch, tag, head, sub, accent, icon_fn)

    img.save("news.png", optimize=True)
    print("saved news.png", img.size)


if __name__ == "__main__":
    main()
