"""One Star, Five Stars for the Food -- make.fun entry.

Writes one sentence -- an alien tourist's one-star review of Earth
that still compliments the food -- to /output/entry.txt. Python
stdlib only, deterministic, no network, no model calls. The sealed
scorer requires UTF-8 text of 1-200 characters, not only whitespace;
that gate, plus the one-sentence rule, is checked here before
anything is written.
"""
import os
import re
import sys

TEMPLATE = "{rating} for {planet}: {grievance}, yet somehow {food} made the whole trip worth it."

SLOTS = {
    "rating": "One star",
    "planet": "Earth",
    "grievance": "the locals queue for hours to stare at a glowing rectangle",
    "food": "the noodles at the night market",
}

MIN_LEN = 1
MAX_LEN = 200
SENTENCE_END = re.compile(r"[.!?]")


def build_text():
    """Fill the review template with its named slots."""
    return TEMPLATE.format(**SLOTS)


def validate(text):
    """Return a list of gate failures (empty list means the text passes)."""
    errors = []
    if not MIN_LEN <= len(text) <= MAX_LEN:
        errors.append("length %d outside %d-%d" % (len(text), MIN_LEN, MAX_LEN))
    if not text.strip():
        errors.append("text is only whitespace")
    if "\n" in text or "\r" in text:
        errors.append("text must be a single line, no line breaks")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        errors.append("not UTF-8: %s" % exc)
    ends = SENTENCE_END.findall(text)
    if len(ends) != 1 or not text.rstrip().endswith((".", "!", "?")):
        errors.append("must be exactly one sentence")
    return errors


def main():
    text = build_text()
    errors = validate(text)
    if errors:
        print("gate failed: " + "; ".join(errors), file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
