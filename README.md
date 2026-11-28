[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/kara93-code/news-image-20261127-v2/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/kara93-code/news-image-20261127-v2/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

# news-image-20261127 v2 — High-Contrast Broadsheet

One image summing up Friday 27 November 2026's world news: 35 verified
stories on a single broadsheet page — 13 drawn leads (1 hero + 12
cards), a 6-number stat band, a DATE CHECK strip, a UTC strip, and a
22-story text grid. This is submit #2, a resubmit ordered by mas after
the scorecard trial found v1's lead #1 was a 26 November story.

## Why v2 exists (what v1 got wrong)

v1 ("The World in One Day", 96.19% provisional, #7,444, outside the
top-50 prize zone) led with "Iran drones kill two Italians in Kuwait"
— an event of Thursday 26 November, not Friday 27 November. Four of
the top five provisional entries say so in their own DATE CHECK boxes,
and our own NI26 entry already recorded Kuwait as 26 November. v1
also had only 4 drawn leads, source labels only in the footer, no
DATE CHECK, no UTC strip, and no stat band. v2 fixes the date first,
then adds everything the scorecard showed the leaders have.

## Design plan (§5C, written before any code)

**Direction — "High-Contrast Broadsheet".** One newspaper page in
hard black, red and navy on warm newsprint, so the date, the hero
lead and the big numbers read at 300 pixels across. Contrast is the
content: the judge compares two images at once, and the page whose
lead story, date and numbers hit first wins.

**Philosophy (2 sentences).** A broadsheet that got its date wrong
does not deserve the front page, so v2 proves the date before it
reports the day: a black date bar, a UTC strip and a DATE CHECK box
that names the one big story left out and why. Then it reports the
day as densely as v1 did, but every lead carries its own picture, its
own source label and one checkable number or name.

**Palette (6 named hexes).**
- Newsprint `#F7F3E8` — warm paper, lighter than v1
- Ink `#111418` — near-black for masthead, date bar, stat band
- Signal Red `#C1121F` — stronger red for tags, numbers, rules
- Navy `#0F2A4A` — deep navy for scene skies and seas
- Ochre `#D98E00` — sun, map land, thin accent rules
- Slate `#5B6470` — secondary text

**Typography + roles.**
- Masthead: DejaVu Serif Bold 54 — "THE WORLD IN ONE DAY"
- Date bar: DejaVu Sans Bold 30, white on ink — "FRIDAY 27 NOVEMBER 2026"
- UTC strip: DejaVu Sans Bold 12, red caps
- Hero headline: DejaVu Serif Bold 26
- Card headlines: DejaVu Sans Bold 14
- Source badges: DejaVu Sans Bold 10 caps, white on red/navy
- Region tags: DejaVu Sans Bold 11 caps, red
- Stat numbers: DejaVu Sans Bold 20, white on ink
- Stat labels: DejaVu Sans 9, paper on ink
- Text-grid headlines: DejaVu Sans Bold 11
- DATE CHECK: DejaVu Sans Bold 12
- Footer: DejaVu Sans 9 slate

**Layout concept (one sentence + wireframe).** One newspaper page:
masthead + black date bar (date left, counts right) + a two-line
UTC timeline strip, a full-width hero lead, three rows of four drawn
lead cards, a black stat band, a red-outlined DATE CHECK strip, then
a 4-column text grid of 22 more stories, then a sources footer with
the HOW SURE legend.

```
+--------------------------------------------------+
| THE WORLD IN ONE DAY                             |
|########## FRIDAY 27 NOVEMBER 2026 · 35 STORIES ##|
| THE DAY IN UTC: 00:11 ... 01:22 ... 02:14 ...    |
| 04:06 ... 04:34 ... 01:41 ... (red, two lines)   |
+--------------------------------------------------+
| [HERO SCENE storm] | STORM headline + WHY IT MATTERS |
+--------------------------------------------------+
| [scene][scene][scene][scene]  (4 drawn cards)    |
| [scene][scene][scene][scene]  (4 drawn cards)    |
| [scene][scene][scene][scene]  (4 drawn cards)    |
+--------------------------------------------------+
| THE DAY IN NUMBERS: 800,000+ | 1,000+ | 100th ... |
+--------------------------------------------------+
| DATE CHECK: Kuwait was Thu 26 Nov — left out     |
+--------------------------------------------------+
| text grid 22 stories, 4 cols x 6 rows            |
+--------------------------------------------------+
| Sources + HOW SURE legend · Friday 27 Nov 2026   |
+--------------------------------------------------+
```

**One differentiating principle.** No lead without a picture, a
source label and a checkable fact; no story dated 26 November
anywhere except the DATE CHECK box that explains why it is out.
No outer frame (removed per the NI25 lesson — the page edge is the
paper itself). No numbered cards (stories are not a sequence).

**Checked against the brief.** Same proven winner form as the NI26
final winner and the NI27 provisional top five (dense illustrated
broadsheet, 35–42 stories, drawn leads, newspaper identity, source
labels per story) but our own layout, headlines and pictures:
hero storm instead of Kuwait, 13 drawn leads instead of 4, stat
band + DATE CHECK + UTC strip that v1 lacked. No purple-blue
gradient, no neon, no rounded shadow cards — flat newsprint,
hairline rules, square corners.

## Stories (35, all first reported Friday 27 November 2026)

Drawn leads (13): Thanksgiving storm cuts power to 800,000+
(CONFIRMED, hero); Israel kills 10 in Gaza, Hamas weighs reply
(REPORTED); diesel tanker capsizes off Ibiza, one dead (CONFIRMED);
Gukesh–Sindarov marathon ends in draw (REPORTED); UK net migration
lowest since 1997 (OFFICIAL); Depardieu to stand trial over 2018
rape claim (CONFIRMED); Trump demands probe of 'FAKE' GDP figures
(REPORTED); 300+ Russians killed backing Mali junta (REPORTED);
Jazan refinery hit, Nepali worker killed (REPORTED); NZ coalition
keeps wafer-thin 67–131 majority (OFFICIAL); Musk: every US child
gets two SpaceX shares (CLAIM); CIA waterboarded more people,
NYT reports (REPORTED — NYT published 01:22 UTC 27 Nov);
Australia braces for severe bushfire season (OFFICIAL).

Text grid (22): Sydney fire ants; Niger attack kills 13 soldiers
(first reported 04:06 UTC 27 Nov); Israel–Lebanon talks resume;
AFP takes platform offline after cyberattack (first reported
01:07 UTC 27 Nov); Islamabad trilateral; Falklands oil court
case; Saudis down missiles; Putin AI strategy rewrite; Spain
election; Japan–China waters; FedEx Miami runway miss; Kim
widens tactical nukes; Trump tariffs; UK 100,000 reservists;
Zelenskyy mass-strike warning; NATO spy case; Sri Lanka mass
grave; Asia Nvidia bet; Volgograd airbase hit; Trabuco to run
Brazil finance; Russia funeral trade up 50%; Korea chief
justice impeachment.

Counts re-verified from the file: 13 drawn + 22 text = 35.
N. AMERICA 6, LAT. AMERICA 2, W. EUROPE 7, E. EUROPE 4,
MIDDLE EAST 4, W. AFRICA 2, S. ASIA 2, E. ASIA 4, OCEANIA 3,
SPORT 1. Regions on the page: 10 granular tags.

**DATE CHECK (printed on the image).** "Kuwait drone deaths
(2 Italians) happened THU 26 NOV — left out as a lead.
Bulgaria's €45B aid pledge was also Thu 26 Nov — both left out.
All stories here first reported Fri 27 Nov."

**THE DAY IN UTC (printed on the image, in time order).** 00:11
Argentina bars bank printing money · 01:22 CIA files published ·
01:41 NZ final count lands · 02:14 Zelenskyy warns of mass strike ·
04:06 Niger attack kills 13 soldiers · 04:34 Thanksgiving storm
cuts power. (Times from the day's wire summaries: Argentina,
CIA/NYT, Zelenskyy, Niger, storm and NZ first reported at those
UTC times on 27 Nov.)

**THE DAY IN NUMBERS (printed on the image).** 800,000+ without
power · 1,000+ flights cancelled or delayed · 100th Macy's parade,
postponed for the first time · 7,000 t diesel cargo feared spilled ·
300+ Russians killed backing Mali junta · 67–131 NZ coalition
majority.

**HOW SURE (printed on the image).** OFFICIAL = authority
confirmed · CONFIRMED = several wires agree · REPORTED = wire
report · CLAIM = unverified claim.

Revision 1 (28 Nov, after first render): ballot scene lost its
overlapping "67–131" label; storm clouds separated so they read as
four clouds, not one slab; stat label shortened to "Macy's parade
postponed, a first" so it wraps cleanly in two lines.

Revision 2 (28 Nov, specialist verdict PERBAIKI): Bulgaria lead
was a 26 Nov story (Radev, Brussels, 26 Nov) — replaced by the CIA
waterboarding lead, first reported 27 Nov 01:22 UTC (NYT), with a
new "files" scene; Bulgaria added to DATE CHECK as the second
26 Nov exclusion. Turkey 2028 vote (Reuters, 26 Nov) also left the
text grid, replaced by the AFP cyberattack story (01:07 UTC 27 Nov);
the CIA's old text-grid slot went to the Niger attack (04:06 UTC
27 Nov). Added a two-line UTC timeline strip with six timed
27 Nov events. Region tags split granular (N./LAT. AMERICA,
W./E. EUROPE, W. AFRICA, S./E. ASIA, MIDDLE EAST, OCEANIA,
SPORT): 7 → 10 regions, counts moved onto the black date bar.
Total stays 35 stories / 13 drawn leads.

## Build

`draw.py` renders `assets/entry.png` (1024x1024, Pillow, dev machine
only). `main.py` is stdlib-only: it reads the shipped asset, validates
magic bytes, IHDR and size, and writes the same bytes to
`/output/entry.png` (mode 0644). Deterministic: no network, no clock,
no randomness — two runs write identical bytes.

Test it the grader way:

```
mkdir -p out && env -i TZ=UTC PYTHONHASHSEED=0 LANG=C.UTF-8 \
  MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
```
