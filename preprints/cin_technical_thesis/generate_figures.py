#!/usr/bin/env python3
"""Generate publication-grade vector PDF benchmark plots for the CIN Unified Technical Thesis."""
from __future__ import annotations

from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
from vector_pdf_plots import VectorPDFCanvas  # noqa: E402

INK = (0.12, 0.14, 0.16)
MUTED = (0.36, 0.34, 0.31)
GRID = (0.84, 0.82, 0.78)


def build_benchmark_figure(out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    W, H = 560.0, 236.0
    c = VectorPDFCanvas(W, H)
    c.set_fill_rgb(1.0, 1.0, 1.0)
    c.rect(0, 0, W, H, fill=True, stroke=False)

    # --- Panel (a): Defense-in-depth adversarial failure / corruption rates (%) ---
    ax_x, ax_y, ax_w, ax_h = 44.0, 48.0, 214.0, 146.0
    c.text(ax_x, ax_y + ax_h + 23, "(a) Adversarial failure & corruption rates (%)", size=9.2, bold=True, color=INK)
    c.text(ax_x, ax_y + ax_h + 11, "Lower is better across paired deterministic suites", size=7.6, color=MUTED)

    y_max = 100.0
    for yv in (0, 20, 40, 60, 80, 100):
        yy = ax_y + (yv / y_max) * ax_h
        c.set_stroke_rgb(*GRID)
        c.set_line_width(0.6)
        c.set_dash((2.0, 2.0) if yv > 0 else ())
        c.line(ax_x, yy, ax_x + ax_w, yy)
        c.text(ax_x - 5, yy - 2.5, f"{yv}%", size=7.3, color=MUTED, align="right")

    c.set_dash(())
    c.set_stroke_rgb(*INK)
    c.set_line_width(0.9)
    c.line(ax_x, ax_y, ax_x, ax_y + ax_h)
    c.line(ax_x, ax_y, ax_x + ax_w, ax_y)

    groups = [
        ("8-Vector\nRed-Team", 81.90, 0.05),
        ("RT5 Honest\nUnder-Calib.", 100.00, 0.00),
        ("Sampled\nReplay", 38.00, 1.50),
        ("Supplier\nFailover", 20.50, 0.00),
    ]
    slot_w = ax_w / len(groups)
    bar_w = 16.5
    col_base = (0.72, 0.27, 0.18)
    col_cin = (0.05, 0.32, 0.23)

    for idx, (lbl, v_base, v_cin) in enumerate(groups):
        cx = ax_x + (idx + 0.5) * slot_w
        h_b = max(1.2, (v_base / y_max) * ax_h)
        h_c = max(1.4, (v_cin / y_max) * ax_h)
        c.set_fill_rgb(*col_base)
        c.rect(cx - bar_w - 1.5, ax_y, bar_w, h_b, fill=True, stroke=False)
        c.set_fill_rgb(*col_cin)
        c.rect(cx + 1.5, ax_y, bar_w, h_c, fill=True, stroke=False)
        c.text(cx - bar_w / 2 - 1.5, ax_y + h_b + 3.5, f"{v_base:.1f}%", size=6.7, bold=True, color=col_base, align="center")
        lbl_cin = f"{v_cin:.2f}%" if 0.0 < v_cin < 1.0 else f"{v_cin:.1f}%"
        c.text(cx + bar_w / 2 + 1.5, ax_y + h_c + 3.5, lbl_cin, size=6.7, bold=True, color=col_cin, align="center")
        for li, part in enumerate(lbl.split("\n")):
            c.text(cx, ax_y - 11 - li * 9.0, part, size=7.1, color=INK, align="center")

    # Legend inside upper-right of Panel (a)
    lx, ly = ax_x + 112, ax_y + ax_h - 14
    c.set_fill_rgb(*col_base)
    c.rect(lx, ly, 7.5, 5.5, fill=True, stroke=False)
    c.text(lx + 10, ly + 0.3, "Unprotected baseline", size=7.0, color=INK)
    c.set_fill_rgb(*col_cin)
    c.rect(lx, ly - 10.5, 7.5, 5.5, fill=True, stroke=False)
    c.text(lx + 10, ly - 10.2, "CIN defense stack", size=7.0, color=INK)

    # --- Panel (b): Clearing efficiency & 80% liquidity-shock resilience (%) ---
    bx_x, bx_y, bx_w, bx_h = 308.0, 48.0, 236.0, 146.0
    c.text(bx_x, bx_y + bx_h + 23, "(b) Allocation efficiency at D = 32 commodities (%)", size=9.2, bold=True, color=INK)
    c.text(bx_x, bx_y + bx_h + 11, "Higher is better (N = 40 nodes, 24 paired CRN worlds)", size=7.6, color=MUTED)

    for yv in (0, 20, 40, 60, 80, 100):
        yy = bx_y + (yv / 100.0) * bx_h
        c.set_stroke_rgb(*GRID)
        c.set_line_width(0.6)
        c.set_dash((2.0, 2.0) if yv > 0 else ())
        c.line(bx_x, yy, bx_x + bx_w, yy)
        c.text(bx_x - 5, yy - 2.5, f"{yv}%", size=7.3, color=MUTED, align="right")

    c.set_dash(())
    c.set_stroke_rgb(*INK)
    c.set_line_width(0.9)
    c.line(bx_x, bx_y, bx_x, bx_y + bx_h)
    c.line(bx_x, bx_y, bx_x + bx_w, bx_y)

    regimes = [
        ("Bilateral\nBarter", 51.50, (0.55, 0.52, 0.48)),
        ("Cash\n(80% Shock)", 63.24, (0.72, 0.27, 0.18)),
        ("Cash\n(Nominal)", 89.79, (0.75, 0.50, 0.18)),
        ("Unverified\nADMM", 92.28, (0.16, 0.36, 0.52)),
        ("Mutual Cr.\n(80% Shock)", 97.03, (0.12, 0.44, 0.32)),
        ("FP-PDIC\n(20% Audit)", 98.06, (0.05, 0.32, 0.23)),
    ]
    r_slot = bx_w / len(regimes)
    r_bw = 21.5
    for idx, (lbl, val, col) in enumerate(regimes):
        cx = bx_x + (idx + 0.5) * r_slot
        bh = (val / 100.0) * bx_h
        c.set_fill_rgb(*col)
        c.rect(cx - r_bw / 2, bx_y, r_bw, bh, fill=True, stroke=False)
        c.text(cx, bx_y + bh + 3.5, f"{val:.1f}%", size=6.7, bold=True, color=col, align="center")
        for li, part in enumerate(lbl.split("\n")):
            c.text(cx, bx_y - 11 - li * 9.0, part, size=6.8, color=INK, align="center")

    c.save(out_path)


if __name__ == "__main__":
    target = HERE / "figures" / "fig_thesis_benchmarks.pdf"
    build_benchmark_figure(target)
    print(f"Wrote {target} ({target.stat().st_size} bytes)")
