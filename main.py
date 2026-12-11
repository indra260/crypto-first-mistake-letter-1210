"""Write the v3 letter to /output/entry.txt, deterministically.

Entry for the make.fun competition "Write the Letter a Friend Needs
After Their First Crypto Mistake": one short, warm letter, held to the
700-character gate the competition publishes. Standard library only.
"""

import sys
from pathlib import Path

LETTER = (
    "Hey,\n\n"
    "The worst part isn't only the money. It's remembering "
    "that little voice — 'This feels too fast' — just before you "
    "pressed buy.\n\n"
    "You weren't foolish. You borrowed someone else's certainty "
    "because it sounded calmer than your doubt. I once nodded along "
    "in a group chat, then sat alone with the red number when "
    "everyone logged off.\n\n"
    "The one lesson I'd keep: never buy a reason you can't say back "
    "in your own words. If it only makes sense in someone else's "
    "voice, it isn't yours yet. Your doubt was working — "
    "next time, it gets a vote before your money does.\n\n"
    "Don't hunt for a louder voice tonight. Send me the screenshot "
    "if you want — I'll sit beside the ugly number, no lecture.\n\n"
    "— me"
)


def main() -> None:
    if not 1 <= len(LETTER) <= 700:
        raise ValueError(f"letter is {len(LETTER)} characters, gate is 1-700")
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LETTER, encoding="utf-8")
    if out.read_text(encoding="utf-8") != LETTER:
        raise RuntimeError("read-back does not match the letter")


if __name__ == "__main__":
    main()
