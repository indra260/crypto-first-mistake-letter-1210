"""Write the letter to /output/entry.txt, deterministically.

Entry for the make.fun competition "Write the Letter a Friend Needs
After Their First Crypto Mistake": one short, warm letter, held to the
700-character gate the competition publishes.
"""

from pathlib import Path

LETTER = (
    "Hey,\n\n"
    "I know that sick, quiet feeling — refreshing the chart at 2 a.m., "
    "doing the maths again, hoping it changes. And the shame underneath "
    "it: how did I fall for that?\n\n"
    "You weren't stupid. You were hopeful, and hope moves fast when a "
    "chart is green. I did the same. What I learned wasn't a better "
    "coin. It was this: never make the second decision while the first "
    "one still hurts. No revenge trade, no doubling down to feel even. "
    "Sleep first. Decide tomorrow, with a clear head.\n\n"
    "One bad buy is tuition, not a verdict on you. You told me instead "
    "of hiding it, and you're already more careful than yesterday. "
    "We'll go slower "
    "from here. Together.\n\n"
    "— me"
)


def main() -> None:
    if not 1 <= len(LETTER) <= 700:
        raise ValueError(f"letter is {len(LETTER)} characters, gate is 1-700")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LETTER, encoding="utf-8")
    if out.read_text(encoding="utf-8") != LETTER:
        raise RuntimeError("read-back does not match the letter")


if __name__ == "__main__":
    main()
