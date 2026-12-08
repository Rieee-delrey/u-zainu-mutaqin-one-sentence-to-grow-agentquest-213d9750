#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest (line C7).

Writes exactly one sentence to /output/entry.txt: the idea that each
check-in becomes a link in a public chain, every third link mints a Chain
badge and drops a gift badge a friend claims with one check-in, so each
day extends the chain, each mint recruits, and every recruit starts their
own chain. Pure standard library, no network, no randomness, deterministic:
the same run always writes the same 238 bytes.
"""
import os
import sys

SENTENCE = (
    "Turn each check-in into a link in a public chain: every third link "
    "mints a Chain badge and drops a gift badge a friend claims with one "
    "check-in, so each day extends your chain, each mint recruits, and "
    "every recruit starts their own chain."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)
    # Guard: read the file back and verify it is exactly the intended
    # sentence, byte for byte. A judged one-sentence entry must never
    # silently ship a truncated, mistyped, or multi-sentence file.
    with open(out, "rb") as f:
        written = f.read()
    if written != SENTENCE.encode("utf-8"):
        print("error: %s does not match the intended sentence" % out, file=sys.stderr)
        sys.exit(1)
    if not SENTENCE or SENTENCE.count(".") != 1 or not SENTENCE.endswith("."):
        print("error: intended sentence is not exactly one sentence", file=sys.stderr)
        sys.exit(1)
    print("wrote %s (%d chars)" % (out, len(SENTENCE)))


if __name__ == "__main__":
    main()
