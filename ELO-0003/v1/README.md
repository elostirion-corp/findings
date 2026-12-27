# ELO-0003: An inflation bond's index ratio ends one unit below the Treasury's

The Treasury cuts to six decimals, then rounds to five. When the sixth decimal is a 5, `get_index_ratio` can round down where the Treasury rounds up.

| CUSIP 912810FD5, index ratio of 11 September 2026 | |
|:---|---:|
| At the source: [the US Treasury's TIPS and CPI data](https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/od/tips_cpi_data_detail?fields=cusip,index_date,ref_cpi,index_ratio&filter=cusip:eq:912810FD5,index_date:eq:2026-09-11) | **2.06468** |
| What financetoolkit 2.4.5 showed | **2.06467** |

Reported to the project on 2026-12-27: https://github.com/JerBouma/FinanceToolkit/issues/1091

## Run it yourself

With Python 3.11 or newer:

```
pip install financetoolkit==2.4.5 pandas==3.1.2
python reproduce.py
```

It reads the Treasury's rows saved beside it. `python reproduce.py live` asks the Treasury again. Compare what it prints with `output.txt`, and with the source.

## The files

- `reproduce.py`: the program that asks the tool
- `output.txt`: what it printed on 26 December 2026
- `treasury-rows-2026-12-26.json`: the source's rows it reads, as saved that day

This version is never changed. A correction is a new one beside it. Where the finding stands today is in [the list](https://github.com/elostirion-corp/findings#readme).
