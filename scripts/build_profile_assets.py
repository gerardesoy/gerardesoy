#!/usr/bin/env python3
"""Generate dual-theme (dark & light) Swiss Neutral Zinc SVG assets for @gerardesoy.

Zero third-party watermarks, zero external network fonts, exact Euler-Bernoulli
beam mechanics on the hero schematic, and real GitHub contribution data.

Usage:
    python scripts/build_profile_assets.py --calendar path/to/gh_calendar.json --out assets
"""
from __future__ import annotations

import argparse
import html
import json
import math
import os
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Tuple

FONT_SANS = "'IBM Plex Sans', 'Segoe UI', -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
FONT_MONO = "'JetBrains Mono', 'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"

THEMES: Dict[str, Dict[str, str]] = {
    "dark": {
        "bg": "#09090b",
        "surface": "#111114",
        "raised": "#18181c",
        "border": "#27272a",
        "border_strong": "#3f3f46",
        "grid_major": "rgba(255,255,255,0.045)",
        "grid_minor": "rgba(255,255,255,0.018)",
        "ink": "#f4f4f5",
        "sub": "#a1a1aa",
        "faint": "#71717a",
        "beam": "#f4f4f5",
        "sup_stroke": "#a1a1aa",
        "sup_fill": "#27272a",
        "ground": "#52525b",
        "dim": "#71717a",
        "react": "#34d399",
        "react_soft": "rgba(52,211,153,0.14)",
        "pt": "#fbbf24",
        "info": "#38bdf8",
        "info_soft": "rgba(56,189,248,0.12)",
        "mom": "#c084fc",
        "mom_soft": "rgba(192,132,252,0.14)",
        "bmd": "#3b9eff",
        "bmd_fill": "rgba(31,119,180,0.22)",
        "base_tile": "#16161a",
        "base_edge": "#232329",
        # 5-step isometric emerald ramp (top, left, right) for levels 0..4
        "iso0": ("#1b1b20", "#141418", "#101014"),
        "iso1": ("#124e3b", "#0d3b2d", "#092a20"),
        "iso2": ("#059669", "#047857", "#065f46"),
        "iso3": ("#10b981", "#059669", "#047857"),
        "iso4": ("#6ee7b7", "#34d399", "#10b981"),
        "bar_bg": "#1a1a1f",
    },
    "light": {
        "bg": "#ffffff",
        "surface": "#fafafa",
        "raised": "#f4f4f5",
        "border": "#e4e4e7",
        "border_strong": "#d4d4d8",
        "grid_major": "rgba(9,9,11,0.045)",
        "grid_minor": "rgba(9,9,11,0.018)",
        "ink": "#09090b",
        "sub": "#3f3f46",
        "faint": "#71717a",
        "beam": "#09090b",
        "sup_stroke": "#3f3f46",
        "sup_fill": "#f4f4f5",
        "ground": "#71717a",
        "dim": "#71717a",
        "react": "#059669",
        "react_soft": "rgba(5,150,105,0.10)",
        "pt": "#b45309",
        "info": "#0284c7",
        "info_soft": "rgba(2,132,199,0.09)",
        "mom": "#7c3aed",
        "mom_soft": "rgba(124,58,237,0.10)",
        "bmd": "#1f77b4",
        "bmd_fill": "rgba(31,119,180,0.14)",
        "base_tile": "#f4f4f5",
        "base_edge": "#e4e4e7",
        "iso0": ("#f1f5f9", "#e2e8f0", "#cbd5e1"),
        "iso1": ("#a7f3d0", "#6ee7b7", "#34d399"),
        "iso2": ("#34d399", "#10b981", "#059669"),
        "iso3": ("#10b981", "#059669", "#047857"),
        "iso4": ("#047857", "#065f46", "#064e3b"),
        "bar_bg": "#f1f5f9",
    },
}


def esc(text: str) -> str:
    return html.escape(str(text), quote=True)


def fmt_date_short(iso_date: str) -> str:
    dt = datetime.strptime(iso_date, "%Y-%m-%d")
    return dt.strftime("%b ") + str(dt.day)


def fmt_date_full(iso_date: str) -> str:
    dt = datetime.strptime(iso_date, "%Y-%m-%d")
    return dt.strftime("%b ") + str(dt.day) + dt.strftime(", %Y")


def fmt_month_short(ym: str) -> str:
    dt = datetime.strptime(ym + "-01", "%Y-%m-%d")
    return dt.strftime("%b")


# ---------------------------------------------------------------------------
# Hero Banner: embeds genuine TextbookFbd.tsx + solve_beam M(x) assets
# ---------------------------------------------------------------------------


def svg_corner_marks(x: float, y: float, w: float, h: float, color: str, size: float = 8.0) -> str:
    x2, y2 = x + w, y + h
    return (
        f'<path d="M{x},{y+size} L{x},{y} L{x+size},{y} '
        f'M{x2-size},{y} L{x2},{y} L{x2},{y+size} '
        f'M{x},{y2-size} L{x},{y2} L{x+size},{y2} '
        f'M{x2-size},{y2} L{x2},{y2} L{x2},{y2-size}" '
        f'fill="none" stroke="{color}" stroke-width="1.2"/>'
    )


def build_hero_svg(theme_name: str, stats: dict, asset_src_dir: Path) -> str:
    """Compose hero banner using authentic BeamSolver TextbookFbd SVG + real solve_beam M(x) plot."""
    import re as _re

    t = THEMES[theme_name]
    W, H = 960, 326

    # Load genuine TextbookFbd.tsx:buildFbd output exported from beta/main (0cfdad6)
    raw_fbd = (asset_src_dir / f"fbd-{theme_name}.svg").read_text(encoding="utf-8")
    # Extract inner content (between <svg ...> and </svg>) and crop vertically to remove empty air
    m_inner = _re.search(r"<svg[^>]*>(.*)</svg>\s*$", raw_fbd, _re.DOTALL)
    fbd_inner = m_inner.group(1) if m_inner else raw_fbd
    # TextbookFbd canvas is 900x360 with padL=80, padR=80 => beam spans x in [80, 820].
    # Tighten vertical viewBox to [14, 304] (height 290) keeping all loads, reactions, and dim bars crisp.
    fbd_x, fbd_y, fbd_w = 434.0, 56.0, 502.0
    fbd_vb_y, fbd_vb_h = 14.0, 290.0
    fbd_h = fbd_w * (fbd_vb_h / 900.0)  # ~161.8 px
    # Exact horizontal alignment of beam endpoints [0 m .. 10 m] inside Hero coordinates
    scale_x = fbd_w / 900.0
    mx0 = fbd_x + 80.0 * scale_x
    mx1 = fbd_x + 820.0 * scale_x
    mw = mx1 - mx0

    # Load exact solve_beam M(x) curve & PeakDot points (exported from beta/main engine.solve_beam)
    mdata = json.loads((asset_src_dir / "moment_curve.json").read_text(encoding="utf-8"))
    L = float(mdata["length"])
    xs_m = mdata["x"]
    ys_m = mdata["y"]
    peaks = mdata["peaks"]  # [[0, 0], [3, 186], [6, 132], [10, 0]]

    # Moment diagram panel directly below TextbookFbd, pixel-aligned to x = 0..10 m
    m_top = 236.0
    m_base = 294.0
    m_max = max(abs(v) for v in ys_m) or 1.0
    m_scale = (m_base - m_top) / (m_max * 1.12)

    def mpx(xm: float) -> float:
        return mx0 + (xm / L) * mw

    def mpy(mv: float) -> float:
        return m_base - mv * m_scale

    m_pts = [(mpx(x), mpy(y)) for x, y in zip(xs_m, ys_m)]
    m_line = " ".join(f"{px:.1f},{py:.1f}" for px, py in m_pts)
    m_fill = f"M{mx0:.1f},{m_base:.1f} " + " ".join(f"L{px:.1f},{py:.1f}" for px, py in m_pts) + f" L{mx1:.1f},{m_base:.1f} Z"

    # Authentic BeamSolver PeakDot markers (white/canvas fill + #1f77b4/#3b9eff ring) & labels
    peak_svg = []
    for px_m, py_m in peaks:
        cx_p, cy_p = mpx(px_m), mpy(py_m)
        peak_svg.append(
            f'<circle cx="{cx_p:.1f}" cy="{cy_p:.1f}" r="3.4" fill="{t["bg"]}" stroke="{t["bmd"]}" stroke-width="1.8"/>'
        )
        if py_m > 0:
            lbl_val = f"{py_m:.0f}" if abs(py_m - round(py_m)) < 1e-6 else f"{py_m:.1f}"
            x_txt = f"{px_m:.0f} m" if abs(px_m - round(px_m)) < 1e-6 else f"{px_m:.1f} m"
            peak_svg.append(
                f'<text x="{cx_p:.1f}" y="{cy_p-8:.1f}" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.5" font-weight="700" fill="{t["bmd"]}">{lbl_val} <tspan font-weight="500" font-size="8.2" fill="{t["faint"]}">({x_txt})</tspan></text>'
            )

    # Dashed station alignment lines from beam down to BMD zero axis
    guides = []
    for gx_m in (0.0, 3.0, 6.0, 10.0):
        gx = mpx(gx_m)
        guides.append(
            f'<line x1="{gx:.1f}" y1="{fbd_y + fbd_h - 4:.1f}" x2="{gx:.1f}" y2="{m_base:.1f}" stroke="{t["border_strong"]}" stroke-width="0.8" stroke-dasharray="2.5,3" opacity="0.65"/>'
        )

    # Minor/major drafting grid lines
    grid_lines = []
    for gx in range(40, W, 40):
        grid_lines.append(f'<line x1="{gx}" y1="16" x2="{gx}" y2="{H-16}" stroke="{t["grid_major"]}" stroke-width="1"/>')
    for gy in range(40, H, 40):
        grid_lines.append(f'<line x1="16" y1="{gy}" x2="{W-16}" y2="{gy}" stroke="{t["grid_major"]}" stroke-width="1"/>')

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Gerard Esoy profile banner featuring BeamSolver TextbookFbd and Bending Moment Diagram">
  <rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="10" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1"/>
  {"".join(grid_lines)}
  {svg_corner_marks(16, 16, W-32, H-32, t['border_strong'], 9)}

  <!-- Top drafting title bar -->
  <text x="36" y="40" font-family="{FONT_MONO}" font-size="10.5" letter-spacing="1.2" fill="{t['faint']}">DWG 01  /  STRUCTURAL ENGINEERING &amp; SOFTWARE</text>
  <text x="{W-36}" y="40" text-anchor="end" font-family="{FONT_MONO}" font-size="10.5" letter-spacing="0.6" fill="{t['faint']}">beamsolver.app</text>
  <line x1="36" y1="51" x2="{W-36}" y2="51" stroke="{t['border']}" stroke-width="1"/>

  <!-- Left column: Identity -->
  <text x="36" y="132" font-family="{FONT_SANS}" font-size="44" font-weight="700" letter-spacing="-1.4" fill="{t['ink']}">Gerard Esoy</text>
  <text x="36" y="165" font-family="{FONT_SANS}" font-size="14.5" font-weight="400" fill="{t['sub']}">Creator of BeamSolver — step-by-step</text>
  <text x="36" y="186" font-family="{FONT_SANS}" font-size="14.5" font-weight="400" fill="{t['sub']}">structural analysis engine built for</text>
  <text x="36" y="207" font-family="{FONT_SANS}" font-size="14.5" font-weight="400" fill="{t['sub']}">analytical clarity and visual verification.</text>

  <line x1="36" y1="252" x2="404" y2="252" stroke="{t['border']}" stroke-width="1"/>
  <text x="36" y="274" font-family="{FONT_MONO}" font-size="10" fill="{t['faint']}">LIVE BUILD</text>
  <text x="36" y="292" font-family="{FONT_MONO}" font-size="11.2" font-weight="600" fill="{t['react']}">0cfdad6 (PR #49)</text>

  <text x="196" y="274" font-family="{FONT_MONO}" font-size="10" fill="{t['faint']}">1Y CONTRIBS</text>
  <text x="196" y="292" font-family="{FONT_MONO}" font-size="11.2" font-weight="600" fill="{t['ink']}">{stats['total']:,}</text>

  <text x="312" y="274" font-family="{FONT_MONO}" font-size="10" fill="{t['faint']}">STREAK</text>
  <text x="312" y="292" font-family="{FONT_MONO}" font-size="11.2" font-weight="600" fill="{t['ink']}">{stats['longest_streak']}d max</text>

  <!-- Vertical divider between copy and authentic BeamSolver assets -->
  <line x1="422" y1="68" x2="422" y2="296" stroke="{t['border']}" stroke-width="1"/>

  <!-- Authentic BeamSolver TextbookFbd SVG (generated directly from beta/main TextbookFbd.tsx) -->
  <svg x="{fbd_x:.1f}" y="{fbd_y:.1f}" width="{fbd_w:.1f}" height="{fbd_h:.1f}" viewBox="0 {fbd_vb_y:.1f} 900 {fbd_vb_h:.1f}" preserveAspectRatio="xMidYMid meet">
    {fbd_inner}
  </svg>

  <!-- Station alignment guides -->
  {"".join(guides)}

  <!-- Authentic BeamSolver Bending Moment Diagram M(x) (from engine.solve_beam y3 trace) -->
  <text x="{mx0-12:.1f}" y="{(m_top+m_base)/2 + 4:.1f}" text-anchor="end" font-family="{FONT_MONO}" font-size="10" font-weight="700" fill="{t['bmd']}">M(x)</text>
  <text x="{mx0-12:.1f}" y="{(m_top+m_base)/2 + 16:.1f}" text-anchor="end" font-family="{FONT_MONO}" font-size="7.6" fill="{t['faint']}">kN·m</text>
  <line x1="{mx0:.1f}" y1="{m_base:.1f}" x2="{mx1:.1f}" y2="{m_base:.1f}" stroke="{t['border_strong']}" stroke-width="1"/>
  <path d="{m_fill}" fill="{t['bmd_fill']}"/>
  <polyline points="{m_line}" fill="none" stroke="{t['bmd']}" stroke-width="1.9" stroke-linejoin="round"/>
  {"".join(peak_svg)}
  <text x="{mx0:.1f}" y="{m_base+12:.1f}" font-family="{FONT_MONO}" font-size="8.2" fill="{t['faint']}">0</text>
  <text x="{mx1:.1f}" y="{m_base+12:.1f}" text-anchor="end" font-family="{FONT_MONO}" font-size="8.2" fill="{t['faint']}">10 m</text>
  <text x="{(mx0+mx1)/2:.1f}" y="{m_base+12:.1f}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" fill="{t['faint']}">Bending Moment Diagram  ·  BeamSolver Engine</text>
</svg>'''
    return svg


# ---------------------------------------------------------------------------
# Terminal ~/gerardesoy Neofetch Card (inspired by @gitskins Slide 4)
# Left side: crisp CAD Wide-Flange I-Beam section with flexural stress triangle
# ---------------------------------------------------------------------------
def build_terminal_svg(theme_name: str, stats: dict) -> str:
    t = THEMES[theme_name]
    W, H = 960, 294

    # Wide-flange I-beam schematic centered at x=120, y=166
    cx, cy = 112.0, 162.0
    bf, d, tf, tw = 88.0, 118.0, 13.0, 11.0
    ibeam_path = (
        f"M{cx-bf/2:.1f},{cy-d/2:.1f} h{bf:.1f} v{tf:.1f} "
        f"h{-(bf-tw)/2:.1f} v{d-2*tf:.1f} h{(bf-tw)/2:.1f} v{tf:.1f} "
        f"h{-bf:.1f} v{-tf:.1f} h{(bf-tw)/2:.1f} v{-(d-2*tf):.1f} "
        f"h{-(bf-tw)/2:.1f} Z"
    )

    # Flexural stress butterfly diagram right beside the I-beam (x=214)
    sx = 216.0
    smax = 36.0
    stress_poly_top = f"{sx},{cy-d/2:.1f} {sx-smax},{cy-d/2:.1f} {sx},{cy:.1f}"
    stress_poly_bot = f"{sx},{cy:.1f} {sx+smax},{cy+d/2:.1f} {sx},{cy+d/2:.1f}"

    rows = [
        ("name", "Gerard Esoy", t["ink"]),
        ("role", "BS Civil Engineering", t["ink"]),
        ("flagship", "beamsolver.app  (live @ 0cfdad6 · PR #49)", t["react"]),
        ("open_src", "soil-classifier-USCS-  (ASTM D2487 · MIT)", t["info"]),
        ("media", "TikTok @natt_math (21k+)  ·  IG @beamsolver", t["sub"]),
        ("stack", "Python · FastAPI · SymPy · Next.js 16 · TS · LaTeX", t["sub"]),
        ("uptime", "3y 8m on GitHub  (since Apr 2023)", t["sub"]),
        ("activity", f"{stats['total']:,} contribs (1y) · {stats['active_days']} active days · {stats['longest_streak']}d streak", t["ink"]),
    ]

    row_svg = []
    ry = 99
    for label, val, val_color in rows:
        row_svg.append(
            f'<text x="330" y="{ry}" font-family="{FONT_MONO}" font-size="11.6" fill="{t["react"]}">{esc(label)}</text>'
            f'<text x="418" y="{ry}" font-family="{FONT_MONO}" font-size="11.6" fill="{t["faint"]}">:</text>'
            f'<text x="434" y="{ry}" font-family="{FONT_MONO}" font-size="11.6" fill="{val_color}">{esc(val)}</text>'
        )
        ry += 19.8

    # Clean flat BeamSolver semantic palette legend row matching TextbookFbd & BMD (no pill capsules!)
    swatch_x = 330
    swatch_y = 268
    swatches = [
        (t["react"], "Reactions"),
        (t["pt"], "Point loads"),
        (t["mom"], "Applied M"),
        (t["bmd"], "BMD M(x)"),
    ]
    swatch_svg = []
    for col, lbl in swatches:
        swatch_svg.append(
            f'<rect x="{swatch_x}" y="{swatch_y-9}" width="10" height="10" fill="{col}" rx="1.5"/>'
            f'<text x="{swatch_x+16}" y="{swatch_y}" font-family="{FONT_MONO}" font-size="10.2" fill="{t["faint"]}">{esc(lbl)}</text>'
        )
        swatch_x += 116 if lbl != "Point loads" else 128

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Terminal-style developer system profile for gerardesoy">
  <rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="10" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1"/>

  <!-- Window chrome bar -->
  <line x1="0" y1="34" x2="{W}" y2="34" stroke="{t['border']}" stroke-width="1"/>
  <circle cx="20" cy="17" r="4.3" fill="none" stroke="{t['border_strong']}" stroke-width="1.2"/>
  <circle cx="35" cy="17" r="4.3" fill="none" stroke="{t['border_strong']}" stroke-width="1.2"/>
  <circle cx="50" cy="17" r="4.3" fill="none" stroke="{t['border_strong']}" stroke-width="1.2"/>
  <text x="{W/2}" y="21" text-anchor="middle" font-family="{FONT_MONO}" font-size="11" fill="{t['sub']}">gerardesoy@github  —  ~/profile</text>
  <text x="{W-20}" y="21" text-anchor="end" font-family="{FONT_MONO}" font-size="10.5" fill="{t['faint']}">neofetch · utf-8</text>

  <!-- Left panel: CAD Wide-Flange I-Beam + Elastic Flexural Stress Distribution -->
  <text x="28" y="64" font-family="{FONT_MONO}" font-size="10.2" fill="{t['faint']}">$ section --profile W-shape</text>

  <!-- Neutral axis -->
  <line x1="28" y1="{cy:.1f}" x2="274" y2="{cy:.1f}" stroke="{t['border_strong']}" stroke-width="1" stroke-dasharray="4,3"/>
  <text x="166" y="{cy-5:.1f}" font-family="{FONT_MONO}" font-size="8.6" fill="{t['faint']}">N.A.</text>

  <!-- I-Beam cross section -->
  <path d="{ibeam_path}" fill="{t['raised']}" stroke="{t['beam']}" stroke-width="1.6" stroke-linejoin="miter"/>

  <!-- bf dimension line -->
  <line x1="{cx-bf/2:.1f}" y1="{cy-d/2-13:.1f}" x2="{cx+bf/2:.1f}" y2="{cy-d/2-13:.1f}" stroke="{t['dim']}" stroke-width="0.9"/>
  <line x1="{cx-bf/2:.1f}" y1="{cy-d/2-17:.1f}" x2="{cx-bf/2:.1f}" y2="{cy-d/2-9:.1f}" stroke="{t['dim']}" stroke-width="0.9"/>
  <line x1="{cx+bf/2:.1f}" y1="{cy-d/2-17:.1f}" x2="{cx+bf/2:.1f}" y2="{cy-d/2-9:.1f}" stroke="{t['dim']}" stroke-width="0.9"/>
  <text x="{cx:.1f}" y="{cy-d/2-18:.1f}" text-anchor="middle" font-family="{FONT_MONO}" font-size="9" fill="{t['sub']}">b&#x2092;</text>

  <!-- d dimension line -->
  <line x1="{cx-bf/2-14:.1f}" y1="{cy-d/2:.1f}" x2="{cx-bf/2-14:.1f}" y2="{cy+d/2:.1f}" stroke="{t['dim']}" stroke-width="0.9"/>
  <line x1="{cx-bf/2-18:.1f}" y1="{cy-d/2:.1f}" x2="{cx-bf/2-10:.1f}" y2="{cy-d/2:.1f}" stroke="{t['dim']}" stroke-width="0.9"/>
  <line x1="{cx-bf/2-18:.1f}" y1="{cy+d/2:.1f}" x2="{cx-bf/2-10:.1f}" y2="{cy+d/2:.1f}" stroke="{t['dim']}" stroke-width="0.9"/>
  <text x="{cx-bf/2-21:.1f}" y="{cy+3:.1f}" text-anchor="end" font-family="{FONT_MONO}" font-size="9" fill="{t['sub']}">d</text>

  <!-- Flexural stress triangle -->
  <polygon points="{stress_poly_top}" fill="{t['info_soft']}" stroke="{t['info']}" stroke-width="1.2"/>
  <polygon points="{stress_poly_bot}" fill="{t['react_soft']}" stroke="{t['react']}" stroke-width="1.2"/>
  <line x1="{sx}" y1="{cy-d/2:.1f}" x2="{sx}" y2="{cy+d/2:.1f}" stroke="{t['border_strong']}" stroke-width="1"/>
  <text x="{sx-smax}" y="{cy-d/2-6:.1f}" font-family="{FONT_MONO}" font-size="8.6" fill="{t['info']}">-&#x03C3; (comp.)</text>
  <text x="{sx+2}" y="{cy+d/2+13:.1f}" font-family="{FONT_MONO}" font-size="8.6" fill="{t['react']}">+&#x03C3; (tens.)</text>

  <text x="150" y="266" text-anchor="middle" font-family="{FONT_MONO}" font-size="10.2" fill="{t['faint']}">&#x03C3; = M&#x00B7;y / I   &#x00B7;   Euler-Bernoulli</text>

  <!-- Vertical separator -->
  <line x1="298" y1="54" x2="298" y2="274" stroke="{t['border']}" stroke-width="1"/>

  <!-- Right panel: neofetch readout -->
  <text x="330" y="66" font-family="{FONT_MONO}" font-size="13.5" font-weight="700" fill="{t['ink']}">gerardesoy<tspan fill="{t['faint']}">@</tspan><tspan fill="{t['react']}">github</tspan></text>
  <line x1="330" y1="76" x2="928" y2="76" stroke="{t['border']}" stroke-width="1"/>
  {"".join(row_svg)}
  {"".join(swatch_svg)}
</svg>'''.replace("b&#x2092;", 'b<tspan dy="2" font-size="7">f</tspan>')


# ---------------------------------------------------------------------------
# Isometric 3D Contribution Skyline (inspired by @gitskins Slide 5 / MIT 3d-contrib)
# ---------------------------------------------------------------------------
def build_contrib_city_svg(theme_name: str, stats: dict, weeks: List[dict]) -> str:
    t = THEMES[theme_name]
    W, H = 960, 344

    n_weeks = len(weeks)
    # Tightly framed isometric projection so all 53 weeks + tallest spires fit cleanly inside
    tw = 9.0   # tile half-width along x/y iso axes
    th = 3.8   # tile half-height (slightly flatter oblique angle fits wide 53w cleanly!)

    def iso_raw(wi: float, di: float, z: float = 0.0) -> Tuple[float, float]:
        # Run weeks cleanly left-to-right with gentle perspective tilt (di front-to-back)
        x = wi * 10.6 - di * 6.4
        y = wi * 2.1 + di * 6.0 - z
        return x, y

    max_c = max(stats["busiest_count"], 1)

    def col_height(c: int) -> float:
        if c <= 0:
            return 2.2
        return 5.5 + 88.0 * (math.pow(c / max_c, 0.62))

    def col_level(c: int) -> str:
        if c == 0:
            return "iso0"
        if c <= 4:
            return "iso1"
        if c <= 12:
            return "iso2"
        if c <= 25:
            return "iso3"
        return "iso4"

    # Compute exact bounding box of the baseplate diamond
    corners = [iso_raw(-0.6, -0.6, 0), iso_raw(n_weeks - 0.4, -0.6, 0), iso_raw(n_weeks - 0.4, 6.6, 0), iso_raw(-0.6, 6.6, 0)]
    min_x = min(c[0] for c in corners)
    max_x = max(c[0] for c in corners)
    min_y = min(c[1] for c in corners)
    max_y = max(c[1] for c in corners)
    # Target box: x in [334..928] (594px), y in [120..286] (so 93px spires peak >= 27px top)
    dx_shift = (334.0 + 928.0) / 2.0 - (min_x + max_x) / 2.0
    dy_shift = 206.0 - (min_y + max_y) / 2.0

    def p(wi: float, di: float, z: float = 0.0) -> Tuple[float, float]:
        x, y = iso_raw(wi, di, z)
        return x + dx_shift, y + dy_shift

    # Compute baseplate slightly padded
    bp = [p(-0.6, -0.6, -3), p(n_weeks - 0.4, -0.6, -3), p(n_weeks - 0.4, 6.6, -3), p(-0.6, 6.6, -3)]
    baseplate_pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in bp)
    # Front-facing skirts of baseplate
    bp_l = [p(-0.6, 6.6, -3), p(n_weeks - 0.4, 6.6, -3), p(n_weeks - 0.4, 6.6, -10), p(-0.6, 6.6, -10)]
    bp_r = [p(-0.6, -0.6, -3), p(-0.6, 6.6, -3), p(-0.6, 6.6, -10), p(-0.6, -0.6, -10)]

    # Draw columns strictly back-to-front (smaller di first, then smaller wi? Front is larger di AND larger wi)
    cells = []
    peak_top = None
    peak_key = stats["busiest_date"]
    month_ticks: Dict[str, int] = {}

    for wi, week in enumerate(weeks):
        for day in week["contributionDays"]:
            di = day["weekday"]
            c = day["contributionCount"]
            dt = day["date"]
            ym = dt[:7]
            if dt.endswith("-01") or (wi > 0 and ym not in month_ticks and dt[8:] <= "07"):
                month_ticks[ym] = wi
            cells.append((di, wi, c, dt))

    # Since x increases with wi and decreases with di, front-most is largest di and smallest wi
    cells.sort(key=lambda item: (item[0], -item[1]))

    bars_svg = []
    pad = 0.37
    for di, wi, c, dt in cells:
        z = col_height(c)
        top_col, left_col, right_col = t[col_level(c)]

        t_n = p(wi - pad, di - pad, z)
        t_e = p(wi + pad, di - pad, z)
        t_s = p(wi + pad, di + pad, z)
        t_w = p(wi - pad, di + pad, z)

        b_w = p(wi - pad, di + pad, 0)
        b_s = p(wi + pad, di + pad, 0)
        b_n = p(wi - pad, di - pad, 0)

        # Left side face (facing viewer left: w -> n)
        bars_svg.append(
            f'<polygon points="{t_n[0]:.1f},{t_n[1]:.1f} {t_w[0]:.1f},{t_w[1]:.1f} {b_w[0]:.1f},{b_w[1]:.1f} {b_n[0]:.1f},{b_n[1]:.1f}" fill="{right_col}"/>'
        )
        # Front face (facing viewer front: w -> s)
        bars_svg.append(
            f'<polygon points="{t_w[0]:.1f},{t_w[1]:.1f} {t_s[0]:.1f},{t_s[1]:.1f} {b_s[0]:.1f},{b_s[1]:.1f} {b_w[0]:.1f},{b_w[1]:.1f}" fill="{left_col}"/>'
        )
        # Top face
        bars_svg.append(
            f'<polygon points="{t_n[0]:.1f},{t_n[1]:.1f} {t_e[0]:.1f},{t_e[1]:.1f} {t_s[0]:.1f},{t_s[1]:.1f} {t_w[0]:.1f},{t_w[1]:.1f}" fill="{top_col}"/>'
        )

        if dt == peak_key:
            peak_top = p(wi, di, z)

    # Month labels with subtle edge ticks along the front rim (di = 6.6 -> 7.1)
    label_svg = []
    for ym, wi in sorted(month_ticks.items()):
        mo_num = int(ym[5:7])
        if mo_num not in (2, 4, 6, 8, 10, 12):
            continue
        tx0, ty0 = p(wi, 6.6, -3)
        tx1, ty1 = p(wi, 7.2, -3)
        lx, ly = p(wi, 8.2, -3)
        label_svg.append(
            f'<line x1="{tx0:.1f}" y1="{ty0:.1f}" x2="{tx1:.1f}" y2="{ty1:.1f}" stroke="{t["border_strong"]}" stroke-width="0.9"/>'
            f'<text x="{lx:.1f}" y="{ly+3:.1f}" text-anchor="middle" font-family="{FONT_MONO}" font-size="9" fill="{t["faint"]}">{fmt_month_short(ym)}</text>'
        )

    peak_callout = ""
    if peak_top is not None:
        px, py = peak_top
        lx = max(px - 135, 336)
        ly = max(py - 26, 36)
        peak_callout = (
            f'<polyline points="{px:.1f},{py-2:.1f} {px-14:.1f},{ly+3:.1f} {lx+120:.1f},{ly+3:.1f}" fill="none" stroke="{t["react"]}" stroke-width="1"/>'
            f'<circle cx="{px:.1f}" cy="{py-1:.1f}" r="2.3" fill="{t["react"]}"/>'
            f'<text x="{lx+116:.1f}" y="{ly+6:.1f}" text-anchor="end" font-family="{FONT_MONO}" font-size="9.5" font-weight="600" fill="{t["react"]}">peak · {stats["busiest_count"]} ({fmt_date_short(stats["busiest_date"])})</text>'
        )

    # Left panel KPI rows
    kpi_rows = [
        ("Active days", f"{stats['active_days']} / {stats['total_days']}"),
        ("Busiest day", f"{stats['busiest_count']}  ({fmt_date_short(stats['busiest_date'])})"),
        ("Longest streak", f"{stats['longest_streak']} days"),
        ("Current streak", f"{stats['current_streak']} days"),
        ("Peak month", f"{stats['peak_month_count']}  ({fmt_month_short(stats['peak_month'])})"),
    ]
    row_svg = []
    ry = 152
    for lbl, val in kpi_rows:
        row_svg.append(
            f'<line x1="30" y1="{ry-16}" x2="278" y2="{ry-16}" stroke="{t["border"]}" stroke-width="0.9"/>'
            f'<text x="30" y="{ry}" font-family="{FONT_SANS}" font-size="11.5" fill="{t["faint"]}">{esc(lbl)}</text>'
            f'<text x="278" y="{ry}" text-anchor="end" font-family="{FONT_MONO}" font-size="11.5" font-weight="600" fill="{t["ink"]}">{esc(val)}</text>'
        )
        ry += 25

    # Tiny intensity legend
    leg_svg = []
    lx = 30
    leg_svg.append(f'<text x="{lx}" y="310" font-family="{FONT_MONO}" font-size="9" fill="{t["faint"]}">Less</text>')
    lx += 30
    for k in ("iso0", "iso1", "iso2", "iso3", "iso4"):
        leg_svg.append(f'<rect x="{lx}" y="302" width="9" height="9" rx="1.5" fill="{t[k][0]}" stroke="{t["border"]}" stroke-width="0.6"/>')
        lx += 13
    leg_svg.append(f'<text x="{lx+2}" y="310" font-family="{FONT_MONO}" font-size="9" fill="{t["faint"]}">More</text>')

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Isometric 3D GitHub contribution skyline for gerardesoy: {stats['total']} contributions">
  <rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="10" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1"/>

  <!-- Left KPI column -->
  <text x="30" y="38" font-family="{FONT_MONO}" font-size="10.2" letter-spacing="1.2" fill="{t['faint']}">CONTRIBUTION SKYLINE  ·  53W</text>
  <text x="30" y="90" font-family="{FONT_SANS}" font-size="44" font-weight="700" letter-spacing="-1.5" fill="{t['ink']}">{stats['total']:,}</text>
  <text x="30" y="112" font-family="{FONT_SANS}" font-size="12.5" fill="{t['sub']}">contributions in the last 12 months</text>
  {"".join(row_svg)}
  {"".join(leg_svg)}

  <!-- Subtle divider -->
  <line x1="302" y1="24" x2="302" y2="{H-24}" stroke="{t['border']}" stroke-width="1"/>

  <!-- Isometric Baseplate -->
  <polygon points="{baseplate_pts}" fill="{t['base_tile']}" stroke="{t['base_edge']}" stroke-width="1"/>
  <polygon points="{' '.join(f'{x:.1f},{y:.1f}' for x,y in bp_l)}" fill="{t['border']}" opacity="0.72"/>
  <polygon points="{' '.join(f'{x:.1f},{y:.1f}' for x,y in bp_r)}" fill="{t['border_strong']}" opacity="0.62"/>

  <!-- 3D Contribution Columns -->
  {"".join(bars_svg)}
  {"".join(label_svg)}
  {peak_callout}

  <text x="{W-28}" y="{H-18}" text-anchor="end" font-family="{FONT_MONO}" font-size="9" fill="{t['faint']}">@gerardesoy  ·  inspired by github-profile-3d-contrib (MIT)</text>
</svg>'''


# ---------------------------------------------------------------------------
# Contribution Activity (Last 90 Days Area Curve + Monthly Totals 2026)
# ---------------------------------------------------------------------------
def build_contrib_activity_svg(theme_name: str, stats: dict, all_days: List[dict], months: Dict[str, int]) -> str:
    t = THEMES[theme_name]
    W, H = 960, 268

    last90 = all_days[-90:]
    max90 = max((d["contributionCount"] for d in last90), default=1)
    y_ceil = max(12, math.ceil(max90 / 4.0) * 4)

    # Left panel: 90-day area chart (x=48..582, y=108..224)
    cx0, cx1 = 48.0, 582.0
    cy0, cy1 = 108.0, 224.0
    cw, ch = cx1 - cx0, cy1 - cy0

    pts = []
    peak90 = max(last90, key=lambda d: d["contributionCount"])
    peak90_xy = (cx0, cy1)
    for i, d in enumerate(last90):
        px = cx0 + cw * i / (len(last90) - 1)
        py = cy1 - ch * (d["contributionCount"] / y_ceil)
        pts.append((px, py))
        if d["date"] == peak90["date"] and peak90_xy == (cx0, cy1):
            peak90_xy = (px, py)

    line_str = " ".join(f"{px:.1f},{py:.1f}" for px, py in pts)
    area_str = f"M{cx0:.1f},{cy1:.1f} " + " ".join(f"L{px:.1f},{py:.1f}" for px, py in pts) + f" L{cx1:.1f},{cy1:.1f} Z"

    # Y-axis horizontal grid ticks
    y_grid = []
    for tick in (0, y_ceil // 2, y_ceil):
        ty = cy1 - ch * (tick / y_ceil)
        y_grid.append(
            f'<line x1="{cx0:.1f}" y1="{ty:.1f}" x2="{cx1:.1f}" y2="{ty:.1f}" stroke="{t["border"]}" stroke-width="0.8" stroke-dasharray="{"none" if tick == 0 else "3,3"}"/>'
            f'<text x="{cx0-8:.1f}" y="{ty+3.5:.1f}" text-anchor="end" font-family="{FONT_MONO}" font-size="9.2" fill="{t["faint"]}">{tick}</text>'
        )

    # Month labels along x axis
    seen_m = {}
    for i, d in enumerate(last90):
        ym = d["date"][:7]
        if ym not in seen_m:
            seen_m[ym] = i
    x_ticks = []
    for ym, idx in sorted(seen_m.items()):
        tx = cx0 + cw * idx / (len(last90) - 1)
        x_ticks.append(f'<text x="{max(tx, cx0+12):.1f}" y="{cy1+18:.1f}" text-anchor="middle" font-family="{FONT_MONO}" font-size="9.5" fill="{t["faint"]}">{fmt_month_short(ym)}</text>')

    # KPI strip across top
    kpis = [
        (f"{stats['last90']:,}", "last 90 days", t["ink"]),
        (f"{stats['active90']}", "active days (90d)", t["ink"]),
        (f"{peak90['contributionCount']}  ({fmt_date_short(peak90['date'])})", "90d peak day", t["react"]),
        (f"{stats['peak_month_count']}  ({fmt_month_short(stats['peak_month'])})", "best month (2026)", t["info"]),
    ]
    kpi_svg = []
    kx = 30
    kw = (W - 60) / 4
    for i, (val, lbl, col) in enumerate(kpis):
        if i > 0:
            kpi_svg.append(f'<line x1="{kx-10:.1f}" y1="48" x2="{kx-10:.1f}" y2="84" stroke="{t["border"]}" stroke-width="1"/>')
        kpi_svg.append(
            f'<text x="{kx:.1f}" y="66" font-family="{FONT_SANS}" font-size="20" font-weight="700" letter-spacing="-0.4" fill="{col}">{esc(val)}</text>'
            f'<text x="{kx:.1f}" y="82" font-family="{FONT_MONO}" font-size="9.5" fill="{t["faint"]}">{esc(lbl)}</text>'
        )
        kx += kw

    # Right panel: Monthly Totals 2026 (Jan..Dec)
    m_keys = [f"2026-{m:02d}" for m in range(1, 13)]
    m_vals = [months.get(k, 0) for k in m_keys]
    m_max = max(max(m_vals), 1)
    mx0, mx1 = 626.0, 926.0
    my0, my1 = 118.0, 224.0
    slot = (mx1 - mx0) / len(m_keys)
    bw = slot * 0.62
    m_bars = []
    for i, (mk, mv) in enumerate(zip(m_keys, m_vals)):
        bx = mx0 + i * slot + (slot - bw) / 2
        bh = max(2.0, (mv / m_max) * (my1 - my0)) if mv > 0 else 2.0
        by = my1 - bh
        is_peak = mv == m_max and mv > 0
        fill = t["react"] if is_peak else (t["info"] if mv >= 100 else (t["border_strong"] if mv > 0 else t["bar_bg"]))
        m_bars.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="1.5" fill="{fill}"/>')
        if is_peak or mk.endswith("-12") or mk.endswith("-05") or mk.endswith("-08") or mk.endswith("-10"):
            if mv > 0:
                m_bars.append(f'<text x="{bx+bw/2:.1f}" y="{by-4:.1f}" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.9" fill="{t["sub"] if not is_peak else t["react"]}">{mv}</text>')
        m_bars.append(f'<text x="{bx+bw/2:.1f}" y="{my1+18:.1f}" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.6" fill="{t["faint"]}">{fmt_month_short(mk)[0]}</text>')

    # Peak dot label placement
    px, py = peak90_xy
    label_anchor = "end" if px > cx1 - 85 else "start"
    label_dx = -8 if label_anchor == "end" else 8

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="90-day contribution activity curve and 2026 monthly bar chart for gerardesoy">
  <defs>
    <linearGradient id="area90-{theme_name}" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="{t['react']}" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="{t['react']}" stop-opacity="0.01"/>
    </linearGradient>
  </defs>

  <rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="10" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1"/>
  <text x="30" y="31" font-family="{FONT_MONO}" font-size="10.2" letter-spacing="1.2" fill="{t['faint']}">CONTRIBUTION ACTIVITY  ·  DAILY &amp; MONTHLY</text>
  <text x="{W-30}" y="31" text-anchor="end" font-family="{FONT_MONO}" font-size="9.8" fill="{t['faint']}">updated {esc(stats['latest_date'])}</text>

  {"".join(kpi_svg)}
  <line x1="30" y1="95" x2="{W-30}" y2="95" stroke="{t['border']}" stroke-width="1"/>

  <!-- Left: Last 90 days daily area chart -->
  <text x="48" y="103" font-family="{FONT_MONO}" font-size="8.6" fill="{t['faint']}"></text>
  {"".join(y_grid)}
  <path d="{area_str}" fill="url(#area90-{theme_name})"/>
  <polyline points="{line_str}" fill="none" stroke="{t['react']}" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round"/>
  <circle cx="{px:.1f}" cy="{py:.1f}" r="3.2" fill="{t['react']}" stroke="{t['bg']}" stroke-width="1.4"/>
  <text x="{px+label_dx:.1f}" y="{max(py-6, 114):.1f}" text-anchor="{label_anchor}" font-family="{FONT_MONO}" font-size="9" font-weight="600" fill="{t['react']}">{peak90['contributionCount']} · {fmt_date_short(peak90['date'])}</text>
  {"".join(x_ticks)}

  <!-- Divider -->
  <line x1="604" y1="108" x2="604" y2="246" stroke="{t['border']}" stroke-width="1"/>

  <!-- Right: Monthly totals 2026 -->
  <text x="626" y="110" font-family="{FONT_MONO}" font-size="9" letter-spacing="0.6" fill="{t['faint']}">MONTHLY TOTALS  ·  2026</text>
  <line x1="{mx0:.1f}" y1="{my1:.1f}" x2="{mx1:.1f}" y2="{my1:.1f}" stroke="{t['border']}" stroke-width="0.9"/>
  {"".join(m_bars)}
</svg>'''


def compute_stats(cal_data: dict) -> Tuple[dict, List[dict], List[dict], Dict[str, int]]:
    cal = cal_data["contributionsCollection"]["contributionCalendar"]
    weeks = cal["weeks"]
    days = [d for w in weeks for d in w["contributionDays"]]
    active_days = sum(1 for d in days if d["contributionCount"] > 0)
    busiest = max(days, key=lambda d: d["contributionCount"])

    longest = 0
    cur = 0
    for d in days:
        if d["contributionCount"] > 0:
            cur += 1
            longest = max(longest, cur)
        else:
            cur = 0

    current_streak = 0
    for d in reversed(days):
        if d["contributionCount"] > 0:
            current_streak += 1
        elif d == days[-1]:
            continue
        else:
            break

    months: Dict[str, int] = {}
    for d in days:
        ym = d["date"][:7]
        months[ym] = months.get(ym, 0) + d["contributionCount"]

    peak_month, peak_month_count = max(months.items(), key=lambda kv: kv[1])
    last90 = days[-90:]

    stats = {
        "total": cal["totalContributions"],
        "total_days": len(days),
        "active_days": active_days,
        "busiest_count": busiest["contributionCount"],
        "busiest_date": busiest["date"],
        "longest_streak": longest,
        "current_streak": current_streak,
        "last90": sum(d["contributionCount"] for d in last90),
        "active90": sum(1 for d in last90 if d["contributionCount"] > 0),
        "peak_month": peak_month,
        "peak_month_count": peak_month_count,
        "latest_date": days[-1]["date"],
    }
    return stats, weeks, days, months


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--calendar", required=True, help="Path to GraphQL user calendar JSON")
    parser.add_argument("--out", default="assets", help="Output directory for generated SVGs")
    args = parser.parse_args()

    with open(args.calendar, encoding="utf-8") as f:
        cal_data = json.load(f)

    stats, weeks, days, months = compute_stats(cal_data)
    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    asset_src_dir = out_dir / "src"
    for theme in ("dark", "light"):
        (out_dir / f"hero-{theme}.svg").write_text(build_hero_svg(theme, stats, asset_src_dir), encoding="utf-8")
        (out_dir / f"terminal-{theme}.svg").write_text(build_terminal_svg(theme, stats), encoding="utf-8")
        (out_dir / f"contrib-city-{theme}.svg").write_text(build_contrib_city_svg(theme, stats, weeks), encoding="utf-8")
        (out_dir / f"contrib-activity-{theme}.svg").write_text(build_contrib_activity_svg(theme, stats, days, months), encoding="utf-8")

    print(f"Generated 8 SVGs in {out_dir}")
    print("Stats:", json.dumps(stats, indent=2))


if __name__ == "__main__":
    main()
