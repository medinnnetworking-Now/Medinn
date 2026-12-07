#!/usr/bin/env python3
"""Original chip score for STANDING. One four-note motif (root, 3rd, 5th, 3rd) in different moods; the class scene drops to true silence at the tear."""
import json, numpy as np, sys, os
SR = 44100
D = os.path.dirname(os.path.abspath(__file__)) + '/..'
ev = json.load(open(D + '/events.json')); DUR = ev['dur'] + 1
E = ev['ev']
moods = [(e['t'], e['name']) for e in E if e['type'] == 'mood']
cut = {}
buf = np.zeros(int(DUR * SR) + SR * 4, dtype=np.float32)
rng = np.random.default_rng(7)

def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
def put(t, x, g=1.0):
    i = int(t * SR); n = min(len(x), len(buf) - i)
    if n > 0 and i >= 0: buf[i:i + n] += x[:n] * g
def pulse(f, d, duty=.25, vol=.3, a=.005, r=.06, vib=0):
    n = int(d * SR); t = np.arange(n) / SR; ph = (f * t + (vib * np.sin(2 * np.pi * 5.5 * t) / 40 if vib else 0)) % 1
    w = np.where(ph < duty, 1.0, -1.0); env = np.minimum(1, t / a) * np.minimum(1, np.maximum(0, (d - t)) / r)
    q = np.round(w * env * 7.5) / 7.5      # 4-bit-ish steps
    return (q * vol).astype(np.float32)
def tri(f, d, vol=.4, a=.01, r=.08):
    n = int(d * SR); t = np.arange(n) / SR; ph = (f * t) % 1; w = 4 * np.abs(ph - .5) - 1
    env = np.minimum(1, t / a) * np.minimum(1, np.maximum(0, (d - t)) / r)
    return (np.round(w * 7.5) / 7.5 * env * vol).astype(np.float32)
def noise(d, vol=.3, dec=18, hp=False):
    n = int(d * SR); t = np.arange(n) / SR; x = rng.uniform(-1, 1, n)
    if hp: x = np.diff(x, prepend=0)
    return (x * np.exp(-t * dec) * vol).astype(np.float32)
def kick(vol=.5):
    n = int(.18 * SR); t = np.arange(n) / SR; f = 130 * np.exp(-t * 22) + 45
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 16) * vol).astype(np.float32)

MIN = [0, 3, 7]; MAJ = [0, 4, 7]
PROG_MIN = [0, -4, 3, -2]; PROG_MAJ = [0, 7, 9, 5]
MOTIF = [0, 1, 2, 1]   # chord-tone indices

def section(t0, t1, root, minor, bpm, layers, gain=1.0, prog=None, octave=0, swing=0):
    beat = 60 / bpm; ch = MIN if minor else MAJ; pr = prog or (PROG_MIN if minor else PROG_MAJ)
    nb = int((t1 - t0) / beat) + 1
    for b in range(nb):
        t = t0 + b * beat
        if t >= t1: break
        bar = b // 4; r = root + pr[bar % len(pr)]; k = b % 4
        left = min(beat, t1 - t)
        if 'bass' in layers: put(t, tri(hz(r - 12 + (7 if k == 2 else 0)), left * .9, .5), gain)
        if 'pad' in layers and k == 0: [put(t, tri(hz(r + 12 + c), min(beat * 4, t1 - t), .12, .1, .4), gain) for c in ch]
        if 'lead' in layers:
            for h in range(2):
                idx = MOTIF[(b * 2 + h) % 4]
                if layers['lead'] == 'sparse' and (b % 2 or h): continue
                put(t + h * beat / 2, pulse(hz(r + 12 + octave + ch[idx % 3] + (12 if idx == 2 else 0)), beat / 2 * .8, .25, .22, vib=1), gain)
        if 'arp' in layers:
            for h in range(4): put(t + h * beat / 4, pulse(hz(r + 24 + ch[h % 3]), beat / 4 * .7, .125, .09), gain)
        if 'drums' in layers:
            if k in (0, 2): put(t, kick(.45), gain)
            put(t + beat / 2, noise(.05, .12, 60, True), gain)
            if k in (1, 3): put(t, noise(.12, .22, 30), gain)

ECHO = (0.21, 0.37)
def echo(x):
    y = x.copy()
    for k, d in enumerate(ECHO):
        n = int(d * SR); y[n:] += x[:-n] * (0.38 / (k + 1))
    return y

ends = [t for t, _ in moods[1:]] + [DUR]
SPEC = {
 'title':  dict(root=62, minor=False, bpm=92, layers={'lead': 1, 'bass': 1, 'pad': 1}, gain=.9),
 'road':   dict(root=64, minor=False, bpm=116, layers={'lead': 1, 'bass': 1, 'arp': 1}, gain=.75),
 'drone':  dict(root=57, minor=True, bpm=68, layers={'lead': 'sparse', 'bass': 1, 'pad': 1}, gain=.9),
 'tense':  dict(root=58, minor=True, bpm=84, layers={'lead': 'sparse', 'bass': 1, 'arp': 1}, gain=.85, prog=[0, 1, 0, -1]),
 'sad':    dict(root=57, minor=True, bpm=58, layers={'lead': 'sparse', 'pad': 1}, gain=.8, octave=-12),
 'class':  dict(root=55, minor=True, bpm=76, layers={'lead': 'sparse', 'bass': 1, 'pad': 1}, gain=.8, octave=-12),
 'boss':   dict(root=52, minor=True, bpm=148, layers={'lead': 1, 'bass': 1, 'arp': 1, 'drums': 1}, gain=1.0),
 'cave':   dict(root=50, minor=True, bpm=64, layers={'lead': 'sparse', 'bass': 1}, gain=.9, octave=12),
 'sparse': dict(root=55, minor=True, bpm=60, layers={'lead': 'sparse'}, gain=.9),
 'warm':   dict(root=60, minor=False, bpm=84, layers={'lead': 'sparse', 'pad': 1}, gain=.85),
 'full':   dict(root=62, minor=False, bpm=108, layers={'lead': 1, 'bass': 1, 'arp': 1, 'pad': 1, 'drums': 1}, gain=1.0),
 'march':  dict(root=60, minor=False, bpm=92, layers={'lead': 'sparse', 'bass': 1, 'arp': 1, 'drums': 1}, gain=.85),
 'save':   dict(root=62, minor=False, bpm=70, layers={'lead': 'sparse', 'pad': 1, 'bass': 1}, gain=.9, prog=[7, 7, 7, 0]),
}
collapse = min([e['t'] for e in E if e['type'] == 'collapse'] or [1e9])
fanfare = min([e['t'] for e in E if e['type'] == 'fanfare'] or [1e9])
for (t0, name), t1 in zip(moods, ends):
    sp = dict(SPEC[name])
    if name == 'class': t1 = min(t1, collapse - .05)               # true silence from the tear on
    if name == 'warm' and fanfare < t1:                            # the chair arrives: the band joins
        a = dict(sp); section(t0, fanfare, **a)
        b = dict(SPEC['full']); b['bpm'] = 96; b['gain'] = .95; section(fanfare, t1, **b); continue
    if t1 > t0: section(t0, t1, **sp)
# fade the very end, then a long echo tail
out = echo(buf)
fade = int(2.2 * SR); end = int((DUR - 1) * SR); out[end - fade:end] *= np.linspace(1, 0, fade); out[end:] = 0
# silence = true zero in the class scene (including echo tails)
if collapse < 1e8:
    nxt = min([t for t, _ in moods if t > collapse] or [DUR])
    out[int((collapse - .02) * SR):int(nxt * SR)] = 0
out = np.tanh(out * 1.2) * .8
import wave
w = wave.open(D + '/music/score.wav', 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.clip(out[:int(DUR * SR)], -1, 1) * 32767).astype('<i2').tobytes()); w.close(); print('score', DUR)
