#!/bin/sh
# Download the tense Kevin MacLeod tracks used in these reels (CC BY 4.0 - credit required in the post caption).
# Usage: fetch_music.sh <dir>   (outside the repo)
D=${1:-$HOME/koach-music}; mkdir -p "$D"
for T in "The Hive" "Unseen Horrors" "Impact Prelude" "Interloper" "Dark Times" "Gathering Darkness" "Darkness Speaks" "Unanswered Questions"; do
  F="$D/$(echo "$T" | tr ' ' '_').mp3"
  [ -s "$F" ] && continue
  U="https://incompetech.com/music/royalty-free/mp3-royaltyfree/$(echo "$T" | sed 's/ /%20/g').mp3"
  curl -sL --max-time 120 -o "$F" "$U" && file "$F" | grep -q Audio && echo "ok  $T" || { echo "FAIL $T (slow site: retry)"; rm -f "$F"; }
done
