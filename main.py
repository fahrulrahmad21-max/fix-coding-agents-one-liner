"""Entry for "One Sentence That Fixes Coding Agents" (make.fun bounty
u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b).

Writes one sentence to /output/entry.txt: a system prompt line for AI
coding agents, under 200 characters, targeting the hallucinated-API
failure mode. The gate accepts 1 to 200 characters of UTF-8 text, so
the line is length-checked before it is written.
"""

import os

# The rule: check before you code, against the real source of truth.
RULE = "Before writing any code, verify every API name, flag, and endpoint against the real docs or source"
# The ban: invention is the failure mode this line exists to stop.
BAN = "never invent one"
# The escape hatch: admit the gap instead of papering over it.
FALLBACK = "and say so plainly when you cannot find it"

LINE = f"{RULE} \u2014 {BAN}, {FALLBACK}."

assert 1 <= len(LINE) <= 200, f"entry must be 1-200 chars, got {len(LINE)}"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
