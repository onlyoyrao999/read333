#!/usr/bin/env python3
"""Left on Read, One Sentence: Your Funniest Excuse.

Writes the single funniest one-sentence excuse for leaving someone on
read without replying to entry.txt in the output directory
(MAKEFUN_OUTPUT_DIR, default /output).
"""

import os

# The excuse: a specific, barely believable physical scene (arms full
# of groceries, chin on the egg carton) explains the read receipt, and
# the punchline lands on sincere self-deception -- two days spent
# genuinely believing a reply that was never typed had been sent.
LINE = (
    "Sorry, I read it with both arms full of groceries and my chin "
    "on the egg carton, then spent two days sincerely believing "
    "I'd already replied."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
