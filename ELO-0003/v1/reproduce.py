"""Question 0003. Index ratios of one TIPS and one reference CPI, against what the US Treasury published.

python reproduce.py            the Treasury's rows saved beside this file
python reproduce.py live       the rows as FiscalData gives them today
"""
import json
import sys
import urllib.request
from datetime import date
from decimal import ROUND_DOWN, ROUND_HALF_UP, Decimal
from importlib.metadata import version
from pathlib import Path

import pandas as pd
from financetoolkit.fixedincome import get_index_ratio, get_reference_cpi

API = "https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/od/"
SAVED = Path(__file__).with_name("treasury-rows-2026-12-26.json")
CUSIP = "912810FD5"
DAYS = ["2026-09-01", "2026-09-11", "2026-09-12", "2026-11-12"]
CPI_DAYS = ["2026-08-01", "2026-08-02", "2026-09-01"]


def fetch(table, query):
    request = urllib.request.Request(API + table + "?" + query, headers={"User-Agent": "research-client"})
    return json.load(urllib.request.urlopen(request, timeout=60))["data"]


if sys.argv[1:] == ["live"]:
    days = ",".join(sorted({*DAYS, *CPI_DAYS}))
    source = {
        "detail": fetch("tips_cpi_data_detail", f"filter=cusip:eq:{CUSIP},index_date:in:({days})&sort=index_date"),
        "summary": fetch("tips_cpi_data_summary", f"filter=cusip:eq:{CUSIP}"),
    }
    if not SAVED.exists():
        SAVED.write_text(json.dumps(source, indent=1) + "\n", encoding="utf-8", newline="\n")
else:
    source = json.loads(SAVED.read_text(encoding="utf-8"))
print("rows:", "live" if sys.argv[1:] else SAVED.name)
print("financetoolkit", version("financetoolkit"), "| pandas", pd.__version__, "| Python", sys.version.split()[0])

rows = {row["index_date"]: row for row in source["detail"]}
dated = source["summary"][0]["ref_cpi_on_dated_date"]
print(f"CUSIP {CUSIP}, reference CPI on its dated date {source['summary'][0]['dated_date']}: {dated}")
for day in DAYS:
    reference, published = rows[day]["ref_cpi"], rows[day]["index_ratio"]
    six = (Decimal(reference) / Decimal(dated)).quantize(Decimal("0.000001"), ROUND_DOWN)
    five = six.quantize(Decimal("0.00001"), ROUND_HALF_UP)
    package = get_index_ratio(float(reference), float(dated))
    print(f"  {day}  reference CPI {reference}  cut to six {six}  rounded {five}  Treasury {published}  get_index_ratio {package:.5f}  {'same' if f'{package:.5f}' == published else 'DIFFERS'}")

# The reference CPI of the first of a month is the CPI of the third month before.
cpi = pd.Series({pd.Period("2026-05", "M"): float(rows["2026-08-01"]["ref_cpi"]), pd.Period("2026-06", "M"): float(rows["2026-09-01"]["ref_cpi"])})
package = get_reference_cpi(cpi, date(2026, 8, 2))
published = rows["2026-08-02"]["ref_cpi"]
print(f"Reference CPI of 2026-08-02 from the CPI of May {cpi.iloc[0]} and June {cpi.iloc[1]}: Treasury {published}  get_reference_cpi {package:.5f}  {'same' if f'{package:.5f}' == published else 'DIFFERS'}")
