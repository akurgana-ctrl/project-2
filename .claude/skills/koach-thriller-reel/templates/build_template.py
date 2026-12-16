#!/usr/bin/env python3
"""Thriller reel template (koach-thriller-reel). A working reel ("צים", 57 s) to copy and adapt.

Usage:  python3 build_template.py <project_dir>
Writes: <project_dir>/index.html, cues.json (sound cues), meta2.json (speech windows, HIT, END, TOTAL)
Needs in <project_dir>/assets: fonts/ (fonts.css + woff2), logo-light.png, and the media of the scenes
        (here: caspit.png = round sticker photo, ash.mp4 + ash.wav = embedded clip and its speech).

How to adapt (see SKILL.md, section "רכיבים"):
  1. LINES: every typed line = (text, start_sec, sec_per_char). Typing makes the key sounds by itself.
  2. cues: one entry per visual event (time, kind, gain). Each kind has its own sound in scripts/mix.py MAP.
  3. HTML: one <div class="clip" data-start data-duration> per scene (s1..s7); video = its own timed <video>.
  4. JS: GSAP on ONE paused timeline; type('id') types a line; never animate a .clip itself except opacity.
  5. HIT = the hit on the final question; CTA = "מה דעתכם? 👇"; END = start of the support end screen.
"""
import json, os, random, sys

P = sys.argv[1]
TOTAL = 39.5
random.seed(31)
fonts = open(os.path.join(P, "assets/fonts/fonts.css")).read()

LINES = {
    "h1": ("מוכרים את צים", 0.45, 0.070),
    "h2": ("בניגוד לעמדת מערכת הביטחון", 1.55, 0.040),
    "a1": ("מי רוצה לקנות את צים?", 4.10, 0.045),
    "a2": ("קרן פימי · ישי דוידי", 5.75, 0.040),
    "a3": ("האפאג-לויד · גרמניה", 7.05, 0.040),
    "b1": ("בממשלה הקודמת", 11.75, 0.050),
    "b2": ('משרד הביטחון והמלמ"ב:', 13.35, 0.035),
    "b3": ("העסקה לא שומרת על האינטרסים הביטחוניים", 14.20, 0.026),
    "b4": ("ועכשיו היא חוזרת לשולחן", 16.10, 0.040),
    "b5": ("בממשלת איזנקוט", 17.20, 0.060),
    "c1": ("ופרט קטן שלא מספרים לכם", 19.30, 0.040),
    "d1": ("בן כספית מסביר בשידור", 27.35, 0.040),
    "d2": ('שהקטארים "יכולים לקנות את צים כבר היום"', 28.10, 0.026),
    "d3": ("כל החזקה מעל 24% דורשת אישור המדינה", 30.05, 0.026),
    "q1": ("צירוף מקרים?", 32.50, 0.070),
    "q2": ("או החזר השקעה?", 33.55, 0.070),
}
HIT = 34.85
CTA = 35.55
END = 36.60

cues = []
def type_cues(text, start, dt, big=False):
    for i, ch in enumerate(text):
        t = start + i * dt
        if ch == " ":
            cues.append((t, "space", 0.5))
        else:
            cues.append((t + random.uniform(-0.005, 0.005), "key", (0.95 if big else 0.6) * random.uniform(0.8, 1.0)))
    return start + len(text) * dt

for k, (txt, st, dt) in LINES.items():
    end = type_cues(txt, st, dt, big=k in ("h1", "h2", "b1", "b5", "q1", "q2"))
    if k in ("h2", "a3", "b3", "b5", "c1", "d3"):
        cues.append((end + 0.10, "return", 0.6))

cues += [
    (0.05, "rec", 0.5),
    (2.60, "hit", 0.7), (2.60, "sub", 0.5),
    (3.70, "whoosh", 0.45), (3.85, "horn", 0.9),            # ship sails in
    (5.60, "card", 0.8), (6.90, "card", 0.8),
    (8.55, "alarm", 0.8), (8.55, "redpulse", 0.6),           # 22.5% badge
    (11.40, "whoosh", 0.45),
    (12.65, "stamp", 1.0), (12.65, "sub", 0.6),             # "נדחתה"
    (15.80, "rev", 0.5),
    (18.05, "redpulse", 0.8),
    (19.05, "whoosh", 0.45),
    (20.60, "pin", 0.8), (21.30, "pin", 0.8),               # board cards
    (22.05, "string", 0.9),                                  # red string
    (22.95, "money", 0.9),                                   # 540,000
    (23.95, "thud", 0.8),
    (26.95, "whoosh", 0.45),
    (27.0, "sticker", 0.9),
    (29.85, "buzz", 0.9),                                    # "לא נכון"
    (32.25, "rev", 0.6),
    (HIT, "hit", 1.0), (HIT, "sub", 0.8),
    (CTA, "snap", 0.8),
    (END - 0.35, "rev", 0.5), (END, "boom", 0.7),
    (END + 0.6, "snap", 0.8), (END + 0.65, "shimmer", 0.5),
]
cues.append((0.0, "heart", 0.0))

# ===== Ashkenazi scene inserted at B, everything from B on shifts by D
B = 26.9
V0 = B + 6.9          # video start
VD = 6.9             # combined clip length
L = 4.0               # 'former' question scene
C = V0 + VD + 0.05
D = round(C + L - B, 2)
def sh(t): return t + D if t >= B - 0.05 else t
cues = [(sh(t), k, g) for t, k, g in cues]
for k in ("d1", "d2", "d3", "q1", "q2"):
    txt, st, dt = LINES[k]; LINES[k] = (txt, round(st + D, 3), dt)
HIT += D; CTA += D; END += D; TOTAL += D
ASH = {
    "e1": ("ומי מייעץ לעסקה?", B + 0.30, 0.045),
    "e2": ("פרסם מודעת תמיכה באיזנקוט:", B + 2.30, 0.030),
    "e3": ("4 ימים אחרי הקמת הממשלה", B + 4.40, 0.040),
    "e4": ("הבקשה הוגשה מחדש", B + 5.40, 0.050),
    "f1": ('האם ה"לשעברים"', C + 1.00, 0.050),
    "f2": ("מוכרים את ביטחון ישראל?", C + 1.85, 0.040),
}
for k, (txt, st, dt) in ASH.items():
    end = type_cues(txt, st, dt, big=k in ("e1", "e4", "f1", "f2"))
    if k in ("e1", "e4"): cues.append((end + 0.10, "return", 0.6))
LINES.update(ASH)
cues += [
    (B + 0.05, "whoosh", 0.45),
    (B + 1.25, "pin", 0.9),
    (B + 3.25, "paper", 0.9),
    (B + 6.25, "alarm", 0.7), (B + 6.25, "redpulse", 0.7),
    (V0 - 0.1, "whoosh", 0.5), (V0, "card", 0.6),
    (V0 + 5.75, "redpulse", 0.6),
    (C, "whoosh", 0.5), (C + 0.15, "card", 0.8), (C + 0.55, "pin", 0.8),
    (C + 2.85, "stamp", 0.8), (C + 2.85, "redpulse", 0.7),
]
SPEECH = [(round(V0, 3), round(V0 + VD, 3), "ash", 0.0)]

def tw(lid, cls, style):
    return f'<div class="tw {cls}" id="{lid}" style="{style}"></div>'

CONT = ["#c0392b", "#d68910", "#1f618d", "#7d3c98", "#117a65", "#a04000", "#2e4053", "#b03a2e"]
random.seed(9)
boxes = ""
for row in range(3):
    for col in range(9):
        x = 150 + col * 74; y = 250 - row * 46
        c = random.choice(CONT)
        boxes += f'<rect x="{x}" y="{y}" width="70" height="42" fill="{c}" stroke="#0b0b0b" stroke-width="3"/><path d="M{x+12} {y+6} v30 M{x+26} {y+6} v30 M{x+40} {y+6} v30 M{x+54} {y+6} v30" stroke="rgba(0,0,0,.25)" stroke-width="3"/>'
SHIP = f'''<svg viewBox="0 0 900 420" xmlns="http://www.w3.org/2000/svg">
  {boxes}
  <path d="M60 300 L840 300 L780 380 L110 380 Z" fill="#1b2631" stroke="#5d6d7e" stroke-width="4"/>
  <path d="M60 300 L840 300 L835 318 L66 318 Z" fill="#922b21"/>
  <rect x="740" y="190" width="90" height="110" fill="#d5d8dc" stroke="#5d6d7e" stroke-width="4"/>
  <rect x="752" y="205" width="66" height="18" fill="#1b2631"/>
  <rect x="770" y="150" width="30" height="40" fill="#922b21"/>
  <text x="260" y="356" font-family="Heebo" font-weight="900" font-size="46" fill="#fff" letter-spacing="4">צים</text>
  <path id="wave1" d="M0 392 Q45 378 90 392 T180 392 T270 392 T360 392 T450 392 T540 392 T630 392 T720 392 T810 392 T900 392" fill="none" stroke="#5dade2" stroke-width="6" opacity=".7"/>
  <path d="M0 410 Q45 396 90 410 T180 410 T270 410 T360 410 T450 410 T540 410 T630 410 T720 410 T810 410 T900 410" fill="none" stroke="#2e86c1" stroke-width="6" opacity=".5"/>
</svg>'''

html = f"""<!doctype html>
<html lang="he">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
{fonts}
:root {{ --yellow:#FFC20E; --red:#FF2E2E; --sea:#0b1a2a; }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ width:1080px; height:1920px; overflow:hidden; background:#000; }}
#root {{ position:relative; width:1080px; height:1920px; overflow:hidden; direction:rtl; font-family:'Heebo'; color:#fff;
  background: radial-gradient(110% 70% at 50% 42%, #0e1c2b 0%, #060b11 60%, #000 100%); }}
.abs {{ position:absolute; }}
#grid {{ inset:0; opacity:.09; background-image:
  linear-gradient(rgba(93,173,226,.35) 1px, transparent 1px), linear-gradient(90deg, rgba(93,173,226,.35) 1px, transparent 1px);
  background-size: 90px 90px; }}
#scan {{ inset:0; opacity:.10; background-image: repeating-linear-gradient(0deg, rgba(255,255,255,.6) 0 1px, transparent 1px 4px); }}
#vig {{ inset:0; background: radial-gradient(ellipse at center, rgba(0,0,0,0) 50%, rgba(0,0,0,.85) 100%); }}
#logo {{ right:26px; top:64px; width:290px; z-index:20; }}
.tw {{ position:absolute; right:80px; left:80px; white-space:pre-wrap; text-align:right; line-height:1.15; }}
.tw .ch {{ display:none; }}
.tw .caret {{ display:inline-block; width:.07em; height:.95em; background:var(--yellow); margin-right:5px; vertical-align:-0.1em; opacity:0; }}
.huge {{ font-size:124px; font-weight:900; color:var(--yellow); }}
.mid {{ font-size:64px; font-weight:800; }}
.sm {{ font-size:46px; font-weight:500; color:#E9E2CC; }}
.y {{ color:var(--yellow); }} .r {{ color:var(--red); }}
.ctr {{ text-align:center; }}
#ship {{ left:90px; top:470px; width:900px; }}
.ocard {{ position:absolute; right:110px; left:110px; height:120px; border:4px solid #5d6d7e; border-radius:14px; background:rgba(13,26,40,.92); }}
#badge {{ left:0; right:0; top:1440px; text-align:center; }}
#badge span {{ display:inline-block; background:var(--red); color:#fff; font-weight:900; font-size:56px; padding:14px 40px; border-radius:12px; }}
#bsrc1 {{ left:0; right:0; top:1560px; text-align:center; font-size:28px; color:#7f8c8d; }}
#rej {{ left:0; right:0; top:620px; text-align:center; }}
#rej span {{ display:inline-block; border:12px solid var(--red); color:var(--red); font-weight:900; font-size:150px; padding:4px 50px 18px; border-radius:20px; transform:rotate(-8deg); }}
#board {{ left:40px; right:40px; top:510px; height:1000px; background:#3b2a1a; border:10px solid #2a1c10; border-radius:10px;
  background-image: radial-gradient(rgba(0,0,0,.18) 2px, transparent 2px); background-size: 14px 14px; }}
.note {{ position:absolute; width:400px; padding:26px 24px 30px; background:#f4efe2; color:#111; text-align:center; box-shadow:0 18px 40px rgba(0,0,0,.6); }}
.note b {{ display:block; font-size:50px; font-weight:900; line-height:1.1; }}
.note i {{ display:block; font-style:normal; font-size:27px; white-space:nowrap; color:#555; margin-top:8px; }}
.pin {{ position:absolute; top:-16px; left:50%; width:34px; height:34px; margin-left:-17px; border-radius:50%; background:#c0392b; box-shadow:0 4px 6px rgba(0,0,0,.5); }}
#n1 {{ right:40px; top:90px; transform:rotate(3deg); }}
#n2 {{ left:40px; top:560px; transform:rotate(-3deg); }}
#strsvg {{ inset:0; width:100%; height:100%; }}
#amt {{ position:absolute; left:0; right:0; top:420px; text-align:center; }}
#amt span {{ display:inline-block; background:var(--yellow); color:#000; font-weight:900; font-size:62px; padding:8px 30px; border-radius:10px; transform:rotate(-4deg); direction:rtl; }}
#bsrc2 {{ position:absolute; left:0; right:0; bottom:20px; text-align:center; font-size:28px; color:#e6d9c3; }}
#nope {{ left:0; right:0; top:990px; text-align:center; }}
#nope span {{ display:inline-block; background:var(--red); color:#fff; font-weight:900; font-size:80px; padding:8px 40px; border-radius:12px; }}
#stk {{ left:370px; top:380px; width:340px; height:340px; }}
#stk img {{ width:100%; height:100%; object-fit:cover; object-position:50% 20%; border-radius:50%; border:14px solid #fff; box-shadow:0 14px 30px rgba(0,0,0,.6); filter:contrast(1.08); }}
#dsrc {{ left:0; right:0; top:1300px; text-align:center; font-size:28px; color:#7f8c8d; }}
#anote {{ position:absolute; left:140px; right:140px; top:560px; padding:30px 24px 34px; background:#f4efe2; color:#111; text-align:center; box-shadow:0 18px 40px rgba(0,0,0,.6); transform:rotate(-2deg); }}
#anote b {{ display:block; font-size:72px; font-weight:900; line-height:1.1; }}
#anote i {{ display:block; font-style:normal; font-size:36px; color:#444; margin-top:10px; }}
#ad {{ position:absolute; left:170px; right:170px; top:960px; padding:22px 20px; background:#fffbe9; color:#111; text-align:center; border:3px solid #111; transform:rotate(2deg); box-shadow:0 14px 30px rgba(0,0,0,.6); }}
#ad b {{ display:block; font-size:54px; font-weight:900; line-height:1.15; }}
#ad i {{ display:block; font-style:normal; font-size:28px; color:#555; margin-top:6px; }}
#asrc {{ left:0; right:0; top:1630px; text-align:center; font-size:28px; color:#7f8c8d; }}
#vframe {{ left:14px; top:600px; width:1052px; height:630px; border:6px solid #fff; border-radius:10px; box-shadow:0 20px 50px rgba(0,0,0,.7); background:#000; }}
#vash {{ left:20px; top:606px; width:1040px; height:618px; object-fit:cover; z-index:3; }}
#vlab {{ left:0; right:0; top:430px; text-align:center; font-size:50px; font-weight:900; color:#fff; }}
#vlab small {{ display:block; font-size:30px; font-weight:500; color:#9aa7b0; margin-top:6px; }}
#notphil {{ left:0; right:0; top:1300px; text-align:center; }}
#notphil span {{ display:inline-block; background:var(--yellow); color:#000; font-weight:900; font-size:76px; padding:10px 40px; border-radius:12px; transform:rotate(-2deg); }}
#qatlab {{ left:0; right:0; top:1300px; text-align:center; font-size:60px; font-weight:900; color:var(--red); }}
.fcard {{ position:absolute; top:560px; width:460px; padding:24px 16px 28px; background:#f4efe2; color:#111; text-align:center; box-shadow:0 18px 40px rgba(0,0,0,.6); }}
.fcard b {{ display:block; font-size:58px; font-weight:900; line-height:1.1; }}
.fcard i {{ display:block; font-style:normal; font-size:32px; color:#b03a2e; font-weight:800; margin-top:8px; }}
#fc1 {{ right:50px; transform:rotate(3deg); }} #fc2 {{ left:50px; transform:rotate(-3deg); }}
#cta {{ left:0; right:0; top:1260px; text-align:center; }}
#cta span {{ display:inline-block; font-weight:900; font-size:70px; color:#000; background:var(--yellow); padding:18px 56px; border-radius:999px; }}
#endbg {{ inset:0; background: radial-gradient(100% 70% at 50% 40%, #2a2410 0%, #0d0b06 60%, #000 100%); }}
#endlogo {{ left:270px; top:400px; width:540px; }}
#support {{ left:0; right:0; top:1010px; text-align:center; }}
#support span {{ display:inline-block; font-weight:900; font-size:74px; color:#000; background:var(--yellow); padding:28px 60px; border-radius:999px; box-shadow:0 0 0 10px rgba(255,194,14,.22); }}
#s7 {{ z-index:25; }} #fx {{ z-index:30; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920" data-layout-allow-overlap data-layout-allow-overflow>

  <div id="bg" class="clip abs" style="inset:0" data-start="0" data-duration="{END}" data-track-index="0" data-track-kind="graphics">
    <div id="grid" class="abs"></div>
  </div>

  <div id="s1" class="clip abs" style="inset:0" data-start="0" data-duration="3.75" data-track-index="1" data-track-kind="graphics">
    {tw("h1", "huge ctr", "top:700px; font-size:136px; color:#fff")}
    {tw("h2", "mid ctr r", "top:890px; font-size:66px; font-weight:900; white-space:nowrap; right:10px; left:10px")}
  </div>

  <div id="s2" class="clip abs" style="inset:0" data-start="3.6" data-duration="7.9" data-track-index="2" data-track-kind="graphics">
    <div id="shipw" class="abs" style="inset:0">{SHIP.replace('<svg ', '<svg id="ship" class="abs" ')}</div>
    {tw("a1", "mid ctr y", "top:330px; font-size:78px; font-weight:900")}
    <div id="o1" class="ocard" style="top:960px"></div>
    {tw("a2", "mid ctr", "top:985px; font-size:60px")}
    <div id="o2" class="ocard" style="top:1110px"></div>
    {tw("a3", "mid ctr", "top:1135px; font-size:60px")}
    <div id="badge" class="abs"><span>22.5% בידי קטאר וסעודיה</span></div>
    <div id="bsrc1" class="abs">מקור: ynet, 14.12.2026</div>
  </div>

  <div id="s3" class="clip abs" style="inset:0" data-start="11.4" data-duration="7.75" data-track-index="3" data-track-kind="graphics">
    {tw("b1", "mid ctr", "top:430px; font-size:84px; font-weight:900")}
    <div id="rej" class="abs"><span>נדחתה</span></div>
    {tw("b2", "mid ctr y", "top:960px; font-size:56px")}
    {tw("b3", "sm ctr", "top:1040px; font-size:44px")}
    {tw("b4", "mid ctr", "top:1220px; font-size:64px")}
    {tw("b5", "huge ctr r", "top:1310px; font-size:112px")}
    <div id="bsrc3" class="abs" style="left:0;right:0;top:1560px;text-align:center;font-size:28px;color:#7f8c8d">מקורות: גלובס 6.7.2026 · ynet 14.12.2026</div>
  </div>

  <div id="s4" class="clip abs" style="inset:0" data-start="19.0" data-duration="8.1" data-track-index="4" data-track-kind="graphics">
    {tw("c1", "mid ctr y", "top:400px; font-size:62px; font-weight:900; right:40px; left:40px")}
    <div id="board" class="abs">
      <svg id="strsvg" class="abs" viewBox="0 0 1000 1060"><path id="str" d="M720 300 Q560 520 300 650" fill="none" stroke="#d01c1c" stroke-width="9" stroke-linecap="round"/></svg>
      <div id="n1" class="note"><div class="pin"></div><b>שירה דוידי</b><i>אשתו של ישי דוידי · קרן פימי</i></div>
      <div id="n2" class="note"><div class="pin"></div><b>מפלגת "ישר!"</b><i>בראשות גדי איזנקוט</i></div>
      <div id="amt"><span>ערבות 540,000 ₪</span></div>
      <div id="bsrc2">מקור: גלובס, 6.7.2026</div>
    </div>
  </div>

  <div id="s4b" class="clip abs" style="inset:0" data-start="{B}" data-duration="{D + 0.1:.2f}" data-track-index="10" data-track-kind="graphics">
    {tw("e1", "mid ctr y", "top:400px; font-size:76px; font-weight:900")}
    <div id="anote"><div class="pin"></div><b>גבי אשכנזי</b><i>הרמטכ"ל לשעבר · יועץ להאפאג-לויד בעסקה</i></div>
    {tw("e2", "sm ctr", "top:870px; font-size:44px; font-weight:700; color:#fff")}
    <div id="ad"><b>"אתה האיש הנכון<br>במקום הנכון"</b><i>מודעת ותיקי גולני לאיזנקוט</i></div>
    {tw("e3", "mid ctr", "top:1250px; font-size:60px")}
    {tw("e4", "huge ctr r", "top:1340px; font-size:92px; white-space:nowrap; left:10px; right:10px")}
    <div id="asrc" class="abs">מקור: ערוץ 14, "הערב עם שרון גל"</div>
    <div id="vgrp" class="abs" style="inset:0">
      <div id="vlab" class="abs">גבי אשכנזי, הרמטכ"ל לשעבר<small>בשיחה עם שרון גל · ערוץ 14</small></div>
      <div id="vframe" class="abs"></div>
      <div id="notphil" class="abs"><span>"זה לא פילנתרופיה"</span></div>
    </div>
  </div>
  <video id="vash" class="clip abs" src="assets/ash.mp4" muted playsinline data-start="{V0:.2f}" data-duration="{VD}" data-track-index="11"></video>

  <div id="s4c" class="clip abs" style="inset:0" data-start="{C:.2f}" data-duration="{L + 0.1:.2f}" data-track-index="12" data-track-kind="graphics">
    <div id="fwrap" class="abs" style="inset:0">
      <div id="fc1" class="fcard"><div class="pin"></div><b>גדי איזנקוט</b><i>רמטכ"ל לשעבר</i></div>
      <div id="fc2" class="fcard"><div class="pin"></div><b>גבי אשכנזי</b><i>רמטכ"ל לשעבר</i></div>
      {tw("f1", "huge ctr", "top:930px; font-size:110px; color:#fff")}
      {tw("f2", "huge ctr r", "top:1090px; font-size:84px; white-space:nowrap; left:10px; right:10px")}
    </div>
  </div>

  <div id="s5" class="clip abs" style="inset:0" data-start="{B + D:.2f}" data-duration="5.45" data-track-index="5" data-track-kind="graphics">
    <div id="stk" class="abs"><img src="assets/caspit.png"></div>
    {tw("d1", "mid ctr", "top:760px; font-size:66px; font-weight:900")}
    {tw("d2", "sm ctr", "top:860px; font-size:44px; white-space:nowrap; left:10px; right:10px; font-weight:700; color:#fff")}
    <div id="nope" class="abs"><span>לא נכון</span></div>
    {tw("d3", "mid ctr y", "top:1150px; font-size:48px; white-space:nowrap; left:10px; right:10px")}
    <div id="dsrc" class="abs">"מניית הזהב" של המדינה · כלכליסט</div>
  </div>

  <div id="s6" class="clip abs" style="inset:0" data-start="{32.25 + D:.2f}" data-duration="{END - 32.25 - D:.2f}" data-track-index="6" data-track-kind="graphics">
    <div id="qwrap" class="abs" style="inset:0">
      {tw("q1", "huge ctr", "top:600px; font-size:130px; color:#fff")}
      {tw("q2", "huge ctr r", "top:800px; font-size:124px; right:30px; left:30px")}
    </div>
    <div id="cta" class="abs"><span>מה דעתכם? 👇</span></div>
  </div>

  <div id="hud" class="clip abs" style="inset:0; z-index:20" data-start="0" data-duration="{END}" data-track-index="7" data-track-kind="graphics">
    <img id="logo" class="abs" src="assets/logo-light.png" />
  </div>

  <div id="s7" class="clip abs" style="inset:0" data-start="{END}" data-duration="{TOTAL - END:.2f}" data-track-index="8" data-track-kind="graphics">
    <div id="endbg" class="abs"></div>
    <img id="endlogo" class="abs" src="assets/logo-light.png" />
    <div id="support" class="abs"><span>💛 תמכו בפעילות שלנו</span></div>
  </div>

  <div id="fx" class="clip abs" style="inset:0; pointer-events:none" data-start="0" data-duration="{TOTAL}" data-track-index="9" data-track-kind="graphics">
    <div id="scan" class="abs"></div>
    <div id="vig" class="abs"></div>
    <div id="flash" class="abs" style="inset:0;background:#fff;opacity:0"></div>
    <div id="redflash" class="abs" style="inset:0;background:#ff1a1a;opacity:0;mix-blend-mode:multiply"></div>
  </div>
</div>
<script>
const LINES = {json.dumps(LINES, ensure_ascii=False)};
for (const id in LINES) {{
  const el = document.getElementById(id);
  el.innerHTML = Array.from(LINES[id][0]).map(c => `<span class="ch">${{c}}</span>`).join('') + '<span class="caret"></span>';
}}
const tl = gsap.timeline({{ paused: true }});
function type(id, keep) {{
  const [txt, st, dt] = LINES[id];
  const el = document.getElementById(id);
  const chars = el.querySelectorAll('.ch'); const caret = el.querySelector('.caret');
  tl.set(caret, {{ opacity: 1 }}, st - 0.2);
  chars.forEach((c, i) => tl.set(c, {{ display: 'inline' }}, st + i * dt));
  const end = st + chars.length * dt;
  tl.to(caret, {{ opacity: 0, duration: 0.01, repeat: keep ? 5 : 1, yoyo: true, repeatDelay: 0.28 }}, end + 0.1);
  if (!keep) tl.set(caret, {{ opacity: 0 }}, end + 0.75);
}}
tl.fromTo('#grid', {{ backgroundPosition: '0px 0px' }}, {{ backgroundPosition: '0px 180px', duration: {END}, ease: 'none' }}, 0);
tl.fromTo('#scan', {{ y: 0 }}, {{ y: 4, duration: 0.08, repeat: {int(TOTAL / 0.16)}, yoyo: true, ease: 'steps(1)' }}, 0);

// S1 hook
type('h1'); type('h2', true);
tl.fromTo('#h2', {{ scale: 1.2 }}, {{ scale: 1, duration: 0.35, ease: 'back.out(3)', immediateRender: false }}, 2.6);
tl.fromTo('#redflash', {{ opacity: 0.5 }}, {{ opacity: 0, duration: 0.5, immediateRender: false }}, 2.6);
tl.to('#s1 > *', {{ opacity: 0, duration: 0.25 }}, 3.5);

// S2 the buyers
tl.fromTo('#ship', {{ x: -1100 }}, {{ x: 0, duration: 1.2, ease: 'power3.out' }}, 3.7);
tl.to('#ship', {{ y: 10, duration: 1.1, repeat: 5, yoyo: true, ease: 'sine.inOut' }}, 4.9);
type('a1');
tl.fromTo('#o1', {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.25, ease: 'power3.out' }}, 5.55);
type('a2');
tl.fromTo('#o2', {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.25, ease: 'power3.out' }}, 6.85);
type('a3');
tl.fromTo('#badge', {{ scale: 0, rotation: -8 }}, {{ scale: 1, rotation: -3, duration: 0.35, ease: 'back.out(2.6)' }}, 8.55);
tl.to('#badge span', {{ scale: 1.06, duration: 0.25, repeat: 5, yoyo: true }}, 8.95);
tl.to('#o2', {{ borderColor: '#FF2E2E', duration: 0.2 }}, 8.55);
tl.fromTo('#bsrc1', {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, 8.7);
tl.to('#s2 > *', {{ opacity: 0, duration: 0.3 }}, 11.2);

// S3 rejected -> back
type('b1');
tl.fromTo('#rej', {{ scale: 3, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.18, ease: 'power4.in' }}, 12.47);
tl.fromTo('#rej', {{ x: -12 }}, {{ x: 0, duration: 0.05, repeat: 5, yoyo: true, immediateRender: false }}, 12.65);
type('b2'); type('b3');
tl.to(['#rej', '#b1'], {{ opacity: 0.25, duration: 0.3 }}, 15.85);
type('b4'); type('b5', true);
tl.fromTo('#redflash', {{ opacity: 0.4 }}, {{ opacity: 0, duration: 0.5, immediateRender: false }}, 18.05);
tl.fromTo('#bsrc3', {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, 14.0);
tl.to('#s3 > *', {{ opacity: 0, duration: 0.3 }}, 18.9);

// S4 the board
type('c1');
tl.fromTo('#board', {{ y: 1400 }}, {{ y: 0, duration: 0.5, ease: 'power3.out' }}, 19.9);
tl.fromTo('#n1', {{ scale: 1.6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.2, ease: 'power3.in' }}, 20.4);
tl.fromTo('#n2', {{ scale: 1.6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.2, ease: 'power3.in' }}, 21.1);
tl.fromTo('#str', {{ strokeDasharray: 600, strokeDashoffset: 600 }}, {{ strokeDashoffset: 0, duration: 0.6, ease: 'power2.inOut' }}, 22.05);
tl.fromTo('#amt', {{ scale: 0, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.35, ease: 'back.out(2.6)' }}, 22.95);
tl.fromTo('#bsrc2', {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, 23.2);
tl.fromTo('#board', {{ x: -10 }}, {{ x: 0, duration: 0.05, repeat: 5, yoyo: true, immediateRender: false }}, 23.95);
tl.to('#board', {{ scale: 1.05, duration: 2.8, ease: 'none' }}, 24.0);
tl.to('#s4 > *', {{ opacity: 0, duration: 0.3 }}, 26.8);

// S4b Ashkenazi
type('e1');
tl.fromTo('#anote', {{ scale: 1.6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.2, ease: 'power3.in' }}, {B + 1.05});
type('e2');
tl.fromTo('#ad', {{ y: 300, opacity: 0, rotation: 10 }}, {{ y: 0, opacity: 1, rotation: 2, duration: 0.4, ease: 'back.out(1.8)' }}, {B + 3.2});
tl.fromTo('#asrc', {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {B + 3.4});
tl.to(['#anote', '#ad', '#e2'], {{ opacity: 0.25, duration: 0.3 }}, {B + 4.2});
type('e3'); type('e4', true);
tl.fromTo('#redflash', {{ opacity: 0.4 }}, {{ opacity: 0, duration: 0.5, immediateRender: false }}, {B + 6.25});
tl.to(['#e1', '#anote', '#ad', '#e2', '#e3', '#e4', '#asrc'], {{ opacity: 0, duration: 0.25 }}, {V0 - 0.3});
tl.fromTo('#vgrp', {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, {V0 - 0.15});
tl.fromTo('#vframe', {{ scale: 0.85 }}, {{ scale: 1, duration: 0.3, ease: 'back.out(2)' }}, {V0 - 0.15});
tl.fromTo('#vash', {{ opacity: 0 }}, {{ opacity: 1, duration: 0.1 }}, {V0});
tl.fromTo('#notphil', {{ scale: 0, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.3, ease: 'back.out(3)' }}, {V0 + 5.75});
tl.to('#vgrp', {{ opacity: 0, duration: 0.2 }}, {V0 + VD - 0.1});

// S4c the "former" question
tl.fromTo('#fc1', {{ scale: 1.6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.2, ease: 'power3.in' }}, {C + 0.05});
tl.fromTo('#fc2', {{ scale: 1.6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.2, ease: 'power3.in' }}, {C + 0.45});
type('f1'); type('f2', true);
tl.fromTo('#fwrap', {{ x: -16 }}, {{ x: 0, duration: 0.05, repeat: 5, yoyo: true, immediateRender: false }}, {C + 2.85});
tl.fromTo('#f2', {{ scale: 1.15 }}, {{ scale: 1, duration: 0.35, ease: 'back.out(3)', immediateRender: false }}, {C + 2.85});
tl.fromTo('#redflash', {{ opacity: 0.45 }}, {{ opacity: 0, duration: 0.5, immediateRender: false }}, {C + 2.85});
tl.to('#fwrap', {{ opacity: 0, duration: 0.25 }}, {C + L - 0.2});

// S5 the false claim
tl.fromTo('#stk', {{ scale: 0, rotation: -25 }}, {{ scale: 1, rotation: -6, duration: 0.45, ease: 'back.out(2.4)' }}, {27.0 + D});
type('d1'); type('d2');
tl.fromTo('#nope', {{ scale: 0, rotation: -10 }}, {{ scale: 1, rotation: -4, duration: 0.3, ease: 'back.out(3)' }}, {29.85 + D});
tl.fromTo('#redflash', {{ opacity: 0.35 }}, {{ opacity: 0, duration: 0.4, immediateRender: false }}, {29.85 + D});
type('d3');
tl.fromTo('#dsrc', {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {30.4 + D});
tl.to('#s5 > *', {{ opacity: 0, duration: 0.3 }}, {32.1 + D});

// S6 question
type('q1'); type('q2', true);
tl.fromTo('#flash', {{ opacity: 0.25 }}, {{ opacity: 0, duration: 0.35, immediateRender: false }}, {HIT});
tl.fromTo('#redflash', {{ opacity: 0.5 }}, {{ opacity: 0, duration: 0.6, immediateRender: false }}, {HIT});
tl.fromTo('#qwrap', {{ x: -16 }}, {{ x: 0, duration: 0.05, repeat: 5, yoyo: true, immediateRender: false }}, {HIT});
tl.fromTo('#q2', {{ scale: 1.15 }}, {{ scale: 1, duration: 0.35, ease: 'back.out(3)', immediateRender: false }}, {HIT});
tl.fromTo('#cta', {{ y: 100, opacity: 0, scale: 0.6 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.4, ease: 'back.out(2.2)' }}, {CTA});

// S7 end
tl.fromTo('#endbg', {{ clipPath: 'circle(0% at 50% 45%)' }}, {{ clipPath: 'circle(80% at 50% 45%)', duration: 0.45, ease: 'power3.out' }}, {END});
tl.fromTo('#endlogo', {{ scale: 0.6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.45, ease: 'back.out(1.8)' }}, {END + 0.1});
tl.fromTo('#support', {{ scale: 0.3, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.4, ease: 'back.out(2.4)' }}, {END + 0.6});
tl.to('#support span', {{ scale: 1.07, duration: 0.32, repeat: 3, yoyo: true, ease: 'sine.inOut' }}, {END + 1.05});
tl.set({{}}, {{}}, {TOTAL});
window.__timelines["main"] = tl;
tl.seek(0);
</script>
</body>
</html>
"""
open(os.path.join(P, "index.html"), "w").write(html)
json.dump({"speech": SPEECH, "hit": HIT, "end": END, "total": TOTAL}, open(os.path.join(P, "meta2.json"), "w"))
json.dump(sorted(cues), open(os.path.join(P, "cues.json"), "w"), ensure_ascii=False)
print("ok", len(cues))
