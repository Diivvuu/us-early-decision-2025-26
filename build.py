"""Builds index.html and data.json from us_early_decision.csv."""
import csv, json, html
rows = list(csv.DictReader(open('us_early_decision.csv')))
json.dump(rows, open('data.json', 'w'), indent=1)
rows.sort(key=lambda r: -float(r['ed_share_of_admits_pct']))
e = html.escape
body = '\n'.join(
    f"<tr><td><a href=\"{e(r['source_url'])}\">{e(r['college'])}</a><br><small>{e(r['cds_edition'])}</small></td>"
    f"<td>{int(r['ed_applicants']):,}</td><td>{int(r['ed_admitted']):,}</td><td>{r['ed_admit_rate_pct']}%</td>"
    f"<td>{r['overall_admit_rate_pct']}%</td><td>{r['ed_share_of_admits_pct']}%</td></tr>" for r in rows)
higher = sum(float(r['ed_admit_rate_pct']) > float(r['overall_admit_rate_pct']) for r in rows)
third = sum(float(r['ed_share_of_admits_pct']) >= 30 for r in rows)
top = rows[0]
open('index.html', 'w').write(f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Early Decision admissions at {len(rows)} US colleges, with sources</title>
<meta name="description" content="Early Decision applicants, admissions and admit rates for {len(rows)} US colleges, read from each college's Common Data Set. Free CSV and JSON.">
<style>
:root{{color-scheme:light dark}}
body{{font:17px/1.6 system-ui,sans-serif;max-width:62rem;margin:0 auto;padding:3rem 1.25rem}}
h1{{font-size:clamp(1.8rem,5vw,2.6rem);line-height:1.15;max-width:22ch;text-wrap:balance}}
p,li{{max-width:68ch}}
.wrap{{overflow-x:auto;margin:2rem 0}}
table{{border-collapse:collapse;width:100%;min-width:44rem;font-variant-numeric:tabular-nums}}
th,td{{text-align:right;vertical-align:top;padding:.7rem 0 .7rem .9rem;border-bottom:1px solid color-mix(in srgb,currentColor 20%,transparent)}}
th:first-child,td:first-child{{text-align:left;padding-left:0}}
small{{opacity:.8}}
</style>
</head>
<body>
<h1>Early Decision admissions at {len(rows)} US colleges</h1>
<p>Early Decision is a binding application: a student who gets in agrees to attend. This table shows how many students applied and got in that way, and how much of each college's admitted group they made up.</p>
<p>At {higher} of these {len(rows)} colleges, the Early Decision admit rate was higher than the overall rate. At {third} of them, at least 30% of all admitted students came through Early Decision. The highest share is {e(top['college'])}, at {top['ed_share_of_admits_pct']}%.</p>
<div class="wrap"><table>
<thead><tr><th>College</th><th>ED applicants</th><th>ED admitted</th><th>ED admit rate</th><th>Overall admit rate</th><th>ED share of admits</th></tr></thead>
<tbody>
{body}
</tbody></table></div>
<p>Each college name links to the document the counts came from, or to the college's page that lists it.</p>
<h2>Before you use a figure</h2>
<ul>
<li>A higher Early Decision rate does not show that applying early raises one student's chances. Early pools often include recruited athletes and other applicants a college already wants.</li>
<li>Colleges count deferred applicants in different ways.</li>
<li>This is not a random sample. It covers colleges that offer Early Decision and publish the counts.</li>
<li>The last column is a share of admitted students, not of the class that enrolled.</li>
</ul>
<h2>Data</h2>
<p>Download it as <a href="us_early_decision.csv">CSV</a> or <a href="data.json">JSON</a>. It is free to reuse under <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a> with a credit to Knwdle. Found a mistake? Open an issue on <a href="https://github.com/Diivvuu/us-early-decision-2025-26">the repository</a> with a link to the document.</p>
<p>Collected by <a href="https://knwdle.com/us-colleges/data/early-decision-acceptance-rates">Knwdle</a>, which has a version you can sort and search.</p>
</body>
</html>
""")
print(len(rows), higher, third, top['college'], top['ed_share_of_admits_pct'])
