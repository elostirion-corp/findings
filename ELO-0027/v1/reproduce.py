"""Counts how MathArena marked the answers that say 2 to problem 8 of its ArXivMath set of January 2026: python reproduce.py
Its right answer is 2. Version 3 of the paper that the problem was made from (arXiv 2601.04040, 4 September 2026) proves in Theorem 4
that 2 is too small, and says: "the answer is 3". The program does not prove this; it counts the published answers, saved beside it.
It asks no model and needs no package. It ends with an error if a count is not the one written down here."""
import json
import re
import sys
from pathlib import Path

saved = json.loads(Path(__file__).with_name("january-problem-8.json").read_text(encoding="utf-8"))
answers = saved["answers"]


def value(box):
    """What the box says, without the name of the unknown, spaces and signs of layout."""
    return "no box" if box is None else re.sub(r"\\alpha\s*=|\\displaystyle|\\[,;!]|[\s$]", "", box)


two = [a for a in answers if value(a["last_box"]) == "2"]
three = [a for a in answers if value(a["last_box"]) == "3"]
refused = sum(not a["marked_correct"] for a in two)
print("MathArena, ArXivMath of January 2026, problem 8:", len(answers), "published answers")
print("MathArena's right answer:", ", ".join(sorted({a["right_answer"] for a in answers})))
print("answers that say 2, which the paper's version 3 rules out:", len(two))
print("of these, marked incorrect by MathArena:", refused)
print("answers that say 3:", len(three), "| of these, marked correct:", sum(a["marked_correct"] for a in three))
print("all other answers:", len(answers) - len(two) - len(three), "| of these, marked correct:", sum(a["marked_correct"] for a in answers if a not in two and a not in three))
right = sum(a["marked_correct"] for a in answers)
ok = (len(answers), len(two), refused, len(three), right) == (156, 60, 0, 1, 60) and {a["right_answer"] for a in answers} == {"2"}
sys.exit(0 if ok else "not as written down")
