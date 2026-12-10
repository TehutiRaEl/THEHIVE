"""Guards for BATCH-FE WP-13: the front-end safety net stays plugged in.

If someone deletes the workflow, drops a step, empties the lint config's a11y plugin, or lets the
parked-code lists drift apart, these fail in the ordinary Python suite.

WHAT THIS CANNOT PROVE: that the workflow is green on GitHub (that is the check run itself) or that
the browser checks cover a given screen beyond the ones they list.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FE = ROOT / "frontend"
WF = (ROOT / ".github/workflows/frontend-ci.yml").read_text(encoding="utf-8")
PKG = json.loads((FE / "package.json").read_text(encoding="utf-8"))
ESLINTRC = (FE / ".eslintrc.cjs").read_text(encoding="utf-8")
TSBUILD = json.loads((FE / "tsconfig.build.json").read_text(encoding="utf-8"))
RUN = (FE / "e2e/run.cjs").read_text(encoding="utf-8")


def test_workflow_runs_on_front_end_pull_requests_to_main():
    assert re.search(r"pull_request:\s*\n\s*branches: \[main\]\s*\n\s*paths:", WF)
    assert "'frontend/**'" in WF


def test_workflow_typechecks_lints_builds_and_drives_a_browser():
    for step in ("npx tsc -p tsconfig.build.json --noEmit", "npm run lint", "npm run build:e2e",
                 "npx playwright install --with-deps chromium", "node e2e/run.cjs"):
        assert step in WF, step


def test_workflow_cannot_write_to_the_repo_or_see_secrets():
    assert "permissions:\n  contents: read" in WF
    assert "secrets." not in WF


def test_lint_is_strict_and_has_its_a11y_plugin_installed():
    assert "--max-warnings 0" in PKG["scripts"]["lint"]
    assert "plugin:jsx-a11y/recommended" in ESLINTRC
    assert "eslint-plugin-jsx-a11y" in PKG["devDependencies"]  # lint was broken for want of this


def test_lint_ignores_exactly_what_the_build_excludes_plus_the_named_orphans():
    ignored = set(re.findall(r"'(src/[^']+)'", ESLINTRC))
    excluded = set(TSBUILD["exclude"])
    assert excluded <= ignored, f"parked in the build but linted: {sorted(excluded - ignored)}"
    extra = ignored - excluded
    assert extra == {"src/components/MemoryGraphEnhanced.tsx", "src/components/ConstitutionVisualizer.tsx",
                     "src/components/MissionTimeline.tsx"}, f"unexpected lint exemptions: {sorted(extra)}"


def test_no_empty_phaser_chunk():
    cfg = (FE / "vite.config.ts").read_text(encoding="utf-8")
    code = re.sub(r"//.*", "", cfg)
    assert "phaser: ['phaser']" not in code


def test_browser_suite_covers_the_named_flows():
    for needle in ("menu: all 24 entries", "theme: switch", "last-known:", "founder key:", "observatory:",
                   "motion:", "focus: ring visible", "contrast + overflow sweep", "axe:"):
        assert needle in RUN, needle


def test_contrast_sweep_allows_zero_problems_and_axe_baseline_is_not_inflated():
    assert "problems.length === 0" in RUN
    baseline = json.loads((FE / "e2e/axe-baseline.json").read_text(encoding="utf-8"))
    assert baseline == {}, "serious/critical accessibility issues are baselined; fix them instead"
