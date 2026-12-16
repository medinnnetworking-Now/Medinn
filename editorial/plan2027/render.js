const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();
 const p=await b.newPage({viewport:{width:794,height:1123},deviceScaleFactor:3});
 await p.goto('file://'+process.cwd()+'/plan-2027.html');await p.evaluate(()=>document.fonts.ready);
 console.log(JSON.stringify(await p.evaluate(()=>[...document.querySelectorAll('.page')].map(pg=>{
   const f=pg.querySelector('.foot').getBoundingClientRect();
   const kids=[...pg.children].filter(e=>!e.classList.contains('bub')&&!e.classList.contains('foot'));
   const last=Math.max(...kids.map(k=>k.getBoundingClientRect().bottom));
   return Math.round(f.top-last)}))));
 const pages=await p.$$('.page');
 for(let i=0;i<pages.length;i++) await pages[i].screenshot({path:`plan-2027-p${i+1}.png`});
 await p.emulateMedia({media:'print'});await p.pdf({path:'medinn-2027-plan.pdf',preferCSSPageSize:true,printBackground:true});
 await b.close()})();
