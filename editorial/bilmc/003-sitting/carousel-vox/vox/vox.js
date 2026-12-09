window.setT = function (ms) {
  document.getAnimations().forEach(a => { a.pause(); a.currentTime = ms; });
  document.querySelectorAll('[data-to]').forEach(el => {
    const d = +el.dataset.d * 1000, t = +el.dataset.t * 1000, to = +el.dataset.to;
    let k = Math.min(1, Math.max(0, (ms - d) / t)); k = 1 - Math.pow(1 - k, 3);
    el.textContent = (el.dataset.pre || '') + (to * k).toFixed(+el.dataset.dec || 0) + (el.dataset.suf || '');
  });
  document.querySelectorAll('[data-clock]').forEach(el => {
    const d = +el.dataset.d * 1000, t = +el.dataset.t * 1000, to = +el.dataset.clock;
    let k = Math.min(1, Math.max(0, (ms - d) / t)); k = 1 - Math.pow(1 - k, 2.2);
    const s = Math.round(to * k), h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), sec = s % 60;
    el.textContent = h + ':' + String(m).padStart(2, '0') + ':' + String(sec).padStart(2, '0');
  });
};
window.setT(0);
