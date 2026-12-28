# ELO-0006: A Treasury bill's yield is worked out on 365 days where the Treasury counts 366

The figures are the investment rate, in percent, of the 26-week Treasury bill 912797FU6, issued on 15 June 2023. The tool's function `get_bond_equivalent_yield` works that rate out from the bill's discount rate and counts 365 days in a year for every bill. Its notes state the 365 as a choice. The Treasury counts 366 when a 29 February falls in the year after the issue date (31 CFR 356, Appendix B, VI.D), also for a bill that matures before that day, as this one did on 14 December 2023. The notes describe the Treasury differently: they say that it takes 366 when the bill is held over a 29 February, and that this changes the result by well under 0.01 of a percentage point. Here it changes it by 0.015. The tool's own table of auctions shows the Treasury's figure.

| CUSIP 912797FU6, a 26-week Treasury bill issued on 15 June 2023: its investment rate, worked out from its discount rate, in percent | |
|:---|---:|
| At the source: [the US Treasury's auction data](https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/od/auctions_query?fields=cusip,security_term,issue_date,maturity_date,high_discnt_rate,high_investment_rate&filter=cusip:eq:912797FU6,issue_date:eq:2023-06-15) | **5.381** |
| What financetoolkit 2.4.5 showed | **5.366** |

Reported to the project on 2026-12-27: https://github.com/JerBouma/FinanceToolkit/issues/1114

## Run it yourself

With Python 3.11 or newer:

```
pip install financetoolkit==2.4.5
python reproduce.py
```

It also works the rate out by the Treasury's rule. It reads the Treasury's rows saved beside it: every bill issued on 15 June 2023, and every bill issued on 13 June 2024, whose following year holds no 29 February. `python reproduce.py --live` asks the Treasury again. Compare what it prints with `output.txt`, and with the source.

## The files

- `reproduce.py`: the program that asks the tool
- `output.txt`: what it printed on 27 December 2026
- `treasury-bills-2026-12-27.json`: what it reads of the source, as saved that day

This version is never changed. A correction is a new one beside it. Where the finding stands today is in [the list](https://github.com/elostirion-corp/findings#readme).
