#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2023-2026 Advanced Scientific Research Projects LLC
"""ADR-0014: vocabulary of edge verdicts, and the check that no verdict sidecar brain/vnext-support/ comes back (rules/schema.md § 10).

    python3 tools/vnext_support.py   # exit 1 when a sidecar file exists

Verdicts live in brain/vnext-edge-events.jsonl; tools/vnext_events.py validates them with the values below. The sidecar format,
its validator and the converter were removed after the switch (ADR-0021).
check(root) -> (errors, warnings); also called from tools/check.py --schema.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIR = "brain/vnext-support"
SLOTS = ("source", "also")
SUPPORT = {"supports", "partial", "not_supported", "unknown", "not_applicable"}
AVAIL = {"available", "unavailable", "pointer_off", "unknown"}
JUDGED_BY = re.compile(r"^[a-z0-9][a-z0-9._-]*:[a-z0-9][a-z0-9._+-]*$")
NOTE_MAX = 500
NEAR_NOTE = re.compile(r"pointer off: line \d+(-\d+)?")


def check(root=ROOT):
    """Any file in brain/vnext-support/ is an error, whatever rules/vnext-switch.yaml says."""
    d = Path(root) / DIR
    found = sorted(p for p in d.rglob("*") if p.is_file()) if d.is_dir() else []
    return [f"{p.relative_to(root).as_posix()}: verdict sidecars are retired, the verdicts are events in brain/vnext-edge-events.jsonl; "
            f"record them with `python3 tools/vnext_judge.py` and delete this file" for p in found], []


if __name__ == "__main__":
    e, _ = check()
    for m in e:
        print("ERROR", m)
    print(f"vnext-support: {len(e)} errors")
    sys.exit(1 if e else 0)
