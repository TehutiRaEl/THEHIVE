"""Guards for BATCH-FE WP-2: the left menu follows the founder's sketch, with the extras under "More".

The sketch's order (Connectors and Training were removed, FE-013): Settings, Govern, Hive, Commune,
Swarms, Arena, Tasks, Cloudflare Workers AI, Upload Files, Active Skills, Projects, Dream Logs.
Nothing is deleted: every entry the menu had before is still reachable.
"""
import re
from pathlib import Path

SRC = Path(__file__).resolve().parents[2] / "frontend/src"
NAV = (SRC / "components/kai-os/LeftNav.tsx").read_text(encoding="utf-8")


def _ids(array_name):
    block = re.search(r"const %s: NavItem\[\] = \[(.*?)\n\];" % array_name, NAV, re.S).group(1)
    return re.findall(r"id:\s*'([^']+)'", block)


SKETCH_ORDER = ["settings", "govern", "hive", "commune", "swarms", "arena", "missions",
                "ml-status", "sources", "skills", "world", "dream"]
EVERYTHING_THE_MENU_HAD = {"proposals", "body", "updates", "settings", "govern", "constitution", "hive", "roadmap",
                           "commune", "swarms", "arena", "missions", "ml-status", "legal", "venture", "sources",
                           "skills", "wow", "world", "dream", "dreaming", "4d", "arcane", "grok-bridge"}


class TestMenuOrder:
    def test_main_group_is_the_sketch_in_the_sketch_order(self):
        assert _ids("MAIN") == SKETCH_ORDER

    def test_everything_else_is_under_more(self):
        more = set(_ids("MORE"))
        assert more == EVERYTHING_THE_MENU_HAD - set(SKETCH_ORDER)

    def test_nothing_was_deleted(self):
        assert set(_ids("MAIN")) | set(_ids("MORE")) == EVERYTHING_THE_MENU_HAD

    def test_no_entry_is_listed_twice(self):
        ids = _ids("MAIN") + _ids("MORE")
        assert len(ids) == len(set(ids))

    def test_removed_greyed_items_stay_removed(self):
        assert "'connectors'" not in NAV and "'training'" not in NAV and "wired: false" not in NAV


class TestMoreGroup:
    def test_more_is_a_real_working_toggle(self):
        assert "aria-expanded={moreOpen}" in NAV
        assert "onClick={() => setMoreOpen((o) => !o)}" in NAV
        assert 'id="leftnav-more"' in NAV and 'aria-controls="leftnav-more"' in NAV

    def test_opening_an_entry_under_more_keeps_it_open(self):
        assert "activeInMore" in NAV and "setMoreOpen(true)" in NAV
