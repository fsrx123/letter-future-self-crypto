"""Write the make.fun entry for "Letter to Your Future Self: One Crypto Lesson".

Stdlib only. Writes the entry letter to $MAKEFUN_OUTPUT_DIR/entry.txt
(default "output"), with no trailing newline.
"""

import os

# No third-party dependencies: only the standard library is used.

# The entry letter, exactly as submitted to the bounty.
ENTRY = "Dear future me, remember the night you sold the solid coin to chase the one everyone was shouting about, then watched both of them fall? If you cannot explain why you own something in one sentence, you do not own it — it owns you. Love, past me."

def main():
    # The file holds the letter and nothing else.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)

if __name__ == "__main__":
    main()
