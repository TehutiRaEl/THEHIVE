#!/usr/bin/env python3
"""Never-drop-background-work — turn-end sweep (coded half).

Reads ~/workspace/harness/ledger.json (single source of truth) and lists
every item that is not closed, with its state, so a turn cannot end with
open work unlisted. Read-only: it writes nothing, so running it twice
gives the same result.

Usage:
    python3 ~/workspace/harness/ndbw-sweep.py

Exit 0: every non-closed item is listed and has an owner, a next step,
        and a close condition.
Exit 1: at least one non-closed item lacks owner, next_step, or
        close_condition — the turn-end sweep has failed and the reply
        may not claim the work done.
Exit 2: the ledger file is missing or unparseable.

This is the CODED half of the sweep only. It can detect an unlisted or
malformed open item; it cannot block a reply that claims completion
with open items still on the list. That enforcement half remains
instruction-only (see the skill file, "Honest limit"): no runtime hook
refuses such a reply. Coded detection, instructed enforcement.
"""
import json
import sys
from pathlib import Path

HARNESS_DIR = Path(__file__).resolve().parent
LEDGER_JSON = HARNESS_DIR / "ledger.json"

NON_CLOSED = ("open", "in_progress", "blocked", "parked")


def load_ledger():
    try:
        with open(LEDGER_JSON) as f:
            return json.load(f)
    except (OSError, json.JSONDecodeError) as e:
        print(f"LEDGER ERROR: cannot read {LEDGER_JSON}: {e}")
        return None


def main():
    data = load_ledger()
    if data is None:
        return 2
    items = data.get("items", [])
    counts = {}
    for item in items:
        counts[item.get("status", "?")] = counts.get(item.get("status", "?"), 0) + 1
    print(f"Ledger: {len(items)} items — " + ", ".join(
        f"{k}={n}" for k, n in sorted(counts.items())))

    open_items = [i for i in items if i.get("status") in NON_CLOSED]
    print(f"Turn-end sweep: {len(open_items)} non-closed item(s):")
    problems = []
    for item in sorted(open_items, key=lambda i: i.get("id", "")):
        iid = item.get("id", "<no id>")
        status = item.get("status", "?")
        owner = (item.get("owner") or "").strip()
        step = (item.get("next_step") or "").strip()
        cond = (item.get("close_condition") or "").strip()
        print(f"  [{status}] {iid}")
        print(f"    owner: {owner or '(NONE)'}")
        print(f"    next: {step or '(NONE)'}")
        print(f"    close when: {cond or '(NONE)'}")
        if status == "parked":
            print(f"    parked reason: {(item.get('parked_reason') or '(NONE)')}")
            print(f"    unblocker: {(item.get('unblocker') or '(NONE)')}")
            print(f"    revisit: {(item.get('revisit') or '(NONE)')}")
        if status == "blocked":
            print(f"    blocked reason: {(item.get('blocked_reason') or '(NONE)')}")
            print(f"    unblock route: {(item.get('unblock_route') or '(NONE)')}")
        if not owner:
            problems.append(f"[{iid}] no owner named")
        if not step:
            problems.append(f"[{iid}] no next step")
        if not cond:
            problems.append(f"[{iid}] no close condition")
    if problems:
        print(f"\nSWEEP FAILED — {len(problems)} problem(s):")
        for p in problems:
            print(f"  ! {p}")
        print("\nThe turn-end sweep has failed. The reply may not claim "
              "the work done. Name the open items plainly.")
        return 1
    print("\nSWEEP PASSED — every non-closed item is listed with owner, "
          "next step, and close condition.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
