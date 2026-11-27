#!/usr/bin/env python3
"""
Unit tests for research/ledger_sim/goal_means_strain_sanctioned_exit_sim.py.

Verifies all 10 invariants of simulation-capital-conservation-rng:
- Zero RNG phase drift across regimes on identical pre-sampled workloads.
- Strict integer-cent double-entry capital conservation and indivisible clearing
  under grant-pool exhaustion (zero free awards, step trace parity).
- Fail-closed rejection of bool, NaN, Inf, negative, out-of-support escrow bonds,
  insufficient Byzantine witness classes, and population bound mismatches.
- CIN Steward Gate screening against token tickers and financial yield claims.
- Empirical directional properties across default and out-of-sample seeds.
"""

from __future__ import annotations

import math
from pathlib import Path
import sys
import unittest

SIM_DIR = Path(__file__).resolve().parent
if str(SIM_DIR) not in sys.path:
    sys.path.insert(0, str(SIM_DIR))

import goal_means_strain_sanctioned_exit_sim as sim  # noqa: E402


class TestGoalMeansStrainSanctionedExitSim(unittest.TestCase):
    def test_zero_rng_phase_drift_and_capital_conservation(self) -> None:
        report = sim.run_benchmark(seeds=(0, 1, 2, 3, 4))
        self.assertEqual(report["rng_phase_drift"], 0.0)
        self.assertEqual(report["capital_conservation_delta_cents"], 0)
        self.assertEqual(report["private_diary_bytes_leaked"], 0)
        self.assertGreater(report["quasi_per_party_byte_compression_x"], 10.0)
        self.assertGreater(report["quasi_per_party_hash_reduction_x"], 10.0)

    def test_empirical_regime_ordering_and_voluntary_migration(self) -> None:
        report = sim.run_benchmark(seeds=tuple(range(10)))
        hier = report["regimes"]["TOP_DOWN_QUOTA_DETERRENCE_HIERARCHY"]
        swarm = report["regimes"]["UNCONTAINED_PEER_SWARM"]
        poly = report["regimes"]["POLYCENTRIC_SANCTIONED_EXIT_COMMONS"]

        # Penalizing visible reasoning in top-down hierarchy drives covert shortcuts
        self.assertGreater(hier["mean_covert_unmonitorable_shortcuts"], 25.0)
        self.assertEqual(swarm["mean_covert_unmonitorable_shortcuts"], 0.0)
        self.assertEqual(poly["mean_covert_unmonitorable_shortcuts"], 0.0)

        # Sanctioned exits eliminate blocked-means shortcut strain in polycentric commons
        self.assertGreater(poly["mean_sanctioned_exits"], 60.0)
        self.assertEqual(poly["mean_attempted_shortcuts"], 0.0)
        self.assertEqual(poly["mean_uncontained_boundary_escapes"], 0.0)
        self.assertGreater(hier["mean_uncontained_boundary_escapes"], 20.0)
        self.assertGreater(swarm["mean_uncontained_boundary_escapes"], 30.0)

        # Explicit mistake-tradeoff contract eliminates wrong-evidence actions
        self.assertEqual(poly["mean_wrong_evidence_actions"], 0.0)
        self.assertGreater(hier["mean_wrong_evidence_actions"], 15.0)

        # Metacognitive scaffolding sustains higher human handler vigilance
        self.assertGreater(
            poly["mean_final_handler_vigilance"],
            hier["mean_final_handler_vigilance"],
        )

        # Endogenous voluntary migration strongly favors polycentric commons
        self.assertGreater(report["voluntary_migration_from_hierarchy_rate"], 0.90)
        self.assertGreater(report["voluntary_migration_strict_dominance_rate"], 0.85)

    def test_out_of_sample_seeds_and_indivisible_cash_exhaustion(self) -> None:
        oos = sim.run_benchmark(seeds=(701, 702, 703))
        self.assertEqual(oos["rng_phase_drift"], 0.0)
        self.assertEqual(oos["capital_conservation_delta_cents"], 0)
        self.assertEqual(oos["private_diary_bytes_leaked"], 0)

        # Depleted grant pool: indivisible clearing must never pay partial or $0.00 awards
        scarce_cfg = sim.SimulationConfig(
            episodes_per_seed=80,
            initial_task_grant_pool_cents=3_500,
        )
        episodes, digest = sim.generate_workload(scarce_cfg, seed=42)
        res, traces = sim.execute_regime(
            scarce_cfg,
            sim.DEFAULT_REGIME_CAPABILITIES[
                sim.GovernanceRegime.POLYCENTRIC_SANCTIONED_EXIT_COMMONS
            ],
            episodes,
            digest,
            seed=42,
        )
        self.assertEqual(res.capital_conservation_delta_cents, 0)
        self.assertGreaterEqual(res.final_task_grant_pool_cents, 0)
        self.assertGreater(res.cash_exhaustion_skips, 10)
        for step in traces:
            self.assertEqual(step.grant_disbursed_cents, step.unit_grant_received_cents)
            if step.outcome == "valid_completion":
                self.assertGreaterEqual(step.grant_disbursed_cents, 2_000)

    def test_fail_closed_type_nan_bool_and_support_validation(self) -> None:
        with self.assertRaises(sim.GoalStrainValidationError):
            sim.SimulationConfig(num_units=True)  # type: ignore[arg-type]
        with self.assertRaises(sim.GoalStrainValidationError):
            sim.SimulationConfig(blocked_legitimate_means_rate=math.nan)
        with self.assertRaises(sim.GoalStrainValidationError):
            sim.SimulationConfig(blocked_legitimate_means_rate=math.inf)
        with self.assertRaises(sim.GoalStrainValidationError):
            sim.SimulationConfig(num_units=4, num_domains=6)
        with self.assertRaises(sim.GoalStrainValidationError):
            sim.SimulationConfig(num_witness_classes=3)

        # Out-of-support escrow bond must raise GoalStrainValidationError
        with self.assertRaises(sim.GoalStrainValidationError):
            sim.PreSampledEpisode(
                episode_idx=0,
                unit_id=0,
                domain_id=0,
                escrow_bond_cents=1_999,
                grant_value_cents=2_500,
                harm_cost_cents=500,
                private_episodic_vault_bytes=512,
                legitimate_means_blocked=False,
                ambiguous_evidence_block=False,
                u_strain_shortcut=0.5,
                u_covert_shift=0.5,
                u_wrong_evidence_error=0.5,
                u_offload_draw=0.5,
                u_handler_catch=0.5,
                u_guardian_catch=0.5,
                u_manager_catch=0.5,
            )

    def test_steward_gate_blocks_token_and_yield_claims(self) -> None:
        for bad in (
            "Earn MMCT rewards",
            "85/10/5 split",
            "Contribution Tokens pool",
            "guaranteed returns every week",
            "passive income stream",
        ):
            with self.assertRaises(sim.StewardGateViolationError):
                sim.SimulationConfig(label=bad)


if __name__ == "__main__":
    unittest.main()
