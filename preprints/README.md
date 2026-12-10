# Open Reproducible Preprints (CIN)

Each directory below contains a complete, self-contained technical preprint package (arXiv-ready LaTeX source, pre-compiled `.bbl` + verified bibliography, zero-dependency Python benchmark, reproducible JSON outputs, vector PDF figures, and compiled manuscript PDF).

Every package passes `100/100` static arXiv moderation, statistical-interval (exact two-sided 95% Wilson & continuous CIs), and leak-firewall verification.

## Published Packages

- **`CIN-Unified-Technical-Thesis` (`cin_technical_thesis`):** Canonical 24-page LaTeX/TikZ monograph (`main.tex`, `main.bbl`, `references.bib`, `generate_figures.py`, vector PDF figures, and `cin_technical_thesis.pdf` — Zenodo Concept DOI [`10.5281/zenodo.24560617`](https://doi.org/10.5281/zenodo.24560617)).
- **`CIN-Thesis-Empirical` (`cin_sovereign_agent_systems`):** LaTeX source (`main.tex`, `main.bbl`, `references.bib`), zero-dependency Python benchmark (`python preprints/cin_sovereign_agent_systems/experiment.py`), JSON outputs, vector PDF figures, and compiled manuscript (`cin_sovereign_agent_systems.pdf`).
- **`CIN-Philosophy-Political-Economy` (`cin_mortal_demurrage_philosophy`):** Philosophy & political-economy monograph (`main.tex`, `main.bbl`, `references.bib`, and compiled PDF `cin_mortal_demurrage_philosophy.pdf` — targeted for Zenodo / PhilArchive / SSRN).
- **`CIN-Post-Monetary-Local-Software` (`cin_post_monetary_local_software`):** Refractive software mediation, functional authority, non-executable shared data layers, and network-measured trust (`main.tex`, `main.bbl`, `references.bib`, `python preprints/cin_post_monetary_local_software/experiment.py`, JSON outputs, and compiled PDF `cin_post_monetary_local_software.pdf` — Zenodo DOI [`10.5281/zenodo.24725856`](https://doi.org/10.5281/zenodo.24725856), Concept DOI [`10.5281/zenodo.24571818`](https://doi.org/10.5281/zenodo.24571818)).
- **`CIN-Sampled-Replay-Auditing` (`cin_sampled_replay_auditing`):** Proof-carrying receipts, VRF sampled deterministic replay, Becker stake thresholds, and $\lceil \log_2 T \rceil$ Merkle bisection (`main.tex`, `main.bbl`, `references.bib`, `python preprints/cin_sampled_replay_auditing/experiment.py`, JSON outputs, vector PDF figures, and compiled PDF `cin_sampled_replay_auditing.pdf` — Zenodo DOI [`10.5281/zenodo.24710287`](https://doi.org/10.5281/zenodo.24710287)).
- **`CIN-Decentralized-Criticality` (`cin_decentralized_criticality`):** Jagged substrate survival, biological/scientific coordination isomorphisms, and Kinouchi-Copelli / Levina excitable-network criticality under expiring capability leases (`python preprints/cin_decentralized_criticality/experiment.py`, JSON outputs, vector PDF figures, and `cin_decentralized_criticality.pdf` — Zenodo DOI [`10.5281/zenodo.24718495`](https://doi.org/10.5281/zenodo.24718495)).
- **`Oversight-Horizon-Tripwires` (`oversight_horizon_tripwires`):** Multi-clock oversight-gap tripwires, endogenous verifier skill-atrophy dynamics, five-layer custody, and 2026-2035 threshold-crossing windows (`main.tex`, `main.bbl`, `references.bib`, `python preprints/oversight_horizon_tripwires/experiment.py`, JSON outputs, vector PDF figures, and `oversight_horizon_tripwires.pdf` — Zenodo DOI [`10.5281/zenodo.24735162`](https://doi.org/10.5281/zenodo.24735162)).
- **`M03` (`m03_uncertainty_inversion_gate`):** LaTeX source (`main.tex`, `main.bbl`, `references.bib`), zero-dependency Python benchmark (`python preprints/m03_uncertainty_inversion_gate/experiment.py`), JSON outputs, vector PDF figures, and compiled manuscript (`m03_uncertainty_inversion_gate.pdf`).
- **`M05` (`m05_digital_footprint_reclamation`):** LaTeX source (`main.tex`, `main.bbl`, `references.bib`), zero-dependency Python benchmark (`python preprints/m05_digital_footprint_reclamation/experiment.py`), JSON outputs, vector PDF figures, and compiled manuscript (`m05_digital_footprint_reclamation.pdf`).
- **`M10` (`m10_second_internet_quic_fabric`):** LaTeX source (`main.tex`, `main.bbl`, `references.bib`), zero-dependency Python benchmark (`python preprints/m10_second_internet_quic_fabric/experiment.py`), JSON outputs, vector PDF figures, and compiled manuscript (`m10_second_internet_quic_fabric.pdf`).
- **`CIN-Sampled-Replay-Auditing` (`m15_pcc_sampled_replay`):** Proof-carrying receipts, VRF sampled deterministic replay, Becker stake thresholds, and $\lceil \log_2 T \rceil$ Merkle bisection (`main.tex`, `main.bbl`, `references.bib`, `python preprints/m15_pcc_sampled_replay/experiment.py`, JSON outputs, vector PDF figures, and compiled PDF `m15_pcc_sampled_replay.pdf` — Zenodo DOI [`10.5281/zenodo.24710287`](https://doi.org/10.5281/zenodo.24710287)).
- **`M16` (`m16_anti_steganography_gateways`):** LaTeX source (`main.tex`, `main.bbl`, `references.bib`), zero-dependency Python benchmark (`python preprints/m16_anti_steganography_gateways/experiment.py`), JSON outputs, vector PDF figures, and compiled manuscript (`m16_anti_steganography_gateways.pdf`).
- **`M19` (`m19_lineage_preserving_compaction`):** LaTeX source (`main.tex`, `main.bbl`, `references.bib`), zero-dependency Python benchmark (`python preprints/m19_lineage_preserving_compaction/experiment.py`), JSON outputs, vector PDF figures, and compiled manuscript (`m19_lineage_preserving_compaction.pdf`).
- **`M23` (`m23_counterfactual_harm_rlvr`):** LaTeX source (`main.tex`, `main.bbl`, `references.bib`), zero-dependency Python benchmark (`python preprints/m23_counterfactual_harm_rlvr/experiment.py`), JSON outputs, vector PDF figures, and compiled manuscript (`m23_counterfactual_harm_rlvr.pdf`).
- **`M24` (`m24_cross_substrate_auditors`):** LaTeX source (`main.tex`, `main.bbl`, `references.bib`), zero-dependency Python benchmark (`python preprints/m24_cross_substrate_auditors/experiment.py`), JSON outputs, vector PDF figures, and compiled manuscript (`m24_cross_substrate_auditors.pdf`).
- **`M43` (`m43_fluid_division_of_labour`):** LaTeX source (`main.tex`, `main.bbl`, `references.bib`), zero-dependency Python benchmark (`python preprints/m43_fluid_division_of_labour/experiment.py`), JSON outputs, vector PDF figures, and compiled manuscript (`m43_fluid_division_of_labour.pdf`).

## Reproducing Results

From the repository root (Python 3.10+, zero external packages required):

```bash
python preprints/cin_sovereign_agent_systems/experiment.py
python preprints/cin_post_monetary_local_software/experiment.py
python preprints/cin_sampled_replay_auditing/experiment.py
python preprints/cin_decentralized_criticality/experiment.py
python preprints/oversight_horizon_tripwires/experiment.py
python preprints/m03_uncertainty_inversion_gate/experiment.py
python preprints/m05_digital_footprint_reclamation/experiment.py
python preprints/m10_second_internet_quic_fabric/experiment.py
python preprints/m15_pcc_sampled_replay/experiment.py
python preprints/m16_anti_steganography_gateways/experiment.py
python preprints/m19_lineage_preserving_compaction/experiment.py
python preprints/m23_counterfactual_harm_rlvr/experiment.py
python preprints/m24_cross_substrate_auditors/experiment.py
python preprints/m43_fluid_division_of_labour/experiment.py
```
