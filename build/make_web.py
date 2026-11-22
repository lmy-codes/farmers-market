"""Builds web/Peninsula_Sunday_Market_Study.html from build/report_template.html + data/sites.json."""
import pathlib
R=pathlib.Path(__file__).resolve().parent.parent
d=(R/'data/sites.json').read_text().replace('</','<\\/')
(R/'web/Peninsula_Sunday_Market_Study.html').write_text((R/'build/report_template.html').read_text().replace('__DATA__',d))
print('web ok')
