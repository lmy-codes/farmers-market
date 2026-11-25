// Usage: node build/handbook/render_handbook.js [handbook|brief]
const {chromium}=require('playwright');const path=require('path');
const R=path.resolve(__dirname,'../..');
const which=process.argv[2]||'handbook';
const cfg={handbook:['handbook.html','reports/03_Compliance_Handbook.pdf','Running a Certified Farmers’ Market in San Mateo County · Compliance Handbook'],
           brief:['brief_built.html','reports/04_Funding_and_Church_Lots_Brief.pdf','Funding the Launch and Church Lots · Research Brief']}[which];
(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.emulateMedia({colorScheme:'light',media:'print'});
await p.goto('file://'+path.join(__dirname,cfg[0]),{waitUntil:'networkidle'});await p.waitForTimeout(600);
await p.pdf({path:path.join(R,cfg[1]),format:'Letter',printBackground:true,preferCSSPageSize:true,displayHeaderFooter:true,headerTemplate:'<div></div>',
footerTemplate:`<div style="font-family:Arial;font-size:7.5px;color:#56675B;width:100%;padding:0 0.75in;display:flex;justify-content:space-between"><span>${cfg[2]}</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>`});
await b.close();console.log(cfg[1]);})();
