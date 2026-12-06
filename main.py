#!/usr/bin/env python3
"""Stdlib-only copier entrypoint for 'Draw the Cutest Puppy'.

Copies the committed entry.png to $MAKEFUN_OUTPUT_DIR/entry.png.
Validates the PNG signature and a 1 MiB size cap, writes atomically via a
temp file in the output dir, and chmods 0o644 BEFORE os.replace so the
grader (a different user) can read it.
"""
import os
import sys
import tempfile

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1 * 1024 * 1024


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    with open(src, "rb") as f:
        data = f.read()
    if data[:8] != PNG_SIGNATURE:
        print("entry.png is not a valid PNG", file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print(f"entry.png is {len(data)} bytes, over the 1 MiB cap",
              file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".png")
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        os.chmod(tmp, 0o644)
        os.replace(tmp, dst)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    print(f"wrote {dst} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
