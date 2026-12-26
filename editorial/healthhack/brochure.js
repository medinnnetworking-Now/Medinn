const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();
 const p=await b.newPage({viewport:{width:794,height:1123},deviceScaleFactor:3});
 await p.goto('file://'+process.cwd()+'/planning-brochure.html');await p.evaluate(()=>document.fonts.ready);
 console.log(JSON.stringify(await p.evaluate(()=>[...document.querySelectorAll('.page')].map(pg=>{
   const f=pg.querySelector('.foot').getBoundingClientRect().top;
   const kids=[...pg.children].filter(e=>!e.classList.contains('bub')&&!e.classList.contains('foot'));
   return Math.round(f-Math.max(...kids.map(k=>k.getBoundingClientRect().bottom)))}))));
 const pages=await p.$$('.page');
 for(let i=0;i<pages.length;i++) await pages[i].screenshot({path:`health-hack-planning-brochure-p${i+1}.png`});
 await p.emulateMedia({media:'print'});await p.pdf({path:'health-hack-planning-brochure.pdf',preferCSSPageSize:true,printBackground:true});
 await b.close()})();
