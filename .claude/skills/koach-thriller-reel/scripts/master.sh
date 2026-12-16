#!/bin/sh
# Master and mux a thriller reel, then measure it.
# Usage: master.sh <silent.mp4> <mix.wav> <out.mp4> [lift_from lift_to end_damp_from]
#   optional gain envelope (seconds): +3 dB between lift_from..lift_to (a quiet stretch),
#   -5.5 dB from end_damp_from on (end screen), so the ending doesn't jump above the body.
set -e
V=$1; A=$2; O=$3
PY=${PY:-$HOME/earshot/.venv/bin/python}
TMP=$(mktemp -d)
if [ -n "$6" ]; then
  "$PY" - "$A" "$TMP/env.wav" "$4" "$5" "$6" <<'EOF'
import sys, numpy as np, soundfile as sf
y, sr = sf.read(sys.argv[1]); t = np.arange(len(y)) / sr
a, b, e = map(float, sys.argv[3:6])
db = np.interp(t, [0, a - 1, a, b, b + 1, e - 0.7, e, t[-1] + 1], [0, 0, 3, 3, 0, 0, -5.5, -5.5])
sf.write(sys.argv[2], y * (10 ** (db / 20))[:, None], sr)
EOF
  A=$TMP/env.wav
fi
# EQ dip at 2 kHz, narrower stereo, limiter BEFORE loudnorm (no true-peak clipping), -14 LUFS
ffmpeg -y -loglevel error -i "$A" -af "equalizer=f=2000:t=q:w=1:g=-4,stereotools=slev=0.5,alimiter=limit=0.5:attack=1:release=60:level=disabled,loudnorm=I=-14:TP=-2:LRA=11:linear=true" -ar 48000 "$TMP/m.wav"
ffmpeg -y -loglevel error -i "$V" -i "$TMP/m.wav" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest "$O"
ffmpeg -i "$O" -af ebur128=peak=true -f null - 2>&1 | grep -A20 Summary | grep -E "I:|Peak:"
OA=$(realpath "$O")
if [ -x "$PY" ]; then (cd "$(dirname "$PY")/../.." && "$PY" -m earshot critique "$OA" --threads 3 2>&1 | grep -E "VERDICT|\[critical|\[major|\[minor") || true; fi
rm -rf "$TMP"
