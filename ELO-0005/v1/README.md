# ELO-0005: Right answers marked wrong: a product is read as a function

MathArena's marker can read a letter before a bracket as a function: in `s(\gamma-3)`, a product, it takes `s` for a function. The mark can then be wrong, with no error. In its ArXivMath sets of April, May and June 2026, 18 answers are marked incorrect though their last value equals MathArena's right answer by exact algebra, and its marker at commit d98156f reads a product so in them: in 14 in the answer, in 4 in MathArena's right answer. They were picked for this, so 18 is a count of rows and no rate. The same values stand in other rows of the same sets, marked correct; the program compares with 6 of them, and that marker refuses those 6 as well. Why the same value is marked both ways, the sets do not say. The marker calls all 18 correct once a `\cdot` stands between the letter and the bracket. The report lists eight more right answers marked incorrect, in which no letter is read so.

| Answers whose last value MathArena marks right in another row of the same set, ArXivMath, April to June 2026 | |
|:---|---:|
| At the source: [MathArena's own marks of the same values, in its sets of April, May and June 2026](https://huggingface.co/datasets?author=MathArena&search=arxivmath-0) | **18** |
| What MathArena at d98156f showed | **0** |

Reported to the project on 2026-12-27: https://github.com/eth-sri/matharena/issues/54

## Run it yourself

In the folder that holds these files, with Python 3.13:

```
git clone https://github.com/eth-sri/matharena
git -C matharena checkout d98156fa67822629b7554faabeeea5682f4ad0ca
pip install sympy==1.14.0 antlr4-python3-runtime==4.11.1 loguru==0.8.0 regex==2026.12.28
python reproduce.py
```

The program reads what the answers hold in their last box, saved beside it from the sets of [April](https://huggingface.co/datasets/MathArena/arxivmath-0426_outputs), [May](https://huggingface.co/datasets/MathArena/arxivmath-0526_outputs) and [June 2026](https://huggingface.co/datasets/MathArena/arxivmath-0626_outputs), and asks no model. The answers are shared under CC BY-SA 4.0; the file names each one's set and row. Compare what it prints with `output.txt`, and with the source.

## The files

- `reproduce.py`: the program that asks the tool
- `output.txt`: what it printed on 27 December 2026
- `matharena-answers.json`: what it reads of the source, as saved that day

This version is never changed. A correction is a new one beside it. Where the finding stands today is in [the list](https://github.com/elostirion-corp/findings#readme).
