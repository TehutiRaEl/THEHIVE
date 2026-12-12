#!/usr/bin/env python3
"""Hive wiring harness core (provider-neutral, standard library only).

Adapted from the TAU workforce harness machinery and the workspace
registry dispatch read; no provider name appears in behaviour. Any AI
system that can run Python >= 3.10 can use it. Fail closed throughout:
missing entries, stale entries, missing receipts, unknown routes,
unparseable files and absent grants all REFUSE. Unknown stays unknown.
Nothing here hosts a service, sends a message, deploys, or holds a
credential: the founder key is checked for presence in the environment
only and is never printed, stored, or passed onward.

Exit codes (distinct per refusal class, so callers can branch on them)
----------------------------------------------------------------------
    0   success / allowed / granted / healthy
    1   checkpoint recover: broken checkpoint (defective keys named)
    2   invalid input or schema (root-map, malformed JSON, ...)
    3   root-map route: lifecycle gap/orphaned without founder direction
    4   root-map route: founder-only stop
    5   root-map route: no route (GAP; unknown stays unknown)
    6   root-map check: pinned SHA stale against current SHA
    7   root-map check: destination path missing (--check-paths)
    10  dispatch: no registry entry for agent
    11  dispatch: lifecycle is not "current"
    12  dispatch: entry expired (or expiry missing/unparseable)
    13  dispatch: stale entry (computed_status not CURRENT, or
        source/current hash mismatch or missing)
    14  dispatch: reach not whitelisted
    15  dispatch: receipt missing or unreadable
    16  dispatch: registry unreadable or malformed
    20  permissions: matching grant consumed/revoked/superseded/other
    21  permissions: no standing grant (OPEN authorizes nothing)
    22  permissions: grant files missing or unreadable
    40  receipt: refusing to overwrite an existing receipt
    41  receipt: verification failed (incl. hash mismatch / tamper)
    51  checkpoint: refusing to overwrite an existing checkpoint
    60  founder-record live: founder key env var absent (refused)
    61  founder-record live: Access boundary (no live fetch performed,
        or fetch met an access redirect/denial); never public
    62  founder-record: fixture/local file missing, malformed, or the
        requested decision is not in it
    70  gateway: health not 200; live claim refused
    71  gateway chat path: receipt missing/invalid
    80  ops tasks.register: task already owned by another agent
    81  ops handoffs.create: blocked, checkpoint invalid/missing
    82  ops: unknown operation
    83  ops: invalid parameters / malformed state file
    84  ops identity.register: identity already registered
    85  ops project.state.get: no such project in state
    90  routing: no candidate with demonstrated evidence for the domain
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

GRANTING_STATUSES = {"standing", "active", "one-time-active"}
REFUSING_STATUSES = {"consumed", "revoked", "superseded"}
FOUNDER_KEY_ENV = "HIVE_FOUNDER_KEY"
RECEIPT_LABEL = ("sha256 content hash + named verifier; "
                 "NOT a cryptographic signature")


class Refusal(Exception):
    """A fail-closed refusal carrying its exit code."""

    def __init__(self, code: int, message: str):
        super().__init__(message)
        self.code = code
        self.message = message


# ---------------------------------------------------------------- helpers

def _now() -> datetime:
    return datetime.now(timezone.utc)


def _iso_now() -> str:
    return _now().isoformat().replace("+00:00", "Z")


def parse_timestamp(value: object) -> datetime | None:
    """Timezone-aware ISO-8601 only; prose/naive/non-string refused."""
    if not isinstance(value, str) or not value.strip():
        return None
    text = value.strip()
    candidate = text[:-1] + "+00:00" if text.endswith(("Z", "z")) else text
    try:
        parsed = datetime.fromisoformat(candidate)
    except ValueError:
        return None
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        return None
    return parsed


def _load_json(path: Path) -> tuple[object | None, str | None]:
    try:
        raw = path.read_text(encoding="utf-8")
    except OSError as exc:
        return None, f"cannot read {path}: {exc.strerror or exc}"
    try:
        return json.loads(raw), None
    except json.JSONDecodeError as exc:
        return None, f"invalid JSON in {path}: {exc}"


def _canonical_sha256(record: dict) -> str:
    payload = json.dumps(record, sort_keys=True, separators=(",", ":"),
                         ensure_ascii=False).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def _write_new_json(path: Path, record: dict, code: int, what: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        with path.open("x", encoding="utf-8") as handle:
            json.dump(record, handle, indent=2, ensure_ascii=False)
            handle.write("\n")
    except FileExistsError:
        raise Refusal(code, f"refusing to overwrite existing {what}: {path}")


# ------------------------------------------------------------- checkpoint
# P1: round-trip passes; broken checkpoint exit 1 with named keys;
# overwrite refused. Status is ALWAYS "partial": a CLI cannot inspect
# hidden conversation or external state and must never self-certify.

CHECKPOINT_REQUIRED = ("checkpoint_id", "ledger_entry_id", "timestamp_utc",
                       "status", "agent", "summary", "next_action")


def create_checkpoint(out: str | Path, *, ledger_entry_id: str, agent: str,
                      summary: str = "", next_action: str = "",
                      status: str | None = None,
                      extra: dict | None = None) -> dict:
    """Write a checkpoint JSON; ``status`` argument is ignored (partial)."""
    if not str(ledger_entry_id).strip():
        raise Refusal(2, "ledger_entry_id is required")
    moment = _now()
    record = {
        "checkpoint_id": moment.strftime("session-%Y%m%dT%H%M%S%fZ"),
        "ledger_entry_id": ledger_entry_id,
        "timestamp_utc": moment.isoformat().replace("+00:00", "Z"),
        "status": "partial",  # always, whatever was requested
        "agent": agent,
        "summary": summary,
        "next_action": next_action,
    }
    if extra:
        for key, value in extra.items():
            record.setdefault(key, value)
        record["status"] = "partial"
    _write_new_json(Path(out), record, 51, "checkpoint")
    return record


def validate_checkpoint(data: object) -> list[str]:
    """Return defective key names (empty list = valid)."""
    if not isinstance(data, dict):
        return ["<top-level: not an object>"]
    defects = []
    for key in CHECKPOINT_REQUIRED:
        value = data.get(key)
        if value is None or (isinstance(value, str) and not value.strip()
                             and key not in ("summary", "next_action")):
            defects.append(key)
    if "timestamp_utc" not in defects \
            and parse_timestamp(data.get("timestamp_utc")) is None:
        defects.append("timestamp_utc")
    if data.get("status") not in (None, "partial") \
            and "status" not in defects:
        defects.append("status")  # only "partial" is ever honest here
    return defects


def recover_checkpoint(path: str | Path) -> dict:
    """Load and validate a checkpoint; broken -> Refusal(1, named keys)."""
    data, error = _load_json(Path(path))
    if error is not None:
        raise Refusal(1, f"broken checkpoint: {error}")
    defects = validate_checkpoint(data)
    if defects:
        raise Refusal(1, "broken checkpoint; defective keys: "
                         + ", ".join(defects))
    return data  # type: ignore[return-value]


# --------------------------------------------------------------- dispatch
# P2: CURRENT entry + reach + receipt PASS; stale / no-entry / reach
# outside / no-receipt refuse with distinct codes 10-16.
# Registry schema: {"agents": [{id, home, reach: [prefix], lifecycle,
#   computed_status, expires_at, source_sha256, current_sha256,
#   receipt_required, receipts: [{kind, status, ...}]}]}

def _reach_allowed(reach: str, prefixes: object) -> bool:
    if not isinstance(prefixes, list):
        return False
    target = str(reach).strip().replace("\\", "/")
    while target.startswith("./"):
        target = target[2:]
    if not target or target.startswith("/") or ".." in Path(target).parts:
        return False
    for prefix in prefixes:
        if not isinstance(prefix, str) or not prefix.strip():
            continue
        allowed = prefix.strip().replace("\\", "/").rstrip("/")
        while allowed.startswith("./"):
            allowed = allowed[2:]
        if allowed in {"", ".", "/"}:
            continue  # a root-wide prefix is not a whitelist
        if target == allowed or target.startswith(allowed + "/"):
            return True
    return False


def _receipt_file_readable(path: Path) -> bool:
    try:
        raw = path.read_bytes()
    except OSError:
        return False
    if not raw.strip():
        return False
    if path.suffix == ".json":
        try:
            json.loads(raw.decode("utf-8"))
        except (ValueError, UnicodeDecodeError):
            return False
    return True


def _registry_receipt_present(entry: dict) -> bool:
    receipts = entry.get("receipts")
    if not isinstance(receipts, list):
        return False
    return any(isinstance(r, dict)
               and r.get("status") in ("present", "present-self-run", "pass")
               for r in receipts)


def dispatch_check(registry: str | Path | dict, agent: str, reach: str,
                   receipt: str | Path | None = None) -> dict:
    """Return the registry entry on PASS; raise Refusal(10-16) otherwise."""
    if isinstance(registry, dict):
        data = registry
    else:
        data, error = _load_json(Path(registry))
        if error is not None:
            raise Refusal(16, f"registry unreadable: {error}")
    if not isinstance(data, dict) or not isinstance(data.get("agents"), list):
        raise Refusal(16, 'registry malformed: expected {"agents": [...]}')
    entry = next((a for a in data["agents"]
                  if isinstance(a, dict) and a.get("id") == agent), None)
    if entry is None:
        raise Refusal(10, f"no registry entry for agent {agent!r}")
    # lifecycle is "current" (string) or {"status": "current", ...}
    # (the Hive registry's dict form); anything else refuses.
    lifecycle = entry.get("lifecycle")
    lifecycle_status = lifecycle.get("status") \
        if isinstance(lifecycle, dict) else lifecycle
    if lifecycle_status != "current":
        raise Refusal(11, f"agent {agent!r} lifecycle status is "
                          f"{lifecycle_status!r}, not 'current'")
    expires = parse_timestamp(entry.get("expires_at"))
    if expires is None and isinstance(entry.get("expires_at"), str) \
            and re.fullmatch(r"\d{4}-\d{2}-\d{2}",
                             entry["expires_at"].strip()):
        # Date-only expiry (recheck-date form): valid through that
        # day, UTC — stale only once the date has passed.
        try:
            day = datetime.fromisoformat(entry["expires_at"].strip())
            expires = day.replace(hour=23, minute=59, second=59,
                                  tzinfo=timezone.utc)
        except ValueError:
            expires = None
    if expires is None:
        raise Refusal(12, f"agent {agent!r} expires_at missing or not a "
                          "timezone-aware ISO-8601 timestamp")
    if expires <= _now():
        raise Refusal(12, f"agent {agent!r} entry expired at "
                          f"{expires.isoformat()}")
    computed = entry.get("computed_status")
    if computed is not None and str(computed).upper() != "CURRENT":
        raise Refusal(13, f"agent {agent!r} entry is stale: "
                          f"computed_status is {computed!r}, not CURRENT")
    source_hash, current_hash = (entry.get("source_sha256"),
                                 entry.get("current_sha256"))
    if not source_hash or not current_hash or source_hash != current_hash:
        raise Refusal(13, f"agent {agent!r} entry is stale: source/current "
                          "hash mismatch or missing")
    if not _reach_allowed(reach, entry.get("reach")):
        raise Refusal(14, f"reach {reach!r} is not whitelisted for agent "
                          f"{agent!r}")
    if entry.get("receipt_required", True):
        file_ok = receipt is not None and _receipt_file_readable(Path(receipt))
        if not file_ok and not _registry_receipt_present(entry):
            raise Refusal(15, "receipt missing or unreadable; dispatch "
                              "requires a receipt")
    return entry


# ------------------------------------------------------------ permissions
# P3: standing grant allows; consumed/revoked/open refuse; missing
# files refuse. GRANTED.md / OPEN.md Markdown tables, status is the
# third column: | id | scope | status | source |  (source optional).

def parse_permission_table(text: str) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        cells = [c.strip() for c in stripped.strip("|").split("|")]
        if len(cells) < 3:
            continue
        if all(set(c) <= {"-", ":", " "} for c in cells):
            continue
        grant_id = cells[0]
        if grant_id.lower() == "id" and cells[1].lower() in ("scope",
                                                             "question"):
            continue
        if len(cells) == 3:
            scope, status, source = cells[1], cells[2].lower(), ""
        else:
            scope = " | ".join(cells[1:-2])
            status, source = cells[-2].lower(), cells[-1]
        if grant_id and scope:
            rows.append({"id": grant_id, "scope": scope,
                         "status": status, "source": source})
    return rows


def _scope_matches(scope: str, action: str) -> bool:
    s = " ".join(scope.lower().split())
    a = " ".join(action.lower().split())
    return len(s) >= 3 and bool(a) and (s in a or a in s)


def permissions_check(action: str, granted_path: str | Path,
                      open_path: str | Path) -> dict:
    """Return the granting row; raise Refusal(20/21/22) otherwise."""
    try:
        granted_rows = parse_permission_table(
            Path(granted_path).read_text(encoding="utf-8"))
        open_rows = parse_permission_table(
            Path(open_path).read_text(encoding="utf-8"))
    except OSError as exc:
        raise Refusal(22, "permission files missing or unreadable: "
                          f"{exc.filename or exc}")
    matches = [r for r in granted_rows if _scope_matches(r["scope"], action)]
    if matches:
        longest = max(len(r["scope"]) for r in matches)
        top = [r for r in matches if len(r["scope"]) == longest]
        if {r["status"] for r in top} <= GRANTING_STATUSES:
            return top[0]
        row = next(r for r in top if r["status"] not in GRANTING_STATUSES)
        reason = row["status"] if row["status"] in REFUSING_STATUSES \
            else f"non-granting status {row['status']!r}"
        raise Refusal(20, f"grant {row['id']} is {reason}; "
                          "it authorizes nothing")
    open_match = next((r for r in open_rows
                       if _scope_matches(r["scope"], action)), None)
    if open_match is not None:
        raise Refusal(21, f"action matches open question {open_match['id']} "
                          "only; OPEN authorizes nothing")
    raise Refusal(21, "no standing grant matches this action; "
                      "OPEN authorizes nothing")


# ---------------------------------------------------------------- receipt
# sha256 content hash + named verifier. Honestly labeled: this is NOT
# a cryptographic signature (anyone can recompute a hash).

RECEIPT_FIELDS = ("agent", "action", "verifier", "timestamp_utc")


def write_receipt(out: str | Path, *, agent: str, action: str,
                  verifier: str, map_version: str = "") -> dict:
    if not str(verifier).strip():
        raise Refusal(41, "receipt requires a named verifier")
    record = {"agent": agent, "action": action, "verifier": verifier,
              "map_version": map_version, "timestamp_utc": _iso_now(),
              "signature_label": RECEIPT_LABEL}
    record["content_sha256"] = _canonical_sha256(record)
    _write_new_json(Path(out), record, 40, "receipt")
    return record


def verify_receipt(path: str | Path) -> dict:
    data, error = _load_json(Path(path))
    if error is not None:
        raise Refusal(41, f"receipt invalid: {error}")
    if not isinstance(data, dict):
        raise Refusal(41, "receipt invalid: top level is not an object")
    problems = [f"missing or empty {f}" for f in RECEIPT_FIELDS
                if not isinstance(data.get(f), str)
                or not data[f].strip()]
    if not problems and parse_timestamp(data["timestamp_utc"]) is None:
        problems.append("timestamp_utc is not timezone-aware ISO-8601")
    if not isinstance(data.get("content_sha256"), str) \
            or not data["content_sha256"].strip():
        problems.append("missing content_sha256")
    if not problems:
        body = {k: v for k, v in data.items() if k != "content_sha256"}
        if _canonical_sha256(body) != data["content_sha256"]:
            problems.append("content_sha256 mismatch (tampered or corrupt)")
    if problems:
        raise Refusal(41, "receipt invalid: " + "; ".join(problems))
    return data


# ---------------------------------------------------------- founder record
# P4: fixture read returns the decision with its source; no-key /
# Access boundary refuses; the founder record is never public.
# Fixture/local format: {"decisions": [{id, question, decision,
# source}], "visibility": "private"} or a bare list of such objects.
# Live mode gates on the founder key env var being PRESENT only; the
# value is never printed, stored, logged, or passed to the fetcher
# (auth, if any, is the injected fetcher's own closure).

def _find_decision(payload: object, query: str) -> dict | None:
    decisions = payload.get("decisions") if isinstance(payload, dict) \
        else payload
    if not isinstance(decisions, list):
        return None
    for item in decisions:
        if isinstance(item, dict) and query in (str(item.get("id", "")),
                                                str(item.get("question", ""))):
            return item
    return None


def read_founder_record(query: str, *, mode: str = "fixture",
                        fixture_path: str | Path | None = None,
                        url: str | None = None, fetcher=None,
                        env: dict | None = None) -> dict:
    """Return {id, decision, source, ...}; raise Refusal(60/61/62)."""
    if mode == "fixture":
        if fixture_path is None:
            raise Refusal(62, "fixture mode requires a local fixture file")
        data, error = _load_json(Path(fixture_path))
        if error is not None:
            raise Refusal(62, f"founder record fixture unreadable: {error}")
        if isinstance(data, dict) \
                and str(data.get("visibility", "")).lower() == "public":
            raise Refusal(61, "founder record marked public; refusing — "
                              "the founder record is never public")
        found = _find_decision(data, query)
        if found is None or not found.get("decision") \
                or not found.get("source"):
            raise Refusal(62, f"no decided founder record for {query!r} "
                              "with a source; unknown stays unknown")
        return found
    if mode == "live":
        environ = os.environ if env is None else env
        if not environ.get(FOUNDER_KEY_ENV):
            raise Refusal(60, f"live founder-record read refused: "
                              f"{FOUNDER_KEY_ENV} is not present in the "
                              "environment (value never printed or stored)")
        if fetcher is None:
            raise Refusal(61, "Access boundary: no live fetcher supplied, "
                              "so no live founder-record fetch was "
                              "performed; the record sits behind Access "
                              "and is never public — merged/filed is not "
                              "proof of a live read")
        status, payload = fetcher(url)
        if status != 200:
            raise Refusal(61, f"Access boundary: live founder-record fetch "
                              f"returned HTTP {status} (redirect/denial); "
                              "refusing — never public, no decision "
                              "claimed")
        found = _find_decision(payload, query)
        if found is None or not found.get("decision") \
                or not found.get("source"):
            raise Refusal(62, f"live founder record has no decided entry "
                              f"for {query!r} with a source")
        return found
    raise Refusal(2, f"unknown founder-record mode {mode!r}")


# ---------------------------------------------------------------- gateway
# P5: health 500/non-200 refuses the live claim; the chat path
# requires a valid receipt AND a healthy gateway; no keys in code.
# Fetcher is injectable: fetcher(url) -> status int, or (status, body).

def _fetch_status(url: str | None, status_code: int | None,
                  fetcher) -> int:
    if status_code is not None:
        return int(status_code)
    if fetcher is not None:
        result = fetcher(url)
        return int(result[0] if isinstance(result, tuple) else result)
    if not url:
        raise Refusal(70, "gateway health refused: no URL, status, or "
                          "fetcher supplied; live claim not made")
    try:
        with urllib.request.urlopen(url, timeout=10) as response:
            return int(response.status)
    except Exception as exc:  # HTTPError carries .code; others refuse
        code = getattr(exc, "code", None)
        if isinstance(code, int):
            return code
        raise Refusal(70, f"gateway health check failed ({type(exc).__name__}"
                          "); live claim refused")


def gateway_health(url: str | None = None, *,
                   status_code: int | None = None, fetcher=None) -> dict:
    """Return health dict on 200; non-200 -> Refusal(70), no live claim."""
    status = _fetch_status(url, status_code, fetcher)
    if status != 200:
        raise Refusal(70, f"gateway health HTTP {status} (not 200); "
                          "live claim refused — merged is not "
                          "verified-live")
    return {"status": status, "healthy": True, "live_claim_allowed": True}


def gateway_chat_check(receipt: str | Path | None, *,
                       url: str | None = None,
                       status_code: int | None = None, fetcher=None) -> dict:
    """Chat path gate: valid receipt first, then healthy gateway."""
    if receipt is None:
        raise Refusal(71, "gateway chat path refused: receipt required")
    try:
        verify_receipt(receipt)
    except Refusal as exc:
        raise Refusal(71, f"gateway chat path refused: {exc.message}")
    health = gateway_health(url, status_code=status_code, fetcher=fetcher)
    return {"chat_allowed": True, **health}


# ---------------------------------------------------------- workforce ops
# P6: the 7 ops as local contract functions over a state JSON file.
# No hosting, no credentials, no sending: messages.send is draft-only.
# State: {identities: {}, projects: {}, skills: [], tasks: {},
#         messages: [], handoffs: []}

OPS = ("identity.register", "project.state.get", "skills.discover",
       "tasks.register", "messages.send", "handoffs.create",
       "validation.check")

_EMPTY_STATE = {"identities": {}, "projects": {}, "skills": [],
                "tasks": {}, "messages": [], "handoffs": []}


def load_state(path: str | Path) -> dict:
    p = Path(path)
    if not p.exists():
        return json.loads(json.dumps(_EMPTY_STATE))
    data, error = _load_json(p)
    if error is not None or not isinstance(data, dict):
        raise Refusal(83, f"state file malformed: {error or 'not an object'}")
    state = json.loads(json.dumps(_EMPTY_STATE))
    state.update(data)
    return state


def save_state(path: str | Path, state: dict) -> None:
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(p.suffix + ".tmp")
    tmp.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")
    tmp.replace(p)  # atomic; state file is meant to be updated in place


def _require(params: dict, *keys: str) -> None:
    missing = [k for k in keys
               if params.get(k) is None
               or (isinstance(params.get(k), str)
                   and not params[k].strip())]
    if missing:
        raise Refusal(83, "missing required params: " + ", ".join(missing))


def run_op(op: str, params: dict, state: dict) -> dict:
    """Execute one op against ``state`` (mutated in place on success)."""
    if op not in OPS:
        raise Refusal(82, f"unknown operation {op!r}; known: {list(OPS)}")
    params = params or {}

    if op == "identity.register":
        _require(params, "id")
        if params["id"] in state["identities"]:
            raise Refusal(84, f"identity {params['id']!r} already registered")
        record = {"id": params["id"], "home": params.get("home", ""),
                  "registered_at": _iso_now()}
        state["identities"][params["id"]] = record
        return {"ok": True, "identity": record}

    if op == "project.state.get":
        _require(params, "project_id")
        project = state["projects"].get(params["project_id"])
        if project is None:
            raise Refusal(85, f"no such project {params['project_id']!r} "
                              "in state; unknown stays unknown")
        return {"ok": True, "project_id": params["project_id"],
                "project": project}

    if op == "skills.discover":
        query = str(params.get("query", "")).lower()
        domain = str(params.get("domain", "")).lower()
        found = []
        for skill in state["skills"]:
            if not isinstance(skill, dict):
                continue
            hay = " ".join(str(skill.get(k, "")) for k in
                           ("id", "name", "description")).lower()
            domains = [str(d).lower() for d in skill.get("domains", [])]
            if query and query not in hay:
                continue
            if domain and domain not in domains:
                continue
            found.append(skill)
        return {"ok": True, "skills": found, "count": len(found)}

    if op == "tasks.register":
        _require(params, "task_id", "owner")
        existing = state["tasks"].get(params["task_id"])
        if existing is not None:
            if existing.get("owner") != params["owner"]:
                raise Refusal(80, f"task {params['task_id']!r} already "
                                  f"owned by {existing.get('owner')!r}; "
                                  "double-own refused")
            return {"ok": True, "task": existing, "idempotent": True}
        record = {"task_id": params["task_id"], "owner": params["owner"],
                  "title": params.get("title", ""),
                  "registered_at": _iso_now()}
        state["tasks"][params["task_id"]] = record
        return {"ok": True, "task": record}

    if op == "messages.send":
        _require(params, "to", "body")
        # Draft-only by contract: this harness never sends anything.
        draft = {"to": params["to"], "body": params["body"],
                 "status": "draft_only", "sent": False,
                 "drafted_at": _iso_now()}
        state["messages"].append(draft)
        return {"ok": True, "message": draft,
                "note": "draft only; nothing was sent"}

    if op == "handoffs.create":
        _require(params, "from_agent", "to_agent", "checkpoint")
        try:
            checkpoint = recover_checkpoint(params["checkpoint"])
        except Refusal as exc:
            raise Refusal(81, f"handoff blocked: invalid checkpoint "
                              f"({exc.message})")
        record = {"from_agent": params["from_agent"],
                  "to_agent": params["to_agent"],
                  "checkpoint_id": checkpoint["checkpoint_id"],
                  "ledger_entry_id": checkpoint["ledger_entry_id"],
                  "created_at": _iso_now()}
        state["handoffs"].append(record)
        return {"ok": True, "handoff": record}

    # validation.check
    problems = []
    for key, kind in (("identities", dict), ("projects", dict),
                      ("skills", list), ("tasks", dict),
                      ("messages", list), ("handoffs", list)):
        if not isinstance(state.get(key), kind):
            problems.append(f"state.{key} is not a {kind.__name__}")
    for task_id, task in (state.get("tasks") or {}).items():
        if not isinstance(task, dict) or not task.get("owner"):
            problems.append(f"task {task_id!r} has no owner")
    if params.get("checkpoint"):
        defects = []
        data, error = _load_json(Path(params["checkpoint"]))
        if error is not None:
            problems.append(f"checkpoint unreadable: {error}")
        else:
            defects = validate_checkpoint(data)
            problems += [f"checkpoint defective key: {d}" for d in defects]
    if problems:
        raise Refusal(83, "validation failed: " + "; ".join(problems))
    return {"ok": True, "valid": True,
            "counts": {k: len(state[k]) for k in _EMPTY_STATE}}


def run_op_on_file(op: str, params: dict, state_path: str | Path) -> dict:
    state = load_state(state_path)
    result = run_op(op, params, state)
    save_state(state_path, state)
    return result


# ----------------------------------------------------- two-layer routing
# P7: domain first, preference second. A candidate needs DEMONSTRATED
# evidence for the domain to be eligible at all; preference order only
# ranks the eligible. No demonstrated evidence = refuse/unknown, never
# a brand-name ranking.
# Candidate: {id, domains: [..], evidence: {domain: "demonstrated"|..}
#             or evidence_label, preference_rank: int}

def _has_demonstrated_evidence(candidate: dict, domain: str) -> bool:
    evidence = candidate.get("evidence")
    if isinstance(evidence, dict):
        value = evidence.get(domain)
        if isinstance(value, dict):
            return str(value.get("label", "")).lower() == "demonstrated" \
                or value.get("demonstrated") is True
        return str(value).lower() == "demonstrated"
    if domain in (candidate.get("domains") or []):
        return str(candidate.get("evidence_label", "")).lower() \
            == "demonstrated"
    return False


def route_two_layer(domain: str, candidates: list[dict],
                    preference_order: list[str] | None = None) -> dict:
    eligible = [c for c in candidates
                if isinstance(c, dict) and c.get("id")
                and _has_demonstrated_evidence(c, domain)]
    if not eligible:
        raise Refusal(90, f"no candidate with demonstrated evidence for "
                          f"domain {domain!r}; refusing — unknown stays "
                          "unknown, no brand ranking")
    if preference_order:
        rank = {cid: i for i, cid in enumerate(preference_order)}
        eligible.sort(key=lambda c: rank.get(c["id"], len(rank)))
    else:
        eligible.sort(key=lambda c: c.get("preference_rank")
                      if isinstance(c.get("preference_rank"), (int, float))
                      else float("inf"))
    chosen = eligible[0]
    return {"domain": domain, "chosen": chosen["id"],
            "eligible": [c["id"] for c in eligible],
            "evidence": "demonstrated",
            "layer_order": ["domain+evidence", "preference"]}


# --------------------------------------------------------------- root map
# P8: Hive root-map.json schema {version, pinned_sha, routes:
# [{question_type, destination, local_context, lifecycle, stop}],
# gaps: [{topic, note}]}. Exits 0/3/4/5/6 (2 invalid, 7 missing path).

def validate_root_map(data: object) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["root map top level is not an object"]
    if not data.get("version"):
        errors.append("missing version")
    if not data.get("pinned_sha"):
        errors.append("missing pinned_sha")
    routes = data.get("routes")
    if not isinstance(routes, list):
        errors.append("routes is not a list")
        routes = []
    for i, route in enumerate(routes):
        if not isinstance(route, dict):
            errors.append(f"routes[{i}] is not an object")
            continue
        for field in ("question_type", "destination", "local_context",
                      "lifecycle", "stop"):
            if not route.get(field):
                errors.append(f"routes[{i}] missing {field}")
    gaps = data.get("gaps")
    if not isinstance(gaps, list):
        errors.append("gaps is not a list")
        gaps = []
    for i, gap in enumerate(gaps):
        if not isinstance(gap, dict) or not gap.get("topic") \
                or not gap.get("note"):
            errors.append(f"gaps[{i}] needs topic and note")
    return errors


def _load_root_map(path: str | Path) -> dict:
    data, error = _load_json(Path(path))
    if error is not None:
        raise Refusal(2, error)
    errors = validate_root_map(data)
    if errors:
        raise Refusal(2, "invalid root map: " + "; ".join(errors))
    return data  # type: ignore[return-value]


def root_map_route(map_path: str | Path, question_type: str, *,
                   founder_direction: bool = False) -> dict:
    data = _load_root_map(map_path)
    route = next((r for r in data["routes"]
                  if r.get("question_type") == question_type), None)
    if route is None:
        raise Refusal(5, f"GAP: no route for question type "
                         f"{question_type!r}; unknown stays unknown")
    if route.get("stop") == "founder-only":
        raise Refusal(4, f"founder-only stop for question type "
                         f"{question_type!r} (destination: "
                         f"{route['destination']})")
    if route.get("lifecycle") in ("gap", "orphaned") \
            and not founder_direction:
        raise Refusal(3, f"route lifecycle is {route['lifecycle']!r}; "
                         "routing requires founder direction")
    return route


def root_map_check(map_path: str | Path, *,
                   current_sha: str | None = None,
                   repo: str | Path | None = None,
                   check_paths: bool = False) -> dict:
    data = _load_root_map(map_path)
    if check_paths:
        base = Path(repo or ".")
        missing = [r["destination"] for r in data["routes"]
                   if not (base / r["destination"]).exists()]
        if missing:
            raise Refusal(7, "destination does not exist: "
                             + ", ".join(missing))
    if current_sha and current_sha != data.get("pinned_sha"):
        raise Refusal(6, f"STALE: root map pinned at {data['pinned_sha']} "
                         f"but current SHA is {current_sha}; re-verify "
                         "routes before trusting them")
    return {"version": data["version"], "pinned_sha": data["pinned_sha"],
            "routes": len(data["routes"]), "gaps": len(data["gaps"])}


# -------------------------------------------------------------------- CLI

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="hive_wiring",
        description="Hive wiring harness core (provider-neutral).")
    sub = parser.add_subparsers(dest="command", required=True)

    p = sub.add_parser("checkpoint")
    s = p.add_subparsers(dest="sub", required=True)
    q = s.add_parser("create")
    q.add_argument("--out", required=True)
    q.add_argument("--ledger-entry-id", required=True)
    q.add_argument("--agent", required=True)
    q.add_argument("--summary", default="")
    q.add_argument("--next-action", default="")
    q.add_argument("--status", default=None,
                   help="accepted but ignored; always written partial")
    q = s.add_parser("recover")
    q.add_argument("--checkpoint", required=True)

    p = sub.add_parser("dispatch")
    s = p.add_subparsers(dest="sub", required=True)
    q = s.add_parser("check")
    q.add_argument("--registry", required=True)
    q.add_argument("--agent", required=True)
    q.add_argument("--reach", required=True)
    q.add_argument("--receipt", default=None)

    p = sub.add_parser("permissions")
    s = p.add_subparsers(dest="sub", required=True)
    q = s.add_parser("check")
    q.add_argument("--repo", default=None)
    q.add_argument("--granted", default=None)
    q.add_argument("--open", dest="open_path", default=None)
    q.add_argument("--action", required=True)

    p = sub.add_parser("receipt")
    s = p.add_subparsers(dest="sub", required=True)
    q = s.add_parser("write")
    q.add_argument("--out", required=True)
    q.add_argument("--agent", required=True)
    q.add_argument("--action", required=True)
    q.add_argument("--verifier", required=True)
    q.add_argument("--map-version", default="")
    q = s.add_parser("verify")
    q.add_argument("--file", required=True)

    p = sub.add_parser("founder-record")
    s = p.add_subparsers(dest="sub", required=True)
    q = s.add_parser("read")
    q.add_argument("--query", required=True)
    q.add_argument("--mode", choices=("fixture", "live"), default="fixture")
    q.add_argument("--fixture", default=None)
    q.add_argument("--url", default=None)

    p = sub.add_parser("gateway")
    s = p.add_subparsers(dest="sub", required=True)
    q = s.add_parser("health")
    q.add_argument("--url", default=None)
    q.add_argument("--status-code", type=int, default=None,
                   help="injectable status (tests/fixtures)")
    q = s.add_parser("chat-check")
    q.add_argument("--url", default=None)
    q.add_argument("--status-code", type=int, default=None)
    q.add_argument("--receipt", default=None)

    p = sub.add_parser("ops")
    p.add_argument("--state", required=True)
    p.add_argument("--op", required=True, choices=OPS)
    p.add_argument("--params-json", default="{}")

    p = sub.add_parser("routing")
    s = p.add_subparsers(dest="sub", required=True)
    q = s.add_parser("route")
    q.add_argument("--domain", required=True)
    q.add_argument("--candidates-json", required=True,
                   help="JSON list of candidate objects")
    q.add_argument("--preference", default="",
                   help="comma-separated candidate ids, best first")

    p = sub.add_parser("root-map")
    s = p.add_subparsers(dest="sub", required=True)
    q = s.add_parser("route")
    q.add_argument("--map", required=True)
    q.add_argument("--question-type", required=True)
    q.add_argument("--founder-direction", action="store_true")
    q = s.add_parser("check")
    q.add_argument("--map", required=True)
    q.add_argument("--current-sha", default=None)
    q.add_argument("--repo", default=".")
    q.add_argument("--check-paths", action="store_true")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.command == "checkpoint" and args.sub == "create":
            record = create_checkpoint(
                args.out, ledger_entry_id=args.ledger_entry_id,
                agent=args.agent, summary=args.summary,
                next_action=args.next_action, status=args.status)
            print(f"checkpoint written: {args.out}")
            print(f"checkpoint_id: {record['checkpoint_id']}")
            print(f"ledger_entry_id: {record['ledger_entry_id']}")
            print(f"timestamp_utc: {record['timestamp_utc']}")
            print("status: partial")
        elif args.command == "checkpoint":  # recover
            record = recover_checkpoint(args.checkpoint)
            print(f"checkpoint_id: {record['checkpoint_id']}")
            print(f"ledger_entry_id: {record['ledger_entry_id']}")
            print(f"timestamp_utc: {record['timestamp_utc']}")
            print(f"status: {record['status']}")
            print(f"agent: {record['agent']}")
            print(f"summary: {record['summary']}")
            print(f"next_action: {record['next_action']}")
        elif args.command == "dispatch":
            entry = dispatch_check(args.registry, args.agent, args.reach,
                                   receipt=args.receipt)
            print(f"DISPATCH ALLOWED: agent {entry['id']}")
            print(f"home: {entry.get('home', '')}")
            print(f"reach: {args.reach}")
        elif args.command == "permissions":
            base = Path(args.repo) if args.repo else None
            granted = args.granted or (base / "permissions" / "GRANTED.md"
                                       if base else None)
            open_path = args.open_path or (base / "permissions" / "OPEN.md"
                                           if base else None)
            if not granted or not open_path:
                raise Refusal(22, "permission files missing: pass --repo "
                                  "or --granted/--open")
            row = permissions_check(args.action, granted, open_path)
            print(f"GRANTED {row['id']}: {row['scope']} ({row['status']})")
        elif args.command == "receipt" and args.sub == "write":
            record = write_receipt(args.out, agent=args.agent,
                                   action=args.action,
                                   verifier=args.verifier,
                                   map_version=args.map_version)
            print(f"receipt written: {args.out}")
            print(f"content_sha256: {record['content_sha256']}")
            print(f"verifier: {record['verifier']}")
            print(f"signature_label: {record['signature_label']}")
        elif args.command == "receipt":
            record = verify_receipt(args.file)
            print(f"RECEIPT OK: agent {record['agent']}, action "
                  f"{record['action']}, verifier {record['verifier']}, "
                  f"timestamp_utc {record['timestamp_utc']}")
            print(f"signature_label: {record.get('signature_label', '')}")
        elif args.command == "founder-record":
            found = read_founder_record(args.query, mode=args.mode,
                                        fixture_path=args.fixture,
                                        url=args.url)
            print(f"id: {found.get('id', '')}")
            print(f"decision: {found['decision']}")
            print(f"source: {found['source']}")
        elif args.command == "gateway" and args.sub == "health":
            health = gateway_health(args.url, status_code=args.status_code)
            print(f"gateway health: HTTP {health['status']} healthy; "
                  "live claim allowed")
        elif args.command == "gateway":
            result = gateway_chat_check(args.receipt, url=args.url,
                                        status_code=args.status_code)
            print(f"gateway chat allowed: HTTP {result['status']} "
                  "healthy, receipt valid")
        elif args.command == "ops":
            try:
                params = json.loads(args.params_json)
            except json.JSONDecodeError as exc:
                raise Refusal(83, f"invalid --params-json: {exc}")
            if not isinstance(params, dict):
                raise Refusal(83, "--params-json must be a JSON object")
            print(json.dumps(run_op_on_file(args.op, params, args.state),
                             indent=2))
        elif args.command == "routing":
            try:
                candidates = json.loads(args.candidates_json)
            except json.JSONDecodeError as exc:
                raise Refusal(2, f"invalid --candidates-json: {exc}")
            preference = [p for p in args.preference.split(",") if p] or None
            print(json.dumps(route_two_layer(args.domain, candidates,
                                             preference), indent=2))
        elif args.command == "root-map" and args.sub == "route":
            route = root_map_route(args.map, args.question_type,
                                   founder_direction=args.founder_direction)
            for field in ("question_type", "destination", "local_context",
                          "lifecycle", "stop"):
                print(f"{field}: {route[field]}")
        elif args.command == "root-map":
            info = root_map_check(args.map, current_sha=args.current_sha,
                                  repo=args.repo,
                                  check_paths=args.check_paths)
            print(f"ROOT-MAP OK: version {info['version']}, pinned_sha "
                  f"{info['pinned_sha']}, {info['routes']} routes, "
                  f"{info['gaps']} gaps")
        return 0
    except Refusal as exc:
        print(f"REFUSE: {exc.message}")
        return exc.code


if __name__ == "__main__":
    sys.exit(main())
