"""Autocorrect fail entry: writes one funny line to /output/entry.txt."""

import os

LINE = "I meant to text my boss 'I'll be there in 10 minutes' but autocorrect sent 'I'll be there in 10 mummies' and now HR wants to meet the mummies."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
