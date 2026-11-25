"""Builds reports/03_Compliance_Handbook.pdf source HTML from part*.html.
Citation tokens {{key}} become numbered superscript links; each chapter ends with its numbered source list.
Run: python3 build/handbook/make_handbook.py && node build/handbook/render_handbook.js"""
import re, html, pathlib
H = pathlib.Path(__file__).resolve().parent
R = H.parent.parent

LEG = 'https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode={c}&sectionNum={s}'
CODES = {'fac': ('FAC', 'Cal. Food & Agricultural Code'), 'hsc': ('HSC', 'Cal. Health & Safety Code'),
         'bpc': ('BPC', 'Cal. Business & Professions Code'), 'lab': ('LAB', 'Cal. Labor Code')}

S = {
 'regs': ('https://www.cdfa.ca.gov/is/docs/DirectMktg_Adopted_Text.pdf', 'CDFA, Direct Marketing regulations, 3 CCR §§1392–1392.11 (adopted text, eff. Jan 1, 2021)'),
 'cfmpage': ('https://www.cdfa.ca.gov/is/i_&_c/cfm.html', 'CDFA, Certified Farmers’ Market Program (program page, enforcement lists)'),
 'cfmdb': ('https://cfm.cdfa.ca.gov/', 'CDFA, Certified Farmers’ Market online application database'),
 'synopsis': ('https://www.cdfa.ca.gov/is/i_&_c/pdfs/DM_New_Regulations_1-2021.pdf', 'CDFA, Synopsis of Direct Marketing regulations effective 1/1/2021'),
 'welcome': ('https://www.cdfa.ca.gov/is/i_&_c/pdfs/MarketManagersWelcomeLetter.pdf', 'CDFA, Market Manager Welcome Letter'),
 'faq': ('https://www.cdfa.ca.gov/is/i_&_c/pdfs/CFM-FAQs.pdf', 'CDFA, Certified Farmers’ Market Manager FAQs'),
 'form51064i': ('https://www.cdfa.ca.gov/is/pdfs/51-064instructions.pdf', 'CDFA, Form 51-064 quarterly remittance instructions'),
 'nnc': ('https://www.cdfa.ca.gov/is/i_&_c/pdfs/NoticesofNoncomplianceFY2025-26.pdf', 'CDFA, Notices of Noncompliance FY 2025-26'),
 'nopa': ('https://www.cdfa.ca.gov/is/i_&_c/pdfs/FY_2025-26_Notices_of_Proposed_Action.pdf', 'CDFA, Notices of Proposed Action FY 2025-26'),
 'smcstart': ('https://smcgov.org/agwm/how-start-certified-farmers-market-cfm', 'San Mateo County Ag/W&M, How to Start a Certified Farmers’ Market'),
 'smccp': ('https://www.smcgov.org/agwm/certified-producers', 'San Mateo County Ag/W&M, Certified Producers'),
 'smccfm': ('https://www.smcgov.org/agwm/certified-farmers-markets', 'San Mateo County Ag/W&M, Certified Farmers’ Markets'),
 'smcqa': ('https://www.smcgov.org/media/68601/download?inline=', 'San Mateo County, Becoming a Certified Producer Q&A'),
 'smccpcinst': ('https://www.smcgov.org/media/148657/download?inline=', 'San Mateo County, CPC Application Instructions (4/5/2024)'),
 'smcab1871': ('https://www.smcgov.org/media/5291/download?inline=', 'San Mateo County, FAQ on AB 1871 (older guidance)'),
 'smcdevfees': ('https://www.smcgov.org/media/154097/download?inline=', 'San Mateo County, Device Registration Fee Schedule'),
 'smcdevord': ('https://www.smcgov.org/media/151183/download?inline=', 'San Mateo County Sealer, device fee letter (Oct 29, 2024)'),
 'ehs': ('https://smchealth.org/division/divisions/environmental-health-services/permits-business-services/food-program/certified-farmers-market/', 'San Mateo County Environmental Health, Certified Farmers’ Market permits'),
 'ehsfees': ('https://smchealth.org/division/divisions/environmental-health-services/environmental-health-services-fees/', 'San Mateo County Environmental Health, fees'),
 'eggform': ('https://www.cdfa.ca.gov/AHFSS/MPES/pdfs/517-004a_egg_handler_registration_application.pdf', 'CDFA, Egg Handler Registration application'),
 'eggqr': ('https://www.smcgov.org/media/68596/download?inline=', 'San Mateo County / CDFA, Shell Egg Quick Reference'),
 'cfo2026': ('https://ucanr.edu/sites/default/files/2026-07/2026.04%20WEB%20VERSION%20-%20%20Cottage%20food%20license.pdf', 'UC ANR, Cottage Food License flyer (2026 sales caps)'),
 'dfsw': ('https://www.smcsustainability.org/wp-content/uploads/Disposable-Food-Service-Ware-Ordinance.pdf', 'San Mateo County, Disposable Food Service Ware Ordinance (Ch. 4.107)'),
 'sop': ('https://www.cdfa.ca.gov/is/organicprogram/registration.html', 'CDFA, State Organic Program registration'),
 'nop205': ('https://www.ecfr.gov/current/title-7/subtitle-B/chapter-I/subchapter-M/part-205/subpart-B/section-205.101', '7 CFR §205.101 (USDA organic exemptions)'),
 'ebtca': ('https://www.ebtproject.ca.gov/Businesses/farmersMarket.html', 'California EBT Project, Farmers’ Markets'),
 'fnsapply': ('https://www.fns.usda.gov/snap/apply-to-accept', 'USDA, How do I apply to accept SNAP'),
 'fnsfarmer': ('https://www.fns.usda.gov/snap/farmer-producer', 'USDA, SNAP for farmers and producers'),
 'scrip': ('https://www.fns.usda.gov/snap/retailer/scrip-system', 'USDA, SNAP scrip systems at farmers’ markets'),
 'ecoebt': ('https://ecologycenter.org/food-farming/farmers-market-ebt-toolkit/', 'Ecology Center, Farmers’ Market EBT Toolkit'),
 'marketmatch': ('https://ecologycenter.org/food-farming/market-match/', 'Ecology Center, Market Match'),
 'sfmnp': ('https://www.cdfa.ca.gov/SeniorFarmersMrktNutritionPrgm/', 'CDFA, Senior Farmers’ Market Nutrition Program'),
 'sfmnpfm': ('https://www.cdfa.ca.gov/SeniorFarmersMrktNutritionPrgm/FM.html', 'CDFA, SFMNP Farmer & Market Resources'),
 'nbc': ('https://www.nbclosangeles.com/news/local/Hidden-Camera-Investigation-Farmers-Markets-103577594.html', 'NBC Los Angeles, “False Claims, Lies Caught on Tape at Farmers Markets” (2010)'),
 'ab1871': ('https://www.leginfo.ca.gov/pub/13-14/bill/asm/ab_1851-1900/ab_1871_cfa_20140820_171235_sen_floor.html', 'AB 1871 (2014), Senate floor analysis'),
 'pcfmarules': ('https://www.pcfma.org/sites/default/files/2025-11/PCFMA-RulesandRegulations-2026.pdf', 'PCFMA, 2026 Rules and Regulations'),
 'pcfmamission': ('https://pcfma.org/mission', 'PCFMA, Mission'),
 'uvfm': ('https://www.uvfm.org/joinus', 'Urban Village Farmers’ Market Association, Join Us'),
 'pub111': ('https://www.cdtfa.ca.gov/formspubs/pub111/', 'CDTFA Publication 111, Operators of Swap Meets, Flea Markets, or Special Events'),
 'pub107': ('https://cdtfa.ca.gov/formspubs/pub107/applying-for-a-sellers-permit.htm', 'CDTFA Publication 107, Applying for a seller’s permit'),
 'rtc6073': ('https://cdtfa.ca.gov/lawguides/vol1/sutl/6073.html', 'Cal. Revenue & Taxation Code §6073'),
 'rtc6073.1': ('https://cdtfa.ca.gov/lawguides/vol1/sutl/6073-1.html', 'Cal. Revenue & Taxation Code §6073.1'),
 'cdtfa410d': ('https://cdtfa.ca.gov/formspubs/cdtfa410d.pdf', 'CDTFA-410-D, Swap Meet / Special Event seller information form'),
 'reg1602': ('https://www.cdtfa.ca.gov/lawguides/vol1/sutr/1602.html', 'CDTFA Regulation 1602, Food Products'),
 'reg1699': ('https://www.cdtfa.ca.gov/lawguides/vol1/sutr/1699.html', 'CDTFA Regulation 1699, Permits'),
 'sba': ('https://www.sba.gov/business-guide/launch-your-business/choose-business-structure', 'U.S. SBA, Choose a business structure'),
 'sosllc': ('https://sos.ca.gov/business-programs/business-entities/forms/limited-liability-companies-california-domestic', 'CA Secretary of State, LLC forms and fees'),
 'soscorp': ('https://www.sos.ca.gov/business-programs/business-entities/forms/corporations-california-domestic', 'CA Secretary of State, Corporation forms and fees'),
 'ftbllc': ('https://www.ftb.ca.gov/file/business/types/limited-liability-company/index.html', 'CA Franchise Tax Board, Limited liability company'),
 'ftbcorp': ('https://www.ftb.ca.gov/file/business/types/corporations/index.html', 'CA Franchise Tax Board, Corporations'),
 'irsein': ('https://www.irs.gov/businesses/small-businesses-self-employed/get-an-employer-identification-number', 'IRS, Get an EIN'),
 'corp17701': ('https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=CORP&sectionNum=17701.02', 'Cal. Corporations Code §17701.02 (operating agreement definition)'),
 'fbnfees': ('https://smcacre.gov/county-clerk-recorder/fictitious-business-names-fbn-fees', 'San Mateo County Clerk-Recorder, FBN fees'),
 'fbn': ('https://smcacre.gov/county-clerk-recorder/fictitious-business-names-fbn', 'San Mateo County Clerk-Recorder, Fictitious Business Names'),
 'fbnfaq': ('https://smcacre.gov/county-clerk-recorder/fictitious-business-names-faqs', 'San Mateo County Clerk-Recorder, FBN FAQs'),
 'fincen': ('https://www.fincen.gov/boi', 'FinCEN, Beneficial Ownership Information'),
 'irsag': ('https://www.irs.gov/charities-non-profits/other-non-profits/agricultural-and-horticultural-organizations', 'IRS, Agricultural and horticultural organizations (501(c)(5))'),
 'irsbl': ('https://www.irs.gov/charities-non-profits/other-non-profits/business-leagues', 'IRS, Business leagues (501(c)(6))'),
 'irs1023fee': ('https://www.irs.gov/charities-non-profits/form-1023-and-1023-ez-amount-of-user-fee', 'IRS, Form 1023 and 1023-EZ user fees'),
 'i1023ez': ('https://www.irs.gov/pub/irs-pdf/i1023ez.pdf', 'IRS, Instructions for Form 1023-EZ'),
 'ftb3500a': ('https://ftb.ca.gov/forms/misc/3500A-instructions.html', 'FTB, Form 3500A instructions'),
 'ftb3500': ('https://www.ftb.ca.gov/forms/misc/3500-booklet.html', 'FTB, Form 3500 booklet'),
 'aginit': ('https://oag.ca.gov/charities/initial-reg', 'CA Attorney General, Charity initial registration'),
 'agrenew': ('https://www.oag.ca.gov/charities/renewals', 'CA Attorney General, Charity renewals'),
 'irs990': ('https://www.irs.gov/charities-non-profits/form-990-series-which-forms-do-exempt-organizations-file-filing-phase-in', 'IRS, Which 990 form to file'),
 'autorev': ('https://www.irs.gov/charities-non-profits/automatic-revocation-of-exemption', 'IRS, Automatic revocation of exemption'),
 'ubi': ('https://www.irs.gov/charities-non-profits/unrelated-business-income-tax', 'IRS, Unrelated business income tax'),
 'smbl': ('https://www.cityofsanmateo.org/304/Business-License', 'City of San Mateo, Business License'),
 'smblfaq': ('https://www.cityofsanmateo.org/DocumentCenter/View/88989', 'City of San Mateo, Business tax FAQ and rate table (FY 2022-23)'),
 'smevent': ('https://www.cityofsanmateo.org/4801/Special-Community-Events-Permit-Guide-an', 'City of San Mateo, Special Community Event Permit Guide (Aug 2024)'),
 'ssftax': ('https://www.ssfca.gov/files/assets/public/v/1/finance/documents/bl/2026-tax-rate-table.pdf', 'City of South San Francisco, 2026 business tax rate table'),
 'rwccode': ('https://gocodebook.com/library/us/ca/redwood-city/division-6-license-taxes-5', 'Redwood City Code Div. 6, License Taxes (unofficial reproduction)'),
 'smcbl': ('https://www.smcgov.org/tax/business-licenses', 'San Mateo County, Business licenses (unincorporated)'),
 'caltrainaccess': ('https://www.caltrain.com/about-caltrain/doing-business/real-estate-and-property-development/how-access-caltrain-property', 'Caltrain, How to access Caltrain property'),
 'caltrainins': ('https://caltrain.com/media/1598/download', 'Caltrain, insurance requirements (station promotion/filming)'),
 'smcccd': ('https://collegeofsanmateo.edu/facilitiesrental/docs/Facility_Use_Policy.pdf', 'College of San Mateo, Facility Use Policy'),
 'cdiguide': ('https://www.insurance.ca.gov/01-consumers/105-type/95-guides/09-comm/upload/IG-Commercial-Insurance-Updated-061524.pdf', 'CA Dept. of Insurance, Small Business Guide to Commercial Insurance (2024)'),
 'dwcemp': ('https://www.dir.ca.gov/dwc/Employer.htm', 'CA DIR, Workers’ compensation: employer information'),
 'dirmw': ('https://www.dir.ca.gov/dlse/minimum_wage.htm', 'CA DIR, Minimum wage'),
 'dir2026': ('https://dir.ca.gov/DIRNews/2026/2026-66.html', 'CA DIR, 2027 minimum wage announcement'),
 'smcmw': ('https://www.smcgov.org/ceo/2026-minimum-wage-reference-chart', 'San Mateo County, 2026 minimum wage reference chart'),
 'sm3278': ('https://cityofsanmateo.org/3278', 'City of San Mateo, Minimum wage'),
 'smc2027': ('https://www.smcgov.org/sites/default/files/2026-10/2027%20Minimum%20Wage%20Bulletin_ENGLISH.pdf', 'San Mateo County OLSE, 2027 minimum wage bulletin'),
 'psl': ('https://www.dir.ca.gov/dlse/Paid_Sick_Leave.htm', 'CA DIR, Paid sick leave'),
 'abc': ('https://www.labor.ca.gov/employmentstatus/abctest/', 'CA Labor & Workforce Development Agency, ABC test'),
 'dlse2000': ('https://www.dir.ca.gov/dlse/opinions/2000-11-03.pdf', 'DLSE Opinion Letter 2000.11.03 (volunteers)'),
 'edd': ('https://edd.ca.gov/en/Payroll_Taxes/Am_I_Required_to_Register_as_an_Employer', 'CA EDD, Am I required to register as an employer?'),
 'paydays': ('https://www.dir.ca.gov/dlse/PayDays.pdf', 'CA DIR, Paydays, pay periods and final wages (wage statements)'),
 'iipp': ('https://dir.ca.gov/title8/3203.html', '8 CCR §3203, Injury and Illness Prevention Program'),
 'heat': ('https://www.dir.ca.gov/dosh/HeatIllnessInfo.html', 'Cal/OSHA, Heat illness prevention'),
 'sm1734': ('https://law.cityofsanmateo.org/us/ca/cities/san-mateo/code/17.34.030', 'San Mateo Municipal Code §17.34.030 (special events)'),
 'smtup': ('https://www.cityofsanmateo.org/DocumentCenter/View/94800', 'City of San Mateo, Temporary Use Permit guide (May 2024)'),
 'smtents': ('https://www.cityofsanmateo.org/DocumentCenter/View/48110', 'San Mateo Fire, Tents & Temporary Membrane Structures packet'),
 'ccr335': ('https://regulations.justia.com/states/california/title-19/division-1/chapter-2/article-4/section-335', '19 CCR §335, tent flame-retardant labeling (unofficial copy)'),
 'sm73080': ('https://law.cityofsanmateo.org/us/ca/cities/san-mateo/code/7.30.080', 'San Mateo Municipal Code §7.30.080 (amplified sound)'),
 'sm73060': ('https://law.cityofsanmateo.org/us/ca/cities/san-mateo/code/7.30.060', 'San Mateo Municipal Code §7.30.060 (noise exemptions)'),
 'adata': ('https://adata.org/guide/planning-guide-making-temporary-events-accessible-people-disabilities', 'ADA National Network, Making temporary events accessible'),
 'flows': ('https://flowstobay.org/preventing-stormwater-pollution/in-my-place-of-business/food-facilities/', 'San Mateo Countywide Water Pollution Prevention Program, Food facilities'),
 'irs1099k': ('https://www.irs.gov/businesses/understanding-your-form-1099-k', 'IRS, Understanding your Form 1099-K'),
 'p1099': ('https://www.irs.gov/pub/irs-pdf/p1099.pdf', 'IRS Publication 1099 (2026)'),
 'irsrec': ('https://www.irs.gov/businesses/small-businesses-self-employed/how-long-should-i-keep-records', 'IRS, How long should I keep records?'),
}
TEL = {'smcag': '(650) 363-4700'}

def resolve(key):
    if ':' in key:
        p, sec = key.split(':', 1)
        code, name = CODES[p]
        return LEG.format(c=code, s=sec), f'{name} §{sec}'
    if key not in S: raise SystemExit(f'Unknown source key: {key}')
    return S[key]

def build(parts, out_html, title, extra=None):
    if extra: S.update(extra)
    src = ''.join((H / p).read_text() for p in parts)
    src = re.sub(r'\{\{tel:(\w+)\}\}', lambda m: TEL[m.group(1)], src)
    used_total = set()
    def process_block(block):
        order = []
        def rep(m):
            url, title_ = resolve(m.group(1))
            if url not in order: order.append(url)
            used_total.add(url)
            return f'<a class="cite" href="{html.escape(url)}">{order.index(url) + 1}</a>'
        body = re.sub(r'\{\{([\w:.\-]+)\}\}', rep, block)
        titles = {resolve(k)[0]: resolve(k)[1] for k in re.findall(r'\{\{([\w:.\-]+)\}\}', block)}
        if order:
            items = ''.join(f'<li><span class="st">{html.escape(titles[u])}</span><br><a href="{html.escape(u)}">{html.escape(u)}</a></li>' for u in order)
            body = re.sub(r'(</section>|</div>)\s*$', lambda m: f'<div class="sources"><h4>Sources</h4><ol>{items}</ol></div>' + m.group(1), body.rstrip())
        return body
    blocks = re.split(r'(?=<section |<div class="part"|<div class="quiz")', src)
    out = ''.join(process_block(b) if '{{' in b else b for b in blocks)
    css = (H / 'handbook.css').read_text()
    doc = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{html.escape(title)}</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@75..125,500..800&family=Inter:ital,wght@0,400;0,500;0,600;0,700;1,400&family=JetBrains+Mono:wght@400;500&display=swap">
<style>{css}</style></head><body>{out}</body></html>"""
    (H / out_html).write_text(doc)
    print(out_html, 'sources used:', len(used_total))

if __name__ == '__main__':
    build(['part1.html', 'part2.html', 'part3.html'], 'handbook.html', 'Running a Certified Farmers’ Market in San Mateo County')
