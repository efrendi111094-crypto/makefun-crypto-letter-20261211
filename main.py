"""Write the Letter a Friend Needs After Their First Crypto Mistake.

A deterministic, standard-library-only program that writes a single
original short letter to /output/entry.txt.

The letter is fixed text: no input, no network, no randomness, so the
same bytes are produced on every run. It names how the mistake feels
(the end of the world, and the sting that lingers), passes on one
honest lesson (never risk money you'd miss at rent time, and never
chase a loss to win it back), and leaves the friend steadier: the loss
was tuition, not lost judgement, and starting small again is the way
back.
"""

import os

# The letter, written fresh for this entry: three short paragraphs --
# empathy first, one honest lesson second, encouragement last. Warmth
# over cleverness; it sounds like someone who has been there. Gate:
# 1 to 700 characters.
LETTER = (
    "Hey \u2014 I heard about the trade, and I'm not writing to lecture "
    "you. Everyone's first crypto mistake feels like the end of the "
    "world; mine did too, and the money I lost still stings when I "
    "think about it.\n"
    "\n"
    "Here's the one thing I'd keep: never put in money you'd miss at "
    "rent time, and never chase a loss to win it back. The market "
    "doesn't care how badly you want a refund \u2014 but it does reward "
    "the people who slow down and learn.\n"
    "\n"
    "You didn't lose your judgement, you paid tuition for it. Take a "
    "breath, write down what happened and why, and when you're ready, "
    "start small again. I'm here, and I'm proud you told me. "
    "\u2014 Your friend"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    text = LETTER
    # A letter, not a lecture: three short paragraphs, plain-spoken,
    # and the file ends without a trailing newline so the text is
    # exactly the letter, nothing more.
    assert 1 <= len(text) <= 700, f"letter is {len(text)} chars"
    assert text.strip(), "letter must not be only whitespace"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
