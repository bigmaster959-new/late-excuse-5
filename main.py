"""A single excuse, polished until it sounds sendable.

First pass at the line, before I started arguing with myself:

    Sorry I'm late — my cat fell asleep on my only clean shirt,
    and I couldn't bring myself to wake the supervisor.

It has a picture and a culprit, but cat-on-clothes is well
trodden ground, and "supervisor" does most of the work.

Second pass, swapping the cat for a machine with authority:

    Sorry I'm late — the self-checkout accused me of stealing
    a banana I'd already paid for, and I had to win my trial.

Funnier, and anyone who has heard "unexpected item" feels it.
But a trial I "had to win" sounds written, not sent, and a
boss might reasonably ask why a banana needed a defence.

Also culled on the way: a spider webbing the doorway overnight
(sweet, but nobody is really delayed by it), and getting ready
early then sitting down in my coat "for one minute" (true, but
it is just oversleeping in a nicer outfit).

Final pass keeps the shame and drops the machinery. Waving back
at a stranger who was never waving at you is a five-second
mistake with a five-minute recovery, everyone has done it, and
the detour is exactly the kind of thing a real person confesses
because inventing it would be a stranger choice than living it.
"""

import os
import sys

# The gate allows 1 to 140 characters of UTF-8, one line only.
CAP = 140
DESTINATION = "/output/entry.txt"

LINE = (
    "Sorry I'm late — I waved back at someone who wasn't waving at me, "
    "so I took the long way round to avoid explaining myself."
)


def validate(text):
    """Refuse anything the gate would refuse, before writing."""
    if not text or not text.strip():
        raise ValueError("blank excuse")
    if len(text) > CAP:
        raise ValueError(f"{len(text)} characters, cap is {CAP}")
    if "\n" in text or "\r" in text:
        raise ValueError("the excuse must stay on one line")
    text.encode("utf-8")
    return text


def emit(text):
    validate(text)
    folder = os.path.dirname(DESTINATION)
    os.makedirs(folder, exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8") as sink:
        sink.write(text)
    with open(DESTINATION, encoding="utf-8") as source:
        landed = source.read()
    if landed != text:
        raise ValueError("the file does not hold the chosen line")
    validate(landed)
    return landed


def main():
    landed = emit(LINE)
    print(landed)
    print(f"({len(landed)} of {CAP} characters)")


if __name__ == "__main__":
    try:
        main()
    except ValueError as err:
        print(f"invalid entry: {err}", file=sys.stderr)
        raise SystemExit(1)
