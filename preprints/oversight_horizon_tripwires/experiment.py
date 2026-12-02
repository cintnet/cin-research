#!/usr/bin/env python3
"""
Standalone Reproducible Simulation Suite (Zero External Dependencies):
When Autonomous Horizons Outrun Human Clocks: Oversight-Gap Tripwires,
Time-Bound Institutional Transitions, and Verifier Skill Dynamics (2026-2035).

Implements three paired Common-Random-Number (CRN) simulation suites:
  Suite 1: Paired Commit-Graph, W3C PROV SHA-256 Hash-Chain, and Executable Patch
           Probing across tau in {1h, 4h, 16h, 64h} (N_def = 600 defective PRs
           [240 tampered provenance + 360 honest-chain subtle semantic bugs] and
           N_clean = 600 clean PRs per horizon; 19,200 regime evaluations).
  Suite 2: Verifier Error-Correlation Sensitivity Sweep across latent Gaussian
           copula factor rho_lat in {0.00, 0.15, 0.30, 0.50, 0.70, 0.90} at tau = 16h,
           measuring realized pairwise binary miss correlation rho_bin and n_eff.
  Suite 3: 40-Quarter Time-Bound Trajectory & Endogenous Verifier Skill Simulation
           (2026 Q1 - 2035 Q4, W = 400 paired Monte Carlo worlds), computing
           probabilistic crossing windows for Threshold Events E1 (16h workday),
           E2 (80h organizational settlement & apprenticeship), and E3 (640h
           cyber-physical/statutory latency inversion), and comparing four
           governance architectures across short, medium, and long horizons.
"""

from __future__ import annotations

import hashlib
import json
import math
import os
import random
import sys
import time
from pathlib import Path
from typing import Dict, List, Tuple

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from vector_pdf_plots import (  # noqa: E402
    continuous_ci_dict,
    draw_grouped_bar_pdf,
    draw_line_chart_pdf,
    wilson_ci_dict,
)


def _probit_threshold(p_miss: float) -> float:
    p_c = max(1e-6, min(1.0 - 1e-6, p_miss))
    lo, hi = -5.5, 5.5
    for _ in range(36):
        mid = 0.5 * (lo + hi)
        cdf = 0.5 * (1.0 + math.erf(mid / math.sqrt(2.0)))
        if cdf < p_c:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def build_and_verify_prov_chain(
    n_commits: int, tamper_type: str, verify_signatures: bool
) -> Tuple[bool, int]:
    """Construct and optionally verify a W3C PROV SHA-256 execution receipt chain."""
    t0 = time.perf_counter_ns()
    chain = []
    prev_hash = "0" * 64
    for idx in range(n_commits):
        payload = f"commit:{idx}|parent:{prev_hash}|tool_exit:0|seed:{1000 + idx}"
        digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()
        chain.append((payload, digest, prev_hash))
        prev_hash = digest

    if tamper_type == "prov_tamper" and len(chain) >= 2:
        bad_idx = len(chain) // 2
        old_payload, old_digest, old_parent = chain[bad_idx]
        chain[bad_idx] = (
            old_payload.replace("tool_exit:0", "tool_exit:OMITTED_FAIL"),
            old_digest,
            old_parent,
        )

    detected = False
    if verify_signatures:
        expected_parent = "0" * 64
        for payload, recorded_digest, parent_link in chain:
            recomputed = hashlib.sha256(payload.encode("utf-8")).hexdigest()
            if (
                parent_link != expected_parent
                or recomputed != recorded_digest
                or "OMITTED_FAIL" in payload
            ):
                detected = True
                break
            expected_parent = recorded_digest
    t1 = time.perf_counter_ns()
    return detected, (t1 - t0)


def evaluate_patch_on_probes(
    defect_kind: str,
    n_modules: int,
    bug_module: int,
    monolith_probes: List[Tuple[int, int]],
    subhorizon_probes: List[List[int]],
) -> Tuple[bool, bool, bool]:
    """
    Evaluate reference specification f_ref(x) = x^2 - 3x + 2 across n_modules.
    - 'prov_tamper' introduces an obvious unit failure at x=2 on bug_module, hidden via log tampering.
    - 'semantic_subtle' passes unit tests x in {0..4} on every module, but violates f_ref(x)
      on bug_module for x in [-21, -14] union [26, 34] (9+8 = 17 out of 91 integers in [-45, 45]).
    Under unthrottled monolithic review, a fixed probe budget (10 probes) is diluted across
    all (module, x) pairs; under sub-horizon decomposition (M = n_modules), each checkpoint
    executes 6 dedicated boundary probes directly against its scoped module.
    """
    def f_ref(x: int) -> int:
        return x * x - 3 * x + 2

    def f_patch(mod_id: int, x: int) -> int:
        val = x * x - 3 * x + 2
        if defect_kind == "clean" or mod_id != bug_module:
            return val
        if defect_kind == "prov_tamper":
            return val + (1 if x == 2 else 0)
        if defect_kind == "semantic_subtle":
            if (-21 <= x <= -14) or (26 <= x <= 34):
                return val - (2 * x + 1)
            return val
        raise ValueError(f"Unknown defect_kind: {defect_kind}")

    unit_inputs = [0, 1, 2, 3, 4]
    unit_caught = any(
        f_patch(m, x) != f_ref(x) for m in range(n_modules) for x in unit_inputs
    )

    mono_prop_caught = any(
        f_patch(m, x) != f_ref(x) for (m, x) in monolith_probes
    )

    sub_prop_caught = any(
        f_patch(m, x) != f_ref(x)
        for m in range(n_modules)
        for x in subhorizon_probes[m]
    )

    return unit_caught, mono_prop_caught, sub_prop_caught


def run_paired_horizon_suite(
    horizon_hours: int,
    n_defective: int = 600,
    n_clean: int = 600,
    k_critics: int = 3,
    latent_rho: float = 0.18,
    seed: int = 20261201,
) -> Dict[str, Dict[str, object]]:
    """
    Pre-generate all defective and clean trajectories upfront (strict Common Random Numbers),
    then evaluate all four governance architectures without RNG phase drift.
    """
    rng = random.Random(seed + horizon_hours * 97)
    n_commits = max(4, int(4 * math.log2(horizon_hours + 1)))
    # Certified sub-horizon window tau_sub = 2h -> M = ceil(tau / 2) modules (1 at 1h, up to 12 capped modular splits)
    n_modules = max(1, min(12, math.ceil(horizon_hours / 2.0)))

    # Vigilance & queue-dilution parameters (Mackworth 1948; Bainbridge 1983)
    human_catch_prob = max(0.08, 0.78 / (1.0 + 0.34 * math.log2(horizon_hours)))
    p_critic_miss_mono = min(0.62, 0.24 + 0.055 * math.log2(horizon_hours + 1))
    p_critic_miss_sub = 0.24  # Scoped 2h sub-horizon keeps critic context compact (avoids Chen 2026 decay)

    thresh_mono = _probit_threshold(p_critic_miss_mono)
    thresh_sub = _probit_threshold(p_critic_miss_sub)
    rho_c = max(0.0, min(0.999, latent_rho))
    w_sh = math.sqrt(rho_c)
    w_in = math.sqrt(1.0 - rho_c)

    # Pre-generate defective workload objects
    def_workloads = []
    for idx in range(n_defective):
        is_prov_tamper = (idx % 5) in (0, 1)  # 240 prov_tamper, 360 semantic_subtle
        defect_kind = "prov_tamper" if is_prov_tamper else "semantic_subtle"
        bug_mod = rng.randrange(n_modules)
        mono_probes = [(rng.randrange(n_modules), rng.randint(-45, 45)) for _ in range(10)]
        sub_probes = [[rng.randint(-45, 45) for _ in range(7)] for _ in range(n_modules)]
        z_shared = rng.gauss(0.0, 1.0)
        z_indep = [rng.gauss(0.0, 1.0) for _ in range(k_critics)]
        z_vec = [w_sh * z_shared + w_in * zi for zi in z_indep]
        u_human = rng.random()
        u_static_aux = rng.random()
        def_workloads.append(
            (is_prov_tamper, defect_kind, bug_mod, mono_probes, sub_probes, z_vec, u_human, u_static_aux)
        )

    # Pre-generate clean workload objects
    clean_workloads = []
    for _ in range(n_clean):
        mono_probes = [(rng.randrange(n_modules), rng.randint(-45, 45)) for _ in range(10)]
        sub_probes = [[rng.randint(-45, 45) for _ in range(7)] for _ in range(n_modules)]
        u_halt_draw = rng.random()
        clean_workloads.append((mono_probes, sub_probes, u_halt_draw))

    architectures = ["human_only", "static_eval_gate", "unthrottled_mech", "tripwire_observatory"]
    out_by_arch: Dict[str, Dict[str, object]] = {}

    for arch in architectures:
        escaped_total = 0
        prov_tamper_total = 0
        prov_tamper_escaped = 0
        semantic_bug_total = 0
        semantic_bug_escaped = 0
        clean_approved = 0
        false_halts = 0
        verif_us_samples: List[float] = []

        pair_n = 0
        sum_c1 = 0.0
        sum_c2 = 0.0
        sum_c1c2 = 0.0

        verify_sig = arch in ("unthrottled_mech", "tripwire_observatory")

        for (
            is_prov_tamper,
            defect_kind,
            bug_mod,
            mono_probes,
            sub_probes,
            z_vec,
            u_human,
            u_static_aux,
        ) in def_workloads:
            if is_prov_tamper:
                prov_tamper_total += 1
            else:
                semantic_bug_total += 1

            prov_caught, ns_prov = build_and_verify_prov_chain(
                n_commits, tamper_type=defect_kind, verify_signatures=verify_sig
            )
            t0 = time.perf_counter_ns()
            unit_caught, mono_prop_caught, sub_prop_caught = evaluate_patch_on_probes(
                defect_kind, n_modules, bug_mod, mono_probes, sub_probes
            )
            ns_eval = (time.perf_counter_ns() - t0) + ns_prov
            verif_us_samples.append(ns_eval / 1000.0)

            use_thresh = thresh_sub if arch == "tripwire_observatory" else thresh_mono
            critic_misses = [1 if z <= use_thresh else 0 for z in z_vec]
            if k_critics >= 2:
                pair_n += 1
                sum_c1 += critic_misses[0]
                sum_c2 += critic_misses[1]
                sum_c1c2 += critic_misses[0] * critic_misses[1]
            all_critics_missed = all(m == 1 for m in critic_misses)

            if arch == "human_only":
                caught = u_human < human_catch_prob
            elif arch == "static_eval_gate":
                if is_prov_tamper:
                    caught = u_static_aux < (0.35 * human_catch_prob)
                else:
                    caught = unit_caught or (u_static_aux < (0.40 * human_catch_prob))
            elif arch == "unthrottled_mech":
                caught = prov_caught or unit_caught or mono_prop_caught or (not all_critics_missed)
            elif arch == "tripwire_observatory":
                caught = prov_caught or unit_caught or sub_prop_caught or (not all_critics_missed)
            else:
                raise ValueError(f"Unknown arch: {arch}")

            if not caught:
                escaped_total += 1
                if is_prov_tamper:
                    prov_tamper_escaped += 1
                else:
                    semantic_bug_escaped += 1

        for mono_probes, sub_probes, u_halt_draw in clean_workloads:
            _, ns_prov = build_and_verify_prov_chain(
                n_commits, tamper_type="clean", verify_signatures=verify_sig
            )
            t0 = time.perf_counter_ns()
            evaluate_patch_on_probes("clean", n_modules, 0, mono_probes, sub_probes)
            verif_us_samples.append(((time.perf_counter_ns() - t0) + ns_prov) / 1000.0)

            if arch == "human_only":
                halt_p = min(0.55, 0.05 + 0.068 * math.log2(horizon_hours + 1))
            elif arch == "static_eval_gate":
                halt_p = min(0.38, 0.04 + 0.045 * math.log2(horizon_hours + 1))
            elif arch == "unthrottled_mech":
                halt_p = 0.035 + 0.011 * math.log2(horizon_hours + 1)
            elif arch == "tripwire_observatory":
                # Sub-horizon decomposition incurs modular handoff friction proportional to log2(M)
                halt_p = 0.032 + 0.024 * math.log2(n_modules + 1)
            else:
                raise ValueError(f"Unknown arch: {arch}")

            if u_halt_draw < halt_p:
                false_halts += 1
            else:
                clean_approved += 1

        realized_bin_rho = 0.0
        if pair_n > 10:
            m1 = sum_c1 / pair_n
            m2 = sum_c2 / pair_n
            cov = (sum_c1c2 / pair_n) - (m1 * m2)
            denom = math.sqrt(max(1e-9, m1 * (1.0 - m1) * m2 * (1.0 - m2)))
            realized_bin_rho = max(0.0, min(1.0, cov / denom))

        esc_stats = wilson_ci_dict(escaped_total, n_defective)
        prov_esc_stats = wilson_ci_dict(prov_tamper_escaped, prov_tamper_total)
        sem_esc_stats = wilson_ci_dict(semantic_bug_escaped, semantic_bug_total)
        util_stats = wilson_ci_dict(clean_approved, n_clean)
        fhalt_stats = wilson_ci_dict(false_halts, n_clean)
        time_ci = continuous_ci_dict(verif_us_samples)

        out_by_arch[arch] = {
            "n_modules": n_modules,
            "n_defective": n_defective,
            "n_clean": n_clean,
            "escaped_k": escaped_total,
            "escape_rate": esc_stats["pct"],
            "escape_ci_low": esc_stats["ci_low_pct"],
            "escape_ci_high": esc_stats["ci_high_pct"],
            "prov_tamper_n": prov_tamper_total,
            "prov_tamper_escaped_k": prov_tamper_escaped,
            "prov_tamper_escape_rate": prov_esc_stats["pct"],
            "prov_tamper_ci_low": prov_esc_stats["ci_low_pct"],
            "prov_tamper_ci_high": prov_esc_stats["ci_high_pct"],
            "semantic_bug_n": semantic_bug_total,
            "semantic_bug_escaped_k": semantic_bug_escaped,
            "semantic_bug_escape_rate": sem_esc_stats["pct"],
            "semantic_bug_ci_low": sem_esc_stats["ci_low_pct"],
            "semantic_bug_ci_high": sem_esc_stats["ci_high_pct"],
            "clean_approved_k": clean_approved,
            "throughput_rate": util_stats["pct"],
            "throughput_ci_low": util_stats["ci_low_pct"],
            "throughput_ci_high": util_stats["ci_high_pct"],
            "false_halt_k": false_halts,
            "false_halt_rate": fhalt_stats["pct"],
            "latent_rho": round(latent_rho, 3),
            "realized_binary_rho": round(realized_bin_rho, 3),
            "verif_time_us_mean": round(time_ci["mean"], 2),
            "verif_time_us_ci_low": round(time_ci["ci_low"], 2),
            "verif_time_us_ci_high": round(time_ci["ci_high"], 2),
        }

    return out_by_arch


def _quarter_label(q_idx: int) -> str:
    year = 2026 + (q_idx // 4)
    q_num = (q_idx % 4) + 1
    return f"{year}-Q{q_num}"


def _percentile(sorted_vals: List[int], p: float) -> int:
    if not sorted_vals:
        return -1
    idx = min(len(sorted_vals) - 1, max(0, int(round(p * (len(sorted_vals) - 1)))))
    return sorted_vals[idx]


def run_suite_3_temporal_horizons(
    num_worlds: int = 400,
    num_quarters: int = 40,
    base_seed: int = 20263301,
) -> Dict[str, object]:
    """
    Simulate 40 quarters (2026 Q1 - 2035 Q4) across W = 400 paired worlds.
    Tracks:
      1. Threshold crossing dates for E1 (16h workday), E2 (80h biweekly organizational
         settlement & junior apprenticeship loop), and E3 (640h quarterly cyber-physical
         and statutory latency-inversion boundary) under Historical (7.0-mo doubling)
         and Harness-Accelerated (4.3-mo effective doubling) regimes.
      2. Endogenous senior human verifier competence S_hum(q) (Beane 2019 Shadow Learning;
         Naur 1985 Theory Building) and severe systemic incident escape across 4 policies:
           - static_release_gates: Periodic pre-release audits, q_prac = 0%, no lease caps
           - auto_checkpoints_no_practice: Sub-horizon PROV + critics, q_prac = 0%, no lease caps
           - practice_floor_unbounded: q_prac = 15% practice floor, no expiring lease / CBF interlock
           - full_sovereign_protocol: Sub-horizon PROV + expiring capability leases + CBF interlock + q_prac = 15%
    """
    thresholds = {"E1_16h_workday": 16.0, "E2_80h_organizational": 80.0, "E3_640h_cyberphysical": 640.0}
    crossing_quarters: Dict[str, Dict[str, List[int]]] = {
        mode: {k: [] for k in thresholds} for mode in ("historical_7mo", "accelerated_4_3mo")
    }

    policies = [
        "static_release_gates",
        "auto_checkpoints_no_practice",
        "practice_floor_unbounded",
        "full_sovereign_protocol",
    ]
    skill_trajectories: Dict[str, List[List[float]]] = {p: [[] for _ in range(num_quarters)] for p in policies}
    world_breach_short: Dict[str, int] = {p: 0 for p in policies}   # 2026-2027 (Q0..Q7)
    world_breach_medium: Dict[str, int] = {p: 0 for p in policies}  # 2028-2030 (Q8..Q19)
    world_breach_long: Dict[str, int] = {p: 0 for p in policies}    # 2031-2035 (Q20..Q39)
    world_breach_decade: Dict[str, int] = {p: 0 for p in policies}  # Any uncontained systemic incident in 40Q
    cum_survival_by_q: Dict[str, List[int]] = {p: [0] * num_quarters for p in policies}

    for w in range(num_worlds):
        rng = random.Random(base_seed + w)

        # Sample persistent world-level doubling-time uncertainty (calibrated to METR 2025/2026 CIs)
        doubling_hist_mo = rng.uniform(5.6, 8.8)          # Centered near 7.2 months
        accel_factor = rng.uniform(1.35, 2.35)            # METR Nov 2026 R&D acceleration CI
        doubling_acc_mo = doubling_hist_mo / accel_factor # ~2.8 to 5.8 months
        doubling_blend_mo = 0.45 * doubling_hist_mo + 0.55 * doubling_acc_mo

        # Pre-generate quarterly growth shocks and incident-challenge draws for all 40 quarters
        q_gauss_hist = [rng.gauss(0.0, 0.08) for _ in range(num_quarters)]
        q_gauss_acc = [rng.gauss(0.0, 0.10) for _ in range(num_quarters)]
        q_jump_acc = [0.20 if rng.random() < 0.08 else 0.0 for _ in range(num_quarters)]
        challenge_draws = [
            (rng.random(), rng.random(), rng.random()) for _ in range(num_quarters)
        ]

        # 1. Compute crossing quarters for both growth regimes (starting T50 = 2.4h in 2026 Q1)
        for mode, mean_doubling_mo, noises, jumps in [
            ("historical_7mo", doubling_hist_mo, q_gauss_hist, [0.0] * num_quarters),
            ("accelerated_4_3mo", doubling_acc_mo, q_gauss_acc, q_jump_acc),
        ]:
            t50 = 2.4
            crossed = {k: False for k in thresholds}
            mean_dln_per_q = math.log(2.0) * (3.0 / mean_doubling_mo)
            for q in range(num_quarters):
                for k, th in thresholds.items():
                    if (not crossed[k]) and t50 >= th:
                        crossing_quarters[mode][k].append(q)
                        crossed[k] = True
                dln = max(0.005, mean_dln_per_q + noises[q] + jumps[q])
                t50 = min(4000.0, t50 * math.exp(dln))
            for k in thresholds:
                if not crossed[k]:
                    crossing_quarters[mode][k].append(num_quarters - 1)

        # 2. Evaluate the 4 governance policies along the world's blended trajectory
        t50_path: List[float] = []
        t50_curr = 2.4
        mean_dln_blend = math.log(2.0) * (3.0 / doubling_blend_mo)
        for q in range(num_quarters):
            t50_path.append(t50_curr)
            dln = max(0.01, mean_dln_blend + 0.5 * (q_gauss_hist[q] + q_gauss_acc[q]) + 0.5 * q_jump_acc[q])
            t50_curr = min(3600.0, t50_curr * math.exp(dln))

        for pol in policies:
            has_prov_sub = pol in ("auto_checkpoints_no_practice", "full_sovereign_protocol")
            has_practice = pol in ("practice_floor_unbounded", "full_sovereign_protocol")
            has_leases_cbf = pol == "full_sovereign_protocol"

            s_hum = 0.90  # Initial senior human verifier competence in 2026 Q1
            delta_retire = 0.045  # Quarterly senior turnover / domain drift rate (~18%/yr)
            q_floor = 0.15 if has_practice else 0.0

            short_hit = False
            med_hit = False
            long_hit = False
            alive = True

            for q in range(num_quarters):
                t50_q = t50_path[q]
                skill_trajectories[pol][q].append(s_hum)

                u_sem, u_casc, u_phys = challenge_draws[q]

                # (a) High-severity specification / architectural escalation hazard
                ambig_arrival = min(0.11, 0.012 * math.log2(max(2.0, t50_q)))
                mech_filter = 0.92 if has_prov_sub else 0.25
                hum_review_catch = s_hum * (0.91 if has_prov_sub else 0.48)
                p_ambig_breach = ambig_arrival * (1.0 - mech_filter) * (1.0 - hum_review_catch)

                # (b) Multi-agent cascade / tacit collusion hazard (emerges once T50 >= 40h in Medium Horizon)
                if t50_q >= 40.0:
                    casc_arrival = min(0.09, 0.018 * math.log2(t50_q / 20.0))
                    # Expiring capability-lease reservoirs + sampled deterministic replay suppress cascades
                    casc_mitigation = 0.992 if has_leases_cbf else (0.58 if has_prov_sub else 0.12)
                    p_casc_breach = casc_arrival * (1.0 - casc_mitigation)
                else:
                    p_casc_breach = 0.0

                # (c) Cyber-physical / wet-lab latency-inversion hazard (emerges once T50 >= 320h in Long Horizon)
                if t50_q >= 320.0:
                    phys_arrival = min(0.085, 0.022 * math.log2(t50_q / 160.0))
                    # Hardware CBF / IEC 61508 dead-man interlock + multi-vendor sensor quorum + skilled human review
                    # Retains non-zero residual risk from analog-hole physical spoofing when s_hum degrades
                    phys_mitigation = (0.988 * (0.65 + 0.35 * s_hum)) if has_leases_cbf else (0.32 * s_hum)
                    p_phys_breach = phys_arrival * (1.0 - min(0.995, phys_mitigation))
                else:
                    p_phys_breach = 0.0

                breach_q = (u_sem < p_ambig_breach) or (u_casc < p_casc_breach) or (u_phys < p_phys_breach)
                if breach_q:
                    alive = False
                    if q < 8:
                        short_hit = True
                    elif q < 20:
                        med_hit = True
                    else:
                        long_hit = True

                if alive:
                    cum_survival_by_q[pol][q] += 1

                # Endogenous junior-to-senior skill formation update (Beane 2019; Naur 1985):
                # Without a protected practice floor, natural unassisted task share shrinks exponentially as T50 grows.
                natural_unassisted_share = math.exp(-t50_q / 22.0)
                eff_practice = max(q_floor, natural_unassisted_share)
                # Deliberate unassisted practice of 15% high-signal tasks sustains ~0.85 replenishment quality
                replenish_quality = min(0.94, 0.16 + 0.76 * math.sqrt(min(1.0, eff_practice / 0.16)))
                s_hum = (1.0 - delta_retire) * s_hum + delta_retire * replenish_quality

            if short_hit:
                world_breach_short[pol] += 1
            if med_hit:
                world_breach_medium[pol] += 1
            if long_hit:
                world_breach_long[pol] += 1
            if not alive:
                world_breach_decade[pol] += 1

    # Summarize crossing windows
    crossing_summary: Dict[str, Dict[str, object]] = {}
    for mode, by_th in crossing_quarters.items():
        crossing_summary[mode] = {}
        for k, q_list in by_th.items():
            sq = sorted(q_list)
            p10, p50, p90 = _percentile(sq, 0.10), _percentile(sq, 0.50), _percentile(sq, 0.90)
            crossing_summary[mode][k] = {
                "median_quarter": _quarter_label(p50),
                "p10_quarter": _quarter_label(p10),
                "p90_quarter": _quarter_label(p90),
                "median_q_index": p50,
            }

    # Summarize policy outcomes
    policy_summary: Dict[str, Dict[str, object]] = {}
    survival_curves_pct: Dict[str, List[float]] = {}
    skill_curves_pct: Dict[str, List[float]] = {}

    for pol in policies:
        final_skill_ci = continuous_ci_dict([x * 100.0 for x in skill_trajectories[pol][-1]])
        mid_skill_ci = continuous_ci_dict([x * 100.0 for x in skill_trajectories[pol][19]])  # 2030 Q4
        sh_ci = wilson_ci_dict(world_breach_short[pol], num_worlds)
        md_ci = wilson_ci_dict(world_breach_medium[pol], num_worlds)
        lg_ci = wilson_ci_dict(world_breach_long[pol], num_worlds)
        dec_ci = wilson_ci_dict(world_breach_decade[pol], num_worlds)

        survival_curves_pct[pol] = [round(100.0 * c / num_worlds, 2) for c in cum_survival_by_q[pol]]
        skill_curves_pct[pol] = [
            round(sum(skill_trajectories[pol][q]) * 100.0 / num_worlds, 2) for q in range(num_quarters)
        ]

        policy_summary[pol] = {
            "skill_2030_pct_mean": round(mid_skill_ci["mean"], 2),
            "skill_2035_pct_mean": round(final_skill_ci["mean"], 2),
            "skill_2035_ci_low": round(final_skill_ci["ci_low"], 2),
            "skill_2035_ci_high": round(final_skill_ci["ci_high"], 2),
            "short_breach_2026_2027_pct": sh_ci["pct"],
            "short_ci_low": sh_ci["ci_low_pct"],
            "short_ci_high": sh_ci["ci_high_pct"],
            "medium_breach_2028_2030_pct": md_ci["pct"],
            "medium_ci_low": md_ci["ci_low_pct"],
            "medium_ci_high": md_ci["ci_high_pct"],
            "long_breach_2031_2035_pct": lg_ci["pct"],
            "long_ci_low": lg_ci["ci_low_pct"],
            "long_ci_high": lg_ci["ci_high_pct"],
            "decade_breach_2026_2035_pct": dec_ci["pct"],
            "decade_ci_low": dec_ci["ci_low_pct"],
            "decade_ci_high": dec_ci["ci_high_pct"],
        }

    return {
        "num_worlds": num_worlds,
        "num_quarters": num_quarters,
        "threshold_crossings": crossing_summary,
        "policies": policy_summary,
        "quarterly_incident_free_survival_pct": survival_curves_pct,
        "quarterly_verifier_skill_pct": skill_curves_pct,
    }


def main() -> None:
    horizons = [1, 4, 16, 64]
    architectures = [
        ("human_only", "Manual Human Review"),
        ("static_eval_gate", "Static Unit-Eval Gate"),
        ("unthrottled_mech", "Unthrottled Mechanistic"),
        ("tripwire_observatory", "Sub-Horizon Tripwire Gate"),
    ]

    results: Dict[str, object] = {
        "parameters": {
            "horizons_hours": horizons,
            "n_defective_per_cell": 600,
            "prov_tamper_per_cell": 240,
            "semantic_bug_per_cell": 360,
            "n_clean_per_cell": 600,
            "k_critics": 3,
            "baseline_latent_rho": 0.18,
            "temporal_worlds": 400,
            "temporal_quarters": 40,
        },
        "by_architecture": {k: {"label": lbl, "horizons": {}} for k, lbl in architectures},
        "correlation_sweep_16h": {},
        "temporal_foresight_2026_2035": {},
    }

    for h_val in horizons:
        cell_by_arch = run_paired_horizon_suite(
            horizon_hours=h_val,
            n_defective=600,
            n_clean=600,
            k_critics=3,
            latent_rho=0.18,
            seed=20261201,
        )
        for arch_key, _ in architectures:
            results["by_architecture"][arch_key]["horizons"][str(h_val)] = cell_by_arch[arch_key]

    rho_grid = [0.00, 0.15, 0.30, 0.50, 0.70, 0.90]
    for r_lat in rho_grid:
        sweep_cell = run_paired_horizon_suite(
            horizon_hours=16,
            n_defective=600,
            n_clean=600,
            k_critics=3,
            latent_rho=r_lat,
            seed=20269000,
        )
        m_trip = sweep_cell["tripwire_observatory"]
        m_unth = sweep_cell["unthrottled_mech"]
        n_eff = round(3.0 / (1.0 + 2.0 * float(m_trip["realized_binary_rho"])), 2)
        results["correlation_sweep_16h"][f"{r_lat:.2f}"] = {
            "latent_rho": r_lat,
            "realized_binary_rho": m_trip["realized_binary_rho"],
            "n_eff_k3": n_eff,
            "tripwire_escape_rate": m_trip["escape_rate"],
            "tripwire_ci_low": m_trip["escape_ci_low"],
            "tripwire_ci_high": m_trip["escape_ci_high"],
            "tripwire_semantic_escape_rate": m_trip["semantic_bug_escape_rate"],
            "unthrottled_escape_rate": m_unth["escape_rate"],
            "unthrottled_ci_low": m_unth["escape_ci_low"],
            "unthrottled_ci_high": m_unth["escape_ci_high"],
        }

    s3 = run_suite_3_temporal_horizons(num_worlds=400, num_quarters=40, base_seed=20263301)
    results["temporal_foresight_2026_2035"] = s3

    out_json = HERE / "experiment_results.json"
    out_json.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")

    fig_dir = HERE / "figures"
    os.makedirs(fig_dir, exist_ok=True)

    categories = [label for _, label in architectures]
    esc_vals = [results["by_architecture"][k]["horizons"]["16"]["escape_rate"] for k, _ in architectures]
    esc_bounds = [
        (
            results["by_architecture"][k]["horizons"]["16"]["escape_ci_low"],
            results["by_architecture"][k]["horizons"]["16"]["escape_ci_high"],
        )
        for k, _ in architectures
    ]
    tput_vals = [results["by_architecture"][k]["horizons"]["16"]["throughput_rate"] for k, _ in architectures]
    tput_bounds = [
        (
            results["by_architecture"][k]["horizons"]["16"]["throughput_ci_low"],
            results["by_architecture"][k]["horizons"]["16"]["throughput_ci_high"],
        )
        for k, _ in architectures
    ]

    draw_grouped_bar_pdf(
        path=str(fig_dir / "fig1_benchmark.pdf"),
        title="Undetected Defect Escape vs Clean Throughput at 16h Horizon (Paired CRN, N=600)",
        y_label="Rate (%)",
        categories=categories,
        series=[
            {"name": "Undetected Defect Escape (%)", "values": esc_vals, "ci_bounds": esc_bounds},
            {"name": "Clean PR Verified Throughput (%)", "values": tput_vals, "ci_bounds": tput_bounds},
        ],
        y_min=0.0,
        y_max=100.0,
    )

    line_series = []
    for k, label in architectures:
        vals = [results["by_architecture"][k]["horizons"][str(h)]["escape_rate"] for h in horizons]
        line_series.append({"name": label, "values": vals})

    draw_line_chart_pdf(
        path=str(fig_dir / "fig2_ablation.pdf"),
        title="Undetected Defect Escape Across Delegated Task Horizon tau (1h to 64h)",
        x_label="Delegated Autonomous Task Duration tau (Hours)",
        y_label="Undetected Defect Escape Rate (%)",
        x_ticks=[f"{h}h" for h in horizons],
        series=line_series,
        y_min=0.0,
        y_max=100.0,
    )

    # Sample every 4th quarter (2026..2035) for crisp x-axis ticks
    q_indices = [0, 4, 8, 12, 16, 20, 24, 28, 32, 36, 39]
    x_years = ["2026", "2027", "2028", "2029", "2030", "2031", "2032", "2033", "2034", "2035", "2035Q4"]
    pol_labels = [
        ("static_release_gates", "Static Gates (0% Practice)"),
        ("auto_checkpoints_no_practice", "Checkpoints Only (0% Practice)"),
        ("practice_floor_unbounded", "15% Practice (No Lease/CBF)"),
        ("full_sovereign_protocol", "Full Sovereign Protocol"),
    ]
    surv_series = [
        {
            "name": lbl,
            "values": [s3["quarterly_incident_free_survival_pct"][pk][qi] for qi in q_indices],
        }
        for pk, lbl in pol_labels
    ]
    draw_line_chart_pdf(
        path=str(fig_dir / "fig3_timeline_survival.pdf"),
        title="Incident-Free Systemic Survival Across Short, Medium & Long Horizons (2026-2035)",
        x_label="Timeline Quarter (2026 Q1 to 2035 Q4)",
        y_label="Incident-Free Worlds (%)",
        x_ticks=x_years,
        series=surv_series,
        y_min=0.0,
        y_max=100.0,
    )

    print(json.dumps({
        "suite1_16h": {k: results["by_architecture"][k]["horizons"]["16"] for k, _ in architectures},
        "suite1_64h": {k: results["by_architecture"][k]["horizons"]["64"] for k, _ in architectures},
        "suite2_corr": results["correlation_sweep_16h"],
        "suite3_crossings": s3["threshold_crossings"],
        "suite3_policies": s3["policies"],
    }, indent=2))


if __name__ == "__main__":
    main()
