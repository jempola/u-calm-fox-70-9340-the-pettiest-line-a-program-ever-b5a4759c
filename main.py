# The Pettiest Line a Program Ever Delivered — program/v1 micro entry.
#
# Writes exactly one line — the pettiest thing a piece of software has
# ever done to a person — to /output/entry.txt (or
# $MAKEFUN_OUTPUT_DIR/entry.txt). No trailing newline: the gate counts
# 1-140 UTF-8 characters, and the line itself is the entry.
#
# The line: the app begs you to rate it, you tap one star, and it thanks
# you for the five-star review — the program does not just ignore your
# verdict, it rewrites it. A small betrayal, a concrete detail (one star
# becomes five), and the punch lands in the final clause. Verified
# locally: 91 characters (91 bytes UTF-8), 19 whitespace-separated words,
# one sentence, no trailing newline — inside the 140-character cap.
# Chosen over: the ad-free app advertising its own ad-free plan (absurd
# but less of a betrayal done to you), the spellchecker flagging your own
# name (concrete but a worn trope), and "Remind me later" firing three
# seconds later mid-presentation (good detail, common complaint).

import os

LINE = "The app asked me to rate it, I tapped one star, and it thanked me for the five-star review."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
