const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();
 const p=await b.newPage({viewport:{width:794,height:1123},deviceScaleFactor:3});
 await p.goto('file://'+process.cwd()+'/kscste-proposal.html');await p.evaluate(()=>document.fonts.ready);
 console.log(await p.evaluate(()=>{return [...document.querySelectorAll('.page')].map(pg=>{const f=pg.querySelector('.foot').getBoundingClientRect().top;const k=[...pg.children].filter(e=>!e.classList.contains('bub')&&!e.classList.contains('foot'));return Math.round(f-Math.max(...k.map(x=>x.getBoundingClientRect().bottom)))})}));
 const ps=await p.$$('.page');for(let i=0;i<ps.length;i++)await ps[i].screenshot({path:`health-hack-kscste-proposal-p${i+1}.png`});
 await p.emulateMedia({media:'print'});await p.pdf({path:'health-hack-kscste-proposal.pdf',preferCSSPageSize:true,printBackground:true});await b.close()})();
