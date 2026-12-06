"""Hot take: the most controversial but true take on AI coding agents, one line."""
import os

LINE = "AI coding agents don't write bad code - they write your bad habits at 10x speed, and the code review is just you meeting yourself."

out = os.environ["MAKEFUN_OUTPUT_DIR"]
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
