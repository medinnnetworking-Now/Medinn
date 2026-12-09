import json, os, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ['VOX_OUT']
meta = json.load(open(f'{here}/meta.json'))
post = os.path.join(here, '..', 'post-vox'); os.makedirs(post, exist_ok=True)
CLIPS = {1: 'doctor-in-the-house', 14: 'er-carter-benton', 15: 'this-is-going-to-hurt'}
ENC = ['-c:v', 'libx264', '-crf', '19', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', '24', '-movflags', '+faststart']
def ff(args): subprocess.run(['ffmpeg', '-v', 'error', '-y'] + args, check=True)
only = [int(x) for x in sys.argv[1:]]
for m in meta:
    n = m['n']
    if only and n not in only: continue
    nn = f'{n:02d}'; dst = f'{post}/slide-{nn}.mp4'
    if m['theme'] == 'clip':
        clip = f'{here}/../clips/{CLIPS[n]}.mp4'
        fc = ("[0:v]split[a][b];[a]scale=1080:1350:force_original_aspect_ratio=increase,crop=1080:1350,boxblur=45:8,eq=brightness=-0.3:saturation=1.15[bg];"
              "[b]scale=1080:-2,tpad=stop_mode=clone:stop_duration=6[fg];[bg][fg]overlay=0:(H-h)/2+20[base];[base][1:v]overlay=0:0:shortest=1,format=yuv420p[v];"
              "[0:a]apad[aud]")
        trim = {15: ['-t', '5.1']}.get(n, [])
        ff(trim + ['-i', clip, '-framerate', '24', '-i', f'{OUT}/frames/{nn}/%04d.png', '-filter_complex', fc, '-map', '[v]', '-map', '[aud]', '-t', str(m['dur'])] + ENC + ['-c:a', 'aac', '-b:a', '128k', dst])
    else:
        ff(['-framerate', '24', '-i', f'{OUT}/frames/{nn}/%04d.jpg', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-shortest'] + ENC + ['-c:a', 'aac', '-b:a', '64k', dst])
    # last frame as a still
    last = sorted(os.listdir(f'{OUT}/frames/{nn}'))[-1]
    print('encoded', nn)
