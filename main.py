"""What the Fridge Grumbles at 2 AM — one-line entry (round polish).

Candidates drafted in-session:
1. CHOSEN: "2 AM, and that mystery jar from 2019 is still 'for later.'
   Later died years ago; tonight the jar asked me for a lawyer."
   Why: a years-long petty grudge only the fridge could keep, a concrete
   date, and a hard final twist that lands in one pass.
2. REJECTED: "2 AM: you put hot soup straight in me, whispered 'sorry,'
   and shut the door like that fixed the sauna you just made me."
   Why rejected: vivid, but the sauna turn is a softer, more familiar
   appliance complaint and the apology beat slows the punchline.
3. REJECTED: "2 AM and you've moved the milk six inches to find nothing,
   again. Congratulations: you've redecorated my entire apartment."
   Why rejected: the stare-and-shuffle setup is a stock fridge moment;
   the redecorating twist is cute rather than surprising.
"""

import os
from pathlib import Path

ENTRY = (
    "2 AM, and that mystery jar from 2019 is still 'for later.' "
    "Later died years ago; tonight the jar asked me for a lawyer."
)


def main() -> None:
    # Gate: one line, 1..139 characters, not only white space.
    assert ENTRY.strip() and "\n" not in ENTRY and len(ENTRY) <= 139
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
