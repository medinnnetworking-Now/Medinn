const {chromium}=require('playwright');const path=require('path'),fs=require('fs');
(async()=>{const b=await chromium.launch();const out=path.join(__dirname,'variants');fs.mkdirSync(out,{recursive:true});const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+path.join(__dirname,'variants.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
const s=await p.$$('section.s');for(let i=0;i<s.length;i++) await s[i].screenshot({path:path.join(out,`v-${'ABC'[Math.floor(i/4)]}${i%4+1}.png`)});await b.close();})();
