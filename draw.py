#!/usr/bin/env python3
"""Original front-page illustration for Sunday 6 December 2026 world news.
Stories (reported 5-6 Dec 2026):
 1. Bitcoin crash to ~$43k, Fear & Greed 9, $3.6bn liquidations amid
    AI/quantum encryption fears (Investopedia, QNC, Finnhub 6 Dec).
 2. Former US Army Maj. Nidal Hasan executed by firing squad at Fort Hood,
    Texas, where he killed 13 people (reported 6 Dec).
 3. Expressway tunnel blaze in eastern China kills 26 after a truck fire
    (state media, reported 5-6 Dec).
All graphics are drawn from scratch with PIL; no photos or logos.
"""
from PIL import Image, ImageDraw, ImageFont
import textwrap, math

W = H = 1024
PAPER = (247, 240, 224); INK = (20, 20, 24); RED = (190, 30, 35)
NAVY = (18, 38, 74); TEAL = (0, 105, 110); GOLD = (222, 150, 30)
GREY = (90, 86, 78); LIGHT = (255, 252, 244)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def F(path, size): return ImageFont.truetype(path, size)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def wrap(draw, text, font, x, y, width, fill=INK, leading=1.12, align="left"):
    # word-wrap by pixel width
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    lh = int(font.size * leading)
    for ln in lines:
        xx = x
        if align == "center": xx = x + (width - draw.textlength(ln, font=font)) / 2
        draw.text((xx, y), ln, font=font, fill=fill)
        y += lh
    return y

def center(text, font, y, fill=INK):
    d.text(((W - d.textlength(text, font=font)) / 2, y), text, font=font, fill=fill)
    return y + int(font.size * 1.15)

# ---- masthead ----
d.rectangle([0, 0, W, 10], fill=RED)
y = center("THE WORLD TODAY", F(SERIF, 64), 20)
y = center("Sunday  •  6 December 2026", F(SANS, 32), y + 2, fill=RED)
d.line([48, y + 8, W - 48, y + 8], fill=INK, width=4)
d.line([48, y + 16, W - 48, y + 16], fill=INK, width=1)
top = y + 30

# ---- lead story: crypto crash (left text, right chart) ----
d.text((48, top), "MARKETS  •  GLOBAL", font=F(SANS, 22), fill=TEAL)
y = wrap(d, "BITCOIN CRASH DEEPENS", F(SERIF, 50), 48, top + 30, 560)
y = wrap(d, "BTC near $43,000; fear hits 9/100", F(SANS, 28), 48, y + 4, 540, fill=RED)
y = wrap(d, "A weekend rout wiped out $3.6bn in leveraged bets. Warnings "
            "that AI may weaken today's encryption rattled holders; Bitcoin "
            "is down about 40% in a month.",
         F(SANS_R, 24), 48, y + 8, 530, leading=1.22)

# chart panel
cx0, cy0, cx1, cy1 = 610, top + 28, 976, top + 272
d.rounded_rectangle([cx0, cy0, cx1, cy1], 14, fill=NAVY)
d.text((cx0 + 20, cy0 + 14), "BTC / USD", font=F(SANS, 22), fill=(180, 205, 255))
d.text((cx0 + 20, cy0 + 42), "$43,168", font=F(SANS, 44), fill=LIGHT)
d.text((cx0 + 20, cy0 + 94), "-3.7% today", font=F(SANS, 24), fill=(255, 120, 120))
pts = [(0, .18), (.16, .12), (.30, .30), (.45, .42), (.58, .38), (.72, .62), (.86, .78), (1, .92)]
xy = [(cx0 + 24 + px * (cx1 - cx0 - 48), cy0 + 128 + py * 104) for px, py in pts]
d.line(xy, fill=(255, 90, 90), width=6, joint="curve")
for px, py in xy: d.ellipse([px-6, py-6, px+6, py+6], fill=GOLD)
# coin
ccx, ccy, r = cx1 - 58, cy0 + 58, 34
d.ellipse([ccx-r, ccy-r, ccx+r, ccy+r], fill=GOLD, outline=(160, 100, 10), width=4)
bt = "B"; bf = F(SANS, 42)
d.text((ccx - d.textlength(bt, font=bf)/2, ccy - 26), bt, font=bf, fill=(90, 55, 0))
d.line([ccx-10, ccy-30, ccx-10, ccy+30], fill=(90, 55, 0), width=4)

mid = max(y, cy1) + 20
d.line([48, mid, W - 48, mid], fill=INK, width=3)

# ---- two columns ----
col_y = mid + 22
col_w = 440
# left: Fort Hood
x = 48
d.text((x, col_y), "UNITED STATES", font=F(SANS, 22), fill=TEAL)
yy = wrap(d, "Fort Hood attacker executed", F(SERIF, 38), x, col_y + 30, col_w)
yy = wrap(d, "Former Army Maj. Nidal Hasan was executed by firing squad at "
             "Fort Hood, Texas — the base where he fatally shot 13 people.",
         F(SANS_R, 23), x, yy + 6, col_w, leading=1.22)
# simple courthouse / columns icon
ix, iy = x + 10, yy + 14
d.polygon([(ix, iy+28), (ix+100, iy), (ix+200, iy+28)], fill=NAVY)
for i in range(5):
    d.rectangle([ix+12+i*42, iy+36, ix+30+i*42, iy+92], fill=NAVY)
d.rectangle([ix, iy+98, ix+200, iy+110], fill=NAVY)
d.text((ix+226, iy+10), "13", font=F(SERIF, 56), fill=RED)
d.text((ix+226, iy+74), "lives lost\nin the attack", font=F(SANS_R, 19), fill=GREY)

# divider
d.line([512, col_y, 512, H - 92], fill=(190, 180, 160), width=2)

# right: China tunnel fire
x = 540
d.text((x, col_y), "CHINA", font=F(SANS, 22), fill=TEAL)
yy2 = wrap(d, "Tunnel blaze kills 26", F(SERIF, 38), x, col_y + 30, col_w)
yy2 = wrap(d, "A truck fire trapped drivers in an expressway tunnel in "
              "eastern China. State media reported 26 people dead.",
         F(SANS_R, 23), x, yy2 + 6, col_w, leading=1.22)
# tunnel arch + flames
tx, ty = x + 20, yy2 + 12
d.pieslice([tx, ty, tx+230, ty+164], 180, 360, fill=(55, 55, 60))
d.rectangle([tx, ty+82, tx+230, ty+122], fill=(55, 55, 60))
d.pieslice([tx+36, ty+32, tx+194, ty+164], 180, 360, fill=(25, 22, 22))
d.rectangle([tx+36, ty+98, tx+194, ty+122], fill=(25, 22, 22))
for fx, fh, col in [(tx+70, 50, (235, 90, 20)), (tx+105, 72, (245, 140, 20)),
                    (tx+140, 48, (235, 90, 20)), (tx+105, 36, (255, 205, 60))]:
    d.polygon([(fx-17, ty+122), (fx, ty+122-fh), (fx+17, ty+122)], fill=col)
d.text((tx+256, ty+8), "26", font=F(SERIF, 56), fill=RED)
d.text((tx+256, ty+72), "dead in\ntunnel fire", font=F(SANS_R, 19), fill=GREY)

# ---- footer ticker ----
d.rectangle([0, H-64, W, H], fill=INK)
foot = "6 DEC 2026  •  BTC $43,168  •  FORT HOOD  •  CHINA TUNNEL"
ff = F(SANS, 23)
d.text(((W - d.textlength(foot, font=ff))/2, H-44), foot, font=ff, fill=LIGHT)

img.save("entry.png", optimize=True)
print("wrote entry.png", img.size)
