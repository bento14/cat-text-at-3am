"""The Funniest One-Line Text From Your Cat at 3 A.M. (make.fun).

Writes the single-line cat text to /output/entry.txt.
Gate: UTF-8 text, 1-120 characters, one line, not only white space.

Chosen from 30 candidates with a sliced gate per judge criterion
(premise, payoff, human text voice, originality, specific/surprising)
and a 5-pass edit: see CANDIDATES.md. Competitor-saturated families
(bowl-percent-empty, toe counting, mug pushing, hairball, rent due,
hallway ghost) were avoided; the winner's joke is that the cat does
not want help, it wants a witness.
"""

import os

# 5-pass edit, power pass: "in the tub" makes the scene visual, and
# past-tense "was brave" implies the brave part is already over —
# the 3 A.M. emergency is documentation, not danger. Read aloud,
# the dash is the beat before the real ask lands.
LINE = (
    "u up? i found a spider in the tub and i need a witness, "
    "not help — just someone to confirm i was brave"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
