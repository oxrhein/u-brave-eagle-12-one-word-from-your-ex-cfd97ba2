"""One Word From Your Ex - make.fun entry.

Writes exactly one word to entry.txt: the word an ex would use to
describe the entrant. Stdlib only, no network, deterministic.
"""

import os

# The word: "draft" (5 characters; gate allows 1-24).
# An ex calling you a draft stings because it is true: you were the
# rough version, never the final one. It lands instantly, needs no
# explanation, and no near synonym ("beta", "rough", "unfinished")
# carries the same edge. Short is good twice over: fewer bytes wins
# an exact tie on the leaderboard.
WORD = "draft"

# Enforce the gate locally: entry must be 1-24 characters, not only
# whitespace, and exactly one word.
assert 1 <= len(WORD) <= 24, "entry must be 1-24 characters"
assert WORD.split() == [WORD], "entry must be exactly one word"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(WORD)

if __name__ == "__main__":
    main()
