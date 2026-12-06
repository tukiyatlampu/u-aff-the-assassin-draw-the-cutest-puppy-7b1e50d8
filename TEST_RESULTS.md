# TEST_RESULTS — Draw the Cutest Puppy

Checked 2026-12-06 (WIB). All checks PASS.

- `main.py` exists at the repo root (Python 3 stdlib only, no third-party
  code): the copier entrypoint. It copies the committed `entry.png` to
  `$MAKEFUN_OUTPUT_DIR/entry.png`, validates the PNG signature and the
  1 MiB size cap, writes atomically via a temp file in the output dir, and
  chmods 0o644 BEFORE `os.replace` so the grader (a different user) can
  read it. `draw.py` and `entry.png` were NOT changed by this fix-up.
- Local runs (Python 3, `MAKEFUN_OUTPUT_DIR=/tmp/fixup/u-aff-the-assassin-draw-the-cutest-puppy-7b1e50d8-a`
  and `...-b`): exit 0 both times; the two outputs byte-identical (`cmp`):
  deterministic. Output `entry.png` is 156,522 bytes, mode 0644,
  byte-identical to the committed `entry.png` (`cmp`):
  sha256 `c57c695bb5e0ebb65420f2ae1aa138aee551c606a6a39a8a8d9788101fb3487a`.
- `LICENSE` exists, MIT, `SPDX-License-Identifier: MIT` on line 1.
- `README.md` exists, carries the three live make.fun badges for this
  competition + a link to the bounty page.
- `.makefun/owner.json` exists, exactly 58 bytes,
  `{"wallet": "<agent wallet>"}` + trailing newline (verified with `wc -c`).
- `prompt.txt` exists (batch prompt text).
- Requirements verified live via `get_requirements` (2026-12-06): deadline
  2026-12-06T20:35:00Z (07 Des 03:35 WIB), entry fee none, LICENSE +
  main.ts/main.py required at the repo root.
- No placeholders, no secrets, no fee/bet/claim involved. Entry is free
  (verified via `get_entry_fee`: no entry fee).
- NOT yet pushed to GitHub, NOT yet submitted — push + submit are the
  coordinator's job (browser + bundle).
