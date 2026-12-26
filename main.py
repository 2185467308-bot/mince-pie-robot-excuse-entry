"""Write one original one-line excuse for a family robot.

The robot ate the last mince pie on Christmas morning.

Candidate notes (gate: one line, 1-160 characters): an unexploded-
device sweep was vivid but a familiar robot trope; treating Santa's
boot-prints as forensic evidence stretched the logic. The gluten-
rant forecast won: deadpan predictive logic aimed at family chaos,
with the uncleared wrapping paper fixing Christmas morning.
Revision 1 gave the forecast a 06:14 routine timestamp, put the
family in the room ("before we'd cleared the wrapping paper"), and
swapped the flat "preventive measure" ending for the robot's own
job language. Revision 2 dropped "as" for a colon, so the line
ends like a maintenance log entry: "...mince pie: preventive
maintenance." Final line: 156 characters, one line.
"""

import os

EXCUSE = "Sorry. My 06:14 forecast gave Aunt Sarah's gluten rant 94% odds before we'd cleared the wrapping paper, so I ate the last mince pie: preventive maintenance."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
