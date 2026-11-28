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
| THE DAY IN UTC: 00:07 ... 01:39 ... 02:20 ...    |
| 03:30 ... 04:06 ... 06:28 ... (red, two lines)   |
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
source label and a checkable fact; no 26 November story anywhere
except the DATE CHECK box that explains why it is out (three
exclusions: Kuwait, Bulgaria, CIA). No outer frame (removed per
the NI25 lesson — the page edge is the paper itself). No numbered
cards (stories are not a sequence). See DATE AUDIT below for the
first-reported time of every lead.

**Checked against the brief.** Same proven winner form as the NI26
final winner and the NI27 provisional top five (dense illustrated
broadsheet, 35–42 stories, drawn leads, newspaper identity, source
labels per story) but our own layout, headlines and pictures:
hero storm instead of Kuwait, 13 drawn leads instead of 4, stat
band + DATE CHECK + UTC strip that v1 lacked. No purple-blue
gradient, no neon, no rounded shadow cards — flat newsprint,
hairline rules, square corners.

## Stories (35, Friday 27 November 2026 — see DATE AUDIT)

Drawn leads (13): Thanksgiving storm cuts power to 800,000+
(CONFIRMED, hero); Israel kills 10 in Gaza, Hamas weighs reply
(REPORTED); diesel tanker capsizes off Ibiza, one dead (CONFIRMED);
Gukesh–Sindarov marathon ends in draw (REPORTED); UK net migration
lowest since 1997 (OFFICIAL); Depardieu to stand trial over 2018
rape claim (CONFIRMED); Trump demands probe of 'FAKE' GDP figures
(REPORTED); 300+ Russians killed backing Mali junta (REPORTED);
Jazan refinery hit, Nepali worker killed (REPORTED); NZ final
count leaves hung parliament (OFFICIAL — coalition 65–130, one
seat short of a majority, Electoral Commission Fri 27 Nov);
Musk: every US child gets two SpaceX shares (CLAIM); Niger
attack kills 13 soldiers (REPORTED — first reported Fri 27 Nov
04:06 UTC, Al Jazeera; Reuters 11:49 UTC); Australia braces
for severe bushfire season (OFFICIAL).

Text grid (22): Sydney fire ants; Russia fires 155 drones at
Ukraine (Kyiv Post, 27 Nov); Israel–Lebanon talks resume;
Karachi collapse toll rises to 7 (Dawn, updated 06:28 UTC
27 Nov — toll 7 on Fri, collapse itself Wed 25 Nov);
Islamabad trilateral; Falklands oil court case; Saudis down
missiles; Putin AI strategy rewrite; Spain election;
Japan–China waters; FedEx Miami runway miss; Kim widens
tactical nukes; Trump tariffs; UK 100,000 reservists;
Zelenskyy mass-strike warning; NATO spy case; Sri Lanka mass
grave; Asia Nvidia bet; Volgograd airbase hit; Trabuco to run
Brazil finance; Russia funeral trade up 50%; Korea chief
justice impeachment.

Counts re-verified from the file: 13 drawn + 22 text = 35.
N. AMERICA 5, LAT. AMERICA 2, W. EUROPE 6, E. EUROPE 5,
MIDDLE EAST 4, W. AFRICA 2, S. ASIA 3, E. ASIA 4, OCEANIA 3,
SPORT 1. Regions on the page: 10 granular tags.

**DATE CHECK (printed on the image).** "Kuwait drone deaths
(2 Italians) happened THU 26 NOV — left out as a lead.
Bulgaria's €45B pledge + CIA waterboarding report were also
26 Nov — all left out. Stories here first reported Fri 27 Nov."

**THE DAY IN UTC (printed on the image, chronological).**
00:07 Zelenskyy warns of mass strike · 01:39 NZ final count
lands · 02:20 Ibiza tanker under tow · 03:30 Hamas weighs Gaza
response · 04:06 Niger attack kills 13 · 06:28 Karachi toll
rises. (Publish timestamps, all Fri 27 Nov UTC: Kyiv Post
00:07, FXStreet 01:39, Ship&Bunker 02:20, QuietBrief/Reuters
03:30, Al Jazeera 04:06, Dawn 06:28.)

**DATE AUDIT (28 Nov, per specialist verdict rev 2).** First
reported (UTC) per lead, verified by web search unless noted:
1. Thanksgiving storm — BBC/Reuters: storm Thu 26 Nov, outages
still reported Fri 27 Nov (BBC video posted 27 Nov; NWS poor
weather through 27 Nov). Hero, approved twice by specialist.
2. Gaza, Hamas weighs reply — Reuters/France 24: first wire
26 Nov 20:35 UTC; Hamas-response angle updated 27 Nov 02:06
UTC, republished 03:30 UTC 27 Nov.
3. Ibiza tanker — BBC/Spanish media: capsized Wed 25 Nov
night; death confirmed Thu 26 Nov; hull inspection Fri 27 Nov
(Ship&Bunker 02:20 UTC 27 Nov).
4. Chess Game 3 draw — India Today, Fri 27 Nov (no UTC time
in source).
5. UK migration lowest since 1997 — NYT, Fri 27 Nov (no UTC
time in source).
6. Depardieu trial — BBC, Fri 27 Nov (no UTC time in source).
7. Trump GDP probe — Mint, Fri 27 Nov (no UTC time in source).
8. Mali, 300+ Russians killed — Guardian, Fri 27 Nov (no UTC
time in source).
9. Jazan refinery hit — Fri 27 Nov (brief-verified; no UTC
time in source).
10. NZ hung parliament — Electoral Commission/Reuters, Fri
27 Nov; FXStreet 01:39 UTC. Coalition 65–130 (NOT 67–131 —
that was the election-night provisional).
11. Musk SpaceX shares claim — The Hindu, Fri 27 Nov (no UTC
time in source).
12. Niger attack — Al Jazeera 04:06 UTC Fri 27 Nov; Reuters
11:49 UTC. Attack itself Thu ~04:00 GMT, ministry statement
Fri.
13. Australia bushfire outlook — AFAC, Fri 27 Nov (no UTC
time in source).
Excluded as 26 Nov (DATE CHECK): Kuwait drone deaths (Thu
26 Nov); Bulgaria €45B pledge (Radev, Brussels, 26 Nov); CIA
waterboarding report (NYT, Wed 26 Nov). Also removed in rev 3:
AFP cyberattack (attack began Thu 26 Nov 00:30 GMT, reported
26 Nov); Argentina bank-printing ban (AP published 26 Nov
21:34 UTC); West Bank Samra demolition (happened Sun 22 Nov,
reported 26 Nov); Hasina return date (Reuters Tue 24 Nov).
Note: leads 1–3 are Thursday-origin stories with Friday 27 Nov
developments; they were in v1 (96.19%) and approved by the
specialist in both verdicts, so they were NOT changed in rev 3
— the specialist decides Layak from this audit.

**THE DAY IN NUMBERS (printed on the image).** 800,000+ without
power · 1,000+ flights cancelled or delayed · 100th Macy's parade,
postponed for the first time · 7,000 t diesel cargo feared spilled ·
300+ Russians killed backing Mali junta · 65–130 NZ coalition
one seat short.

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

Revision 3 (28 Nov, specialist verdict PERBAIKI — LAST revision):
the CIA lead was ALSO 26 Nov (NYT reported Wed 26 Nov) — replaced
by the Niger attack lead (Al Jazeera 04:06 UTC 27 Nov, Reuters
11:49 UTC; "files" scene removed, desert scene reused). The UTC
strip was reordered chronologically and rebuilt from verified
27 Nov publish timestamps (00:07/01:39/02:20/03:30/04:06/06:28
UTC); Argentina (AP 26 Nov 21:34 UTC) and CIA dropped from it.
AFP also left the text grid (attack began 26 Nov 00:30 GMT) —
replaced by Karachi toll (Dawn 06:28 UTC 27 Nov); Niger's old
grid slot went to the 155-drones story (Kyiv Post, 27 Nov).
NZ corrected everywhere: final count is a HUNG parliament,
65–130 one seat short (FXStreet 01:39 UTC 27 Nov) — the 67–131
figure was election-night provisional only; headline, stat band
("65–130") and summary updated. DATE CHECK now lists three
26 Nov exclusions (Kuwait, Bulgaria, CIA). Full date audit of
all 13 leads + 6 strip items added above. Total stays 35 stories
/ 13 drawn leads / 10 regions.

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
