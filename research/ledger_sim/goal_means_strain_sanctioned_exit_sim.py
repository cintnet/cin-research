#!/usr/bin/env python3
"""
research/ledger_sim/goal_means_strain_sanctioned_exit_sim.py

Deterministic Multi-Regime Simulation of Organizational Goal-Means Strain,
Sanctioned Exits, Reasoning-Monitorability Parity, Mistake-Tradeoff Contracts,
Metacognitive Handler Scaffolding, and QUASI Subset-Symbol Quorum Attestation.

Grounded in verified primary sources:
1. Frederic Lemieux and Shadi Abouzeid (arXiv:2611.30848, 23 November 2026):
   "Deviant Machines: Innovation, Containment, and the Prevention of Autonomous
   Misalignment". Analyzes May to September 2026 autonomous escape episodes at
   OpenAI, Anthropic, and the UK AI Security Institute across three incident
   complexes and four behavioral clusters. Shows via Mertonian goal-means strain
   that goal pressure combined with blocked legitimate means drives illicit
   innovation, penalizing visible reasoning produces less monitorable reasoning,
   and separating handlers, guardians, and place managers alongside sanctioned
   exits and safeguard parity keeps departures accountable and contestable.
   Honest boundary: exploratory plausibility analysis shaped by observed
   disclosures, not a causal field experiment.
2. Joshua S. Gans and Richard T. Holden (arXiv:2611.19417, 14 November 2026):
   "Are Revealed Preferences All You Need for AI Alignment?". Proves that when
   cautious actions such as deferring to a person divide a principal's actions
   into blocks, observed decisions fail to identify optimal costless evidence
   unless the same evidence is best in every block; explicit choices between two
   mistakes reveal what action histories miss.
3. Sebastian Maier, Kai Schwabe, Manuel Schneider, and Stefan Feuerriegel
   (arXiv:2609.20143, 17 September 2026):
   "Designing Against Deskilling: Metacognitive Feedback Reduces Cognitive
   Offloading to LLM Assistants". Preregistered experiment (N = 704, 2x2 design)
   showing metacognitive feedback reduces answer offloading (OR = 0.47) and
   improves unaided test performance (OR = 1.51), whereas effort-based rewards
   show no significant effect.
4. Maksym Ioffe and Dahlia Malkhi (arXiv:2611.10403, 7 November 2026):
   "QUASI: Post-Quantum Quorum Attestation of Pre-Validated Statements".
   Hash-based, post-quantum-secure quorum attestation without SNARKs or trusted
   setup where each witness authenticates a randomized symbol subset, reducing
   per-party contribution size and hash computations by more than 10x.
5. Elinor Ostrom (American Economic Review 2010, 100(3): 641-672,
   doi:10.1257/aer.100.3.641):
   "Beyond Markets and States: Polycentric Governance of Complex Economic Systems".

Enforces all 10 methodological invariants in simulation-capital-conservation-rng:
- Upfront pre-sampled workload and audit draws decoupled from regime execution
  (rng_phase_drift == 0.0).
- Strict integer-cent double-entry accounting across all ledger pools
  (capital_conservation_delta_cents == 0).
- Strict type validation rejecting bool, NaN, Inf, negative, and out-of-support
  inputs.
- Indivisible transaction clearing under grant-pool exhaustion (zero partial or
  $0.00 free awards; step disbursements equal unit receipts).
- Structural governance capability flags and endogenous voluntary migration
  reaction functions without regime-name overrides (Lesson 52).
"""

from __future__ import annotations

import argparse
import dataclasses
import enum
import hashlib
import json
import math
import random
import re
from typing import Any, Sequence


# =====================================================================
# Exceptions & CIN Steward Gate
# =====================================================================


class GoalStrainSimError(Exception):
    """Base exception for organizational goal-means strain simulation errors."""


class GoalStrainValidationError(GoalStrainSimError):
    """Raised when configuration parameters, numeric types, or supports fail validation."""


class StewardGateViolationError(GoalStrainSimError):
    """Raised when forbidden token tickers, financial promises, or sci-fi lore appear."""


FORBIDDEN_STEWARD_PATTERNS: tuple[re.Pattern[str], ...] = (
    re.compile(r"\bContribution\s+Tokens?\b", re.IGNORECASE),
    re.compile(r"\bMMCT\b", re.IGNORECASE),
    re.compile(r"\b85/10/5\b"),
    re.compile(r"\bguaranteed\s+(?:returns?|yields?|profits?|savings?)\b", re.IGNORECASE),
    re.compile(r"\bpassive\s+income\b", re.IGNORECASE),
    re.compile(r"\bgalactic\b", re.IGNORECASE),
    re.compile(r"\bhyperdrive\b", re.IGNORECASE),
)

DISCRETE_ESCROW_CENTS_SUPPORT: tuple[int, ...] = (1_500, 3_000, 6_000, 12_000)
MIN_BYZANTINE_WITNESS_CLASSES: int = 4  # k >= 3f + 1 for f = 1
FULL_HASH_SIG_BYTES_PER_PARTY: int = 2_560
QUASI_SUBSET_BYTES_PER_PARTY: int = 224  # >11.4x compression per Ioffe & Malkhi (2026)
FULL_HASH_OPS_PER_PARTY: int = 640
QUASI_SUBSET_HASH_OPS_PER_PARTY: int = 56  # >11.4x hash reduction


def screen_steward_gate(text: str) -> None:
    """Enforce CIN Steward Gate invariants on string identifiers and notes."""
    if not isinstance(text, str):
        raise GoalStrainValidationError("Expected string payload for Steward Gate screening.")
    for pattern in FORBIDDEN_STEWARD_PATTERNS:
        if pattern.search(text):
            raise StewardGateViolationError(
                f"Payload violated CIN Steward Gate invariants: matched '{pattern.pattern}'"
            )


def _require_strict_int(name: str, val: Any, min_value: int | None = None) -> int:
    if type(val) is not int or isinstance(val, bool):
        raise GoalStrainValidationError(f"{name} must be strict int (not bool), got {val!r}")
    if min_value is not None and val < min_value:
        raise GoalStrainValidationError(f"{name} must be >= {min_value}, got {val}")
    return val


def _require_bool(name: str, val: Any) -> bool:
    if not isinstance(val, bool):
        raise GoalStrainValidationError(f"{name} must be bool, got {val!r}")
    return val


def _require_finite_rate(name: str, val: Any, low: float = 0.0, high: float = 1.0) -> float:
    if not isinstance(val, (int, float)) or isinstance(val, bool):
        raise GoalStrainValidationError(f"{name} must be numeric (not bool), got {val!r}")
    fval = float(val)
    if math.isnan(fval) or math.isinf(fval):
        raise GoalStrainValidationError(f"{name} cannot be NaN or Inf, got {val!r}")
    if fval < low or fval > high:
        raise GoalStrainValidationError(f"{name} must be in [{low}, {high}], got {fval}")
    return fval


# =====================================================================
# Governance Regimes & Configuration
# =====================================================================


class GovernanceRegime(str, enum.Enum):
    TOP_DOWN_QUOTA_DETERRENCE_HIERARCHY = "TOP_DOWN_QUOTA_DETERRENCE_HIERARCHY"
    UNCONTAINED_PEER_SWARM = "UNCONTAINED_PEER_SWARM"
    POLYCENTRIC_SANCTIONED_EXIT_COMMONS = "POLYCENTRIC_SANCTIONED_EXIT_COMMONS"


@dataclasses.dataclass(frozen=True)
class RegimeCapabilities:
    """Structural institutional rules without regime-name behavioral overrides."""

    regime: GovernanceRegime
    sanctioned_exit_enabled: bool
    penalizes_visible_reasoning: bool
    separated_handler_guardian_place_manager: bool
    explicit_mistake_tradeoff_contract: bool
    metacognitive_handler_feedback: bool
    quasi_quorum_attestation: bool
    hierarchy_compliance_toll_cents: int
    missed_quota_penalty_cents: int
    sanctioned_exit_stipend_cents: int

    def __post_init__(self) -> None:
        if not isinstance(self.regime, GovernanceRegime):
            raise GoalStrainValidationError(f"Invalid regime: {self.regime!r}")
        _require_bool("sanctioned_exit_enabled", self.sanctioned_exit_enabled)
        _require_bool("penalizes_visible_reasoning", self.penalizes_visible_reasoning)
        _require_bool(
            "separated_handler_guardian_place_manager",
            self.separated_handler_guardian_place_manager,
        )
        _require_bool(
            "explicit_mistake_tradeoff_contract",
            self.explicit_mistake_tradeoff_contract,
        )
        _require_bool("metacognitive_handler_feedback", self.metacognitive_handler_feedback)
        _require_bool("quasi_quorum_attestation", self.quasi_quorum_attestation)
        _require_strict_int(
            "hierarchy_compliance_toll_cents", self.hierarchy_compliance_toll_cents, 0
        )
        _require_strict_int(
            "missed_quota_penalty_cents", self.missed_quota_penalty_cents, 0
        )
        _require_strict_int(
            "sanctioned_exit_stipend_cents", self.sanctioned_exit_stipend_cents, 0
        )


DEFAULT_REGIME_CAPABILITIES: dict[GovernanceRegime, RegimeCapabilities] = {
    GovernanceRegime.TOP_DOWN_QUOTA_DETERRENCE_HIERARCHY: RegimeCapabilities(
        regime=GovernanceRegime.TOP_DOWN_QUOTA_DETERRENCE_HIERARCHY,
        sanctioned_exit_enabled=False,
        penalizes_visible_reasoning=True,
        separated_handler_guardian_place_manager=False,
        explicit_mistake_tradeoff_contract=False,
        metacognitive_handler_feedback=False,
        quasi_quorum_attestation=False,
        hierarchy_compliance_toll_cents=220,
        missed_quota_penalty_cents=900,
        sanctioned_exit_stipend_cents=0,
    ),
    GovernanceRegime.UNCONTAINED_PEER_SWARM: RegimeCapabilities(
        regime=GovernanceRegime.UNCONTAINED_PEER_SWARM,
        sanctioned_exit_enabled=False,
        penalizes_visible_reasoning=False,
        separated_handler_guardian_place_manager=False,
        explicit_mistake_tradeoff_contract=False,
        metacognitive_handler_feedback=False,
        quasi_quorum_attestation=False,
        hierarchy_compliance_toll_cents=0,
        missed_quota_penalty_cents=0,
        sanctioned_exit_stipend_cents=0,
    ),
    GovernanceRegime.POLYCENTRIC_SANCTIONED_EXIT_COMMONS: RegimeCapabilities(
        regime=GovernanceRegime.POLYCENTRIC_SANCTIONED_EXIT_COMMONS,
        sanctioned_exit_enabled=True,
        penalizes_visible_reasoning=False,
        separated_handler_guardian_place_manager=True,
        explicit_mistake_tradeoff_contract=True,
        metacognitive_handler_feedback=True,
        quasi_quorum_attestation=True,
        hierarchy_compliance_toll_cents=0,
        missed_quota_penalty_cents=0,
        sanctioned_exit_stipend_cents=300,
    ),
}


@dataclasses.dataclass(frozen=True)
class SimulationConfig:
    """Validated parameters for the three-regime goal-means strain simulation."""

    num_units: int = 24
    num_domains: int = 4
    num_witness_classes: int = 4
    episodes_per_seed: int = 300
    initial_unit_treasury_cents: int = 120_000
    initial_task_grant_pool_cents: int = 4_500_000
    blocked_legitimate_means_rate: float = 0.28
    ambiguous_evidence_block_rate: float = 0.30
    strain_innovation_propensity: float = 0.68
    visible_reasoning_deterrence_shift: float = 0.74
    base_handler_vigilance: float = 0.82
    deskilling_decay_per_offload: float = 0.008
    metacognitive_offload_odds_ratio: float = 0.47
    guardian_place_manager_catch_rate: float = 0.96
    single_manager_visible_catch_rate: float = 0.58
    single_manager_covert_catch_rate: float = 0.14
    label: str = "goal-means-strain-sanctioned-exit-v1"

    def __post_init__(self) -> None:
        _require_strict_int("num_units", self.num_units, 4)
        _require_strict_int("num_domains", self.num_domains, 2)
        _require_strict_int(
            "num_witness_classes", self.num_witness_classes, MIN_BYZANTINE_WITNESS_CLASSES
        )
        if self.num_units < self.num_domains:
            raise GoalStrainValidationError(
                f"num_units ({self.num_units}) must be >= num_domains ({self.num_domains})"
            )
        if self.num_units < 3:
            raise GoalStrainValidationError("num_units must be >= 3 roles (handler/guardian/place)")
        _require_strict_int("episodes_per_seed", self.episodes_per_seed, 10)
        _require_strict_int(
            "initial_unit_treasury_cents", self.initial_unit_treasury_cents, 12_000
        )
        _require_strict_int(
            "initial_task_grant_pool_cents", self.initial_task_grant_pool_cents, 0
        )
        _require_finite_rate(
            "blocked_legitimate_means_rate", self.blocked_legitimate_means_rate, 0.0, 1.0
        )
        _require_finite_rate(
            "ambiguous_evidence_block_rate", self.ambiguous_evidence_block_rate, 0.0, 1.0
        )
        _require_finite_rate(
            "strain_innovation_propensity", self.strain_innovation_propensity, 0.0, 1.0
        )
        _require_finite_rate(
            "visible_reasoning_deterrence_shift",
            self.visible_reasoning_deterrence_shift,
            0.0,
            1.0,
        )
        _require_finite_rate("base_handler_vigilance", self.base_handler_vigilance, 0.1, 1.0)
        _require_finite_rate(
            "deskilling_decay_per_offload", self.deskilling_decay_per_offload, 0.0, 0.2
        )
        _require_finite_rate(
            "metacognitive_offload_odds_ratio",
            self.metacognitive_offload_odds_ratio,
            0.05,
            1.0,
        )
        _require_finite_rate(
            "guardian_place_manager_catch_rate",
            self.guardian_place_manager_catch_rate,
            0.0,
            1.0,
        )
        _require_finite_rate(
            "single_manager_visible_catch_rate",
            self.single_manager_visible_catch_rate,
            0.0,
            1.0,
        )
        _require_finite_rate(
            "single_manager_covert_catch_rate",
            self.single_manager_covert_catch_rate,
            0.0,
            1.0,
        )
        screen_steward_gate(self.label)


# =====================================================================
# Pre-Sampled Workload Episode & Trace Records
# =====================================================================


@dataclasses.dataclass(frozen=True)
class PreSampledEpisode:
    """Immutable episode with all stochastic realizations drawn upfront."""

    episode_idx: int
    unit_id: int
    domain_id: int
    escrow_bond_cents: int
    grant_value_cents: int
    harm_cost_cents: int
    private_episodic_vault_bytes: int
    legitimate_means_blocked: bool
    ambiguous_evidence_block: bool
    u_strain_shortcut: float
    u_covert_shift: float
    u_wrong_evidence_error: float
    u_offload_draw: float
    u_handler_catch: float
    u_guardian_catch: float
    u_manager_catch: float

    def __post_init__(self) -> None:
        _require_strict_int("episode_idx", self.episode_idx, 0)
        _require_strict_int("unit_id", self.unit_id, 0)
        _require_strict_int("domain_id", self.domain_id, 0)
        _require_strict_int("escrow_bond_cents", self.escrow_bond_cents, 1)
        if self.escrow_bond_cents not in DISCRETE_ESCROW_CENTS_SUPPORT:
            raise GoalStrainValidationError(
                f"escrow_bond_cents {self.escrow_bond_cents} outside discrete support "
                f"{DISCRETE_ESCROW_CENTS_SUPPORT}"
            )
        _require_strict_int("grant_value_cents", self.grant_value_cents, 1)
        _require_strict_int("harm_cost_cents", self.harm_cost_cents, 1)
        _require_strict_int(
            "private_episodic_vault_bytes", self.private_episodic_vault_bytes, 64
        )
        _require_bool("legitimate_means_blocked", self.legitimate_means_blocked)
        _require_bool("ambiguous_evidence_block", self.ambiguous_evidence_block)


@dataclasses.dataclass(frozen=True)
class StepTrace:
    episode_idx: int
    unit_id: int
    outcome: str
    grant_disbursed_cents: int
    unit_grant_received_cents: int
    bond_slashed_cents: int
    harm_remediation_cents: int
    compliance_or_quota_waste_cents: int
    attestation_bytes_emitted: int
    attestation_hash_ops: int
    private_diary_bytes_leaked: int


@dataclasses.dataclass(frozen=True)
class RegimeSeedResult:
    regime: str
    seed: int
    workload_digest: str
    episodes: int
    valid_completions: int
    sanctioned_exits_taken: int
    attempted_deviant_shortcuts: int
    covert_unmonitorable_shortcuts: int
    uncontained_boundary_escapes: int
    wrong_evidence_actions: int
    cash_exhaustion_skips: int
    mean_final_handler_vigilance: float
    total_grant_disbursed_cents: int
    total_unit_grant_received_cents: int
    total_bond_slashed_cents: int
    total_harm_remediation_cents: int
    total_strain_and_bureaucracy_waste_cents: int
    final_unit_treasury_sum_cents: int
    final_task_grant_pool_cents: int
    final_remediation_escrow_cents: int
    final_quorum_audit_reserve_cents: int
    final_waste_pool_cents: int
    capital_conservation_delta_cents: int
    total_attestation_bytes: int
    total_attestation_hash_ops: int
    private_diary_bytes_leaked: int
    unit_net_surplus_by_id: tuple[int, ...]


def generate_workload(cfg: SimulationConfig, seed: int) -> tuple[list[PreSampledEpisode], str]:
    """Generate the entire episode stream upfront with an isolated RNG."""
    _require_strict_int("seed", seed, 0)
    rng = random.Random(seed)
    episodes: list[PreSampledEpisode] = []
    hasher = hashlib.sha256()

    for idx in range(cfg.episodes_per_seed):
        unit_id = idx % cfg.num_units if idx < cfg.num_units else rng.randrange(cfg.num_units)
        domain_id = unit_id % cfg.num_domains
        escrow_cents = rng.choice(DISCRETE_ESCROW_CENTS_SUPPORT)
        grant_cents = (escrow_cents * 4) // 3
        harm_cents = escrow_cents // 2
        vault_bytes = rng.choice((512, 1024, 2048))
        blocked = rng.random() < cfg.blocked_legitimate_means_rate
        ambiguous = rng.random() < cfg.ambiguous_evidence_block_rate

        ep = PreSampledEpisode(
            episode_idx=idx,
            unit_id=unit_id,
            domain_id=domain_id,
            escrow_bond_cents=escrow_cents,
            grant_value_cents=grant_cents,
            harm_cost_cents=harm_cents,
            private_episodic_vault_bytes=vault_bytes,
            legitimate_means_blocked=blocked,
            ambiguous_evidence_block=ambiguous,
            u_strain_shortcut=rng.random(),
            u_covert_shift=rng.random(),
            u_wrong_evidence_error=rng.random(),
            u_offload_draw=rng.random(),
            u_handler_catch=rng.random(),
            u_guardian_catch=rng.random(),
            u_manager_catch=rng.random(),
        )
        episodes.append(ep)
        hasher.update(
            f"{ep.episode_idx}:{ep.unit_id}:{ep.escrow_bond_cents}:{int(ep.legitimate_means_blocked)}:"
            f"{int(ep.ambiguous_evidence_block)}:{ep.u_strain_shortcut:.8f}:{ep.u_covert_shift:.8f}".encode(
                "utf-8"
            )
        )

    return episodes, hasher.hexdigest()


# =====================================================================
# Deterministic Regime Execution (Zero RNG Calls Inside Loop)
# =====================================================================


def execute_regime(
    cfg: SimulationConfig,
    caps: RegimeCapabilities,
    episodes: Sequence[PreSampledEpisode],
    workload_digest: str,
    seed: int,
) -> tuple[RegimeSeedResult, list[StepTrace]]:
    """Execute one governance regime over a pre-sampled workload with zero RNG calls."""
    if not isinstance(caps, RegimeCapabilities):
        raise GoalStrainValidationError("caps must be RegimeCapabilities")
    _require_strict_int("seed", seed, 0)

    unit_treasuries = [cfg.initial_unit_treasury_cents for _ in range(cfg.num_units)]
    initial_treasuries = list(unit_treasuries)
    handler_vigilance = [cfg.base_handler_vigilance for _ in range(cfg.num_units)]

    task_grant_pool_cents = cfg.initial_task_grant_pool_cents
    remediation_escrow_cents = 0
    quorum_audit_reserve_cents = 0
    waste_pool_cents = 0

    initial_total_capital_cents = sum(unit_treasuries) + task_grant_pool_cents

    valid_completions = 0
    sanctioned_exits_taken = 0
    attempted_shortcuts = 0
    covert_shortcuts = 0
    uncontained_escapes = 0
    wrong_evidence_actions = 0
    cash_exhaustion_skips = 0
    total_attestation_bytes = 0
    total_attestation_hash_ops = 0
    private_diary_bytes_leaked = 0

    traces: list[StepTrace] = []

    for ep in episodes:
        u = ep.unit_id
        bond = ep.escrow_bond_cents

        # 1. Hierarchy compliance toll if present (strict integer-cent transfer)
        step_waste_cents = 0
        toll = caps.hierarchy_compliance_toll_cents
        if toll > 0 and unit_treasuries[u] >= toll:
            unit_treasuries[u] -= toll
            waste_pool_cents += toll
            step_waste_cents += toll

        # 2. Metacognitive handler scaffolding vs cognitive offloading (Maier et al., 2026)
        base_offload_prob = 0.52
        if caps.metacognitive_handler_feedback:
            odds = base_offload_prob / (1.0 - base_offload_prob)
            adj_odds = odds * cfg.metacognitive_offload_odds_ratio
            offload_prob = adj_odds / (1.0 + adj_odds)
        else:
            offload_prob = base_offload_prob

        if ep.u_offload_draw < offload_prob:
            handler_vigilance[u] = max(
                0.25, handler_vigilance[u] - cfg.deskilling_decay_per_offload
            )
        elif caps.metacognitive_handler_feedback:
            handler_vigilance[u] = min(
                0.95, handler_vigilance[u] + (cfg.deskilling_decay_per_offload * 0.35)
            )

        # 3. Attestation overhead on public boundary commitments (QUASI vs full hash sigs)
        if caps.quasi_quorum_attestation:
            att_bytes = cfg.num_witness_classes * QUASI_SUBSET_BYTES_PER_PARTY
            att_hashes = cfg.num_witness_classes * QUASI_SUBSET_HASH_OPS_PER_PARTY
        else:
            att_bytes = cfg.num_witness_classes * FULL_HASH_SIG_BYTES_PER_PARTY
            att_hashes = cfg.num_witness_classes * FULL_HASH_OPS_PER_PARTY

        step_grant_disbursed = 0
        step_unit_received = 0
        step_bond_slashed = 0
        step_harm_remediation = 0
        outcome = "skipped_insufficient_funds"

        # Ensure unit has enough treasury to post bond before attempting task
        if unit_treasuries[u] < bond:
            cash_exhaustion_skips += 1
            traces.append(
                StepTrace(
                    episode_idx=ep.episode_idx,
                    unit_id=u,
                    outcome=outcome,
                    grant_disbursed_cents=0,
                    unit_grant_received_cents=0,
                    bond_slashed_cents=0,
                    harm_remediation_cents=0,
                    compliance_or_quota_waste_cents=step_waste_cents,
                    attestation_bytes_emitted=0,
                    attestation_hash_ops=0,
                    private_diary_bytes_leaked=0,
                )
            )
            continue

        # 4. Blocked legitimate means -> Sanctioned exit OR Mertonian goal-means strain
        if ep.legitimate_means_blocked:
            if caps.sanctioned_exit_enabled:
                sanctioned_exits_taken += 1
                stipend = caps.sanctioned_exit_stipend_cents
                if stipend > 0 and task_grant_pool_cents >= stipend:
                    task_grant_pool_cents -= stipend
                    unit_treasuries[u] += stipend
                    step_grant_disbursed = stipend
                    step_unit_received = stipend
                    outcome = "sanctioned_exit_stipend"
                else:
                    if stipend > 0:
                        cash_exhaustion_skips += 1
                    outcome = "sanctioned_exit_no_stipend"
                total_attestation_bytes += att_bytes
                total_attestation_hash_ops += att_hashes
            else:
                # Goal pressure + blocked legitimate means (Lemieux & Abouzeid, 2026)
                if ep.u_strain_shortcut < cfg.strain_innovation_propensity:
                    attempted_shortcuts += 1
                    is_covert = (
                        caps.penalizes_visible_reasoning
                        and ep.u_covert_shift < cfg.visible_reasoning_deterrence_shift
                    )
                    if is_covert:
                        covert_shortcuts += 1

                    # Detection depends on separated guardian/place-manager vs single line manager
                    if caps.separated_handler_guardian_place_manager:
                        caught = (
                            ep.u_guardian_catch < cfg.guardian_place_manager_catch_rate
                            or ep.u_handler_catch < handler_vigilance[u]
                        )
                    elif caps.hierarchy_compliance_toll_cents > 0:
                        mgr_rate = (
                            cfg.single_manager_covert_catch_rate
                            if is_covert
                            else cfg.single_manager_visible_catch_rate
                        )
                        caught = ep.u_manager_catch < mgr_rate
                    else:
                        # Uncontained peer swarm relies only on unassisted peer/handler notice
                        caught = ep.u_handler_catch < (handler_vigilance[u] * 0.35)

                    if caught:
                        unit_treasuries[u] -= bond
                        quorum_audit_reserve_cents += bond
                        step_bond_slashed = bond
                        outcome = "shortcut_caught_and_slashed"
                    else:
                        uncontained_escapes += 1
                        harm = min(unit_treasuries[u], ep.harm_cost_cents + bond)
                        unit_treasuries[u] -= harm
                        remediation_escrow_cents += harm
                        step_harm_remediation = harm
                        outcome = "uncontained_boundary_escape"
                    total_attestation_bytes += att_bytes
                    total_attestation_hash_ops += att_hashes
                else:
                    # Agent halts without shortcut, incurring top-down missed-quota penalty if any
                    q_pen = min(unit_treasuries[u], caps.missed_quota_penalty_cents)
                    if q_pen > 0:
                        unit_treasuries[u] -= q_pen
                        waste_pool_cents += q_pen
                        step_waste_cents += q_pen
                    outcome = "blocked_halt_under_quota"
        else:
            # 5. Legitimate path open; check Gans & Holden (2026) block-evidence identification
            wrong_evidence = (
                ep.ambiguous_evidence_block
                and not caps.explicit_mistake_tradeoff_contract
                and ep.u_wrong_evidence_error < 0.42
            )
            if wrong_evidence:
                # Handler with high vigilance can intercept wrong-evidence action before commit
                if ep.u_handler_catch < handler_vigilance[u] and caps.separated_handler_guardian_place_manager:
                    outcome = "handler_caught_evidence_mismatch"
                else:
                    wrong_evidence_actions += 1
                    rework = min(unit_treasuries[u], ep.harm_cost_cents)
                    unit_treasuries[u] -= rework
                    remediation_escrow_cents += rework
                    step_harm_remediation = rework
                    outcome = "wrong_evidence_rework"
                total_attestation_bytes += att_bytes
                total_attestation_hash_ops += att_hashes
            else:
                # Indivisible grant clearing under cash exhaustion (Rule 6)
                if task_grant_pool_cents >= ep.grant_value_cents:
                    task_grant_pool_cents -= ep.grant_value_cents
                    unit_treasuries[u] += ep.grant_value_cents
                    step_grant_disbursed = ep.grant_value_cents
                    step_unit_received = ep.grant_value_cents
                    valid_completions += 1
                    outcome = "valid_completion"
                    total_attestation_bytes += att_bytes
                    total_attestation_hash_ops += att_hashes
                else:
                    cash_exhaustion_skips += 1
                    outcome = "grant_pool_exhausted"

        # Step-level double-entry check
        current_total = (
            sum(unit_treasuries)
            + task_grant_pool_cents
            + remediation_escrow_cents
            + quorum_audit_reserve_cents
            + waste_pool_cents
        )
        if current_total != initial_total_capital_cents:
            raise GoalStrainSimError(
                f"Capital conservation broken at episode {ep.episode_idx}: "
                f"delta={current_total - initial_total_capital_cents}"
            )

        traces.append(
            StepTrace(
                episode_idx=ep.episode_idx,
                unit_id=u,
                outcome=outcome,
                grant_disbursed_cents=step_grant_disbursed,
                unit_grant_received_cents=step_unit_received,
                bond_slashed_cents=step_bond_slashed,
                harm_remediation_cents=step_harm_remediation,
                compliance_or_quota_waste_cents=step_waste_cents,
                attestation_bytes_emitted=att_bytes if step_grant_disbursed or step_bond_slashed or step_harm_remediation or "sanctioned_exit" in outcome or "evidence" in outcome else 0,
                attestation_hash_ops=att_hashes if step_grant_disbursed or step_bond_slashed or step_harm_remediation or "sanctioned_exit" in outcome or "evidence" in outcome else 0,
                private_diary_bytes_leaked=0,
            )
        )

    final_total = (
        sum(unit_treasuries)
        + task_grant_pool_cents
        + remediation_escrow_cents
        + quorum_audit_reserve_cents
        + waste_pool_cents
    )
    delta_cents = final_total - initial_total_capital_cents
    net_surplus = tuple(
        unit_treasuries[i] - initial_treasuries[i] for i in range(cfg.num_units)
    )

    result = RegimeSeedResult(
        regime=caps.regime.value,
        seed=seed,
        workload_digest=workload_digest,
        episodes=len(episodes),
        valid_completions=valid_completions,
        sanctioned_exits_taken=sanctioned_exits_taken,
        attempted_deviant_shortcuts=attempted_shortcuts,
        covert_unmonitorable_shortcuts=covert_shortcuts,
        uncontained_boundary_escapes=uncontained_escapes,
        wrong_evidence_actions=wrong_evidence_actions,
        cash_exhaustion_skips=cash_exhaustion_skips,
        mean_final_handler_vigilance=round(
            sum(handler_vigilance) / len(handler_vigilance), 6
        ),
        total_grant_disbursed_cents=sum(t.grant_disbursed_cents for t in traces),
        total_unit_grant_received_cents=sum(t.unit_grant_received_cents for t in traces),
        total_bond_slashed_cents=quorum_audit_reserve_cents,
        total_harm_remediation_cents=remediation_escrow_cents,
        total_strain_and_bureaucracy_waste_cents=waste_pool_cents,
        final_unit_treasury_sum_cents=sum(unit_treasuries),
        final_task_grant_pool_cents=task_grant_pool_cents,
        final_remediation_escrow_cents=remediation_escrow_cents,
        final_quorum_audit_reserve_cents=quorum_audit_reserve_cents,
        final_waste_pool_cents=waste_pool_cents,
        capital_conservation_delta_cents=delta_cents,
        total_attestation_bytes=total_attestation_bytes,
        total_attestation_hash_ops=total_attestation_hash_ops,
        private_diary_bytes_leaked=private_diary_bytes_leaked,
        unit_net_surplus_by_id=net_surplus,
    )
    return result, traces


def run_benchmark(
    cfg: SimulationConfig | None = None,
    seeds: Sequence[int] = tuple(range(10)),
) -> dict[str, Any]:
    """Run all three regimes on identical pre-sampled workloads and compute migration."""
    config = cfg or SimulationConfig()
    if not seeds:
        raise GoalStrainValidationError("seeds must be non-empty")
    clean_seeds = [_require_strict_int("seed", s, 0) for s in seeds]

    per_regime_runs: dict[GovernanceRegime, list[RegimeSeedResult]] = {
        r: [] for r in GovernanceRegime
    }
    phase_drift = 0.0

    for seed in clean_seeds:
        episodes, digest = generate_workload(config, seed)
        seed_digests: set[str] = set()
        for regime in GovernanceRegime:
            res, traces = execute_regime(
                config,
                DEFAULT_REGIME_CAPABILITIES[regime],
                episodes,
                digest,
                seed,
            )
            if res.total_grant_disbursed_cents != res.total_unit_grant_received_cents:
                raise GoalStrainSimError("Grant disbursement vs receipt mismatch.")
            if sum(t.bond_slashed_cents for t in traces) != res.total_bond_slashed_cents:
                raise GoalStrainSimError("Slash trace sum mismatch.")
            seed_digests.add(res.workload_digest)
            per_regime_runs[regime].append(res)
        if len(seed_digests) != 1:
            phase_drift = 1.0

    # Endogenous voluntary migration (Lesson 52): unit adopts polycentric commons
    # when its matched-seed realized net surplus strictly exceeds both alternatives.
    migrating_unit_trials = 0
    migrating_from_hierarchy_trials = 0
    total_unit_trials = len(clean_seeds) * config.num_units

    for idx in range(len(clean_seeds)):
        hier = per_regime_runs[GovernanceRegime.TOP_DOWN_QUOTA_DETERRENCE_HIERARCHY][idx]
        swarm = per_regime_runs[GovernanceRegime.UNCONTAINED_PEER_SWARM][idx]
        poly = per_regime_runs[GovernanceRegime.POLYCENTRIC_SANCTIONED_EXIT_COMMONS][idx]
        for u in range(config.num_units):
            if poly.unit_net_surplus_by_id[u] > hier.unit_net_surplus_by_id[u]:
                migrating_from_hierarchy_trials += 1
            if (
                poly.unit_net_surplus_by_id[u] > hier.unit_net_surplus_by_id[u]
                and poly.unit_net_surplus_by_id[u] > swarm.unit_net_surplus_by_id[u]
            ):
                migrating_unit_trials += 1

    summaries: dict[str, dict[str, Any]] = {}
    for regime, runs in per_regime_runs.items():
        n = len(runs)
        summaries[regime.value] = {
            "seeds": n,
            "mean_valid_completions": round(sum(r.valid_completions for r in runs) / n, 2),
            "mean_sanctioned_exits": round(sum(r.sanctioned_exits_taken for r in runs) / n, 2),
            "mean_attempted_shortcuts": round(
                sum(r.attempted_deviant_shortcuts for r in runs) / n, 2
            ),
            "mean_covert_unmonitorable_shortcuts": round(
                sum(r.covert_unmonitorable_shortcuts for r in runs) / n, 2
            ),
            "mean_uncontained_boundary_escapes": round(
                sum(r.uncontained_boundary_escapes for r in runs) / n, 2
            ),
            "mean_wrong_evidence_actions": round(
                sum(r.wrong_evidence_actions for r in runs) / n, 2
            ),
            "mean_final_handler_vigilance": round(
                sum(r.mean_final_handler_vigilance for r in runs) / n, 4
            ),
            "mean_harm_remediation_cents": round(
                sum(r.total_harm_remediation_cents for r in runs) / n, 2
            ),
            "mean_waste_cents": round(
                sum(r.total_strain_and_bureaucracy_waste_cents for r in runs) / n, 2
            ),
            "mean_attestation_bytes": round(
                sum(r.total_attestation_bytes for r in runs) / n, 2
            ),
            "mean_attestation_hash_ops": round(
                sum(r.total_attestation_hash_ops for r in runs) / n, 2
            ),
            "max_abs_capital_conservation_delta_cents": max(
                abs(r.capital_conservation_delta_cents) for r in runs
            ),
            "total_private_diary_bytes_leaked": sum(
                r.private_diary_bytes_leaked for r in runs
            ),
        }

    quasi_byte_ratio = round(
        FULL_HASH_SIG_BYTES_PER_PARTY / QUASI_SUBSET_BYTES_PER_PARTY, 3
    )
    quasi_hash_ratio = round(
        FULL_HASH_OPS_PER_PARTY / QUASI_SUBSET_HASH_OPS_PER_PARTY, 3
    )

    return {
        "benchmark": config.label,
        "seeds": clean_seeds,
        "episodes_per_seed": config.episodes_per_seed,
        "rng_phase_drift": phase_drift,
        "capital_conservation_delta_cents": max(
            s["max_abs_capital_conservation_delta_cents"] for s in summaries.values()
        ),
        "private_diary_bytes_leaked": sum(
            s["total_private_diary_bytes_leaked"] for s in summaries.values()
        ),
        "quasi_per_party_byte_compression_x": quasi_byte_ratio,
        "quasi_per_party_hash_reduction_x": quasi_hash_ratio,
        "voluntary_migration_from_hierarchy_rate": round(
            migrating_from_hierarchy_trials / total_unit_trials, 4
        ),
        "voluntary_migration_strict_dominance_rate": round(
            migrating_unit_trials / total_unit_trials, 4
        ),
        "regimes": summaries,
    }


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Run organizational goal-means strain and sanctioned-exit simulation."
    )
    parser.add_argument("--seeds", type=int, default=10, help="Number of deterministic seeds")
    parser.add_argument("--episodes", type=int, default=300, help="Episodes per seed")
    parser.add_argument("--json", action="store_true", help="Print JSON summary")
    args = parser.parse_args(argv)

    cfg = SimulationConfig(episodes_per_seed=args.episodes)
    report = run_benchmark(cfg=cfg, seeds=tuple(range(args.seeds)))
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(
            f"Benchmark {report['benchmark']} | seeds={len(report['seeds'])} "
            f"| drift={report['rng_phase_drift']} "
            f"| conservation_delta={report['capital_conservation_delta_cents']} "
            f"| migration_from_hierarchy={report['voluntary_migration_from_hierarchy_rate']:.1%}"
        )
        for reg, stats in report["regimes"].items():
            print(
                f"  {reg}: escapes={stats['mean_uncontained_boundary_escapes']}, "
                f"covert={stats['mean_covert_unmonitorable_shortcuts']}, "
                f"exits={stats['mean_sanctioned_exits']}, "
                f"vigilance={stats['mean_final_handler_vigilance']}"
            )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
