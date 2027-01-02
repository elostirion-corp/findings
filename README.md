# Findings

Wrong figures that [Elostirion](https://elostirion.us) found in public data and code, each with the program that shows it, what that program printed, and the source to compare it with.

**Quantitative data and code**

| Finding | Project | At the source | The tool showed | Where it stands |
|:---|:---|---:|---:|:---|
| **[A balance sheet asked for as of a day leaves out the amended filing](ELO-0001/v1)**<br>QuantumScape's total liabilities at 31 December 2020, asked for as of 10 May 2021 | [edgartools](https://github.com/dgunning/edgartools) | [713,293,000&nbsp;USD](https://www.sec.gov/Archives/edgar/data/1811414/000156459021025287/0001564590-21-025287-index.htm) | 23,594,000&nbsp;USD | [Fixed by the project](https://github.com/dgunning/edgartools/issues/2257) |
| **[An inflation bond's index ratio ends one unit below the Treasury's](ELO-0003/v1)**<br>CUSIP 912810FD5, index ratio of 11 September 2026 | [FinanceToolkit](https://github.com/JerBouma/FinanceToolkit) | [2.06468](https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/od/tips_cpi_data_detail?fields=cusip,index_date,ref_cpi,index_ratio&filter=cusip:eq:912810FD5,index_date:eq:2026-09-11) | 2.06467 | [Fixed by Elostirion, merged by the project](https://github.com/JerBouma/FinanceToolkit/pull/1106) |
| **[A Treasury bill's yield is worked out on 365 days where the Treasury counts 366](ELO-0006/v1)**<br>CUSIP 912797FU6, a 26-week Treasury bill issued on 15 June 2023: its investment rate, worked out from its discount rate, in percent | [FinanceToolkit](https://github.com/JerBouma/FinanceToolkit) | [5.381](https://api.fiscaldata.treasury.gov/services/api/fiscal_service/v1/accounting/od/auctions_query?fields=cusip,security_term,issue_date,maturity_date,high_discnt_rate,high_investment_rate&filter=cusip:eq:912797FU6,issue_date:eq:2023-06-15) | 5.366 | [Fixed by the project](https://github.com/JerBouma/FinanceToolkit/issues/1114) |

**AI evaluation**

| Finding | Project | At the source | The tool showed | Where it stands |
|:---|:---|---:|---:|:---|
| **[A right answer written in two equal forms can be marked wrong](ELO-0004/v1)**<br>Answers whose last box holds a chain a = b = c, each value marked right alone, ArXivMath, January and February 2026 | [inspect_ai](https://github.com/UKGovernmentBEIS/inspect_ai) | [31](https://huggingface.co/datasets?author=MathArena&search=arxivmath-0) | 0 | [Deferred by the project](https://github.com/UKGovernmentBEIS/inspect_ai/issues/7641) |
| **[Right answers marked wrong: a product is read as a function](ELO-0005/v1)**<br>Answers whose last value MathArena marks right in another row of the same set, ArXivMath, April to June 2026 | [matharena](https://github.com/eth-sri/matharena) | [18](https://huggingface.co/datasets?author=MathArena&search=arxivmath-0) | 0 | [Confirmed by the project](https://github.com/eth-sri/matharena/issues/54) |
| **[A wrong answer can get full marks when the right one is not read](ELO-0008/v1)**<br>The mark, from 0.0 to 1.0, of one real answer that leaves out two solutions, SYNTHETIC-1, vfm_423001_8ImZfIX7 | [verifiers](https://github.com/PrimeIntellect-ai/verifiers) | [0.0](https://huggingface.co/datasets/PrimeIntellect/SYNTHETIC-1) | 1.0 | [Reported, waiting](https://github.com/PrimeIntellect-ai/verifiers/issues/3616) |
| **[Answers marked correct with a number the paper has since ruled out](ELO-0027/v1)**<br>Answers of 2 to problem 8, ArXivMath, January 2026, which [the paper](https://arxiv.org/abs/2601.04040v3) rules out: how many there are, and how many MathArena marked incorrect before the report | [matharena](https://github.com/eth-sri/matharena) | [60](https://huggingface.co/datasets/MathArena/arxivmath-0126_outputs/tree/63571d92cc8ee1313d359bffb5d7dd119d97e793) | 0 | [Fixed by the project](https://github.com/eth-sri/matharena/issues/55) |

## Check one yourself

Open its folder and read its `README.md`: the two figures, and the lines to install and run it. Then compare what you see with `output.txt` and with the source.

## How it is laid out

One folder for each finding, by its number, and in it one for each version: `v1`, then `v2`. A version is never changed: a correction is a new one beside it. `SHA256SUMS` holds the SHA-256 of every file.

## If we are wrong

[Open an issue](https://github.com/elostirion-corp/findings/issues/new) and name the finding and the source. A finding that proves wrong is marked withdrawn, with the reason, and stays in the list.

<sub>Elostirion Corporation, a Delaware corporation, answers for every report it sends. The programs of the projects named here belong to their owners.</sub>
