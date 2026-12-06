import os

LINE = "His name is Sudo, because he walks across my keyboard and the terminal blames me."
assert 1 <= len(LINE) <= 280, "the gate allows 1 to 280 characters"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
