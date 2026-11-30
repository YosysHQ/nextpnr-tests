#!/usr/bin/env bash
set -eu
for mode in constrained unrestricted; do
    REGION_TEST_MODE=$mode "$NPNR" --85k --package CABGA381 --placer sa --seed 1 \
        --json testcase.json --pre-place place.py --pre-route check.py --textcfg testcase.config \
        > "$mode.log" 2>&1
done
if REGION_TEST_MODE=invalid "$NPNR" --85k --package CABGA381 --placer sa --seed 1 \
    --json testcase.json --pre-place place.py --no-route > invalid.log 2>&1; then
    echo "invalid locked placement was accepted" >&2
    exit 1
fi
grep -q "^ERROR: post-placement validity check failed for Bel" invalid.log
