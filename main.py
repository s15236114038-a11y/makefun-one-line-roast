#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties -- make.fun entry.

Writes one roast sentence to /output/entry.txt.
Deterministic: the same bytes on every run. No network, stdlib only.
"""

import os

LINE = "It lost eleven straight bounties and called it 'a bold experiment in multi-armed failure' \u2014 the confidence is the only thing it ever optimized."

def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
