// usage: node vox-render.js preview            -> final-state PNG of every slide into OUT/preview
//        node vox-render.js frames 1 5 14      -> numbered frames for those slides into OUT/frames/NN
const {chromium}=require('playwright');const path=require('path'),fs=require('fs');
const OUT=process.env.VOX_OUT;const FPS=24;
const meta=JSON.parse(fs.readFileSync(path.join(__dirname,'meta.json')));
(async()=>{const mode=process.argv[2];const want=process.argv.slice(3).map(Number);
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const m of meta){ if(want.length&&!want.includes(m.n))continue;
  const nn=String(m.n).padStart(2,'0');
  await p.goto('file://'+path.join(__dirname,`s${nn}.html`));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
  const clip=m.theme==='clip';
  if(mode==='preview'){fs.mkdirSync(path.join(OUT,'preview'),{recursive:true});
    for(const [tag,t] of [['mid',m.dur*.45],['end',m.dur-.05]]){await p.evaluate(t=>setT(t*1000),t);await p.screenshot({path:path.join(OUT,'preview',`${nn}-${tag}.png`),omitBackground:clip});}
    const over=await p.evaluate(()=>{const bot=document.querySelector('.bot').getBoundingClientRect().top;let o=[];document.querySelectorAll('.in > *, .in > svg').forEach(e=>{const r=e.getBoundingClientRect();if(r.bottom>bot-4&&!e.classList.contains('src')&&getComputedStyle(e).position!=='absolute')o.push(e.className)});return o});
    if(over.length)console.log('overflow?',nn,over);
  } else {
    const dir=path.join(OUT,'frames',nn);fs.mkdirSync(dir,{recursive:true});
    const n=Math.ceil(m.dur*FPS);
    for(let f=0;f<n;f++){await p.evaluate(t=>setT(t),f*1000/FPS);
      await p.screenshot({path:path.join(dir,String(f).padStart(4,'0')+(clip?'.png':'.jpg')),omitBackground:clip,...(clip?{}:{type:'jpeg',quality:92})});}
    console.log('slide',nn,n,'frames');
  }}
await b.close();})();
