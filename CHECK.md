# CHECK — Funniest CAPTCHA One-Liner

Entry: `main.py` (stdlib-only) writes one line to `/output/entry.txt`
(or `$MAKEFUN_OUTPUT_DIR/entry.txt`, or `entry.txt` beside the script).

## The line

> You missed one traffic light. The robots usually pass this on the first try — but please, take your time, human.

- 112 characters, 114 bytes UTF-8, single line + trailing newline
  (113 chars total in file) — inside the 1–200 character gate.

## Local tests (grader-style), 8 Dec 2026 ~09:17 WIB

Setup: entry copied to a temp folder (`/tmp/captcha-test.et3raL`),
chmod read-only (dir 755, `main.py` 444), run from `cwd=/`.

1. **Run 1 as `nobody`** with `MAKEFUN_OUTPUT_DIR=/tmp/captcha-out`:
   exit code 0, wrote `entry.txt`.
2. **Run 2 as `nobody`**, same output path: exit code 0.
   `cmp run1.txt entry.txt` → **byte-identical: yes**.
3. **Run 3 normal** (no env var, writes `/output/entry.txt`):
   exit code 0, content verified: 112 line chars, 1 newline, valid UTF-8.

No writes to the repo folder during any run (the program never writes
to the script directory first; that path is only the last fallback).

## Freshness

- `.makefun/freshness.json`: `wc -c` = **287** (incl. trailing LF).
- Round 34630809, drand-quicknet — published after the competition
  opened (opens_at 2026-12-08T00:24:50Z).
- `.makefun/owner.json`: wallet `9RczDY3e7sV6YEusSVXdZwgVMAfCP1wSFXiP9ZXqVegv`.

## Git

- Commit 1 (beacon-root): `.makefun/freshness.json` only.
- Commit 2: all entry files on top.
