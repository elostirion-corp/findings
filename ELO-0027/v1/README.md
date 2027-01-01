# ELO-0027: Answers marked correct with a number the paper has since ruled out

In MathArena's ArXivMath set of January 2026, the right answer to problem 8 is given as 2. The problem was made from an early version of a paper that proved 2 as a lower limit and expected 3. Version 3 of the paper, of 4 September 2026, proves that every value below 3 is too small and says that the answer is 3. So the 60 published answers that say 2 are marked correct with a wrong number. That 2 is ruled out rests on the paper's proof and on one of the lab's own, which no mathematician has read yet; that 3 is enough is taken from the paper; the lab could not confirm that step for graphs of small treewidth, and if it failed, the value would be above 3, never 2. Two more right answers in the sets do not hold: in February, problem 14 leaves out an absolute value that the paper has, and 65 answers that are right for the problem as worded, by a proof of the lab's that stands in the report, are marked incorrect; in March, problem 4 says 12 where version 3 of its paper says 24, and no published answer says either. By the lab's recount, with 3 as the right answer in January, 16 averages fall, by up to 4.35 points, and one rises by 1.09; the first place stays, and some places below it change.

| Answers that say 2 to problem 8 of ArXivMath, January 2026 | |
|:---|---:|
| Ruled out by version 3 of the paper: [arXiv 2601.04040](https://arxiv.org/abs/2601.04040v3), Theorem 4 | **60** |
| Marked incorrect by MathArena | **0** |

Reported to the project on 2027-01-01: https://github.com/eth-sri/matharena/issues/55

## Run it yourself

In the folder that holds these files, with Python 3.13 and nothing else:

```
python reproduce.py
```

The program counts the published answers to that one problem, saved beside it from MathArena's [January set](https://huggingface.co/datasets/MathArena/arxivmath-0126_outputs), and asks no model. It does not prove that 2 is wrong: that stands in the paper. The answers are shared under CC BY-SA 4.0, and so is the saved file; it holds each one's row, what its last box says, and its mark. Compare what the program prints with `output.txt`, and with the set.

## The files

- `reproduce.py`: the program that counts the marks
- `output.txt`: what it printed on 1 January 2027
- `january-problem-8.json`: the 156 published answers to the problem, as saved on 27 December 2026

This version is never changed. A correction is a new one beside it. Where the finding stands today is in [the list](https://github.com/elostirion-corp/findings#readme).
