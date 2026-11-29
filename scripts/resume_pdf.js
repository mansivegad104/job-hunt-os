const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage();const dir=process.argv[2];
for(const f of fs.readdirSync(dir).filter(f=>f.endsWith('.html'))){await p.goto('file://'+path.resolve(dir,f));
const out=path.resolve(dir,f.replace('.html','.pdf'));await p.pdf({path:out,format:'A4',printBackground:true});
const n=(fs.readFileSync(out).toString('latin1').match(/\/Type\s*\/Page[^s]/g)||[]).length;console.log(f,n,'pages')}
await b.close()})();
