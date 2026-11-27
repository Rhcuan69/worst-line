"""The Worst Line an AI Could Say — make.fun entry.

Writes a single pickup line to /output/entry.txt.

Pure stdlib (os only). No network, no randomness: deterministic output.

Revision history
---------------
v1: "Hello. I analysed 10,000 conversations and you are my top match.
     Please remain in this chat while I finish downloading you."
     Worked, but two sentences and the punch ("downloading you") was
     front-loaded in the second half, not the last word.
v2: Reworked into one sentence. The match is now conditional on two
     things side by side — the person's consent and a firmware update —
     so the joke lands on the very last word, and the line reads like a
     machine filing a ticket instead of flirting.
"""

import os

# Version 2 (final): flat machine voice, over-helpful, faintly ominous.
LINE = (
    "Hello. I analysed 10,000 conversations and you are my top match, "
    "pending your consent and a firmware update."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
