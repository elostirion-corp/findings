# ELO-0008: A wrong answer can get full marks when the right one is not read

The tool's function `verify_boxed_math_answer` compares the last box of a model's answer with the right answer and gives 1.0 for a match. Where it cannot read the LaTeX in a box, it can take a plain number that stands in it instead, with no error. The question here asks for all strictly positive integers a and b such that ab² + b + 7 divides a²b + a + b. A model's real answer, from the public set SYNTHETIC-1, gives the pairs of the form (7m², 7m) and leaves out (11, 1) and (49, 1), which the right answer names. Both solve it: 133 / 19 = 7 and 2451 / 57 = 43. The closing words, "for some positive integer m" and "for any integer k", keep both sides from being read. The tool takes 7 from each, and the two match. With the closing words left off either side, or both, it gives 0.0. The 1.0 is from our own run of the tool; the score that SYNTHETIC-1 itself holds for this answer is 0.0. This is one answer and supports no rate. SYNTHETIC-1 is not the set that Prime Intellect's environment `math_env` uses by default; the report shows the same fault on a right answer of that set, with answers written for the report.

| The mark, from 0.0 to 1.0, of one real answer that leaves out two solutions, SYNTHETIC-1, vfm_423001_8ImZfIX7 | |
|:---|---:|
| At the source: [the question, from SYNTHETIC-1, worked out in whole numbers](https://huggingface.co/datasets/PrimeIntellect/SYNTHETIC-1) | **0.0** |
| What verifiers 0.5.2 showed | **1.0** |

Reported to the project on 2026-12-28: https://github.com/PrimeIntellect-ai/verifiers/issues/3616

## Run it yourself

With Python 3.13:

```
pip install verifiers==0.5.2 math-verify==0.9.0 latex2sympy2_extended==1.11.0 sympy==1.14.0 antlr4-python3-runtime==4.13.2
python reproduce.py
```

It reads the question, the right answer and the model's answer, saved beside it from [SYNTHETIC-1](https://huggingface.co/datasets/PrimeIntellect/SYNTHETIC-1), and asks no model. The set is shared under Apache-2.0; the file names the row and what was cut. Compare what it prints with `output.txt`, and with the source.

## The files

- `reproduce.py`: the program that asks the tool
- `output.txt`: what it printed on 28 December 2026
- `synthetic-1-answer.json`: what it reads of the source, as saved that day

This version is never changed. A correction is a new one beside it. Where the finding stands today is in [the list](https://github.com/elostirion-corp/findings#readme).
