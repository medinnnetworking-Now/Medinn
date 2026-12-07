#!/bin/sh
# Rebuild the film: sh films/standing/build.sh  (run from anywhere). Put your recordings in voices/NN.wav (or .mp3 → wav) and clips in footage/F1.mp4…
set -e
cd "$(dirname "$0")/../.."
PY=.venv/bin/python; D=films/standing
FF7=${FF7:-}                                   # a folder holding an ffmpeg >= 7 named 'ffmpeg' (the system's 6.x is refused by mux.sh)
[ -n "$FF7" ] && export PATH="$FF7:$PATH"
sh $D/tools/prep_footage.sh                    # 1. your clips → 6 fps grey frames (stand-ins stay where a clip is missing)
node core/render/events.mjs $D                 # 2. timeline from the voice durations → events.json (needs voices/dur.json)
$PY $D/music/score.py                          # 3. original chip score
$PY $D/mix.py                                  # 4. foley + narration + music ducking → mix.wav
node $D/tools/subs.mjs                         # 5. dialog boxes → out/standing.srt
node core/render/video.mjs $D --fps 24 --workers 4 --out $D/out/video24.mp4   # 6. frame by frame (about 15 min)
sh core/render/mux.sh $D/out/video24.mp4 $D/mix.wav $D/out/standing.mp4 24 0   # 7. mux, −14 LUFS, no grain
