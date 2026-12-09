"""Guards for BATCH-FE WP-7: when the Hive does not answer, the shell shows its last good picture,
stamped "Last known, not live" with its age, and never passes it off as live.
Static source checks; behavior was driven in a real browser (live -> down + reload -> stamped
last-known data -> back up clears; fresh visitor gets no banner; corrupt snapshot does not crash).

WHAT THIS CANNOT PROVE: how the screen looks on every device, or that the live Worker is down/up.
"""
import re
from pathlib import Path

SRC = Path(__file__).resolve().parents[2] / "frontend/src"


def _code(rel):
    t = (SRC / rel).read_text(encoding="utf-8")
    t = re.sub(r"/\*.*?\*/", "", t, flags=re.S)
    return re.sub(r"(?m)^\s*//.*$", "", t)


HOOK = _code("hooks/useHiveData.ts")
SHELL = _code("pages/KaiElOS.tsx")
BANNER = _code("components/kai-os/LastKnownBanner.tsx")
GRAPH = _code("components/kai-os/CenterGraph.tsx")


def test_snapshot_is_opt_in_so_other_screens_keep_offline_means_no_data():
    assert "keepLastGood" in HOOK
    assert "if (keepLastGood) writeSnapshot" in HOOK
    # only the shell asks for it
    callers = [p for p in SRC.rglob("*.tsx") if "useHiveData(" in p.read_text(encoding="utf-8") and p.name != "useHiveData.ts"]
    asking = [p.name for p in callers if "keepLastGood: true" in p.read_text(encoding="utf-8")]
    assert asking == ["KaiElOS.tsx"]


def test_only_a_real_health_answer_becomes_the_snapshot():
    # the snapshot is written inside the `if (health)` branch, never from a failed poll
    block = HOOK.split("if (health) {", 1)[1].split("} else if", 1)[0]
    assert "writeSnapshot" in block and "online: true" in block and "stale: false" in block


def test_down_with_snapshot_is_marked_stale_and_offline_not_live():
    block = HOOK.split("} else if (keepLastGood && lastGood.current) {", 1)[1].split("} else {", 1)[0]
    assert "online: false" in block and "stale: true" in block and "lastGoodAt" in block


def test_snapshot_reads_and_writes_cannot_throw():
    assert re.search(r"function readSnapshot[\s\S]*try[\s\S]*catch", HOOK)
    assert re.search(r"function writeSnapshot[\s\S]*try[\s\S]*catch", HOOK)


def test_banner_says_last_known_not_live_with_age_and_retry():
    assert "Last known, not live." in BANNER
    assert "hive.lastGoodAt" in BANNER and "age(" in BANNER
    assert "Try again" in BANNER and "hive.refresh" in BANNER
    assert 'role="status"' in BANNER


def test_banner_hidden_while_first_fetch_in_flight():
    assert "hive.loading" in BANNER.split("return null", 1)[0]


def test_banner_uses_theme_tokens_so_it_reads_in_light_mode():
    assert "--c-warn-300" in BANNER and "text-amber" not in BANNER


def test_shell_renders_banner_in_both_layouts():
    assert SHELL.count("<LastKnownBanner hive={hive} />") == 2


def test_graph_does_not_animate_as_live_when_stale():
    assert "hive.online && !hive.stale" in GRAPH
