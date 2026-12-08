"""Entry for "One Sentence That Fixes Coding Agents" (make.fun bounty
u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b).

Writes one sentence to /output/entry.txt: a system prompt line for AI
coding agents, under 200 characters, targeting the hallucinated-API
failure mode. The gate accepts 1 to 200 characters of UTF-8 text.
"""

import os

LINE = "Before writing any code, verify every API name, flag, and endpoint against the real docs or source \u2014 never invent one, and say so plainly when you cannot find it."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
