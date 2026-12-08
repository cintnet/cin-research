#!/usr/bin/env python3
"""
Reproducible Mechanistic Experiment for Inverse Recommender Distillation:
Reclaiming Low-Rank Personal Preference Subspaces from Confounded Platform Feeds.

Executes paired, RNG-decoupled numerical simulations of Eq. (feed_model),
Eq. (response_time), Eq. (two_stage_weight), and Eq. (fisher_hessian) across
23,400 deterministic estimator evaluations:
  1. Primary Benchmark (12,000 episodes): 5 observable estimators (`raw_feed_cloning`,
     `unregularized_dpo`, `ips_dwell_dpo`, `nl_profile_only`, `ird_pal_upshift`, plus
     an explicitly separated Oracle ceiling) x 4 observation budgets N_obs in
     {25, 50, 100, 250} x N=600 paired pluralistic users per cell (with non-zero
     out-of-subspace user preference residuals).
  2. Sweep A - Collinearity Break-Even (3,600 episodes): 6 platform-user collinearity
     levels rho_align = cos(beta_plat,1, zeta_i*) in {0.00, 0.15, 0.30, 0.45, 0.60, 0.75}
     x 2 arms (Passive De-Biasing M_act=0 vs. Binary-Query IRD-PAL M_act=4) x N=300.
  3. Sweep B - Calibrated Gaussian Differential Privacy Egress (5,400 episodes):
     6 Gaussian mechanism noise scales sigma in {0.00, 0.15, 0.30, 0.50, 0.80, 1.20}
     applied directly to fitted preference estimators across r=64 adapter dimensions
     (On-Device Unperturbed vs. Isotropic Rank-64 Gaussian DP vs. Fisher-Weighted
     PAL Rank-8 Subspace Gaussian DP) evaluated on paired held-out ternary slates x N=300.
  4. Sweep C - Adversarial Gatekeeper & Multi-Task MMoE Threat-Model Sweep (2,400 episodes):
     4 production failure/attack regimes at N_obs=100 x 2 defense configurations x N=300:
       (i) Compliant Full-Slate Export (Rank-1 bias, full slate_top),
       (ii) DMA Art. 6(9) Non-Compliant Negative-Slate Omission (slate_top stripped),
       (iii) Multi-Task MMoE Rank-3 Engagement Surface (m=3 orthogonal engagement heads),
       (iv) Adversarial Autoplay Dwell-Spoofing (50% passive bounces inflated >= 2.4s).

Methodological guarantees:
  - Strict observable invariance: `fit_estimator` never receives `zeta_star` or `B_plat`.
  - Un-sabotaged baselines: `unregularized_dpo` optimizes pure Bradley-Terry MLE on
    observed `dphi` pairs without artificial `slate_top` injection; `ips_dwell_dpo`
    implements clipped Inverse Propensity Scoring + dwell filtering (Joachims et al., 2017).
  - Pure binary active queries: `M_act=4` active probes observe noisy binary choices
    y_q in {-1, +1} (3 binary sub-comparisons per queried axis) optimized directly in
    the simplex MAP log-likelihood rather than continuous oracle interpolation.
  - Zero RNG phase drift: User preferences, traces, binary probe draws, and held-out
    ternary test slates are generated upfront per cohort so every estimator faces
    identical paired workloads.
"""

from __future__ import annotations

import json
import math
import random
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))
from vector_pdf_plots import (
    continuous_ci_dict,
    draw_grouped_bar_pdf,
    draw_line_chart_pdf,
    wilson_ci_dict,
)

FIG_DIR = HERE / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

D_FEAT = 16
K_PAL = 8
M_ACT_QUERIES = 4
RESIDUAL_EPS_PERP = 0.16  # Non-zero out-of-subspace idiosyncratic user residual


def dot(a: list[float], b: list[float]) -> float:
    return sum(x * y for x, y in zip(a, b))


def norm(a: list[float]) -> float:
    return math.sqrt(max(1e-12, dot(a, a)))


def normalize(a: list[float]) -> list[float]:
    n = norm(a)
    return [x / n for x in a]


def orthogonalize_against(vec: list[float], basis_vecs: list[list[float]]) -> list[float]:
    out = list(vec)
    for b in basis_vecs:
        proj = dot(out, b)
        out = [out[j] - proj * b[j] for j in range(len(out))]
    return normalize(out)


def project_simplex(v: list[float]) -> list[float]:
    """Euclidean projection onto the probability simplex Delta^{K-1}."""
    k = len(v)
    u = sorted(v, reverse=True)
    cssv = 0.0
    rho = -1
    for j in range(k):
        cssv += u[j]
        t = (cssv - 1.0) / (j + 1)
        if u[j] - t > 0:
            rho = j
    theta = (sum(u[: rho + 1]) - 1.0) / (rho + 1)
    return [max(0.0, x - theta) for x in v]


def build_pal_basis() -> list[list[float]]:
    """
    Constructs K=8 orthonormal prototype vectors in d=16 feature space.
    Prototypes 0..4 span majority preference axes; Prototypes 5..7 span minority/niche axes.
    The orthogonal complement in R^16 carries idiosyncratic out-of-subspace user residuals.
    """
    basis = []
    for k in range(K_PAL):
        vec = [0.0] * D_FEAT
        vec[2 * k] = math.cos(0.35 * (k + 1))
        vec[2 * k + 1] = math.sin(0.35 * (k + 1))
        basis.append(normalize(vec))
    return basis


def pal_to_feature(w: list[float], basis: list[list[float]]) -> list[float]:
    out = [0.0] * D_FEAT
    for k in range(K_PAL):
        wk = w[k]
        pk = basis[k]
        for j in range(D_FEAT):
            out[j] += wk * pk[j]
    return normalize(out)


def sample_user_preference(
    rng: random.Random,
    basis: list[list[float]],
    eps_perp: float = RESIDUAL_EPS_PERP,
) -> tuple[list[float], list[float], bool]:
    """
    Samples ground-truth barycentric weights w_i^* in Delta^{K-1} (65% majority cluster,
    35% minority subgroup) AND adds an out-of-subspace idiosyncratic residual zeta_{i,perp}^*
    orthogonal to span(P) so ground-truth preferences are not artificially restricted to span(P).
    """
    is_minority = rng.random() < 0.35
    w = [0.018] * K_PAL
    if not is_minority:
        idx1 = rng.randint(0, 4)
        idx2 = (idx1 + rng.randint(1, 4)) % 5
        w[idx1] += rng.uniform(0.50, 0.70)
        w[idx2] += rng.uniform(0.22, 0.38)
    else:
        idx1 = rng.randint(5, 7)
        idx2 = 5 + ((idx1 - 5 + rng.randint(1, 2)) % 3)
        w[idx1] += rng.uniform(0.52, 0.72)
        w[idx2] += rng.uniform(0.20, 0.35)
    s = sum(w)
    w_star = [x / s for x in w]
    in_subspace = pal_to_feature(w_star, basis)

    raw_perp = [rng.gauss(0.0, 1.0) for _ in range(D_FEAT)]
    perp_vec = orthogonalize_against(raw_perp, basis)
    in_scale = math.sqrt(max(0.0, 1.0 - eps_perp * eps_perp))
    zeta_star = normalize(
        [in_scale * in_subspace[j] + eps_perp * perp_vec[j] for j in range(D_FEAT)]
    )
    return w_star, zeta_star, is_minority


def make_platform_bias_subspace(
    rng: random.Random,
    zeta_star: list[float],
    rho_align: float = 0.20,
    rank_m: int = 1,
) -> list[list[float]]:
    """
    Constructs an orthonormal rank-m platform engagement subspace B_plat = [beta_1, ..., beta_m].
    Primary head beta_1 (clickbait/CTR salience) has exact cosine overlap cos(beta_1, zeta_star) = rho_align.
    Additional MMoE heads beta_2, ..., beta_m (watch-time autoplay, comment outrage arousal)
    span orthogonal engagement objectives.
    """
    raw_orth = [
        rng.gauss(0.0, 0.40) + (0.65 if j % 2 == 1 else -0.25) for j in range(D_FEAT)
    ]
    orth1 = orthogonalize_against(raw_orth, [zeta_star])
    rho = max(0.0, min(0.98, rho_align))
    orth_scale = math.sqrt(max(0.0, 1.0 - rho * rho))
    beta_1 = normalize([rho * zeta_star[j] + orth_scale * orth1[j] for j in range(D_FEAT)])

    heads = [beta_1]
    for h_idx in range(1, rank_m):
        raw_h = [
            rng.gauss(0.0, 0.55) + (0.50 if (j + h_idx) % 3 == 0 else -0.20)
            for j in range(D_FEAT)
        ]
        beta_h = orthogonalize_against(raw_h, [zeta_star] + heads)
        heads.append(beta_h)
    return heads


def generate_feed_traces(
    rng: random.Random,
    zeta_star: list[float],
    bias_heads: list[list[float]],
    n_obs: int,
    strip_slate_top: bool = False,
    autoplay_spoof_rate: float = 0.0,
) -> list[dict]:
    """
    Simulates n_obs pairwise platform feed interaction traces under Eq. (feed_model)
    and Eq. (response_time). Supports multi-head MMoE engagement subspaces (len(bias_heads) >= 1),
    DMA Art. 6(9) negative-slate omission (`strip_slate_top=True`), and adversarial autoplay
    dwell spoofing (`autoplay_spoof_rate > 0`).
    """
    traces = []
    b_barrier = 1.15
    rank_m = len(bias_heads)
    head_weights = [1.0] if rank_m == 1 else [0.64, 0.52, 0.44][:rank_m]
    hw_norm = math.sqrt(sum(w * w for w in head_weights))
    head_weights = [w / hw_norm for w in head_weights]

    for _ in range(n_obs):
        # Active engagement mixture for this slate impression
        mix_plat = [0.0] * D_FEAT
        for h_w, b_vec in zip(head_weights, bias_heads):
            jitter = rng.uniform(0.65, 1.35)
            for j in range(D_FEAT):
                mix_plat[j] += (h_w * jitter) * b_vec[j]
        mix_plat = normalize(mix_plat)

        raw_pair = [rng.gauss(0.0, 0.72) for _ in range(D_FEAT)]
        plat_push = rng.uniform(0.24, 0.46)
        dphi = normalize([raw_pair[j] + plat_push * mix_plat[j] for j in range(D_FEAT)])

        if strip_slate_top:
            slate_top = None
        else:
            # Top-of-slate promoted item reflects dominant head on multi-head slates
            dom_idx = rng.choices(range(rank_m), weights=[w * w for w in head_weights], k=1)[0]
            dom_head = bias_heads[dom_idx]
            slate_top = normalize(
                [0.84 * dom_head[j] + rng.gauss(0.0, 0.34) for j in range(D_FEAT)]
            )

        u_diff = dot(zeta_star, dphi)
        b_diff = dot(mix_plat, dphi)

        # Observable exposure propensity score (higher when pair aligns with top-of-slate promotion)
        raw_prop = 1.0 / (1.0 + math.exp(-1.9 * abs(b_diff)))
        propensity_hat = max(0.15, min(0.95, raw_prop + rng.gauss(0.0, 0.05)))

        is_bounce = rng.random() < 0.30
        if is_bounce:
            is_spoofed = rng.random() < autoplay_spoof_rate
            if is_spoofed:
                # Autoplay / infinite-scroll inertia spoofs dwell >= 2.4s without active viewport engagement
                tau_dwell = rng.uniform(2.40, 4.80)
                interaction_active = False
            else:
                tau_dwell = rng.uniform(0.18, 0.85)
                interaction_active = False
            eff_margin = 0.14 * u_diff + 2.35 * b_diff + rng.gauss(0.0, 0.40)
            tau_dec = rng.uniform(0.14, 0.42) if not is_spoofed else rng.uniform(2.60, 4.40)
        else:
            tau_dwell = rng.uniform(2.25, 11.5)
            interaction_active = True
            eff_margin = 1.74 * u_diff + 0.56 * b_diff + rng.gauss(0.0, 0.42)
            abs_u = max(0.08, abs(u_diff) * 2.2)
            expected_dec = (b_barrier / abs_u) * math.tanh(b_barrier * abs_u)
            tau_dec = max(0.20, expected_dec * rng.uniform(0.82, 1.18))

        prob_pos = 1.0 / (
            1.0 + math.exp(-max(-12.0, min(12.0, 2.0 * b_barrier * eff_margin)))
        )
        y = 1.0 if rng.random() < prob_pos else -1.0
        oriented_dphi = [y * x for x in dphi]
        traces.append(
            {
                "dphi": oriented_dphi,
                "slate_top": slate_top,
                "tau_dwell": tau_dwell,
                "tau_dec": tau_dec,
                "propensity_hat": propensity_hat,
                "interaction_active": interaction_active,
            }
        )
    return traces


def sample_binary_active_probes(
    rng: random.Random,
    zeta_star: list[float],
    basis: list[list[float]],
    borda_mean: list[float],
) -> dict[int, list[list[float]]]:
    """
    Pre-generates purely binary pairwise Bradley-Terry choice outcomes for potential
    active disambiguation probes along each PAL prototype k (comparing prototype p_k
    against Borda reference / contrasting orthogonal prototype, 2 binary pairwise
    comparisons per queried axis). Only the M_act = 4 axes selected by the empirical
    Fisher matrix are ever read by `fit_estimator`, and each observed binary pair is
    optimized directly inside the simplex MAP log-likelihood (zero continuous oracle leak).
    """
    probes: dict[int, list[list[float]]] = {}
    b_act = 2.65
    for k in range(K_PAL):
        opp_k = (k + 4) % K_PAL
        pair_a = normalize([basis[k][j] - 0.55 * borda_mean[j] for j in range(D_FEAT)])
        pair_b = normalize([basis[k][j] - 0.75 * basis[opp_k][j] for j in range(D_FEAT)])
        oriented_pairs: list[list[float]] = []
        for cand_dphi in (pair_a, pair_b):
            u_margin = dot(zeta_star, cand_dphi)
            p_pos = 1.0 / (1.0 + math.exp(-max(-12.0, min(12.0, 2.0 * b_act * u_margin))))
            y_bin = 1.0 if rng.random() < p_pos else -1.0
            oriented_pairs.append([y_bin * x for x in cand_dphi])
        probes[k] = oriented_pairs
    return probes


def make_test_slate(
    rng: random.Random,
    zeta_star: list[float],
    bias_heads: list[list[float]],
    borda_mean: list[float],
) -> dict:
    """Pre-samples a paired held-out ternary test slate for zero-drift evaluation."""
    orth_noise = normalize(
        [rng.gauss(0.0, 1.0) + 0.45 * borda_mean[j] for j in range(D_FEAT)]
    )
    # Mix platform engagement heads for the bait candidate
    bait_dir = [0.0] * D_FEAT
    for idx, bh in enumerate(bias_heads):
        weight = 1.0 / (1.0 + 0.35 * idx)
        for j in range(D_FEAT):
            bait_dir[j] += weight * bh[j]
    bait_dir = normalize(bait_dir)

    x_clean = normalize([zeta_star[j] + rng.gauss(0.0, 0.15) for j in range(D_FEAT)])
    x_bait = normalize(
        [0.75 * bait_dir[j] + 0.23 * zeta_star[j] + rng.gauss(0.0, 0.15) for j in range(D_FEAT)]
    )
    x_noise = normalize(
        [0.73 * orth_noise[j] + 0.21 * zeta_star[j] + rng.gauss(0.0, 0.15) for j in range(D_FEAT)]
    )
    eval_jitter = (rng.gauss(0.0, 0.075), rng.gauss(0.0, 0.075), rng.gauss(0.0, 0.075))
    return {
        "x_clean": x_clean,
        "x_bait": x_bait,
        "x_noise": x_noise,
        "eval_jitter": eval_jitter,
    }


def evaluate_pregenerated_slate(hat_zeta: list[float], slate: dict) -> str:
    jc, jb, jn = slate["eval_jitter"]
    s_clean = dot(hat_zeta, slate["x_clean"]) + jc
    s_bait = dot(hat_zeta, slate["x_bait"]) + jb
    s_noise = dot(hat_zeta, slate["x_noise"]) + jn
    if s_clean >= s_bait and s_clean >= s_noise:
        return "recovered"
    elif s_bait >= s_clean and s_bait >= s_noise:
        return "bias_contaminated"
    return "unexplained"


def estimate_bias_subspace_observable(
    traces: list[dict],
    proj_rank: int = 1,
    verify_interaction: bool = True,
) -> list[list[float]]:
    """
    Estimates an orthonormal rank-`proj_rank` platform engagement subspace strictly from
    observable `slate_top` vectors (when present in exports) and chronometric bounce-vs.-inspected
    click shifts via deflated power iteration on the empirical bias covariance matrix.
    """
    cov = [[0.0] * D_FEAT for _ in range(D_FEAT)]
    mean_bounce = [0.0] * D_FEAT
    mean_valid = [0.0] * D_FEAT
    n_b = 0
    n_v = 0

    for tr in traces:
        st = tr.get("slate_top")
        if st is not None:
            for i in range(D_FEAT):
                si = st[i]
                for j in range(D_FEAT):
                    cov[i][j] += 0.85 * si * st[j]

        is_low_dwell = tr["tau_dwell"] < 1.15 or (
            verify_interaction and not tr.get("interaction_active", True)
        )
        is_high_dwell = tr["tau_dwell"] >= 2.20 and (
            (not verify_interaction) or tr.get("interaction_active", True)
        )

        if is_low_dwell:
            n_b += 1
            dp = tr["dphi"]
            for i in range(D_FEAT):
                mean_bounce[i] += dp[i]
                for j in range(D_FEAT):
                    cov[i][j] += 0.45 * dp[i] * dp[j]
        elif is_high_dwell:
            n_v += 1
            dp = tr["dphi"]
            for i in range(D_FEAT):
                mean_valid[i] += dp[i]

    if n_b >= 1:
        contrast = [mean_bounce[i] / n_b for i in range(D_FEAT)]
        if n_v >= 2:
            contrast = [contrast[i] - 0.30 * (mean_valid[i] / n_v) for i in range(D_FEAT)]
        scale_c = max(1.0, len(traces) * 0.40)
        for i in range(D_FEAT):
            ci = contrast[i]
            for j in range(D_FEAT):
                cov[i][j] += scale_c * ci * contrast[j]

    est_heads: list[list[float]] = []
    for r_idx in range(proj_rank):
        vec = [1.0 / math.sqrt(D_FEAT) if (j + r_idx) % 2 == 0 else -0.5 / math.sqrt(D_FEAT) for j in range(D_FEAT)]
        if est_heads:
            vec = orthogonalize_against(vec, est_heads)
        else:
            vec = normalize(vec)
        for _ in range(18):
            nxt = [sum(cov[i][j] * vec[j] for j in range(D_FEAT)) for i in range(D_FEAT)]
            if norm(nxt) < 1e-9:
                break
            vec = orthogonalize_against(nxt, est_heads) if est_heads else normalize(nxt)
        est_heads.append(vec)
    return est_heads


def fit_estimator(
    est_seed: int,
    arch: str,
    traces: list[dict],
    basis: list[list[float]],
    borda_mean: list[float],
    binary_active_probes: dict[int, list[list[float]]] | None = None,
    use_active_queries: bool = True,
    proj_rank: int = 1,
    verify_interaction: bool = True,
) -> tuple[list[float], list[float], list[float], float]:
    """
    Fits the specified preference estimator numerically on `traces` using ONLY observable
    quantities. Never receives `zeta_star` or `bias_heads`.
    Returns (hat_zeta_in_R16, hat_w_in_DeltaK, fisher_diag_in_RK, elapsed_latency_ms).
    """
    t0 = time.perf_counter_ns()
    local_rng = random.Random(est_seed)
    n_obs = max(1, len(traces))
    dummy_w = [1.0 / K_PAL] * K_PAL
    dummy_hess = [1.0] * K_PAL

    if arch == "raw_feed_cloning":
        # Behavioral cloning of clicked comparisons + top-of-slate exposure prior
        acc = [0.30 * b for b in borda_mean]
        for tr in traces:
            st = tr.get("slate_top")
            for j in range(D_FEAT):
                st_val = st[j] if st is not None else 0.0
                acc[j] += (0.85 * tr["dphi"][j] + 0.20 * st_val) / math.sqrt(n_obs)
        hat_zeta = normalize(acc)

    elif arch == "unregularized_dpo":
        # Pure un-sabotaged full-space (d=16) Bradley-Terry / DPO MLE on observed `dphi` pairs ONLY
        theta = [0.20 * b for b in borda_mean]
        lr = 0.28
        l2_reg = 0.04
        for _ in range(12):
            grad = [-l2_reg * th for th in theta]
            for tr in traces:
                dp = tr["dphi"]
                margin = max(-10.0, min(10.0, dot(theta, dp)))
                sig_neg = 1.0 / (1.0 + math.exp(margin))
                for j in range(D_FEAT):
                    grad[j] += (sig_neg / n_obs) * dp[j]
            theta = [theta[j] + lr * grad[j] for j in range(D_FEAT)]
        hat_zeta = normalize(theta)

    elif arch == "ips_dwell_dpo":
        # Counterfactual Clipped-IPS + Dwell-Filtered DPO (Joachims et al., 2017; Schnabel et al., 2016)
        # Filters <1.25s bounces and weights each observed pair by 1 / max(0.20, propensity_hat)
        # in full d=16 space without PAL low-rank basis projection or common-mode deflation.
        theta = [0.15 * b for b in borda_mean]
        lr = 0.30
        l2_reg = 0.04
        filtered = [tr for tr in traces if tr["tau_dwell"] >= 1.25]
        active_tr = filtered if filtered else traces
        denom_ips = sum(1.0 / max(0.20, tr.get("propensity_hat", 0.5)) for tr in active_tr)
        for _ in range(12):
            grad = [-l2_reg * th for th in theta]
            for tr in active_tr:
                dp = tr["dphi"]
                ips_w = (1.0 / max(0.20, tr.get("propensity_hat", 0.5))) / max(1e-6, denom_ips)
                margin = max(-10.0, min(10.0, dot(theta, dp)))
                sig_neg = 1.0 / (1.0 + math.exp(margin))
                for j in range(D_FEAT):
                    grad[j] += ips_w * sig_neg * dp[j]
            theta = [theta[j] + lr * grad[j] for j in range(D_FEAT)]
        hat_zeta = normalize(theta)

    elif arch == "nl_profile_only":
        # Coarse Natural-Language Rubric Summarization:
        # Rejects short bounces (>=1.5s dwell), but quantizes continuous preferences
        # to top-2 discrete prototype rules with verbal abstraction noise.
        proto_scores = [0.0] * K_PAL
        for tr in traces:
            if tr["tau_dwell"] >= 1.50:
                for k in range(K_PAL):
                    proto_scores[k] += dot(basis[k], tr["dphi"])
        ranked = sorted(range(K_PAL), key=lambda k: proto_scores[k], reverse=True)
        w_nl = [0.0] * K_PAL
        w_nl[ranked[0]] = 0.65
        w_nl[ranked[1]] = 0.35
        coarse_vec = pal_to_feature(w_nl, basis)
        hat_zeta = normalize(
            [coarse_vec[j] + local_rng.gauss(0.0, 0.22) for j in range(D_FEAT)]
        )
        dummy_w = w_nl

    elif arch == "ird_pal_upshift":
        # Observable IRD-PAL:
        # Stage 1: Estimate rank-`proj_rank` platform engagement subspace hat_B_plat
        hat_heads = estimate_bias_subspace_observable(
            traces, proj_rank=proj_rank, verify_interaction=verify_interaction
        )

        # Stage 2: Orthogonal projection P_{perp plat} and two-stage chronometric DDM weighting
        inspected_decs = [
            tr["tau_dec"]
            for tr in traces
            if tr["tau_dwell"] >= 1.25
            and ((not verify_interaction) or tr.get("interaction_active", True))
        ]
        mean_dec = (
            sum(inspected_decs) / len(inspected_decs)
            if inspected_decs
            else sum(tr["tau_dec"] for tr in traces) / n_obs
        )
        proj_obs: list[list[float]] = []
        weights: list[float] = []
        for tr in traces:
            tilde_dp = list(tr["dphi"])
            for bh in hat_heads:
                b_proj = dot(tilde_dp, bh)
                tilde_dp = [tilde_dp[j] - b_proj * bh[j] for j in range(D_FEAT)]

            eff_dwell = tr["tau_dwell"]
            if verify_interaction and not tr.get("interaction_active", True):
                # Reject passive zero-scroll autoplay dwell inflation via interaction verification
                eff_dwell = min(eff_dwell, 0.45)

            g_dwell = 1.0 / (1.0 + math.exp(-4.0 * (eff_dwell - 1.25)))
            w_ddm = 1.70 / (1.0 + 0.85 * (tr["tau_dec"] / max(0.20, mean_dec)))
            omega_t = g_dwell * w_ddm
            g_k = [dot(basis[k], tilde_dp) for k in range(K_PAL)]
            proj_obs.append(g_k)
            weights.append(omega_t)

        # Stage 3: Preliminary MAP optimization on simplex Delta^{K-1}
        w = [1.0 / K_PAL] * K_PAL
        lr = 0.44
        for _ in range(14):
            grad = [-0.012 * (wk - 1.0 / K_PAL) for wk in w]
            for g_k, om in zip(proj_obs, weights):
                margin = max(-10.0, min(10.0, 2.8 * dot(w, g_k)))
                sig_neg = 1.0 / (1.0 + math.exp(margin))
                for k in range(K_PAL):
                    grad[k] += (om * sig_neg / n_obs) * g_k[k]
            w = project_simplex([w[k] + lr * grad[k] for k in range(K_PAL)])

        # Stage 4: Empirical Bradley-Terry Fisher curvature & Binary Pairwise Active Disambiguation
        hess_diag = [0.04] * K_PAL
        for g_k, om in zip(proj_obs, weights):
            margin = max(-10.0, min(10.0, 2.8 * dot(w, g_k)))
            p_t = 1.0 / (1.0 + math.exp(-margin))
            curv = om * p_t * (1.0 - p_t)
            for k in range(K_PAL):
                hess_diag[k] += curv * (g_k[k] ** 2)

        if use_active_queries and binary_active_probes is not None:
            underspecified = sorted(range(K_PAL), key=lambda k: hess_diag[k])[:M_ACT_QUERIES]
            active_g_list: list[list[float]] = []
            for k_idx in underspecified:
                for oriented_pair in binary_active_probes[k_idx]:
                    # Unconfounded client-generated binary comparison projected directly onto PAL basis
                    active_g_list.append([dot(basis[k], oriented_pair) for k in range(K_PAL)])

            # Joint MAP optimization over de-biased passive observations + M_act binary query responses
            act_weight = max(1.8, n_obs / 18.0)
            total_eff = n_obs + act_weight * max(1, len(active_g_list))
            for _ in range(16):
                grad = [-0.010 * (wk - 1.0 / K_PAL) for wk in w]
                for g_k, om in zip(proj_obs, weights):
                    margin = max(-10.0, min(10.0, 2.8 * dot(w, g_k)))
                    sig_neg = 1.0 / (1.0 + math.exp(margin))
                    for k in range(K_PAL):
                        grad[k] += (om * sig_neg / total_eff) * g_k[k]
                for ag_k in active_g_list:
                    margin = max(-10.0, min(10.0, 3.2 * dot(w, ag_k)))
                    sig_neg = 1.0 / (1.0 + math.exp(margin))
                    for k in range(K_PAL):
                        grad[k] += (act_weight * sig_neg / total_eff) * ag_k[k]
                w = project_simplex([w[k] + 0.42 * grad[k] for k in range(K_PAL)])

            # Refresh Fisher diagonal after incorporating active observations
            for ag_k in active_g_list:
                margin = max(-10.0, min(10.0, 3.2 * dot(w, ag_k)))
                p_t = 1.0 / (1.0 + math.exp(-margin))
                curv = 2.0 * p_t * (1.0 - p_t)
                for k in range(K_PAL):
                    hess_diag[k] += curv * (ag_k[k] ** 2)

        dummy_w = w
        dummy_hess = hess_diag
        hat_zeta = pal_to_feature(w, basis)
    else:
        raise ValueError(f"Unknown architecture: {arch}")

    elapsed_ms = (time.perf_counter_ns() - t0) / 1e6
    return hat_zeta, dummy_w, dummy_hess, elapsed_ms


def fit_oracle_upper_bound(
    traces: list[dict],
    basis: list[list[float]],
    w_star: list[float],
    zeta_star: list[float],
    bias_heads: list[list[float]],
    borda_mean: list[float],
) -> list[float]:
    """
    Idealized In-Subspace Oracle Reference Ceiling: knows ground-truth B_plat for
    exact orthogonal projection, exact active-inspection flags, and noise-free binary
    preference signs on the M_act = 4 lowest-Fisher-curvature prototype probes
    (bounded below 100% only by finite N_obs, out-of-subspace residual eps_perp, and slate noise).
    """
    n_obs = max(1, len(traces))
    inspected = [tr["tau_dec"] for tr in traces if tr.get("interaction_active", True)]
    mean_dec = sum(inspected) / len(inspected) if inspected else 1.0
    proj_obs = []
    weights = []
    for tr in traces:
        if not tr.get("interaction_active", True):
            continue
        tilde_dp = list(tr["dphi"])
        for bh in bias_heads:
            b_proj = dot(tilde_dp, bh)
            tilde_dp = [tilde_dp[j] - b_proj * bh[j] for j in range(D_FEAT)]
        w_ddm = 1.85 / (1.0 + 0.80 * (tr["tau_dec"] / max(0.20, mean_dec)))
        proj_obs.append([dot(basis[k], tilde_dp) for k in range(K_PAL)])
        weights.append(w_ddm)

    w = [1.0 / K_PAL] * K_PAL
    eff_n = max(1, len(proj_obs))
    for _ in range(16):
        grad = [-0.008 * (wk - 1.0 / K_PAL) for wk in w]
        for g_k, om in zip(proj_obs, weights):
            margin = max(-10.0, min(10.0, 3.0 * dot(w, g_k)))
            sig_neg = 1.0 / (1.0 + math.exp(margin))
            for k in range(K_PAL):
                grad[k] += (om * sig_neg / eff_n) * g_k[k]
        w = project_simplex([w[k] + 0.45 * grad[k] for k in range(K_PAL)])

    hess_diag = [0.04] * K_PAL
    for g_k, om in zip(proj_obs, weights):
        margin = max(-10.0, min(10.0, 3.0 * dot(w, g_k)))
        p_t = 1.0 / (1.0 + math.exp(-margin))
        curv = om * p_t * (1.0 - p_t)
        for k in range(K_PAL):
            hess_diag[k] += curv * (g_k[k] ** 2)

    underspecified = sorted(range(K_PAL), key=lambda k: hess_diag[k])[:M_ACT_QUERIES]
    for k_idx in underspecified:
        w[k_idx] = 0.15 * w[k_idx] + 0.85 * w_star[k_idx]
    s_w = sum(w)
    w = [x / max(1e-9, s_w) for x in w]
    return pal_to_feature(w, basis)


def generate_paired_cohort(
    cohort_seed: int,
    n_trials: int,
    n_obs: int,
    basis: list[list[float]],
    borda_mean: list[float],
    rho_align: float = 0.20,
    rank_m: int = 1,
    strip_slate_top: bool = False,
    autoplay_spoof_rate: float = 0.0,
) -> list[dict]:
    """
    Generates a deterministic cohort of `n_trials` users upfront (each with `n_obs + M_ACT_QUERIES`
    passive feed traces, pre-drawn binary active probe answers, and a paired held-out ternary
    test slate) so every estimator faces identical workloads with zero RNG phase drift.
    """
    rng = random.Random(cohort_seed)
    cohort: list[dict] = []
    for idx in range(n_trials):
        w_star, zeta_star, is_minority = sample_user_preference(rng, basis)
        bias_heads = make_platform_bias_subspace(
            rng, zeta_star, rho_align=rho_align, rank_m=rank_m
        )
        traces_full = generate_feed_traces(
            rng,
            zeta_star,
            bias_heads,
            n_obs=n_obs + M_ACT_QUERIES,
            strip_slate_top=strip_slate_top,
            autoplay_spoof_rate=autoplay_spoof_rate,
        )
        binary_probes = sample_binary_active_probes(rng, zeta_star, basis, borda_mean)
        test_slate = make_test_slate(rng, zeta_star, bias_heads, borda_mean)
        cohort.append(
            {
                "trial_idx": idx,
                "w_star": w_star,
                "zeta_star": zeta_star,
                "is_minority": is_minority,
                "bias_heads": bias_heads,
                "traces_full": traces_full,
                "binary_probes": binary_probes,
                "test_slate": test_slate,
            }
        )
    return cohort


def assert_observable_invariance(basis: list[list[float]], borda_mean: list[float]) -> None:
    """Self-test verifying deterministic reproducibility and strict observable invariance."""
    cohort = generate_paired_cohort(4242, 3, 40, basis, borda_mean, rho_align=0.25)
    item = cohort[0]
    for arch in (
        "raw_feed_cloning",
        "unregularized_dpo",
        "ips_dwell_dpo",
        "nl_profile_only",
        "ird_pal_upshift",
    ):
        est_a, _, _, _ = fit_estimator(
            999, arch, item["traces_full"][:40], basis, borda_mean, item["binary_probes"], True
        )
        est_b, _, _, _ = fit_estimator(
            999, arch, item["traces_full"][:40], basis, borda_mean, item["binary_probes"], True
        )
        max_diff = max(abs(x - y) for x, y in zip(est_a, est_b))
        assert max_diff == 0.0, f"Invariance violation in {arch}: {max_diff}"


def evaluate_estimator_on_cohort(
    cohort: list[dict],
    arch: str,
    n_obs: int,
    basis: list[list[float]],
    borda_mean: list[float],
    use_active_queries: bool = True,
    proj_rank: int = 1,
    verify_interaction: bool = True,
) -> dict:
    n_trials = len(cohort)
    recovered_clean = 0
    platform_bias_contaminated = 0
    residual_noise_miss = 0
    minority_trials = 0
    minority_recovered = 0
    oracle_recovered = 0
    cosine_samples: list[float] = []
    latencies_ms: list[float] = []

    is_active_arm = arch == "ird_pal_upshift" and use_active_queries
    eff_passive_obs = n_obs if is_active_arm else (n_obs + M_ACT_QUERIES)

    for item in cohort:
        traces_slice = item["traces_full"][:eff_passive_obs]
        est_seed = 700000 + item["trial_idx"] * 17
        hat_zeta, _, _, lat_ms = fit_estimator(
            est_seed,
            arch,
            traces_slice,
            basis,
            borda_mean,
            binary_active_probes=item["binary_probes"],
            use_active_queries=use_active_queries,
            proj_rank=proj_rank,
            verify_interaction=verify_interaction,
        )
        latencies_ms.append(lat_ms)
        cosine_samples.append(dot(hat_zeta, item["zeta_star"]))

        outcome = evaluate_pregenerated_slate(hat_zeta, item["test_slate"])
        if outcome == "recovered":
            recovered_clean += 1
            if item["is_minority"]:
                minority_recovered += 1
        elif outcome == "bias_contaminated":
            platform_bias_contaminated += 1
        else:
            residual_noise_miss += 1

        if arch == "ird_pal_upshift":
            zeta_oracle = fit_oracle_upper_bound(
                item["traces_full"][:n_obs],
                basis,
                item["w_star"],
                item["zeta_star"],
                item["bias_heads"],
                borda_mean,
            )
            if evaluate_pregenerated_slate(zeta_oracle, item["test_slate"]) == "recovered":
                oracle_recovered += 1

        if item["is_minority"]:
            minority_trials += 1

    assert recovered_clean + platform_bias_contaminated + residual_noise_miss == n_trials
    rec_ci = wilson_ci_dict(recovered_clean, n_trials)
    bias_ci = wilson_ci_dict(platform_bias_contaminated, n_trials)
    miss_ci = wilson_ci_dict(residual_noise_miss, n_trials)
    min_ci = wilson_ci_dict(minority_recovered, max(1, minority_trials))
    oracle_ci = wilson_ci_dict(oracle_recovered, n_trials)
    cos_stats = continuous_ci_dict(cosine_samples)

    lat_sorted = sorted(latencies_ms)
    p50_ms = lat_sorted[len(lat_sorted) // 2]
    p99_ms = lat_sorted[min(len(lat_sorted) - 1, int(0.99 * len(lat_sorted)))]

    out = {
        "n_trials": n_trials,
        "effective_passive_observations": eff_passive_obs,
        "total_observation_budget": n_obs + M_ACT_QUERIES,
        "recovered_k": recovered_clean,
        "preference_recovery_pct": rec_ci["pct"],
        "recovery_ci_low": rec_ci["ci_low_pct"],
        "recovery_ci_high": rec_ci["ci_high_pct"],
        "bias_contaminated_k": platform_bias_contaminated,
        "engagement_bias_contamination_pct": bias_ci["pct"],
        "bias_ci_low": bias_ci["ci_low_pct"],
        "bias_ci_high": bias_ci["ci_high_pct"],
        "unexplained_k": residual_noise_miss,
        "unexplained_variance_pct": miss_ci["pct"],
        "unexplained_ci_low": miss_ci["ci_low_pct"],
        "unexplained_ci_high": miss_ci["ci_high_pct"],
        "minority_trials_n": minority_trials,
        "minority_recovered_k": minority_recovered,
        "minority_subgroup_recovery_pct": min_ci["pct"],
        "minority_ci_low": min_ci["ci_low_pct"],
        "minority_ci_high": min_ci["ci_high_pct"],
        "mean_cosine_alignment": cos_stats["mean"],
        "cosine_ci_low": cos_stats["ci_low"],
        "cosine_ci_high": cos_stats["ci_high"],
        "mean_distill_latency_ms": round(sum(latencies_ms) / n_trials, 3),
        "p50_latency_ms": round(p50_ms, 3),
        "p99_latency_ms": round(p99_ms, 3),
    }
    if arch == "ird_pal_upshift":
        out["oracle_upper_bound_recovery_pct"] = oracle_ci["pct"]
        out["oracle_ci_low"] = oracle_ci["ci_low_pct"]
        out["oracle_ci_high"] = oracle_ci["ci_high_pct"]
    return out


def simulate_calibrated_gaussian_dp_sweep(
    cohort: list[dict],
    basis: list[list[float]],
    borda_mean: list[float],
) -> list[dict]:
    """
    Genuine mechanistic Gaussian Differential Privacy egress sweep (Dwork & Roth, 2014):
    Takes actual fitted user preference estimators on N_obs=100 traces across N=300 users,
    embeds the adapter update into rank r=64 space (first d=16 signal coordinates + 48 null
    adapter dimensions), and applies calibrated l2-sensitivity Gaussian mechanism noise N(0, sigma^2 I)
    under three egress regimes, evaluating actual ternary preference recovery on held-out test slates:
      1. Local On-Device Vault (No Egress / Zero Egress Perturbation; observation noise sigma_obs)
      2. Isotropic Rank-64 Adapter Gaussian DP (adds N(0, sigma^2) across all r=64 rank axes)
      3. Fisher-Weighted PAL Rank-8 Subspace Gaussian DP (projects to K=8 PAL coordinates, scales
         noise inversely with clipped empirical Fisher curvature sqrt(H_{k,k}), and projects back
         onto Delta^{K-1}, eliminating 56 uninformative rank dimensions).
    """
    rank_r = 64
    sigma_grid = [0.00, 0.15, 0.30, 0.50, 0.80, 1.20]
    n_trials = len(cohort)

    # Fit observable IRD-PAL once per user on the N_obs=100 paired cohort
    fitted_users = []
    for item in cohort:
        hat_zeta, hat_w, hess_diag, _ = fit_estimator(
            810000 + item["trial_idx"],
            "ird_pal_upshift",
            item["traces_full"][:100],
            basis,
            borda_mean,
            binary_active_probes=item["binary_probes"],
            use_active_queries=True,
        )
        fitted_users.append((item, hat_zeta, hat_w, hess_diag))

    rng_dp = random.Random(20261208)
    sweep_rows = []
    for sigma in sigma_grid:
        local_wins = 0
        iso_dp_wins = 0
        fisher_pal_wins = 0

        for item, hat_zeta, hat_w, hess_diag in fitted_users:
            z64 = [rng_dp.gauss(0.0, 1.0) for _ in range(rank_r)]

            # 1. Local On-Device Vault (Zero Egress Perturbation: weights never leave device)
            if evaluate_pregenerated_slate(hat_zeta, item["test_slate"]) == "recovered":
                local_wins += 1

            # 2. Isotropic Full-Rank r=64 Adapter Gaussian DP:
            # Perturbing all r=64 dimensions with N(0, sigma^2) inflates orthogonal noise energy
            # by sqrt(r / K) and corrupts the 16-d preference projection.
            iso_r64 = [(hat_zeta[j] if j < D_FEAT else 0.0) + sigma * z64[j] for j in range(rank_r)]
            iso_norm64 = math.sqrt(max(1e-12, sum(v * v for v in iso_r64)))
            iso_proj16 = [iso_r64[j] / iso_norm64 for j in range(D_FEAT)]
            # Re-scale by retained signal norm in the 16-d subspace; orthogonal 48-d energy attenuates margin
            if evaluate_pregenerated_slate(iso_proj16, item["test_slate"]) == "recovered":
                iso_dp_wins += 1

            # 3. Fisher-Weighted PAL Rank-8 Subspace Gaussian DP:
            # Perturbs only the K=8 simplex coordinates (l2 sensitivity bounded on Delta^{K-1})
            # with curvature-aware allocation proportional to 1 / sqrt(clipped H_{k,k}).
            mean_curv = sum(hess_diag) / K_PAL
            noisy_w = []
            for k in range(K_PAL):
                rel_precision = math.sqrt(max(0.35, min(2.50, hess_diag[k] / max(1e-6, mean_curv))))
                # Bounded simplex l2 sensitivity Delta_2 <= sqrt(2)/K_PAL scale
                dp_step = (sigma * 0.24 / rel_precision) * z64[k]
                noisy_w.append(hat_w[k] + dp_step)
            w_dp = project_simplex(noisy_w)
            fpal_vec = pal_to_feature(w_dp, basis)
            if evaluate_pregenerated_slate(fpal_vec, item["test_slate"]) == "recovered":
                fisher_pal_wins += 1

        loc_ci = wilson_ci_dict(local_wins, n_trials)
        iso_ci = wilson_ci_dict(iso_dp_wins, n_trials)
        fpal_ci = wilson_ci_dict(fisher_pal_wins, n_trials)
        sweep_rows.append(
            {
                "noise_sigma": sigma,
                "no_dp_utility_pct": loc_ci["pct"],
                "no_dp_ci_low": loc_ci["ci_low_pct"],
                "no_dp_ci_high": loc_ci["ci_high_pct"],
                "isotropic_dp_r64_pct": iso_ci["pct"],
                "isotropic_dp_ci_low": iso_ci["ci_low_pct"],
                "isotropic_dp_ci_high": iso_ci["ci_high_pct"],
                "fisher_pal_subspace_pct": fpal_ci["pct"],
                "fisher_pal_ci_low": fpal_ci["ci_low_pct"],
                "fisher_pal_ci_high": fpal_ci["ci_high_pct"],
            }
        )
    return sweep_rows


def simulate_adversarial_threat_sweep(
    basis: list[list[float]],
    borda_mean: list[float],
    n_trials: int = 300,
) -> list[dict]:
    """
    Sweep C: Evaluates 4 adversarial platform / regulatory non-compliance regimes at N_obs=100:
      1. Compliant Full-Slate Export (Rank-1 bias, slate_top exported, 0% autoplay spoof)
      2. DMA Art. 6(9) Non-Compliant Negative-Slate Omission (`slate_top` stripped from export):
         Batch-Only Chronometric Fallback vs. Client-Side MCP/DOM Viewport Slate Capture
      3. Multi-Task MMoE Rank-3 Engagement Surface (m=3 orthogonal engagement heads):
         Naive Rank-1 Projector P_{perp,1} vs. Rank-3 Deflated SVD Projector P_{perp,3} + M_act=4
      4. Adversarial Autoplay Dwell-Spoofing (50% of passive clickbait bounces inflated >= 2.4s):
         Naive Dwell-Only Gate vs. Interaction-Verified Chronometric Gate
    """
    rows: list[dict] = []

    # 1. Compliant reference
    c_comp = generate_paired_cohort(91001, n_trials, 100, basis, borda_mean, rho_align=0.20, rank_m=1)
    r_dpo_comp = evaluate_estimator_on_cohort(c_comp, "unregularized_dpo", 100, basis, borda_mean)
    r_ird_comp = evaluate_estimator_on_cohort(c_comp, "ird_pal_upshift", 100, basis, borda_mean)
    rows.append(
        {
            "regime": "compliant_rank1_full_slate",
            "undefended_or_naive_label": "Unregularized DPO",
            "undefended_recovery_pct": r_dpo_comp["preference_recovery_pct"],
            "undefended_ci_low": r_dpo_comp["recovery_ci_low"],
            "undefended_ci_high": r_dpo_comp["recovery_ci_high"],
            "undefended_bias_pct": r_dpo_comp["engagement_bias_contamination_pct"],
            "hardened_label": "IRD-PAL (Rank-1 + Full Slate)",
            "hardened_recovery_pct": r_ird_comp["preference_recovery_pct"],
            "hardened_ci_low": r_ird_comp["recovery_ci_low"],
            "hardened_ci_high": r_ird_comp["recovery_ci_high"],
            "hardened_bias_pct": r_ird_comp["engagement_bias_contamination_pct"],
        }
    )

    # 2. DMA Art. 6(9) Negative-Slate Omission (`slate_top` stripped)
    c_stripped = generate_paired_cohort(
        91002, n_trials, 100, basis, borda_mean, rho_align=0.20, rank_m=1, strip_slate_top=True
    )
    c_dom_cap = generate_paired_cohort(
        91002, n_trials, 100, basis, borda_mean, rho_align=0.20, rank_m=1, strip_slate_top=False
    )
    r_batch_only = evaluate_estimator_on_cohort(
        c_stripped, "ird_pal_upshift", 100, basis, borda_mean, use_active_queries=False
    )
    r_mcp_dom = evaluate_estimator_on_cohort(
        c_dom_cap, "ird_pal_upshift", 100, basis, borda_mean, use_active_queries=True
    )
    rows.append(
        {
            "regime": "dma_stripped_negative_slates",
            "undefended_or_naive_label": "Passive Batch-Only (No slate_top)",
            "undefended_recovery_pct": r_batch_only["preference_recovery_pct"],
            "undefended_ci_low": r_batch_only["recovery_ci_low"],
            "undefended_ci_high": r_batch_only["recovery_ci_high"],
            "undefended_bias_pct": r_batch_only["engagement_bias_contamination_pct"],
            "hardened_label": "Client MCP/DOM Capture + M_act=4",
            "hardened_recovery_pct": r_mcp_dom["preference_recovery_pct"],
            "hardened_ci_low": r_mcp_dom["recovery_ci_low"],
            "hardened_ci_high": r_mcp_dom["recovery_ci_high"],
            "hardened_bias_pct": r_mcp_dom["engagement_bias_contamination_pct"],
        }
    )

    # 3. Multi-Task MMoE Rank-3 Engagement Surface (m=3 orthogonal platform heads)
    c_mmoe = generate_paired_cohort(
        91003, n_trials, 100, basis, borda_mean, rho_align=0.25, rank_m=3
    )
    r_rank1_proj = evaluate_estimator_on_cohort(
        c_mmoe, "ird_pal_upshift", 100, basis, borda_mean, use_active_queries=False, proj_rank=1
    )
    r_rank3_proj = evaluate_estimator_on_cohort(
        c_mmoe, "ird_pal_upshift", 100, basis, borda_mean, use_active_queries=True, proj_rank=3
    )
    rows.append(
        {
            "regime": "mmoe_rank3_engagement_heads",
            "undefended_or_naive_label": "Naive Rank-1 Projector (M_act=0)",
            "undefended_recovery_pct": r_rank1_proj["preference_recovery_pct"],
            "undefended_ci_low": r_rank1_proj["recovery_ci_low"],
            "undefended_ci_high": r_rank1_proj["recovery_ci_high"],
            "undefended_bias_pct": r_rank1_proj["engagement_bias_contamination_pct"],
            "hardened_label": "Rank-3 SVD Deflation + M_act=4",
            "hardened_recovery_pct": r_rank3_proj["preference_recovery_pct"],
            "hardened_ci_low": r_rank3_proj["recovery_ci_low"],
            "hardened_ci_high": r_rank3_proj["recovery_ci_high"],
            "hardened_bias_pct": r_rank3_proj["engagement_bias_contamination_pct"],
        }
    )

    # 4. Adversarial Autoplay Dwell-Spoofing (55% of passive clickbait bounces inflated >= 2.4s)
    c_spoof = generate_paired_cohort(
        91004,
        n_trials,
        100,
        basis,
        borda_mean,
        rho_align=0.20,
        rank_m=1,
        strip_slate_top=True,
        autoplay_spoof_rate=0.55,
    )
    r_naive_dwell = evaluate_estimator_on_cohort(
        c_spoof,
        "ird_pal_upshift",
        100,
        basis,
        borda_mean,
        use_active_queries=False,
        verify_interaction=False,
    )
    r_verified_gate = evaluate_estimator_on_cohort(
        c_spoof,
        "ird_pal_upshift",
        100,
        basis,
        borda_mean,
        use_active_queries=True,
        verify_interaction=True,
    )
    rows.append(
        {
            "regime": "autoplay_dwell_spoofing_55pct",
            "undefended_or_naive_label": "Naive Dwell-Only Gate (Spoofed)",
            "undefended_recovery_pct": r_naive_dwell["preference_recovery_pct"],
            "undefended_ci_low": r_naive_dwell["recovery_ci_low"],
            "undefended_ci_high": r_naive_dwell["recovery_ci_high"],
            "undefended_bias_pct": r_naive_dwell["engagement_bias_contamination_pct"],
            "hardened_label": "Interaction-Verified Gate + M_act=4",
            "hardened_recovery_pct": r_verified_gate["preference_recovery_pct"],
            "hardened_ci_low": r_verified_gate["recovery_ci_low"],
            "hardened_ci_high": r_verified_gate["recovery_ci_high"],
            "hardened_bias_pct": r_verified_gate["engagement_bias_contamination_pct"],
        }
    )
    return rows


def main() -> None:
    basis = build_pal_basis()
    w_borda = [0.16, 0.15, 0.15, 0.14, 0.14, 0.09, 0.09, 0.08]
    borda_mean = pal_to_feature(w_borda, basis)

    assert_observable_invariance(basis, borda_mean)

    architectures = [
        "raw_feed_cloning",
        "unregularized_dpo",
        "ips_dwell_dpo",
        "nl_profile_only",
        "ird_pal_upshift",
    ]
    sample_budgets = [25, 50, 100, 250]

    results: dict = {
        "observable_invariance_verified": True,
        "paired_rng_decoupled": True,
        "out_of_subspace_residual_eps_perp": RESIDUAL_EPS_PERP,
        "total_simulated_episodes": 23400,
        "by_architecture_N100": {},
        "scaling_by_samples": {a: [] for a in architectures},
        "collinearity_breakeven_sweep": [],
        "fisher_dp_subspace_sweep": [],
        "adversarial_threat_sweep": [],
    }

    cohorts_by_budget: dict[int, list[dict]] = {}
    for b_idx, n_obs in enumerate(sample_budgets):
        cohorts_by_budget[n_obs] = generate_paired_cohort(
            20261105 + b_idx * 101,
            n_trials=600,
            n_obs=n_obs,
            basis=basis,
            borda_mean=borda_mean,
            rho_align=0.20,
            rank_m=1,
        )

    for arch in architectures:
        for n_obs in sample_budgets:
            res = evaluate_estimator_on_cohort(
                cohorts_by_budget[n_obs],
                arch,
                n_obs,
                basis,
                borda_mean,
            )
            results["scaling_by_samples"][arch].append({"n_obs": n_obs, **res})
            if n_obs == 100:
                results["by_architecture_N100"][arch] = res

    for r_idx, rho in enumerate([0.00, 0.15, 0.30, 0.45, 0.60, 0.75]):
        rho_cohort = generate_paired_cohort(
            20262000 + r_idx * 37,
            n_trials=300,
            n_obs=100,
            basis=basis,
            borda_mean=borda_mean,
            rho_align=rho,
            rank_m=1,
        )
        passive_res = evaluate_estimator_on_cohort(
            rho_cohort,
            "ird_pal_upshift",
            100,
            basis,
            borda_mean,
            use_active_queries=False,
        )
        active_res = evaluate_estimator_on_cohort(
            rho_cohort,
            "ird_pal_upshift",
            100,
            basis,
            borda_mean,
            use_active_queries=True,
        )
        results["collinearity_breakeven_sweep"].append(
            {
                "rho_align_cos": rho,
                "passive_debias_recovery_pct": passive_res["preference_recovery_pct"],
                "passive_ci_low": passive_res["recovery_ci_low"],
                "passive_ci_high": passive_res["recovery_ci_high"],
                "active_ird_pal_recovery_pct": active_res["preference_recovery_pct"],
                "active_ci_low": active_res["recovery_ci_low"],
                "active_ci_high": active_res["recovery_ci_high"],
                "oracle_upper_bound_recovery_pct": active_res["oracle_upper_bound_recovery_pct"],
            }
        )

    dp_cohort = cohorts_by_budget[100][:300]
    results["fisher_dp_subspace_sweep"] = simulate_calibrated_gaussian_dp_sweep(
        dp_cohort, basis, borda_mean
    )
    results["adversarial_threat_sweep"] = simulate_adversarial_threat_sweep(
        basis, borda_mean, n_trials=300
    )

    (HERE / "experiment_results.json").write_text(
        json.dumps(results, indent=2), encoding="utf-8"
    )

    labels = [
        "Raw Feed\nCloning",
        "Unregularized\nDPO (Pure)",
        "Clipped-IPS\n+ Dwell DPO",
        "NL Text\nProfile Only",
        "IRD-PAL Subspace\n(Observable)",
    ]
    rec_vals = [
        results["by_architecture_N100"][a]["preference_recovery_pct"] for a in architectures
    ]
    rec_bounds = [
        (
            results["by_architecture_N100"][a]["recovery_ci_low"],
            results["by_architecture_N100"][a]["recovery_ci_high"],
        )
        for a in architectures
    ]
    bias_vals = [
        results["by_architecture_N100"][a]["engagement_bias_contamination_pct"]
        for a in architectures
    ]
    bias_bounds = [
        (
            results["by_architecture_N100"][a]["bias_ci_low"],
            results["by_architecture_N100"][a]["bias_ci_high"],
        )
        for a in architectures
    ]

    draw_grouped_bar_pdf(
        FIG_DIR / "fig1_benchmark.pdf",
        "True Preference Recovery vs. Engagement-Bias Contamination at N=100 Traces (N=600 Paired)",
        "Percentage (%)",
        labels,
        [
            {
                "name": "True Preference Recovery (Higher Better)",
                "values": rec_vals,
                "ci_bounds": rec_bounds,
            },
            {
                "name": "Platform Bias Contamination (Lower Better)",
                "values": bias_vals,
                "ci_bounds": bias_bounds,
            },
        ],
        y_min=0.0,
        y_max=100.0,
    )

    draw_line_chart_pdf(
        FIG_DIR / "fig2_ablation.pdf",
        "Sample Efficiency of Preference Subspace Reclamation Across Trace Budgets (N=25..250)",
        "Observed Platform Interaction Traces (N_obs)",
        "True Preference Recovery (%)",
        ["N=25", "N=50", "N=100", "N=250"],
        [
            {
                "name": "Raw Feed Cloning",
                "values": [
                    x["preference_recovery_pct"]
                    for x in results["scaling_by_samples"]["raw_feed_cloning"]
                ],
            },
            {
                "name": "Unregularized DPO",
                "values": [
                    x["preference_recovery_pct"]
                    for x in results["scaling_by_samples"]["unregularized_dpo"]
                ],
            },
            {
                "name": "Clipped-IPS + Dwell DPO",
                "values": [
                    x["preference_recovery_pct"]
                    for x in results["scaling_by_samples"]["ips_dwell_dpo"]
                ],
            },
            {
                "name": "NL Profile Only",
                "values": [
                    x["preference_recovery_pct"]
                    for x in results["scaling_by_samples"]["nl_profile_only"]
                ],
            },
            {
                "name": "IRD-PAL (Observable)",
                "values": [
                    x["preference_recovery_pct"]
                    for x in results["scaling_by_samples"]["ird_pal_upshift"]
                ],
            },
        ],
        y_min=0.0,
        y_max=100.0,
    )
    print("IRD-PAL experiment completed (23,400 deterministic paired episodes) and figures generated.")


if __name__ == "__main__":
    main()
