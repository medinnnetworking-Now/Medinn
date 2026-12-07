#!/usr/bin/env python3
"""Mix: score + chip foley (from events.json) + the narrator (voices/NN.wav); music ducks ~8 dB under voice."""
import json, wave, os, numpy as np
SR = 44100; D = os.path.dirname(os.path.abspath(__file__))
ev = json.load(open(D + '/events.json')); E = ev['ev']; DUR = ev['dur'] + .5
rng = np.random.default_rng(3)
buf = np.zeros(int(DUR * SR) + SR * 3, dtype=np.float32)
def read(path, rate_to=SR):
    w = wave.open(path); n = w.getnframes(); x = np.frombuffer(w.readframes(n), '<i2').astype(np.float32) / 32768; sr = w.getframerate(); w.close()
    if w.getnchannels() == 2: x = x.reshape(-1, 2).mean(1)
    if sr != rate_to: x = np.interp(np.arange(int(len(x) * rate_to / sr)) / (rate_to / sr), np.arange(len(x)), x)
    return x.astype(np.float32)
def put(b, t, x, g=1.0):
    i = int(t * SR); n = min(len(x), len(b) - i)
    if n > 0 and i >= 0: b[i:i + n] += x[:n] * g
def sq(f, d, vol=.2, duty=.5, dec=0):
    n = int(d * SR); t = np.arange(n) / SR; ph = (f * t) % 1; w = np.where(ph < duty, 1., -1.)
    env = np.minimum(1, t / .002) * np.exp(-t * dec) if dec else np.minimum(1, t / .002) * np.minimum(1, np.maximum(0, d - t) / .01)
    return (np.round(w * env * 7.5) / 7.5 * vol).astype(np.float32)
def sweep(f0, f1, d, vol=.2, duty=.5):
    n = int(d * SR); t = np.arange(n) / SR; f = f0 + (f1 - f0) * t / d; ph = np.cumsum(f) / SR % 1
    return (np.where(ph < duty, 1., -1.) * np.minimum(1, (d - t) / .02) * vol).astype(np.float32)
def nz(d, vol=.3, dec=20, hp=False):
    n = int(d * SR); t = np.arange(n) / SR; x = rng.uniform(-1, 1, n)
    if hp: x = np.diff(x, prepend=0)
    return (x * np.exp(-t * dec) * vol).astype(np.float32)
def crush(x, bits=5): q = 2 ** (bits - 1); return np.round(x * q) / q
def S(*xs):
    n = max(len(x) for x in xs); o = np.zeros(n, np.float32)
    for x in xs: o[:len(x)] += x
    return o
sfx = {}
foley = np.zeros_like(buf); voice = np.zeros_like(buf); vmask = np.zeros(len(buf), dtype=np.float32)
for e in E:
    t, ty = e['t'], e['type']; F = lambda x, g=1.0: put(foley, t, x, g)
    if ty == 'vo':
        p = D + f"/voices/{e['id']}.wav"
        if os.path.exists(p):
            x = read(p); put(voice, t, x, 1.0); i = int(t * SR); vmask[i:i + len(x)] = 1
    elif ty == 'blip': F(sq(760 + rng.integers(0, 4) * 40, .028, .05), 1)
    elif ty == 'blipC': F(sq(430 + rng.integers(0, 3) * 25, .03, .06, .25), 1)
    elif ty == 'step': F(crush(S(nz(.05, .25, 55), sq(95, .05, .18, .5, 40))), .55)
    elif ty == 'swirl': F(S(sweep(300, 2400, .9, .12), nz(.9, .06, 2)), 1)
    elif ty == 'mosaic': F(nz(.35, .16, 9, True), 1)
    elif ty == 'cursor': F(sq(1320, .045, .12), 1)
    elif ty == 'select': F(sq(990, .05, .12)); put(foley, t + .06, sq(1480, .09, .12))
    elif ty == 'deny': F(S(sq(140, .3, .2, .5), sq(147, .3, .2, .5)))
    elif ty == 'sirforce': F(sq(110, .16, .22, .25)); put(foley, t, sq(104, .16, .2, .25))
    elif ty == 'door': F(S(sweep(90, 160, .5, .13, .25), nz(.5, .06, 2.5)), 1)
    elif ty == 'alert': F(sq(880, .08, .18)); put(foley, t + .09, sq(1320, .14, .18))
    elif ty == 'ring': [put(foley, t + k * .12, sq(1568 if k % 2 else 1318, .1, .1, .5)) for k in range(8)]
    elif ty == 'hit': F(S(nz(.16, .5, 30), sq(70, .15, .35, .5, 18)))
    elif ty == 'laugh': F(S(sq(520 + rng.integers(0, 5) * 40, .05, .05, .25), nz(.06, .06, 40)), 1)
    elif ty == 'collapse': F(sweep(900, 180, .5, .16, .25), 1)
    elif ty == 'crit': F(S(nz(.3, .55, 12), sq(55, .4, .35, .5, 7), sweep(1200, 200, .25, .15)))
    elif ty == 'fanfare': [put(foley, t + k * .12, sq(f, .22, .17, .25)) for k, f in enumerate([523, 659, 784, 1047, 784, 1047])]
    elif ty == 'flood': F(sweep(220, 1760, 1.4, .12, .25), 1)
    elif ty == 'unlock': F(nz(.03, .4, 90)); put(foley, t + .06, sq(1047, .25, .15, .25, 8)); put(foley, t + .14, sq(1568, .35, .12, .25, 6))
    elif ty == 'sit': F(S(nz(.12, .3, 25), sq(70, .14, .2, .5, 18)))
    elif ty == 'savedone': [put(foley, t + k * .13, sq(f, .3, .15, .25, 6)) for k, f in enumerate([784, 988, 1175, 1568])]
    elif ty == 'swell': F(sweep(200, 600, 2.2, .06, .25))
    elif ty == 'flashin': F(nz(.3, .2, 10, True))
# music ducking: ~8 dB under voice, fast attack, slow release
score = np.zeros_like(buf); s = read(D + '/music/score.wav'); score[:len(s)] = s[:len(score)]
k = int(.05 * SR); env = np.convolve(vmask, np.ones(k) / k, 'same'); rel = np.zeros_like(env); a = 0
for i in range(len(env)):  # one-pole release
    a = env[i] if env[i] > a else a * .99992; rel[i] = a
duck = 1 - .6 * rel
mix = score * duck * .8 + foley * .9 + voice * 1.1
# gentle compressor/limiter
mix = np.tanh(mix * 1.1) * .9
n = int(DUR * SR); w = wave.open(D + '/mix.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
st = np.stack([mix[:n], mix[:n]], 1); w.writeframes((np.clip(st, -1, 1) * 32767).astype('<i2').tobytes()); w.close(); print('mix', DUR)
