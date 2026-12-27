"""edgartools: which total liabilities at 2020-12-31 does balance_sheet(as_of=...) show for QuantumScape?
usage: reproduce.py                  the SEC's company facts as they are today
       reproduce.py <companyfacts.json>   a saved copy of them"""
import hashlib, json, platform, sys
from datetime import date

import edgar
from edgar.entity.query import FactQuery

CIK, DAY = 1811414, date(2021, 5, 10)        # the 10-K/A was filed on 2021-05-07

if len(sys.argv) > 1:
    from edgar.entity.parser import EntityFactsParser
    raw = open(sys.argv[1], "rb").read()
    facts, source = EntityFactsParser.parse_company_facts(json.loads(raw)), "saved copy, SHA-256 " + hashlib.sha256(raw).hexdigest()
else:
    edgar.set_identity("Elostirion ceo@elostirion.us")
    facts, source = edgar.Company(CIK).get_facts(), "the SEC's company facts, live"
print("edgartools", edgar.__version__, "| Python", platform.python_version(), "|", source)


def liabilities(**how):
    t = facts.balance_sheet(as_dataframe=True, **how)
    r = t[t.concept == "us-gaap:Liabilities"].iloc[0]
    return f"{r.raw_value:>13,.0f}  at {r.period_end}, from the {r.form_type} filed {r.filing_date}"


print("\nEvery filing in that data that states total liabilities at 2020-12-31, up to 2021-05-17:")
for f in sorted(facts.query().by_concept("us-gaap:Liabilities", exact=True).execute(), key=lambda f: f.filing_date):
    if str(f.period_end) == "2020-12-31" and f.filing_date <= date(2021, 5, 17):
        print(f"  {f.filing_date}  {f.form_type:<7}{f.accession}  {f.numeric_value:>13,.0f}")

print("\nbalance_sheet(as_of=day):")
for d in (6, 7, 10, 16, 17):
    print(f"  2021-05-{d:02}  {liabilities(as_of=date(2021, 5, d))}")

print("\nThe same with filed_by=day as well:")
print(f"  {DAY}  {liabilities(as_of=DAY, filed_by=DAY)}")

b = facts.balance_sheet(periods=1, filed_by=DAY, as_dataframe=True)
print("\nbalance_sheet(periods=1, filed_by=day), which shows the corrected figure:")
print(f"  {DAY}  {b.loc['Liabilities', 'FY 2020']:>13,.0f}")

def snapshot(listed, newest=False):
    q = FactQuery(list(listed), facts._fact_index).by_statement_type("BalanceSheet").as_of(DAY)
    rows = (q.latest_filed_per_period() if newest else q).latest_instant().execute()
    f = next(f for f in rows if f.concept == "us-gaap:Liabilities")
    return f"{f.numeric_value:>13,.0f}  filed {f.filing_date}, {len(rows)} lines"


print("\nWhy: as_of(day).latest_instant(), the query beneath it:")
print(f"  facts in the order listed         {snapshot(facts._facts)}")
print(f"  the same facts, order reversed    {snapshot(facts._facts[::-1])}")
print(f"  with latest_filed_per_period()    {snapshot(facts._facts, newest=True)}")

print("\nWhat a reader sees by default, balance_sheet(as_of=day):")
print(facts.balance_sheet(as_of=DAY))
