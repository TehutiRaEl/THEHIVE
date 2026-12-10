#!/usr/bin/env python3
"""MUSE HARNESS — close-check loop (deterministic part).

Reads ~/workspace/harness/ledger.json (single source of truth), fails on any
item that is not closed, owned, or properly parked, and regenerates LEDGER.md
(human-readable view) from the same file so the two can never drift.

Usage:
    python3 ~/workspace/harness/close_check.py [--render-only]

Exit 0: every item is closed, owned, or properly parked.
Exit 1: at least one violation — the reply may not claim the work done.
Exit 2: the ledger file is missing or unparseable.
"""
import json
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

HARNESS_DIR = Path(__file__).resolve().parent
LEDGER_JSON = HARNESS_DIR / "ledger.json"
LEDGER_MD = HARNESS_DIR / "LEDGER.md"

VAGUE_CLOSE = {"done", "finished", "handled", "complete", "completed", "closed"}
VALID_STATUS = {"open", "in_progress", "blocked", "parked", "closed"}
STALE_DAYS = 7
# An agent-owned item's worker is stale if it has been silent longer than this.
AGENT_STALE_HOURS = 24


def load_ledger():
    try:
        with open(LEDGER_JSON) as f:
            return json.load(f)
    except (OSError, json.JSONDecodeError) as e:
        print(f"LEDGER ERROR: cannot read {LEDGER_JSON}: {e}")
        return None


def check_item(item):
    """Return a list of violations for one item. Empty list = clean."""
    v = []
    iid = item.get("id", "<no id>")
    status = item.get("status")
    if status not in VALID_STATUS:
        v.append(f"[{iid}] status '{status}' is not one of {sorted(VALID_STATUS)}")
        return v
    if not item.get("owner"):
        v.append(f"[{iid}] no owner named")
    cc = (item.get("close_condition") or "").strip()
    if not cc:
        v.append(f"[{iid}] no close condition")
    elif cc.lower().rstrip(".") in VAGUE_CLOSE:
        v.append(f"[{iid}] close condition '{cc}' is not verifiable")
    if status == "blocked":
        if not item.get("blocked_reason"):
            v.append(f"[{iid}] blocked with no reason stated")
        if not item.get("question_asked") and not item.get("unblocker"):
            v.append(f"[{iid}] blocked with no question asked to Mac and no named dependency")
        if not item.get("unblock_route"):
            v.append(f"[{iid}] blocked with no unblock_route (the exact command, tap, or permission change that unblocks it)")
        if not item.get("revisit"):
            v.append(f"[{iid}] blocked with no revisit point")
    if status == "parked":
        for field in ("parked_reason", "unblocker", "revisit"):
            if not item.get(field):
                v.append(f"[{iid}] parked with no {field}")
    if status == "closed" and not item.get("closed_evidence"):
        v.append(f"[{iid}] closed with no evidence recorded")
    # 2026-12-06: agent-owned items carry agent_id + agent_last_activity.
    # A closed agent-owned item must name where the result reached Mac
    # (a handoff arriving in the runtime is not delivery). A non-closed
    # agent-owned item whose worker has been silent > 24h is stale — the
    # worker may be an orphan. Keyed off the structured agent_id field so
    # older entries without it are unaffected.
    if item.get("agent_id"):
        if status == "closed" and not item.get("delivered_to_mac"):
            v.append(f"[{iid}] closed by agent {item['agent_id']} with no delivered_to_mac (where the result reached Mac)")
        if status in ("open", "in_progress", "blocked", "parked"):
            last = item.get("agent_last_activity")
            try:
                d = datetime.strptime(last, "%Y-%m-%d").date()
                if date.today() - d > timedelta(days=1):
                    v.append(f"[{iid}] owner agent {item['agent_id']} stale: last activity {last}, over {AGENT_STALE_HOURS}h ago, still {status}")
            except (TypeError, ValueError):
                v.append(f"[{iid}] 'agent_last_activity' is not a YYYY-MM-DD date")
    if status in ("open", "in_progress", "blocked", "parked"):
        updated = item.get("updated")
        try:
            d = datetime.strptime(updated, "%Y-%m-%d").date()
            if date.today() - d > timedelta(days=STALE_DAYS):
                v.append(f"[{iid}] stale: not updated in {STALE_DAYS}+ days, still {status}")
        except (TypeError, ValueError):
            v.append(f"[{iid}] 'updated' is not a YYYY-MM-DD date")
    return v


def render_markdown(data):
    lines = [
        "# HARNESS LEDGER — open / closed items",
        "",
        "> GENERATED from `ledger.json` by `close_check.py`. Do not edit by hand —",
        "> edit `ledger.json` and re-run the script. `ledger.json` is the truth.",
        "",
        f"Updated: {data.get('updated', '?')} — version {data.get('version', '?')}",
        "",
    ]
    by_status = {}
    for item in data.get("items", []):
        by_status.setdefault(item.get("status", "?"), []).append(item)
    order = ["in_progress", "blocked", "open", "parked", "closed"]
    for status in order:
        items = by_status.get(status, [])
        if not items:
            continue
        lines.append(f"## {status.upper()} ({len(items)})")
        lines.append("")
        for it in items:
            lines.append(f"- **{it.get('id')}** — {it.get('title')}")
            lines.append(f"  - Owner: {it.get('owner') or '(none)'}")
            lines.append(f"  - Close condition: {it.get('close_condition') or '(none)'}")
            if it.get("next_step"):
                lines.append(f"  - Next step: {it['next_step']}")
            if it.get("blocked_reason"):
                lines.append(f"  - Blocked: {it['blocked_reason']}")
            if it.get("unblock_route"):
                lines.append(f"  - Unblock route: {it['unblock_route']}")
            if it.get("agent_id"):
                lines.append(f"  - Agent: {it['agent_id']} (last activity: {it.get('agent_last_activity') or '(none)'})")
            if it.get("delivered_to_mac"):
                lines.append(f"  - Delivered to Mac: {it['delivered_to_mac']}")
            if it.get("status") == "blocked" and it.get("question_asked") is False:
                lines.append("  - Question to Mac: NOT YET ASKED")
            if it.get("unblocker"):
                lines.append(f"  - Unblocker: {it['unblocker']}")
            if it.get("parked_reason"):
                lines.append(f"  - Parked: {it['parked_reason']} (unblocker: {it.get('unblocker')}, revisit: {it.get('revisit')})")
            if it.get("closed_evidence"):
                lines.append(f"  - Evidence: {it['closed_evidence']}")
            lines.append(f"  - Updated: {it.get('updated')}")
        lines.append("")
    return "\n".join(lines)


def main():
    render_only = "--render-only" in sys.argv
    data = load_ledger()
    if data is None:
        return 2
    items = data.get("items", [])
    violations = []
    for item in items:
        violations.extend(check_item(item))
    with open(LEDGER_MD, "w") as f:
        f.write(render_markdown(data) + "\n")
    counts = {}
    for item in items:
        counts[item.get("status", "?")] = counts.get(item.get("status", "?"), 0) + 1
    print(f"Ledger: {len(items)} items — " + ", ".join(f"{k}={n}" for k, n in sorted(counts.items())))
    print(f"Rendered: {LEDGER_MD}")
    if render_only:
        return 0
    if violations:
        print(f"\nCLOSE CHECK FAILED — {len(violations)} violation(s):")
        for v in violations:
            print(f"  ! {v}")
        print("\nThe reply may not claim the work done. Name the open items plainly.")
        return 1
    print("CLOSE CHECK PASSED — every item is closed, owned, or properly parked.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
