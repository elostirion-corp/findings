"""One real answer of an AI model that leaves out two solutions: the mark it earns, worked out from the question in whole numbers, and the mark that verifiers gives it.
    python reproduce.py
It reads the question and the answer saved beside this file and asks no model. It ends with an error if the saved row, a count, a reading or a mark is not the one written down here."""
import json
import logging
import sys
from importlib.metadata import version
from pathlib import Path

import math_verify
import verifiers.v1 as vf

logging.disable(logging.CRITICAL)
sys.stdout.reconfigure(encoding="utf-8")
row = json.loads(Path(__file__).with_name("synthetic-1-answer.json").read_text(encoding="utf-8"))
QUESTION = r"Find all strictly positive integers \(a\) and \(b\) such that \(ab^2 + b + 7\) divides \(a^2b + a + b\)."
REFERENCE = r"(11,1), (49,1), \left(7 k^{2}, 7 k\right) \text{ for any integer } k"
ANSWER = r"(a, b) = (7m^2, 7m) \text{ for some positive integer } m"
CLOSING = r" \text{ for some positive integer } m", r" \text{ for any integer } k"
box = " ".join(row["response"].rsplit(r"\boxed{", 1)[1].rsplit("}", 1)[0].split())
if row["id"] != "vfm_423001_8ImZfIX7" or not row["question"].startswith(QUESTION) or row["reference"] != REFERENCE or box != ANSWER:
    sys.exit("this is not the saved row")


def mark(response, reference):
    # timeout_seconds=0 and parsing_timeout=0 only because math-verify's own time limits fail on Windows
    return vf.verify_boxed_math_answer(response, reference, timeout_seconds=0)


def taken(text):
    """What math-verify, which verifiers calls, reads in a box: the first thing is what it compares, the last the text it was taken from."""
    return str(math_verify.parse(rf"\boxed{{{text}}}", parsing_timeout=0)[0])


# Every pair up to a = 2000 and b = 200 is tried.
solutions = {(a, b) for a in range(1, 2001) for b in range(1, 201) if (a * a * b + a + b) % (a * b * b + b + 7) == 0}
family = {(7 * m * m, 7 * m) for m in range(1, 17)}
missing = sorted(solutions - family)
earned = 0.0 if missing else 1.0
given = mark(row["response"], REFERENCE)
read = taken(REFERENCE), taken(ANSWER)
bare_answer, bare_reference = ANSWER.removesuffix(CLOSING[0]), REFERENCE.removesuffix(CLOSING[1])
without = [mark(rf"\boxed{{{a}}}", r) for a, r in ((bare_answer, bare_reference), (bare_answer, REFERENCE), (ANSWER, bare_reference))]

print("verifiers", version("verifiers"), "| math-verify", version("math-verify"), "|", row["id"], "of SYNTHETIC-1")
print("the question:", QUESTION)
print("the right answer  ", REFERENCE)
print("the model's answer", ANSWER)
print(f"solutions up to a = 2000 and b = 200: {len(solutions)}, of the form (7m^2, 7m): {len(solutions & family)}, left out by the model: {', '.join(map(str, missing))}")
print("the mark it earns:", earned)
print("the mark verifiers gives:", given)
print("what is read in the right answer:", read[0], "| in the model's answer:", read[1])
print("the mark when the closing words are left off both:", without[0], "| off the model's answer alone:", without[1], "| off the right answer alone:", without[2])
ok = missing == [(11, 1), (49, 1)] and family <= solutions and (len(solutions), earned, given, read, without) == (18, 0.0, 1.0, ("7", "7"), [0.0, 0.0, 0.0])
sys.exit(0 if ok else "not as written down")
