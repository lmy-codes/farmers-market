// Builds decks/Farmer_Partner_Pitch.pptx and decks/Landlord_Pitch.pptx
const pptxgen = require('pptxgenjs');
const path = require('path');
const React = require('react'); const RDS = require('react-dom/server'); const sharp = require('sharp');
const fa = require('react-icons/fa');
const { applyTheme } = require('./apply_theme.js');
const R = path.resolve(__dirname, '..');
const THEME = { name: 'Sunday Market', headFontFace: 'Arial', bodyFontFace: 'Calibri',
  colors: { dk1:'18241C', lt1:'FFFFFF', dk2:'1F4A29', lt2:'EEF3EC', accent1:'2E6B3B', accent2:'C98A0E', accent3:'B5432F', accent4:'5A6B5F', accent5:'97BC62', accent6:'2F5E86', hlink:'2E6B3B', folHlink:'5A6B5F' } };
const HEX = THEME.colors;

async function icon(name, color='FFFFFF') {
  const svg = RDS.renderToStaticMarkup(React.createElement(fa[name], { color: '#'+color, size: 256 }));
  const buf = await sharp(Buffer.from(svg)).resize(256,256).png().toBuffer();
  return 'image/png;base64,' + buf.toString('base64');
}

function setup(title) {
  const pres = new pptxgen(); pres.layout = 'LAYOUT_WIDE'; pres.title = title; pres.author = 'Peninsula Sunday Market team';
  pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
  const C = pres.SchemeColor;
  pres.defineSlideMaster({ title: 'DARK', background: { color: C.text2 },
    objects: [{ placeholder: { options: { name:'title', type:'title', x:0.8, y:2.1, w:11.7, h:1.9, fontSize:48, bold:true, align:'left', color:C.background1, valign:'bottom', margin:0 }, text:'' } },
              { placeholder: { options: { name:'body', type:'body', x:0.8, y:4.2, w:11.0, h:1.2, fontSize:20, color:C.background2, valign:'top', margin:0 }, text:'' } }] });
  pres.defineSlideMaster({ title: 'CONTENT', background: { color: C.background1 },
    objects: [{ placeholder: { options: { name:'title', type:'title', x:0.6, y:0.45, w:12.1, h:0.8, fontSize:30, bold:true, align:'left', color:C.text1, valign:'top', margin:0 }, text:'' } },
              { text: { text: 'Peninsula Sunday Market · Nov 2026', options: { x:0.6, y:7.0, w:6, h:0.3, fontSize:10, color:C.accent4, margin:0 } } }],
    slideNumber: { x:12.2, y:7.0, w:0.5, h:0.3, fontSize:10, color: C.accent4, align:'right' } });
  return { pres, C };
}
const tb = (o) => Object.assign({ isTextBox: true, margin: 0, valign: 'top' }, o);

// ---------- Farmer deck ----------
async function farmerDeck() {
  const { pres, C } = setup('A Sunday market for San Mateo');
  let s;
  pres.addSection({ title: 'Opening' });
  s = pres.addSlide({ masterName: 'DARK', sectionTitle: 'Opening' });
  s.addText('A Sunday market for San Mateo', { placeholder: 'title' });
  s.addText('Partnership proposal: you bring the certificate and the farmers, we bring the site, the permits, the crew and the customers', { placeholder: 'body' });
  s.addNotes('Open with the gap, then show we did the work: 61 researched sites. End with a concrete ask.');

  s = pres.addSlide({ masterName: 'CONTENT', sectionTitle: 'Opening' });
  s.addText('San Mateo has 103,000 people and no Sunday market', { placeholder: 'title' });
  const stats = [['103,006','City of San Mateo population (2024 Census estimate)'],['$152,669','Median household income, City of San Mateo'],['0','Sunday markets inside city limits today']];
  stats.forEach((t,i)=>{ const x=0.6+i*4.1;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE,{ x, y:1.7, w:3.8, h:2.6, fill:{color:C.background2}, line:{color:C.background2}, rectRadius:0.08, objectName:'stat'+i });
    s.addText(t[0], tb({ x:x+0.3, y:2.0, w:3.2, h:1.1, fontSize:48, bold:true, color: i===2?C.accent3:C.accent1, fontFace:'Arial' }));
    s.addText(t[1], tb({ x:x+0.3, y:3.2, w:3.2, h:0.9, fontSize:15, color:C.text1 })); });
  s.addText([{text:'Downtown tried a Sunday market in July 2025. ',options:{bold:true}},{text:'It moved to Thursdays by spring 2026, and the lot is being redeveloped. Bay Meadows ran a Sunday market in 2018–19 that also ended. Before we commit, we ask those operators why.'}],
    tb({ x:0.6, y:4.75, w:12.1, h:1.0, fontSize:16, color:C.text1 }));
  s.addText('Sources: US Census QuickFacts; DSMA newsletters May & June 2026; baymeadows.com 2019', tb({ x:0.6, y:6.4, w:12, h:0.3, fontSize:10, color:C.accent4 }));

  pres.addSection({ title: 'Market' });
  s = pres.addSlide({ masterName: 'CONTENT', sectionTitle: 'Market' });
  s.addText('Four Sunday markets surround San Mateo, all downtown', { placeholder: 'title' });
  const stops=[['Daly City','n'],['South SF','g'],['San Bruno','g'],['Millbrae','g'],['Burlingame','s'],['San Mateo','m'],['Foster City','g'],['Belmont','s'],['Redwood Shores','g'],['San Carlos','s'],['Redwood City','g'],['Menlo Park','s'],['Palo Alto','s'],['Mtn View','s'],['Cupertino','s']];
  s.addShape(pres.shapes.LINE,{ x:0.9, y:2.55, w:11.5, h:0, line:{ color:C.accent4, width:2 }, objectName:'corridor' });
  stops.forEach((st,i)=>{ const x=0.9+i*(11.5/14); const col = st[1]==='s'?C.accent1: st[1]==='g'?C.accent2: C.background1;
    s.addShape(pres.shapes.OVAL,{ x:x-0.17, y:2.38, w:0.34, h:0.34, fill:{color:col}, line:{ color: st[1]==='m'?C.accent3: st[1]==='n'?C.accent4:col, width:2.5 }, objectName:'stop'+i });
    s.addText(st[0], tb({ x:x-0.45, y:i%2?2.95:1.65, w:0.9, h:0.55, fontSize:11, align:'center', color:C.text1, valign: i%2?'top':'bottom' })); });
  [['Sunday market running',C.accent1,C.accent1],['No Sunday market: the opening',C.accent2,C.accent2],['Tried Sunday, moved to Thursday',C.background1,C.accent3]].forEach((l,i)=>{
    s.addShape(pres.shapes.OVAL,{ x:0.9+i*3.6, y:3.85, w:0.22, h:0.22, fill:{color:l[1]}, line:{color:l[2],width:2}, objectName:'legend'+i });
    s.addText(l[0], tb({ x:1.2+i*3.6, y:3.8, w:3.2, h:0.35, fontSize:13, color:C.text1, valign:'middle' })); });
  s.addText([{text:'North to south. ',options:{bold:true}},{text:'Burlingame (Chamber), Belmont (PCFMA, in a Caltrain lot), San Carlos (Urban Village) and Menlo Park (Lions Club) all run downtown with street or garage parking. The gaps are east and south San Mateo, Foster City, Redwood City and Redwood Shores, and the north county.'}],
    tb({ x:0.9, y:4.6, w:11.5, h:1.2, fontSize:16, color:C.text1 }));
  s.addText('Source: San Mateo County certified farmers’ market list (smcgov.org/agwm); operator websites', tb({ x:0.6, y:6.4, w:12, h:0.3, fontSize:10, color:C.accent4 }));

  s = pres.addSlide({ masterName: 'CONTENT', sectionTitle: 'Market' });
  s.addText('Two tracks: the San Mateo gap or the north county', { placeholder: 'title' });
  [[ 'Track A · San Mateo gap', 'East & south San Mateo, Foster City', ['Wealthiest, densest customers','Big lots and free parking, which downtown markets can’t match','Lead site: SM County Event Center (3,687 spaces)'], 'Competes for the same farmers as Belmont, Burlingame and San Carlos'],
   [ 'Track B · North county', 'South SF, San Bruno, Millbrae', ['No Sunday market at all today','Nearest is Burlingame, 5–6 miles away','Lead sites: Skyline College, Orange Memorial Park'], 'Smaller market; Skyline is a hilltop site; Tanforan is short-term only']].forEach((t,i)=>{
    const x=0.6+i*6.2;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE,{ x, y:1.6, w:5.9, h:4.6, fill:{color:C.background2}, line:{color:C.background2}, rectRadius:0.08, objectName:'track'+i });
    s.addText(t[0].toUpperCase(), tb({ x:x+0.35, y:1.85, w:5.2, h:0.35, fontSize:12, bold:true, color:C.accent2, charSpacing:1 }));
    s.addText(t[1], tb({ x:x+0.35, y:2.25, w:5.3, h:0.5, fontSize:19, bold:true, color:C.text1, fontFace:'Arial' }));
    s.addText(t[2].map((b,j)=>({ text:b, options:{ bullet:true, breakLine: j<t[2].length-1 } })), tb({ x:x+0.35, y:2.95, w:5.2, h:1.9, fontSize:16, color:C.text1, paraSpaceAfter:6 }));
    s.addText([{text:'Risk: ',options:{bold:true,color:C.accent3}},{text:t[3]}], tb({ x:x+0.35, y:5.05, w:5.2, h:0.9, fontSize:14, color:C.text1 })); });
  s.addText('We recommend leading with the Event Center and keeping Skyline College or South SF ready as a second market.', tb({ x:0.6, y:6.45, w:12.1, h:0.4, fontSize:14, italic:true, color:C.accent1 }));

  s = pres.addSlide({ masterName: 'CONTENT', sectionTitle: 'Market' });
  s.addText('61 sites researched, with who controls each one', { placeholder: 'title' });
  const rows=[['Site','City','Why it’s strong','Who to call'],
   ['SM County Event Center','San Mateo','3,687 spaces; venue lists farmers markets as a use','Sharon Lee, (650) 574-3247'],
   ['Hillsdale Caltrain lots','San Mateo','Caltrain lists farmers markets as a lease use','leasing@caltrain.com'],
   ['Bay Meadows','San Mateo','Hosted a Sunday market 2018–19','offices@baymeadows.com'],
   ['Bridgepointe Shopping Center','San Mateo','Large center; manager email published','Tommy Ballas, Sterling Org.'],
   ['Leo J. Ryan Park','Foster City','City land; no Sunday market in Foster City','Derek Schweigart, 650-286-3390'],
   ['Skyline College','San Bruno','Uncontested; lots for rent (~500 spaces)','Allison McMahon, (650) 574-6184'],
   ['Pacific Shores Center','Redwood City','~4,000 spaces, empty Sundays','CBRE leasing team'],
   ['Redwood City Caltrain','Redwood City','557 spaces; no Sunday market in RWC','leasing@caltrain.com']];
  s.addTable(rows.map((r,i)=>r.map(c=>({ text:c, options:{ bold:i===0, color: i===0?C.background1:C.text1, fill:{ color: i===0?C.accent1:(i%2?C.background1:C.background2) } } }))),
    { x:0.6, y:1.55, w:12.1, colW:[3.1,1.8,4.3,2.9], fontSize:13, rowH:0.5, border:{ type:'solid', pt:0.5, color:'D9E1D6' }, valign:'middle', margin:[0.04,0.1,0.04,0.1] });
  s.addText('Full directory, 61 sites with owners, managers, phones, emails and sources: reports/02_Site_and_Contact_Directory.pdf', tb({ x:0.6, y:6.45, w:12.1, h:0.35, fontSize:12, color:C.accent4 }));

  pres.addSection({ title: 'Partnership' });
  s = pres.addSlide({ masterName: 'CONTENT', sectionTitle: 'Partnership' });
  s.addText('You sell. We run the market.', { placeholder: 'title' });
  const items=[['FaMapMarkedAlt','Site & landlord deal','Find the lot, negotiate rent, Sunday access and blackout dates, and get the owner letter the county requires'],
   ['FaFileSignature','Every permit but yours','City event or temporary-use permit, Environmental Health market permit, site map, insurance certificates'],
   ['FaCampground','Market-day crew','Setup, stall layout, parking, toilets within 200 ft, trash, check-in and fee collection'],
   ['FaUsers','Customers','Local marketing to 100k+ residents, office campuses and neighborhoods, plus an email list we build'],
   ['FaStore','Vendor recruiting','Fill prepared-food and bakery stalls ($65–$130/day) and help recruit farms'],
   ['FaClipboardCheck','Compliance admin','Quarterly CDFA reports and the $2/vendor/day state fee, prepared for your signature']];
  for (let i=0;i<items.length;i++){ const col=i%2, row=Math.floor(i/2); const x=0.6+col*6.2, y=1.6+row*1.6;
    s.addShape(pres.shapes.OVAL,{ x, y, w:0.8, h:0.8, fill:{color:C.accent1}, line:{color:C.accent1}, objectName:'ic'+i });
    s.addImage({ data: await icon(items[i][0]), x:x+0.2, y:y+0.2, w:0.4, h:0.4 });
    s.addText(items[i][1], tb({ x:x+1.0, y:y-0.02, w:4.9, h:0.4, fontSize:18, bold:true, color:C.text1, fontFace:'Arial' }));
    s.addText(items[i][2], tb({ x:x+1.0, y:y+0.4, w:4.9, h:0.9, fontSize:14, color:C.text1 })); }
  s.addText([{text:'You bring: ',options:{bold:true}},{text:'your Certified Producer Certificate (which lets you be the legal operator), the market rules, and your farmer relationships and expertise.'}], tb({ x:0.6, y:6.35, w:12.1, h:0.5, fontSize:14, color:C.accent1 }));

  s = pres.addSlide({ masterName: 'CONTENT', sectionTitle: 'Partnership' });
  s.addText('Why your certificate is the backbone of the deal', { placeholder: 'title' });
  s.addShape(pres.shapes.ROUNDED_RECTANGLE,{ x:0.6, y:1.6, w:12.1, h:1.4, fill:{color:C.text2}, line:{color:C.text2}, rectRadius:0.08, objectName:'law' });
  s.addText([{text:'“A certified farmers’ market may only be operated by one or more certified producers, by a nonprofit organization, or by a local government agency.”',options:{italic:true}},{text:'   3 CCR § 1392.2(a)',options:{bold:true}}],
    tb({ x:0.95, y:1.8, w:11.4, h:1.0, fontSize:18, color:C.background1, valign:'middle' }));
  [['A','You are the operator of record','Our company manages the market under contract (the regulations allow a “market manager” empowered by the operator). We’re paid a management fee or a share of stall revenue.','Recommended'],
   ['B','We form a nonprofit','The nonprofit holds the certificate and you partner on vendors and expertise. Slower to set up.',''],
   ['C','Sublease to an existing operator','We find the site and collect rent only. Least upside for both of us.','']].forEach((o,i)=>{ const x=0.6+i*4.1;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE,{ x, y:3.3, w:3.8, h:2.9, fill:{color: i===0?C.background2:C.background1}, line:{color:'D9E1D6',width:1}, rectRadius:0.08, objectName:'opt'+i });
    s.addText('Option '+o[0]+(o[3]?' · '+o[3]:''), tb({ x:x+0.3, y:3.5, w:3.2, h:0.35, fontSize:12, bold:true, color: i===0?C.accent2:C.accent4 }));
    s.addText(o[1], tb({ x:x+0.3, y:3.9, w:3.2, h:0.75, fontSize:18, bold:true, color:C.text1, fontFace:'Arial' }));
    s.addText(o[2], tb({ x:x+0.3, y:4.7, w:3.2, h:1.45, fontSize:13, color:C.text1 })); });
  s.addText('A lawyer and the County Agricultural Commissioner, (650) 363-4700, need to confirm how fees are split under Option A.', tb({ x:0.6, y:6.45, w:12.1, h:0.35, fontSize:12, color:C.accent4 }));

  pres.addSection({ title: 'Economics' });
  s = pres.addSlide({ masterName: 'CONTENT', sectionTitle: 'Economics' });
  s.addText('40 stalls ≈ $110,000 a year in stall fees', { placeholder: 'title' });
  s.addChart(pres.charts.BAR, [{ name:'Annual stall fees', labels:['25 stalls','40 stalls','60 stalls'], values:[68750,110000,165000] }],
    { x:0.6, y:1.5, w:7.2, h:4.8, barDir:'col', chartColors:[HEX.accent1], showValue:true, dataLabelPosition:'outEnd', dataLabelFormatCode:'$#,##0', dataLabelColor:HEX.dk1, dataLabelFontSize:14, dataLabelFontFace:'+mn-lt',
      showLegend:false, showTitle:true, title:'Gross stall fees per year (50 Sundays at ~$55/stall)', titleFontSize:14, titleColor:HEX.dk1, titleFontFace:'+mn-lt',
      valAxisHidden:true, valGridLine:{ style:'none' }, catGridLine:{ style:'none' }, catAxisLabelColor:HEX.accent4, catAxisLabelFontSize:14, catAxisLabelFontFace:'+mn-lt', barGapWidthPct:60 });
  s.addText('What comes out before profit', tb({ x:8.3, y:1.6, w:4.4, h:0.4, fontSize:18, bold:true, color:C.text1, fontFace:'Arial' }));
  s.addText([['Site rent','Caltrain minimum $500/month'],['Toilets, trash, cleaning','De Anza: ~$1,100/week with police'],['Insurance','$1–2M liability naming the landlord or city'],['Permits','Env. Health ~$1–1.7k/yr (older schedule); city $250–$2,600'],['Staff','Our Sunday crew']].map((r,i,a)=>({ text:r[0]+': '+r[1], options:{ bullet:true, breakLine:i<a.length-1 } })),
    tb({ x:8.3, y:2.1, w:4.4, h:3.0, fontSize:14, color:C.text1, paraSpaceAfter:8 }));
  s.addText('Our own arithmetic from published farmer rates: PCFMA $44–$60 in summer, Urban Village $55, AIM $60–$65 per 10×10 stall. Prepared-food stalls pay more.', tb({ x:8.3, y:5.3, w:4.4, h:1.0, fontSize:11, color:C.accent4 }));

  s = pres.addSlide({ masterName: 'CONTENT', sectionTitle: 'Economics' });
  s.addText('Your likely questions, answered', { placeholder: 'title' });
  [['“Belmont and Burlingame are right there.”','We lead with sites 3+ miles away that have big lots and free parking, which downtown markets can’t offer. Track B has no competition at all.'],
   ['“The downtown San Mateo Sunday market didn’t last.”','It was a small downtown lot about to be redeveloped. We’ll hear from its operator why it moved before we sign anything.'],
   ['“My certificate is on the line.”','We carry the insurance landlords require, run the county checklist on site every Sunday, and prepare every report for you to sign.'],
   ['“Where do the farmers come from?”','Your network first, then farms already selling at Sunday markets (several sell at two on the same day) and vendors displaced from Cupertino in 2024.']].forEach((q,i)=>{ const col=i%2,row=Math.floor(i/2); const x=0.6+col*6.2,y=1.6+row*2.4;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE,{ x, y, w:5.9, h:2.15, fill:{color:C.background2}, line:{color:C.background2}, rectRadius:0.08, objectName:'q'+i });
    s.addText(q[0], tb({ x:x+0.3, y:y+0.25, w:5.3, h:0.6, fontSize:17, bold:true, color:C.accent1, fontFace:'Arial' }));
    s.addText(q[1], tb({ x:x+0.3, y:y+0.9, w:5.3, h:1.1, fontSize:14, color:C.text1 })); });

  pres.addSection({ title: 'Next steps' });
  s = pres.addSlide({ masterName: 'CONTENT', sectionTitle: 'Next steps' });
  s.addText('From handshake to opening day', { placeholder: 'title' });
  const steps=[['Week 1','Call the downtown and Bay Meadows operators to learn why their markets ended; confirm the structure with the Agricultural Commissioner'],['Week 1–2','You confirm how many farms are free on Sundays, which sets the market size'],['Week 2–3','We contact the 13 priority sites, starting with the Event Center and Caltrain'],['Week 3–4','Walk the top two sites together; a lawyer reviews the agreement'],['Week 4','File the city permit (90 days’ notice in San Mateo)'],['Spring 2027','Opening Sunday']];
  steps.forEach((st,i)=>{ const x=0.6+i*2.04;
    s.addShape(pres.shapes.OVAL,{ x:x+0.62, y:1.75, w:0.6, h:0.6, fill:{color: i===5?C.accent2:C.accent1}, line:{color: i===5?C.accent2:C.accent1}, objectName:'step'+i });
    s.addText(String(i+1), tb({ x:x+0.62, y:1.75, w:0.6, h:0.6, fontSize:18, bold:true, color:C.background1, align:'center', valign:'middle' }));
    if(i<5) s.addShape(pres.shapes.LINE,{ x:x+1.3, y:2.05, w:1.28, h:0, line:{color:'D9E1D6',width:2}, objectName:'link'+i });
    s.addText(st[0], tb({ x, y:2.6, w:1.85, h:0.4, fontSize:15, bold:true, color:C.text1, align:'center', fontFace:'Arial' }));
    s.addText(st[1], tb({ x, y:3.05, w:1.85, h:2.6, fontSize:13, color:C.text1, align:'center' })); });

  s = pres.addSlide({ masterName: 'DARK', sectionTitle: 'Next steps' });
  s.addText('The ask: pick two sites together this month', { placeholder: 'title' });
  s.addText('We file permits right after, so we can open in spring 2027.', { placeholder: 'body' });

  const out = path.join(R,'decks/01_Farmer_Partner_Pitch.pptx');
  await pres.writeFile({ fileName: out }); await applyTheme(out, THEME); return out;
}

// ---------- Landlord deck ----------
async function landlordDeck() {
  const { pres, C } = setup('Sunday farmers’ market proposal');
  let s;
  pres.addSection({ title: 'Proposal' });
  s = pres.addSlide({ masterName: 'DARK', sectionTitle: 'Proposal' });
  s.addText('A Sunday farmers’ market at [Property name]', { placeholder: 'title' });
  s.addText('A proposal to put your lot to use on Sunday mornings', { placeholder: 'body' });
  s.addNotes('Replace [Property name] before sending. Fill in rent terms on the last slide.');

  s = pres.addSlide({ masterName: 'CONTENT', sectionTitle: 'Proposal' });
  s.addText('Sundays only, and the lot is clear by mid-afternoon', { placeholder: 'title' });
  const tl=[['7:00 am','Vendors arrive and set up 10×10 tents'],['9:00 am','Market opens to the public'],['1:00 pm','Market closes'],['3:00 pm','Tents gone, lot swept and returned to normal']];
  s.addShape(pres.shapes.LINE,{ x:1.2, y:2.6, w:10.9, h:0, line:{color:C.accent4,width:2}, objectName:'tl' });
  tl.forEach((t,i)=>{ const x=1.2+i*(10.9/3);
    s.addShape(pres.shapes.OVAL,{ x:x-0.2, y:2.4, w:0.4, h:0.4, fill:{color: i===1||i===2?C.accent2:C.accent1}, line:{color:C.background1,width:2}, objectName:'tlp'+i });
    s.addText(t[0], tb({ x:x-1.3, y:1.7, w:2.6, h:0.5, fontSize:22, bold:true, color:C.text1, align:'center', fontFace:'Arial' }));
    s.addText(t[1], tb({ x:x-1.3, y:3.0, w:2.6, h:0.9, fontSize:15, color:C.text1, align:'center' })); });
  s.addText([{text:'Footprint: ',options:{bold:true}},{text:'about 30–50 vendor tents on one section of the lot. The rest stays open for customer parking. Weekly and year-round, with your blackout dates written into the agreement.'}], tb({ x:0.6, y:4.6, w:12.1, h:1.0, fontSize:17, color:C.text1 }));

  s = pres.addSlide({ masterName: 'CONTENT', sectionTitle: 'Proposal' });
  s.addText('What the property gets', { placeholder: 'title' });
  const ben=[['FaDollarSign','Rent from an idle lot','A per-market-day or monthly fee for space that sits empty on Sunday mornings'],['FaWalking','Weekly foot traffic','Hundreds to thousands of local shoppers every Sunday, good for retail tenants and campus leasing'],['FaShieldAlt','Insured and certified','Liability coverage naming you as additional insured (typically $1–2M), plus county certification'],['FaBroom','Left clean','Our crew handles trash, toilets and sweeping every week']];
  for (let i=0;i<ben.length;i++){ const x=0.6+i*3.08;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE,{ x, y:1.6, w:2.85, h:3.5, fill:{color:C.background2}, line:{color:C.background2}, rectRadius:0.08, objectName:'b'+i });
    s.addShape(pres.shapes.OVAL,{ x:x+0.3, y:1.9, w:0.8, h:0.8, fill:{color:C.accent1}, line:{color:C.accent1}, objectName:'bi'+i });
    s.addImage({ data: await icon(ben[i][0]), x:x+0.5, y:2.1, w:0.4, h:0.4 });
    s.addText(ben[i][1], tb({ x:x+0.3, y:2.95, w:2.3, h:0.8, fontSize:18, bold:true, color:C.text1, fontFace:'Arial' }));
    s.addText(ben[i][2], tb({ x:x+0.3, y:3.8, w:2.3, h:1.2, fontSize:14, color:C.text1 })); }
  s.addText('Weekly and year-round, with your blackout dates written into the agreement.', tb({ x:0.6, y:5.5, w:12.1, h:0.4, fontSize:15, italic:true, color:C.accent1 }));

  s = pres.addSlide({ masterName: 'CONTENT', sectionTitle: 'Proposal' });
  s.addText('Peninsula properties already do this', { placeholder: 'title' });
  const pr=[['Belmont','Sunday market in the Caltrain lot at 1201 El Camino Real, run year-round by PCFMA'],['Caltrain','Its real-estate office lists recurring farmers markets as an allowed lease use for station lots'],['SM County Event Center','Its parking-lot page lists farmers markets among the uses it rents for'],['Bay Meadows','Hosted a Sunday farmers market on its town square in 2018–19'],['Mountain View','Sunday market in the Caltrain lot at 600 W Evelyn Ave']];
  pr.forEach((p,i)=>{ const y=1.6+i*0.95;
    s.addShape(pres.shapes.OVAL,{ x:0.6, y:y+0.08, w:0.32, h:0.32, fill:{color:C.accent2}, line:{color:C.accent2}, objectName:'pr'+i });
    s.addText(p[0], tb({ x:1.15, y, w:3.4, h:0.5, fontSize:18, bold:true, color:C.text1, fontFace:'Arial', valign:'middle' }));
    s.addText(p[1], tb({ x:4.6, y, w:8.1, h:0.5, fontSize:15, color:C.text1, valign:'middle' })); });
  s.addText('Sources: pcfma.org; caltrain.com real estate page; smcec.co/parking-lot; baymeadows.com (2019); cafarmersmkts.com', tb({ x:0.6, y:6.45, w:12, h:0.3, fontSize:10, color:C.accent4 }));

  s = pres.addSlide({ masterName: 'CONTENT', sectionTitle: 'Proposal' });
  s.addText('What we handle, and what we need from you', { placeholder: 'title' });
  [[ 'We handle', ['County certification (through our certified-producer partner)','City special-event or temporary-use permit','County Environmental Health market permit','Insurance certificates naming the owner','Staffing, setup, cleanup, toilets and trash','Marketing and vendor recruiting'], C.background2 ],
   [ 'We need from you', ['A short site walk','A signed property-owner authorization letter (the county requires it)','Agreement on rent: [$___] per market day or [$___] per month','Your blackout dates and any lot-use rules'], C.background1 ]].forEach((c,i)=>{ const x=0.6+i*6.2;
    s.addShape(pres.shapes.ROUNDED_RECTANGLE,{ x, y:1.6, w:5.9, h:4.6, fill:{color:c[2]}, line:{color:'D9E1D6',width:1}, rectRadius:0.08, objectName:'h'+i });
    s.addText(c[0], tb({ x:x+0.35, y:1.85, w:5.2, h:0.5, fontSize:22, bold:true, color:C.accent1, fontFace:'Arial' }));
    s.addText(c[1].map((b,j)=>({ text:b, options:{ bullet:true, breakLine:j<c[1].length-1 } })), tb({ x:x+0.35, y:2.5, w:5.2, h:3.5, fontSize:16, color:C.text1, paraSpaceAfter:8 })); });

  s = pres.addSlide({ masterName: 'DARK', sectionTitle: 'Proposal' });
  s.addText('Can we walk the lot in the next two weeks?', { placeholder: 'title' });
  s.addText('[Your name] · [phone] · [email]', { placeholder: 'body' });

  const out = path.join(R,'decks/02_Landlord_Pitch.pptx');
  await pres.writeFile({ fileName: out }); await applyTheme(out, THEME); return out;
}
(async()=>{ console.log(await farmerDeck()); console.log(await landlordDeck()); })().catch(e=>{console.error(e);process.exit(1);});
