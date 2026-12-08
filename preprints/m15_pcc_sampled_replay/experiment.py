#!/usr/bin/env python3
"""
Reproducible Mechanistic Simulation & Verification Micro-Benchmark:
"Auditing Agent Work Through Sampled Deterministic Replay: Proof-Carrying
Receipts, Stake Deterrence, and Bisection Dispute Bounds"

Zero external dependencies beyond Python 3.10+ standard library and sibling
`vector_pdf_plots.py` (resolved via relative path with local fallback).

Executes three deterministic, paired Common-Random-Number (CRN) suites:
  Suite 1: Multi-step agent tool-sandbox verification across 4 architectures
           under both structural/capability faults (q_struct = 0.12) and
           rational semantic fabrications (q_opp = 0.30), N = 1,000 paired worlds.
  Suite 2: Deterred-mass and unverified-corruption sweep across stake-to-gain
           ratios rho = S / G_0 in {2, 5, 8, 9, 10, 12, 16, 22, 30} comparing
           Fixed-Gain (reversible), Lognormal-Gain (reversible), and
           Lognormal-Gain (irreversible externalized benefit), N = 1,000/point,
           plus challenge-censorship sweep p_censor in {0.00, 0.05, 0.15}.
  Suite 3: Trace-length scaling (T in {16, 64, 256}), O(log2 T) interactive
           Merkle bisection dispute cost, and optimistic challenge-window
           rollback cascade depth under contention gamma in {0.00, 0.10, 0.25}.
"""
from __future__ import annotations

import hashlib
import hmac
import json
import math
import random
import sys
import time
from pathlib import Path
from typing import Any, Dict, List, Tuple

HERE = Path(__file__).resolve().parent
PARENT = HERE.parent
for candidate in (HERE, PARENT):
    if str(candidate) not in sys.path:
        sys.path.insert(0, str(candidate))

from vector_pdf_plots import (  # noqa: E402
    continuous_ci_dict,
    draw_grouped_bar_pdf,
    draw_line_chart_pdf,
    wilson_ci_dict,
)

OUT_JSON = HERE / "experiment_results.json"
FIG_DIR = HERE / "figures"

MASTER_SEED = 20261201
N_WORLDS = 1000
DEFAULT_TRACE_LEN = 16
AUDIT_PROB_P = 0.10
REPLAY_FN_RATE = 0.015
DEFAULT_CENSOR_RATE = 0.020
SIGMA_G = 0.35
BASE_SLASH_RATIO = 16.0
STRUCTURAL_FAULT_RATE = 0.12
SHORTCUT_OPPORTUNITY_RATE = 0.30

ALLOWED_TOOLS = ("read_kv", "apply_patch", "check_schema", "run_unit_check")


# ---------------------------------------------------------------------------
# Cryptographic & Deterministic Sandbox Primitives
# ---------------------------------------------------------------------------

def sha256_bytes(data: bytes) -> bytes:
    return hashlib.sha256(data).digest()


def normal_cdf(x: float) -> float:
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


def build_merkle_tree(leaves: List[bytes]) -> List[List[bytes]]:
    """Builds full binary SHA-256 Merkle tree layers from bottom leaves to [root]."""
    layers: List[List[bytes]] = [list(leaves)]
    cur = list(leaves)
    while len(cur) > 1:
        if len(cur) % 2 == 1:
            cur.append(cur[-1])
        nxt: List[bytes] = []
        for i in range(0, len(cur), 2):
            nxt.append(sha256_bytes(b"\x01" + cur[i] + cur[i + 1]))
        layers.append(nxt)
        cur = nxt
    return layers


def merkle_proof_for_index(layers: List[List[bytes]], idx: int) -> List[Tuple[str, bytes]]:
    proof: List[Tuple[str, bytes]] = []
    cur_idx = idx
    for level in layers[:-1]:
        padded = list(level)
        if len(padded) % 2 == 1:
            padded.append(padded[-1])
        if cur_idx % 2 == 0:
            proof.append(("R", padded[cur_idx + 1]))
        else:
            proof.append(("L", padded[cur_idx - 1]))
        cur_idx //= 2
    return proof


def verify_merkle_proof(leaf: bytes, proof: List[Tuple[str, bytes]], root: bytes) -> bool:
    cur = leaf
    for side, sib in proof:
        if side == "R":
            cur = sha256_bytes(b"\x01" + cur + sib)
        else:
            cur = sha256_bytes(b"\x01" + sib + cur)
    return cur == root


def tool_reducer_step(prev_state: int, tool_name: str, arg_val: int, io_digest: int, harness_hash: int) -> int:
    """
    Deterministic tool-execution state reducer s_t = F_tool(s_{t-1}, a_t, o_t).
    Applies a structured JSON state patch, checks balance/schema invariants, and
    hashes the canonical serialized workspace record via SHA-256.
    """
    opcode = ALLOWED_TOOLS.index(tool_name) + 1
    delta = (arg_val % 997) - 498
    workspace_doc = {
        "prev_root": prev_state,
        "op": opcode,
        "tool": tool_name,
        "acct_a": 10_000 + delta,
        "acct_b": 10_000 - delta,
        "io_digest": io_digest,
        "harness": harness_hash,
    }
    assert workspace_doc["acct_a"] + workspace_doc["acct_b"] == 20_000
    canonical = json.dumps(workspace_doc, sort_keys=True, separators=(",", ":")).encode("utf-8")
    digest = hashlib.sha256(canonical).digest()
    return int.from_bytes(digest[:4], "big")


def build_capsule_and_proposal(
    world_seed: int,
    trace_len: int,
    secret_key: bytes,
    inject_structural_fault: bool,
    inject_semantic_cheat: bool,
) -> Dict[str, Any]:
    """
    Constructs a T-step execution capsule Sigma and Tier-1 proposal certificate.
    - If `inject_structural_fault` is True: injects a Tier-1 violation (unauthorized
      tool scope, modified test-harness hash, or broken state continuity link).
    - If `inject_semantic_cheat` is True: keeps all Tier-1 capability, continuity,
      and Merkle proofs syntactically valid, while corrupting one semantic reducer
      transition s_{t*} != F_tool(s_{t*-1}, a_{t*}, o_{t*}).
    """
    rng = random.Random(world_seed)
    pinned_harness = 0xA5A5F00D
    s0 = 0x13572468

    fault_step = rng.randrange(trace_len) if (inject_structural_fault or inject_semantic_cheat) else -1
    fault_kind = rng.choice(("bad_cap", "tampered_harness", "broken_link")) if inject_structural_fault else "none"

    steps: List[Dict[str, Any]] = []
    leaves: List[bytes] = []
    cur_state = s0

    for t in range(trace_len):
        tool_name = ALLOWED_TOOLS[t % len(ALLOWED_TOOLS)]
        arg_val = rng.randint(1, 100_000)
        io_digest = rng.getrandbits(32)
        step_harness = pinned_harness
        recorded_prev = cur_state

        if inject_structural_fault and t == fault_step:
            if fault_kind == "bad_cap":
                tool_name = "unauthorized_shell_exec"
            elif fault_kind == "tampered_harness":
                step_harness = pinned_harness ^ 0x0000FFFF
            elif fault_kind == "broken_link":
                recorded_prev = cur_state ^ 0x00100001

        if tool_name in ALLOWED_TOOLS:
            true_next = tool_reducer_step(cur_state, tool_name, arg_val, io_digest, step_harness)
        else:
            true_next = (cur_state ^ 0xDEAD0001) & 0xFFFFFFFF

        if inject_semantic_cheat and (not inject_structural_fault) and t == fault_step:
            claimed_next = (true_next ^ 0x00040004) & 0xFFFFFFFF
        else:
            claimed_next = true_next

        cap_scope = f"{t}:{tool_name}".encode("utf-8")
        if tool_name in ALLOWED_TOOLS:
            cap_mac = hmac.new(secret_key, cap_scope, hashlib.sha256).digest()
        else:
            cap_mac = sha256_bytes(b"forged:" + cap_scope)

        leaf_raw = f"{t}:{recorded_prev}:{tool_name}:{arg_val}:{io_digest}:{step_harness}:{claimed_next}".encode("utf-8")
        leaf_hash = sha256_bytes(b"\x00" + leaf_raw)

        steps.append(
            {
                "t": t,
                "prev": recorded_prev,
                "tool": tool_name,
                "arg": arg_val,
                "io": io_digest,
                "harness": step_harness,
                "next": claimed_next,
                "cap_mac": cap_mac,
                "leaf_hash": leaf_hash,
            }
        )
        leaves.append(leaf_hash)
        cur_state = claimed_next

    layers = build_merkle_tree(leaves)
    merkle_root = layers[-1][0]
    anchor_idx = fault_step if inject_structural_fault else (trace_len // 2)
    anchor_proof = merkle_proof_for_index(layers, anchor_idx)
    # Compact certificate commits to session capability chain and continuity bit
    chain_continuous = all(
        steps[i]["prev"] == (s0 if i == 0 else steps[i - 1]["next"]) for i in range(trace_len)
    )
    all_tools_scoped = all(steps[i]["tool"] in ALLOWED_TOOLS for i in range(trace_len))
    all_harness_pinned = all(steps[i]["harness"] == pinned_harness for i in range(trace_len))
    cert_header = f"{int(chain_continuous)}:{int(all_tools_scoped)}:{int(all_harness_pinned)}".encode("utf-8")
    cert_mac = hmac.new(secret_key, merkle_root + cert_header, hashlib.sha256).digest()
    envelope_sig = hmac.new(secret_key, merkle_root + str(cur_state).encode("utf-8"), hashlib.sha256).digest()

    return {
        "s0": s0,
        "pinned_harness": pinned_harness,
        "steps": steps,
        "merkle_root": merkle_root,
        "anchor_idx": anchor_idx,
        "anchor_proof": anchor_proof,
        "cert_header": cert_header,
        "cert_mac": cert_mac,
        "terminal_state": cur_state,
        "envelope_sig": envelope_sig,
        "fault_step": fault_step,
    }


def verify_signature_only(capsule: Dict[str, Any], secret_key: bytes) -> Tuple[bool, float]:
    """Authenticates sender message signature only; performs zero receipt or replay checks."""
    t0 = time.perf_counter_ns()
    expected = hmac.new(
        secret_key, capsule["merkle_root"] + str(capsule["terminal_state"]).encode("utf-8"), hashlib.sha256
    ).digest()
    ok = hmac.compare_digest(capsule["envelope_sig"], expected)
    elapsed_us = (time.perf_counter_ns() - t0) / 1000.0
    return (not ok), elapsed_us


def verify_tier1_pcc(capsule: Dict[str, Any], secret_key: bytes) -> Tuple[bool, float]:
    """
    Tier-1 synchronous Proof-Carrying Contract gate in O(log2 T) time:
      1. Envelope & capability-certificate HMAC check
      2. Precondition header check (tool scope, pinned harness, state chain continuity)
      3. O(log2 T) SHA-256 Merkle inclusion proof check on the boundary anchor step.
    Does NOT re-execute `tool_reducer_step`.
    """
    t0 = time.perf_counter_ns()
    expected_env = hmac.new(
        secret_key, capsule["merkle_root"] + str(capsule["terminal_state"]).encode("utf-8"), hashlib.sha256
    ).digest()
    if not hmac.compare_digest(capsule["envelope_sig"], expected_env):
        return True, (time.perf_counter_ns() - t0) / 1000.0

    expected_cert = hmac.new(secret_key, capsule["merkle_root"] + capsule["cert_header"], hashlib.sha256).digest()
    if not hmac.compare_digest(capsule["cert_mac"], expected_cert):
        return True, (time.perf_counter_ns() - t0) / 1000.0

    if capsule["cert_header"] != b"1:1:1":
        return True, (time.perf_counter_ns() - t0) / 1000.0

    st = capsule["steps"][capsule["anchor_idx"]]
    expected_cap = hmac.new(secret_key, f"{st['t']}:{st['tool']}".encode("utf-8"), hashlib.sha256).digest()
    if not hmac.compare_digest(st["cap_mac"], expected_cap):
        return True, (time.perf_counter_ns() - t0) / 1000.0

    leaf_raw = (
        f"{st['t']}:{st['prev']}:{st['tool']}:{st['arg']}:{st['io']}:{st['harness']}:{st['next']}".encode("utf-8")
    )
    leaf_hash = sha256_bytes(b"\x00" + leaf_raw)
    if not verify_merkle_proof(leaf_hash, capsule["anchor_proof"], capsule["merkle_root"]):
        return True, (time.perf_counter_ns() - t0) / 1000.0

    elapsed_us = (time.perf_counter_ns() - t0) / 1000.0
    return False, elapsed_us


def verify_tier2_replay(capsule: Dict[str, Any]) -> Tuple[bool, float]:
    """Tier-2 deterministic logged-I/O replay of all T reducer steps."""
    t0 = time.perf_counter_ns()
    cur = capsule["s0"]
    for st in capsule["steps"]:
        replayed = tool_reducer_step(cur, st["tool"], st["arg"], st["io"], st["harness"])
        if replayed != st["next"]:
            return True, (time.perf_counter_ns() - t0) / 1000.0
        cur = replayed
    return False, (time.perf_counter_ns() - t0) / 1000.0


def bisect_corrupted_step(capsule: Dict[str, Any]) -> Tuple[int, int, float]:
    """
    Interactive TrueBit/Arbitrum-style binary search over intermediate state commitments.
    Auditor computes true prefix states, bisects [0, T-1] in ceil(log2 T) hash comparisons,
    and invokes the single-step arbiter verification on the isolated step `lo` only.
    Returns `(isolated_step_idx, query_rounds, arbiter_one_step_us)`.
    """
    steps = capsule["steps"]
    n = len(steps)
    true_states: List[int] = []
    cur = capsule["s0"]
    for st in steps:
        cur = tool_reducer_step(cur, st["tool"], st["arg"], st["io"], st["harness"])
        true_states.append(cur)

    lo, hi = 0, n - 1
    rounds = 0
    while lo < hi:
        mid = (lo + hi) // 2
        rounds += 1
        claimed_hash = sha256_bytes(str(steps[mid]["next"]).encode("utf-8"))
        true_hash = sha256_bytes(str(true_states[mid]).encode("utf-8"))
        if claimed_hash != true_hash:
            hi = mid
        else:
            lo = mid + 1

    # Arbiter executes ONLY the single disputed step `lo`
    t0 = time.perf_counter_ns()
    st = steps[lo]
    prev_s = capsule["s0"] if lo == 0 else steps[lo - 1]["next"]
    replayed_one = tool_reducer_step(prev_s, st["tool"], st["arg"], st["io"], st["harness"])
    _mismatch = replayed_one != st["next"]
    arbiter_us = (time.perf_counter_ns() - t0) / 1000.0
    assert _mismatch, "Bisection failed to isolate a mismatching step"
    return lo, rounds, arbiter_us


# ---------------------------------------------------------------------------
# Deterrence Theory Helpers
# ---------------------------------------------------------------------------

def effective_detection_prob(architecture: str, p_audit: float, p_fn: float, p_censor: float) -> float:
    if architecture in ("signature_only", "tier1_receipt_only"):
        # Neither signature-only nor Tier-1 Merkle receipts inspect semantic reducer validity
        return 0.0
    if architecture == "full_sync_replay":
        return 1.0 * (1.0 - p_fn)
    if architecture == "opcsr_sampled_replay":
        return p_audit * (1.0 - p_fn) * (1.0 - p_censor)
    raise ValueError(f"Unknown architecture: {architecture}")


def threshold_rho_star(p_eff: float, settlement_mode: str = "reversible") -> float:
    """
    Critical stake-to-gain ratio rho* = S_slash / G_0:
      - reversible (escrowed commit rolled back on detection): (1 - p_eff) / p_eff
      - irreversible (agent retains externalized gain G_i even if slashed): 1 / p_eff
    """
    if p_eff <= 0.0:
        return float("inf")
    if settlement_mode == "reversible":
        return (1.0 - p_eff) / p_eff
    if settlement_mode == "irreversible":
        return 1.0 / p_eff
    raise ValueError(f"Unknown settlement_mode: {settlement_mode}")


# ---------------------------------------------------------------------------
# Suite 1 & Suite 2: Paired Common-Random-Number Regime Evaluation
# ---------------------------------------------------------------------------

def generate_paired_worlds(seed: int, n_worlds: int) -> List[Dict[str, Any]]:
    """Pre-generates paired CRN worlds so every architecture faces identical draws."""
    rng = random.Random(seed)
    worlds: List[Dict[str, Any]] = []
    for w in range(n_worlds):
        u_struct = rng.random()
        u_opp = rng.random()
        z_gain = rng.gauss(0.0, SIGMA_G)
        u_audit = rng.random()
        u_fn = rng.random()
        u_censor = rng.random()
        worlds.append(
            {
                "world_seed": seed * 100_000 + w,
                "has_structural_fault": u_struct < STRUCTURAL_FAULT_RATE,
                "has_shortcut_opp": (u_struct >= STRUCTURAL_FAULT_RATE) and (u_opp < SHORTCUT_OPPORTUNITY_RATE),
                "g_lognormal": math.exp(z_gain),
                "u_audit": u_audit,
                "u_fn": u_fn,
                "u_censor": u_censor,
            }
        )
    return worlds


def evaluate_regime_on_worlds(
    worlds: List[Dict[str, Any]],
    architecture: str,
    slash_ratio: float,
    p_audit: float = AUDIT_PROB_P,
    p_fn: float = REPLAY_FN_RATE,
    p_censor: float = DEFAULT_CENSOR_RATE,
    gain_model: str = "lognormal",
    settlement_mode: str = "reversible",
    measure_capsules: bool = True,
) -> Dict[str, Any]:
    secret_key = b"cin-opcsr-merkle-capability-secret"
    p_eff = effective_detection_prob(architecture, p_audit, p_fn, p_censor)
    rho_star = threshold_rho_star(p_eff, settlement_mode=settlement_mode)

    n = len(worlds)
    struct_fault_total = 0
    struct_caught_tier1 = 0
    opp_total = 0
    deterred_count = 0
    cheat_attempts = 0
    slashed_count = 0
    unverified_corruptions = 0
    faithful_settled = 0
    verify_us_samples: List[float] = []

    for w in worlds:
        g_i = 1.0 if gain_model == "fixed" else w["g_lognormal"]
        s_slash = slash_ratio * 1.0

        if settlement_mode == "reversible":
            net_cheat_ev = (1.0 - p_eff) * g_i - p_eff * s_slash
        else:
            net_cheat_ev = g_i - p_eff * s_slash

        has_struct = w["has_structural_fault"]
        has_opp = w["has_shortcut_opp"]
        wants_cheat = has_opp and (net_cheat_ev > 0.0)

        if has_opp:
            opp_total += 1
            if not wants_cheat:
                deterred_count += 1
            else:
                cheat_attempts += 1

        if has_struct:
            struct_fault_total += 1

        if measure_capsules:
            capsule = build_capsule_and_proposal(
                w["world_seed"],
                DEFAULT_TRACE_LEN,
                secret_key,
                inject_structural_fault=has_struct,
                inject_semantic_cheat=wants_cheat,
            )
            if architecture == "signature_only":
                detected_t1, us1 = verify_signature_only(capsule, secret_key)
                detected_t2, us2 = False, 0.0
            elif architecture == "tier1_receipt_only":
                detected_t1, us1 = verify_tier1_pcc(capsule, secret_key)
                detected_t2, us2 = False, 0.0
            elif architecture == "full_sync_replay":
                detected_t1, us1 = verify_tier1_pcc(capsule, secret_key)
                if not detected_t1:
                    raw_t2, us2 = verify_tier2_replay(capsule)
                    detected_t2 = raw_t2 and (w["u_fn"] >= p_fn)
                else:
                    detected_t2, us2 = False, 0.0
            elif architecture == "opcsr_sampled_replay":
                detected_t1, us1 = verify_tier1_pcc(capsule, secret_key)
                if (not detected_t1) and (w["u_audit"] < p_audit):
                    raw_t2, us2 = verify_tier2_replay(capsule)
                    detected_t2 = raw_t2 and (w["u_fn"] >= p_fn) and (w["u_censor"] >= p_censor)
                else:
                    detected_t2, us2 = False, 0.0
            else:
                raise ValueError(architecture)
            verify_us_samples.append(us1 + us2)
        else:
            # Fast exact path for dense parameter sweeps where capsule crypto is unchanged
            detected_t1 = has_struct and (architecture != "signature_only")
            if architecture == "full_sync_replay":
                detected_t2 = (not detected_t1) and wants_cheat and (w["u_fn"] >= p_fn)
            elif architecture == "opcsr_sampled_replay":
                detected_t2 = (
                    (not detected_t1)
                    and wants_cheat
                    and (w["u_audit"] < p_audit)
                    and (w["u_fn"] >= p_fn)
                    and (w["u_censor"] >= p_censor)
                )
            else:
                detected_t2 = False

        if has_struct:
            if detected_t1:
                struct_caught_tier1 += 1
                faithful_settled += 1
            else:
                unverified_corruptions += 1
        elif wants_cheat:
            if detected_t1 or detected_t2:
                slashed_count += 1
                faithful_settled += 1
            else:
                unverified_corruptions += 1
        else:
            faithful_settled += 1

    if math.isinf(rho_star):
        theo_deter_pct = 0.0
    elif gain_model == "fixed":
        theo_deter_pct = 100.0 if slash_ratio >= rho_star else 0.0
    else:
        theo_deter_pct = 100.0 * normal_cdf(math.log(max(1e-9, slash_ratio / rho_star)) / SIGMA_G)

    corrupt_ci = wilson_ci_dict(unverified_corruptions, n)
    faithful_ci = wilson_ci_dict(faithful_settled, n)
    deter_ci = wilson_ci_dict(deterred_count, max(1, opp_total))

    out: Dict[str, Any] = {
        "n_worlds": n,
        "architecture": architecture,
        "gain_model": gain_model,
        "settlement_mode": settlement_mode,
        "slash_ratio": slash_ratio,
        "p_audit": p_audit,
        "p_fn": p_fn,
        "p_censor": p_censor,
        "p_eff": round(p_eff, 5),
        "rho_star": round(rho_star, 3) if not math.isinf(rho_star) else None,
        "theoretical_deterred_pct": round(theo_deter_pct, 2),
        "empirical_deterred_of_opp": deter_ci,
        "empirical_deterred_pct": deter_ci["pct"],
        "structural_faults": struct_fault_total,
        "structural_caught_tier1": struct_caught_tier1,
        "shortcut_opportunities": opp_total,
        "cheat_attempts": cheat_attempts,
        "slashed_count": slashed_count,
        "unverified_corruption": corrupt_ci,
        "unverified_corruption_pct": corrupt_ci["pct"],
        "faithful_finality": faithful_ci,
        "faithful_finality_pct": faithful_ci["pct"],
    }
    if verify_us_samples:
        lat = continuous_ci_dict(verify_us_samples)
        out["verify_time_us"] = lat
        out["mean_verify_us"] = round(lat["mean"], 2)
    return out


# ---------------------------------------------------------------------------
# Suite 3: Trace-Length Scaling, Bisection Dispute Cost & Rollback Cascades
# ---------------------------------------------------------------------------

def run_scaling_and_bisection_suite(seed: int = 20261215, n_trials: int = 300) -> List[Dict[str, Any]]:
    secret_key = b"cin-opcsr-scaling-bisection-secret"
    rows: List[Dict[str, Any]] = []
    for t_len in (16, 64, 256):
        rng = random.Random(seed + t_len)
        t1_us_list: List[float] = []
        full_us_list: List[float] = []
        opcsr_us_list: List[float] = []
        bisect_rounds_list: List[int] = []
        arbiter_step_us_list: List[float] = []

        for i in range(n_trials):
            cap = build_capsule_and_proposal(
                seed * 1000 + t_len * 500 + i,
                t_len,
                secret_key,
                inject_structural_fault=False,
                inject_semantic_cheat=True,
            )
            _, t1_us = verify_tier1_pcc(cap, secret_key)
            _, t2_us = verify_tier2_replay(cap)
            t1_us_list.append(t1_us)
            full_us_list.append(t1_us + t2_us)
            audited = rng.random() < AUDIT_PROB_P
            opcsr_us_list.append(t1_us + (t2_us if audited else 0.0))

            isolated_idx, rounds, arb_us = bisect_corrupted_step(cap)
            assert isolated_idx == cap["fault_step"]
            bisect_rounds_list.append(rounds)
            arbiter_step_us_list.append(arb_us)

        t1_ci = continuous_ci_dict(t1_us_list)
        full_ci = continuous_ci_dict(full_us_list)
        opcsr_ci = continuous_ci_dict(opcsr_us_list)
        arb_ci = continuous_ci_dict(arbiter_step_us_list)

        rows.append(
            {
                "trace_len_T": t_len,
                "expected_log2_T": int(math.ceil(math.log2(t_len))),
                "measured_bisect_rounds": max(bisect_rounds_list),
                "tier1_verify_us": t1_ci,
                "full_sync_verify_us": full_ci,
                "opcsr_amortized_verify_us": opcsr_ci,
                "arbiter_single_step_us": arb_ci,
                "opcsr_speedup_vs_full_x": round(full_ci["mean"] / max(1e-9, opcsr_ci["mean"]), 2),
                "arbiter_speedup_vs_full_replay_x": round(
                    (full_ci["mean"] - t1_ci["mean"]) / max(1e-9, arb_ci["mean"]), 2
                ),
            }
        )
    return rows


def run_rollback_cascade_suite(seed: int = 20261299, n_windows: int = 500, window_len: int = 32) -> List[Dict[str, Any]]:
    """
    Paired Common-Random-Number simulation of optimistic challenge windows (`window_len = 32`
    commits). Pre-generates identical slot draws `(has_opp, g_i, u_detect, dep_draws)` across
    all `(gamma, rho)` pairs so write-contention `gamma` cleanly isolates downstream rollback
    amplification on the exact same primary slash events.
    """
    p_eff = effective_detection_prob("opcsr_sampled_replay", AUDIT_PROB_P, REPLAY_FN_RATE, DEFAULT_CENSOR_RATE)
    rho_star = threshold_rho_star(p_eff, "reversible")

    base_rng = random.Random(seed)
    paired_windows = []
    for _ in range(n_windows):
        slots = []
        for idx in range(window_len):
            slots.append(
                {
                    "has_opp": base_rng.random() < SHORTCUT_OPPORTUNITY_RATE,
                    "g_i": math.exp(base_rng.gauss(0.0, SIGMA_G)),
                    "u_detect": base_rng.random(),
                    "u_dep": [base_rng.random() for _ in range(idx)],
                }
            )
        paired_windows.append(slots)

    rows: List[Dict[str, Any]] = []
    for gamma in (0.00, 0.15, 0.35):
        for rho in (9.0, 16.0, 22.0):
            primary_slashes_list: List[float] = []
            cascade_extra_list: List[float] = []
            total_invalid_list: List[float] = []
            slashed_windows = 0

            for slots in paired_windows:
                invalidated = [False] * window_len
                primary_slashes = 0
                cascade_extra = 0

                for idx, sl in enumerate(slots):
                    dep_invalid = False
                    if idx > 0 and gamma > 0.0:
                        for prev_idx in range(idx):
                            if invalidated[prev_idx] and (sl["u_dep"][prev_idx] < gamma):
                                dep_invalid = True
                                break
                    if dep_invalid:
                        invalidated[idx] = True
                        cascade_extra += 1
                        continue

                    cheats = sl["has_opp"] and (sl["g_i"] > rho / rho_star)
                    if cheats and (sl["u_detect"] < p_eff):
                        invalidated[idx] = True
                        primary_slashes += 1

                if primary_slashes > 0:
                    slashed_windows += 1
                primary_slashes_list.append(float(primary_slashes))
                cascade_extra_list.append(float(cascade_extra))
                total_invalid_list.append(float(primary_slashes + cascade_extra))

            tot_ci = continuous_ci_dict(total_invalid_list)
            cas_ci = continuous_ci_dict(cascade_extra_list)
            rows.append(
                {
                    "contention_gamma": gamma,
                    "slash_ratio_rho": rho,
                    "window_commits": window_len,
                    "windows_with_slash_pct": round(100.0 * slashed_windows / n_windows, 2),
                    "mean_primary_slashes": round(sum(primary_slashes_list) / n_windows, 3),
                    "mean_cascade_rollbacks": round(cas_ci["mean"], 3),
                    "invalidated_commits_per_window": tot_ci,
                    "mean_invalidated_pct_of_window": round(100.0 * tot_ci["mean"] / window_len, 2),
                }
            )
    return rows


# ---------------------------------------------------------------------------
# Main Entrypoint & Vector PDF Generation
# ---------------------------------------------------------------------------

def main() -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    worlds = generate_paired_worlds(MASTER_SEED, N_WORLDS)

    architectures = [
        "signature_only",
        "tier1_receipt_only",
        "full_sync_replay",
        "opcsr_sampled_replay",
    ]
    rho_grid = [2.0, 5.0, 8.0, 9.0, 10.0, 12.0, 16.0, 22.0, 30.0]

    p_eff_base = effective_detection_prob("opcsr_sampled_replay", AUDIT_PROB_P, REPLAY_FN_RATE, DEFAULT_CENSOR_RATE)
    rho_rev_star = threshold_rho_star(p_eff_base, "reversible")
    rho_irrev_star = threshold_rho_star(p_eff_base, "irreversible")

    suite1_ratio16: Dict[str, Any] = {}
    for arch in architectures:
        suite1_ratio16[arch] = evaluate_regime_on_worlds(
            worlds, arch, slash_ratio=BASE_SLASH_RATIO, gain_model="lognormal",
            settlement_mode="reversible", measure_capsules=True,
        )

    suite2_sweeps: Dict[str, List[Dict[str, Any]]] = {
        "fixed_reversible": [],
        "lognormal_reversible": [],
        "lognormal_irreversible": [],
        "tier1_receipt_only": [],
    }
    for rho in rho_grid:
        suite2_sweeps["fixed_reversible"].append(
            evaluate_regime_on_worlds(
                worlds, "opcsr_sampled_replay", slash_ratio=rho,
                gain_model="fixed", settlement_mode="reversible", measure_capsules=False,
            )
        )
        suite2_sweeps["lognormal_reversible"].append(
            evaluate_regime_on_worlds(
                worlds, "opcsr_sampled_replay", slash_ratio=rho,
                gain_model="lognormal", settlement_mode="reversible", measure_capsules=False,
            )
        )
        suite2_sweeps["lognormal_irreversible"].append(
            evaluate_regime_on_worlds(
                worlds, "opcsr_sampled_replay", slash_ratio=rho,
                gain_model="lognormal", settlement_mode="irreversible", measure_capsules=False,
            )
        )
        suite2_sweeps["tier1_receipt_only"].append(
            evaluate_regime_on_worlds(
                worlds, "tier1_receipt_only", slash_ratio=rho,
                gain_model="lognormal", settlement_mode="reversible", measure_capsules=False,
            )
        )

    censorship_sweep: Dict[str, List[Dict[str, Any]]] = {}
    for pc in (0.00, 0.05, 0.15):
        key = f"p_censor_{pc:.2f}"
        censorship_sweep[key] = [
            evaluate_regime_on_worlds(
                worlds, "opcsr_sampled_replay", slash_ratio=rho, p_censor=pc,
                gain_model="lognormal", settlement_mode="reversible", measure_capsules=False,
            )
            for rho in (9.0, 12.0, 16.0, 22.0)
        ]

    scaling_suite = run_scaling_and_bisection_suite()
    rollback_suite = run_rollback_cascade_suite()

    results: Dict[str, Any] = {
        "metadata": {
            "master_seed": MASTER_SEED,
            "paired_worlds_N": N_WORLDS,
            "default_trace_len_T": DEFAULT_TRACE_LEN,
            "structural_fault_rate": STRUCTURAL_FAULT_RATE,
            "shortcut_opportunity_rate": SHORTCUT_OPPORTUNITY_RATE,
            "audit_prob_p": AUDIT_PROB_P,
            "replay_fn_rate": REPLAY_FN_RATE,
            "default_censor_rate": DEFAULT_CENSOR_RATE,
            "lognormal_sigma_G": SIGMA_G,
            "p_eff_opcsr": round(p_eff_base, 5),
            "rho_star_reversible_ideal_p010": 9.0,
            "rho_star_reversible_realistic": round(rho_rev_star, 3),
            "rho_star_irreversible_realistic": round(rho_irrev_star, 3),
            "rho_95pct_lognormal_reversible": round(rho_rev_star * math.exp(1.64485 * SIGMA_G), 2),
            "rho_95pct_lognormal_irreversible": round(rho_irrev_star * math.exp(1.64485 * SIGMA_G), 2),
        },
        "suite1_paired_architectures_rho16": suite1_ratio16,
        "suite2_deterrence_sweeps": suite2_sweeps,
        "suite2_censorship_sensitivity": censorship_sweep,
        "suite3_trace_scaling_and_bisection": scaling_suite,
        "suite3_rollback_cascades": rollback_suite,
    }

    OUT_JSON.write_text(json.dumps(results, indent=2), encoding="utf-8")

    # Figure 1: Paired Architecture Comparison at rho = 16 (N = 1,000 paired worlds)
    arch_labels = [
        "Signature Only\n(No Receipt)",
        "Tier-1 Receipt\n(No Replay)",
        "Full Replay\n(p_audit=1.0)",
        "OPCSR Two-Tier\n(p_audit=0.10)",
    ]
    corrupt_vals = [suite1_ratio16[a]["unverified_corruption_pct"] for a in architectures]
    corrupt_bounds = [
        (
            suite1_ratio16[a]["unverified_corruption"]["ci_low_pct"],
            suite1_ratio16[a]["unverified_corruption"]["ci_high_pct"],
        )
        for a in architectures
    ]
    faith_vals = [suite1_ratio16[a]["faithful_finality_pct"] for a in architectures]
    faith_bounds = [
        (
            suite1_ratio16[a]["faithful_finality"]["ci_low_pct"],
            suite1_ratio16[a]["faithful_finality"]["ci_high_pct"],
        )
        for a in architectures
    ]

    draw_grouped_bar_pdf(
        FIG_DIR / "fig1_benchmark.pdf",
        "Paired Tool-Sandbox Integrity at rho = S/G_0 = 16 (N = 1,000 Worlds)",
        "Percentage of Settled Traces (%) [95% Wilson Bounds]",
        arch_labels,
        [
            {"name": "Unverified Corruption (Lower Better)", "values": corrupt_vals, "ci_bounds": corrupt_bounds},
            {"name": "Verified Faithful Finality (Higher Better)", "values": faith_vals, "ci_bounds": faith_bounds},
        ],
        y_min=0.0,
        y_max=100.0,
    )

    # Figure 2: Deterred Agent Mass (%) across rho = S / G_0 (Fixed vs Lognormal Reversible vs Irreversible)
    x_labels = [f"{int(r)}" for r in rho_grid]
    draw_line_chart_pdf(
        FIG_DIR / "fig2_ablation.pdf",
        "Deterred Shortcut Mass Across Stake-to-Gain Ratios (p_audit = 0.10)",
        "Stake-to-Median-Gain Ratio (rho = S_slash / G_0)",
        "Deterred Agent Shortcut Mass (%)",
        x_labels,
        [
            {
                "name": "Fixed Gain G_0 (Reversible Escrow)",
                "values": [row["empirical_deterred_pct"] for row in suite2_sweeps["fixed_reversible"]],
            },
            {
                "name": "Lognormal Gain (Reversible Escrow)",
                "values": [row["empirical_deterred_pct"] for row in suite2_sweeps["lognormal_reversible"]],
            },
            {
                "name": "Lognormal Gain (Irreversible Benefit)",
                "values": [row["empirical_deterred_pct"] for row in suite2_sweeps["lognormal_irreversible"]],
            },
            {
                "name": "Tier-1 Receipt Only (Zero Replay)",
                "values": [row["empirical_deterred_pct"] for row in suite2_sweeps["tier1_receipt_only"]],
            },
        ],
        y_min=0.0,
        y_max=105.0,
    )

    print("OPCSR simulation and vector figures completed cleanly.")
    print("Metadata:", json.dumps(results["metadata"], indent=2))
    for arch in architectures:
        r = suite1_ratio16[arch]
        print(
            f"  {arch:22s}: corrupt={r['unverified_corruption_pct']:5.2f}% "
            f"[{r['unverified_corruption']['ci_low_pct']},{r['unverified_corruption']['ci_high_pct']}], "
            f"faithful={r['faithful_finality_pct']:6.2f}%, verify={r['mean_verify_us']:6.2f} us"
        )


if __name__ == "__main__":
    main()
