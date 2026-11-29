#!/usr/bin/env python3
"""Draw entry.png: a one-page newspaper front page summing up world news
of Sunday 29 November 2026. Every fact comes from the sources listed in
SOURCES.md (Reuters, Taiwan News, AP, ICC, One Turn, The Daily Edition),
consulted 29 November 2026.
Run: python3 draw_entry.py  -> writes entry.png (1024x1024, < 1 MiB).
Deterministic: fixed text, fonts, colours and layout, no timestamps,
no network, no randomness.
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
GREY = (40, 40, 40)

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
     "38.6 million Spaniards voted for 350 deputies. Polls put the "
     "conservative People's Party first, but it would likely need "
     "far-right Vox to govern."),
    ("TAIWAN", BLUE,
     "KMT holds Taipei;\nDPP doubles seats",
     "Taipei mayor Chiang Wan-an won re-election with 54% of the "
     "vote. The DPP took 10 of 22 posts, up from 5; a nuclear "
     "referendum passed."),
    ("GULF", RED,
     "Tankers hit mines\nin Hormuz",
     "Iran said two oil tankers struck naval mines in the Strait of "
     "Hormuz. Pakistan sent troops to Saudi Arabia after Houthi "
     "missile attacks."),
    ("UKRAINE", BLUE,
     "Zelenskyy warns of\nattack on power grid",
     "Zelenskyy warned Russia is preparing another major strike on "
     "Ukraine's energy grid. Moscow said it downed 1,246 drones "
     "overnight."),
    ("AFGHANISTAN", GREEN,
     "Blast near school\nkills 10 students",
     "An explosion near a school in Asadabad, Kunar province, killed "
     "10 students and wounded about 110 people."),
    ("CLIMATE", PURPLE,
     "COP31 ends with\nno fossil-fuel deal",
     "The Antalya summit closed with no deal; the final text never "
     "mentioned fossil fuels \u2014 the first COP to fail since "
     "Copenhagen 2009."),
]

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- masthead ----
d.rectangle([0, 0, W, 148], fill=NAVY)
d.text((32, 22), "THE WORLD IN ONE DAY", font=fnt(SERIF_B, 58), fill=(255, 255, 255))
d.text((32, 96), "SUNDAY, 29 NOVEMBER 2026", font=fnt(SANS_B, 30), fill=(255, 214, 90))
d.rectangle([0, 148, W, 154], fill=GOLD)
d.text((32, 168),
       "Six stories that defined the day  \u2014  from Madrid to Taipei, Hormuz to Antalya",
       font=fnt(SANS, 22), fill=INK)

# ---- panels: 2 cols x 3 rows ----
x0, y0 = 32, 200
pw, ph, gap = 464, 232, 32
for i, (tag, colour, head, body) in enumerate(PANELS):
    x = x0 + (i % 2) * (pw + gap)
    y = y0 + (i // 2) * (ph + 16)
    d.rectangle([x, y, x + pw, y + ph], fill=(255, 255, 255),
                outline=(180, 175, 165), width=2)
    d.rectangle([x, y, x + pw, y + 8], fill=colour)
    d.ellipse([x + 16, y + 24, x + 60, y + 68], fill=colour)
    num = fnt(SANS_B, 26)
    t = str(i + 1)
    d.text((x + 38 - d.textlength(t, font=num) / 2, y + 28), t,
           font=num, fill=(255, 255, 255))
    d.text((x + 76, y + 26), tag, font=fnt(SANS_B, 20), fill=colour)
    yy = y + 58
    for line in head.split("\n"):
        d.text((x + 76, yy), line, font=fnt(SANS_B, 24), fill=INK)
        yy += 31
    yy += 2
    for line in wrap(d, body, fnt(SANS, 18), pw - 32):
        d.text((x + 16, yy), line, font=fnt(SANS, 18), fill=GREY)
        yy += 23

# ---- footer ticker ----
fy = y0 + 3 * ph + 2 * 16 + 14
d.rectangle([32, fy, W - 32, fy + 56], fill=NAVY)
d.text((48, fy + 8),
       "ALSO  \u00b7  Duterte's ICC trial opens Monday  \u00b7  Netanyahu, Eisenkot discuss unity deal",
       font=fnt(SANS_B, 19), fill=(255, 255, 255))
d.text((48, fy + 32),
       "Myanmar airstrikes kill 60+  \u00b7  Tribunal rejects Argentina's Falklands bid, 18\u20133",
       font=fnt(SANS_B, 19), fill=(255, 214, 90))
d.text((32, fy + 66),
       "Sources: Reuters, AP, Taiwan News, ICC, One Turn, The Daily Edition \u2014 29 Nov 2026.",
       font=fnt(SANS, 16), fill=(90, 85, 75))

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
