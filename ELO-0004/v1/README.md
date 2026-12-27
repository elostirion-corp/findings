# ELO-0004: A right answer written in two equal forms can be marked wrong

Models sometimes close an answer with its value in two equal forms, such as `D=2n^2+3n=n(2n+3)`. `math()` can mark such an answer incorrect, with no error, though it marks each form correct when it stands alone. Of the answers that MathArena marks right in its ArXivMath sets of January and February 2026, 38 hold such a chain in their last box, and `math()` marks none of the 38 right. The 31 counted here leave out 3 with an approximation and 4 with a part that `math()` does not mark right alone. Each value of the 31 equals MathArena's right answer by exact algebra.

| Answers whose last box holds a chain a = b = c, each value marked right alone, ArXivMath, January and February 2026 | |
|:---|---:|
| At the source: [MathArena's own marks, in its sets of January and February 2026](https://huggingface.co/datasets?author=MathArena&search=arxivmath-0) | **31** |
| What inspect-ai 0.3.298 showed | **0** |

Reported to the project on 2026-12-27: https://github.com/UKGovernmentBEIS/inspect_ai/issues/7641

## Run it yourself

With Python 3.11 or newer:

```
pip install inspect-ai==0.3.298 latex2sympy2-extended==1.11.0 sympy==1.14.0 antlr4-python3-runtime==4.13.2
python reproduce.py
```

It reads what MathArena's answers hold in their last box, saved beside it from the sets of [January](https://huggingface.co/datasets/MathArena/arxivmath-0126_outputs) and [February 2026](https://huggingface.co/datasets/MathArena/arxivmath-0226_outputs), and asks no model. The answers are shared under CC BY-SA 4.0; the file names each one's set and row. Compare what it prints with `output.txt`, and with the source.

## The files

- `reproduce.py`: the program that asks the tool
- `output.txt`: what it printed on 27 December 2026
- `matharena-chains.json`: what it reads of the source, as saved that day

This version is never changed. A correction is a new one beside it. Where the finding stands today is in [the list](https://github.com/elostirion-corp/findings#readme).
