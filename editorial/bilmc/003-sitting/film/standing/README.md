# STANDING: source for the Article 003 film (16-bit RPG)

Built on the library `ai-videos-film-style` (style: 16-bit Pixel RPG). The code here is original; it uses the library's `core/` render tools and its px.js/font.js engine pieces.

Rebuild (from a clone of the library with this folder at `films/standing/`): `sh films/standing/build.sh`.
- Voice: put your recordings in `voices/NN.wav` (one per line id in `lines.json`, 24 kHz mono is fine; `22b` is the Malayalam sentence) and update `voices/dur.json` with each file's length in seconds. The draft uses a placeholder TTS voice and a silent placeholder for 22b.
- Footage: put clips in `footage/F1.mp4` … `F12.mp4` (see FOOTAGE-SHOTLIST.md); `tools/prep_footage.sh` converts them; missing clips show labelled stand-ins.
- The timeline (every scene length) is computed from the voice durations, so new recordings re-time the whole film automatically.
- Needs ffmpeg 7 or newer for the final mux (`FF7=/folder/with/ffmpeg sh build.sh`).
