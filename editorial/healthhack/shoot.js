const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();
for (const [src,pdf,png] of [['simple-flow.html','health-hack-simple-flow.pdf','health-hack-simple-flow'],['concept-note.html','health-hack-concept-note.pdf','health-hack-concept-note']]){
 const p=await b.newPage({viewport:{width:794,height:1123},deviceScaleFactor:3});
 await p.goto('file://'+process.cwd()+'/'+src);await p.evaluate(()=>document.fonts.ready);
 const pages=await p.$$('.page');
 for(let i=0;i<pages.length;i++) await pages[i].screenshot({path:`${png}${pages.length>1?'-p'+(i+1):''}.png`});
 await p.emulateMedia({media:'print'});await p.pdf({path:pdf,preferCSSPageSize:true,printBackground:true});await p.close();}
await b.close()})();
