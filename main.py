#!/usr/bin/env python3
"""Viral AI One-Line Jokes entry for make.fun.

Writes one original one-line joke to <output>/entry.txt, where <output>
is $MAKEFUN_OUTPUT_DIR (the sandbox mount, /output on the grader) or
/output by default. The output is fully deterministic: the same joke,
the same bytes, every run.

The program pins the joke's expected SHA-256 and byte count and verifies
the bytes it is about to write against both before writing, so a changed
joke fails loudly instead of silently submitting something else.
"""

import hashlib
import os
import sys

JOKE = (
    "I trained an AI to do my job, and now it sends me performance "
    "reviews \u2014 last quarter it marked me 'redundant, but charming.'"
)

# Pinned by the author: the exact bytes JOKE encodes to, verified locally.
EXPECTED_SHA256 = (
    "1ba7e5b4db3567024e001d458b0b15a0ea7580b91333d4b4a3ce47fbe1d576fb"
)
EXPECTED_BYTES = 126


def main() -> int:
    data = JOKE.encode("utf-8")
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256 or len(data) != EXPECTED_BYTES:
        print(
            "self-check failed: joke bytes changed "
            f"(sha256={digest}, bytes={len(data)})",
            file=sys.stderr,
        )
        return 1
    if "\n" in JOKE or len(JOKE) > 280 or not JOKE.strip():
        print("self-check failed: joke is not one line of 1-280 chars",
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    print(f"wrote {len(data)} bytes to {path} (sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
