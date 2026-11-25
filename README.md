# Peninsula Sunday Market Study

Research and pitch materials for starting certified farmers' markets around San Mateo, CA. **Sunday is the first target; other days are now in scope too** (see `research/11_Multi_Day_Expansion.md`). The plan: our team finds the site and runs the market, and a certified-producer partner holds the market certificate and brings the farmers. Research date: **Nov 22, 2026**.

## Start here

| File | What it is | Who it's for |
|---|---|---|
| [`reports/01_Market_Analysis_Report.pdf`](reports/01_Market_Analysis_Report.pdf) | Findings, existing Sunday markets, where the gap is, recommendation, value proposition, permits, next steps (12 pages) | Our team, the farmer partner |
| [`reports/02_Site_and_Contact_Directory.pdf`](reports/02_Site_and_Contact_Directory.pdf) | All 161 candidate sites (61 from round 1, 63 from round 2 covering Daly City, the coast and more of the north and mid county, 37 churches and synagogues from round 3) with owner, manager, contact, phone, email, concerns and sources (92 pages) | Our team, for outreach |
| [`reports/03_Compliance_Handbook.pdf`](reports/03_Compliance_Handbook.pdf) | **Start here if you are new.** 53-page beginner’s handbook on every legal and compliance requirement: market certification, farmer rules, scales, food safety, CalFresh/EBT, fines and real enforcement stories, business setup, nonprofit route, sales tax, contracts, insurance, hiring, site permits, and records. 132 linked original sources; includes a launch checklist, compliance calendar, contact list, glossary and quizzes | Whole team |
| [`decks/01_Farmer_Partner_Pitch.pptx`](decks/01_Farmer_Partner_Pitch.pptx) ([PDF](decks/01_Farmer_Partner_Pitch.pdf)) | 11-slide pitch to the farmer partner | Farmer partner meeting |
| [`decks/02_Landlord_Pitch.pptx`](decks/02_Landlord_Pitch.pptx) ([PDF](decks/02_Landlord_Pitch.pdf)) | 6-slide proposal for property owners. Fill in `[Property name]` and the rent terms before sending | Site owners and managers |
| [`reports/04_Funding_and_Church_Lots_Brief.pdf`](reports/04_Funding_and_Church_Lots_Brief.pdf) | 19-page brief: the "$100k" USDA marketing grant (FMPP) and other funding with a timeline to a spring 2027 opening; church and synagogue lots: Archdiocese rules, zoning, tax exemption risk, precedents, top sites and how to pitch. 50 linked sources | Whole team |
| [`notes/2026-11_Call_with_Jerry_Partner.md`](notes/2026-11_Call_with_Jerry_Partner.md) | Notes from the first call with Jerry (our partner, not Jerry Lami of WCFMA): his proposed deal, numbers, expectations, and what it means for us | Our team |
| [`outreach/Email_Templates_Site_Owners.md`](outreach/Email_Templates_Site_Owners.md) | Email templates for landlords, public agencies, churches, plus a follow-up | Our team, for outreach |
| [`data/Sunday_Market_Sites_Contacts.xlsx`](data/Sunday_Market_Sites_Contacts.xlsx) | Call tracker: all 161 sites, plus Status, Date contacted and Notes columns | Our team |
| [`web/Peninsula_Sunday_Market_Study.html`](web/Peninsula_Sunday_Market_Study.html) | Interactive version with a searchable site directory. Open it in a browser. | Anyone |

## Key findings

1. **Four Sunday markets already run near San Mateo:** Burlingame, Belmont, San Carlos and Menlo Park, all 9am–1pm and year-round.
2. **The City of San Mateo itself has no Sunday market right now.** Downtown tried one in July 2025, and it moved to Thursdays by spring 2026. Bay Meadows ran one in 2018–19, and it also ended.
3. **Real gaps:**
   - east and south San Mateo
   - Foster City
   - Redwood City and Redwood Shores
   - the north county: South SF, San Bruno and Millbrae
4. **Only a certified producer, a nonprofit or a government agency may operate a certified farmers' market** (3 CCR § 1392.2(a)). The farmer partner's certificate is what makes the deal legal.

## Folder layout

```
reports/   PDF reports (analysis, site directory, compliance handbook)
decks/     Slide decks (.pptx) with PDF exports
data/      sites.json / sites.csv / call-tracker .xlsx
notes/     Partner call notes
outreach/  Email templates for site outreach
research/  Full research notes with source URLs, one per research area
web/       Interactive HTML version of the report
build/     Scripts that regenerate the PDFs and decks (handbook source in build/handbook/)
```

## Rebuilding

Edit `data/sites.json`, then:

```bash
python3 build/make_pdfs.py && node build/render_pdfs.js   # needs Playwright + Chromium
node build/make_decks.js                                   # needs pptxgenjs, react, react-dom, react-icons, sharp
(cd build/handbook && python3 make_handbook.py && python3 make_brief.py) && node build/handbook/render_handbook.js handbook && node build/handbook/render_handbook.js brief
```

## Caveats

Every fact comes from a page cited in `research/` or in each site's `sources`. Still unverified:
- the county certification fee and the current Environmental Health fee
- why the downtown and Bay Meadows Sunday markets ended
- several property owners
- most lot sizes

Distances are straight-line estimates, not drive times. Stall-revenue figures are our own arithmetic from published fee schedules. Confirm the deal structure with a lawyer and the San Mateo County Agricultural Commissioner.
