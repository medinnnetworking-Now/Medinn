#!/bin/sh
# Turns your clips (footage/F1.mp4 … F12.mp4, any size) into 320x180 grey frames at 6 fps (max 20 s each) + footage/manifest.json.
# The page then converts them live to the cartridge palette. Clips that are missing stay as labelled stand-ins.
cd "$(dirname "$0")/../footage" || exit 1
FF=${FFMPEG:-ffmpeg}
printf '{' > manifest.json; first=1
for f in F[0-9]*.mp4 F[0-9]*.mov F[0-9]*.MOV F[0-9]*.MP4; do
  [ -f "$f" ] || continue
  id=${f%.*}; rm -rf "$id"; mkdir "$id"
  $FF -v error -y -t 20 -i "$f" -vf "fps=6,scale=320:180:force_original_aspect_ratio=increase,crop=320:180,format=gray" "$id/%04d.png" || continue
  n=$(ls "$id" | wc -l); [ "$first" = 1 ] || printf ',' >> manifest.json; first=0
  printf '"%s":{"frames":%s}' "$id" "$n" >> manifest.json; echo "$id: $n frames"
done
printf '}' >> manifest.json
