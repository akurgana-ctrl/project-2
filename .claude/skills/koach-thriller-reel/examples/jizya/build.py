#!/usr/bin/env python3
"""Reel 3: jizya - Ra'am coalition demands. 1080x1920, ~39 s."""
import json, os, random, sys

P = sys.argv[1]
TOTAL = 39.0
random.seed(23)
fonts = open(os.path.join(P, "assets/fonts/fonts.css")).read()

LINES = {
    "j1": ("הגיע הזמן", 0.55, 0.070),
    "j2": ("לשלם את הג'יזיה", 1.35, 0.075),
    "x1": ("ג'יזיה", 4.75, 0.080),
    "x2": ("= מס חסות", 5.35, 0.060),
    "x3": ("משלמים כדי לקנות שקט", 6.05, 0.038),
    "x4": ('והפעם: המחיר של תמיכת רע"ם', 7.35, 0.038),
    "p1": ("עבאס מאיים:", 10.30, 0.050),
    "p2": ("התמיכה בממשלה לא מובטחת", 10.95, 0.034),
    "rh": ("חשבון לתשלום", 13.70, 0.045),
    "r1": ("מינוי עבאס לשר בממשלה", 14.45, 0.030),
    "r2": ("30 מיליארד ₪ לתוכנית פיתוח", 15.75, 0.030),
    "r3": ('תוכנית "למיגור הפשיעה"', 17.15, 0.030),
    "r4": ('פרויקט "הסדרת הבנייה" בנגב', 18.45, 0.030),
    "rt": ('סה"כ לתשלום', 19.90, 0.045),
    "k1": ("ובפעם הקודמת?", 24.00, 0.060),
    "k2": ('תוכנית החומש "תקאדום"', 26.00, 0.035),
    "k3": ("ואזהרות שהכסף זלג", 26.95, 0.040),
    "k4": ("לארגוני פשיעה", 27.85, 0.070),
    "q1": ("שוב משלמים ג'יזיה", 30.80, 0.060),
    "q2": ("על חשבון הביטחון שלנו?", 32.00, 0.055),
}
HIT = 33.40
CTA = 34.20
END = 35.40
ROWS = {"r1": 14.30, "r2": 15.60, "r3": 17.00, "r4": 18.30}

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
    end = type_cues(txt, st, dt, big=k in ("j1", "j2", "x1", "k4", "q1", "q2"))
    if k in ("j2", "x4", "p2", "r4", "k4"):
        cues.append((end + 0.10, "return", 0.6))

cues += [
    (0.05, "rec", 0.5), (0.10, "drone", 0.9),
    (2.55, "coins", 1.0), (2.55, "hit", 0.8),
    (4.45, "whoosh", 0.45),
    (9.70, "whoosh", 0.45), (9.85, "shutter", 0.8), (9.90, "thud", 0.6),
    (13.30, "whoosh", 0.45), (13.45, "paper", 0.8),
] + [(t, "row", 0.8) for t in ROWS.values()] + [
    (20.25, "counter", 0.8), (21.25, "register", 0.9),
    (21.75, "stamp", 1.0), (21.75, "sub", 0.6),
    (23.65, "whoosh", 0.45),
    (24.90, "counter", 0.7), (25.92, "coinstack", 0.8),
    (27.85, "redpulse", 0.9),
    (30.45, "rev", 0.6),
    (HIT, "hit", 1.0), (HIT, "sub", 0.8),
    (CTA, "snap", 0.8),
    (END - 0.35, "rev", 0.5), (END, "boom", 0.7),
    (END + 0.6, "snap", 0.8), (END + 0.65, "shimmer", 0.5),
]
# ticking clock under the bill
t = 13.6
while t < 21.0:
    cues.append((t, "tick", 0.8)); t += 3.0

def tw(lid, cls, style):
    return f'<div class="tw {cls}" id="{lid}" style="{style}"></div>'

COIN = '<svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="46" fill="#d9d9d9" stroke="#555" stroke-width="6"/><circle cx="50" cy="50" r="32" fill="none" stroke="#fff" stroke-width="4"/><text x="50" y="64" text-anchor="middle" font-family="Heebo" font-weight="900" font-size="42" fill="#333">₪</text></svg>'
random.seed(4)
coins = "".join(
    f'<div class="coin abs" style="left:{random.randint(40, 940)}px; width:{random.randint(80, 130)}px">{COIN}</div>'
    for _ in range(16))

html = f"""<!doctype html>
<html lang="he">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
{fonts}
:root {{ --yellow:#FFC20E; --red:#FF2E2E; }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ width:1080px; height:1920px; overflow:hidden; background:#000; }}
#root {{ position:relative; width:1080px; height:1920px; overflow:hidden; direction:rtl; font-family:'Heebo'; color:#fff;
  background: radial-gradient(110% 70% at 50% 42%, #1a0b08 0%, #080403 60%, #000 100%); }}
.abs {{ position:absolute; }}
#grid {{ inset:0; opacity:.08; background-image:
  linear-gradient(rgba(255,46,46,.35) 1px, transparent 1px), linear-gradient(90deg, rgba(255,46,46,.35) 1px, transparent 1px);
  background-size: 90px 90px; }}
#scan {{ inset:0; opacity:.10; background-image: repeating-linear-gradient(0deg, rgba(255,255,255,.6) 0 1px, transparent 1px 4px); }}
#vig {{ inset:0; background: radial-gradient(ellipse at center, rgba(0,0,0,0) 50%, rgba(0,0,0,.85) 100%); }}
#logo {{ right:26px; top:64px; width:290px; z-index:20; }}
.tw {{ position:absolute; right:90px; left:90px; white-space:pre-wrap; text-align:right; line-height:1.15; }}
.tw .ch {{ display:none; }}
.tw .caret {{ display:inline-block; width:.07em; height:.95em; background:var(--yellow); margin-right:5px; vertical-align:-0.1em; opacity:0; }}
.huge {{ font-size:124px; font-weight:900; color:var(--yellow); }}
.mid {{ font-size:64px; font-weight:800; }}
.sm {{ font-size:46px; font-weight:500; color:#E9E2CC; }}
.y {{ color:var(--yellow); }} .r {{ color:var(--red); }}
.ctr {{ text-align:center; }}
#photo {{ left:0; top:0; width:1080px; height:1180px; overflow:hidden; }}
#photo img {{ width:100%; height:100%; object-fit:cover; object-position:50% 20%; filter:grayscale(1) contrast(1.25) brightness(.85); }}
#photo .shade {{ position:absolute; inset:0; background:linear-gradient(180deg, rgba(0,0,0,.55) 0%, rgba(0,0,0,0) 30%, rgba(0,0,0,0) 55%, #000 100%); }}
.coin {{ top:-160px; }}
.coin svg {{ width:100%; display:block; }}
#postcard {{ left:200px; top:380px; width:680px; border:6px solid var(--yellow); border-radius:8px; overflow:hidden; box-shadow:0 30px 70px rgba(0,0,0,.8); }}
#postcard img {{ display:block; width:100%; }}
#psrc {{ left:0; right:0; top:1600px; text-align:center; font-size:30px; color:#8f8875; }}
#bill {{ left:110px; top:370px; width:860px; height:1180px; background:#f4efe2; border-radius:6px; box-shadow:0 40px 90px rgba(0,0,0,.85);
  background-image: repeating-linear-gradient(0deg, rgba(0,0,0,.035) 0 2px, transparent 2px 6px); }}
#bill .tw {{ color:#111; right:60px; left:60px; }}
#bill .row {{ position:absolute; right:60px; left:60px; height:3px; background-image:linear-gradient(90deg,#999 50%,transparent 50%); background-size:16px 3px; }}
#bill .num {{ position:absolute; right:60px; font-family:'Cousine'; font-weight:700; font-size:34px; color:#b00; direction:ltr; }}
#billtop {{ position:absolute; left:0; right:0; top:-22px; height:24px; background: radial-gradient(circle at 12px 0, transparent 12px, #f4efe2 13px) 0 0/24px 24px repeat-x; }}
#amount {{ position:absolute; left:0; right:0; top:830px; text-align:center; font-weight:900; font-size:96px; color:#b00000; direction:ltr; letter-spacing:-2px; }}
#stamp {{ position:absolute; left:120px; top:960px; padding:10px 40px 16px; border:10px solid #d0101a; color:#d0101a; font-weight:900; font-size:120px; border-radius:16px; transform:rotate(-12deg); opacity:.88; }}
#bsrc {{ position:absolute; left:0; right:0; top:168px; text-align:center; font-size:28px; color:#777; }}
#big32 {{ left:0; right:0; top:630px; text-align:center; white-space:nowrap; font-weight:900; font-size:140px; color:var(--yellow); direction:rtl; letter-spacing:-4px; }}
#ksrc {{ left:60px; right:60px; top:1560px; text-align:center; font-size:28px; color:#8f8875; line-height:1.4; }}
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

  <div id="s1" class="clip abs" style="inset:0" data-start="0" data-duration="4.75" data-track-index="1" data-track-kind="graphics">
    <div id="photo" class="abs"><img id="photoimg" src="assets/mansour.jpg" /><div class="shade"></div></div>
    {tw("j1", "mid ctr", "top:1180px; font-size:96px; font-weight:900")}
    {tw("j2", "huge ctr", "top:1300px; font-size:132px; right:30px; left:30px")}
    <div id="sack" class="abs" style="left:50px; top:760px; width:330px"><svg viewBox="0 0 300 340" xmlns="http://www.w3.org/2000/svg">
  <defs><clipPath id="sackclip"><path d="M110 85 Q20 150 30 250 Q40 320 150 320 Q260 320 270 250 Q280 150 190 85 Z"/></clipPath></defs>
  <path d="M110 85 Q20 150 30 250 Q40 320 150 320 Q260 320 270 250 Q280 150 190 85 Z" fill="#141414"/>
  <g clip-path="url(#sackclip)" stroke="#bdbdbd" stroke-width="3" opacity=".55"><path d="M40 80 L-120 340"/><path d="M54 80 L-106 340"/><path d="M68 80 L-92 340"/><path d="M82 80 L-78 340"/><path d="M96 80 L-64 340"/><path d="M110 80 L-50 340"/><path d="M124 80 L-36 340"/><path d="M138 80 L-22 340"/><path d="M152 80 L-8 340"/><path d="M166 80 L6 340"/><path d="M180 80 L20 340"/><path d="M194 80 L34 340"/></g>
  <path d="M110 85 Q20 150 30 250 Q40 320 150 320 Q260 320 270 250 Q280 150 190 85 Z" fill="none" stroke="#fff" stroke-width="8"/>
  <path d="M110 70 Q88 38 116 24 Q150 46 184 24 Q212 38 190 70 Z" fill="#141414" stroke="#fff" stroke-width="7" stroke-linejoin="round"/>
  <path d="M100 78 Q150 92 200 78" fill="none" stroke="#fff" stroke-width="11" stroke-linecap="round"/>
  <text x="160" y="262" text-anchor="middle" font-family="Heebo" font-size="130" font-weight="900" fill="#fff">₪</text>
</svg></div>
    <div id="coins" class="abs" style="inset:0">{coins}</div>
  </div>

  <div id="s2" class="clip abs" style="inset:0" data-start="4.45" data-duration="5.35" data-track-index="2" data-track-kind="graphics">
    {tw("x1", "huge ctr", "top:470px; font-size:190px")}
    {tw("x2", "mid ctr", "top:720px; font-size:92px; font-weight:900")}
    {tw("x3", "sm ctr", "top:860px; font-size:56px")}
    {tw("x4", "mid ctr r", "top:1080px; font-size:68px")}
  </div>

  <div id="s3" class="clip abs" style="inset:0" data-start="9.7" data-duration="3.75" data-track-index="3" data-track-kind="graphics">
    <div id="postcard" class="abs"><img src="assets/face.jpg" /></div>
    {tw("p1", "mid y", "top:1150px")}
    {tw("p2", "mid", "top:1240px; font-size:66px")}
    <div id="psrc" class="abs">לפי דיווח בחדשות 12</div>
  </div>

  <div id="s4" class="clip abs" style="inset:0" data-start="13.3" data-duration="10.5" data-track-index="4" data-track-kind="graphics">
    <div id="bill" class="abs">
      <div id="billtop"></div>
      {tw("rh", "huge ctr", "top:60px; font-size:96px; color:#111")}
      <div class="row" style="top:200px"></div>
      {tw("r1", "mid", "top:240px; font-size:50px")}
      <div id="n1" class="num" style="top:310px">01</div>
      {tw("r2", "mid", "top:380px; font-size:50px")}
      <div id="n2" class="num" style="top:450px">02</div>
      {tw("r3", "mid", "top:520px; font-size:50px")}
      <div id="n3" class="num" style="top:590px">03</div>
      {tw("r4", "mid", "top:660px; font-size:50px")}
      <div id="n4" class="num" style="top:730px">04</div>
      <div class="row" style="top:770px"></div>
      {tw("rt", "mid", "top:790px; font-size:46px; color:#555")}
      <div id="amount">₪ 0</div>
      <div id="stamp">ג'יזיה</div>
      <div id="bsrc">הדרישות לפי חדשות 12</div>
    </div>
  </div>

  <div id="s5" class="clip abs" style="inset:0" data-start="23.7" data-duration="6.9" data-track-index="5" data-track-kind="graphics">
    {tw("k1", "mid ctr y", "top:420px; font-size:96px; font-weight:900")}
    <div id="big32" class="abs">0</div>
    {tw("k2", "sm ctr", "top:850px")}
    {tw("k3", "mid ctr", "top:1010px; font-size:74px")}
    {tw("k4", "huge ctr r", "top:1110px; font-size:130px; right:30px; left:30px")}
    <div id="ksrc" class="abs">תוכנית "תקאדום" (החלטת ממשלה 550): כ-32 מיליארד ₪<br>החשש שכספים יגיעו לגורמי פשיעה: השרה מאי גולן; דיון בכנסת 9.6.2026; תחקיר "עכשיו 14"</div>
  </div>

  <div id="s6" class="clip abs" style="inset:0" data-start="30.4" data-duration="{END - 30.4:.2f}" data-track-index="6" data-track-kind="graphics">
    <div id="qwrap" class="abs" style="inset:0">
      {tw("q1", "huge ctr", "top:560px; font-size:100px; color:#fff; right:20px; left:20px")}
      {tw("q2", "huge ctr r", "top:720px; font-size:108px; right:30px; left:30px")}
    </div>
    <div id="cta" class="abs"><span>תגידו אתם 👇</span></div>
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

// S1 photo + jizya
tl.fromTo('#photoimg', {{ scale: 1.0 }}, {{ scale: 1.14, duration: 4.7, ease: 'none' }}, 0);
tl.fromTo('#photo', {{ opacity: 0 }}, {{ opacity: 1, duration: 0.5 }}, 0);
type('j1'); type('j2', true);
tl.fromTo('#j2', {{ scale: 1.25 }}, {{ scale: 1, duration: 0.35, ease: 'back.out(3)', immediateRender: false }}, 2.55);
tl.fromTo('#redflash', {{ opacity: 0.55 }}, {{ opacity: 0, duration: 0.6, immediateRender: false }}, 2.55);
document.querySelectorAll('.coin').forEach((c, i) => {{
  tl.fromTo(c, {{ y: 0, rotation: 0 }}, {{ y: 2150, rotation: (i % 2 ? 1 : -1) * (200 + i * 20), duration: 1.3 + (i % 5) * 0.12, ease: 'power2.in' }}, 2.5 + (i % 8) * 0.06);
}});
tl.fromTo('#sack', {{ scale: 0, rotation: -15, transformOrigin: '50% 100%' }}, {{ scale: 1, rotation: 0, duration: 0.45, ease: 'back.out(2.2)', transformOrigin: '50% 100%' }}, 2.55);
tl.to('#sack', {{ scaleY: 0.93, duration: 0.08, repeat: 5, yoyo: true, transformOrigin: '50% 100%' }}, 3.1);
tl.to('#s1 > *', {{ opacity: 0, duration: 0.3 }}, 4.4);

// S2 explanation
type('x1'); type('x2'); type('x3'); type('x4', true);
tl.fromTo('#x1', {{ scale: 1.15 }}, {{ scale: 1, duration: 0.3, immediateRender: false }}, 5.2);
tl.to('#s2 > *', {{ opacity: 0, y: -30, duration: 0.3 }}, 9.45);

// S3 the post
tl.fromTo('#postcard', {{ scale: 1.3, opacity: 0, rotation: 4 }}, {{ scale: 1, opacity: 1, rotation: -1.5, duration: 0.3, ease: 'power3.out' }}, 9.8);
tl.fromTo('#flash', {{ opacity: 0.5 }}, {{ opacity: 0, duration: 0.3, immediateRender: false }}, 9.85);
tl.to('#postcard', {{ scale: 1.03, duration: 3, ease: 'none' }}, 10.1);
type('p1'); type('p2');
tl.fromTo('#psrc', {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, 10.3);
tl.to('#s3 > *', {{ opacity: 0, y: -40, duration: 0.3 }}, 13.15);

// S4 the bill
tl.fromTo('#bill', {{ y: 1500 }}, {{ y: 0, duration: 0.55, ease: 'power3.out' }}, 13.35);
type('rh'); type('r1'); type('r2'); type('r3'); type('r4'); type('rt');
tl.set('.num', {{ opacity: 0 }}, 0);
{"".join(f"tl.to('#n{i+1}', {{ opacity: 1, duration: 0.1 }}, {t});" for i, t in enumerate(ROWS.values()))}
const am = document.getElementById('amount'); const ao = {{ v: 0 }};
tl.fromTo('#amount', {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, 20.2);
tl.fromTo(ao, {{ v: 0 }}, {{ v: 30, duration: 1.0, ease: 'power2.out', onUpdate: () => {{
  const b = Math.round(ao.v * 1000) * 1000000; am.textContent = '₪ ' + b.toLocaleString('en-US'); }} }}, 20.25);
tl.fromTo('#amount', {{ scale: 1.12 }}, {{ scale: 1, duration: 0.3, ease: 'back.out(3)', immediateRender: false }}, 21.25);
tl.fromTo('#stamp', {{ scale: 3, opacity: 0, rotation: -30 }}, {{ scale: 1, opacity: 0.9, rotation: -12, duration: 0.18, ease: 'power4.in' }}, 21.57);
tl.fromTo('#bill', {{ x: -14 }}, {{ x: 0, duration: 0.05, repeat: 5, yoyo: true, immediateRender: false }}, 21.75);
tl.fromTo('#redflash', {{ opacity: 0.35 }}, {{ opacity: 0, duration: 0.5, immediateRender: false }}, 21.75);
tl.to('#s4 > *', {{ opacity: 0, y: -60, duration: 0.3 }}, 23.5);

// S5 previous time
type('k1'); type('k2'); type('k3'); type('k4', true);
const b32 = document.getElementById('big32'); const bo = {{ v: 0 }};
tl.fromTo('#big32', {{ opacity: 0, scale: 0.7 }}, {{ opacity: 1, scale: 1, duration: 0.3 }}, 24.85);
tl.fromTo(bo, {{ v: 0 }}, {{ v: 32, duration: 1.0, ease: 'power2.out', onUpdate: () => {{ b32.textContent = Math.round(bo.v) + ' מיליארד ₪'; }} }}, 24.9);
tl.fromTo('#ksrc', {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, 26.0);
tl.fromTo('#redflash', {{ opacity: 0.45 }}, {{ opacity: 0, duration: 0.5, immediateRender: false }}, 27.85);
tl.to('#s5 > *', {{ opacity: 0, duration: 0.3 }}, 30.3);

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
json.dump({"speech": [], "hit": HIT, "end": END, "total": TOTAL}, open(os.path.join(P, "meta2.json"), "w"))
json.dump(sorted(cues), open(os.path.join(P, "cues.json"), "w"), ensure_ascii=False)
print("ok", len(cues))
