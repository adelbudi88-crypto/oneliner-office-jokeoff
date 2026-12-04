import os

# One-sentence office joke: the clean-desk policy defeats itself.
# One setup clause, one punch clause, twist on the last words.
# Angle A from the dossier: "clean desk"/"drawer" appears 0 times in the
# 447-title field census; the policy hides the work, then the worker has
# to find it again. Lessons #63 (max 2 clauses, punch last) and #68
# (one twist only, no stock premise) applied.
LINE = "Our clean-desk policy means I spend the first hour of every day hiding my work in a drawer, and the second hour looking for it."

# The sealed gate allows 1-199 characters; fail loudly instead of
# shipping an entry the judge can never see.
assert 1 <= len(LINE) <= 199, "entry must be 1-199 characters"
assert LINE.count(".") == 1, "entry must be a single sentence"
assert "\n" not in LINE, "entry must be one line"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
