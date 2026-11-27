"""Autocorrect fail entry for make.fun.

Writes one funny line (under 200 characters) to /output/entry.txt.
The line reads as a real autocorrect slip: one wrong word, big trouble.
"""

import os

LINE = "I meant to text my boss 'I'll be there in 10 minutes' but autocorrect sent 'I'll be there in 10 mummies' and now HR wants to meet the mummies."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
