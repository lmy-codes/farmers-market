const {chromium}=require('playwright');const path=require('path');
const R=path.resolve(__dirname,'..');
const foot=t=>`<div style="font-family:Arial;font-size:7.5px;color:#5A6B5F;width:100%;padding:0 0.6in;display:flex;justify-content:space-between"><span>${t}</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>`;
(async()=>{const b=await chromium.launch();
for(const [src,out,t] of [['build/report.html','reports/01_Market_Analysis_Report.pdf','Peninsula Sunday Market Study · Market Analysis Report'],['build/directory.html','reports/02_Site_and_Contact_Directory.pdf','Peninsula Sunday Market Study · Site and Contact Directory']]){
 const p=await b.newPage();await p.emulateMedia({colorScheme:'light',media:'print'});
 await p.goto('file://'+path.join(R,src),{waitUntil:'networkidle'});await p.waitForTimeout(500);
 await p.pdf({path:path.join(R,out),format:'Letter',printBackground:true,preferCSSPageSize:true,displayHeaderFooter:true,headerTemplate:'<div></div>',footerTemplate:foot(t)});
 console.log(out);}
await b.close();})();
