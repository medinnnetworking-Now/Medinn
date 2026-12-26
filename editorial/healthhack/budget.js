const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();
 const p=await b.newPage({viewport:{width:794,height:1123},deviceScaleFactor:3});
 await p.goto('file://'+process.cwd()+'/budget.html');await p.evaluate(()=>document.fonts.ready);
 console.log(await p.evaluate(()=>{const pg=document.querySelector('.page');const f=pg.querySelector('.foot').getBoundingClientRect().top;const k=[...pg.children].filter(e=>!e.classList.contains('bub')&&!e.classList.contains('foot'));return Math.round(f-Math.max(...k.map(x=>x.getBoundingClientRect().bottom)))}));
 await (await p.$('.page')).screenshot({path:'health-hack-budget.png'});
 await p.emulateMedia({media:'print'});await p.pdf({path:'health-hack-budget.pdf',preferCSSPageSize:true,printBackground:true});await b.close()})();
