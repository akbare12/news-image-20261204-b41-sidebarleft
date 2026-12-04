#!/usr/bin/env python3
"""Sidebar-left broadsheet for Friday 4 December 2026. Deterministic PIL render."""
from PIL import Image, ImageDraw, ImageFont
import math, os

W = H = 1024
CREAM = (246, 238, 220); PAPER = (252, 248, 235); INK = (24, 24, 28)
NAVY = (18, 32, 54); NAVY2 = (27, 48, 76); RED = (190, 32, 38)
RED2 = (214, 64, 52); GOLD = (201, 151, 52); TEAL = (22, 112, 110)
GREY = (92, 88, 80); LIGHT = (232, 222, 198); WHITE = (255, 255, 252)
FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size): return ImageFont.truetype(FD + name, size)
SER = lambda s: F("DejaVuSerif-Bold.ttf", s)
SERr = lambda s: F("DejaVuSerif.ttf", s)
SAN = lambda s: F("DejaVuSans.ttf", s)
SANB = lambda s: F("DejaVuSans-Bold.ttf", s)

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img, "RGBA")

def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width or not cur: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def text(x, y, s, font, fill=INK, anchor="la", spacing=2):
    d.multiline_text((x, y), s, font=font, fill=fill, anchor=anchor, spacing=spacing)

def fit(s, font_fn, maxw, start):
    size = start
    while size > 7 and d.textlength(s, font=font_fn(size)) > maxw: size -= 1
    return font_fn(size)

# ---------- left rail ----------
d.rectangle([0, 0, 274, H], fill=NAVY)
d.rectangle([274, 0, 282, H], fill=RED)
for i in range(0, H, 64): d.line([0, i, 274, i], fill=(255, 255, 255, 14), width=1)
text(18, 14, "THE WORLD IN ONE PAGE", SANB(13), GOLD)
text(18, 34, "FRIDAY", SER(52), WHITE)
text(18, 94, "4 DECEMBER", SER(31), WHITE)
text(18, 134, "2026", SER(37), RED2)
d.rectangle([18, 178, 256, 202], fill=RED)
text(137, 182, "41 STORIES  ·  13 LEAD CARDS", SANB(12), WHITE, "ma")
text(18, 210, "Papua toll 64 · Sarov 5 dead ·\nHormuz claim · payrolls -6,000", SAN(11), (220, 226, 238), spacing=3)

# dot-matrix world map in the rail
MX, MY, MW, MH = 14, 258, 246, 150
d.rectangle([MX-4, MY-22, MX+MW+4, MY+MH+8], fill=CREAM, outline=GOLD, width=2)
text(MX, MY-19, "WHERE IT HAPPENED  ·  PINS 1-13", SANB(10), RED)
# coarse continent blobs (lon/lat ellipses): cx, cy, rx, ry in map fractions
BLOBS = [(.16,.30,.13,.16),(.24,.42,.07,.08),(.27,.68,.07,.17),(.47,.28,.05,.09),
         (.52,.55,.09,.20),(.63,.30,.16,.15),(.72,.48,.07,.10),(.84,.72,.07,.08),
         (.90,.34,.04,.06),(.40,.18,.05,.06)]
for gy in range(30):
    for gx in range(50):
        fx, fy = gx/49, gy/29
        if any(((fx-cx)/rx)**2 + ((fy-cy)/ry)**2 < 1 for cx, cy, rx, ry in BLOBS):
            px, py = MX + fx*MW, MY + fy*MH
            d.ellipse([px-1.6, py-1.6, px+1.6, py+1.6], fill=NAVY2)
PINS = {1:(.86,.62),2:(.63,.20),3:(.57,.27),4:(.52,.41),5:(.61,.38),6:(.47,.24),
        7:(.21,.33),8:(.68,.47),9:(.31,.27),10:(.14,.41),11:(.85,.36),12:(.83,.28),13:(.56,.48)}
for n, (fx, fy) in PINS.items():
    px, py = MX + fx*MW, MY + fy*MH
    d.ellipse([px-8, py-8, px+8, py+8], fill=RED, outline=WHITE, width=1)
    text(px, py-6, str(n), SANB(9), WHITE, "ma")

# key numbers, stacked in rail
d.rectangle([10, 432, 264, 716], fill=CREAM)
text(18, 438, "THE DAY IN NUMBERS", SANB(12), RED)
NUMS = [("64", "dead: 62 Papua + 2 Kendari"), ("11,111", "displaced in Papua unrest"),
        ("-6,000", "US Nov payrolls (fcst +90k)"), ("6.00%", "India repo rate, +50 bp"),
        ("$50k", "Bitcoin tested, ~$51,100"), ("$50bn", "OpenAI annualised revenue")]
y = 460
for big, lab in NUMS:
    text(18, y, big, SER(25), NAVY)
    text(118, y+8, lab, SAN(10), INK)
    d.line([18, y+36, 256, y+36], fill=(160, 150, 130), width=1)
    y += 42

# honest timeline
text(18, 722, "TIMELINE  ·  ONLY VERIFIED TIMES", SANB(11), GOLD)
TL = [("Thu night", "Sarov blast; revealed Fri"), ("Overnight", "Hormuz mine claim (IRGC)"),
      ("08:00 GMT", "STOXX 600 -0.25% at open"), ("09:30 EST", "Bolton sentencing hearing"),
      ("12:47 UTC", "M5.3 quake, Solomon Islands"), ("Friday", "Payrolls, RBI hike, Yoon ruling")]
y = 744
d.line([26, y+4, 26, y+6*30], fill=RED2, width=2)
for when, what in TL:
    d.ellipse([21, y+3, 31, y+13], fill=RED, outline=WHITE, width=1)
    text(38, y, when, SANB(10), WHITE)
    text(38, y+13, what, SAN(9), (200, 210, 226))
    y += 30
d.rectangle([14, 934, 260, 1010], fill=(13, 24, 42), outline=GOLD, width=1)
text(137, 942, "READ THE DATE FIRST", SANB(12), GOLD, "ma")
text(137, 962, "Friday developments only.\nEarlier events keep\ntheir real dates.", SAN(10), WHITE, "ma", spacing=2)

# ---------- right side: ticker ----------
RX = 290
d.rectangle([282, 0, W, 46], fill=NAVY)
text(RX, 7, "PAPUA 64 DEAD  ·  SAROV 5  ·  HORMUZ CLAIM  ·  US PAYROLLS -6,000  ·  RBI 6.00%", SANB(14), GOLD)
text(RX, 27, "Bitcoin tests $50,000  ·  OpenAI ~$50bn flat  ·  Yoon 23 years  ·  Saudi intercepts missile", SAN(11), (255, 224, 218))

CARDS = [
 (1,"INDONESIA · PAPUA","OFFICIAL","64 dead in Papua-Kendari toll",
  "Police Fri: 62 dead in Papua + 2 in Kendari, 69 injured, 11,111 displaced; Wamena 39 dead. Riots mainly Dec 1-2.",
  "Reuters · AP","mountain","WHY: displacement on this scale."),
 (2,"RUSSIA · NUCLEAR","OFFICIAL","5 killed at Sarov weapons centre",
  "Thu night Dec 3, revealed Fri: gunpowder charge self-detonated at conventional-ammo site. Fire out; radiation normal.",
  "Reuters · AP","factory","WHY: not a nuclear accident."),
 (3,"UKRAINE · WAR","REPORTED","Ukraine says it hit explosives plant",
  "Sverdlov plant, Dzerzhinsk (Nizhny Novgorod), overnight into Fri; Arsenal 53 also targeted. Governor: 2 sites damaged.",
  "Reuters · Ukraine GS","drone","WHY: deep strikes on war industry."),
 (4,"GAZA · AID","REPORTED","Gaza camps called 'disaster zones'",
  "Winter committee Fri urged move to higher ground. 22,500 tents flooded/damaged (Thu); boy, 5, drowned Wed.",
  "Anadolu · ANTARA","tents",""),
 (5,"IRAN · HORMUZ","CLAIM","IRGC claims 3 tankers hit mines",
  "Overnight in the Strait, burning: 2 north of Khasab, 1 near Musandam. No names or casualties; unverified.",
  "AP · Arab News","tanker",""),
 (6,"RUSSIA · UK/FRANCE","CONFIRMED","Transcript row escalates",
  "UK envoy Nigel Casey at Russian MFA Fri called Burnham-Macron transcript fake; France summoned Russian official.",
  "Reuters · AP","phone",""),
 (7,"UNITED STATES · JOBS","OFFICIAL","Payrolls fall 6,000 in November",
  "Far below +90,000 forecast; jobless 4.1% to 4.0% as labour force shrank. October revised to +144,000.",
  "Reuters · BLS","chart",""),
 (8,"INDIA · RATES","OFFICIAL","RBI hikes repo rate to 6.00%",
  "+50 bp from 5.50%, MPC 5-1. Oct retail inflation 6.09%, above 6% ceiling; calibrated tightening stays.",
  "RBI · Reuters","bank",""),
 (9,"MARKETS · CRYPTO","TODAY","Bitcoin tests $50,000",
  "Around $51,100 in Friday snapshot, lowest since Aug 2024. US spot BTC ETFs lost $715.6m on Thursday.",
  "CoinDesk · Reuters","coin",""),
 (10,"TECH · OPENAI","REPORTED","OpenAI revenue flat near $50bn",
  "Annualised to end-Nov, flat ~2 months, ~20% below Q4 internal target (WSJ). Nvidia about -4% early.",
  "WSJ · Investopedia","chip",""),
 (11,"SOUTH KOREA · COURTS","CONFIRMED","Yoon sentence cut: 30 to 23 years",
  "Seoul appeals court Fri, N. Korea drone case tied to 2024 martial-law pretext. Kim 23y; Yeo 10y.",
  "Reuters · Yonhap","court",""),
 (12,"NORTH KOREA · SUB","REPORTED","Nuclear sub exterior nearing end",
  "S. Korean intel Fri: first nuclear-powered sub, said 8,700t, final construction stage. Reactor unclear.",
  "Reuters · Yonhap","sub",""),
 (13,"SAUDI ARABIA · HOUTHI","REPORTED","Saudi intercepts Houthi missile",
  "Cruise missile toward Riyadh region Fri, second straight night. Debris injuring 4 was Thursday.",
  "Al Jazeera · SPA","shield",""),
]

def scene(kind, x, y, w, h, seed):
    cols = [(NAVY2, GOLD), (TEAL, CREAM), (RED2, NAVY), (GOLD, NAVY2)]
    bg, fg = cols[seed % len(cols)]
    d.rectangle([x, y, x+w, y+h], fill=bg)
    cx, cy = x + w/2, y + h/2
    if kind == "mountain":
        d.polygon([(x+8,y+h-4),(x+w*.38,y+6),(x+w*.62,y+h-4)], fill=fg)
        d.polygon([(x+w*.45,y+h-4),(x+w*.72,y+12),(x+w-8,y+h-4)], fill=WHITE)
        d.ellipse([x+w-30,y+5,x+w-14,y+21], fill=RED2)
    elif kind == "factory":
        d.rectangle([x+14,y+h-22,x+w-34,y+h-4], fill=fg)
        d.rectangle([x+w-30,y+8,x+w-20,y+h-4], fill=WHITE)
        for i in range(5): d.line([cx,cy-6,cx+math.cos(i*1.25)*22,cy-6+math.sin(i*1.25)*14], fill=RED2, width=3)
    elif kind == "drone":
        d.ellipse([cx-10,cy-6,cx+10,cy+6], fill=WHITE)
        for dx,dy in [(-26,-12),(26,-12),(-26,12),(26,12)]:
            d.line([cx,cy,cx+dx,cy+dy], fill=fg, width=3); d.ellipse([cx+dx-7,cy+dy-3,cx+dx+7,cy+dy+3], outline=WHITE, width=2)
        d.rectangle([x+10,y+h-14,x+52,y+h-4], fill=fg)
    elif kind == "tents":
        for i in range(4):
            tx = x+12+i*(w-24)/4
            d.polygon([(tx,y+h-8),(tx+16,y+12),(tx+32,y+h-8)], fill=WHITE if i%2 else fg)
        d.rectangle([x,y+h-7,x+w,y+h], fill=(70,140,190))
    elif kind == "tanker":
        d.polygon([(x+12,cy+8),(x+w-16,cy+8),(x+w-30,y+h-6),(x+26,y+h-6)], fill=fg)
        d.rectangle([x+w-44,cy-14,x+w-28,cy+8], fill=WHITE)
        d.ellipse([x+24,cy-16,x+40,cy], fill=INK)
        for i in range(6): d.line([x+24+8,cy-8,x+24+8+math.cos(i)*13,cy-8+math.sin(i)*13], fill=INK, width=2)
        d.arc([x+8,y+h-16,x+w-8,y+h+8], 0, 180, fill=WHITE, width=2)
    elif kind == "phone":
        d.rounded_rectangle([cx-34,y+6,cx-6,y+h-6], 5, fill=WHITE)
        d.rounded_rectangle([cx+6,y+6,cx+34,y+h-6], 5, fill=fg)
        for i in range(3):
            d.line([cx-28,y+14+i*9,cx-12,y+14+i*9], fill=NAVY, width=2)
            d.line([cx+12,y+14+i*9,cx+28,y+14+i*9], fill=NAVY, width=2)
        d.line([cx-4,cy,cx+4,cy], fill=RED, width=3)
    elif kind == "chart":
        pts = [(x+14,y+10),(x+w*.35,y+16),(x+w*.55,y+12),(x+w*.75,y+h-14),(x+w-14,y+h-8)]
        d.line(pts, fill=RED2, width=4)
        for px,py in pts: d.ellipse([px-4,py-4,px+4,py+4], fill=WHITE)
        d.line([x+12,y+h-6,x+w-10,y+h-6], fill=fg, width=2)
    elif kind == "bank":
        d.polygon([(x+16,y+16),(cx,y+4),(x+w-16,y+16)], fill=fg)
        for i in range(5):
            bx = x+22+i*(w-44)/4; d.rectangle([bx-4,y+18,bx+4,y+h-10], fill=WHITE)
        d.rectangle([x+14,y+h-9,x+w-14,y+h-4], fill=fg)
        text(cx, y+16, "%", SANB(16), RED, "ma")
    elif kind == "coin":
        d.ellipse([cx-22,y+4,cx+22,y+h-4], fill=GOLD, outline=WHITE, width=2)
        text(cx, cy-13, "B", SER(24), NAVY, "ma")
        d.line([(x+10,y+8),(x+34,y+h-10),(cx-26,y+h-14)], fill=RED2, width=3)
        d.line([(cx+26,y+12),(x+w-12,y+h-8)], fill=RED2, width=3)
    elif kind == "chip":
        d.rounded_rectangle([cx-20,y+7,cx+20,y+h-7], 4, fill=WHITE)
        d.rounded_rectangle([cx-10,cy-9,cx+10,cy+9], 3, fill=RED)
        for i in range(4):
            px = cx-15+i*10
            d.line([px,y+7,px,y+1], fill=fg, width=2); d.line([px,y+h-7,px,y+h-1], fill=fg, width=2)
    elif kind == "court":
        d.polygon([(x+14,y+15),(cx,y+4),(x+w-14,y+15)], fill=WHITE)
        for i in range(4):
            bx = x+24+i*(w-48)/3; d.rectangle([bx-4,y+17,bx+4,y+h-12], fill=fg)
        d.rectangle([x+12,y+h-10,x+w-12,y+h-4], fill=WHITE)
        d.line([x+w-30,y+h-22,x+w-16,y+h-12], fill=GOLD, width=4)
    elif kind == "sub":
        d.rounded_rectangle([x+12,cy-2,x+w-12,cy+14], 8, fill=fg)
        d.rectangle([cx-12,cy-14,cx+8,cy-2], fill=WHITE)
        d.polygon([(x+w-12,cy),(x+w-2,cy-8),(x+w-2,cy+16)], fill=WHITE)
        for i in range(4): d.ellipse([x+26+i*22,cy+3,x+33+i*22,cy+10], fill=NAVY)
        d.arc([x+8,y+2,x+w-8,y+22], 0, 180, fill=WHITE, width=2)
    elif kind == "shield":
        d.polygon([(cx,y+4),(cx+24,y+10),(cx+20,y+h-8),(cx,y+h-3),(cx-20,y+h-8),(cx-24,y+10)], fill=fg, outline=WHITE)
        d.line([x+14,y+h-8,cx-6,cy+2], fill=RED2, width=4)
        d.polygon([(cx-6,cy+2),(cx-18,cy),(cx-10,cy+12)], fill=RED2)
    else:
        d.ellipse([cx-16,cy-16,cx+16,cy+16], fill=fg)

def card(c, x, y, w, h, lead=False):
    n, kick, badge, head, body, src, kind, why = c
    d.rectangle([x, y, x+w, y+h], fill=PAPER, outline=(190, 178, 150), width=1)
    d.rectangle([x, y, x+5, y+h], fill=RED if n % 3 == 1 else NAVY)
    sh = 38 if lead else 30
    scene(kind, x+5, y, w-5, sh, n)
    d.ellipse([x+10, y+5, x+32, y+27], fill=RED, outline=WHITE, width=2)
    text(x+21, y+8, str(n), SANB(12), WHITE, "ma")
    bw = d.textlength(badge, font=SANB(8)) + 12
    d.rectangle([x+w-bw-6, y+5, x+w-6, y+20], fill=WHITE)
    text(x+w-bw, y+7, badge, SANB(8), RED if badge == "CLAIM" else NAVY)
    ty = y + sh + 3
    text(x+11, ty, kick, SANB(8), RED); ty += 11
    hf = SER(16 if lead else 13)
    for ln in wrap(head, hf, w-20)[:2]:
        text(x+11, ty, ln, hf, INK); ty += 17 if lead else 14
    bf = SAN(9)
    for ln in wrap(body, bf, w-20)[:3]:
        text(x+11, ty, ln, bf, (52, 50, 48)); ty += 10
    if why: text(x+11, ty, why, SANB(8), TEAL); ty += 11
    text(x+11, y+h-13, src, SANB(8), GREY)

ROWS = [(132, [356, 356]), (122, [232, 232, 236]), (122, [258, 206, 236]),
        (122, [206, 258, 236]), (122, [356, 356])]
idx, cy = 0, 52
for ri, (rh, widths) in enumerate(ROWS):
    cx = RX
    for wdt in widths:
        if idx < len(CARDS): card(CARDS[idx], cx, cy, wdt, rh, lead=(ri == 0))
        cx += wdt + 12; idx += 1
    cy += rh + 8

ALSO = [
 "OECD lifts world growth to 3.2% in 2026, 3.3% 2027-28 — OECD · Reuters",
 "EU duties: China tyres 23.89-24.01%, thermal paper to 70.5% — Reuters · MLex",
 "Mercosur leaders meet in Montevideo amid Milei-Lula tension — Reuters · CNA",
 "Abby Choi ex-husband, 2 ex-in-laws guilty, life jail, HK — AP · BBC",
 "Ethiopia: amended constitution effective Dec 8 — Abay/Fana · EBC",
 "Paris: ~40 nations on Russian 'shadow fleet' sanctions — Reuters · Le Monde",
 "Estonia warns it would close Baltic to Russia if attacked — RND · DW",
 "Kyiv mourning; sometimes 700 MW of 1,600 MW needed — Reuters · SRN",
 "Bodies of 4 Syrian officers arrive Damascus; died Thu — SANA · MEE",
 "Trump: Putin not expected at Florida G20, Dec 14-15 — AP · NY Post",
 "Bolton sentencing Fri 09:30 EST; sought 5 yrs + $2.25m — Reuters · AP",
 "Japan weighs ¥70tn ($439bn) 5-yr defence budget — Reuters · TU",
 "France to back EU Tesla assisted-driving approval — Reuters · CB",
 "Six EU public banks plan ≥€500m defence infra funds — Reuters · Euronext",
 "Tesla sends assisted-driving upgrade to some China cars — Reuters · CNC",
 "Kioxia files US listing; buyback up to 25%, ¥2.2tn — Reuters · Morningstar",
 "AirAsia carbon surcharge RM2-RM15 intl from Jan 15 — Reuters · AFP",
 "Sensex +429.57 to 83,796.94; Nifty 25,698.90 — Hindu BL · TradeBrains",
 "STOXX 600 -0.25% to 654.91 at 08:00 GMT open — Reuters · Sharecast",
 "Brent ~$93, gold ~$3,735/oz in Friday snapshot — Moneycontrol · HBL",
 "Verstappen fastest Abu Dhabi FP1, 1:26.381 — BBC · F1i",
 "Real Madrid extend captain Valverde to 30 Jun 2031 — RM · Reuters",
 "Andhra chase 204/5, beat Punjab, first SMAT final — IANS · UniqueScores",
 "KL Rahul replaces Shreyas Iyer as India ODI vice-capt — Reuters · ESPNcric",
 "Capt Amarinder Singh quits BJP, returns to Congress — HBL · Devdiscourse",
 "Esther Wanja Muthoni back in Kenya with baby Fri — People Daily",
 "M5.3 quake 12:47 UTC, 113 km NW of Lata, Solomons — USGS · EarthAlerts",
 "Baroda 167/3 chase 162, beat Vidarbha by 7 wkts — Hollywoodbets · TWN",
]
ay = cy + 2
d.rectangle([RX, ay, 1014, ay+20], fill=GOLD)
text(RX+8, ay+3, "ALSO TODAY  14-41  ·  ASIA-PACIFIC · EUROPE · AMERICAS · MIDDLE EAST · MARKETS · SPORT", SANB(11), NAVY)
ay += 24
for col in range(2):
    for row in range(14):
        i = col*14 + row
        x = RX + col*368; yy = ay + row*12
        text(x, yy, str(14+i), SANB(9), RED)
        f = fit(ALSO[i], SAN, 338, 9)
        text(x+24, yy, ALSO[i], f, INK)

dy = ay + 14*12 + 6
d.rectangle([RX, dy, 1014, 1016], fill=(148, 24, 30), outline=RED, width=2)
d.rectangle([RX, dy, RX+128, dy+22], fill=NAVY)
text(RX+64, dy+4, "DATE CHECK", SANB(12), WHITE, "ma")
text(RX+136, dy+4, "NOT Friday news — deliberately left out / kept at real date:", SANB(10), WHITE)
DC = ["González back in Venezuela — Thu", "Carney emissions admission — Thu",
      "Kyiv mall strike, 4 dead — Thu", "Nepal 3,915 missing as dead — Thu",
      "WMO El Niño warning — Thu", "Kim Jong Un home from China — Thu",
      "UBS billionaires report — Thu", "Europa Clipper flyby — Thu 20:14 UTC",
      "One-tanker Hormuz claim — Thu", "Gaza 22,500 tents — Thu; child — Wed"]
for col in range(2):
    for row in range(5):
        i = col*5 + row
        text(RX+10+col*368, dy+28+row*13, "✕ " + DC[i], SAN(9), WHITE)
text(1014, 1002, "Sources on every story · claims labelled", SANB(8), (255, 220, 210), "ra")

if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, optimize=True)
    print(out, img.size, os.path.getsize(out))
