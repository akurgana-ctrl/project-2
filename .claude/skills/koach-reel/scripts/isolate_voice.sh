#!/usr/bin/env bash
# Voice isolation for every Koach Hitarvut video (DeepFilterNet 3, open source, CPU).
# Removes background noise while keeping the speaker's level - measured on the
# Amsalem reel: noise -38 dB -> -61..-69 dB, speech stayed at -20 dB
# (the old ffmpeg afftdn chain dropped the voice to -27 dB).
# Usage: bash isolate_voice.sh <input video/audio> <output.wav>
# Output: 48 kHz mono WAV, cleaned + light compressor/EQ, ready to cut and mix.
set -euo pipefail
IN="${1:?input}"; OUT="${2:?output.wav}"
VENV="${DF_VENV:-$HOME/.cache/koach-dfvenv}"
MODEL_DIR="$HOME/.cache/DeepFilterNet"

# 1. one-time setup: venv with CPU torch + deepfilternet (~1 min)
if [ ! -x "$VENV/bin/python" ]; then
  python3 -m venv "$VENV"
  "$VENV/bin/pip" install -q torch torchaudio --index-url https://download.pytorch.org/whl/cpu
  "$VENV/bin/pip" install -q deepfilternet soundfile
fi
# deepfilternet 0.5.x imports a torchaudio module that newer torchaudio removed
IO=$("$VENV/bin/python" -c "import importlib.util as u;print(u.find_spec('df').submodule_search_locations[0])")/io.py
grep -q "except Exception:" "$IO" || sed -i 's|^from torchaudio.backend.common import AudioMetaData|try:\n    from torchaudio.backend.common import AudioMetaData\nexcept Exception:\n    AudioMetaData = object|' "$IO"
# 2. model: github.com release links are blocked here, raw.githubusercontent.com works
if [ ! -d "$MODEL_DIR/DeepFilterNet3" ]; then
  mkdir -p "$MODEL_DIR"
  curl -sL -o "$MODEL_DIR/DeepFilterNet3.zip" https://raw.githubusercontent.com/Rikorose/DeepFilterNet/main/models/DeepFilterNet3.zip
  (cd "$MODEL_DIR" && unzip -oq DeepFilterNet3.zip)
fi

TMP=$(mktemp -d)
ffmpeg -v error -y -i "$IN" -vn -ac 1 -ar 48000 "$TMP/raw.wav"
"$VENV/bin/python" - "$TMP/raw.wav" "$TMP/enh.wav" <<'PY'
import sys, soundfile as sf, torch
from df.enhance import enhance, init_df
model, st, _ = init_df()
x, sr = sf.read(sys.argv[1], dtype="float32")
y = enhance(model, st, torch.from_numpy(x)[None])
sf.write(sys.argv[2], y[0].numpy(), sr)
PY
# 3. light polish only - DeepFilterNet already did the heavy lifting
ffmpeg -v error -y -i "$TMP/enh.wav" -af "highpass=f=80,acompressor=threshold=-22dB:ratio=2.5:attack=10:release=150,equalizer=f=3000:t=q:w=1.2:g=1.5" -ar 48000 "$OUT"
rm -rf "$TMP"
# report: noise floor (quietest 10%) vs speech, before/after
for f in "$IN" "$OUT"; do
  printf '%-40s ' "$(basename "$f")"
  ffmpeg -i "$f" -vn -af "asetnsamples=n=4800,astats=metadata=1:reset=1,ametadata=print:key=lavfi.astats.Overall.RMS_level" -f null - 2>&1 \
   | grep -o 'RMS_level=[-0-9.inf]*' | cut -d= -f2 | grep -v inf | sort -n \
   | awk '{a[NR]=$1} END{printf "noise floor %.0f dB, speech %.0f dB\n", a[int(NR*0.1)+1], a[int(NR*0.7)]}'
done
