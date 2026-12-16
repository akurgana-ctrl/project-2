#!/usr/bin/env python3
"""Sound mix for a "thriller reel" (koach-thriller-reel).

Usage:
  mix.py <project_dir> <out.wav> <music.mp3> <music_offset_sec> <total_sec> <end_screen_sec>

Reads from the project:
  cues.json   [[time, kind, gain], ...]   written by the build script
  meta2.json  {"speech": [[start, end, clip_id, src_offset], ...], "hit": HIT, "end": END, "total": TOTAL}
  assets/<clip_id>.wav  the speech of each embedded video clip (mono)

Layers:
  1. One different sound per visual event (MAP below). kind "key" = heavy, slightly random typewriter key.
  2. Heartbeat bed that speeds up 78 -> 118 bpm until just before HIT, then stops (stop-down before the hit).
  3. Music from music_offset, faded in, ducked by 72% under speech, swelled on the end screen.
  4. Speech from the clips on top.

Needs: numpy, soundfile, librosa (the earshot venv has them: ~/earshot/.venv/bin/python)
Sounds: wyzowl/sfx-kit (CC0). Folder from $SFX_KIT (default ~/sfx-kit), fetch with .claude/skills/sfx-kit/scripts/fetch.sh
"""
import glob, json, os, random, sys
import numpy as np, soundfile as sf, librosa

P, OUT, MUS = sys.argv[1], sys.argv[2], sys.argv[3]
OFF, T, END = float(sys.argv[4]), float(sys.argv[5]), float(sys.argv[6])
SFX = os.path.join(os.environ.get("SFX_KIT", os.path.expanduser("~/sfx-kit")), "sounds")
SR = 48000; N = int(SR * T); random.seed(5)

cache = {}
def get(n):
    if n not in cache:
        hits = glob.glob(f"{SFX}/*/{n}.wav")
        if not hits: sys.exit(f"sound not found: {n} (is SFX_KIT right? {SFX})")
        y, _ = librosa.load(hits[0], sr=SR, mono=False)
        cache[n] = np.vstack([y, y]) if y.ndim == 1 else y
    return cache[n]

mix = np.zeros((2, N))
def place(y, t, g, pan=0.0):
    i = int(t * SR)
    if i < 0: y = y[:, -i:]; i = 0
    n = min(y.shape[1], N - i)
    if n <= 0: return
    mix[0, i:i + n] += y[0, :n] * g * (1 - max(0, pan))
    mix[1, i:i + n] += y[1, :n] * g * (1 + min(0, pan))

def pitch(y, semi):
    r = 2 ** (semi / 12); idx = np.arange(0, y.shape[1] - 1, r)
    return np.vstack([np.interp(idx, np.arange(y.shape[1]), c) for c in y])

# kind -> [(sfx-kit sound, gain), ...]. Every new visual element gets its own kind: never reuse one sound for everything.
MAP = {
    # typing
    'space': [('mechanical-switch-light', 0.5)],
    'return': [('mechanical-slider-light', 0.7), ('mechanical-latch-light', 0.5)],
    # transitions
    'whoosh': [('whoosh-fast-soft', 0.8)], 'rev': [('reverse-whoosh-medium-soft', 0.8)],
    'slide': [('foley-fabric-slide', 0.9), ('whoosh-fast-soft', 0.5)],
    # impacts
    'hit': [('boom-hit-medium', 0.9), ('impact-light-hard', 0.3)], 'sub': [('bass-sub-drop-medium', 0.8)],
    'boom': [('boom-hit-soft', 0.8)], 'thud': [('impact-medium-soft', 0.9)],
    'redpulse': [('bass-rumble-short', 0.9)],
    'stamp': [('cinematic-slam-big', 0.7), ('mechanical-lock-heavy', 0.6)],
    'buzz': [('notification-failure-thud', 0.9), ('notification-error-clear', 0.4)],   # "לא נכון"
    'alarm': [('notification-alert-clear', 0.5), ('bass-rumble-short', 0.6)],          # red badge
    # objects popping in
    'card': [('foley-card-slide', 0.9), ('click-snap-medium', 0.4)],
    'pin': [('click-snap-soft', 0.9), ('foley-paper-touch', 0.7)],                     # note pinned to board
    'string': [('swipe-medium-firm', 0.7), ('foley-fabric-slide', 0.5)],               # red string drawn
    'sticker': [('pop-large-in', 0.85), ('swish-medium', 0.5)],                        # round photo sticker
    'paper': [('foley-paper-slide', 0.9)], 'icon': [('click-snap-medium', 0.9), ('data-tick', 0.5)],
    'snap': [('click-snap-soft', 1.0)], 'rec': [('click-toggle-on-soft', 0.8)],
    'strike': [('swipe-medium-firm', 0.9), ('writing-pen-tick', 0.6)],
    'row': [('mechanical-ratchet-light', 0.6), ('writing-pen-tick', 0.5)],
    'flag': [('foley-fabric-slide', 0.7), ('swipe-medium-firm', 0.3)],
    'starping': [('notification-success-sparkle', 0.35), ('pop-small-in', 0.6), ('click-toggle-on-soft', 0.4)],
    # money / numbers / time
    'money': [('money-register', 0.8), ('money-notes', 0.6)], 'register': [('money-register', 0.9)],
    'coins': [('money-coins-pour', 0.9), ('money-coin-drop', 0.6)], 'coinstack': [('money-coin-stack', 0.9)],
    'counter': [('data-countup-short', 0.8)], 'tick': [('time-clock', 0.55)],
    # atmosphere
    'horn': [('bass-rumble-long', 0.8), ('boom-drop-soft', 0.6)], 'drone': [('riser-2s-soft', 0.5)],
    'shimmer': [('shimmer-short-soft', 0.8)],
}

for t, kind, g in json.load(open(f"{P}/cues.json")):
    if kind == 'key':   # old, heavy typewriter key: low rocker + latch, random pitch and pan
        place(pitch(get('mechanical-switch-heavy'), random.uniform(-4, -1)), t, 0.42 * g, random.uniform(-.2, .2))
        place(pitch(get('mechanical-latch-light'), random.uniform(-2, 2)), t + 0.004, 0.22 * g)
    elif kind == 'heart':
        pass
    else:
        if kind not in MAP: sys.exit(f"cue kind '{kind}' has no sound in MAP")
        for n, gg in MAP[kind]: place(get(n), t, g * gg)

# heartbeat bed
meta = json.load(open(f"{P}/meta2.json")); SP = meta['speech']; HIT = meta['hit']
def insp(t, pad=0.15): return any(a - pad <= t <= b + pad for a, b, _, _ in SP)
hb = pitch(get('impact-medium-soft'), -9)
t = 0.8
while t < HIT - 0.45:
    bpm = 78 + 40 * min(1, t / HIT)
    q = 0.3 if insp(t) else 1.0
    place(hb, t, 0.55 * q)
    if t + 0.22 < HIT - 0.45: place(hb, t + 0.22, 0.38 * q)
    t += 60 / bpm

# music
m, _ = librosa.load(MUS, sr=SR, mono=False, offset=OFF, duration=T)
if m.ndim == 1: m = np.vstack([m, m])
tt = np.arange(m.shape[1]) / SR
env = np.clip(tt / 1.0, 0, 1) * np.where(tt < END, 1.0, 1.0 + 0.6 * np.clip((tt - END) / 0.4, 0, 1)) * np.clip((T - tt) / 0.8, 0, 1)
duck = np.ones_like(tt)
for a, b, _, _ in SP:
    duck = np.minimum(duck, 1 - 0.72 * np.clip(np.minimum((tt - (a - 0.3)) / 0.3, ((b + 0.3) - tt) / 0.3), 0, 1))
m = m * env * duck
m = m * (0.085 / np.sqrt((m ** 2).mean()))

# speech from embedded clips
for a, b, cid, src in SP:
    v, _ = librosa.load(f"{P}/assets/{cid}.wav", sr=SR, mono=True, offset=src, duration=b - a)
    v = v / np.sqrt((v ** 2).mean()) * 0.16
    f = int(0.03 * SR); r = np.ones_like(v); r[:f] = np.linspace(0, 1, f); r[-f:] = np.linspace(1, 0, f)
    place(np.vstack([v * r, v * r]), a, 1.0)

out = mix + (m[:, :N] if m.shape[1] >= N else np.pad(m, ((0, 0), (0, N - m.shape[1]))))
pk = np.abs(out).max(); out = out / pk * 0.89 if pk > 0.89 else out
sf.write(OUT, out.T, SR); print('peak', round(float(pk), 3))
