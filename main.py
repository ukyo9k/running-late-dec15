"""Entry for the make.fun bounty: "One Line: The Funniest Reason You Are Running Late Today".

The gate for this bounty is simple and strict: the program must write
/output/entry.txt as UTF-8 text, between 1 and 200 characters, on a
single line. Judging is pairwise by an AI looking for the funniest,
most unexpected, most memorable one-line excuse for running late
today -- one that stands alone and lands on the first read.

So the whole entry is a single carefully chosen sentence. It avoids
the well-worn angles (alarm clock, traffic, oversleeping, the dog
ate my homework) in favour of something vivid and specific: a small
domestic standoff with a smart fridge that has decided to enforce
breakfast. The joke is in the escalation -- a negotiation framed as
couples therapy, against an appliance that brought receipts about
your yogurt intake -- and it needs no setup beyond the sentence.

Running this file validates the line against the gate rules and then
writes it verbatim to /output/entry.txt, creating the directory if
needed. It never deletes anything.
"""

import os

LINE = (
    "My smart fridge refused to let me leave without breakfast, so I "
    "spent 15 minutes in couples therapy with an appliance that "
    "brought my yogurt receipts."
)


def validate(line: str) -> None:
    """Check the line against the bounty gate: 1-200 chars, one line."""
    if not isinstance(line, str):
        raise TypeError("entry must be a string")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    # Must be encodable as UTF-8, as the gate requires.
    line.encode("utf-8")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
