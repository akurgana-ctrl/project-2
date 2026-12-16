#!/usr/bin/env python3
"""Reel 2: 'the keys' - communications ministry / one regulator. 1080x1920, ~39.5 s."""
import json, os, random, sys

P = sys.argv[1]
TOTAL = 39.5
random.seed(11)
fonts = open(os.path.join(P, "assets/fonts/fonts.css")).read()

LINES = {
    "b0": ("9.12.2026", 3.15, 0.045),
    "b1": ("נחתם ההסכם הקואליציוני", 3.60, 0.036),
    "b2": ("ומשרד התקשורת", 4.45, 0.040),
    "b3": ("עבר למפלגה של יאיר גולן", 5.00, 0.038),
    "g1": ("נתנו לחתול", 0.45, 0.065),
    "g2": ("לשמור על החלב", 1.25, 0.060),
    "c0": ("לפי ההסכם הקואליציוני תוקם", 6.60, 0.030),
    "c1": ("רשות אחת", 7.40, 0.065),
    "c2": ("לשידורים ולתוכן", 7.95, 0.040),
    "c3": ("עצמאית · 85 מיליון ₪ בשנה", 8.60, 0.026),
    "a1": ("יאיר גולן", 11.35, 0.075),
    "a2": ("על הרשתות החברתיות", 12.15, 0.045),
    "a3": ("על ערוץ 14", 16.95, 0.060),
    "e1": ("שרת התקשורת החדשה", 23.40, 0.048),
    "e2": ("על ערוץ 14", 24.45, 0.060),
    "f1": ("נעצרו בבריטניה", 29.50, 0.045),
    "f2": ("בגלל מה שכתבו ברשת", 30.20, 0.040),
    "f3": ("כי שם יש גוף אחד", 31.25, 0.055),
    "f4": ("שמפקח על הטלוויזיה וגם על הרשת", 32.20, 0.030),
    "d1": ("רגולציה", 33.80, 0.090),
    "d2": ("של השתקה", 34.60, 0.100),
}
HIT = 35.75
CTA = 36.40
END = 37.40
TOTAL = 40.0
ICONS = [8.75, 9.10, 9.45]
# speech windows: (start in reel, end, clip id, source start)
SPEECH = [(11.0, 16.65, "golan_h", 94.95), (16.70, 22.75, "golan_y", 101.40), (23.05, 28.08, "rayten_v", 111.25)]
def in_speech(t): return any(a - 0.1 <= t <= b for a, b, _, _ in SPEECH)

cues = []
def type_cues(text, start, dt, big=False):
    for i, ch in enumerate(text):
        t = start + i * dt
        q = 0.45 if in_speech(t) else 1.0
        if ch == " ":
            cues.append((t, "space", 0.5 * q))
        else:
            cues.append((t + random.uniform(-0.005, 0.005), "key", q * (0.95 if big else 0.65) * random.uniform(0.8, 1.0)))
    return start + len(text) * dt

for k, (txt, st, dt) in LINES.items():
    end = type_cues(txt, st, dt, big=k in ("g1", "g2", "c1", "d1", "d2", "f3"))
    if k in ("b3", "g2", "c2", "f4"):
        cues.append((end + 0.10, "return", 0.6))

cues += [
    (0.05, "rec", 0.5),
    (0.12, "slide", 0.8), (0.50, "thud", 0.5),            # cat slides in
    (0.40, "glass", 0.7),                                  # milk
    (0.95, "flag", 0.6),                                   # flag unfurls
    (1.30, "starping", 0.6),
    (2.15, "lick", 0.9), (2.50, "wobble", 0.7),
    (2.95, "whoosh", 0.35),
    (5.95, "glance", 0.8),
    (6.45, "whoosh", 0.4),
] + [(t, "icon", 0.8) for t in ICONS] + [
    (9.85, "redpulse", 0.7),
    (10.80, "whoosh", 0.45), (10.98, "shutter", 0.8), (11.02, "thud", 0.5),   # clip 1
    (16.68, "shutter", 0.55),                                                # cut to clip 2
    (22.85, "whoosh", 0.45), (23.03, "shutter", 0.8), (23.07, "thud", 0.5),  # clip 3
    (28.25, "whoosh", 0.45),
    (28.45, "counter", 0.7), (29.47, "thud", 0.8),
    (31.05, "whoosh", 0.4), (31.22, "redpulse", 0.9),
    (33.45, "rev", 0.6),
    (HIT, "hit", 1.0), (HIT, "sub", 0.8),
    (CTA, "snap", 0.8),
    (END - 0.35, "rev", 0.5), (END, "boom", 0.7),
    (END + 0.6, "snap", 0.8), (END + 0.65, "shimmer", 0.5),
]
cues.append((0.0, "heart", 0.0))

def tw(lid, cls, style):
    return f'<div class="tw {cls}" id="{lid}" style="{style}"></div>'

ICON_SVG = {
 "tv": '<svg viewBox="0 0 100 80"><rect x="6" y="10" width="88" height="58" rx="8" fill="none" stroke="currentColor" stroke-width="7"/><path d="M35 2 L50 12 L65 2" fill="none" stroke="currentColor" stroke-width="6"/><path d="M30 76 h40" stroke="currentColor" stroke-width="7"/></svg>',
 "radio": '<svg viewBox="0 0 100 80"><rect x="6" y="22" width="88" height="52" rx="8" fill="none" stroke="currentColor" stroke-width="7"/><circle cx="34" cy="48" r="13" fill="none" stroke="currentColor" stroke-width="6"/><path d="M58 40 h24 M58 54 h24" stroke="currentColor" stroke-width="6"/><path d="M20 20 L70 4" stroke="currentColor" stroke-width="6"/></svg>',
 "phone": '<svg viewBox="0 0 100 100"><rect x="26" y="4" width="48" height="92" rx="9" fill="none" stroke="currentColor" stroke-width="7"/><path d="M38 26 h24 M38 40 h24 M38 54 h16" stroke="currentColor" stroke-width="6"/><circle cx="50" cy="82" r="5" fill="currentColor"/></svg>',
}

CAM_SVG = '''<svg viewBox="0 0 600 420" xmlns="http://www.w3.org/2000/svg">
  <g fill="#141414" stroke="#262626" stroke-width="3">
    <rect x="20" y="40" width="40" height="260" rx="6"/>
    <path d="M60 150 L160 150 L160 175 L60 175 Z"/>
    <g id="camhead">
      <path d="M140 110 L520 60 L560 150 L170 220 Z"/>
      <path d="M520 60 L590 70 L590 150 L560 150 Z"/>
      <path d="M150 90 L520 40 L530 62 L150 112 Z" fill="#1c1c1c"/>
    </g>
  </g>
  <circle id="camlens" cx="575" cy="110" r="16" fill="#3a0000"/>
</svg>'''

sys.path.insert(0, os.path.dirname(__file__)); from cat3_svg import CAT_SVG
MILK_SVG = '''<svg viewBox="0 0 260 460" xmlns="http://www.w3.org/2000/svg">
  <path d="M90 20 h80 v40 q0 20 20 46 q40 50 40 100 v220 q0 24 -24 24 h-152 q-24 0 -24 -24 v-220 q0 -50 40 -100 q20 -26 20 -46 Z" fill="#f7f4ec" stroke="#d9d3c3" stroke-width="5"/>
  <rect x="86" y="6" width="88" height="26" rx="6" fill="#FFC20E"/>
  <path d="M36 300 h188 v120 q0 18 -18 18 h-152 q-18 0 -18 -18 Z" fill="#fff"/>
  <rect x="30" y="200" width="200" height="120" rx="8" fill="#FFC20E"/>
  <text x="130" y="252" text-anchor="middle" font-family="Heebo" font-weight="900" font-size="44" fill="#000">חופש</text>
  <text x="130" y="302" text-anchor="middle" font-family="Heebo" font-weight="900" font-size="44" fill="#000">הביטוי</text>
</svg>
'''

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
  background: radial-gradient(110% 70% at 50% 42%, #15130c 0%, #070604 60%, #000 100%); }}
.abs {{ position:absolute; }}
#grid {{ inset:0; opacity:.10; background-image:
  linear-gradient(rgba(255,194,14,.35) 1px, transparent 1px), linear-gradient(90deg, rgba(255,194,14,.35) 1px, transparent 1px);
  background-size: 90px 90px; }}
#scan {{ inset:0; opacity:.10; background-image: repeating-linear-gradient(0deg, rgba(255,255,255,.6) 0 1px, transparent 1px 4px); }}
#vig {{ inset:0; background: radial-gradient(ellipse at center, rgba(0,0,0,0) 50%, rgba(0,0,0,.85) 100%); }}
#cam {{ left:-160px; top:1380px; width:760px; opacity:.85; }}
#rec {{ left:46px; top:86px; font-family:'Cousine'; font-weight:700; font-size:34px; color:#fff; direction:ltr; letter-spacing:1px; }}
#rec i {{ display:inline-block; width:22px; height:22px; border-radius:50%; background:var(--red); margin-right:12px; vertical-align:-2px; }}
#tc {{ left:46px; top:134px; font-family:'Cousine'; font-size:28px; color:#bdb6a0; direction:ltr; }}
#logo {{ right:26px; top:64px; width:290px; }}
.tw {{ position:absolute; right:100px; left:100px; white-space:pre-wrap; text-align:right; line-height:1.15; }}
.tw .ch {{ display:none; }}
.tw .caret {{ display:inline-block; width:.07em; height:.95em; background:var(--yellow); margin-right:5px; vertical-align:-0.1em; opacity:0; }}
.huge {{ font-size:124px; font-weight:900; color:var(--yellow); }}
.mid {{ font-size:60px; font-weight:800; }}
.sm {{ font-size:46px; font-weight:500; color:#E9E2CC; }}
.y {{ color:var(--yellow); }} .r {{ color:var(--red); }}
.ctr {{ text-align:center; }}
.card {{ background:#000; border:6px solid var(--yellow); border-radius:8px; box-shadow: 0 30px 70px rgba(0,0,0,.8); }}
.card img {{ display:block; width:100%; }}
.tag {{ position:absolute; top:-58px; left:-6px; background:var(--yellow); color:#000; font-weight:900; font-size:34px; padding:6px 22px 8px; border-radius:10px 10px 0 0; }}
.corner {{ position:absolute; width:60px; height:60px; border:6px solid var(--red); }}
.vcard {{ left:150px; top:330px; width:620px; height:788px; background:#000; }}
.vid {{ left:156px; top:336px; width:608px; height:776px; object-fit:cover; z-index:5; }}
#hud {{ z-index:20; }} #fx {{ z-index:30; }} #s7 {{ z-index:25; }} #s4, #s5v {{ z-index:4; }}
#a1, #a2, #a3, #e1, #e2 {{ z-index:6; }}
#catw {{ left:400px; top:330px; width:600px; }}
#milkw {{ left:110px; top:470px; width:250px; }}
#keyhole {{ left:470px; top:520px; width:140px; height:220px; }}
#datechip {{ }}
.icon {{ width:270px; height:280px; border:5px solid #3b3626; border-radius:22px; background:#0d0c08; color:#E9E2CC; display:flex; flex-direction:column; align-items:center; justify-content:center; gap:14px; }}
.icon svg {{ width:130px; height:130px; }}
.icon b {{ font-size:38px; font-weight:800; text-align:center; line-height:1.05; }}
#ic3 {{ color:var(--red); border-color:var(--red); }}
#count {{ left:0; right:0; top:560px; text-align:center; font-family:'Heebo'; font-weight:900; font-size:230px; color:var(--yellow); direction:ltr; letter-spacing:-6px; }}
#src {{ left:0; right:0; top:1520px; text-align:center; font-size:32px; color:#8f8875; direction:ltr; }}
#strike {{ right:275px; width:530px; top:722px; height:18px; background:var(--red); transform-origin:100% 50%; box-shadow:0 0 30px rgba(255,46,46,.6); }}
#nospeak {{ left:350px; top:1090px; width:380px; height:380px; }}
#nospeak svg {{ width:100%; height:100%; }}
#cta {{ left:0; right:0; top:1540px; text-align:center; }}
#cta span {{ display:inline-block; font-weight:900; font-size:70px; color:#000; background:var(--yellow); padding:18px 56px; border-radius:999px; }}
#endbg {{ inset:0; background: radial-gradient(100% 70% at 50% 40%, #2a2410 0%, #0d0b06 60%, #000 100%); }}
#endlogo {{ left:270px; top:400px; width:540px; }}
#support {{ left:0; right:0; top:1010px; text-align:center; }}
#support span {{ display:inline-block; font-weight:900; font-size:74px; color:#000; background:var(--yellow); padding:28px 60px; border-radius:999px; box-shadow:0 0 0 10px rgba(255,194,14,.22); }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920" data-layout-allow-overlap data-layout-allow-overflow>

  <div id="bg" class="clip abs" style="inset:0" data-start="0" data-duration="{END}" data-track-index="0" data-track-kind="graphics">
    <div id="grid" class="abs"></div>
    <div id="camw" class="abs" style="inset:0">{CAM_SVG.replace('<svg ', '<svg id="cam" class="abs" ')}</div>
  </div>

  <div id="s2" class="clip abs" style="inset:0" data-start="0" data-duration="6.75" data-track-index="2" data-track-kind="graphics">
    <div id="milkw" class="abs">{MILK_SVG}</div>
    <div id="catw" class="abs">{CAT_SVG}</div>
    <div id="blines" class="abs" style="inset:0">
    {tw("b0", "sm y", "top:990px")}
    {tw("b1", "mid", "top:1060px")}
    {tw("b2", "mid", "top:1160px")}
    {tw("b3", "huge", "top:1240px; font-size:70px")}
    </div>
    {tw("g1", "mid ctr", "top:1010px; font-size:104px; font-weight:900")}
    {tw("g2", "huge ctr", "top:1135px; font-size:124px")}
  </div>

  <div id="s3" class="clip abs" style="inset:0" data-start="6.45" data-duration="4.45" data-track-index="3" data-track-kind="graphics">
    {tw("c0", "sm y ctr", "top:350px")}
    {tw("c1", "huge ctr", "top:410px; font-size:150px")}
    {tw("c2", "mid ctr", "top:600px")}
    {tw("c3", "sm ctr", "top:690px; font-size:40px")}
    <div id="icons" class="abs" style="left:40px; right:40px; top:810px; display:flex; justify-content:center; gap:34px; direction:rtl">
      <div id="ic1" class="icon">{ICON_SVG['tv']}<b>טלוויזיה</b></div>
      <div id="ic2" class="icon">{ICON_SVG['radio']}<b>רדיו</b></div>
      <div id="ic3" class="icon">{ICON_SVG['phone']}<b>התבטאויות<br>ברשת</b></div>
    </div>
  </div>

  <div id="s4" class="clip abs" style="inset:0" data-start="10.75" data-duration="12.25" data-track-index="4" data-track-kind="graphics">
    <div id="ev1" class="abs card vcard"><div class="corner" style="right:-20px;bottom:-20px;border-left:none;border-top:none"></div></div>
    {tw("a1", "huge", "top:1175px; font-size:110px")}
    {tw("a2", "mid", "top:1312px")}
    {tw("a3", "mid", "top:1312px")}
  </div>
  <video id="v1" class="clip abs vid" src="assets/golan_h.mp4" muted playsinline data-start="11.0" data-duration="5.65" data-track-index="10"></video>
  <video id="v2" class="clip abs vid" src="assets/golan_y.mp4" muted playsinline data-start="16.7" data-duration="6.05" data-track-index="11"></video>

  <div id="s5v" class="clip abs" style="inset:0" data-start="22.85" data-duration="5.5" data-track-index="5" data-track-kind="graphics">
    <div id="ev2" class="abs card vcard"><div class="corner" style="right:-20px;bottom:-20px;border-left:none;border-top:none"></div></div>
    {tw("e1", "mid y", "top:1180px; font-size:76px")}
    {tw("e2", "mid", "top:1285px")}
  </div>
  <video id="v3" class="clip abs vid" src="assets/rayten_v.mp4" muted playsinline data-start="23.05" data-duration="5.03" data-track-index="12"></video>

  <div id="s5" class="clip abs" style="inset:0" data-start="28.25" data-duration="5.45" data-track-index="6" data-track-kind="graphics">
    <div id="count" class="abs">0</div>
    {tw("f1", "mid ctr", "top:880px; font-size:72px")}
    {tw("f2", "mid ctr", "top:975px; font-size:72px")}
    {tw("f3", "huge ctr r", "top:1130px; font-size:100px; right:30px; left:30px")}
    {tw("f4", "mid ctr", "top:1275px; font-size:60px; right:30px; left:30px")}
    <div id="src" class="abs">Big Brother Watch · 2021–2026</div>
  </div>

  <div id="s6" class="clip abs" style="inset:0" data-start="33.65" data-duration="{END - 33.65:.2f}" data-track-index="7" data-track-kind="graphics">
    <div id="qwrap" class="abs" style="inset:0">
      {tw("d1", "huge ctr", "top:650px; font-size:150px; color:#fff")}
      <div id="nospeak" class="abs"><svg viewBox="0 0 200 200"><path d="M48 58 h104 q16 0 16 16 v46 q0 16 -16 16 h-50 l-26 24 v-24 h-28 q-16 0 -16 -16 v-46 q0 -16 16 -16 Z" fill="#fff"/><circle cx="74" cy="97" r="9" fill="#111"/><circle cx="100" cy="97" r="9" fill="#111"/><circle cx="126" cy="97" r="9" fill="#111"/><circle cx="100" cy="100" r="86" fill="none" stroke="#FF2E2E" stroke-width="18"/><path d="M39 39 L161 161" stroke="#FF2E2E" stroke-width="18" stroke-linecap="round"/></svg></div>
      {tw("d2", "huge ctr r", "top:870px; font-size:140px; right:40px; left:40px")}
    </div>
    <div id="cta" class="abs"><span>מה דעתכם? 👇</span></div>
  </div>

  <div id="hud" class="clip abs" style="inset:0" data-start="0" data-duration="{END}" data-track-index="13" data-track-kind="graphics">
    <div id="rec" class="abs"><i id="recdot"></i>REC</div>
    <div id="tc" class="abs">CAM 14 · 00:00:00</div>
    <img id="logo" class="abs" src="assets/logo-light.png" />
  </div>

  <div id="s7" class="clip abs" style="inset:0" data-start="{END}" data-duration="{TOTAL - END:.2f}" data-track-index="14" data-track-kind="graphics">
    <div id="endbg" class="abs"></div>
    <img id="endlogo" class="abs" src="assets/logo-light.png" />
    <div id="support" class="abs"><span>💛 תמכו בפעילות שלנו</span></div>
  </div>

  <div id="fx" class="clip abs" style="inset:0; pointer-events:none" data-start="0" data-duration="{TOTAL}" data-track-index="15" data-track-kind="graphics">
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
// HUD: rec blink + timecode (stepped)
tl.to('#recdot', {{ opacity: 0.15, duration: 0.5, repeat: {int(END / 0.5)}, yoyo: true, ease: 'steps(1)' }}, 0);
const tc = document.getElementById('tc'); const tco = {{ s: 0 }};
tl.to(tco, {{ s: {END}, duration: {END}, ease: 'none', onUpdate: () => {{
  const s = Math.floor(tco.s); tc.textContent = 'CAM 14 · 00:00:' + String(s).padStart(2, '0'); }} }}, 0);
// CCTV camera slowly panning
tl.fromTo('#camhead', {{ rotation: -6, svgOrigin: '160 160' }}, {{ rotation: 7, duration: 15, ease: 'sine.inOut', repeat: 1, yoyo: true, svgOrigin: '160 160' }}, 0);
tl.to('#camlens', {{ fill: '#ff1a1a', duration: 0.3 }}, 33.4);
tl.to('#cam', {{ scale: 1.3, x: 200, y: 120, opacity: 0.9, duration: 1.0, ease: 'power2.inOut', transformOrigin: '0% 100%' }}, 33.4);
tl.fromTo('#grid', {{ backgroundPosition: '0px 0px' }}, {{ backgroundPosition: '0px 180px', duration: {END}, ease: 'none' }}, 0);
tl.fromTo('#scan', {{ y: 0 }}, {{ y: 4, duration: 0.08, repeat: {int(TOTAL / 0.16)}, yoyo: true, ease: 'steps(1)' }}, 0);

// S2 cat & milk (opening)
tl.fromTo('#catw', {{ x: 700, rotation: 8 }}, {{ x: 0, rotation: 0, duration: 0.45, ease: 'back.out(1.6)' }}, 0.12);
tl.fromTo('#milkw', {{ y: 500, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.4, ease: 'back.out(1.8)' }}, 0.35);
tl.fromTo('#flagcloth', {{ scaleX: 0, svgOrigin: '522 178' }}, {{ scaleX: 1, svgOrigin: '522 178', duration: 0.4, ease: 'back.out(2)' }}, 0.95);
tl.to('#flagcloth', {{ skewY: 4, svgOrigin: '522 178', duration: 0.6, repeat: 8, yoyo: true, ease: 'sine.inOut' }}, 1.4);
tl.fromTo('#tail', {{ rotation: -8, svgOrigin: '400 560' }}, {{ rotation: 10, svgOrigin: '400 560', duration: 0.8, repeat: 6, yoyo: true, ease: 'sine.inOut' }}, 0.4);
tl.set('#tongue', {{ scaleY: 0, svgOrigin: '326 326' }}, 0);
tl.to(['#pupL', '#pupR'], {{ x: -20, duration: 0.18, ease: 'power2.out' }}, 5.95);
tl.to('#head', {{ rotation: -6, svgOrigin: '300 380', duration: 0.4, ease: 'power2.out' }}, 5.95);
tl.to('#star', {{ scale: 1.3, svgOrigin: '300 205', duration: 0.22, repeat: 3, yoyo: true }}, 1.3);
tl.to('#tongue', {{ scaleY: 1, x: 8, duration: 0.15, repeat: 3, yoyo: true, ease: 'sine.inOut' }}, 2.15);
tl.fromTo('#milkw', {{ rotation: 0 }}, {{ rotation: 6, duration: 0.07, repeat: 5, yoyo: true, transformOrigin: '50% 100%', immediateRender: false }}, 2.5);
type('b0'); type('b1'); type('b2'); type('b3');
type('g1'); type('g2');
tl.to(['#g1', '#g2'], {{ opacity: 0, y: -30, duration: 0.3 }}, 2.95);
tl.to('#s2 > *', {{ opacity: 0, duration: 0.3 }}, 6.4);

// S3 one authority
type('c0'); type('c1'); type('c2'); type('c3');
[{ICONS[0]}, {ICONS[1]}, {ICONS[2]}].forEach((t, i) => tl.fromTo('#ic' + (i + 1), {{ scale: 0, rotation: -10 }}, {{ scale: 1, rotation: 0, duration: 0.35, ease: 'back.out(2.4)' }}, t));
tl.to('#ic3', {{ scale: 1.12, duration: 0.25, repeat: 3, yoyo: true, ease: 'sine.inOut' }}, 9.85);
tl.fromTo('#redflash', {{ opacity: 0.35 }}, {{ opacity: 0, duration: 0.5, immediateRender: false }}, 9.85);
tl.to('#s3 > *', {{ opacity: 0, duration: 0.3 }}, 10.55);

// S4 Golan clips
tl.fromTo('#ev1', {{ opacity: 0, scale: 1.2 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: 'power3.out' }}, 10.78);
tl.fromTo('#flash', {{ opacity: 0.5 }}, {{ opacity: 0, duration: 0.3, immediateRender: false }}, 11.0);
tl.fromTo('#v1', {{ opacity: 0 }}, {{ opacity: 1, duration: 0.08 }}, 11.0);
tl.fromTo('#flash', {{ opacity: 0.35 }}, {{ opacity: 0, duration: 0.25, immediateRender: false }}, 16.7);
type('a1'); type('a2'); type('a3');
tl.to('#a2', {{ opacity: 0, duration: 0.15 }}, 16.6);
tl.to(['#ev1', '#a1', '#a3'], {{ opacity: 0, y: -40, duration: 0.25, ease: 'power2.in' }}, 22.72);

// S4b Rayten clip
tl.fromTo('#ev2', {{ opacity: 0, scale: 1.2 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: 'power3.out' }}, 22.86);
tl.fromTo('#flash', {{ opacity: 0.5 }}, {{ opacity: 0, duration: 0.3, immediateRender: false }}, 23.05);
tl.fromTo('#v3', {{ opacity: 0 }}, {{ opacity: 1, duration: 0.08 }}, 23.05);
type('e1'); type('e2');
tl.to(['#ev2', '#e1', '#e2'], {{ opacity: 0, y: -40, duration: 0.25 }}, 28.05);

// S5 UK counter
const cnt = document.getElementById('count'); const co = {{ v: 0 }};
tl.fromTo(co, {{ v: 0 }}, {{ v: 62000, duration: 1.0, ease: 'power2.out', onUpdate: () => {{ cnt.textContent = Math.round(co.v / 100) * 100 >= 62000 ? '62,000' : (Math.round(co.v / 100) * 100).toLocaleString('en-US'); }} }}, 28.45);
tl.fromTo('#count', {{ scale: 0.7, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.3 }}, 28.4);
tl.fromTo('#count', {{ scale: 1.15 }}, {{ scale: 1, duration: 0.3, ease: 'back.out(3)', immediateRender: false }}, 29.47);
type('f1'); type('f2'); type('f3'); type('f4', true);
tl.fromTo('#src', {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, 29.6);
tl.to(['#count', '#f1', '#f2'], {{ opacity: 0.65, duration: 0.3 }}, 31.1);
tl.fromTo('#redflash', {{ opacity: 0.45 }}, {{ opacity: 0, duration: 0.5, immediateRender: false }}, 31.22);
tl.fromTo('#f3', {{ scale: 1.15 }}, {{ scale: 1, duration: 0.4, ease: 'back.out(3)', immediateRender: false }}, 31.25);
tl.to('#s5 > *', {{ opacity: 0, duration: 0.3 }}, 33.4);

// S6 question
type('d1'); type('d2', true);
tl.fromTo('#flash', {{ opacity: 0.25 }}, {{ opacity: 0, duration: 0.35, immediateRender: false }}, {HIT});
tl.fromTo('#redflash', {{ opacity: 0.5 }}, {{ opacity: 0, duration: 0.6, immediateRender: false }}, {HIT});
tl.fromTo('#qwrap', {{ x: -16 }}, {{ x: 0, duration: 0.05, repeat: 5, yoyo: true, immediateRender: false }}, {HIT});
tl.fromTo('#nospeak', {{ scale: 0, rotation: -25, opacity: 0 }}, {{ scale: 1, rotation: 0, opacity: 1, duration: 0.4, ease: 'back.out(2.6)' }}, {HIT});
tl.fromTo('#cta', {{ y: 100, opacity: 0, scale: 0.6 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.4, ease: 'back.out(2.2)' }}, {CTA});
tl.to('#cta span', {{ scale: 1.06, duration: 0.3, repeat: 1, yoyo: true, ease: 'sine.inOut' }}, {CTA + 0.45});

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
