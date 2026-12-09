import json, subprocess, os
here = os.path.dirname(os.path.abspath(__file__))
R = json.load(open(f'{here}/final/rects.json'))
def rect(slide, name): return next(r for r in R if r['slide'] == slide and name in r['src'])
def fit(i, r): return f"[{i}:v]scale={r['w']}:{r['h']}:force_original_aspect_ratio=increase,crop={r['w']}:{r['h']}"
ENC = ['-c:v', 'libx264', '-crf', '20', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart']
def run(args): subprocess.run(['ffmpeg', '-v', 'error', '-y'] + args, check=True)
os.makedirs(f'{here}/final', exist_ok=True)

def single(slide, clip, dur):
    r = rect(slide, clip)
    run(['-loop', '1', '-t', str(dur), '-i', f'{here}/final/slide-{slide:02d}.png', '-i', f'{here}/clips/{clip}.mp4',
         '-filter_complex', f"{fit(1, r)}[c];[0:v][c]overlay={r['x']}:{r['y']}:shortest=1[v]",
         '-map', '[v]', '-map', '1:a?', '-t', str(dur)] + ENC + [f'{here}/final/slide-{slide:02d}.mp4'])

single(1, 'doctor-in-the-house', 6.133)
single(5, 'doctor-in-the-house-2', 8.0)
# slide 14: ER plays first (12 s), then the BBC clip (5.5 s); each box holds its frame while the other plays
a, b = rect(14, 'er-carter'), rect(14, 'this-is-going')
tot = 17.5
run(['-loop', '1', '-t', str(tot), '-i', f'{here}/final/slide-14.png', '-i', f'{here}/clips/er-carter-benton.mp4', '-i', f'{here}/clips/this-is-going-to-hurt.mp4',
     '-filter_complex',
     f"{fit(1, a)},tpad=stop_duration=5.5:stop_mode=clone[a];{fit(2, b)},tpad=start_duration=12:start_mode=clone[b];"
     f"[0:v][a]overlay={a['x']}:{a['y']}[t];[t][b]overlay={b['x']}:{b['y']}[v];"
     f"[1:a]apad=whole_dur={tot}[a1];[2:a]adelay=12000|12000,apad=whole_dur={tot}[a2];[a1][a2]amix=inputs=2:normalize=0[aout]",
     '-map', '[v]', '-map', '[aout]', '-t', str(tot)] + ENC + [f'{here}/final/slide-14.mp4'])
print('ok')
