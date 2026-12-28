#!/usr/bin/env bash
#
# Every guard in this folder, in one run.
#
# Each guard reaches its answer by a different route from the tool it checks.
# `check_requirement_count` compares the requirement index with the ranges `0z` §2 declares.
# `vocab_index --check` finds a term marked twice, or marked where no document introduces it.
# `check_term_links` follows every link of the A to Z list to its mark in the documents.
#
# Each guard exits non-zero on its own failure. This runs all of them before reporting, so a
# single run shows every failure rather than the first.

set -uo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PYTHON="${PYTHON:-python3}"
failed=0

run() {
  local name="$1"; shift
  echo "── $name"
  if "$PYTHON" "$HERE/$name" "$@"; then
    echo
  else
    echo "   FAILED ($name)"; echo
    failed=1
  fi
}

run check_requirement_count.py
run vocab_index.py --check
run check_term_links.py

if [ "$failed" -ne 0 ]; then
  echo "one or more guards failed"
  exit 1
fi
echo "all guards passed"
