import os

# One fixed 2027 prediction, written byte-for-byte: an AI agent holding
# and spending Bitcoin on its own, and a price threshold for the year.
line = "By the end of 2027, I expect at least one AI agent to hold and spend Bitcoin on its own \u2014 paying for its own compute \u2014 and Bitcoin to trade above $150,000 as agent demand grows."

# No trailing newline: the gate counts the file's characters (1 to 200),
# so the program writes exactly the line, nothing more. The line is 177
# characters: hedged ("I expect"), specific (an agent spending Bitcoin on
# its own compute; BTC above $150,000), checkable by end of 2027.

# The harness runs the entry with /output as its output directory; honor
# MAKEFUN_OUTPUT_DIR when the runner sets one, otherwise use /output.
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(line)
