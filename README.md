# Collective Intelligence Network — Open Research & Reproducible Benchmarks (`cintnet/cin-research`)

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24560617.svg)](https://doi.org/10.5281/zenodo.24560617)

Canonical technical monograph, arXiv-ready empirical systems papers, deterministic multi-agent red-team and clearing wind tunnels, 43-lab alignment dossiers, 30-authority sovereign governance papers, and the 348-organisation Institutional Atlas from the [Collective Intelligence Network](https://cintnet.org).

## Start Here

| Artifact | Format | Description |
| :--- | :--- | :--- |
| **Unified Technical Thesis (v2.0)** | [`CIN-TECHNICAL-THESIS.md`](knowledge/CIN-TECHNICAL-THESIS.md) · [`PDF`](knowledge/CIN-TECHNICAL-THESIS.pdf) · [`LaTeX`](preprints/cin_technical_thesis/) | Complete 24-page five-layer architecture specification with vector TikZ stack diagrams, local malleable software, `OPCSR` sampled replay, `FP-PDIC` clearing, symmetric capability-indexed reciprocity, and unsolved problems. |
| **arXiv Empirical Systems Paper** | [`preprints/cin_sovereign_agent_systems/`](preprints/cin_sovereign_agent_systems/) · [`PDF`](preprints/cin_sovereign_agent_systems/cin_sovereign_agent_systems.pdf) | Focused 13-page `cs.MA` / `cs.CR` empirical paper + arXiv `.tar.gz` bundle + zero-dependency 4-suite benchmark (`experiment.py`). |
| **Philosophy & Political Economy Paper** | [`preprints/cin_mortal_demurrage_philosophy/`](preprints/cin_mortal_demurrage_philosophy/) · [`PDF`](knowledge/CIN-PHILOSOPHY-MORTAL-DEMURRAGE-TRUST.pdf) | *Mortal Computation, Decaying Claims, and Asymmetric Transparency* — unifying Hinton, Gesell/Keynes demurrage, Friston, and Ostrom under Finite Stewardship. |
| **Local Software, Data Layers & Trust Paper** | [`preprints/cin_post_monetary_local_software/`](preprints/cin_post_monetary_local_software/) · [`PDF`](knowledge/CIN-POST-MONETARY-LOCAL-SOFTWARE-TRUST.pdf) · [`DOI`](https://doi.org/10.5281/zenodo.24725856) | *Local Malleable Software, Non-Executable Data Layers, and Network-Measured Trust* (v3.0) — refractive software mediation, individual functional authority, local malleable software over a shared non-executable data layer, and network-measured clearing (`experiment.py`). |
| **Sampled Replay Auditing Paper** | [`preprints/cin_sampled_replay_auditing/`](preprints/cin_sampled_replay_auditing/) · [`PDF`](knowledge/CIN-SAMPLED-REPLAY-AUDITING.pdf) · [`DOI`](https://doi.org/10.5281/zenodo.24710287) | *Auditing Agent Work Through Sampled Deterministic Replay* (v1.0) — proof-carrying receipts, VRF sampled deterministic replay, Becker stake deterrence, and $\lceil \log_2 T \rceil$ Merkle bisection (`experiment.py`). |
| **Decentralized Criticality & Survival Paper** | [`preprints/cin_decentralized_criticality/`](preprints/cin_decentralized_criticality/) · [`PDF`](knowledge/CIN-DECENTRALIZED-CRITICALITY-SURVIVAL.pdf) · [`DOI`](https://doi.org/10.5281/zenodo.24718495) | *Jagged Substrates, Polycentric Coordination, and the Criticality of Intelligence* (v1.0) — algorithmic monoculture vs. open bounded networks, living-world coordination, and excitable-network criticality (`experiment.py`). |
| **Oversight-Horizon Tripwires & Transitions Paper** | [`preprints/oversight_horizon_tripwires/`](preprints/oversight_horizon_tripwires/) · [`PDF`](knowledge/OVERSIGHT-HORIZON-TRIPWIRES.pdf) · [`DOI`](https://doi.org/10.5281/zenodo.24735162) | *When Autonomous Horizons Outrun Human Clocks* (v1.0) — multi-clock oversight-gap bounds, verifier skill-atrophy proof, five-layer sovereign custody, and 2026–2035 probabilistic threshold windows (`experiment.py`). |
| **Additional Reproducible Preprints** | [`preprints/`](preprints/README.md) | Standalone reproducible technical preprints covering conformal uncertainty gates, QUIC agent transport, and fluid division of labour. |
| **Multi-Agent Testnet & Simulations** | [`research/ledger_sim/`](research/ledger_sim/) | Deterministic simulation suite (`413` unit tests) verifying silicon/ledger red-teaming, supplier failover, capability leases, collusion detection, and zero-cent conservation. |
| **Lab & Sovereign Technical Dossiers** | [`knowledge/lab_papers/`](knowledge/lab_papers/README.md) · [`knowledge/sovereign_papers/`](knowledge/sovereign_papers/README.md) | Five-section convergence/deviation technical papers across flagship AI labs (`43`-lab overlay dataset) and `30` sovereign/multilateral authorities. |

## Quick Reproduction (Python 3.10+, Zero External Dependencies)

```bash
# Reproduce all 4 empirical benchmark suites & vector PDF figures for the systems paper
python preprints/cin_sovereign_agent_systems/experiment.py

# Run the full multi-agent ledger & red-team verification suite (413 tests)
python -m unittest discover -s research/ledger_sim -p "test_*.py" -v
```

## Repository Map

- `knowledge/CIN-TECHNICAL-THESIS.{md,pdf}` — Unified Technical Thesis (Version 1.0)
- `knowledge/BASE-THESIS.md` & `knowledge/foundations/` — Canonical foundation volumes (cybernetic agency, sensorium attestation & red-teaming)
- `preprints/` — Self-contained arXiv-ready LaTeX, BibTeX, Python experiments, JSON results, vector figures, and compiled PDFs
- `research/ledger_sim/` — Deterministic multi-agent verification harness and conservation tests
- `research/institutions/` — 348-organisation registry, 93-entity lab/safety overlays, and 30-authority sovereign matrix

## Licensing & Citation

- **Code & Benchmarks:** `Apache-2.0` (`LICENSE`)
- **Papers, Specifications & Datasets:** `CC-BY-4.0` (`LICENSE-DOCS`)
- **Citation Metadata:** See [`CITATION.cff`](CITATION.cff) and [`.zenodo.json`](.zenodo.json).
- **Web Edition & Interactive Benches:** [https://cintnet.org/technical-thesis/](https://cintnet.org/technical-thesis/) · [https://cintnet.org/labs/](https://cintnet.org/labs/)
