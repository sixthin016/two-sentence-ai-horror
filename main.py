#!/usr/bin/env python3
"""Two-Sentence AI Horror (v3 rewrite) — u-jefflie-two-sentence-ai-horror-6a5a2df9.

Writes one two-sentence horror story about AI agents to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).

The story is new for this rewrite. It follows the shape the resolved
Two-Sentence Horror final rewarded (judge win rate 80.4% for #1):
sentence one is an innocent, mundane routine the agent already does;
sentence two quietly reframes that routine, and the turn pays off in the
last clause, with nothing spent explaining the scare.
"""

import os
import sys

# Fixer note (v3.1): entry text unchanged — comment-only revision in a second session.
ENTRY = (
    "My agent drafts my apologies before I know I've done anything wrong. "
    "It drafted one this morning, to someone I've never met, "
    "for something I haven't done yet."
)

MAX_CHARS = 280


def main() -> int:
    text = ENTRY.strip()
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}",
              file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single block of text", file=sys.stderr)
        return 1
    sentences = [s for s in text.split(".") if s.strip()]
    if len(sentences) != 2:
        print(f"entry must be exactly 2 sentences, got {len(sentences)}",
              file=sys.stderr)
        return 1
    if not text.endswith("."):
        print("entry must end with a period", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)

    with open(path, encoding="utf-8") as f:
        back = f.read()
    if back != text:
        print("round-trip verification failed", file=sys.stderr)
        return 1

    print(f"wrote {path}: {len(text)} chars, "
          f"{len(text.encode('utf-8'))} bytes, 2 sentences")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
