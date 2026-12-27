"""Marks 38 answers with Inspect's math(): python reproduce.py

Each is an answer that MathArena marks right and whose last box holds a chain, such as D=2n^2+3n=n(2n+3).
What stands in that box is marked, then each value of the chain, boxed alone. C is correct, I is incorrect.
31 of the 38 are counted: every value is marked right alone, and none is an approximation. Each value of the 31 is
also settled by exact algebra, without the tool. matharena-chains.json says where the answers are from.
"""
import asyncio
import importlib.metadata
import json
import re
from pathlib import Path

from inspect_ai.model import ModelOutput
from inspect_ai.scorer import Target, math
from inspect_ai.solver import TaskState
from sympy import Rational, expand, log, simplify, sqrt, symbols

d, k, n, q, r, s = symbols("d k n q r s", positive=True)
HALF = Rational(1, 2)
# Each value of the 31, as the models wrote it but for spacing, bracket and fraction sizes, and braces round a
# one-character power, and the same for sympy. The first of a problem is MathArena's right answer.
EXACT = [
    {r"\frac{\ln(2s-r-1)}{\lns}": log(2*s - r - 1) / log(s), r"\frac{\log(2s-r-1)}{\logs}": log(2*s - r - 1) / log(s),
     r"\frac{\log(2s-1-r)}{\logs}": log(2*s - 1 - r) / log(s), r"\log_s(2s-r-1)": log(2*s - r - 1, s), r"\log_s(2s-1-r)": log(2*s - 1 - r, s)},
    {r"\frac{\frac{k}{2}-1}{k-q+1}": (k/2 - 1) / (k - q + 1), r"\frac{k/2-1}{k-q+1}": (k/2 - 1) / (k - q + 1), r"\frac{k-2}{2(k-q+1)}": (k - 2) / (2*(k - q + 1))},
    {r"\frac{1}{\sqrt{3k^4-4k^3+4k^2-2k+1}}": 1 / sqrt(3*k**4 - 4*k**3 + 4*k**2 - 2*k + 1),
     r"\frac{1}{\sqrt{k^4+k^2(k-1)^2+(k^2-k+1)^2}}": 1 / sqrt(k**4 + k**2*(k - 1)**2 + (k**2 - k + 1)**2),
     r"\frac{1}{\sqrt{k^4+(k^2-k+1)^2+(k^2-k)^2}}": 1 / sqrt(k**4 + (k**2 - k + 1)**2 + (k**2 - k)**2)},
    {r"2^{-d}(d+1)^{-1}-4^{-d}": 2**-d * (d + 1)**-1 - 4**-d, r"\frac{1}{(d+1)2^d}-\frac{1}{4^d}": 1 / ((d + 1) * 2**d) - 1 / 4**d,
     r"\frac{1}{2^d(d+1)}-\frac{1}{4^d}": 1 / (2**d * (d + 1)) - 1 / 4**d, r"\frac{2^d-d-1}{(d+1)4^d}": (2**d - d - 1) / ((d + 1) * 4**d),
     r"\frac{2^d-(d+1)}{(d+1)4^d}": (2**d - (d + 1)) / ((d + 1) * 4**d), r"\frac{2^d-d-1}{4^d(d+1)}": (2**d - d - 1) / (4**d * (d + 1))},
    {r"\frac{1}{2}-\frac{1}{2k}": HALF - 1 / (2*k), r"\frac12-\frac{1}{2k}": HALF - 1 / (2*k), r"\frac12-\frac1{2k}": HALF - 1 / (2*k), r"\frac{k-1}{2k}": (k - 1) / (2*k),
     r"\frac{1}{2}(1-\frac{1}{k})": HALF * (1 - 1/k), r"\frac12(1-\frac1k)": HALF * (1 - 1/k)},
    {r"2n^2+3n": 2*n**2 + 3*n, r"n(2n+3)": n * (2*n + 3)},
]


def values(chain):
    """What stands after each top-level equals sign, without the spacing and full stops at its ends."""
    parts, now, depth, k = [], "", 0, 0
    while k < len(chain):
        if chain[k] == "\\":
            now += chain[k:k + 2]
            k += 2
            continue
        depth += (chain[k] in "{([") - (chain[k] in "})]")
        if chain[k] == "=" and depth <= 0:
            parts.append(now)
            now = ""
        else:
            now += chain[k]
        k += 1
    parts.append(now)
    ends = r"(\\[,;:! ]|[.,\s])+$", r"^(\\[,;:! ]|\\displaystyle|\s)+"
    return [re.sub(ends[0], "", re.sub(ends[1], "", p)) for p in parts[1:]]


def settled(value, gold):
    """Whether a value equals the right answer by exact algebra. One that is not in EXACT, as it is written, stops the program."""
    value, gold = [re.sub(r"\^\{(\w)\}", r"^\1", re.sub(r"\\[,;:! ]|\\displaystyle|\\Big|\\left|\\right|\s", "", t).replace("\\dfrac", "\\frac")) for t in (value, gold)]
    problem = next(p for p in EXACT if next(iter(p)) == gold)
    a, b = problem[value], problem[gold]
    if a.is_Pow and b.is_Pow and a.exp == b.exp == -HALF:       # two roots taken the same way are equal where what stands under them is
        return expand(a.base - b.base) == 0
    return simplify(expand(simplify(a - b))) == 0


async def mark(boxed, gold):
    output = ModelOutput.from_content("mockllm/model", "\\boxed{" + boxed + "}")   # mockllm only carries the text
    score = await math()(TaskState("mockllm/model", 1, 1, "", [], output=output), Target(gold))
    return score.value


async def main():
    answers = json.loads((Path(__file__).parent / "matharena-chains.json").read_text(encoding="utf-8"))["answers"]
    print("inspect-ai", importlib.metadata.version("inspect-ai"))
    marked = [0, 0]                     # by MathArena, by math(): every answer
    sound = [0, 0]                      # the same, of the answers whose every value math() marks right alone
    rounded = exact = 0
    for a in answers:
        chain = await mark(a["boxed"], a["gold_answer"])
        parts = values(a["boxed"])
        alone = [await mark(v, a["gold_answer"]) for v in parts]
        marks = [a["correct"], chain == "C"]
        marked = [n + m for n, m in zip(marked, marks)]
        if "\\approx" in a["boxed"]:
            rounded += 1                # an approximation need not equal the right answer
        elif set(alone) == {"C"}:
            sound = [n + m for n, m in zip(sound, marks)]
            exact += all([settled(v, a["gold_answer"]) for v in parts])
        print(f"{a['set'].split('_')[0]} problem {a['problem']}, {a['model']}: the chain {chain}, its values alone {' '.join(alone)}")
    print(f"all {len(answers)}: marked right by MathArena {marked[0]}, by math() {marked[1]}")
    print(f"those with no approximation, whose every value math() marks right alone: marked right by MathArena {sound[0]}, by math() {sound[1]}")
    print(f"of these, every value equals MathArena's right answer by exact algebra: {exact}")
    print(f"the others: {rounded} hold an approximation, {len(answers) - rounded - sound[0]} hold a part that math() does not mark right alone")


asyncio.run(main())
