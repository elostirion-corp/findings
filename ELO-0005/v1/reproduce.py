"""Asks MathArena's own marker about 18 answers that MathArena marks incorrect: python reproduce.py

First put MathArena's code beside this file, at the commit that was asked:
    git clone https://github.com/eth-sri/matharena
    git -C matharena checkout d98156fa67822629b7554faabeeea5682f4ad0ca

The 18 were picked, not drawn: answers published as incorrect in which the marker reads a letter before a bracket as a function,
and whose last value equals MathArena's right answer, which is settled here by exact algebra. So that none of them is marked
correct is how they were found, and no rate. What is compared is the same value in another answer of the same set, which
MathArena marks correct. Here each answer is marked by the code above as it is written, and once more with a \\cdot between the
letter and the bracket that follows it. The answers they are compared with are marked by it too, and it refuses them as well:
why the same value is marked both ways, the sets do not say.
matharena-answers.json says where the answers are from.
"""
import hashlib
import importlib.metadata
import json
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from sympy import Rational, binomial, expand, simplify, symbols

HERE = Path(__file__).resolve().parent
CODE = {"parser.py": "0454fcd3a12b969a21cc31f0cc13af0f170a3941b1c3ecee89aef27b22d86b04",
        "parse_manual.py": "8858daf09f0b8fda2326853874db13fe32d03b506464edcd8f96215db59a3936"}   # both in src/matharena there, by SHA-256
N, D, g, n, q, r, s = symbols("N D gamma n q r s", positive=True)
# Each last value, without spacing and with one form of bracket and fraction, and the same for sympy. The first of a problem is
# MathArena's right answer.
EXACT = [
    {r"(\gamma-3)s": (g - 3) * s, r"s(\gamma-3)": s * (g - 3)},
    {r"\binom{N+1}{3}": expand(binomial(N + 1, 3), func=True), r"\frac{(N-1)N(N+1)}{6}": Rational(1, 6) * (N - 1) * N * (N + 1),
     r"\frac{N(N^2-1)}{6}": Rational(1, 6) * N * (N**2 - 1), r"\frac{N(N-1)(N+1)}{6}": Rational(1, 6) * N * (N - 1) * (N + 1)},
    {r"q^{(r-1)D}": q**((r - 1) * D), r"q^{D(r-1)}": q**(D * (r - 1))},
    {r"n(2^{n-1}-1)+1": n * (2**(n - 1) - 1) + 1, r"n2^{n-1}-n+1": n * 2**(n - 1) - n + 1},
]
LETTER = re.compile(r"(?<![a-zA-Z\\_])([a-zA-Z])((?:\\,|\\bigl|\\left|\s)*)\(")   # one letter, and the bracket right after it


def last(box):
    """What stands after the last equals sign that is in no brace, without spacing, a closing full stop and the condition n >= 2, which the question sets too.
    A \\cdot goes too, but not before a sign: there it is a product with what follows."""
    t = re.sub(r"\\quad\s*\(n\s*\\ge\s*2\)$", "", box)
    t = re.sub(r"\\(left|right|bigl|bigr|cdot(?!(\\[,;:! ]|\s)*[-+])|[,;:! ])|\s", "", t.replace("\\dfrac", "\\frac").replace("\\dbinom", "\\binom")).rstrip(".")
    depth = at = 0
    for k, c in enumerate(t):
        depth += (c == "{") - (c == "}")
        if c == "=" and depth == 0:
            at = k + 1
    return t[at:]


def settled(box, gold):
    """Whether the last value equals the right answer by exact algebra. A value that is not in EXACT, as it is written, stops the program."""
    problem = next(p for p in EXACT if next(iter(p)) == last(gold))
    a, b = problem[last(box)], problem[last(gold)]
    return simplify(expand(a - b)) == 0


def one_mark(box, gold):
    """Run in a process of its own, since the marker tries random numbers and at times does not end."""
    sys.path.insert(0, str(HERE / "matharena" / "src"))
    from loguru import logger
    logger.remove()
    said = []
    logger.add(lambda message: said.append(str(message)))   # what the marker says beside its mark: a warning, or an error it passes over
    from sympy.core.function import AppliedUndef
    from matharena.parser import check_answers, extract_answer, parse_answer
    answer, right = extract_answer("\\boxed{" + box + "}")[0], parse_answer(gold)[0]
    read = [sorted({str(f.func) for f in x.atoms(AppliedUndef)}) if hasattr(x, "atoms") else [] for x in (answer, right)]
    correct = bool(check_answers(answer, right))
    print(json.dumps([correct, *read, len(said) + (answer is None) + (right is None)]))


def mark(box, gold):
    """What the marker says, the letters it reads as functions in the answer and in the right answer, and how often it warned or read nothing."""
    for _ in range(6):
        try:
            p = subprocess.run([sys.executable, __file__, "--one", box, gold], capture_output=True, text=True, encoding="utf-8", timeout=20)
        except subprocess.TimeoutExpired:
            continue
        if p.returncode:
            sys.exit(p.stderr)
        return json.loads(p.stdout.splitlines()[-1])
    sys.exit(f"the marker did not end in six tries: {box}")


def ask(a):
    box, gold = a["last_box"], a["gold_answer"]
    said, in_answer, in_right, warned = mark(box, gold)
    dotted = mark(LETTER.sub(r"\1 \\cdot \2(", box) if in_answer else box, LETTER.sub(r"\1 \\cdot \2(", gold) if in_right else gold)
    return said, in_answer, in_right, dotted[0], warned + dotted[3]


def main():
    code = HERE / "matharena" / "src" / "matharena"
    for name, sha in CODE.items():
        if not (code / name).is_file() or hashlib.sha256((code / name).read_bytes().replace(b"\r\n", b"\n")).hexdigest() != sha:
            sys.exit(f"MathArena's {name} at the commit named above is not in {code}\n{__doc__}")
    answers = json.loads((HERE / "matharena-answers.json").read_text(encoding="utf-8"))["answers"]
    if len({(a["set"], a["row"]) for a in answers}) != len(answers):
        sys.exit("an answer stands twice in matharena-answers.json")
    print("MathArena's marker at d98156f, with sympy", importlib.metadata.version("sympy"), "and antlr4-python3-runtime", importlib.metadata.version("antlr4-python3-runtime"))
    with ThreadPoolExecutor(4) as pool:
        asked = list(pool.map(ask, answers))
        others = {(a["set"], a["same_value"]["row"]): (a["same_value"]["last_box"], a["gold_answer"]) for a in answers}
        there = list(pool.map(lambda x: mark(*x), others.values()))
    total = dict.fromkeys(("equal", "twin", "published", "now", "dotted", "answer", "right", "warned"), 0)
    for a, (said, in_answer, in_right, dotted, warned) in zip(answers, asked):
        twin = a["same_value"]
        equal = settled(a["last_box"], a["gold_answer"])
        same = twin["row"] != a["row"] and last(twin["last_box"]) == last(a["last_box"])
        for k, v in zip(total, (equal, same and twin["correct"], a["correct"], said, dotted, bool(in_answer), bool(in_right), warned)):
            total[k] += v
        where = " and ".join([f"{', '.join(in_answer)} in the answer"] * bool(in_answer) + [f"{', '.join(in_right)} in the right answer"] * bool(in_right))
        word = lambda v: "correct" if v else "incorrect"
        print(f"{a['set'].split('_')[0]} problem {a['problem']}, row {a['row']}, {a['model']}: published {word(a['correct'])}, marked {word(said)}; "
              f"read as a function: {where or 'nothing'}; with \\cdot {word(dotted)}; {'the same' if same else 'ANOTHER'} value in row {twin['row']}: published {word(twin['correct'])}")
    print(f"the last value equals MathArena's right answer by exact algebra: {total['equal']}")
    print(f"the same value is marked correct by MathArena in another row of the set: {total['twin']} (paired with {len(others)} rows)")
    print(f"these answers are marked correct by MathArena, as published: {total['published']}")
    print(f"by its marker at the commit above: {total['now']}, and with the \\cdot: {total['dotted']}")
    print(f"of those {len(others)} rows, marked correct by its marker at the commit above: {sum(x[0] for x in there)}")
    print(f"a letter before a bracket is read as a function in the answer: {total['answer']}, in the right answer: {total['right']}")
    print(f"times the marker warned or read nothing: {total['warned'] + sum(x[3] for x in there)}")


if __name__ == "__main__":
    if sys.argv[1:2] == ["--one"]:
        one_mark(*sys.argv[2:])
    else:
        main()
