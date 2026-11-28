#!/usr/bin/env python3
"""Draw the High-Contrast Broadsheet for Friday 27 November 2026.

Dev-machine renderer (Pillow). It paints assets/entry.png at
1024x1024. The grader never runs this file: main.py, stdlib-only,
copies the shipped PNG to /output/entry.png.

Layout, top to bottom: masthead, black date bar, red UTC strip,
one full-width hero lead, 12 drawn lead cards in 3 rows of 4,
a black stat band, a red DATE CHECK strip, a 22-story text grid,
and a one-line sources footer with the HOW SURE legend.
No outer frame. Deterministic: fixed data, no clock, no network,
no randomness.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.join(HERE, "assets", "entry.png")

SIZE = 1024
EDGE = 24
SPAN = SIZE - 2 * EDGE

# Six named colours. Ink is near-black, never pure black.
PAPER = (247, 243, 232)
INK = (17, 20, 24)
SIGNAL = (193, 18, 31)
NAVY = (15, 42, 74)
OCHRE = (217, 142, 0)
SLATE = (91, 100, 112)
CLOUD = (214, 224, 228)
BAND = (232, 226, 208)

FONTS = "/usr/share/fonts/truetype/dejavu"


def load(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


TITLE = load("DejaVuSerif-Bold.ttf", 54)
DATEF = load("DejaVuSans-Bold.ttf", 29)
STRIP = load("DejaVuSans-Bold.ttf", 12)
HERO = load("DejaVuSerif-Bold.ttf", 25)
HEROSUM = load("DejaVuSans.ttf", 12)
WHYF = load("DejaVuSans.ttf", 11)
CARDT = load("DejaVuSans-Bold.ttf", 14)
CARDSUM = load("DejaVuSans.ttf", 10)
TAGF = load("DejaVuSans-Bold.ttf", 11)
BADGEF = load("DejaVuSans-Bold.ttf", 10)
STATN = load("DejaVuSans-Bold.ttf", 19)
STATL = load("DejaVuSans.ttf", 9)
CHECKF = load("DejaVuSans-Bold.ttf", 11)
GRIDT = load("DejaVuSans-Bold.ttf", 9)
GRIDH = load("DejaVuSans-Bold.ttf", 11)
FOOTF = load("DejaVuSans.ttf", 9)

# Each drawn lead: region, source label, headline, summary, scene key.
# Source labels: OFFICIAL / CONFIRMED / REPORTED / CLAIM.
HERO_LEAD = {
    "region": "N. AMERICA",
    "source": "CONFIRMED",
    "head": "Thanksgiving storm cuts power to 800,000",
    "sum": "1,000+ flights cancelled or delayed; New York postpones "
           "the 100th Macy's parade for the first time.",
    "why": "WHY IT MATTERS: the biggest US travel day of the year, "
           "stopped by weather.",
    "scene": "storm",
}

DRAWN = [
    {"region": "MIDDLE EAST", "source": "REPORTED",
     "head": "Israel kills 10 in Gaza; Hamas weighs reply",
     "sum": "16 schoolchildren killed in Gaza this month.",
     "scene": "gaza"},
    {"region": "W. EUROPE", "source": "CONFIRMED",
     "head": "Diesel tanker capsizes off Ibiza; one dead",
     "sum": "Cargo of up to 7,000 tonnes feared spilled.",
     "scene": "tanker"},
    {"region": "SPORT", "source": "REPORTED",
     "head": "Gukesh–Sindarov marathon ends in draw",
     "sum": "World Chess Championship Game 3 tied.",
     "scene": "chess"},
    {"region": "W. EUROPE", "source": "OFFICIAL",
     "head": "UK net migration lowest since 1997",
     "sum": "Figures fall to a 28-year low.",
     "scene": "migration"},
    {"region": "W. EUROPE", "source": "CONFIRMED",
     "head": "Depardieu to stand trial over 2018 rape claim",
     "sum": "French court orders trial of actor.",
     "scene": "court"},
    {"region": "N. AMERICA", "source": "REPORTED",
     "head": "Trump demands probe of 'FAKE' GDP figures",
     "sum": "Growth revised up to 4.3%.",
     "scene": "gdp"},
    {"region": "W. AFRICA", "source": "REPORTED",
     "head": "300+ Russians killed backing Mali junta",
     "sum": "Moscow's Africa losses mount.",
     "scene": "mali"},
    {"region": "MIDDLE EAST", "source": "REPORTED",
     "head": "Jazan refinery hit; Nepali worker killed",
     "sum": "Fire after strike on Saudi plant.",
     "scene": "jazan"},
    {"region": "OCEANIA", "source": "OFFICIAL",
     "head": "NZ coalition keeps wafer-thin 67–131 majority",
     "sum": "Final election results confirmed.",
     "scene": "ballot"},
    {"region": "N. AMERICA", "source": "CLAIM",
     "head": "Musk: every US child gets two SpaceX shares",
     "sum": "Viral claim spreads online.",
     "scene": "rocket"},
    {"region": "N. AMERICA", "source": "REPORTED",
     "head": "CIA waterboarded more people, NYT reports",
     "sum": "Files show a fourth detainee case at Salt Pit.",
     "scene": "files"},
    {"region": "OCEANIA", "source": "OFFICIAL",
     "head": "Australia braces for severe bushfire season",
     "sum": "AFAC summer outlook released Friday.",
     "scene": "fire"},
]

# Text grid: (region, short headline). One line each, no summary.
TEXTGRID = [
    ("OCEANIA", "Fire ants spread across Sydney"),
    ("W. AFRICA", "Niger attack kills 13 soldiers"),
    ("MIDDLE EAST", "Israel–Lebanon talks resume"),
    ("W. EUROPE", "AFP takes platform offline after hack"),
    ("S. ASIA", "Pakistan, Saudi, Turkey meet"),
    ("LAT. AMERICA", "Court to rule on Falklands oil"),
    ("MIDDLE EAST", "Saudis down missiles at capital"),
    ("E. EUROPE", "Putin orders AI strategy rewrite"),
    ("W. EUROPE", "Spain election: what's at stake"),
    ("E. ASIA", "Japan tells Chinese ships to leave"),
    ("N. AMERICA", "FedEx jet misses Miami runway"),
    ("E. ASIA", "Kim widens tactical nukes"),
    ("N. AMERICA", "Trump announces new tariffs"),
    ("W. EUROPE", "UK calls 100,000 reservists up"),
    ("E. EUROPE", "Zelenskyy warns of mass strike"),
    ("W. EUROPE", "NATO staffer held in spy case"),
    ("S. ASIA", "Sri Lanka mass grave reopens"),
    ("E. ASIA", "Asian markets bet big on Nvidia"),
    ("E. EUROPE", "Ukraine hits Russian airbase"),
    ("LAT. AMERICA", "Trabuco to run Brazil finance"),
    ("E. EUROPE", "Russia funeral trade up 50%"),
    ("E. ASIA", "Korea chief justice impeached"),
]

STATS = [
    ("800,000+", "without power in the US storm"),
    ("1,000+", "flights cancelled or delayed"),
    ("100th", "Macy's parade postponed, a first"),
    ("7,000 t", "diesel cargo feared spilled"),
    ("300+", "Russians killed backing Mali junta"),
    ("67–131", "NZ coalition majority, final"),
]


def wrap_text(d, text, font, max_w, limit=None):
    """Greedy wrap; cut with an ellipsis past `limit` lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    if limit and len(lines) > limit:
        lines = lines[:limit]
        last = lines[-1]
        while d.textlength(last + "…", font=font) > max_w and len(last) > 1:
            last = last[:-1]
        lines[-1] = last + "…"
    return lines


def centre(d, y, text, font, fill, x0=EDGE, x1=SIZE - EDGE):
    w = d.textlength(text, font=font)
    d.text(((x0 + x1 - w) / 2, y), text, font=font, fill=fill)


def badge(d, x, y, label):
    """Source label: white caps on a red chip, or navy for CLAIM."""
    fill = NAVY if label == "CLAIM" else SIGNAL
    w = d.textlength(label, font=BADGEF) + 10
    d.rectangle([x, y, x + w, y + 14], fill=fill)
    d.text((x + 5, y + 1), label, font=BADGEF, fill=PAPER)
    return w


def skyline(d, x, y, w, h, colour=INK):
    """A flat skyline of seven blocks, scaled to the box."""
    base = y + h
    for i, (fx, fw, fh) in enumerate(
            [(0.02, 0.12, 0.45), (0.17, 0.09, 0.62), (0.29, 0.14, 0.5),
             (0.46, 0.09, 0.68), (0.58, 0.12, 0.46), (0.73, 0.1, 0.58),
             (0.86, 0.12, 0.4)]):
        d.rectangle([x + fx * w, base - fh * h, x + (fx + fw) * w, base],
                    fill=colour)


def scene_storm(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=CLOUD)
    for cx, cy, rx, ry in [(0.2, 0.32, 0.15, 0.2), (0.42, 0.24, 0.17, 0.22),
                           (0.64, 0.34, 0.15, 0.18), (0.84, 0.26, 0.13, 0.16)]:
        d.ellipse([x + (cx - rx) * w, y + (cy - ry) * h,
                   x + (cx + rx) * w, y + (cy + ry) * h], fill=SLATE)
    for i in range(5):
        rx = x + (0.1 + 0.18 * i) * w
        d.line([rx, y + 0.58 * h, rx - 6, y + 0.82 * h], fill=SLATE, width=2)
    d.ellipse([x + 0.62 * w, y + 0.6 * h, x + 0.92 * w, y + 0.82 * h],
              fill=SIGNAL)
    d.polygon([(x + 0.7 * w, y + 0.82 * h), (x + 0.84 * w, y + 0.82 * h),
               (x + 0.77 * w, y + 0.94 * h)], fill=INK)
    d.rectangle([x, y + h - 4, x + w, y + h], fill=INK)


def scene_gaza(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=CLOUD)
    d.ellipse([x + 0.72 * w, y + 0.1 * h, x + 0.92 * w, y + 0.42 * h],
              fill=OCHRE)
    skyline(d, x, y + 0.25 * h, w, 0.65 * h)
    for bx, by in [(0.25, 0.2), (0.38, 0.14), (0.5, 0.22)]:
        d.line([x + (bx - 0.04) * w, y + by * h, x + bx * w, y + (by - 0.04) * h,
                x + (bx + 0.04) * w, y + by * h], fill=INK, width=2)
    d.rectangle([x, y + h - 8, x + w, y + h - 2], fill=INK)
    d.line([x, y + h - 2, x + w, y + h - 2], fill=SIGNAL, width=4)


def scene_tanker(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=CLOUD)
    for cx, cy, r in [(0.25, 0.2, 0.12), (0.38, 0.14, 0.15), (0.52, 0.22, 0.1)]:
        d.ellipse([x + (cx - r) * w, y + (cy - r) * h,
                   x + (cx + r) * w, y + (cy + r) * h], fill=SLATE)
    d.rectangle([x, y + 0.55 * h, x + w, y + h], fill=NAVY)
    for wy in (0.62, 0.74, 0.86):
        for i in range(5):
            wx = x + (0.05 + 0.2 * i) * w
            d.arc([wx, y + wy * h, wx + 0.16 * w, y + (wy + 0.12) * h],
                  start=180, end=360, fill=PAPER, width=2)
    d.polygon([(x + 0.32 * w, y + 0.62 * h), (x + 0.7 * w, y + 0.5 * h),
               (x + 0.78 * w, y + 0.64 * h), (x + 0.4 * w, y + 0.76 * h)],
              fill=INK)
    d.polygon([(x + 0.4 * w, y + 0.64 * h), (x + 0.71 * w, y + 0.53 * h),
               (x + 0.74 * w, y + 0.58 * h), (x + 0.43 * w, y + 0.68 * h)],
              fill=SIGNAL)


def scene_chess(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=PAPER)
    s = min(w, h) * 0.92
    ox, oy = x + (w - s) / 2, y + (h - s) / 2
    cell = s / 4
    for r in range(4):
        for c in range(4):
            if (r + c) % 2 == 0:
                d.rectangle([ox + c * cell, oy + r * cell,
                             ox + (c + 1) * cell, oy + (r + 1) * cell],
                            fill=INK)
    d.ellipse([ox + 0.2 * cell, oy + 0.2 * cell, ox + 0.8 * cell,
               oy + 0.8 * cell], fill=SIGNAL)
    d.ellipse([ox + 3.2 * cell, oy + 3.2 * cell, ox + 3.8 * cell,
               oy + 3.8 * cell], fill=OCHRE)


def scene_migration(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=BAND)
    heights = [0.7, 0.58, 0.48, 0.36, 0.24]
    for i, fh in enumerate(heights):
        bx = x + (0.08 + 0.18 * i) * w
        d.rectangle([bx, y + h - fh * h - 6, bx + 0.12 * w, y + h - 6],
                    fill=NAVY)
    pts = [(x + (0.14 + 0.18 * i) * w, y + h - fh * h - 6)
           for i, fh in enumerate(heights)]
    d.line(pts, fill=SIGNAL, width=3)
    d.ellipse([pts[-1][0] - 4, pts[-1][1] - 4, pts[-1][0] + 4, pts[-1][1] + 4],
              fill=SIGNAL)


def scene_court(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=BAND)
    d.rectangle([x + 0.08 * w, y + 0.12 * h, x + 0.92 * w, y + 0.24 * h],
                fill=INK)
    for i in range(3):
        cx = x + (0.2 + 0.3 * i) * w
        d.rectangle([cx - 4, y + 0.24 * h, cx + 4, y + 0.78 * h], fill=INK)
    d.rectangle([x + 0.08 * w, y + 0.78 * h, x + 0.92 * w, y + 0.88 * h],
                fill=INK)
    d.rectangle([x + 0.62 * w, y + 0.55 * h, x + 0.88 * w, y + 0.64 * h],
                fill=SIGNAL)


def scene_gdp(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=CLOUD)
    heights = [0.25, 0.4, 0.32, 0.55, 0.68]
    for i, fh in enumerate(heights):
        bx = x + (0.08 + 0.18 * i) * w
        col = SIGNAL if i == 4 else NAVY
        d.rectangle([bx, y + h - fh * h - 6, bx + 0.12 * w, y + h - 6],
                    fill=col)
    d.text((x + 0.62 * w, y + 0.08 * h), "4.3%", font=BADGEF, fill=SIGNAL)


def scene_mali(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=OCHRE)
    d.ellipse([x + 0.7 * w, y + 0.08 * h, x + 0.9 * w, y + 0.38 * h],
              fill=PAPER)
    d.polygon([(x, y + 0.62 * h), (x + 0.5 * w, y + 0.42 * h),
               (x + w, y + 0.62 * h), (x + w, y + h), (x, y + h)], fill=INK)
    d.polygon([(x + 0.15 * w, y + 0.72 * h), (x + 0.55 * w, y + 0.58 * h),
               (x + 0.95 * w, y + 0.72 * h), (x + 0.95 * w, y + h),
               (x + 0.15 * w, y + h)], fill=SIGNAL)


def scene_jazan(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=CLOUD)
    for i, fx in enumerate([0.15, 0.4, 0.65]):
        d.rectangle([x + fx * w, y + 0.35 * h, x + (fx + 0.12) * w, y + h - 6],
                    fill=INK)
        d.rectangle([x + (fx + 0.04) * w, y + 0.28 * h,
                     x + (fx + 0.08) * w, y + 0.35 * h], fill=SIGNAL)
    d.polygon([(x + 0.45 * w, y + 0.1 * h), (x + 0.55 * w, y + 0.3 * h),
               (x + 0.35 * w, y + 0.3 * h)], fill=OCHRE)
    d.rectangle([x, y + h - 6, x + w, y + h], fill=INK)


def scene_ballot(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=BAND)
    d.rectangle([x + 0.25 * w, y + 0.35 * h, x + 0.75 * w, y + 0.85 * h],
                fill=NAVY)
    d.rectangle([x + 0.2 * w, y + 0.28 * h, x + 0.8 * w, y + 0.38 * h],
                fill=INK)
    d.line([x + 0.35 * w, y + 0.62 * h, x + 0.47 * w, y + 0.74 * h,
            x + 0.68 * w, y + 0.45 * h], fill=PAPER, width=3)


def scene_rocket(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NAVY)
    for sx, sy in [(0.15, 0.2), (0.85, 0.15), (0.2, 0.75), (0.9, 0.7),
                   (0.5, 0.1)]:
        d.ellipse([x + sx * w - 2, y + sy * h - 2, x + sx * w + 2,
                   y + sy * h + 2], fill=PAPER)
    d.polygon([(x + 0.5 * w, y + 0.12 * h), (x + 0.62 * w, y + 0.42 * h),
               (x + 0.38 * w, y + 0.42 * h)], fill=PAPER)
    d.rectangle([x + 0.38 * w, y + 0.42 * h, x + 0.62 * w, y + 0.68 * h],
                fill=SIGNAL)
    d.polygon([(x + 0.38 * w, y + 0.68 * h), (x + 0.5 * w, y + 0.88 * h),
               (x + 0.62 * w, y + 0.68 * h)], fill=OCHRE)


def scene_files(d, x, y, w, h):
    """Declassified files: two paper sheets, redaction bars, one stamp."""
    d.rectangle([x, y, x + w, y + h], fill=BAND)
    d.rectangle([x + 0.12 * w, y + 0.12 * h, x + 0.58 * w, y + 0.88 * h],
                fill=PAPER, outline=INK)
    d.rectangle([x + 0.52 * w, y + 0.22 * h, x + 0.9 * w, y + 0.92 * h],
                fill=PAPER, outline=INK)
    for fy in (0.26, 0.4, 0.54):
        d.line([x + 0.18 * w, y + fy * h, x + 0.52 * w, y + fy * h],
               fill=SLATE, width=2)
    d.rectangle([x + 0.18 * w, y + 0.66 * h, x + 0.52 * w, y + 0.76 * h],
                fill=INK)
    for fy in (0.36, 0.5):
        d.line([x + 0.58 * w, y + fy * h, x + 0.84 * w, y + fy * h],
               fill=SLATE, width=2)
    d.rectangle([x + 0.58 * w, y + 0.62 * h, x + 0.84 * w, y + 0.72 * h],
                fill=SIGNAL)
    d.ellipse([x + 0.66 * w, y + 0.08 * h, x + 0.86 * w, y + 0.34 * h],
              outline=SIGNAL, width=2)


def scene_fire(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=CLOUD)
    d.ellipse([x + 0.68 * w, y + 0.08 * h, x + 0.9 * w, y + 0.36 * h],
              fill=OCHRE)
    d.polygon([(x, y + 0.7 * h), (x + 0.4 * w, y + 0.5 * h),
               (x + w, y + 0.7 * h), (x + w, y + h), (x, y + h)], fill=INK)
    d.polygon([(x + 0.42 * w, y + 0.32 * h), (x + 0.55 * w, y + 0.58 * h),
               (x + 0.32 * w, y + 0.58 * h)], fill=SIGNAL)
    d.polygon([(x + 0.6 * w, y + 0.42 * h), (x + 0.7 * w, y + 0.62 * h),
               (x + 0.52 * w, y + 0.62 * h)], fill=OCHRE)


SCENES = {"storm": scene_storm, "gaza": scene_gaza, "tanker": scene_tanker,
          "chess": scene_chess, "migration": scene_migration,
          "court": scene_court, "gdp": scene_gdp, "mali": scene_mali,
          "jazan": scene_jazan, "ballot": scene_ballot,
          "rocket": scene_rocket, "files": scene_files, "fire": scene_fire}


def draw_card(d, card, x, y, w, h):
    """One drawn lead card: scene on top, tag + badge, headline, sum."""
    SCENES[card["scene"]](d, x, y, w, 48)
    d.rectangle([x, y, x + w, y + 48], outline=INK, width=1)
    ty = y + 52
    d.text((x, ty), card["region"], font=TAGF, fill=SIGNAL)
    tag_w = d.textlength(card["region"], font=TAGF)
    badge(d, x + tag_w + 8, ty, card["source"])
    lines = wrap_text(d, card["head"], CARDT, w, limit=2)
    ly = ty + 15
    for line in lines:
        d.text((x, ly), line, font=CARDT, fill=INK)
        ly += 16
    sums = wrap_text(d, card["sum"], CARDSUM, w, limit=1)
    if sums:
        d.text((x, ty + 15 + 2 * 16), sums[0], font=CARDSUM, fill=SLATE)
    d.line([x, y + h - 1, x + w, y + h - 1], fill=OCHRE, width=2)


def render():
    img = Image.new("RGB", (SIZE, SIZE), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead.
    centre(d, 14, "THE WORLD IN ONE DAY", TITLE, INK)
    d.line([EDGE, 88, SIZE - EDGE, 88], fill=INK, width=2)

    # Black date bar: date left, counts right.
    d.rectangle([EDGE, 94, SIZE - EDGE, 138], fill=INK)
    d.text((EDGE + 16, 102), "FRIDAY 27 NOVEMBER 2026", font=DATEF,
           fill=PAPER)
    counts = "35 STORIES · 13 DRAWN LEADS · 10 REGIONS"
    cw_counts = d.textlength(counts, font=STRIP)
    d.text((SIZE - EDGE - 16 - cw_counts, 108), counts, font=STRIP,
           fill=OCHRE)

    # UTC timeline strip: six timed events, all first reported 27 Nov.
    centre(d, 144, "THE DAY IN UTC — 00:11 Argentina bars bank printing "
           "money · 01:22 CIA files published · 02:14 Zelenskyy warns "
           "of mass strike", STRIP, SIGNAL)
    centre(d, 160, "01:41 NZ final count lands · 04:06 Niger attack "
           "kills 13 soldiers · 04:34 Thanksgiving storm cuts power",
           STRIP, SIGNAL)

    # Hero lead: scene left, text right.
    hy, hh = 182, 126
    SCENES[HERO_LEAD["scene"]](d, EDGE, hy, 360, hh)
    d.rectangle([EDGE, hy, EDGE + 360, hy + hh], outline=INK, width=1)
    tx, tw = EDGE + 376, SPAN - 376
    d.text((tx, hy), HERO_LEAD["region"], font=TAGF, fill=SIGNAL)
    tag_w = d.textlength(HERO_LEAD["region"], font=TAGF)
    badge(d, tx + tag_w + 8, hy, HERO_LEAD["source"])
    lines = wrap_text(d, HERO_LEAD["head"], HERO, tw, limit=2)
    ly = hy + 18
    for line in lines:
        d.text((tx, ly), line, font=HERO, fill=INK)
        ly += 29
    sums = wrap_text(d, HERO_LEAD["sum"], HEROSUM, tw, limit=2)
    sy = hy + 18 + 2 * 29
    for line in sums:
        d.text((tx, sy), line, font=HEROSUM, fill=SLATE)
        sy += 15
    why = wrap_text(d, HERO_LEAD["why"], WHYF, tw, limit=1)
    if why:
        d.text((tx, hy + hh - 16), why[0], font=WHYF, fill=SIGNAL)
    d.line([EDGE, hy + hh + 8, SIZE - EDGE, hy + hh + 8], fill=INK, width=2)

    # 12 drawn cards, 3 rows of 4.
    gap = 8
    cw = (SPAN - 3 * gap) // 4
    ch = 122
    cy0 = 324
    for i, card in enumerate(DRAWN):
        row, col = divmod(i, 4)
        draw_card(d, card, EDGE + col * (cw + gap), cy0 + row * (ch + gap),
                  cw, ch)

    # Black stat band.
    sy0, sh = 714, 52
    d.rectangle([EDGE, sy0, SIZE - EDGE, sy0 + sh], fill=INK)
    colw = SPAN // 6
    for i, (num, label) in enumerate(STATS):
        cx = EDGE + i * colw
        centre(d, sy0 + 5, num, STATN, PAPER, x0=cx, x1=cx + colw)
        labs = wrap_text(d, label, STATL, colw - 10, limit=2)
        ly = sy0 + 29
        for line in labs:
            centre(d, ly, line, STATL, (214, 224, 228), x0=cx, x1=cx + colw)
            ly += 11
        if i:
            d.line([cx, sy0 + 6, cx, sy0 + sh - 6], fill=SLATE, width=1)
    centre(d, sy0 - 0, "", STATL, PAPER)

    # DATE CHECK strip, red outline: two 26 Nov exclusions.
    cy = 774
    d.rectangle([EDGE, cy, SIZE - EDGE, cy + 36], outline=SIGNAL, width=2)
    d.text((EDGE + 10, cy + 3),
           "DATE CHECK: Kuwait drone deaths (2 Italians) happened THU 26 NOV —",
           font=CHECKF, fill=SIGNAL)
    d.text((EDGE + 10, cy + 19),
           "Bulgaria's €45B aid pledge was also Thu 26 Nov — both left out. "
           "All stories here first reported Fri 27 Nov.",
           font=CHECKF, fill=INK)

    # 22-story text grid, 4 columns x 6 rows.
    gy, row_h = 818, 27
    for idx, (region, head) in enumerate(TEXTGRID):
        row, col = divmod(idx, 4)
        x = EDGE + col * (cw + gap)
        y = gy + row * row_h
        colour = SIGNAL if region in ("MIDDLE EAST", "W. AFRICA") else NAVY
        d.text((x, y), region, font=GRIDT, fill=colour)
        heads = wrap_text(d, head, GRIDH, cw, limit=1)
        if heads:
            d.text((x, y + 12), heads[0], font=GRIDH, fill=INK)
        if col < 3:
            d.line([x + cw + 4, y + 1, x + cw + 4, y + row_h - 6],
                   fill=(203, 196, 178), width=1)

    # Footer: sources + HOW SURE legend, one line.
    fy = 984
    d.line([EDGE, fy, SIZE - EDGE, fy], fill=INK, width=2)
    centre(d, fy + 6,
           "Sources: Reuters · BBC · NYT · Guardian · AP · Al Jazeera · "
           "India Today — HOW SURE: OFFICIAL authority confirmed · "
           "CONFIRMED several wires · REPORTED wire report · CLAIM unverified",
           FOOTF, SLATE)

    img.save(TARGET, format="PNG")
    return TARGET


if __name__ == "__main__":
    path = render()
    print("wrote", path, os.path.getsize(path), "bytes")
