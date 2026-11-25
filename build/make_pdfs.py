"""Builds print HTML for the two PDF reports. Run from repo root; then build/render_pdfs.js."""
import json, re, html, pathlib
R=pathlib.Path(__file__).resolve().parent.parent
T=open(R/'build/report_template.html').read()
sites=json.load(open(R/'data/sites.json'))
e=lambda s: html.escape(str(s or ''))
PRINT_CSS="""<style>
@page{size:Letter;margin:0.6in 0.6in 0.75in}
body{font-size:10.5pt;padding:0!important;line-height:1.5}
.wrap{max-width:none}
header.top{padding-block:0 18px}
h1{font-size:30pt} h2{font-size:17pt;break-after:avoid} h3{font-size:12pt}
section{padding-block:22px 4px;gap:12px}
section.newpage{break-before:page}
.finding,.panel,.callout,.pitch,tr,.template,.stop{break-inside:avoid}
.findings{grid-template-columns:1fr 1fr}
.two{grid-template-columns:1fr 1fr}
.corridor{overflow:visible;padding:10px}
.strip{min-width:0;grid-template-columns:repeat(15,1fr)}
.stop .nm{font-size:6.5pt} .stop .sub{font-size:5.5pt}
.dot{width:14px;height:14px;margin-top:21px}
table{font-size:8.5pt} th,td{padding:5px 7px}
.tbl{overflow:visible}
.lede{font-size:11.5pt}
.pitch p{font-size:10.5pt}
.btn{display:none}
.template{font-size:8pt}
a{color:var(--leaf);text-decoration:none}
</style>"""
# --- Report: drop interactive directory, insert priority table
rep=T
rep=re.sub(r'<section>\s*<div class="head"><div class="eyebrow">Site directory.*?</section>',"__PRIORITY__",rep,flags=re.S)
rep=re.sub(r'<script id="data".*?</script>\s*<script>.*?</script>','<script>(function(){var strip=STRIPDATA;var s=document.getElementById("strip");strip.forEach(function(x){var d=document.createElement("div");d.className="stop";d.innerHTML=\'<span class="dot \'+x[1]+\'"></span><span class="nm"></span><span class="sub"></span>\';d.querySelector(".nm").textContent=x[0];d.querySelector(".sub").textContent=x[2];s.appendChild(d);});})();</script>',rep,flags=re.S)
strip=[['Daly City','','Stonestown (SF) nearby'],['South SF','gap','No Sunday market'],['San Bruno','gap','No Sunday market'],['Millbrae','gap','Sat only'],['Burlingame','sun','Sun 9–1'],['San Mateo','moved','Downtown: Sun→Thu 2026'],['Foster City','gap','Sat & Tue only'],['Belmont','sun','Sun 9–1'],['Redwood Shores','gap','None'],['San Carlos','sun','Sun 9–1'],['Redwood City','gap','Sat Apr–Nov only'],['Menlo Park','sun','Sun 9–1'],['Palo Alto','sun','Cal Ave Sun 9–1'],['Mountain View','sun','Sun 9–1'],['Cupertino','sun','De Anza Sun 9–1']]
rep=rep.replace('STRIPDATA',json.dumps(strip))
rows=''.join(f"<tr><td class='num'>{s['n']}</td><td><strong>{e(s['name'])}</strong><br><span class='small'>{e(s['address'])}</span></td><td>{e(s['why'])}</td><td>{e(', '.join(x for x in [s.get('contact_name'),s.get('contact_title')] if x))}<br>{e(s.get('phone'))}<br>{e(s.get('email'))}</td></tr>" for s in sites if s['tier']==1)
pri=f"""<section class="newpage"><div class="head"><div class="eyebrow">Priority sites · Tier 1 of 161</div><h2>The 24 sites to call first</h2>
<p class="small">The full list of 161 sites, with owners, managers, concerns and sources for each one, is in <strong>02_Site_and_Contact_Directory.pdf</strong> and in the spreadsheet in <code>data/</code>.</p></div>
<div class="tbl"><table><thead><tr><th>#</th><th>Site</th><th>Why it’s on the list</th><th>Contact</th></tr></thead><tbody>{rows}</tbody></table></div></section>"""
rep=rep.replace('__PRIORITY__',pri)
# page breaks before major sections
for eb in ['Competitive landscape','The deal','Landlord outreach','Permits','Next 30 days']:
    rep=rep.replace(f'<section>\n  <div class="head"><div class="eyebrow">{eb}',f'<section class="newpage">\n  <div class="head"><div class="eyebrow">{eb}',1)
rep=rep.replace('<section class="col">\n  <div class="head"><div class="eyebrow">Next 30 days','<section class="col newpage">\n  <div class="head"><div class="eyebrow">Next 30 days')
rep=rep.replace('Every fact links to its source.','Every fact links to its source in the web version and in the research notes.')
rep=rep.replace('</style>','</style>'+PRINT_CSS,1)
rep=rep.replace('<title>Peninsula Sunday Market Study</title>','<title>Peninsula Sunday Market Study — Market Analysis Report</title>')
(R/'build/report.html').write_text(rep)

# --- Directory
regions=['San Mateo / Foster City','North county','Coast & Daly City','Redwood City / south']
tl={1:'Tier 1 · call first',2:'Tier 2',3:'Tier 3'}
def links(srcs):
    out=[]
    for u in srcs:
        t=e(u)
        t=re.sub(r'(https?://[^\s|;,)&]+)',lambda m:f'<a href="{m.group(1)}">{m.group(1)}</a>',t)
        out.append(f'<li>{t}</li>')
    return '<ul class="srcs">'+''.join(out)+'</ul>'
blocks=[]
for reg in regions:
    rs=[s for s in sites if s['region']==reg]
    blocks.append(f'<h2 class="reg">{e(reg)} <span>· {len(rs)} sites</span></h2>')
    for s in sorted(rs,key=lambda x:x['n']):
        dl=''.join(f'<dt>{k}</dt><dd>{e(v)}</dd>' for k,v in [('Contact',', '.join(x for x in [s.get('contact_name'),s.get('contact_title')] if x)),('Phone',s.get('phone')),('Email',s.get('email')),('Web / form',s.get('contact_url')),('Owner',s.get('owner')),('Manager',s.get('manager')),('Type',s.get('site_type')),('Size',s.get('size'))] if v)
        blocks.append(f"""<article class="site t{s['tier']}"><div class="hd"><span class="n">#{s['n']}{' · new' if s.get('round','').startswith(('Round 2','Round 3')) else ''}</span><h3>{e(s['name'])}</h3><span class="chip c{s['tier']}">{tl[s['tier']]}</span></div>
<div class="addr">{e(s['address'])}</div>{f"<p class='why'>{e(s['why'])}</p>" if s['why'] else ''}
<dl>{dl}</dl><div class="cols"><div><div class="lbl">Sunday fit</div><p>{e(s['sunday_fit'])}</p></div><div><div class="lbl">Concerns</div><p>{e(s['concerns'])}</p></div></div>
<div class="lbl">Sources</div>{links(s.get('sources') or [])}</article>""")
idx=''.join(f"<tr><td class='num'>{s['n']}</td><td>{e(s['name'])}</td><td>{e(s['city'])}</td><td><span class='chip c{s['tier']}'>{s['tier']}</span></td><td>{e(s.get('contact_name'))}</td></tr>" for s in sites)
D=f"""<!doctype html><html><head><meta charset="utf-8"><title>Site and Contact Directory</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@75..125,500..800&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap">
<style>
@page{{size:Letter;margin:0.6in 0.6in 0.75in}}
:root{{--ink:#18241C;--muted:#5A6B5F;--line:#D9E1D6;--leaf:#2E6B3B;--leaf-soft:#E2EEE1;--mar:#C98A0E;--mar-soft:#FBEFD2;--tom:#B5432F;--tom-soft:#F7E1DC;--bg:#F5F7F2}}
body{{font-family:Inter,system-ui,sans-serif;color:var(--ink);font-size:9.5pt;line-height:1.45;margin:0}}
h1,h2,h3{{font-family:Archivo,"Arial Narrow",sans-serif;margin:0;line-height:1.1}}
h1{{font-size:30pt;font-weight:800;font-stretch:85%}}
h2.reg{{font-size:18pt;font-weight:800;font-stretch:90%;break-before:page;padding-bottom:8px;border-bottom:2px solid var(--ink);margin-bottom:12px}}
h2.reg span{{font-family:'JetBrains Mono',monospace;font-size:9pt;color:var(--muted);font-weight:400}}
.eyebrow,.lbl,dt,.n,th{{font-family:'JetBrains Mono',monospace;font-size:7pt;letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}}
.cover{{display:grid;gap:12px;padding-top:30px}}
.cover p{{max-width:62ch;font-size:10.5pt}}
.key{{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:8px}}
.key div{{border:1px solid var(--line);border-radius:5px;padding:10px}}
table{{border-collapse:collapse;width:100%;font-size:8.5pt;margin-top:14px}} td,th{{text-align:left;padding:3px 6px;border-bottom:1px solid var(--line)}} tr{{break-inside:avoid}}
.num{{font-family:'JetBrains Mono',monospace}}
.site{{border:1px solid var(--line);border-radius:6px;padding:12px 14px;margin-bottom:12px;break-inside:auto;display:block;gap:6px}}
.site.t1{{border-color:var(--mar)}}
.hd{{break-after:avoid;display:grid;grid-template-columns:auto 1fr auto;gap:10px;align-items:baseline}}
h3{{font-size:12pt;font-weight:700}}
.addr{{color:var(--muted);font-size:8.5pt}}
.why{{font-weight:500;margin:0}}
dl{{break-inside:avoid;margin-top:6px!important;display:grid;grid-template-columns:90px 1fr;gap:2px 10px;margin:0;background:var(--bg);padding:8px;border-radius:4px}}
dd{{margin:0;overflow-wrap:anywhere}}
.cols{{break-inside:avoid;margin:6px 0;display:grid;grid-template-columns:1fr 1fr;gap:12px}} .cols p{{margin:2px 0 0}}
.srcs{{margin:0;padding-left:14px;font-size:7.5pt;color:var(--muted);overflow-wrap:anywhere}}
a{{color:var(--leaf);text-decoration:none}}
.chip{{font-family:'JetBrains Mono',monospace;font-size:7pt;text-transform:uppercase;padding:1px 6px;border-radius:3px;white-space:nowrap}}
.c1{{background:var(--mar-soft);color:#8a5d00;border:1px solid var(--mar)}} .c2{{background:var(--leaf-soft);color:var(--leaf)}} .c3{{background:var(--tom-soft);color:var(--tom)}}
</style></head><body>
<section class="cover"><div class="eyebrow">Peninsula Sunday Market Study · Document 2 of 2 · Researched Nov 22, 2026</div>
<h1>Site and Contact Directory</h1>
<p>161 locations across 18 San Mateo County cities and towns, including 37 churches and synagogues (round 3) that could host a Sunday certified farmers’ market, with the person or office to contact at each. Every entry lists the pages it was sourced from. Where no named person was published, the leasing office or city department is listed instead. No email address was guessed. Owners marked “unverified” should be checked against San Mateo County Assessor parcel records before negotiating.</p>
<div class="key"><div><span class="chip c1">Tier 1 · call first</span><p>24 sites. In a Sunday-market gap, large, or the owner already allows markets.</p></div><div><span class="chip c2">Tier 2</span><p>84 workable sites, with smaller lots, unclear access or no named contact.</p></div><div><span class="chip c3">Tier 3</span><p>53 sites within about 2 mi of an existing Sunday market, or not recommended.</p></div></div>
<p class="small" style="color:var(--muted);font-size:8.5pt">Note: the downtown San Mateo Sunday market (222 E 4th Ave) moved to Thursdays in spring 2026. Where an entry still mentions a downtown Sunday market, it reflects the county’s outdated list.</p>
<div class="eyebrow" style="margin-top:12px">Index</div>
<table><thead><tr><th>#</th><th>Site</th><th>City</th><th>Tier</th><th>Named contact</th></tr></thead><tbody>{idx}</tbody></table>
</section>
{''.join(blocks)}
</body></html>"""
(R/'build/directory.html').write_text(D)
print('ok')
