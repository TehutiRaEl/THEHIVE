"""Guards for BATCH-FE WP-4: the older screens stop making claims they cannot back (FE-31, FE-49, and
one founder key in the browser). Static source checks; behavior was driven in a real browser.

WHAT THIS CANNOT PROVE: that the live Worker accepts the visitor token or the founder key.
"""
import re
from pathlib import Path

SRC = Path(__file__).resolve().parents[2] / "frontend/src"


def _code(rel):
    t = (SRC / rel).read_text(encoding="utf-8")
    t = re.sub(r"/\*.*?\*/", "", t, flags=re.S)
    return re.sub(r"(?m)^\s*//.*$", "", t)


class TestPublicWritesSendTheVisitorToken:
    def test_helper_fetches_and_caches_a_token(self):
        h = _code("utils/visitorToken.ts")
        assert "/v11/auth/token" in h and "access_token" in h and "TTL_MS" in h

    def test_venture_planner_and_proposal_submit_send_it(self):
        c = _code("components/kai-os/VenturePlanner.tsx")
        assert c.count("...(await visitorAuthHeader())") == 2  # /venture/plan and /proposals

    def test_legal_research_sends_it(self):
        assert "...(await visitorAuthHeader())" in _code("components/kai-os/LegalLearning.tsx")

    def test_a_failed_proposal_submit_is_reported_not_swallowed(self):
        c = _code("components/kai-os/VenturePlanner.tsx")
        assert "The proposal was not filed" in c


class TestApiConsole:
    C = _code("components/command-center/tabs/API.tsx")

    def test_founder_routes_get_the_saved_key_and_only_those(self):
        assert "FOUNDER_ONLY_PATHS" in self.C and "founderAuthHeader()" in self.C
        for route in ("/v11/command_text", "/v11/memory/remember", "/v11/automaton/infer", "/v11/files/upload"):
            assert route in self.C

    def test_other_posts_get_the_visitor_token(self):
        assert "await visitorAuthHeader()" in self.C


class TestOneFounderKey:
    P = _code("components/kai-os/ProposalsPanel.tsx")

    def test_proposals_uses_the_shared_store_and_migrates_the_old_one_once(self):
        assert "useFounderKey()" in self.P and "setFounderKey(" in self.P and "clearFounderKey()" in self.P
        assert "LEGACY_KEY_STORAGE" in self.P and "removeItem(LEGACY_KEY_STORAGE)" in self.P

    def test_no_private_key_store_remains(self):
        assert "localStorage.setItem" not in self.P and "setKey(" not in self.P


class TestColonyHealthIsNotPaintedGreen:
    C = _code("components/ColonyCard/ColonyCard.tsx")

    def test_the_ci_note_is_neutral_and_says_what_it_is(self):
        assert "'checked-in-ci'" in self.C and "checked in CI, not live from here" in self.C
        assert "ping && !isCiNote" in self.C  # green only for a real reachability

    def test_hive_tab_does_not_say_simulation(self):
        assert "simulation" not in _code("components/command-center/tabs/HIVE.tsx")
