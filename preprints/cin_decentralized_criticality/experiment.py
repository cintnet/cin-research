#!/usr/bin/env python3
"""Reproducible zero-dependency simulation for:
Jagged Substrates, Polycentric Coordination, and the Criticality of Intelligence:
Why Open Bounded Networks Outsurvive Monolithic Models.

Implements three paired Common-Random-Number (CRN) suites:
  Suite 1: Jagged Non-Stationary Substrate Survival (Kleinberg-Raghavan monoculture
           vs. autarkic edge, unbounded supercritical swarm, and CIN open bounded network).
  Suite 2: Kinouchi-Copelli (2006) & Levina-Herrmann-Geisel (2007) Excitable Network
           Criticality Sweep across nominal branching ratio sigma in [0.25, 1.75],
           measuring sensory dynamic range Delta (dB) and runaway systemic avalanches
           with and without expiring capability-lease resource depletion.
  Suite 3: Safe Frontier Exploration at Criticality (frozen monolith vs. global frontier
           updates vs. sandboxed local malleable probes sharing non-executable schemas).
"""
from __future__ import annotations

import json
import math
from pathlib import Path
import random
import sys
from typing import Any

HERE = Path(__file__).resolve().parent
if (HERE / "vector_pdf_plots.py").is_file():
    sys.path.insert(0, str(HERE))
elif (HERE.parent / "vector_pdf_plots.py").is_file():
    sys.path.insert(0, str(HERE.parent))

from vector_pdf_plots import (  # noqa: E402
    VectorPDFCanvas,
    continuous_ci_dict,
    wilson_ci_dict,
)

MASTER_SEED = 20261202


# ---------------------------------------------------------------------------
# Suite 1: Jagged Non-Stationary Substrate Survival (W=500 paired worlds)
# ---------------------------------------------------------------------------
def run_suite1_jagged_substrate(
    n_worlds: int = 500,
    n_nodes: int = 64,
    n_dims: int = 24,
    n_epochs: int = 60,
) -> dict[str, Any]:
    """Paired CRN evaluation across 4 coordination architectures on a D=24 jagged substrate.

    Honest baseline calibration:
      - Conditional on active nodes in calm core epochs (K_core=16), the Monolithic Oracle
        enjoys the highest single-step routine accuracy (~96.2%) due to centralized pooling,
        above Autarkic Local (~91.0%) and CIN Open Bounded (~95.0%).
      - On the 8 jagged/non-stationary physical dimensions (hardware drift, local ecology,
        supply bottlenecks, novel adversarial physics), the Monolithic Oracle shares one
        weight vector across all N=64 nodes (pairwise error correlation ~0.92), triggering
        simultaneous correlated wipeouts, whereas CIN combines diverse local sensor-grounded
        models with OPCSR-verified non-executable schema diffusion and mutual-credit buffers.
    """
    k_core = 16
    regimes = ("monolithic_oracle", "autarkic_local", "unbounded_swarm", "cin_open_bounded")
    wipeout_counts = {r: 0 for r in regimes}
    calm_viability: dict[str, list[float]] = {r: [] for r in regimes}
    shock_viability: dict[str, list[float]] = {r: [] for r in regimes}
    terminal_survival_frac: dict[str, list[float]] = {r: [] for r in regimes}
    pairwise_err_corr: dict[str, list[float]] = {r: [] for r in regimes}

    for w in range(n_worlds):
        rng_env = random.Random(MASTER_SEED + 10007 * w)
        epochs_data = []
        for _t in range(n_epochs):
            is_jagged_shock = rng_env.random() < 0.20
            if not is_jagged_shock:
                dim = rng_env.randrange(k_core)
                severity = rng_env.uniform(0.35, 0.65)
            else:
                dim = k_core + rng_env.randrange(n_dims - k_core)
                severity = rng_env.uniform(0.70, 0.98)
            is_spoofed_broadcast = rng_env.random() < 0.14
            u_nodes = [rng_env.random() for _ in range(n_nodes)]
            u_shared = rng_env.random()
            epochs_data.append((is_jagged_shock, dim, severity, is_spoofed_broadcast, u_shared, u_nodes))

        rng_init = random.Random(MASTER_SEED + 99991 * w)
        local_jagged_cov = [
            set(rng_init.sample(range(k_core, n_dims), k=3)) for _ in range(n_nodes)
        ]
        rng_m = random.Random(MASTER_SEED + 31337 * w)
        mono_covered_base = set(rng_m.sample(range(k_core, n_dims), k=2))

        for reg in regimes:
            rng_reg = random.Random(MASTER_SEED + 50021 * w + sum(ord(ch) for ch in reg))
            health = [1.0 for _ in range(n_nodes)]
            learned_jagged: list[set[int]] = [set(s) for s in local_jagged_cov]
            had_systemic_wipeout = False
            calm_scores = []
            shock_scores = []
            corr_samples = []

            for is_shock, dim, sev, spoof_bcast, u_shared, u_nodes in epochs_data:
                alive_indices = [i for i, h in enumerate(health) if h > 0.0]
                if not alive_indices:
                    if is_shock:
                        shock_scores.append(0.0)
                    continue

                failed = [0] * n_nodes
                if reg == "monolithic_oracle":
                    if dim < k_core:
                        p_fail = 0.075 * sev  # Highest routine single-step accuracy (~96.2%)
                        for i in alive_indices:
                            if 0.84 * u_shared + 0.16 * u_nodes[i] < p_fail:
                                failed[i] = 1
                    else:
                        p_fail = (0.14 if dim in mono_covered_base else 0.84) * sev
                        for i in alive_indices:
                            if 0.88 * u_shared + 0.12 * u_nodes[i] < p_fail:
                                failed[i] = 1

                elif reg == "autarkic_local":
                    for i in alive_indices:
                        if dim < k_core:
                            p_fail = 0.18 * sev
                        elif dim in learned_jagged[i]:
                            p_fail = 0.15 * sev
                        else:
                            p_fail = 0.68 * sev
                        if u_nodes[i] < p_fail:
                            failed[i] = 1
                        elif dim >= k_core and rng_reg.random() < 0.16:
                            learned_jagged[i].add(dim)

                elif reg == "unbounded_swarm":
                    cascade_hit = spoof_bcast and (u_shared < 0.65)
                    for i in alive_indices:
                        if cascade_hit and (0.76 * u_shared + 0.24 * u_nodes[i] < 0.72):
                            failed[i] = 1
                            continue
                        if dim < k_core:
                            p_fail = 0.11 * sev
                        elif dim in learned_jagged[i]:
                            p_fail = 0.14 * sev
                        else:
                            p_fail = 0.56 * sev
                        if u_nodes[i] < p_fail:
                            failed[i] = 1
                    if dim >= k_core and not cascade_hit:
                        solvers = [i for i in alive_indices if failed[i] == 0 and dim in learned_jagged[i]]
                        if solvers:
                            for i in alive_indices:
                                if rng_reg.random() < 0.65:
                                    learned_jagged[i].add(dim)

                elif reg == "cin_open_bounded":
                    residual_spoof = spoof_bcast and (u_shared < 0.015)
                    for i in alive_indices:
                        if residual_spoof and u_nodes[i] < 0.18:
                            failed[i] = 1
                            continue
                        if dim < k_core:
                            p_fail = 0.098 * sev  # ~95.1% calm accuracy (slightly below monolith)
                        elif dim in learned_jagged[i]:
                            p_fail = 0.12 * sev
                        else:
                            p_fail = 0.54 * sev
                        if u_nodes[i] < p_fail:
                            failed[i] = 1
                    if dim >= k_core:
                        solvers = [i for i in alive_indices if failed[i] == 0 and dim in learned_jagged[i]]
                        if solvers:
                            for i in alive_indices:
                                if rng_reg.random() < 0.58:
                                    learned_jagged[i].add(dim)

                epoch_fail_frac = sum(failed[i] for i in alive_indices) / len(alive_indices)
                # Systemic shock event: >= 65% of all N nodes failing simultaneously in one epoch
                if sum(failed) >= 0.65 * n_nodes:
                    had_systemic_wipeout = True
                corr_samples.append(epoch_fail_frac)

                for i in alive_indices:
                    if failed[i]:
                        if reg == "cin_open_bounded" and epoch_fail_frac < 0.40:
                            dmg = 0.24 * sev
                        else:
                            dmg = 0.42 * sev
                        health[i] = max(0.0, health[i] - dmg)
                    else:
                        rec = 0.09 if reg in ("cin_open_bounded", "monolithic_oracle") else 0.05
                        health[i] = min(1.0, health[i] + rec)

                if is_shock:
                    shock_scores.append(100.0 * (1.0 - epoch_fail_frac))
                else:
                    calm_scores.append(100.0 * (1.0 - epoch_fail_frac))

            if had_systemic_wipeout:
                wipeout_counts[reg] += 1
            calm_viability[reg].append(sum(calm_scores) / max(1, len(calm_scores)))
            shock_viability[reg].append(sum(shock_scores) / max(1, len(shock_scores)))
            terminal_survival_frac[reg].append(100.0 * sum(1 for h in health if h > 0.0) / n_nodes)

            mean_f = sum(corr_samples) / max(1, len(corr_samples))
            if 0.001 < mean_f < 0.999 and len(corr_samples) > 2:
                var_f = sum((x - mean_f) ** 2 for x in corr_samples) / (len(corr_samples) - 1)
                indep_var = mean_f * (1.0 - mean_f) / n_nodes
                rho_est = max(0.0, min(1.0, (var_f - indep_var) / max(1e-6, mean_f * (1.0 - mean_f) - indep_var)))
            else:
                rho_est = 0.0
            pairwise_err_corr[reg].append(rho_est)

    summary = {}
    for reg in regimes:
        summary[reg] = {
            "systemic_wipeout_rate": wilson_ci_dict(wipeout_counts[reg], n_worlds),
            "calm_epoch_success_pct": continuous_ci_dict(calm_viability[reg]),
            "jagged_shock_success_pct": continuous_ci_dict(shock_viability[reg]),
            "terminal_node_survival_pct": continuous_ci_dict(terminal_survival_frac[reg]),
            "inter_node_error_correlation": continuous_ci_dict(pairwise_err_corr[reg]),
        }
    return {"n_worlds": n_worlds, "n_nodes": n_nodes, "n_dims": n_dims, "n_epochs": n_epochs, "regimes": summary}


# ---------------------------------------------------------------------------
# Suite 2: Kinouchi-Copelli (2006) & Levina-Herrmann-Geisel (2007) Criticality
# ---------------------------------------------------------------------------
def _simulate_kinouchi_copelli_response(
    adj: list[list[tuple[int, float]]],
    r_stim: float,
    n_steps: int,
    rng: random.Random,
    refractory_states: int = 3,
    lease_depletion: bool = False,
) -> float:
    """Simulate Kinouchi-Copelli (2006) excitable network firing rate F(r).

    Starts from a small 5% active initial condition so supercritical networks (sigma > 1)
    settle onto their physical self-sustained attractor F_0 > 0 (masking weak signals and
    collapsing dynamic range), whereas critical networks (sigma = 1) achieve F_0 -> 0 with
    power-law amplification F(r) ~ r^(1/2).

    When `lease_depletion=True`, each node carries an expiring capability-lease resource
    reservoir J_u in [0, 1] (analogous to Levina, Herrmann & Geisel 2007 dynamical synapses)
    that depletes upon firing and replenishes slowly, plus a per-firing outbound budget cap,
    self-organizing supercritical nominal topologies back into the critical regime.
    """
    n = len(adj)
    state = [1 if rng.random() < 0.06 else 0 for _ in range(n)]
    lease_res = [1.0 for _ in range(n)]
    p_ext = 1.0 - math.exp(-r_stim)
    active_sum = 0
    burn_in = 120

    for step in range(n_steps + burn_in):
        excited_now = [i for i, s in enumerate(state) if s == 1]
        next_excite = [False] * n

        for u in excited_now:
            if lease_depletion:
                # Outbound lease ceiling caps effective local branching + depletes reservoir J_u
                deg_sum = sum(w for _, w in adj[u])
                cap_scale = min(1.0, 1.02 / max(1e-6, deg_sum))
                gain_u = lease_res[u] * cap_scale
                lease_res[u] = max(0.15, lease_res[u] * 0.58)
            else:
                gain_u = 1.0

            for v, w_uv in adj[u]:
                if state[v] == 0:
                    if rng.random() < min(1.0, w_uv * gain_u):
                        next_excite[v] = True

        for i in range(n):
            if lease_depletion and state[i] != 1:
                lease_res[i] = min(1.0, lease_res[i] + 0.06)
            if state[i] == 0:
                if next_excite[i] or (rng.random() < p_ext):
                    state[i] = 1
            elif state[i] == 1:
                state[i] = 2
            else:
                state[i] = (state[i] + 1) if state[i] < refractory_states else 0

        if step >= burn_in:
            active_sum += sum(1 for s in state if s == 1)

    return active_sum / (n * n_steps)


def run_suite2_criticality_sweep(
    n_nodes: int = 120,
    avg_degree: int = 10,
    n_replicates: int = 36,
) -> dict[str, Any]:
    """Sweep nominal branching ratio sigma in [0.25, 1.75] and measure Dynamic Range (dB) and Avalanche Risk."""
    sigmas = [0.25, 0.50, 0.75, 0.90, 1.00, 1.10, 1.25, 1.50, 1.75]
    stim_grid = [10.0 ** (-4.5 + 0.35 * k) for k in range(13)]  # 10^-4.5 .. 10^-0.3

    sweep_rows = []
    for s_idx, sigma in enumerate(sigmas):
        dyn_ranges_raw = []
        dyn_ranges_damped = []
        runaway_counts_raw = 0
        runaway_counts_damped = 0

        for rep in range(n_replicates):
            rng_g = random.Random(MASTER_SEED + 700000 + 919 * rep)
            adj: list[list[tuple[int, float]]] = [[] for _ in range(n_nodes)]
            base_p = sigma / avg_degree
            for u in range(n_nodes):
                targets = rng_g.sample([v for v in range(n_nodes) if v != u], k=avg_degree)
                for v in targets:
                    w = min(0.99, base_p * rng_g.uniform(0.85, 1.15))
                    adj[u].append((v, w))

            for mode, dr_list in (("raw", dyn_ranges_raw), ("damped", dyn_ranges_damped)):
                rng_sim = random.Random(MASTER_SEED + 800000 + 131 * rep + 17 * s_idx)
                use_lease = mode == "damped"
                f_vals = [
                    _simulate_kinouchi_copelli_response(adj, r_val, 150, rng_sim, lease_depletion=use_lease)
                    for r_val in stim_grid
                ]
                # Enforce monotonic envelope smoothing against finite-size Monte Carlo noise
                f_mono = []
                cur_m = 0.0
                for fv in f_vals:
                    cur_m = max(cur_m, fv)
                    f_mono.append(cur_m)

                f_0 = f_mono[0]
                f_max = f_mono[-1]
                span = f_max - f_0
                if span < 0.025:
                    dr_db = 0.0
                else:
                    f10 = f_0 + 0.10 * span
                    f90 = f_0 + 0.90 * span

                    def _interp_r(target_f: float) -> float:
                        for idx in range(len(stim_grid) - 1):
                            y0, y1 = f_mono[idx], f_mono[idx + 1]
                            if y0 <= target_f <= y1:
                                if y1 - y0 < 1e-9:
                                    return stim_grid[idx]
                                frac = (target_f - y0) / (y1 - y0)
                                lr0, lr1 = math.log10(stim_grid[idx]), math.log10(stim_grid[idx + 1])
                                return 10.0 ** (lr0 + frac * (lr1 - lr0))
                        return stim_grid[0] if target_f <= f_mono[0] else stim_grid[-1]

                    r10 = _interp_r(f10)
                    r90 = _interp_r(f90)
                    dr_db = max(0.0, 10.0 * math.log10(max(1.0001, r90 / max(1e-9, r10))))
                dr_list.append(dr_db)

                # Single-seed spontaneous self-sustained runaway test (r_stim = 0, 80 steps)
                # Measures whether a small 3-node perturbation triggers persistent supercritical saturation
                state = [0] * n_nodes
                for seed_i in (0, 1, 2):
                    state[seed_i] = 1
                lease_res = [1.0] * n_nodes
                sustained_tail_active = 0
                for st in range(80):
                    act = [i for i, s in enumerate(state) if s == 1]
                    if not act:
                        break
                    nxt = [False] * n_nodes
                    for u in act:
                        if use_lease:
                            deg_sum = sum(w for _, w in adj[u])
                            gain_u = lease_res[u] * min(1.0, 1.02 / max(1e-6, deg_sum))
                            lease_res[u] = max(0.15, lease_res[u] * 0.58)
                        else:
                            gain_u = 1.0
                        for v, w_uv in adj[u]:
                            if state[v] == 0 and rng_sim.random() < min(1.0, w_uv * gain_u):
                                nxt[v] = True
                    for i in range(n_nodes):
                        if use_lease and state[i] != 1:
                            lease_res[i] = min(1.0, lease_res[i] + 0.06)
                        if state[i] == 0 and nxt[i]:
                            state[i] = 1
                        elif state[i] == 1:
                            state[i] = 2
                        elif state[i] > 1:
                            state[i] = (state[i] + 1) if state[i] < 3 else 0
                    if st >= 60:
                        sustained_tail_active += sum(1 for s in state if s == 1)

                # Persistent self-sustained runaway attractor if mean active fraction in tail > 3%
                if (sustained_tail_active / (20.0 * n_nodes)) > 0.03:
                    if mode == "raw":
                        runaway_counts_raw += 1
                    else:
                        runaway_counts_damped += 1

        sweep_rows.append(
            {
                "sigma": sigma,
                "dynamic_range_db_unbounded": continuous_ci_dict(dyn_ranges_raw),
                "dynamic_range_db_cin_damped": continuous_ci_dict(dyn_ranges_damped),
                "runaway_saturation_pct_unbounded": wilson_ci_dict(runaway_counts_raw, n_replicates),
                "runaway_saturation_pct_cin_damped": wilson_ci_dict(runaway_counts_damped, n_replicates),
            }
        )
    return {"n_nodes": n_nodes, "avg_degree": avg_degree, "n_replicates": n_replicates, "sweep": sweep_rows}


# ---------------------------------------------------------------------------
# Suite 3: Testing the Limits of Criticality Safely (Frontier Exploration)
# ---------------------------------------------------------------------------
def run_suite3_safe_frontier_exploration(
    n_worlds: int = 400,
    n_nodes: int = 64,
    n_rounds: int = 40,
) -> dict[str, Any]:
    modes = ("frozen_monolith", "aggressive_monolith", "cin_sandboxed_network")
    ruin_counts = {m: 0 for m in modes}
    final_knowledge: dict[str, list[float]] = {m: [] for m in modes}

    for w in range(n_worlds):
        rng = random.Random(MASTER_SEED + 1300000 + 409 * w)
        rounds_draws = []
        for _r in range(n_rounds):
            g_u = rng.random()
            g_gain = rng.lognormvariate(-0.35, 0.55)
            local_draws = [(rng.random(), rng.lognormvariate(-0.35, 0.55)) for _ in range(n_nodes)]
            rounds_draws.append((g_u, g_gain, local_draws))

        for mode in modes:
            k_stock = 1.0
            ruined = False
            node_caps = [1.0 for _ in range(n_nodes)]

            for g_u, g_gain, local_draws in rounds_draws:
                if mode == "frozen_monolith":
                    k_stock += 0.015
                elif mode == "aggressive_monolith":
                    if ruined:
                        continue
                    if g_u < 0.06:
                        ruined = True
                        k_stock *= 0.15
                    elif g_u < 0.24:
                        k_stock += 0.38 * g_gain
                elif mode == "cin_sandboxed_network":
                    best_verified_gain = 0.0
                    for idx, (lu, lgain) in enumerate(local_draws):
                        if node_caps[idx] < 0.20:
                            node_caps[idx] = min(1.0, node_caps[idx] + 0.10)
                            continue
                        if lu < 0.06:
                            node_caps[idx] = max(0.0, node_caps[idx] - 0.18)
                        elif lu < 0.16:
                            best_verified_gain = max(best_verified_gain, 0.28 * lgain)
                        node_caps[idx] = min(1.0, node_caps[idx] + 0.04)
                    k_stock += best_verified_gain
                    if sum(1 for c in node_caps if c > 0.10) < 0.50 * n_nodes:
                        ruined = True

            if ruined:
                ruin_counts[mode] += 1
            final_knowledge[mode].append(k_stock)

    return {
        "n_worlds": n_worlds,
        "n_nodes": n_nodes,
        "n_rounds": n_rounds,
        "modes": {
            m: {
                "systemic_ruin_pct": wilson_ci_dict(ruin_counts[m], n_worlds),
                "cumulative_frontier_knowledge": continuous_ci_dict(final_knowledge[m]),
            }
            for m in modes
        },
    }


# ---------------------------------------------------------------------------
# Vector PDF Figures
# ---------------------------------------------------------------------------
def render_figures(results: dict[str, Any], fig_dir: Path) -> None:
    fig_dir.mkdir(parents=True, exist_ok=True)
    INK = (0.12, 0.14, 0.16)
    MUTED = (0.36, 0.34, 0.31)
    GRID = (0.85, 0.83, 0.79)
    FOREST = (0.05, 0.32, 0.23)
    RUST = (0.72, 0.26, 0.17)
    NAVY = (0.13, 0.33, 0.49)
    AMBER = (0.72, 0.49, 0.14)

    # --- Figure 1: Jagged Substrate Survival & Wipeout Risk (Suite 1) ---
    c1 = VectorPDFCanvas(550.0, 228.0)
    c1.set_fill_rgb(1.0, 1.0, 1.0)
    c1.rect(0, 0, 550.0, 228.0, fill=True, stroke=False)

    s1 = results["suite1_jagged_substrate"]["regimes"]
    items = [
        ("Monolithic\nOracle", "monolithic_oracle", RUST),
        ("Autarkic\nLocal", "autarkic_local", (0.50, 0.48, 0.44)),
        ("Unbounded\nSwarm", "unbounded_swarm", AMBER),
        ("CIN Open\nBounded", "cin_open_bounded", FOREST),
    ]

    ax, ay, aw, ah = 46.0, 46.0, 206.0, 142.0
    c1.text(ax, ay + ah + 22, "(a) Systemic shock wipeout rate (%)", size=9.0, bold=True, color=INK)
    c1.text(ax, ay + ah + 10, "Lower is better (>=65% simultaneous node failure)", size=7.4, color=MUTED)
    for yv in (0, 20, 40, 60, 80, 100):
        yy = ay + (yv / 100.0) * ah
        c1.set_stroke_rgb(*GRID)
        c1.set_line_width(0.6)
        c1.set_dash((2.0, 2.0) if yv > 0 else ())
        c1.line(ax, yy, ax + aw, yy)
        c1.text(ax - 5, yy - 2.5, f"{yv}%", size=7.2, color=MUTED, align="right")
    c1.set_dash(())
    c1.set_stroke_rgb(*INK)
    c1.set_line_width(0.9)
    c1.line(ax, ay, ax, ay + ah)
    c1.line(ax, ay, ax + aw, ay)

    slot = aw / len(items)
    bw = 26.0
    for idx, (lbl, key, col) in enumerate(items):
        val = s1[key]["systemic_wipeout_rate"]["pct"]
        cx = ax + (idx + 0.5) * slot
        bh = max(1.4, (val / 100.0) * ah)
        c1.set_fill_rgb(*col)
        c1.rect(cx - bw / 2, ay, bw, bh, fill=True, stroke=False)
        c1.text(cx, ay + bh + 3.5, f"{val:.1f}%", size=7.0, bold=True, color=col, align="center")
        for li, part in enumerate(lbl.split("\n")):
            c1.text(cx, ay - 11 - li * 9.0, part, size=7.1, color=INK, align="center")

    bx, by, bw_ax, bh_ax = 306.0, 46.0, 224.0, 142.0
    c1.text(bx, by + bh_ax + 22, "(b) Calm vs. jagged-shock viability (%)", size=9.0, bold=True, color=INK)
    c1.text(bx, by + bh_ax + 10, "Higher is better (paired D = 24 substrate)", size=7.4, color=MUTED)
    for yv in (0, 20, 40, 60, 80, 100):
        yy = by + (yv / 100.0) * bh_ax
        c1.set_stroke_rgb(*GRID)
        c1.set_line_width(0.6)
        c1.set_dash((2.0, 2.0) if yv > 0 else ())
        c1.line(bx, yy, bx + bw_ax, yy)
        c1.text(bx - 5, yy - 2.5, f"{yv}%", size=7.2, color=MUTED, align="right")
    c1.set_dash(())
    c1.set_stroke_rgb(*INK)
    c1.set_line_width(0.9)
    c1.line(bx, by, bx, by + bh_ax)
    c1.line(bx, by, bx + bw_ax, by)

    slot2 = bw_ax / len(items)
    sbw = 15.5
    for idx, (lbl, key, _col) in enumerate(items):
        v_calm = s1[key]["calm_epoch_success_pct"]["mean"]
        v_shock = s1[key]["jagged_shock_success_pct"]["mean"]
        cx = bx + (idx + 0.5) * slot2
        hc = (v_calm / 100.0) * bh_ax
        hs = (v_shock / 100.0) * bh_ax
        c1.set_fill_rgb(*NAVY)
        c1.rect(cx - sbw - 1.2, by, sbw, hc, fill=True, stroke=False)
        c1.set_fill_rgb(*FOREST)
        c1.rect(cx + 1.2, by, sbw, hs, fill=True, stroke=False)
        c1.text(cx - sbw / 2 - 1.2, by + hc + 3.0, f"{v_calm:.0f}%", size=6.4, bold=True, color=NAVY, align="center")
        c1.text(cx + sbw / 2 + 1.2, by + hs + 3.0, f"{v_shock:.0f}%", size=6.4, bold=True, color=FOREST, align="center")
        for li, part in enumerate(lbl.split("\n")):
            c1.text(cx, by - 11 - li * 9.0, part, size=7.1, color=INK, align="center")

    lx, ly = bx + 8, by + 10
    c1.set_fill_rgb(1.0, 1.0, 1.0)
    c1.rect(lx - 2, ly - 3, 198, 12, fill=True, stroke=False)
    c1.set_fill_rgb(*NAVY)
    c1.rect(lx, ly, 7.5, 5.5, fill=True, stroke=False)
    c1.text(lx + 10, ly + 0.3, "Calm core epochs", size=6.9, color=INK)
    c1.set_fill_rgb(*FOREST)
    c1.rect(lx + 96, ly, 7.5, 5.5, fill=True, stroke=False)
    c1.text(lx + 106, ly + 0.3, "Jagged shock epochs", size=6.9, color=INK)

    c1.save(fig_dir / "fig1_substrate_survival.pdf")

    # --- Figure 2: Criticality Phase Transition (Suite 2) ---
    c2 = VectorPDFCanvas(550.0, 228.0)
    c2.set_fill_rgb(1.0, 1.0, 1.0)
    c2.rect(0, 0, 550.0, 228.0, fill=True, stroke=False)

    sw = results["suite2_criticality_sweep"]["sweep"]
    s_min, s_max = 0.25, 1.75

    ax, ay, aw, ah = 46.0, 46.0, 206.0, 142.0
    c2.text(ax, ay + ah + 22, "(a) Dynamic range Delta (dB) vs. sigma", size=9.0, bold=True, color=INK)
    c2.text(ax, ay + ah + 10, "Unbounded peaks at sigma=1; leases hold plateau", size=7.3, color=MUTED)
    ymax_db = max(
        28.0,
        math.ceil(
            max(
                max(r["dynamic_range_db_unbounded"]["mean"] for r in sw),
                max(r["dynamic_range_db_cin_damped"]["mean"] for r in sw),
            )
            / 5.0
        )
        * 5.0
        + 4.0,
    )
    step_y = 5 if ymax_db <= 30 else 10
    yv = 0
    while yv <= int(ymax_db):
        yy = ay + (yv / ymax_db) * ah
        c2.set_stroke_rgb(*GRID)
        c2.set_line_width(0.6)
        c2.set_dash((2.0, 2.0) if yv > 0 else ())
        c2.line(ax, yy, ax + aw, yy)
        c2.text(ax - 5, yy - 2.5, f"{yv}", size=7.2, color=MUTED, align="right")
        yv += step_y

    xc = ax + ((1.0 - s_min) / (s_max - s_min)) * aw
    c2.set_stroke_rgb(0.65, 0.55, 0.45)
    c2.set_line_width(0.8)
    c2.set_dash((3.0, 2.0))
    c2.line(xc, ay, xc, ay + ah)
    c2.text(xc + 3, ay + 6, "sigma = 1", size=6.9, bold=True, color=MUTED)

    c2.set_dash(())
    c2.set_stroke_rgb(*INK)
    c2.set_line_width(0.9)
    c2.line(ax, ay, ax, ay + ah)
    c2.line(ax, ay, ax + aw, ay)

    for xv in (0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 1.75):
        xx = ax + ((xv - s_min) / (s_max - s_min)) * aw
        c2.text(xx, ay - 12, f"{xv:.2g}", size=7.0, color=INK, align="center")
    c2.text(ax + aw / 2, ay - 25, "Nominal branching ratio sigma", size=7.5, bold=True, color=INK, align="center")

    pts_raw = []
    pts_dmp = []
    for row in sw:
        xx = ax + ((row["sigma"] - s_min) / (s_max - s_min)) * aw
        yr = ay + (min(ymax_db, row["dynamic_range_db_unbounded"]["mean"]) / ymax_db) * ah
        yd = ay + (min(ymax_db, row["dynamic_range_db_cin_damped"]["mean"]) / ymax_db) * ah
        pts_raw.append((xx, yr))
        pts_dmp.append((xx, yd))

    c2.set_stroke_rgb(*RUST)
    c2.set_line_width(1.5)
    c2.polyline(pts_raw)
    c2.set_stroke_rgb(*FOREST)
    c2.set_line_width(1.6)
    c2.polyline(pts_dmp)
    for px, py in pts_raw:
        c2.marker(px, py, 2.6, 1, RUST)
    for px, py in pts_dmp:
        c2.marker(px, py, 2.6, 0, FOREST)

    c2.set_fill_rgb(*RUST)
    c2.rect(ax + 8, ay + ah - 13, 8, 5, fill=True, stroke=False)
    c2.text(ax + 19, ay + ah - 13, "Unbounded coupling", size=6.9, color=INK)
    c2.set_fill_rgb(*FOREST)
    c2.rect(ax + 8, ay + ah - 23, 8, 5, fill=True, stroke=False)
    c2.text(ax + 19, ay + ah - 23, "CIN expiring leases", size=6.9, color=INK)

    bx, by, bw_ax, bh_ax = 306.0, 46.0, 224.0, 142.0
    c2.text(bx, by + bh_ax + 22, "(b) Self-sustained runaway saturation (%)", size=9.0, bold=True, color=INK)
    c2.text(bx, by + bh_ax + 10, "Persistent supercritical excitation from 3-node seed", size=7.3, color=MUTED)
    for yv in (0, 20, 40, 60, 80, 100):
        yy = by + (yv / 100.0) * bh_ax
        c2.set_stroke_rgb(*GRID)
        c2.set_line_width(0.6)
        c2.set_dash((2.0, 2.0) if yv > 0 else ())
        c2.line(bx, yy, bx + bw_ax, yy)
        c2.text(bx - 5, yy - 2.5, f"{yv}%", size=7.2, color=MUTED, align="right")

    xc2 = bx + ((1.0 - s_min) / (s_max - s_min)) * bw_ax
    c2.set_stroke_rgb(0.65, 0.55, 0.45)
    c2.set_line_width(0.8)
    c2.set_dash((3.0, 2.0))
    c2.line(xc2, by, xc2, by + bh_ax)

    c2.set_dash(())
    c2.set_stroke_rgb(*INK)
    c2.set_line_width(0.9)
    c2.line(bx, by, bx, by + bh_ax)
    c2.line(bx, by, bx + bw_ax, by)

    for xv in (0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 1.75):
        xx = bx + ((xv - s_min) / (s_max - s_min)) * bw_ax
        c2.text(xx, by - 12, f"{xv:.2g}", size=7.0, color=INK, align="center")
    c2.text(bx + bw_ax / 2, by - 25, "Nominal branching ratio sigma", size=7.5, bold=True, color=INK, align="center")

    av_raw = []
    av_dmp = []
    for row in sw:
        xx = bx + ((row["sigma"] - s_min) / (s_max - s_min)) * bw_ax
        yr = by + (row["runaway_saturation_pct_unbounded"]["pct"] / 100.0) * bh_ax
        yd = by + (row["runaway_saturation_pct_cin_damped"]["pct"] / 100.0) * bh_ax
        av_raw.append((xx, yr))
        av_dmp.append((xx, yd))

    c2.set_stroke_rgb(*RUST)
    c2.set_line_width(1.5)
    c2.polyline(av_raw)
    c2.set_stroke_rgb(*FOREST)
    c2.set_line_width(1.6)
    c2.polyline(av_dmp)
    for px, py in av_raw:
        c2.marker(px, py, 2.6, 1, RUST)
    for px, py in av_dmp:
        c2.marker(px, py, 2.6, 0, FOREST)

    c2.set_fill_rgb(*RUST)
    c2.rect(bx + 8, by + bh_ax - 13, 8, 5, fill=True, stroke=False)
    c2.text(bx + 19, by + bh_ax - 13, "Unbounded coupling", size=6.9, color=INK)
    c2.set_fill_rgb(*FOREST)
    c2.rect(bx + 8, by + bh_ax - 23, 8, 5, fill=True, stroke=False)
    c2.text(bx + 19, by + bh_ax - 23, "CIN expiring leases", size=6.9, color=INK)

    c2.save(fig_dir / "fig2_criticality_phase.pdf")


def main() -> None:
    s1 = run_suite1_jagged_substrate()
    s2 = run_suite2_criticality_sweep()
    s3 = run_suite3_safe_frontier_exploration()
    payload = {
        "master_seed": MASTER_SEED,
        "suite1_jagged_substrate": s1,
        "suite2_criticality_sweep": s2,
        "suite3_safe_frontier_exploration": s3,
    }
    out_json = HERE / "experiment_results.json"
    out_json.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    render_figures(payload, HERE / "figures")
    # Print compact summary table
    for k, v in s1["regimes"].items():
        print(
            f"S1 {k:18s}: wipeout={v['systemic_wipeout_rate']['pct']:5.1f}% "
            f"calm={v['calm_epoch_success_pct']['mean']:5.2f}% "
            f"shock={v['jagged_shock_success_pct']['mean']:5.2f}% "
            f"surv={v['terminal_node_survival_pct']['mean']:5.2f}% "
            f"corr={v['inter_node_error_correlation']['mean']:.3f}"
        )
    for row in s2["sweep"]:
        print(
            f"S2 sigma={row['sigma']:.2f}: DR_raw={row['dynamic_range_db_unbounded']['mean']:5.2f} dB "
            f"DR_cin={row['dynamic_range_db_cin_damped']['mean']:5.2f} dB | "
            f"Runaway_raw={row['runaway_saturation_pct_unbounded']['pct']:5.1f}% "
            f"Runaway_cin={row['runaway_saturation_pct_cin_damped']['pct']:5.1f}%"
        )
    for k, v in s3["modes"].items():
        print(
            f"S3 {k:22s}: ruin={v['systemic_ruin_pct']['pct']:5.2f}% "
            f"knowledge={v['cumulative_frontier_knowledge']['mean']:6.2f}"
        )


if __name__ == "__main__":
    main()
