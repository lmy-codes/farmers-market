const {chromium}=require('playwright');const path=require('path');
const R=path.resolve(__dirname,'../..');
(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.emulateMedia({colorScheme:'light',media:'print'});
await p.goto('file://'+path.join(__dirname,'handbook.html'),{waitUntil:'networkidle'});await p.waitForTimeout(600);
await p.pdf({path:path.join(R,'reports/03_Compliance_Handbook.pdf'),format:'Letter',printBackground:true,preferCSSPageSize:true,displayHeaderFooter:true,headerTemplate:'<div></div>',
footerTemplate:'<div style="font-family:Arial;font-size:7.5px;color:#56675B;width:100%;padding:0 0.75in;display:flex;justify-content:space-between"><span>Running a Certified Farmers’ Market in San Mateo County · Compliance Handbook</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>'});
await b.close();console.log('ok');})();
