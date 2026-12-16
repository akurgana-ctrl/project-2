import math
def star(cx, cy, R, r, rot=-90):
    pts = []
    for i in range(10):
        a = math.radians(rot + i * 36); rr = R if i % 2 == 0 else r
        pts.append(f"{cx + rr*math.cos(a):.1f} {cy + rr*math.sin(a):.1f}")
    return "M" + " L".join(pts) + " Z"
FUR, FUR2, DARK, CREAM = "#c8161d", "#b01219", "#7c0a10", "#f6e7c6"
CAT_SVG = f'''<svg viewBox="0 0 600 620" xmlns="http://www.w3.org/2000/svg">
  <g id="flag">
    <rect x="512" y="120" width="10" height="480" rx="4" fill="#8a6a3a"/>
    <circle cx="517" cy="116" r="9" fill="#FFC20E"/>
    <path id="flagcloth" d="M522 128 Q560 118 598 128 L598 228 Q560 218 522 228 Z" fill="#d7141c"/>
    <path d="{star(542, 148, 9, 3.8)}" fill="#FFC20E"/>
    <path d="M548 200 Q570 196 572 176 Q566 190 552 192" fill="none" stroke="#FFC20E" stroke-width="5" stroke-linecap="round"/>
    <path d="M550 172 L568 196" stroke="#FFC20E" stroke-width="5" stroke-linecap="round"/><path d="M545 176 L556 168" stroke="#FFC20E" stroke-width="6" stroke-linecap="round"/>
  </g>
  <g id="tail"><path d="M400 560 Q500 560 500 440 Q500 380 470 368" fill="none" stroke="{FUR2}" stroke-width="34" stroke-linecap="round"/>
    <path d="M497 470 L500 440 M488 520 L496 500" stroke="{DARK}" stroke-width="8" stroke-linecap="round"/></g>
  <path d="M175 590 Q160 390 300 372 Q440 390 425 590 Z" fill="{FUR}"/>
  <path d="M190 470 Q205 452 222 470 M378 470 Q395 452 410 470" fill="none" stroke="{DARK}" stroke-width="8" stroke-linecap="round"/>
  <ellipse cx="300" cy="480" rx="72" ry="92" fill="{CREAM}"/>
  <path d="{star(300, 470, 26, 11)}" fill="#FFC20E" opacity=".9"/>
  <ellipse cx="245" cy="590" rx="48" ry="24" fill="{FUR2}"/><ellipse cx="355" cy="590" rx="48" ry="24" fill="{FUR2}"/>
  <path d="M225 388 Q300 420 375 388 L380 410 Q300 445 220 410 Z" fill="#FFC20E"/>
  <g id="head">
    <path d="M190 215 L200 92 L282 168 Z" fill="{FUR}"/><path d="M206 190 L212 122 L258 168 Z" fill="{DARK}"/>
    <path d="M410 215 L400 92 L318 168 Z" fill="{FUR}"/><path d="M394 190 L388 122 L342 168 Z" fill="{DARK}"/>
    <circle cx="300" cy="275" r="118" fill="{FUR}"/>
    <path d="M240 170 Q250 188 244 205 M360 170 Q350 188 356 205" fill="none" stroke="{DARK}" stroke-width="7" stroke-linecap="round"/>
    <path id="star" d="{star(300, 205, 40, 16)}" fill="#FFC20E" stroke="#fff3b0" stroke-width="2"/>
    <ellipse cx="300" cy="318" rx="62" ry="44" fill="{CREAM}"/>
    <g id="eyes">
      <ellipse cx="252" cy="282" rx="31" ry="19" fill="#f4d84a"/>
      <ellipse cx="348" cy="282" rx="31" ry="19" fill="#f4d84a"/>
      <ellipse id="pupL" cx="252" cy="284" rx="6" ry="16" fill="#111"/>
      <ellipse id="pupR" cx="348" cy="284" rx="6" ry="16" fill="#111"/>
      <path d="M219 280 Q252 258 285 276 L285 266 L219 266 Z" fill="{FUR2}"/>
      <path d="M315 276 Q348 258 381 280 L381 266 L315 266 Z" fill="{FUR2}"/>
      <path d="M222 260 L282 270" stroke="#2a0406" stroke-width="7" stroke-linecap="round"/>
      <path d="M318 270 L378 260" stroke="#2a0406" stroke-width="7" stroke-linecap="round"/>
    </g>
    <path d="M288 305 L312 305 L300 318 Z" fill="#4a0a0e"/>
    <path d="M300 318 Q300 334 284 336 M300 318 Q306 336 330 328" fill="none" stroke="#2a0406" stroke-width="4" stroke-linecap="round"/>
    <ellipse id="tongue" cx="326" cy="333" rx="11" ry="8" fill="#e8607a"/>
    <g stroke="#fff6e0" stroke-width="3" stroke-linecap="round" opacity=".9">
      <path d="M240 318 L170 306"/><path d="M240 328 L168 334"/><path d="M360 318 L430 306"/><path d="M360 328 L432 334"/>
    </g>
  </g>
</svg>
'''
