"""Guards for BATCH-FE WP-1: the header, bottom bar, terminal and model list say only true things
(founder decisions FE-003, FE-004, FE-005, FE-007, FE-010). Static source checks; behavior was
driven in a real browser.

WHAT THIS CANNOT PROVE: that the live Worker answers the routes these read.
"""
import re
from pathlib import Path

SRC = Path(__file__).resolve().parents[2] / "frontend/src"


def _code(rel):
    t = (SRC / rel).read_text(encoding="utf-8")
    t = re.sub(r"/\*.*?\*/", "", t, flags=re.S)
    return re.sub(r"(?m)^\s*//.*$", "", t)


class TestHeader:
    BAR = _code("components/kai-os/TopStatusBar.tsx")

    def test_no_soul_figure(self):
        assert "Soul" not in self.BAR and "soulBoard" not in self.BAR  # SOUL numbers are mock until the DAO phase (FE-003)

    def test_432_is_labelled_not_measured(self):
        assert "Kai&apos;s tone (not measured)" in self.BAR
        assert re.search(r"aria-label=\{`\$\{KAI_FREQUENCY_HZ\}[^`]*not measured", self.BAR)

    def test_no_simulation_provider_is_claimed(self):
        assert "simulation" not in self.BAR
        assert "'unavailable'" in self.BAR

    def test_queen_percent_is_replaced_by_measured_bindings(self):
        assert "computeBindings" in self.BAR and "computeReadiness" not in self.BAR
        assert "no data" in self.BAR  # when /v11/debug/env does not answer

    def test_readiness_has_no_hand_typed_constants(self):
        r = _code("utils/readiness.ts")
        for gone in ("COVERAGE", "OPEN_ITEMS", "2026-08-01", "AUTOMATON_SWITCHES", "Math.min(100"):
            assert gone not in r, f"readiness.ts again carries a typed-in figure: {gone}"
        assert "debugEnv" in r

    def test_latency_is_measured_once_for_everyone(self):
        hook = _code("hooks/useLatency.ts")
        assert "/v11/health" in hook and "setInterval" in hook
        for rel in ("components/kai-os/TopStatusBar.tsx", "components/kai-os/BottomActivityFeed.tsx"):
            c = _code(rel)
            assert "useLatency()" in c and "/v11/health" not in c


class TestBottomBar:
    BAR = _code("components/kai-os/BottomActivityFeed.tsx")

    def test_only_honest_tiles(self):
        for gone in ("'Jobs'", "'Goals'", "'Plans'", "running", "logged", "hive.governance", "hive.tasks"):
            assert gone not in self.BAR, f"bottom bar again shows: {gone}"
        assert "label: 'Agents'" in self.BAR and "label: 'Latency'" in self.BAR

    def test_no_data_when_the_hive_is_silent(self):
        assert self.BAR.count("'no data'") >= 2


class TestTerminalAndModels:
    def test_terminal_has_no_typed_in_branch(self):
        assert "tag: 'branch'" not in _code("components/kai-os/HiveTerminal.tsx")

    def test_models_list_has_no_hardcoded_fallback_roster(self):
        c = _code("components/kai-os/ConnectedModels.tsx")
        assert "FALLBACK" not in c
        assert "No data: the Hive did not report its models" in c

    def test_a_bound_but_refused_key_is_not_called_online(self):
        c = _code("components/kai-os/ConnectedModels.tsx")
        assert "key refused" in c and "health.ok === false" in c

    def test_ml_status_panel_does_not_claim_simulation(self):
        assert "'simulation'" not in _code("pages/KaiElOS.tsx")
