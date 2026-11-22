"""Writes data/sites.csv and data/Sunday_Market_Sites_Contacts.xlsx from data/sites.json."""
import json, csv, pathlib
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
R=pathlib.Path(__file__).resolve().parent.parent
d=json.load(open(R/'data/sites.json'))
cols=['n','tier','region','round','name','address','city','site_type','owner','manager','contact_name','contact_title','phone','email','contact_url','size','why','sunday_fit','concerns','sources']
hdr=['#','Tier','Region','Research round','Site','Address','City','Type','Owner','Manager','Contact','Title','Phone','Email','Contact URL','Size','Why it’s on the list','Sunday fit','Concerns','Sources']
val=lambda s,c: ' | '.join(s[c]) if isinstance(s.get(c),list) else s.get(c,'')
with open(R/'data/sites.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(cols); [w.writerow([val(s,c) for c in cols]) for s in d]
wb=Workbook(); ws=wb.active; ws.title='Sites'
ws.append(hdr+['Status','Date contacted','Notes'])
for s in d: ws.append([val(s,c) for c in cols]+['Not contacted','',''])
for c in ws[1]: c.font=Font(bold=True,color='FFFFFF'); c.fill=PatternFill('solid',fgColor='2E6B3B')
widths=[5,5,20,12,34,34,16,22,28,28,24,20,22,30,30,24,40,40,40,50,14,14,30]
for i,w in enumerate(widths,1): ws.column_dimensions[get_column_letter(i)].width=w
for row in ws.iter_rows(min_row=2):
    for c in row: c.alignment=Alignment(wrap_text=True,vertical='top')
ws.freeze_panes='F2'; ws.auto_filter.ref=ws.dimensions
wb.save(R/'data/Sunday_Market_Sites_Contacts.xlsx'); print(len(d),'sites')
