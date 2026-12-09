const {chromium}=require('playwright');const path=require('path'),fs=require('fs');
(async()=>{const b=await chromium.launch();const out=path.join(__dirname,'final');fs.mkdirSync(out,{recursive:true});
const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+path.join(__dirname,'slides.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
const bad=await p.evaluate(()=>[...document.querySelectorAll('section.slide')].map((s,i)=>{const f=s.querySelector('.foot').getBoundingClientRect().top;let m=0;[...s.children].forEach(c=>{if(!c.classList.contains('foot')&&!c.classList.contains('run')&&!c.classList.contains('kind'))m=Math.max(m,c.getBoundingClientRect().bottom)});return m>f-14?i+1:0}).filter(Boolean));console.log('overflow:',bad);
const rects=await p.evaluate(()=>[...document.querySelectorAll('section.slide')].map((s,i)=>{const o=s.getBoundingClientRect();return [...s.querySelectorAll('.clip img')].map(im=>{const r=im.getBoundingClientRect();return {slide:i+1,src:im.getAttribute('src'),x:Math.round(r.left-o.left),y:Math.round(r.top-o.top),w:Math.round(r.width),h:Math.round(r.height)}})}).flat());
fs.writeFileSync(path.join(out,'rects.json'),JSON.stringify(rects,null,1));
const s=await p.$$('section.slide');for(let i=0;i<s.length;i++) await s[i].screenshot({path:path.join(out,`slide-${String(i+1).padStart(2,'0')}.png`)});await b.close();})();
