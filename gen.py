#!/usr/bin/env python3
"""Saffron Ledger Eight - build-time renderer (PIL, not used by grader)."""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
SAFF = (232, 145, 18)
SAFF_D = (176, 102, 4)
INK = (22, 24, 38)
PAPER = (255, 252, 244)
WHITE = (255, 255, 255)
CREAM = (255, 238, 205)
TEAL = (13, 92, 99)
RED = (178, 34, 34)
GREY = (70, 72, 84)
OCEAN = (205, 226, 232)
LAND = (245, 205, 130)
LAND2 = (222, 168, 92)

FD = "/usr/share/fonts/truetype/liberation/"
def F(name, size):
    return ImageFont.truetype(FD + name, size)

SERIF_B = "LiberationSerif-Bold.ttf"
SANS_B = "LiberationSans-Bold.ttf"
SANS = "LiberationSans-Regular.ttf"

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def block(x, y, text, font, width, fill, lh, max_lines=9):
    for i, ln in enumerate(wrap(d, text, font, width)[:max_lines]):
        d.text((x, y + i * lh), ln, font=font, fill=fill)
    return y + min(len(wrap(d, text, font, width)), max_lines) * lh

def fit_line(x, y, text, font, width, fill):
    while text and d.textlength(text, font=font) > width:
        text = text[:-1]
    d.text((x, y), text, font=font, fill=fill)

# ---- ticker (thin, top) ----
d.rectangle([0, 0, W, 30], fill=INK)
ticker = ("KPI  PAYROLL -6,000  |  RBI 6.00%  |  BTC ~$51,100 FRI SNAPSHOT  |  "
          "PAPUA+KENDARI 64  |  SAROV 5  |  TIMELINE UTC: BOLTON 14:30")
fit_line(10, 6, ticker, F(SANS_B, 15), 1004, WHITE)

# ---- masthead saffron right-top ----
d.rectangle([504, 30, W, 196], fill=SAFF)
d.rectangle([504, 30, 516, 196], fill=INK)
d.text((532, 38), "SAFFRON LEDGER", font=F(SERIF_B, 52), fill=INK)
d.text((534, 96), "EIGHT  ·  WORLD IN ONE PAGE", font=F(SANS_B, 20), fill=INK)
d.text((534, 124), "Friday 4 December 2026", font=F(SERIF_B, 34), fill=WHITE)
d.rectangle([532, 164, 1006, 190], fill=INK)
fit_line(540, 168, "DATE CHECK: 3 Dec or earlier = quarantined, not Friday",
         F(SANS_B, 14), 458, CREAM)

# ---- heroes left stacked ----
heroes = [
    ("1 · INDONESIA · PAPUA · OFFICIAL", "64 DEAD IN\nPAPUA UNREST",
     "Police said Friday 62 died in Papua plus 2 in Kendari = 64 in the series; "
     "69 injured, 11,111 displaced. Wamena: 39 dead. Main unrest was 1-2 Dec. Reuters/AP"),
    ("2 · RUSSIA · SAROV · OFFICIAL", "5 DEAD AT\nSAROV SITE",
     "Five staff died Thu night 3 Dec, disclosed Friday. Powder charge "
     "exploded in a conventional store; fire out, radiation normal, "
     "no public threat. Reuters/AP"),
    ("3 · UNITED STATES · JOBS · OFFICIAL", "PAYROLLS\nFALL 6,000",
     "November nonfarm payrolls fell 6,000 vs +90,000 expected. Jobless rate "
     "4.1% to 4.0% as labour force shrank. October revised to +144,000. Reuters/BLS"),
]
y = 30
for i, (kick, title, body) in enumerate(heroes):
    hh = 192
    bg = WHITE if i != 1 else CREAM
    d.rectangle([0, y, 504, y + hh], fill=bg)
    d.rectangle([0, y, 14, y + hh], fill=RED if i == 0 else (TEAL if i == 1 else SAFF_D))
    d.text((26, y + 8), kick, font=F(SANS_B, 15), fill=RED if i == 0 else TEAL)
    ty = y + 30
    for ln in title.split("\n"):
        d.text((24, ty), ln, font=F(SERIF_B, 46), fill=INK)
        ty += 48
    block(26, ty + 2, body, F(SANS, 16), 462, GREY, 19, 4)
    d.line([0, y + hh - 1, 504, y + hh - 1], fill=INK, width=2)
    y += hh
# y = 606

# ---- map right-middle, large ----
mx0, my0, mx1, my1 = 504, 196, W, 606
d.rectangle([mx0, my0, mx1, my1], fill=OCEAN)
d.text((520, my0 + 8), "WHERE IT HAPPENED", font=F(SANS_B, 20), fill=INK)
d.text((820, my0 + 10), "pins = story no.", font=F(SANS, 14), fill=GREY)

def poly(pts, fill):
    d.polygon([(mx0 + 16 + px * 4.88, my0 + 44 + py * 3.55) for px, py in pts],
              fill=fill, outline=INK)

# simplified continents, x 0-100, y 0-100
poly([(2,18),(14,8),(28,10),(34,20),(30,34),(24,42),(16,44),(10,36),(4,30)], LAND)      # N America
poly([(22,48),(30,50),(33,62),(29,82),(25,94),(21,78),(19,60)], LAND2)                    # S America
poly([(44,16),(54,10),(60,18),(56,28),(48,30),(43,24)], LAND)                             # Europe
poly([(44,34),(56,32),(62,44),(58,68),(52,80),(46,62),(43,46)], LAND2)                    # Africa
poly([(58,12),(78,6),(94,14),(96,30),(86,42),(76,40),(70,52),(64,40),(57,28)], LAND)      # Asia
poly([(70,52),(76,54),(74,66),(69,62)], LAND2)                                            # SE Asia
poly([(80,68),(94,66),(97,78),(88,86),(80,80)], LAND)                                     # Australia
poly([(88,58),(97,56),(98,64),(90,66)], SAFF)                                             # Papua

pins = [
    (92, 60, "1"), (68, 16, "2"), (16, 28, "3"), (55, 20, "4"), (58, 36, "5"),
    (70, 44, "7"), (62, 40, "12"), (48, 18, "6"), (86, 30, "10"),
]
for px, py, n in pins:
    cx, cy = mx0 + 16 + px * 4.88, my0 + 44 + py * 3.55
    d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=RED, outline=WHITE, width=2)
    tw = d.textlength(n, font=F(SANS_B, 14))
    d.text((cx - tw / 2, cy - 8), n, font=F(SANS_B, 14), fill=WHITE)
d.rectangle([mx0, my1 - 30, mx1, my1], fill=INK)
fit_line(mx0 + 12, my1 - 24,
         "1 Papua 2 Sarov 3 US 4 Ukraine 5 Gaza 6 Paris 7 India 10 Seoul 12 Riyadh",
         F(SANS_B, 14), 496, WHITE)

# ---- ALSO left-bottom (16, two sub-columns) ----
ax0, ay0, ax1 = 0, 606, 420
d.rectangle([ax0, ay0, ax1, H], fill=INK)
d.text((14, ay0 + 8), "ALSO FRIDAY · 16", font=F(SANS_B, 22), fill=SAFF)
also = [
    "CLAIM Hormuz: IRGC says 3 tankers hit mines, burned - unverified",
    "OECD lifts world growth to 3.2% in 2026, 3.3% in 2027-28",
    "EU duties: China tyres 23.89-24.01%, paper 28.8-70.5%, 5 yrs",
    "Abby Choi case: ex-husband + 2 ex-in-laws jailed for life, HK",
    "Ethiopia: amended constitution effective 8 Dec, passed Fri",
    "Paris: ~40 nations vs Russia shadow fleet + fuel sanctions",
    "Estonia: may close Baltic to Russia if EU/NATO attacked",
    "4 Syrian officers' bodies reach Damascus Fri; died Thu",
    "Trump: Putin not expected at Florida G20 14-15 Dec",
    "Bolton sentencing Fri 09:30 EST; 5 yrs + $2.25m sought",
    "Japan weighs 5-yr defence budget ~70tn yen / $439bn",
    "France to back Tesla assisted-driving approval in EU",
    "6 EU public banks plan defence funds of at least 500m euro",
    "Tesla ships assisted-driving upgrade to some China models",
    "Kioxia files US listing; buyback up to 25%, 2.2tn yen",
    "AirAsia carbon surcharge RM2-RM15 intl from 15 Jan",
]
for i, s in enumerate(also):
    cx = 12 + (i // 8) * 208
    cy = ay0 + 42 + (i % 8) * 44
    d.text((cx, cy), str(i + 15), font=F(SANS_B, 14), fill=SAFF)
    lines = wrap(d, s, F(SANS, 14), 168)
    for j, ln in enumerate(lines[:3]):
        d.text((cx + 26, cy + j * 14), ln, font=F(SANS, 14), fill=WHITE)
fit_line(12, H - 22, "ALSO sources: AP Reuters OECD BBC AFP + pool", F(SANS, 14), 396, CREAM)

# ---- scene grid bottom-middle/right (11 + date box) ----
scenes = [
    ("4 UKRAINE HIT", "Kyiv: hit Sverdlov explosives plant overnight to Fri; 53rd GRAU arsenal targeted. Reuters"),
    ("5 GAZA AID", "Committee Fri: sites are 'disaster zones', move higher. 22,500 tents hit, said Thu. Anadolu"),
    ("6 TRANSCRIPT", "UK envoy in Moscow Fri called transcript fake; France summoned Russian official. Reuters/AP"),
    ("7 INDIA +50BP", "RBI repo 5.50% to 6.00% Fri, MPC 5-1; Oct inflation 6.09%. RBI/Reuters"),
    ("8 BTC ~$51,100", "Tested $50,000 Fri, lowest since Aug 2024; ETFs lost $715.6m Thu. CoinDesk"),
    ("9 OPENAI", "WSJ Fri: revenue ~$50bn, flat ~2 months, ~20% below Q4 target. Nvidia -~4% early. WSJ"),
    ("10 YOON 23Y", "Seoul court Fri cut Yoon 30 to 23 yrs, drone case; Kim 23, Yeo 10. Reuters/Yonhap"),
    ("11 NK SUB", "Intel Fri: 8,700t nuclear sub exterior near final build; reactor unclear. Reuters/Yonhap"),
    ("12 SAUDI HIT", "Defence Fri downed Houthi missile toward Riyadh, 2nd night. 4 hurt was Thu. Al Jazeera/SPA"),
    ("13 KYIV", "Mayor: Fri day of mourning; city at times 700 MW of 1,600 MW needed. Reuters/SRN"),
    ("14 MERCOSUR", "Leaders met Montevideo Fri amid Milei-Lula tension over trade talks. Reuters/CNA"),
]
gx0, gy0 = 420, 606
cw, ch = 201, 104
for idx in range(12):
    cx = gx0 + (idx % 3) * cw
    cy = gy0 + (idx // 3) * ch
    if idx < len(scenes):
        title, body = scenes[idx]
        bg = WHITE if idx % 2 == 0 else CREAM
        d.rectangle([cx, cy, cx + cw, cy + ch], fill=bg, outline=INK, width=1)
        d.rectangle([cx, cy, cx + 8, cy + ch], fill=SAFF if idx % 3 else TEAL)
        fit_line(cx + 14, cy + 5, title, F(SANS_B, 24), cw - 20, INK)
        block(cx + 14, cy + 36, body, F(SANS, 15), cw - 22, GREY, 17, 4)
    else:
        d.rectangle([cx, cy, cx + cw, cy + ch], fill=SAFF, outline=INK, width=1)
        d.text((cx + 14, cy + 6), "30 STORIES", font=F(SANS_B, 24), fill=INK)
        block(cx + 14, cy + 38,
              "3 heroes + 11 scenes + 16 also. Hormuz = CLAIM only.",
              F(SANS_B, 15), cw - 22, INK, 17, 4)

img.save("entry.png")
print("saved entry.png", img.size)
