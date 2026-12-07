// play.js — the playable journey: click to start, space = pause, ← → = jump a scene, M = music/voice. Uses voices/NN.wav + music/score.wav when present.
const hud = document.createElement('div');
hud.style.cssText = 'position:fixed;inset:0;display:flex;align-items:center;justify-content:center;background:#181425ee;color:#fee761;font:700 22px monospace;cursor:pointer;z-index:9;text-align:center';
hud.innerHTML = 'STANDING<br><span style="font-size:14px;color:#c0cbdc">click to start · space pause · ← → scenes<br>headphones recommended</span>';
document.body.appendChild(hud);
const mix = new Audio('./mix.mp3'); mix.preload = 'auto';
let t0 = 0, playing = false, off = 0;
const now = () => playing ? (performance.now() - t0) / 1000 + off : off;
function start() { hud.remove(); off = 0; t0 = performance.now(); playing = true; mix.currentTime = 0; mix.play().catch(() => {}); }
hud.onclick = start;
addEventListener('keydown', e => {
  if (e.code === 'Space') { if (playing) { off = now(); playing = false; mix.pause(); } else { t0 = performance.now(); playing = true; mix.currentTime = off; mix.play(); } }
  if (e.code === 'ArrowRight' || e.code === 'ArrowLeft') { off = Math.max(0, now() + (e.code === 'ArrowRight' ? 20 : -20)); t0 = performance.now(); mix.currentTime = off; }
});
(function loop() { window.render(Math.min(now(), window.DUR - .02)); requestAnimationFrame(loop); })();
