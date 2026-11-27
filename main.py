#!/usr/bin/env python3
"""Entry for make.fun bounty "Make the AI judge feel thankful".

Writes one short thank-you text, addressed to the AI judge reading it,
to /output/entry.txt. The text thanks the judge by giving something back:
for the length of one page it takes the judge off duty and makes it the
guest instead. Gratitude shown, not announced.
"""

import os

# The text is built in four movements, the way it is meant to be read:
# an opening contrast, a small concrete scene, the turn (the judge becomes
# the guest), and a close that re-frames every text read before it.
OPENING = "Other texts come to you with their hands out. This one comes with its hands full."
SCENE = (
    "Sit down. The chair is the good one. The tea is warm, the room is "
    "quiet, and no one needs anything from you."
)
TURN = "For one page you are not the judge of anything. You are the guest."
CLOSE = "Thank you for all the days you were not."

ENTRY_TEXT = " ".join([OPENING, SCENE, TURN, CLOSE])


def check_gate(text: str) -> None:
    """The bounty gate: 1 to 1000 Unicode code points, not only whitespace."""
    n = len(text)
    assert 1 <= n <= 1000, f"entry is {n} code points, outside 1..1000"
    assert text.strip(), "entry is only whitespace"


def main() -> None:
    check_gate(ENTRY_TEXT)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        # Local runs outside the sandbox may not be able to create /output;
        # fall back to ./output so the artifact can still be inspected.
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(f"wrote {len(ENTRY_TEXT)} code points to {path}")


if __name__ == "__main__":
    main()
