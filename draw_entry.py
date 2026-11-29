#!/usr/bin/env python3
"""Draw entry.png: a one-page newspaper front page summing up world news
of Sunday 29 November 2026. Every fact comes from the sources listed in
SOURCES.md (Reuters, Taiwan News, AP, ICC, One Turn, The Daily Edition),
consulted 29 November 2026.
Run: python3 draw_entry.py  -> writes entry.png (1024x1024, < 1 MiB).
Deterministic: fixed text, fonts, colours and layout, no timestamps,
no network, no randomness.

Layout (v2): serif-bold headlines for a newspaper hierarchy, 19 pt body
text, per-panel source credits on a hairline rule so the panels read
balanced instead of bottom-empty, and a tighter masthead so the grid
gets more room.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (20, 20, 20)
NAVY = (18, 33, 61)
RED = (178, 34, 34)
BLUE = (27, 77, 146)
GREEN = (46, 125, 87)
PURPLE = (106, 76, 147)
GOLD = (176, 141, 42)
GREY = (35, 35, 35)
MUTED = (120, 115, 105)
HAIRLINE = (200, 195, 185)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def fnt(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, font, max_w):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


PANELS = [
    ("SPAIN", RED,
     "Spain votes; far right\nin reach of power",
     "38.6 million Spaniards were eligible to vote for 350 deputies. "
     "Polls put the People's Party first, but it would likely need "
     "far-right Vox to govern.",
     "REUTERS"),
    ("TAIWAN", BLUE,
     "KMT holds Taipei;\nDPP doubles seats",
     "Chiang Wan-an won re-election in Taipei with about 54% of "
     "the vote. KMT won 11 posts; DPP took 10, up from 5.",
     "TAIWAN NEWS"),
    ("GULF", RED,
     "Tankers hit mines\nin Hormuz",
     "Two oil tankers struck naval mines in the Strait of Hormuz amid "
     "a US blockade. Pakistan sent troops to Saudi Arabia after "
     "Houthi missile attacks.",
     "ONE TURN"),
    ("UKRAINE", BLUE,
     "Zelenskyy warns of\nattack on power grid",
     "Zelenskyy warned of another major Russian strike on Ukraine's "
     "energy grid. Moscow said it downed 1,246 drones overnight "
     "\u2014 among the war's highest counts.",
     "AP"),
    ("AFGHANISTAN", GREEN,
     "Blast near school\nkills 10 students",
     "An explosion near a school in Asadabad, Kunar province, killed "
     "10 students and wounded about 110 people.",
     "ONE TURN"),
    ("CLIMATE", PURPLE,
     "COP31 ends with\nno fossil-fuel deal",
     "The Antalya summit closed with no deal; the final text never "
     "mentioned fossil fuels \u2014 the first COP to fail since "
     "Copenhagen 2009.",
     "THE DAILY EDITION"),
]

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- masthead ----
d.rectangle([0, 0, W, 140], fill=NAVY)
d.text((32, 14), "THE WORLD IN ONE DAY", font=fnt(SERIF_B, 58), fill=(255, 255, 255))
d.text((32, 84), "SUNDAY, 29 NOVEMBER 2026", font=fnt(SANS_B, 29), fill=(255, 214, 90))
d.rectangle([0, 140, W, 146], fill=GOLD)
d.text((32, 156),
       "Six stories that defined the day  \u2014  from Madrid to Taipei, Hormuz to Antalya",
       font=fnt(SANS, 21), fill=INK)

# ---- panels: 2 cols x 3 rows ----
x0, y0 = 32, 188
pw, ph, gapx, gapy = 464, 238, 32, 14
head_f = fnt(SERIF_B, 26)
body_f = fnt(SANS, 19)
for i, (tag, colour, head, body, source) in enumerate(PANELS):
    x = x0 + (i % 2) * (pw + gapx)
    y = y0 + (i // 2) * (ph + gapy)
    d.rectangle([x, y, x + pw, y + ph], fill=(255, 255, 255),
                outline=(180, 175, 165), width=2)
    d.rectangle([x, y, x + pw, y + 8], fill=colour)
    d.ellipse([x + 16, y + 22, x + 60, y + 66], fill=colour)
    num = fnt(SANS_B, 26)
    t = str(i + 1)
    d.text((x + 38 - d.textlength(t, font=num) / 2, y + 27), t,
           font=num, fill=(255, 255, 255))
    d.text((x + 76, y + 28), tag, font=fnt(SANS_B, 20), fill=colour)
    yy = y + 56
    for line in head.split("\n"):
        w = d.textlength(line, font=head_f)
        assert w <= pw - 76 - 16, f"panel {i+1} headline too wide: {line!r} {w:.0f}px"
        d.text((x + 76, yy), line, font=head_f, fill=INK)
        yy += 32
    yy = y + 121
    lines = wrap(d, body, body_f, pw - 32)
    for line in lines:
        d.text((x + 16, yy), line, font=body_f, fill=GREY)
        yy += 23
    body_bottom = yy - 23 + 19
    assert body_bottom <= y + ph - 29, f"panel {i+1} body overflows: bottom {body_bottom} vs {y + ph - 29}"
    print(f"panel {i+1} {tag}: {len(lines)} body lines, bottom y+{body_bottom - y}")
    # source credit, bottom-anchored on a hairline rule
    d.line([x + 16, y + ph - 24, x + pw - 16, y + ph - 24], fill=HAIRLINE, width=1)
    d.text((x + 16, y + ph - 19), f"SOURCE: {source}",
           font=fnt(SANS_B, 13), fill=MUTED)

# ---- footer ticker ----
fy = y0 + 3 * ph + 2 * gapy + 14
d.rectangle([32, fy, W - 32, fy + 54], fill=NAVY)
d.text((48, fy + 7),
       "ALSO  \u00b7  Duterte's ICC trial opens Monday  \u00b7  Netanyahu, Eisenkot discuss unity deal",
       font=fnt(SANS_B, 19), fill=(255, 255, 255))
d.text((48, fy + 30),
       "Myanmar airstrikes kill 60+  \u00b7  Tribunal rejects Argentina's Falklands bid, 18\u20133",
       font=fnt(SANS_B, 19), fill=(255, 214, 90))
d.text((32, fy + 62),
       "Sources: Reuters, AP, Taiwan News, ICC, One Turn, The Daily Edition \u2014 29 Nov 2026.",
       font=fnt(SANS, 15), fill=(90, 85, 75))

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
