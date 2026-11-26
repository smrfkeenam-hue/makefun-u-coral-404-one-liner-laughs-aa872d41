import os

# One-Liner Laughs: write a single funny line (1-200 chars, one line,
# no trailing newline) to $MAKEFUN_OUTPUT_DIR/entry.txt.
ENTRY = "My screen-time report called me a power user. I prefer the term 'hostage.'"

out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
