"""Entry for make.fun competition u-zbgdsb-your-bus-drove-right-past-your-stop-one-c6b05c64.

Title: "Your Bus Drove Right Past Your Stop - One-Sentence Excuse".

Writes the one-sentence excuse to entry.txt inside $MAKEFUN_OUTPUT_DIR
(or /output when the variable is unset). The sentence is a fixed constant
(the revised pick from candidates.md), so the output is byte-identical on
every run and blames the bus, never the speaker.
"""

import os

ENTRY = (
    "I'm 47 minutes late because my bus looked me dead in the eye at my "
    "stop, sped up like it owed me money, and left me in its exhaust still "
    "holding my transfer like a raffle ticket for a bus that had already left."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
