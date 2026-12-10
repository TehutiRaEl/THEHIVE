"""Guards for BATCH-FE WP-5: light and dark readability, and phone layout.

The palette's text colours must clear 4.5:1 on every surface in BOTH themes; dimmed-by-opacity text
(the old "faint amber caption" at ~2.8:1) must not creep back; the phone layout keeps the back
button, bottom bar and Commune button from sitting on top of content.
Behavior and measured contrast of the rendered screens were checked in a real browser: 25 screens x
5 widths (375, 390, 430, 768, 1440) x 2 themes, no low-contrast text and no sideways scroll.

WHAT THIS CANNOT PROVE: contrast over gradients/images, or how a real phone renders it.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "frontend/src"
CSS = (SRC / "styles/theme.css").read_text(encoding="utf-8")


def _block(start):
    i = CSS.index(start)
    return CSS[i:CSS.index("\n}\n", i)]


DARK = _block(":root,\n:root[data-theme='dark']")
LIGHT = _block(":root[data-theme='light'] {")


def _vars(block):
    return dict(re.findall(r"(--c-[a-z0-9-]+):\s*([0-9 ]+);", block))


def _lum(rgb):
    def f(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (f(int(x)) for x in rgb.split())
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def _ratio(a, b):
    la, lb = _lum(a), _lum(b)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)


SURFACES = ["--c-void-black", "--c-void-900", "--c-void-800", "--c-void-700"]
TEXT = ["--c-slate-200", "--c-slate-300", "--c-slate-400", "--c-slate-500", "--c-slate-600",
        "--c-cyan-glow", "--c-cyan-neon", "--c-gold", "--c-gold-neon", "--c-violet-bright",
        "--c-ok-300", "--c-ok-400", "--c-warn-300", "--c-warn-400", "--c-bad-300", "--c-bad-400"]


def test_text_colours_clear_4_5_on_every_surface_in_both_themes():
    bad = []
    for name, block in (("dark", DARK), ("light", LIGHT)):
        v = _vars(block)
        for t in TEXT:
            for s in SURFACES:
                r = _ratio(v[t], v[s])
                if r < 4.5:
                    bad.append(f"{name}: {t} on {s} = {r:.2f}")
    assert not bad, bad


def _tsx():
    return [p for p in SRC.rglob("*.tsx")]


def test_no_text_dimmed_by_colour_alpha():
    # text-amber-300/70 and friends: the alpha is what made them unreadable on light surfaces
    offenders = []
    for p in _tsx():
        for m in re.finditer(r"(?<![:\w-])text-[a-z0-9-]+/\d+", p.read_text(encoding="utf-8")):
            offenders.append(f"{p.name}: {m.group(0)}")
    assert not offenders, offenders


def test_legacy_tab_captions_not_dimmed_below_90_percent():
    offenders = []
    for p in (SRC / "components/command-center/tabs").glob("*.tsx"):
        for line in p.read_text(encoding="utf-8").splitlines():
            if re.search(r"width|height|background|transform", line):
                continue
            for m in re.finditer(r"opacity: ?(0\.\d+)", line):
                if float(m.group(1)) < 0.9:
                    offenders.append(f"{p.name}: {line.strip()[:80]}")
    assert not offenders, offenders


def test_status_pills_use_dark_fill_and_literal_white_text():
    src = (SRC / "components/command-center/tabs/MISSIONS.tsx").read_text(encoding="utf-8")
    assert "bg-green-500" not in src and "bg-gray-500" not in src and "bg-orange-500" not in src
    # text-white follows --c-white, which is dark ink in the light theme; the pills need a literal white
    assert "text-[#ffffff]" in src


def test_phone_layout_guards():
    shell = (SRC / "pages/KaiElOS.tsx").read_text(encoding="utf-8")
    assert "bg-void-black pt-14 pb-20" in shell  # full-screen tabs: room for the fixed back button and Commune button
    bar = (SRC / "components/kai-os/BottomActivityFeed.tsx").read_text(encoding="utf-8")
    assert "flex-wrap sm:flex-nowrap" in bar and "w-full sm:w-auto" in bar  # status wraps below on a phone
    top = (SRC / "components/kai-os/TopStatusBar.tsx").read_text(encoding="utf-8")
    assert "[mask-image:linear-gradient" in top  # the scrollable strip shows an edge fade so cut-off items are visible
    graph = (SRC / "components/kai-os/CenterGraph.tsx").read_text(encoding="utf-8")
    assert "opacity-45" not in graph  # a gated circle keeps readable text (dashed border instead of fading)


def test_svg_animation_honours_animations_off_and_reduce_motion():
    # SMIL <animate> ignores CSS, so each file that draws one must ask useMotionAllowed first
    pref = (SRC / "theme/preference.ts").read_text(encoding="utf-8")
    assert "useMotionAllowed" in pref and "prefers-reduced-motion: reduce" in pref and "get().animations" in pref
    for rel in ("components/kai-os/CenterGraph.tsx", "components/kai-os/KaiSigil.tsx"):
        t = (SRC / rel).read_text(encoding="utf-8")
        assert "useMotionAllowed()" in t, rel
    graph = (SRC / "components/kai-os/CenterGraph.tsx").read_text(encoding="utf-8")
    assert graph.count("online && motion &&") == 2
    for p in SRC.rglob("*.tsx"):
        if "<animate" in p.read_text(encoding="utf-8"):
            assert "useMotionAllowed" in p.read_text(encoding="utf-8"), f"{p.name} draws SMIL without checking motion"


def test_keyboard_focus_ring_is_themed_and_cannot_be_switched_off():
    assert "--focus-ring" in _block(":root,\n:root[data-theme='dark']") and "--focus-ring" in _block(":root[data-theme='light'] {")
    assert re.search(r":root :focus-visible \{\s*outline: 2px solid var\(--focus-ring\) !important;", CSS)
