#!/usr/bin/env python3
"""Tests for hive_wiring.py — pass lines P1-P8 (LEDGER.md 2026-12-12).

All fixtures are temp files created here; no repo data is read.
Run: python3 -m unittest test_hive_wiring -v
"""
import contextlib
import hashlib
import io
import json
import os
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest import mock

import hive_wiring as hw

FUTURE = (datetime.now(timezone.utc) + timedelta(days=30)).isoformat()
PAST = (datetime.now(timezone.utc) - timedelta(days=1)).isoformat()
HASH = hashlib.sha256(b"source").hexdigest()


def run_cli(argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = hw.main(argv)
    return code, out.getvalue()


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def write_json(self, name, data):
        path = self.dir / name
        path.write_text(json.dumps(data), encoding="utf-8")
        return path


class TestP1Checkpoint(Base):
    def test_round_trip_partial_ledger_iso(self):
        path = self.dir / "cp.json"
        rec = hw.create_checkpoint(path, ledger_entry_id="P1",
                                   agent="tester", summary="s",
                                   next_action="n", status="complete")
        self.assertEqual(rec["status"], "partial")  # never self-certify
        self.assertEqual(rec["ledger_entry_id"], "P1")
        self.assertIsNotNone(hw.parse_timestamp(rec["timestamp_utc"]))
        self.assertTrue(rec["timestamp_utc"].endswith("Z"))
        recovered = hw.recover_checkpoint(path)
        self.assertEqual(recovered["checkpoint_id"], rec["checkpoint_id"])
        code, out = run_cli(["checkpoint", "recover",
                             "--checkpoint", str(path)])
        self.assertEqual(code, 0)
        self.assertIn("status: partial", out)

    def test_overwrite_refused(self):
        path = self.dir / "cp.json"
        hw.create_checkpoint(path, ledger_entry_id="P1", agent="a")
        with self.assertRaises(hw.Refusal) as ctx:
            hw.create_checkpoint(path, ledger_entry_id="P1", agent="a")
        self.assertEqual(ctx.exception.code, 51)
        code, out = run_cli(["checkpoint", "create", "--out", str(path),
                             "--ledger-entry-id", "P1", "--agent", "a"])
        self.assertEqual(code, 51)
        self.assertIn("overwrite", out)

    def test_broken_exit1_named_keys(self):
        path = self.write_json("bad.json", {"status": "complete",
                                            "timestamp_utc": "yesterday"})
        with self.assertRaises(hw.Refusal) as ctx:
            hw.recover_checkpoint(path)
        self.assertEqual(ctx.exception.code, 1)
        for key in ("checkpoint_id", "ledger_entry_id", "timestamp_utc",
                    "status", "agent"):
            self.assertIn(key, ctx.exception.message)
        code, out = run_cli(["checkpoint", "recover",
                             "--checkpoint", str(path)])
        self.assertEqual(code, 1)
        self.assertIn("ledger_entry_id", out)

    def test_broken_missing_and_malformed(self):
        code, _ = run_cli(["checkpoint", "recover", "--checkpoint",
                           str(self.dir / "nope.json")])
        self.assertEqual(code, 1)
        bad = self.dir / "bad2.json"
        bad.write_text("{not json", encoding="utf-8")
        code, _ = run_cli(["checkpoint", "recover",
                           "--checkpoint", str(bad)])
        self.assertEqual(code, 1)


def agent_entry(**over):
    entry = {"id": "kai-el", "home": "agents/kai-el",
             "reach": ["docs/", "agents/kai-el"],
             "lifecycle": "current", "computed_status": "CURRENT",
             "expires_at": FUTURE, "source_sha256": HASH,
             "current_sha256": HASH, "receipt_required": True,
             "receipts": [{"kind": "persona-suite", "status": "present"}]}
    entry.update(over)
    return entry


class TestP2Dispatch(Base):
    def registry(self, *entries):
        return self.write_json("agent_registry.json",
                               {"agents": list(entries)})

    def check(self, reg, agent="kai-el", reach="docs/guide.md", **kw):
        return hw.dispatch_check(reg, agent, reach, **kw)

    def assert_code(self, code, fn):
        with self.assertRaises(hw.Refusal) as ctx:
            fn()
        self.assertEqual(ctx.exception.code, code)

    def test_current_reach_receipt_pass(self):
        entry = self.check(self.registry(agent_entry()))
        self.assertEqual(entry["id"], "kai-el")
        code, out = run_cli(["dispatch", "check", "--registry",
                             str(self.registry(agent_entry())),
                             "--agent", "kai-el", "--reach", "docs/x.md"])
        self.assertEqual(code, 0)
        self.assertIn("DISPATCH ALLOWED", out)

    def test_no_entry_10(self):
        self.assert_code(10, lambda: self.check(
            self.registry(agent_entry()), agent="ghost"))

    def test_lifecycle_11(self):
        self.assert_code(11, lambda: self.check(
            self.registry(agent_entry(lifecycle="orphaned"))))

    def test_expired_and_bad_expiry_12(self):
        self.assert_code(12, lambda: self.check(
            self.registry(agent_entry(expires_at=PAST))))
        self.assert_code(12, lambda: self.check(
            self.registry(agent_entry(expires_at="soon"))))

    def test_stale_computed_status_13(self):
        self.assert_code(13, lambda: self.check(
            self.registry(agent_entry(computed_status="STALE"))))

    def test_stale_hash_mismatch_13(self):
        self.assert_code(13, lambda: self.check(self.registry(
            agent_entry(current_sha256=hashlib.sha256(b"x").hexdigest()))))

    def test_reach_outside_14(self):
        reg = self.registry(agent_entry())
        self.assert_code(14, lambda: self.check(reg, reach="secrets/x"))
        self.assert_code(14, lambda: self.check(reg, reach="../docs/x"))
        self.assert_code(14, lambda: self.check(reg, reach="/docs/x"))
        self.assert_code(14, lambda: self.check(reg, reach="docs-evil/x"))

    def test_no_receipt_15(self):
        reg = self.registry(agent_entry(receipts=[]))
        self.assert_code(15, lambda: self.check(reg))
        self.assert_code(15, lambda: self.check(
            reg, receipt=self.dir / "missing.json"))
        # a readable receipt file satisfies the gate
        receipt = self.dir / "r.json"
        hw.write_receipt(receipt, agent="kai-el", action="dispatch",
                         verifier="tester")
        self.assertEqual(self.check(reg, receipt=receipt)["id"], "kai-el")
        # receipt not required -> passes without one
        reg2 = self.registry(agent_entry(receipts=[],
                                         receipt_required=False))
        self.assertEqual(self.check(reg2)["id"], "kai-el")

    def test_hive_registry_dict_lifecycle_date_expiry(self):
        # The landed agent_registry.json shape: lifecycle dict +
        # date-only expires_at + present-self-run receipt.
        future_date = (datetime.now(timezone.utc)
                       + timedelta(days=5)).date().isoformat()
        entry = agent_entry(
            lifecycle={"status": "current", "recheck_date": future_date},
            expires_at=future_date,
            receipts=[{"kind": "persona-suite",
                       "status": "present-self-run"}])
        self.assertEqual(self.check(self.registry(entry))["id"], "kai-el")
        past_date = (datetime.now(timezone.utc)
                     - timedelta(days=1)).date().isoformat()
        self.assert_code(12, lambda: self.check(self.registry(
            agent_entry(lifecycle={"status": "current"},
                        expires_at=past_date))))
        self.assert_code(11, lambda: self.check(self.registry(
            agent_entry(lifecycle={"status": "orphaned"}))))

    def test_registry_malformed_16(self):
        self.assert_code(16, lambda: self.check(self.dir / "nope.json"))
        self.assert_code(16, lambda: self.check(
            self.write_json("bad.json", {"entries": []})))


class TestP3Permissions(Base):
    def setUp(self):
        super().setUp()
        (self.dir / "permissions").mkdir()
        self.granted = self.dir / "permissions" / "GRANTED.md"
        self.open_ = self.dir / "permissions" / "OPEN.md"
        self.granted.write_text(
            "| id | scope | status | source |\n|---|---|---|---|\n"
            "| G-1 | edit docs | standing | 2026-12-09 |\n"
            "| G-2 | publish release | consumed | 2026-12-10 |\n"
            "| G-3 | spend money | revoked | 2026-12-10 |\n",
            encoding="utf-8")
        self.open_.write_text(
            "| id | scope | status | source |\n|---|---|---|---|\n"
            "| Q-1 | flip switch | standing | open question |\n",
            encoding="utf-8")

    def test_standing_allows(self):
        row = hw.permissions_check("edit docs", self.granted, self.open_)
        self.assertEqual(row["id"], "G-1")
        code, out = run_cli(["permissions", "check", "--repo",
                             str(self.dir), "--action", "edit docs"])
        self.assertEqual((code, "GRANTED G-1" in out), (0, True))

    def test_consumed_revoked_refuse_20(self):
        for action in ("publish release", "spend money"):
            with self.assertRaises(hw.Refusal) as ctx:
                hw.permissions_check(action, self.granted, self.open_)
            self.assertEqual(ctx.exception.code, 20)

    def test_open_authorizes_nothing_21(self):
        with self.assertRaises(hw.Refusal) as ctx:
            hw.permissions_check("flip switch", self.granted, self.open_)
        self.assertEqual(ctx.exception.code, 21)
        with self.assertRaises(hw.Refusal) as ctx:
            hw.permissions_check("unknown thing", self.granted, self.open_)
        self.assertEqual(ctx.exception.code, 21)

    def test_missing_files_refuse_22(self):
        with self.assertRaises(hw.Refusal) as ctx:
            hw.permissions_check("edit docs", self.dir / "x.md", self.open_)
        self.assertEqual(ctx.exception.code, 22)
        code, _ = run_cli(["permissions", "check", "--repo",
                           str(self.dir / "empty"), "--action", "edit docs"])
        self.assertEqual(code, 22)


class TestReceipt(Base):
    def test_write_verify_hash_verifier_label(self):
        path = self.dir / "receipt.json"
        rec = hw.write_receipt(path, agent="a", action="act",
                               verifier="v", map_version="1")
        self.assertEqual(len(rec["content_sha256"]), 64)
        self.assertIn("NOT a cryptographic signature",
                      rec["signature_label"])
        self.assertEqual(hw.verify_receipt(path)["verifier"], "v")
        code, out = run_cli(["receipt", "verify", "--file", str(path)])
        self.assertEqual(code, 0)
        self.assertIn("NOT a cryptographic signature", out)

    def test_overwrite_refused_40(self):
        path = self.dir / "receipt.json"
        hw.write_receipt(path, agent="a", action="x", verifier="v")
        with self.assertRaises(hw.Refusal) as ctx:
            hw.write_receipt(path, agent="a", action="x", verifier="v")
        self.assertEqual(ctx.exception.code, 40)

    def test_tamper_and_missing_verifier_41(self):
        path = self.dir / "receipt.json"
        hw.write_receipt(path, agent="a", action="x", verifier="v")
        data = json.loads(path.read_text())
        data["action"] = "tampered"
        path.write_text(json.dumps(data))
        with self.assertRaises(hw.Refusal) as ctx:
            hw.verify_receipt(path)
        self.assertEqual(ctx.exception.code, 41)
        bare = self.write_json("bare.json", {"agent": "a", "action": "x",
                                             "timestamp_utc": FUTURE})
        with self.assertRaises(hw.Refusal) as ctx:
            hw.verify_receipt(bare)
        self.assertEqual(ctx.exception.code, 41)
        self.assertIn("verifier", ctx.exception.message)


class TestP4FounderRecord(Base):
    def fixture(self, **over):
        data = {"visibility": "private", "decisions": [
            {"id": "Q-022", "question": "constitution viewer?",
             "decision": "read-only skeleton", "source": "2026-12-10"}]}
        data.update(over)
        return self.write_json("founder.json", data)

    def test_fixture_returns_decision_with_source(self):
        found = hw.read_founder_record("Q-022", fixture_path=self.fixture())
        self.assertEqual(found["decision"], "read-only skeleton")
        self.assertEqual(found["source"], "2026-12-10")
        code, out = run_cli(["founder-record", "read", "--query", "Q-022",
                             "--fixture", str(self.fixture())])
        self.assertEqual(code, 0)
        self.assertIn("source: 2026-12-10", out)

    def test_fixture_unknown_and_public_refuse(self):
        with self.assertRaises(hw.Refusal) as ctx:
            hw.read_founder_record("Q-999", fixture_path=self.fixture())
        self.assertEqual(ctx.exception.code, 62)
        with self.assertRaises(hw.Refusal) as ctx:
            hw.read_founder_record(
                "Q-022", fixture_path=self.fixture(visibility="public"))
        self.assertEqual(ctx.exception.code, 61)

    def test_live_no_key_refuses_60(self):
        with self.assertRaises(hw.Refusal) as ctx:
            hw.read_founder_record("Q-022", mode="live", env={})
        self.assertEqual(ctx.exception.code, 60)
        with mock.patch.dict(os.environ, {}, clear=True):
            code, out = run_cli(["founder-record", "read", "--query",
                                 "Q-022", "--mode", "live"])
        self.assertEqual(code, 60)
        self.assertIn(hw.FOUNDER_KEY_ENV, out)

    def test_live_access_boundary_61_key_never_printed(self):
        secret = "dummy-secret-value"
        env = {hw.FOUNDER_KEY_ENV: secret}
        with self.assertRaises(hw.Refusal) as ctx:  # no fetcher
            hw.read_founder_record("Q-022", mode="live", env=env)
        self.assertEqual(ctx.exception.code, 61)
        self.assertIn("Access boundary", ctx.exception.message)
        self.assertNotIn(secret, ctx.exception.message)
        with self.assertRaises(hw.Refusal) as ctx:  # Access redirect
            hw.read_founder_record("Q-022", mode="live", env=env,
                                   fetcher=lambda url: (302, None))
        self.assertEqual(ctx.exception.code, 61)
        self.assertNotIn(secret, ctx.exception.message)

    def test_live_fetcher_200_returns_decision(self):
        payload = {"decisions": [{"id": "Q-1", "decision": "yes",
                                  "source": "live fixture"}]}
        found = hw.read_founder_record(
            "Q-1", mode="live", env={hw.FOUNDER_KEY_ENV: "x"},
            fetcher=lambda url: (200, payload))
        self.assertEqual(found["decision"], "yes")


class TestP5Gateway(Base):
    def test_health_200_allows_live_claim(self):
        health = hw.gateway_health(status_code=200)
        self.assertTrue(health["live_claim_allowed"])
        self.assertTrue(hw.gateway_health(fetcher=lambda u: 200)["healthy"])
        code, _ = run_cli(["gateway", "health", "--status-code", "200"])
        self.assertEqual(code, 0)

    def test_health_500_refuses_live_claim(self):
        for status in (500, 404, 302):
            with self.assertRaises(hw.Refusal) as ctx:
                hw.gateway_health(status_code=status)
            self.assertEqual(ctx.exception.code, 70)
            self.assertIn("live claim refused", ctx.exception.message)
        code, out = run_cli(["gateway", "health", "--status-code", "500"])
        self.assertEqual(code, 70)
        self.assertIn("merged is not verified-live", out)
        with self.assertRaises(hw.Refusal) as ctx:
            hw.gateway_health()  # nothing supplied: refuse, don't claim
        self.assertEqual(ctx.exception.code, 70)

    def test_chat_requires_receipt_and_healthy(self):
        receipt = self.dir / "r.json"
        hw.write_receipt(receipt, agent="a", action="chat", verifier="v")
        self.assertTrue(hw.gateway_chat_check(
            receipt, status_code=200)["chat_allowed"])
        with self.assertRaises(hw.Refusal) as ctx:  # no receipt
            hw.gateway_chat_check(None, status_code=200)
        self.assertEqual(ctx.exception.code, 71)
        with self.assertRaises(hw.Refusal) as ctx:  # unhealthy
            hw.gateway_chat_check(receipt, status_code=500)
        self.assertEqual(ctx.exception.code, 70)
        code, _ = run_cli(["gateway", "chat-check", "--status-code", "200"])
        self.assertEqual(code, 71)

    def test_no_keys_in_code(self):
        source = Path(hw.__file__).read_text(encoding="utf-8")
        for marker in ("sk-", "api_key =", "API_KEY =", "Bearer "):
            self.assertNotIn(marker, source)


class TestP6WorkforceOps(Base):
    def setUp(self):
        super().setUp()
        self.state_path = self.dir / "state.json"
        self.state = hw.load_state(self.state_path)
        self.state["projects"]["hive"] = {"status": "wiring"}
        self.state["skills"] = [
            {"id": "audit", "domains": ["review"],
             "description": "audit code"},
            {"id": "write", "domains": ["docs"],
             "description": "write docs"}]

    def test_identity_register_and_duplicate(self):
        out = hw.run_op("identity.register", {"id": "kai-el"}, self.state)
        self.assertTrue(out["ok"])
        with self.assertRaises(hw.Refusal) as ctx:
            hw.run_op("identity.register", {"id": "kai-el"}, self.state)
        self.assertEqual(ctx.exception.code, 84)

    def test_project_state_get_and_missing(self):
        out = hw.run_op("project.state.get", {"project_id": "hive"},
                        self.state)
        self.assertEqual(out["project"]["status"], "wiring")
        with self.assertRaises(hw.Refusal) as ctx:
            hw.run_op("project.state.get", {"project_id": "nope"},
                      self.state)
        self.assertEqual(ctx.exception.code, 85)

    def test_skills_discover(self):
        out = hw.run_op("skills.discover", {"domain": "review"}, self.state)
        self.assertEqual([s["id"] for s in out["skills"]], ["audit"])
        out = hw.run_op("skills.discover", {"query": "docs"}, self.state)
        self.assertEqual(out["count"], 1)

    def test_tasks_register_double_own_refused(self):
        hw.run_op("tasks.register", {"task_id": "T1", "owner": "a"},
                  self.state)
        again = hw.run_op("tasks.register", {"task_id": "T1", "owner": "a"},
                          self.state)
        self.assertTrue(again["idempotent"])
        with self.assertRaises(hw.Refusal) as ctx:
            hw.run_op("tasks.register", {"task_id": "T1", "owner": "b"},
                      self.state)
        self.assertEqual(ctx.exception.code, 80)

    def test_messages_send_draft_only(self):
        out = hw.run_op("messages.send", {"to": "x", "body": "hi"},
                        self.state)
        self.assertEqual(out["message"]["status"], "draft_only")
        self.assertFalse(out["message"]["sent"])

    def test_handoffs_blocked_on_invalid_checkpoint(self):
        bad = self.write_json("bad.json", {"status": "partial"})
        with self.assertRaises(hw.Refusal) as ctx:
            hw.run_op("handoffs.create",
                      {"from_agent": "a", "to_agent": "b",
                       "checkpoint": str(bad)}, self.state)
        self.assertEqual(ctx.exception.code, 81)
        with self.assertRaises(hw.Refusal) as ctx:
            hw.run_op("handoffs.create",
                      {"from_agent": "a", "to_agent": "b",
                       "checkpoint": str(self.dir / "missing.json")},
                      self.state)
        self.assertEqual(ctx.exception.code, 81)
        good = self.dir / "cp.json"
        hw.create_checkpoint(good, ledger_entry_id="P6", agent="a")
        out = hw.run_op("handoffs.create",
                        {"from_agent": "a", "to_agent": "b",
                         "checkpoint": str(good)}, self.state)
        self.assertEqual(out["handoff"]["ledger_entry_id"], "P6")

    def test_validation_check(self):
        out = hw.run_op("validation.check", {}, self.state)
        self.assertTrue(out["valid"])
        broken = dict(self.state, tasks={"T": {"owner": ""}})
        with self.assertRaises(hw.Refusal) as ctx:
            hw.run_op("validation.check", {}, broken)
        self.assertEqual(ctx.exception.code, 83)

    def test_unknown_op_and_cli_state_round_trip(self):
        with self.assertRaises(hw.Refusal) as ctx:
            hw.run_op("nope.op", {}, self.state)
        self.assertEqual(ctx.exception.code, 82)
        code, out = run_cli(["ops", "--state", str(self.state_path),
                             "--op", "tasks.register", "--params-json",
                             json.dumps({"task_id": "T9", "owner": "a"})])
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["task"]["owner"], "a")
        code, _ = run_cli(["ops", "--state", str(self.state_path),
                           "--op", "tasks.register", "--params-json",
                           json.dumps({"task_id": "T9", "owner": "b"})])
        self.assertEqual(code, 80)


class TestP7Routing(Base):
    CANDIDATES = [
        {"id": "brand-famous", "domains": ["code"],
         "evidence": {"code": "claimed"}, "preference_rank": 1},
        {"id": "proven", "domains": ["code"],
         "evidence": {"code": "demonstrated"}, "preference_rank": 2},
        {"id": "proven-preferred", "domains": ["code"],
         "evidence": {"code": "demonstrated"}, "preference_rank": 0},
    ]

    def test_domain_evidence_first_preference_second(self):
        out = hw.route_two_layer("code", self.CANDIDATES)
        self.assertEqual(out["chosen"], "proven-preferred")
        self.assertNotIn("brand-famous", out["eligible"])
        out = hw.route_two_layer("code", self.CANDIDATES,
                                 preference_order=["proven",
                                                   "proven-preferred"])
        self.assertEqual(out["chosen"], "proven")

    def test_no_evidence_refuses_not_brand_rank(self):
        with self.assertRaises(hw.Refusal) as ctx:
            hw.route_two_layer("code", [self.CANDIDATES[0]])
        self.assertEqual(ctx.exception.code, 90)
        with self.assertRaises(hw.Refusal) as ctx:
            hw.route_two_layer("unknown-domain", self.CANDIDATES)
        self.assertEqual(ctx.exception.code, 90)
        code, _ = run_cli(["routing", "route", "--domain", "code",
                           "--candidates-json",
                           json.dumps([self.CANDIDATES[0]])])
        self.assertEqual(code, 90)


class TestP8RootMap(Base):
    PINNED = "0700ee8ed896421fe8743db83e91097d931ff246"

    def root_map(self):
        return self.write_json("root-map.json", {
            "version": "0.2.0", "pinned_sha": self.PINNED,
            "routes": [
                {"question_type": "founder-decision",
                 "destination": "docs/FOUNDER_QUEUE.md",
                 "local_context": "founder record",
                 "lifecycle": "current", "stop": "none"},
                {"question_type": "persona",
                 "destination": "PERSONAS/README.md",
                 "local_context": "persona files",
                 "lifecycle": "current", "stop": "none"},
                {"question_type": "wiring",
                 "destination": "docs/DESIGN.md",
                 "local_context": "W1-W7",
                 "lifecycle": "current", "stop": "none"},
                {"question_type": "constitution",
                 "destination": "soul.md", "local_context": "laws",
                 "lifecycle": "current", "stop": "founder-only"},
                {"question_type": "legacy-thing",
                 "destination": "old/", "local_context": "orphan",
                 "lifecycle": "orphaned", "stop": "none"},
            ],
            "gaps": [{"topic": "unknown-thing", "note": "no route"}]})

    def test_check_repinned_ok_and_stale_6(self):
        path = self.root_map()
        info = hw.root_map_check(path, current_sha=self.PINNED)
        self.assertEqual(info["routes"], 5)
        code, out = run_cli(["root-map", "check", "--map", str(path),
                             "--current-sha", self.PINNED])
        self.assertEqual(code, 0)
        self.assertIn("ROOT-MAP OK", out)
        with self.assertRaises(hw.Refusal) as ctx:
            hw.root_map_check(path, current_sha="deadbeef")
        self.assertEqual(ctx.exception.code, 6)

    def test_routes_founder_persona_wiring(self):
        path = self.root_map()
        for qtype, dest in (("founder-decision", "docs/FOUNDER_QUEUE.md"),
                            ("persona", "PERSONAS/README.md"),
                            ("wiring", "docs/DESIGN.md")):
            self.assertEqual(hw.root_map_route(path, qtype)["destination"],
                             dest)
            code, _ = run_cli(["root-map", "route", "--map", str(path),
                               "--question-type", qtype])
            self.assertEqual(code, 0)

    def test_founder_only_stop_4_even_with_direction(self):
        path = self.root_map()
        for direction in (False, True):
            with self.assertRaises(hw.Refusal) as ctx:
                hw.root_map_route(path, "constitution",
                                  founder_direction=direction)
            self.assertEqual(ctx.exception.code, 4)

    def test_unknown_gap_5_and_orphaned_3(self):
        path = self.root_map()
        with self.assertRaises(hw.Refusal) as ctx:
            hw.root_map_route(path, "unknown-thing")
        self.assertEqual(ctx.exception.code, 5)
        with self.assertRaises(hw.Refusal) as ctx:
            hw.root_map_route(path, "legacy-thing")
        self.assertEqual(ctx.exception.code, 3)
        route = hw.root_map_route(path, "legacy-thing",
                                  founder_direction=True)
        self.assertEqual(route["destination"], "old/")

    def test_invalid_map_2_and_missing_path_7(self):
        bad = self.write_json("bad-map.json", {"routes": []})
        with self.assertRaises(hw.Refusal) as ctx:
            hw.root_map_check(bad)
        self.assertEqual(ctx.exception.code, 2)
        with self.assertRaises(hw.Refusal) as ctx:
            hw.root_map_check(self.root_map(), repo=self.dir,
                              check_paths=True)
        self.assertEqual(ctx.exception.code, 7)


if __name__ == "__main__":
    unittest.main()
