# ELO-0001: A balance sheet asked for as of a day leaves out the amended filing

QuantumScape filed a corrected annual report on 7 May 2021. Asked three days later, `balance_sheet(as_of=...)` still shows the figure of the first one.

| QuantumScape's total liabilities at 31 December 2020, asked for as of 10 May 2021 | |
|:---|---:|
| At the source: [the corrected annual report, filed with the SEC](https://www.sec.gov/Archives/edgar/data/1811414/000156459021025287/0001564590-21-025287-index.htm) | **713,293,000 USD** |
| What edgartools 6.8.0 showed | **23,594,000 USD** |

Reported to the project on 2026-12-27: https://github.com/dgunning/edgartools/issues/2257

## Run it yourself

With Python 3.11 or newer:

```
pip install edgartools==6.8.0
python reproduce.py
```

It names the lab to the SEC on its line 17: put your own name and email address there before you run it. Compare what it prints with `output.txt`, and with the source.

## The files

- `reproduce.py`: the program that asks the tool
- `output.txt`: what it printed on 25 December 2026

This version is never changed. A correction is a new one beside it. Where the finding stands today is in [the list](https://github.com/elostirion-corp/findings#readme).
