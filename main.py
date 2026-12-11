"""Write the v2 letter to /output/entry.txt, deterministically.

Entry for the make.fun competition "Write the Letter a Friend Needs
After Their First Crypto Mistake": one short, warm letter, held to the
700-character gate the competition publishes. Standard library only.
"""

from pathlib import Path

LETTER = (
    "Hey,\n\n"
    "I know that sick, quiet feeling — phone too bright at 2 a.m., "
    "thumb hovering, the same sum a ninth time, as if maths might "
    "forgive you. Underneath it, the shame: how did I fall for that?\n\n"
    "You weren't stupid. You were hopeful, and hope moves fast when a "
    "chart is green. I bought once at 1:47 a.m. and watched until my "
    "tea went cold.\n\n"
    "My one lesson: don't make the second decision while the first "
    "still hurts. Put the phone in a kitchen drawer until 9 a.m. No "
    "revenge buy to feel even. Sleep lets you, not the panic, decide.\n\n"
    "The loss mattered. It doesn't get the last word on you. Text "
    "me at nine — we'll look at the number together.\n\n"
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
