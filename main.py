"""Cold Email Formula Any Sales Team Can Send.

Writes one reusable, copy-paste cold email formula (<=1000 characters)
to /output/entry.txt: subject-line variants, a personalized opener
template, one low-friction call to action, and a day-3 follow-up.
"""

import os

ENTRY = """SUBJECT — pick one:
1. {{firstName}}, quick idea for {{company}}
2. Saw {{trigger}} at {{company}}
3. How {{peer}} got {{result}}
4. {{outcome}} without {{hassle}}?

EMAIL:
Hi {{firstName}} — saw {{trigger: hiring / funding / launch / your post}} at {{company}}. That usually makes {{pain}} harder before it gets easier.

We help {{team}} get {{outcome}} without {{usual cost}}: {{product}} {{does one concrete thing}} in {{timeframe}}. {{Peer}} used it to {{proof: number + result}}.

Want that mapped to {{company}}? Reply "send" for a 3-line teardown — no call needed. Not a fit? Reply "no" and I'll close the loop.

— {{yourName}}, {{title}}

FOLLOW-UP (day 3, same thread):
{{firstName}}, floating this up: want the 3-line {{company}} teardown, or should I close it out? One word — "send" or "no" — is plenty.

FILL RULES: trigger = one true fact; pain = a cost they feel; proof = one real number. Body under 75 words. Can't fill {{trigger}} truthfully? Don't send."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
