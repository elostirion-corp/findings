"""The investment rate of every Treasury bill issued on two days: as the Treasury published it, by the Treasury's own rule, and as financetoolkit gives it.
    python reproduce.py          the Treasury's rows as saved beside this file
    python reproduce.py --live   the same rows, fetched now
It ends with an error if the rows are not these eight bills, if the rule does not give the Treasury's figure, or if financetoolkit gives another figure than in output.txt."""
import json
import sys
import urllib.parse
import urllib.request
from datetime import date
from decimal import ROUND_HALF_UP, Decimal
from importlib.metadata import version
from pathlib import Path

from financetoolkit.fixedincome.bonds.bond_model import get_bond_equivalent_yield

# What financetoolkit 2.4.5 gives, in percent, by the bill's issue date and CUSIP.
TOOL = {
    "2023-06-15": {"912796Y29": "5.120", "912796CQ0": "5.290", "912797FU6": "5.366", "912797FS1": "5.193"},
    "2024-06-13": {"912797JT5": "5.376", "912797KK2": "5.395", "912797LP0": "5.377", "912797LN5": "5.177"},
}
FIELDS = "cusip,security_term,issue_date,maturity_date,high_discnt_rate,high_investment_rate,price_per100"
URL = "https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/od/auctions_query?" + urllib.parse.urlencode(
    {"fields": FIELDS, "filter": f"security_type:eq:Bill,issue_date:in:({','.join(TOOL)})", "sort": "issue_date,maturity_date"})


def rounded(x, places):
    return Decimal(x).quantize(Decimal(1).scaleb(-places), ROUND_HALF_UP)


def by_the_rule(discount_rate, days, year):
    """31 CFR 356, Appendix B, VI.A for the price and VI.D for the investment rate, in percent. `year` is the rule's y: the days from the issue date to the same date one year on."""
    price = rounded(100 * (1 - discount_rate / 100 * days / 360), 6)
    if 2 * days <= year:
        return rounded((100 - price) / price * year / days * 100, 3)
    a, b, c = Decimal(days) / (2 * year) - Decimal("0.25"), Decimal(days) / year, (price - 100) / price
    return rounded((-b + (b * b - 4 * a * c).sqrt()) / (2 * a) * 100, 3)


if sys.argv[1:] == ["--live"]:
    with urllib.request.urlopen(URL, timeout=30) as answer:
        rows = json.load(answer)["data"]
else:
    rows = json.loads(Path(__file__).with_name("treasury-bills-2026-12-27.json").read_text(encoding="utf-8"))["data"]
if sorted((r["issue_date"], r["cusip"]) for r in rows) != sorted((day, cusip) for day in TOOL for cusip in TOOL[day]):
    sys.exit("these are not the eight bills")

print("financetoolkit", version("financetoolkit"))
wrong, off = 0, dict.fromkeys(TOOL, 0)
for r in rows:
    issued, due = date.fromisoformat(r["issue_date"]), date.fromisoformat(r["maturity_date"])
    days, year = (due - issued).days, (issued.replace(year=issued.year + 1) - issued).days
    discount = Decimal(r["high_discnt_rate"])
    published = rounded(r["high_investment_rate"], 3)
    rule = by_the_rule(discount, days, year)
    tool = rounded(repr(float(get_bond_equivalent_yield(float(discount) / 100, days) * 100)), 3)
    off[r["issue_date"]] += tool != published
    wrong += rule != published or str(tool) != TOOL[r["issue_date"]][r["cusip"]]
    print(f"{r['cusip']} {r['security_term']:<7} issued {issued}, due {due}, {days:>3} days; a year from the issue date has {year} days | discount rate {rounded(discount, 3)} | "
          f"Treasury {published} | by the Treasury's rule {rule} | financetoolkit {tool} | difference {tool - published}")
for day, n in off.items():
    print(f"issued {day}: 4 bills, financetoolkit differs from the Treasury on {n}")
sys.exit(f"{wrong} not as in output.txt" if wrong else 0)
