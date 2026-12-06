#!/usr/bin/env python3
"""Draw the 6 December 2026 world-news front page (1024x1024 PNG).

Written in-session for the make.fun news-image-20261206 entry.
All stories were reported on 5-6 December 2026.
REVISION: first render overflowed -- grid rows collided and the bottom
story ran into the footer. This version tightens type sizes, trims every
body to two lines, and re-budgets the vertical space (masthead 228,
lead to ~444, grid 3 x 136, Ukraine strip, footer at 978).
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (18, 18, 18)
RED = (158, 27, 27)
GREY = (90, 86, 78)
RULE = (60, 58, 52)
BODY_INK = (52, 50, 46)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_center(draw, y, text, fnt, fill=INK):
    draw.text((W // 2, y), text, font=fnt, fill=fill, anchor="ma")


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 44  # margin

    # ---- Masthead (0-228) ----
    d.rectangle([0, 0, W, 8], fill=INK)
    draw_center(d, 26, "THE WORLD TODAY", font(SERIF, 78))
    d.line([(m, 128), (W - m, 128)], fill=RULE, width=3)
    draw_center(d, 140, "SUNDAY, 6 DECEMBER 2026", font(SANS, 34), fill=RED)
    d.line([(m, 186), (W - m, 186)], fill=RULE, width=2)
    draw_center(d, 196, "THE DAY'S WORLD NEWS  •  ONE PAGE, EIGHT STORIES",
                font(SANS_REG, 20), fill=GREY)

    # ---- Lead story (232-444) ----
    y = 232
    d.text((m, y), "LEAD  •  UNITED STATES", font=font(SANS, 24), fill=RED)
    y += 34
    for line in wrap(d, "Fort Hood gunman executed by firing squad",
                     font(SERIF, 48), W - 2 * m):
        d.text((m, y), line, font=font(SERIF, 48), fill=INK)
        y += 56
    y += 4
    lead_deck = ("Former US Army Maj. Nidal Hasan, who shot dead 13 people at the "
                 "Texas base in 2009, was executed on Saturday at Fort Hood.")
    for line in wrap(d, lead_deck, font(SERIF_REG, 24), W - 2 * m):
        d.text((m, y), line, font=font(SERIF_REG, 24), fill=INK)
        y += 31
    y += 8
    d.line([(m, y), (W - m, y)], fill=RULE, width=2)
    y += 14

    # ---- Story grid: 2 columns x 3 rows, row height 136 (458-866) ----
    stories = [
        ("CHINA", "Tunnel fire kills 26",
         "A lorry caught fire in an expressway tunnel in Guangdong; "
         "26 people died, state media said."),
        ("PAKISTAN", "Eight killed, hostages held in mine attack",
         "Militants stormed the Reko Diq mine. Australians and South "
         "Africans were among the dead."),
        ("THE GULF", "US F-16 down near the Strait of Hormuz",
         "The pilot was rescued after the jet went down. Iran said it "
         "seized a US vessel in the rescue."),
        ("YEMEN", "Saudi-led coalition strikes the Houthis",
         "The coalition answered Houthi threats against Riyadh and "
         "Jeddah with airstrikes."),
        ("UNITED STATES", "Trump names Waltz press secretary",
         "Mike Waltz, the US ambassador to the UN, takes the White House "
         "press job on 1 January."),
        ("UNITED STATES", "Bolton jailed for six months",
         "The former national security adviser was sentenced for "
         "mishandling classified material."),
    ]
    col_w = (W - 2 * m - 28) // 2
    row_h = 136
    for i, (kicker, head, body) in enumerate(stories):
        cx = m + (i % 2) * (col_w + 28)
        cy = y + (i // 2) * row_h
        d.text((cx, cy), kicker, font=font(SANS, 18), fill=RED)
        hy = cy + 24
        for line in wrap(d, head, font(SERIF, 25), col_w):
            d.text((cx, hy), line, font=font(SERIF, 25), fill=INK)
            hy += 30
        by = hy + 2
        for line in wrap(d, body, font(SANS_REG, 18), col_w):
            d.text((cx, by), line, font=font(SANS_REG, 18), fill=BODY_INK)
            by += 22
        if i % 2 == 0:
            d.line([(cx + col_w + 14, cy), (cx + col_w + 14, cy + row_h - 14)],
                   fill=(200, 194, 180), width=1)
    y += 3 * row_h

    # ---- Full-width final story (866-962) ----
    d.line([(m, y), (W - m, y)], fill=RULE, width=2)
    y += 10
    d.text((m, y), "UKRAINE", font=font(SANS, 18), fill=RED)
    y += 24
    d.text((m, y), "600,000 Russian troops killed, UK spy chief says",
           font=font(SERIF, 25), fill=INK)
    y += 32
    d.text((m, y),
           "Britain's intelligence chief gave the toll as the war grinds on.",
           font=font(SANS_REG, 18), fill=BODY_INK)

    # ---- Footer ----
    d.line([(m, 978), (W - m, 978)], fill=RULE, width=2)
    draw_center(d, 988, "World news of Sunday 6 December 2026, as reported that day.",
                font(SANS_REG, 17), fill=GREY)

    img.save("entry.png", "PNG")
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
