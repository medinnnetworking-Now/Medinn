const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();
 const p=await b.newPage({viewport:{width:1200,height:1400},deviceScaleFactor:2});
 await p.goto('file://'+process.cwd()+'/posters.html');await p.evaluate(()=>document.fonts.ready);
 console.log(JSON.stringify(await p.evaluate(()=>[...document.querySelectorAll('.poster')].map(pg=>{
   const r=pg.getBoundingClientRect();return [...pg.querySelectorAll('*')].filter(e=>e.getBoundingClientRect().bottom>r.bottom+1&&!e.classList.contains('bub')).length}))));
 for (const id of ['hero','flow']) await (await p.$('#'+id)).screenshot({path:`health-hack-poster-${id}.png`});
 await b.close()})();
