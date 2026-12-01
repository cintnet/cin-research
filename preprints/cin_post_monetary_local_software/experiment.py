#!/usr/bin/env python3
"""Reproducible paired-world simulation for CIN Malleable Software & Clearing (v3.0).

Evaluates two coupled architectural mechanisms from:
  "Local Malleable Software, Non-Executable Data Layers, and Network-Measured Trust"

Suite 1 (Refractive Software Mediation vs. Self-Ground Malleable Lenses):
  Across W = 500 paired worlds (N = 48 heterogeneous participants, D = 24
  environmental and relational attributes, M = 60 candidate opportunities/peers),
  compares four mediation architectures on:
    - Functional Authority Retention (top-choice utility vs. unmediated human ground truth)
    - Dyadic Relational Fidelity (joint surplus preserved when pairs i != j coordinate)
    - Correlated Blind-Spot Rate (fraction of worlds where >25% of users miss a critical local hazard)

Suite 2 (Demand Coordination & Multilateral Clearing Under Liquidity Contraction):
  Across W = 500 paired regional production graphs (N = 40 producers/households,
  integer accounting in cents/clearing-units, strict zero-sum & cash conservation),
  compares real physical demand cleared when cash liquidity contracts while physical
  capacity envelopes and real demand remain intact:
    - Fiat Cash-in-Advance (strict integer cash conservation)
    - Bilateral Trade Credit (pairwise integer limits)
    - CIN Multilateral Cycle Netting + Bounded Zero-Interest Mutual Credit (sum b_i == 0)
"""

from __future__ import annotations

import json
import math
from collections import deque
from pathlib import Path
from typing import Dict, List, Tuple

import numpy as np


def _mean_ci95(values: List[float]) -> Tuple[float, float]:
    arr = np.asarray(values, dtype=np.float64)
    mean = float(np.mean(arr))
    se = float(np.std(arr, ddof=1) / math.sqrt(len(arr)))
    return mean, 1.96 * se


def run_suite_1_refractive_mediation(num_worlds: int = 500, base_seed: int = 20261201) -> Dict[str, object]:
    """Compare vendor refractive lenses, FOSS forks, isolated local apps, and CIN two-plane lenses."""
    n_users = 48
    dim = 24
    k_view = 6          # cognitive/UI attention budget (visible projected dimensions)
    n_options = 40
    n_dyads = 36

    regimes = [
        "vendor_saas_lens",       # Shared rank-k lens biased toward operator engagement + coupled lock-in
        "foss_upstream_lens",     # Shared rank-k community lens (no ad bias, but scarce human synthesis -> 90% keep upstream)
        "isolated_custom_apps",   # Custom local lenses, but executable-workflow incompatibility breaks 65% of dyads
        "cin_two_plane_malleable" # Non-executable shared data D + 1:1 fiduciary local lens synthesis S_i != S_j
    ]
    metrics: Dict[str, Dict[str, List[float]]] = {
        r: {"authority_retention": [], "dyadic_fidelity": [], "local_context_coverage": []}
        for r in regimes
    }

    for w in range(num_worlds):
        rng = np.random.default_rng(base_seed + w)

        # Pre-generate all world state before any regime evaluation (zero RNG drift).
        raw_weights = rng.dirichlet(alpha=np.full(dim, 0.35), size=n_users)  # sparse personal priorities w_i
        vendor_metric = rng.dirichlet(alpha=np.full(dim, 0.30))              # operator engagement/billing objective
        options = rng.normal(loc=0.0, scale=1.0, size=(n_users, n_options, dim))

        # Critical local safety/contextual dimension per user + shock indicator
        hazard_dims = np.argmax(raw_weights, axis=1)
        synth_noise = rng.normal(loc=0.0, scale=0.055, size=(n_users, dim))
        foss_can_program = rng.random(size=n_users) < 0.08  # 8% of users can manually fork & maintain C++/TS code

        dyad_pairs = [(int(rng.integers(0, n_users)), int(rng.integers(0, n_users - 1))) for _ in range(n_dyads)]
        dyad_pairs = [(i, j if j < i else j + 1) for i, j in dyad_pairs]
        shared_tasks = rng.normal(loc=0.0, scale=1.0, size=(n_dyads, 18, dim))
        isolated_compat_draw = rng.random(size=n_dyads)

        # Ground-truth unmediated human optimum per user and per dyad
        true_scores = np.einsum("id,iod->io", raw_weights, options)
        best_true = np.max(true_scores, axis=1)
        min_true = np.min(true_scores, axis=1)
        span_true = np.maximum(best_true - min_true, 1e-9)

        # Shared upstream weight (population mean) for FOSS default
        pop_mean_weight = np.mean(raw_weights, axis=0)
        vendor_blend = 0.65 * vendor_metric + 0.35 * pop_mean_weight

        for regime in regimes:
            chosen_utility_norm: List[float] = []
            missed_hazard_count = 0

            # Build each user's effective lens projection mask & scoring weights
            user_lens_weights = np.zeros((n_users, dim), dtype=np.float64)
            visible_masks = np.zeros((n_users, dim), dtype=bool)

            for i in range(n_users):
                if regime == "vendor_saas_lens":
                    top_idx = np.argsort(vendor_blend)[-k_view:]
                    visible_masks[i, top_idx] = True
                    w_eff = np.where(visible_masks[i], 0.55 * vendor_blend + 0.45 * raw_weights[i], 0.0)
                elif regime == "foss_upstream_lens":
                    if foss_can_program[i]:
                        est = np.clip(raw_weights[i] + 0.5 * synth_noise[i], 0.0, None)
                        top_idx = np.argsort(est)[-k_view:]
                        visible_masks[i, top_idx] = True
                        w_eff = np.where(visible_masks[i], raw_weights[i], 0.0)
                    else:
                        top_idx = np.argsort(pop_mean_weight)[-k_view:]
                        visible_masks[i, top_idx] = True
                        w_eff = np.where(visible_masks[i], 0.50 * pop_mean_weight + 0.50 * raw_weights[i], 0.0)
                else:
                    # Both isolated_custom_apps and cin_two_plane_malleable synthesize local 1:1 lenses
                    est = np.clip(raw_weights[i] + synth_noise[i], 0.0, None)
                    top_idx = np.argsort(est)[-k_view:]
                    visible_masks[i, top_idx] = True
                    w_eff = np.where(visible_masks[i], est, 0.0)

                user_lens_weights[i] = w_eff
                perceived = options[i] @ w_eff
                chosen_idx = int(np.argmax(perceived))
                realized = float(true_scores[i, chosen_idx])
                chosen_utility_norm.append((realized - float(min_true[i])) / float(span_true[i]))

                if not visible_masks[i, hazard_dims[i]]:
                    missed_hazard_count += 1

            # Evaluate dyadic coordination across shared interactions
            dyad_fidelities: List[float] = []
            for d_idx, (i, j) in enumerate(dyad_pairs):
                tasks = shared_tasks[d_idx]
                gt_joint = tasks @ (raw_weights[i] + raw_weights[j])
                gt_max = float(np.max(gt_joint))
                gt_min = float(np.min(gt_joint))
                gt_span = max(gt_max - gt_min, 1e-9)

                if regime == "isolated_custom_apps":
                    # Without a shared non-executable schema layer, custom executable apps fail to interoperate
                    # unless both peers happen to share compatible ad-hoc bridges (~35% compatibility).
                    if isolated_compat_draw[d_idx] >= 0.35:
                        dyad_fidelities.append(0.0)
                        continue

                # Both participants evaluate shared record proposals through their respective lenses
                lens_joint = tasks @ (user_lens_weights[i] + user_lens_weights[j])
                pick = int(np.argmax(lens_joint))
                realized_joint = float(gt_joint[pick])
                dyad_fidelities.append((realized_joint - gt_min) / gt_span)

            metrics[regime]["authority_retention"].append(float(np.mean(chosen_utility_norm)))
            metrics[regime]["dyadic_fidelity"].append(float(np.mean(dyad_fidelities)))
            metrics[regime]["local_context_coverage"].append(1.0 - (missed_hazard_count / n_users))

    summary = {}
    for r in regimes:
        ar_m, ar_ci = _mean_ci95(metrics[r]["authority_retention"])
        df_m, df_ci = _mean_ci95(metrics[r]["dyadic_fidelity"])
        lc_m, lc_ci = _mean_ci95(metrics[r]["local_context_coverage"])
        summary[r] = {
            "authority_retention_mean": round(ar_m, 4),
            "authority_retention_ci95": round(ar_ci, 4),
            "dyadic_fidelity_mean": round(df_m, 4),
            "dyadic_fidelity_ci95": round(df_ci, 4),
            "local_context_coverage_mean": round(lc_m, 4),
            "local_context_coverage_ci95": round(lc_ci, 4),
        }
    return {"num_worlds": num_worlds, "n_users": n_users, "dim": dim, "k_view": k_view, "regimes": summary}


def _find_directed_cycle(adj: Dict[int, Dict[int, int]], n_nodes: int) -> List[int] | None:
    """Deterministic shortest-hop directed cycle finder over positive integer obligation edges."""
    for start in range(n_nodes):
        if not adj.get(start):
            continue
        parent: Dict[int, int] = {}
        q: deque[int] = deque()
        for nxt, amt in sorted(adj[start].items()):
            if amt > 0:
                parent[nxt] = start
                q.append(nxt)
        while q:
            curr = q.popleft()
            if curr == start:
                cycle = [start]
                node = parent[start]
                while node != start:
                    cycle.append(node)
                    node = parent[node]
                cycle.reverse()
                return cycle
            for nxt, amt in sorted(adj.get(curr, {}).items()):
                if amt > 0 and nxt not in parent:
                    parent[nxt] = curr
                    q.append(nxt)
    return None


def run_suite_2_clearing_resilience(num_worlds: int = 500, base_seed: int = 20262201) -> Dict[str, object]:
    """Compare real physical demand cleared under liquidity contraction with integer conservation."""
    n_nodes = 36
    n_orders = 110

    regimes = ["fiat_cash_tight", "bilateral_credit", "cin_cycle_mutual_credit"]
    cleared_share: Dict[str, List[float]] = {r: [] for r in regimes}

    for w in range(num_worlds):
        rng = np.random.default_rng(base_seed + w)

        # Pre-generate integer cash endowments (tight liquidity contraction), physical capacities, and indivisible orders
        initial_cash_cents = [int(x) for x in rng.integers(60, 280, size=n_nodes)]
        phys_capacity_units = [int(x) for x in rng.integers(400, 1200, size=n_nodes)]

        # Create realistic circular regional supply network + acyclic orders
        ring_perm = [int(x) for x in rng.permutation(n_nodes)]
        orders: List[Tuple[int, int, int]] = []  # (buyer, seller, value_cents)
        for idx in range(n_orders):
            if idx < 64:
                # Regional supply loop edges
                hop = 1 if (idx < 44) else 2
                pos = idx % n_nodes
                buyer = ring_perm[pos]
                seller = ring_perm[(pos + hop) % n_nodes]
            else:
                buyer = int(rng.integers(0, n_nodes))
                seller = int(rng.integers(0, n_nodes - 1))
                if seller >= buyer:
                    seller += 1
            val_cents = int(rng.integers(180, 520))
            assert type(val_cents) is int and not isinstance(val_cents, bool) and val_cents > 0
            orders.append((buyer, seller, val_cents))

        # Benchmark ceiling: physical capacity envelope without monetary bottleneck
        cap_rem_ref = list(phys_capacity_units)
        feasible_total_cents = 0
        feasible_orders: List[Tuple[int, int, int]] = []
        for b, s, val in orders:
            if cap_rem_ref[s] >= val:
                cap_rem_ref[s] -= val
                feasible_total_cents += val
                feasible_orders.append((b, s, val))
        assert feasible_total_cents > 0

        # Regime 1: Fiat Cash-in-Advance (strict integer cash conservation)
        cash = list(initial_cash_cents)
        initial_sum_cash = sum(cash)
        fiat_cleared_cents = 0
        for b, s, val in feasible_orders:
            if cash[b] >= val:
                cash[b] -= val
                cash[s] += val
                fiat_cleared_cents += val
        assert sum(cash) == initial_sum_cash, "Fiat cash conservation violated"
        cleared_share["fiat_cash_tight"].append(fiat_cleared_cents / feasible_total_cents)

        # Regime 2: Cash + Pairwise Bilateral Credit (bounded pairwise line = 350 cents, strict conservation)
        cash_b = list(initial_cash_cents)
        pair_exposure: Dict[Tuple[int, int], int] = {}
        bilat_balances = [0] * n_nodes
        bilat_cleared_cents = 0
        pair_cap = 350
        for b, s, val in feasible_orders:
            if cash_b[b] >= val:
                cash_b[b] -= val
                cash_b[s] += val
                bilat_cleared_cents += val
            else:
                net_bs = pair_exposure.get((b, s), 0) - pair_exposure.get((s, b), 0)
                if net_bs + val <= pair_cap:
                    pair_exposure[(b, s)] = pair_exposure.get((b, s), 0) + val
                    bilat_balances[b] -= val
                    bilat_balances[s] += val
                    bilat_cleared_cents += val
        assert sum(cash_b) == initial_sum_cash, "Bilateral cash conservation violated"
        assert sum(bilat_balances) == 0, "Bilateral zero-sum invariant violated"
        cleared_share["bilateral_credit"].append(bilat_cleared_cents / feasible_total_cents)

        # Regime 3: CIN Multilateral Cycle Netting + Bounded Zero-Interest Mutual Credit (credit floor = -750 cents)
        # First pass: clear indivisible orders under multilateral mutual credit floor; whenever obligations form
        # a closed directed cycle in the pending queue, net the shared cycle flow with zero net balance change.
        mc_balances = [0] * n_nodes
        credit_floor = -750
        cin_cleared_cents = 0
        pending_orders: List[Tuple[int, int, int]] = []
        for b, s, val in feasible_orders:
            if mc_balances[b] - val >= credit_floor:
                mc_balances[b] -= val
                mc_balances[s] += val
                cin_cleared_cents += val
            else:
                pending_orders.append((b, s, val))

        # Second pass: multilateral cycle compression over pending capacity-feasible demandintents
        # Collect pending indivisible orders per directed pair and clear matched cycle tuples indivisibly
        pair_queues: Dict[Tuple[int, int], deque[int]] = {}
        adj: Dict[int, Dict[int, int]] = {u: {} for u in range(n_nodes)}
        for b, s, val in pending_orders:
            pair_queues.setdefault((b, s), deque()).append(val)
            adj[b][s] = adj[b].get(s, 0) + 1  # edge count of indivisible orders

        while True:
            cyc = _find_directed_cycle(adj, n_nodes)
            if cyc is None:
                break
            # Pop one indivisible order on each leg of the cycle; check residual credit deltas
            leg_vals = [pair_queues[(cyc[k], cyc[(k + 1) % len(cyc)])][0] for k in range(len(cyc))]
            # Net balance delta for node cyc[k] from executing all legs of this cycle simultaneously:
            # node cyc[k] buys leg k (-leg_vals[k]) and sells leg k-1 (+leg_vals[k-1])
            can_execute = True
            for k in range(len(cyc)):
                node = cyc[k]
                delta = leg_vals[(k - 1) % len(cyc)] - leg_vals[k]
                if mc_balances[node] + delta < credit_floor:
                    can_execute = False
                    break
            if not can_execute:
                # Remove the blocking bottleneck leg from cycle search so search terminates cleanly
                k_block = 0
                u_b, v_b = cyc[k_block], cyc[(k_block + 1) % len(cyc)]
                pair_queues[(u_b, v_b)].popleft()
                adj[u_b][v_b] -= 1
                if adj[u_b][v_b] == 0:
                    del adj[u_b][v_b]
                continue

            for k in range(len(cyc)):
                u, v = cyc[k], cyc[(k + 1) % len(cyc)]
                v_cents = pair_queues[(u, v)].popleft()
                mc_balances[u] -= v_cents
                mc_balances[v] += v_cents
                cin_cleared_cents += v_cents
                adj[u][v] -= 1
                if adj[u][v] == 0:
                    del adj[u][v]

        assert sum(mc_balances) == 0, "Mutual credit zero-sum invariant violated"
        assert all(b >= credit_floor for b in mc_balances), "Credit floor invariant violated"
        cleared_share["cin_cycle_mutual_credit"].append(cin_cleared_cents / feasible_total_cents)

    summary = {}
    for r in regimes:
        m, ci = _mean_ci95(cleared_share[r])
        summary[r] = {"real_demand_cleared_mean": round(m, 4), "real_demand_cleared_ci95": round(ci, 4)}
    return {"num_worlds": num_worlds, "n_nodes": n_nodes, "n_orders": n_orders, "regimes": summary}


def main() -> None:
    s1 = run_suite_1_refractive_mediation()
    s2 = run_suite_2_clearing_resilience()
    out = {
        "paper": "cin_post_monetary_local_software",
        "version": "3.0.0",
        "suite_1_refractive_mediation": s1,
        "suite_2_multilateral_clearing": s2,
    }
    out_path = Path(__file__).with_name("experiment_results.json")
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
