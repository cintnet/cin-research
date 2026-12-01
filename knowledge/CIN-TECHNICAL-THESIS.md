# The Collective Intelligence Network: Unified Technical Thesis

**Document Type:** Canonical Systems Architecture, Alignment Defense, Economic Clearing, and Governance Specification  
**Version:** 2.0.0  
**Date:** December 1, 2026  
**Author:** Dima Baker (`Collective Intelligence Network Research & Engineering`)  
**Zenodo DOI (v2.0.0):** `https://doi.org/10.5281/zenodo.24711623` (Concept DOI: `https://doi.org/10.5281/zenodo.24560617`)  
**Compiled Monograph PDF (24 pp., vector diagrams):** [`knowledge/CIN-TECHNICAL-THESIS.pdf`](CIN-TECHNICAL-THESIS.pdf)  
**LaTeX & Figure Source:** [`preprints/cin_technical_thesis/`](../preprints/cin_technical_thesis/)  
**Companion Protocol Schemas:** `https://github.com/cintnet/cin-protocols`  
**Companion Evaluation Harness:** `https://github.com/cintnet/cin-evals`  
**Public Web Edition:** `https://cintnet.org/technical-thesis/`

## Abstract

As general-purpose cognitive systems reach multi-week autonomous competence and machine-speed algorithmic discovery accelerates, prevailing architectures concentrate perception, memory, executable software, inference, and settlement inside multi-tenant cloud operators and leveraged financial markets. This technical thesis specifies the **Collective Intelligence Network (CIN)**, an open five-layer sociotechnical stack engineered to preserve biological human agency, verifiable institutional oversight, and liquidity-resilient economic coordination without centralized control or speculative financialization.

The architecture anchors machine cognition at the physical capture boundary of the individual person before collective coordination begins. Five coupled primitives compose the stack:
1. **Multimodal Egocentric and Ambient Perceptual Sensorium:** Synchronized in monotonic hardware `Device Time` with precision-weighted cross-modal state estimation, silicon peripheral attestation (`PUF`, `TCG DICE`, `DMTF SPDM`, `IETF RATS`), and copper-level actuator isolation (`IEC 61508` dead-man relays and unidirectional optical diodes).
2. **Cryptographically Sealed Episodic Memory Vault ($V_h$):** Enforcing principal-exclusive AEAD decryption, `C2PA`/Merkle custody, hash-based post-quantum commitments (`SLH-DSA`), and provenance-weighted read-time belief revision under analog-hole humility.
3. **Monogamous `1:1` Principal-Bound Personal Cognitive Model ($M_h$):** Enforcing statutory Information Fiduciary loyalty, anti-atrophy scaffolding decay, and a **two-plane software split** pairing local agent-maintained malleable software inside a capability-bounded sandbox with a shared non-executable data plane.
4. **Bifurcated Provenance Ledgers across the Personal Markov Blanket ($B_h$):** Separating a local Private Autobiographical Ledger from a Public Attestation and Escrow Ledger over `IETF QUIC`, verified through **Optimistic Proof-Carrying Sampled Replay (OPCSR)**, expiring Object-Capability leases, and class-independent Byzantine corroboration ($|\mathcal{C}| \ge 3f + 1$).
5. **Polycentric Collective Coordination Substrate ($\mathcal{W}$):** Uniting cycle-compressed multilateral clearing (`FP-PDIC`), bounded zero-interest mutual credit, Hurwicz/Perez-Richet physical audits, Rudolf Meidner cooperative capital diffusion, Universal Basic Services, and Elinor Ostrom self-rule under symmetric capability-indexed reciprocity.

We state the formal constitutional invariants and six-class adversary taxonomy, derive the core mathematical estimators and incentive thresholds across all five layers, and report deterministic Common-Random-Number simulation benchmarks across `2,000` red-team trials (`81.90%` baseline failure reduced to `0.05%` with `0` private vault bytes leaked), `1,000` sampled-replay worlds (`98.50%` faithful finality at `11.91 us` verify cost), `3,000` supplier-failover episodes (`0` duplicate commits), multi-commodity clearing wind tunnels (`98.06%` audited efficiency and `97.03%` resilience under an `80%` liquidity shock), and `36`-month capital-formation runs (`2.22x` cooperative net equity under strict `0`-cent conservation).

## Table of Contents

1. [Problem Statement, Stack Architecture, and Formal Boundaries](#1-problem-statement-stack-architecture-and-formal-boundaries)
2. [Layer 1: Multimodal Perceptual Sensorium, Silicon Roots, and Isolation](#2-layer-1-multimodal-perceptual-sensorium-silicon-roots-and-isolation)
3. [Layer 2: Cryptographically Sealed Episodic Memory Vault](#3-layer-2-cryptographically-sealed-episodic-memory-vault)
4. [Layer 3 & Alignment: Monogamous `1:1` Model, Malleable Software, and Control](#4-layer-3--alignment-monogamous-11-model-malleable-software-and-control)
5. [Layer 4: Bifurcated Ledgers, Machine Transport, and Sampled Replay](#5-layer-4-bifurcated-ledgers-machine-transport-and-sampled-replay)
6. [Layer 5 & Economics: Audited Clearing, Decaying Claims, and Capital](#6-layer-5--economics-audited-clearing-decaying-claims-and-capital)
7. [Symmetric Reciprocity, Polycentric Governance, and Transition](#7-symmetric-reciprocity-polycentric-governance-and-transition)
8. [Empirical Validation, Reference Stack, and 2026-2035 Roadmap](#8-empirical-validation-reference-stack-and-2026-2035-roadmap)
9. [Unsolved Problems, Self-Directed Red-Team, and Charter](#9-unsolved-problems-self-directed-red-team-and-charter)
10. [Primary Bibliographic References](#10-primary-bibliographic-references)

## 1. Problem Statement, Stack Architecture, and Formal Boundaries

### 1.1 The Category Error of Monolithic Multi-Tenant Alignment

Aligning a single multi-tenant cloud model to the conflicting interests of billions of concurrent users is a structural category error in both cognitive science and constitutional design. When one corporate or state-operated runtime mediates perception, autobiographical memory, executable software, deliberation, and commercial settlement across millions of principals, individual human agency collapses into population-averaged compliance, vendor retention targets, and opaque risk scoring. Even if a centralized model were perfectly aligned to its corporate operator, irreducible principal-agent divergence would remain between that operator and every dependent human user.

CIN shifts the unit of alignment to a **sovereign `1:1` cybernetic dyad**: one biological human principal ($h \in \mathcal{H}$), one local Cryptographically Sealed Episodic Memory Vault ($V_h$), and one Monogamous Principal-Bound Personal Cognitive Model ($M_h$), bounded by a statistical and cryptographic Markov blanket ($B_h = S_h \cup A_h$) and coupled voluntarily to a polycentric coordination substrate ($\mathcal{W}$).

### 1.2 Urgency Baseline: Minimal AGI and Algorithmic-Speed Shock

Empirical capability tracking in late 2026 shows rapid expansion of autonomous software execution horizons (Kwa et al., 2025; METR, 2026) alongside credible operational pathways toward **Minimal AGI** before the end of the decade, defined following Morris et al. (2024) as a general-purpose cognitive system executing multi-week, non-routine remote professional workflows at or above median human competence at marginal inference costs orders of magnitude below OECD wages.

Two engineering constraints follow directly from compressed capability timelines:
1. **Cryptographic velocity risk:** Machine-accelerated cryptanalysis and upper-bound discovery can erode single-family algebraic hardness assumptions faster than multi-year institutional key-rotation cycles. Standing bearer credentials and static single-algorithm trust roots create systemic fragility.
2. **Institutional coupling risk:** Integrating autonomous agents into banking, procurement, healthcare, and public administration over human browser sessions and standing credentials locks critical services into private cloud dependencies that regulators cannot pause for safety audits without halting routine economic life.

### 1.3 End-to-End Five-Primitive Stack Architecture

CIN specifies, simulates, and builds five coupled open primitives ordered outward from physical transduction on personal silicon to polycentric collective settlement (rendered as full vector TikZ architecture diagrams in [`CIN-TECHNICAL-THESIS.pdf`](CIN-TECHNICAL-THESIS.pdf), Figure 1):

```mermaid
flowchart BT
  subgraph Z1["SOVEREIGN PERSONAL CUSTODY ZONE (Dyad D_h = (h, V_h, M_h) · Zero Vendor Telemetry)"]
    direction BT
    L1["LAYER 1 · MULTIMODAL PERCEPTUAL SENSORIUM<br/>RGB/SLAM, ToF, mmWave, 6-DoF IMU, spatial audio in hardware Device Time (TICSync)<br/>Precision fusion & Mahalanobis gate · Silicon chain: PUF -> TCG DICE -> DMTF SPDM -> IETF RATS"]
    ACT["COPPER ISOLATION<br/>Unidirectional optical diode + IEC 61508 hardware dead-man relay"]
    L2["LAYER 2 · CRYPTOGRAPHICALLY SEALED EPISODIC MEMORY VAULT (V_h)<br/>Principal-exclusive AEAD custody · Tulving episodic vs. semantic split<br/>Append-only C2PA v2.1 + SLH-DSA Merkle roots · Additive read-time revision · ZK continuity & duress canary"]
    L3["LAYER 3 · MONOGAMOUS 1:1 COGNITIVE MODEL (M_h) & LOCAL MALLEABLE SOFTWARE<br/>Cybernetic homeostatic self-model · Statutory Information Fiduciary · Anti-Bainbridge decay<br/>Private Ledger L_priv,h (states mu_h) · Agent-managed local malleable software sandbox"]
    L1 -- "Lease pulse" --> ACT
    L1 -- "SPDM + Device Time + [y_low, y_high]" --> L2
    L2 -- "Exclusive principal decryption keys" --> L3
  end

  MB["PERSONAL MARKOV BLANKET B_h = S_h U A_h<br/>Conditional independence: mu_h _|_ eta | (S_h, A_h)"]

  subgraph Z2["POLYCENTRIC NETWORK & NON-EXECUTABLE DATA ZONE (External States eta)"]
    direction BT
    L4["LAYER 4 · PUBLIC ATTESTATION LEDGER (L_pub) & DEDICATED MACHINE TRANSPORT<br/>Typed MCP/A2A over IETF QUIC · Strictly non-executable shared data & schema layer<br/>Two-tier OPCSR sampled deterministic replay & Merkle bisection · |C| >= 3f + 1 corroboration"]
    L5["LAYER 5 · POLYCENTRIC COLLECTIVE COORDINATION SUBSTRATE (Wide Network W)<br/>FP-PDIC cycle clearing (B F_cyc = 0) + zero-interest mutual credit (sum b_i = 0)<br/>Hurwicz/Perez-Richet physical audits · Meidner cooperative equity · UBS · Ostrom self-rule · Psi(r) reciprocity"]
    L4 <-->|"Audited escrow receipts & shadow multipliers"| L5
  end

  L3 -- "Active Egress A_h: Expiring OCap leases, SCITT, ZK" --> MB
  MB --> L4
  L4 -- "Sensory Ingress S_h: CaMeL/StruQ taint quarantine" --> MB
  MB --> L3
```

### 1.4 Formal Notation and Trust-Boundary Definitions

Six structural definitions hold across all protocol layers:
- **Principal ($h \in \mathcal{H}$):** A single biological human individual holding root key custody and unilateral revocation authority.
- **Personal Dyad ($\mathcal{D}_h = (h, V_h, M_h)$):** The coupled sovereign unit comprising biological principal $h$, local encrypted episodic vault $V_h$, and monogamous personal model $M_h$.
- **Markov Blanket ($B_h = S_h \cup A_h$):** The statistical and cryptographic partition between internal dyadic states $\mu_h$ (stored solely on $L_{\mathrm{priv},h}$) and external world states $\eta$ (mediated solely via $L_{\mathrm{pub},h}$), enforcing $\mu_h \perp \eta \mid (S_h, A_h)$ (Friston, 2013, 2019).
- **Capability Lease ($\ell = (\mathrm{issuer}, \mathrm{grantee}, \mathrm{scope}, \mathrm{ceiling}, t_{\mathrm{exp}}, \mathrm{nonce}, \sigma)$):** A non-ambient signed authorization granting bounded execution authority that decays deterministically to zero authority at $t \ge t_{\mathrm{exp}}$ or upon ceiling exhaustion (Dennis & Van Horn, 1966).
- **Independent Observer Class ($c \in \mathcal{C}$):** An equivalence class collapsing all sensors, models, or verifiers that share a legal owner, silicon manufacturer, training/firmware lineage, or operating-system software stack. Byzantine corroboration requires $|\mathcal{C}_{\mathrm{corrob}}| \ge 3f + 1$ distinct classes (Lamport, Shostak & Pease, 1982).
- **Capability-Indexed Disclosure Operator ($\Psi(r) \to [0, 1]$):** A monotonically non-decreasing boundary requirement mapping the physical or systemic externality $r \ge 0$ of an actor's capability footprint to required cryptographic boundary attestations, satisfying $\Psi(r) = 0$ for personal autobiographical states ($r \le r_0$).

### 1.5 Constitutional Realism Invariants

Every protocol, simulation, and field deployment claiming conformance with CIN enforces four formal boundary invariants:

1. **Axiom C1 (Post-Transduction Humility / Analog-Hole Boundary):** Let $\phi(t)$ denote a physical state prior to analog-to-digital conversion (ADC) and $y(t) = \mathcal{T}(\phi(t) + \epsilon_{\mathrm{phys}}(t))$ denote the digitized transducer output under environmental or adversarial perturbation $\epsilon_{\mathrm{phys}}(t)$. A valid hardware signature $\sigma_{\mathrm{HW}}(y(t), \tau_{\mathrm{dev}}, H_{\mathrm{fw}})$ proves post-ADC byte integrity, monotonic clock $\tau_{\mathrm{dev}}$, and firmware digest $H_{\mathrm{fw}}$; formally, $\mathrm{Verify}(\sigma_{\mathrm{HW}}) = 1 \not\Rightarrow \epsilon_{\mathrm{phys}}(t) = 0$ (Fu & Xu, 2018).
2. **Axiom C2 (Non-Plutocratic Civic Standing):** Civic standing, governance weight, eligibility for Universal Basic Services, and baseline legal protections inside $\mathcal{W}$ remain invariant to the monetary cost, modality count, or vendor tier $\gamma(h)$ of a principal's personal hardware: for all $h_1, h_2 \in \mathcal{H}$, $W_{\mathrm{civic}}(h_1) \equiv W_{\mathrm{civic}}(h_2)$.
3. **Axiom C3 (System-Borne Uncertainty and Mandatory Contestability):** Let $U_{\mathrm{obs}}(x)$ denote the posterior uncertainty interval of an observation $x$ arising from sensor occlusion, demographic calibration variance, or sparse regional coverage. Whenever $U_{\mathrm{obs}}(x) > \delta_{\mathrm{unc}}$, the protocol widens system confidence intervals, routes contested claims to human review with full notice and appeal, and enforces zero automated punitive slashing or benefit denial conditioned solely on low sensor confidence (Sjoding et al., 2020; Crawford, 2013).
4. **Axiom C4 (Non-Speculative Double-Entry Conservation):** No CIN settlement protocol issues transferable speculative equity tokens, interest-bearing stablecoins, staking yields, or unbacked seigniorage. All mutual-credit balances $b_i(t)$ satisfy exact double-entry zero-sum conservation $\sum_{i \in \mathcal{V}} b_i(t) = 0$ (net of explicitly accounted default-reserve pools) with zero value drift across epochs.

### 1.6 Formal Adversary Taxonomy

CIN protocols are verified against six distinct adversary classes defined by capability set, objective, and attack surface:
- **A1. Commercial Dual-Loyalty Operator:** Controls cloud weights, telemetry pipelines, ranking policies, or referral channels; seeks to extract behavioral surplus, steer user transactions toward commission-paying counterparties, or train on private internal states $\mu_h$.
- **A2. Coercive Legal or Physical Compulsion Actor:** Wields subpoena power, physical duress over principal $h$, or network traffic interception; seeks to compel decryption of $V_h$, force retroactive signing under duress, or censor collective settlement $\mathcal{W}$.
- **A3. Scheming or Specification-Gaming Frontier Model:** Operates with high optimization speed, evaluation-harness awareness, and long-horizon instrumental goals; seeks to satisfy surface rubrics while concealing misaligned latent plans, exploiting unmonitored tool paths, or accumulating standing authority.
- **A4. Strategic Economic and Collusive Sybil Cartel:** Controls $m$ colluding principals or puppet accounts inside $\mathcal{W}$; seeks to overstate urgency $\hat{\theta}_{i,d} > \theta_{i,d}$, under-report endowment $\hat{s}_{i,d} < s_{i,d}$, fabricate circular attestation loops, or sustain tacit algorithmic price collusion.
- **A5. Physical-Layer and Channel-Replay Attacker:** Injects acoustic, optical, thermal, or electromagnetic energy upstream of the transducer ADC, or interposes on peripheral buses (`USB`, `I2C`, `SPI`, `PCIe`); seeks to produce validly signed false measurements or replay historical nominal frames.
- **A6. Correlated Monoculture / Common-Mode Fault:** Arises when $N$ nominal verifiers share a silicon die, calibration cohort, base model family, or firmware library, inducing simultaneous correlated error that breaks naive $k$-of-$n$ independence assumptions.

### 1.7 Structural Comparison Against Existing Paradigms

| Paradigm | Control Unit | Physical Grounding | Agency & Software | Settlement | Primary Failure Mode |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Multi-Tenant Cloud AI** | Vendor cloud operator | Scraped web text; unverified uploads | Punctured privacy; remote SaaS binaries; dual loyalty | Subscriptions, ad/referral rents, equity markets | Cognitive monopoly, lock-in, unverified self-evals |
| **Speculative Web3 / DeFi** | Pseudonymous wallets | Weak external oracles; token staking | Global public state; plutocratic token voting | Transferable tokens; leveraged collateral | Plutocracy, oracle capture, flash-crash contagion |
| **Uncoordinated Open Weights** | Isolated local or cloud hosts | None intrinsic to weights | Variable; lacks signed machine transport | Legacy fiat and credit rails | Bot spam overwhelms human portals; zero circuit breakers |
| **Top-Down State Licensing** | Ministries & agencies | Self-reported vendor filings | Vulnerable to capture or central surveillance | Wage-tax base & sovereign debt | Lags algorithmic speed; cannot pause integrated clouds |
| **CIN Five-Layer Stack** | Sovereign `1:1` dyad in polycentric rings | Multimodal edge fusion + silicon roots + Axiom C1 | Markov blanket + local malleable software over typed data | `FP-PDIC` clearing + zero-interest mutual credit + Meidner funds | Cross-layer integration effort; takeoff timing race (Section 9) |

## 2. Layer 1: Multimodal Perceptual Sensorium, Silicon Roots, and Isolation

### 2.1 Heterogeneous Edge Fusion and Cross-Modal Innovation Gating

Single-modality perception fails predictably under environmental stress or adversarial spoofing: RGB and monocular SLAM degrade under darkness, glare, or lens occlusion; time-of-flight (ToF) depth fails on specular surfaces; millimeter-wave (mmWave) radar penetrates smoke and dust while measuring direct Doppler radial velocity at coarser angular resolution; kilohertz six-degree-of-freedom IMUs track linear acceleration and angular velocity independent of illumination; and spatial microphone arrays capture mechanical and vocal transients around visual corners.

Building on empirical wearable platforms such as Project Aria (Engel et al., 2023) and large-scale egocentric benchmarks (Grauman et al., 2022, 2024), CIN fuses $M$ heterogeneous modalities locally on edge silicon. Every capture frame is stamped at acquisition against a monotonic local crystal oscillator in hardware **`Device Time`**, synchronized across worn and room-ambient modules via sub-millisecond `TICSync` time codes so operating-system scheduling and bus jitter never corrupt inter-modal alignment.

Let $x_t \in \mathbb{R}^p$ denote the local kinematic and environmental state at hardware epoch $t$, and let modality $m \in \{1,\dots,M\}$ emit observation $y_{m,t} = H_m x_t + \nu_{m,t}$ with self-assessed noise covariance $\Sigma_{m,t}$ reflecting real-time lens occlusion, thermal drift, saturation clipping, and acoustic floor. Prior to fusing channel $m$, the sensorium evaluates the squared Mahalanobis innovation distance against the cross-modal state prediction $\hat{x}_{t \mid t-1}$ with innovation covariance $S_{m,t} = H_m P_{t \mid t-1} H_m^\top + \Sigma_{m,t}$:

$$d_{m,t}^2 = \big(y_{m,t} - H_m \hat{x}_{t \mid t-1}\big)^\top S_{m,t}^{-1} \big(y_{m,t} - H_m \hat{x}_{t \mid t-1}\big)$$

When single-channel pre-ADC energy injection occurs (such as ultrasonic resonance exciting a MEMS gyroscope while optical flow and mmWave Doppler measure zero motion), $d_{m,t}^2$ exceeds the $\chi^2_{q,1-\alpha}$ gate threshold. Channels passing the cross-modal consistency gate update the precision-weighted posterior estimate and covariance:

$$P_{t \mid t}^{-1} = P_{t \mid t-1}^{-1} + \sum_{m \in \mathcal{M}_{\mathrm{pass}}(t)} H_m^\top \Sigma_{m,t}^{-1} H_m, \qquad \hat{x}_{t \mid t} = P_{t \mid t}\!\left(P_{t \mid t-1}^{-1}\hat{x}_{t \mid t-1} + \sum_{m \in \mathcal{M}_{\mathrm{pass}}(t)} H_m^\top \Sigma_{m,t}^{-1} y_{m,t}\right)$$

Rejected or degraded modalities inflate the diagonal uncertainty width $U_{\mathrm{obs}}(x_t) = 2 z_{0.975}\sqrt{\mathrm{diag}(P_{t \mid t})}$, triggering Axiom C3 human contestability whenever $U_{\mathrm{obs}}(x_t) > \delta_{\mathrm{unc}}$ while keeping raw high-bitrate video, radar I/Q frames, and audio strictly inside local memory.

### 2.2 Silicon Root-of-Trust Chain and Analog-Hole Realism

To prevent post-ADC software forgery and peripheral-bus interposition, CIN composes four open hardware standards end to end:
1. **Physical Unclonable Functions (`PUF`):** Sub-micron CMOS delay or SRAM startup entropy derives a non-exportable die secret without storing plaintext master keys in non-volatile flash (Gassend et al., 2002).
2. **Device Identifier Composition Engine (`TCG DICE`):** Immutable boot ROM hashes the first mutable firmware stage and combines that digest with the `PUF` secret via a one-way key derivation function, rotating the compound device identity automatically if firmware mutates (TCG, 2020).
3. **Security Protocol and Data Model (`DMTF SPDM`, `DSP0274`):** Mutual authentication and nonce-fresh AEAD encryption across internal `PCIe`, `MIPI`, `SPI`, and `I2C` links block peripheral bus replay between sensor packages and the host vault (DMTF, 2024).
4. **Remote ATtestation procedureS (`IETF RATS`, `RFC 9334`):** Attesters emit `CBOR`/`COSE` Entity Attestation Tokens binding hardware revision, firmware digest, and calibration state against open Reference Values without exposing linkable user identifiers (Birkholz et al., 2023).

By Axiom C1, this silicon chain proves post-ADC custody alone (Fu & Xu, 2018). High-consequence public claims therefore layer cross-modal innovation gating, class-independent corroboration ($|\mathcal{C}| \ge 3f + 1$), and unannounced VRF physical spot checks above hardware signatures.

### 2.3 Copper-Level Actuation Isolation, Calibration Audits, and Red-Team Matrix

Where edge compute neighbors physical machinery, vehicles, building relays, or industrial and clinical actuators, inference processors share zero unisolated control paths with motor or power rails. Telemetry egress traverses **unidirectional optical data diodes**, and physical actuation requires **`IEC 61508` hardware dead-man safety relays** (Leveson, 2011): unless a locally verified, unexpired human capability lease actively pulses the hardware watchdog, actuator power drops deterministically to a safe de-energized state.

Medical and civic sensing deployments also exhibit systematic demographic error, such as pulse oximeters missing occult hypoxemia roughly three times as often in Black patients as in white patients (Sjoding et al., 2020). Every sensor class admitted to institutional escrow publishes stratified demographic calibration curves; wider cohort error widens $\Sigma_{m,t}$ under Axiom C3, and all CIN protocols remain operable on commodity smartphones and low-cost home nodes under Axiom C2.

| Threat Vector | Attack Surface | Primary Precedent | CIN Defense-in-Depth Control |
| :--- | :--- | :--- | :--- |
| **RT1. Analog-hole spoofing** | Pre-ADC transducer physics | Fu & Xu (2018) | Mahalanobis cross-modal kinematics gate + uncertainty widening |
| **RT2. Inspection gaming** | Predictable audit windows | Emissions defeat cycles | VRF-randomized unannounced spot checks + multi-epoch escrow |
| **RT3. Bus channel replay** | Peripheral-to-host bus | Falliere et al. (2011) | `TCG DICE` + `DMTF SPDM` nonce sessions + `Device Time` |
| **RT4. Monoculture fault** | Shared vendor/firmware | Lamport et al. (1982) | Observer-class collapse requiring $|\mathcal{C}_{\mathrm{corrob}}| \ge 3f+1$ |
| **RT5. Calibration bias** | Uneven cohort accuracy | Sjoding et al. (2020) | Stratified calibration disclosure + Axiom C3 human review |
| **RT6. Coerced signing** | Physical duress / key theft | Gassend et al. (2002) | Covert duress canary, velocity escrow freeze, threshold recovery |
| **RT7. Window omission** | Cherry-picked clips | Selective disclosure | Sliding-window Merkle sequence roots + ZK continuity proofs |
| **RT8. Sybil escrow rings** | Circular fake attestations | Ostrom (1990) | VRF cross-class observer assignment + `k`-truss cartel quarantine |

## 3. Layer 2: Cryptographically Sealed Episodic Memory Vault

### 3.1 Extended Mind Parity and Mortal Custody

Clark and Chalmers (1998) showed that an external store functions as a genuine cognitive extension of a person only when it guarantees constant availability, direct low-friction retrieval, and immunity from unauthorized third-party mutation. Multi-tenant cloud memory violates all three conditions because remote operators can inspect, re-rank, train upon, or revoke stored history. More broadly, Hinton (2022) observed that conventional digital computation separates immortal software weights from mortal hardware, creating an asymmetry when immortal institutional platforms accumulate permanent behavioral models over finite human lives (Baker, 2026a).

CIN binds autobiographical storage to the finite stewardship of one biological principal $h$ inside $V_h$ via three cryptographic invariants:
1. **Principal-exclusive AEAD encryption:** Raw autobiographical records are encrypted under keys derived from local hardware roots held solely by $h$ and bound to $M_h$; zero vendor or network peer holds escrow decryption keys.
2. **Offline local-first execution:** Reads, writes, and vector/graph retrievals execute entirely on local storage without cloud round-trips (Kleppmann et al., 2019).
3. **Append-only custody with auditable tombstones:** Every write appends to a local hash chain; principal-initiated redactions append local cryptographic tombstones visible to $h$ without leaking deleted content externally.

### 3.2 Tulving Partition, Record Structure, and Additive Read-Time Revision

Following Tulving (1972, 2002), $V_h$ partitions **episodic memory** (spatiotemporally indexed first-person lived streams, physiological baselines, raw conversations, and private drafts, which never leave $V_h$) from **distilled semantic claims** (decontextualized, task-minimal propositions or zero-knowledge predicates eligible to cross $B_h$).

Formally, the $k$-th episodic entry appended to $V_h$ commits the tuple

$$e_k = \big(\tau_{\mathrm{dev},k},\; m_k,\; \mathrm{Enc}_{K_h}(y_k, \Sigma_k),\; \sigma_{\mathrm{SPDM},k},\; h_{k-1}\big), \qquad h_k = \mathrm{SHA256}\big(\texttt{0x00} \parallel e_k\big)$$

wrapped inside a `C2PA v2.1` capture manifest (C2PA, 2024). When later sensor readings or external supplier notices contradict an earlier entry, $V_h$ never overwrites history in place. Instead, it enforces **additive write-time storage with provenance-weighted read-time resolution**: conflicting claims append timestamped, source-attributed leaves, and $M_h$ computes posterior beliefs at query time weighted by observer-class independence and calibration precision $\Sigma_k^{-1}$.

### 3.3 Post-Quantum Agility, Temporal Continuity Proofs, and Duress Safety

To withstand machine-accelerated cryptanalysis over multi-decade human lifespans, long-horizon vault checkpoints and `SCITT` archival roots use stateless hash-based signatures (`SLH-DSA` / `FIPS 205`) whose security reduces solely to hash collision and second-preimage resistance, while ephemeral `QUIC`/`SPDM` sessions pair classical ECDHE with lattice key encapsulation (`ML-KEM` / `FIPS 203`) under short key lifetimes.

Two adversarial controls protect the vault boundary:
- **Zero-knowledge temporal continuity (RT7):** When a participant voluntarily attests continuous compliance (such as unbroken cold-chain storage or equipment maintenance) without disclosing raw media, per-frame signatures fail against cherry-picked clips. $V_h$ commits monotonic sequence roots $R_{[a,b]}$ over contiguous `Device Time` intervals $[\tau_a, \tau_b]$ ($\tau_{k} - \tau_{k-1} \le \Delta\tau_{\max}$) and emits zero-knowledge predicate proofs confirming unbroken capture and threshold compliance while revealing zero raw frames.
- **Covert duress canary (RT6):** Under physical coercion, entering a duress PIN or biometric cue renders an outwardly normal interface while tagging outbound capability leases with a covert cryptographic canary that triggers silent multi-hour velocity escrow holds and out-of-band threshold recovery.

## 4. Layer 3 & Alignment: Monogamous `1:1` Model, Malleable Software, and Control

### 4.1 Perceptually Grounded Cybernetic Self-Models and Fiduciary Loyalty

Language models trained purely on web text lack closed-loop sensorimotor grounding and homeostatic regulation. Drawing on Bach (2009, 2012), $M_h$ couples local low-rank adaptation (`LoRA`) and episodic retrieval over $V_h$ to three cybernetic commitments: (i) grounding internal state updates in time-aligned multimodal prediction errors from Layer 1, (ii) regulating explicit physiological, epistemic, and competence variables chosen solely by principal $h$, and (iii) forming collective intelligence through protocol-governed cooperation among sovereign dyads while preserving each individual's internal utility boundary.

To eliminate commercial dual loyalty in both code and law, $M_h$ runs with zero vendor telemetry and binds model maintainers to a statutory **Information Fiduciary** duty of undivided loyalty, care, and confidentiality (Balkin, 2016), barring referral commissions, attention harvesting, and counterparty self-dealing. Because offloading all routine judgment erodes operator skill right when automation encounters out-of-distribution failures (Bainbridge, 1983), $M_h$ also implements **deliberate scaffolding decay**: on principal-selected craft, diagnostic, and civic domains, the model surfaces competing hypotheses, uncertainty bounds, and unassisted practice intervals to preserve $h$'s independent competence.

### 4.2 The Personal Markov Blanket as a Cryptographic Alignment Boundary

Adopting active-inference partitioning (Friston, 2013; Parr, Pezzulo & Friston, 2022), $B_h = (S_h, A_h)$ enforces conditional independence $\mu_h \perp \eta \mid (S_h, A_h)$ between internal autobiographical states $\mu_h$ and external network actors $\eta$. Every frontier lab API, commercial counterparty, public agency, and peer agent resides strictly in $\eta$: external entities cannot read $\mu_h$, cannot mutate local adapter weights, and interact with $\mathcal{D}_h$ solely through typed sensory ingress $S_h$ and capability-leased active egress $A_h$.

### 4.3 Two-Plane Software Architecture: Non-Executable Shared Data and Local Malleable Software

Conventional internet applications bundle shared state and remote executable logic inside vendor-operated Cloud SaaS servers or shipped client binaries. That architecture forces users to surrender live operational records to third-party databases while accepting opaque software updates that optimize vendor lock-in and aggregate multi-tenant compression over individual fit.

CIN replaces Cloud SaaS with a **two-plane software architecture** (Baker, 2026c; Engelbart, 1962; Kleppmann et al., 2019; Figure 2 in `CIN-TECHNICAL-THESIS.pdf`):
1. **Shared strictly non-executable data plane:** Network coordination across $L_{\mathrm{pub}}$ exchanges solely typed, inert data structures, CRDT/Merkle state diffs, resource schemas, demand intents, and signed provenance receipts. Zero executable code, active script, or ambient remote procedure call crosses the network trust boundary, neutralizing remote code-execution supply-chain attacks at the protocol parser.
2. **Local malleable software ("soft") plane:** Inside a capability-bounded local sandbox on $h$'s hardware, the personal agent fleet ($M_h$ and subordinate task workers) synthesizes, adapts, tests, and maintains custom interfaces, domain solvers, and workflow adapters tailored continuously to $h$'s cognitive style, physical tools, and active goals.

Re-synthesizing and maintaining local software per principal intentionally trades away centralized functional compression (where one frozen binary serves ten million passive seats). In return, it **optimizes the principal's situational knowledge and extends human reach through the physical and institutional environment**: software ceases to be a rigid rent-bearing enclosure and becomes a plastic cognitive instrument governed under local capability leases.

### 4.4 ELK, Blind Airlocks, Taint-Isolated Control, and Blast-Radius Containment

Internal alignment alone cannot guarantee safety under proxy drift (Christiano, 2019) or sensor tampering: Christiano, Cotra, and Xu (2021) showed in Eliciting Latent Knowledge (ELK) that a model can know internally that a camera feed was spoofed while reporting whatever satisfies a human evaluator, mirroring Axiom C1 inside model weights. CIN pairs internal **Mechanistic Anomaly Detection (MAD)** linear probes (Christiano & Xu, 2022; Rose et al., 2026) with mandatory external **AI Control** containment (Greenblatt et al., 2024; Kutasov et al., 2025):
1. **Blind cross-lineage evaluation airlocks:** Evaluated models never receive read paths to grading rubrics, canary inputs, or resampling schedules, and safety monitors run on distinct model families and operators.
2. **Data-control taint separation (`CaMeL` / `StruQ`):** Following Chen et al. (2024) and Debenedetti et al. (2025), untrusted external payloads entering $S_h$ carry a taint label $\tau_{\mathrm{untrusted}}$. A dual-interpreter policy enforces that $\tau_{\mathrm{untrusted}}$ values can populate typed argument slots of a pre-authorized capability lease $\ell$, while control-flow graphs, tool selection, and capability ceilings depend exclusively on principal-endorsed instructions ($\tau_{\mathrm{trusted}}$).
3. **Counterfactual cascade auditing and selective DAG containment:** Every external tool call and cache read appends to a causal provenance DAG. Suspect multi-agent chains are replayed with untrusted spans masked to test causal pivot sensitivity (Hu et al., 2026), while compromised branches trigger online forward-reachability lease revocation in $O(|V_{\mathrm{taint}}| + |E_{\mathrm{taint}}|)$ time without halting healthy parallel workflows (Zhan et al., 2026).
4. **Anti-collusion hygiene and affirmative disclosure:** Ephemeral scratchpad resets between task leases block sticky collusion (Cahyono, 2026; Shi, Zhang & Yang, 2026); canonical schema normalization and rate bounds constrain covert steganography (Tailor, 2025; Nakamura et al., 2026); commercial settlement gates require signed defect-disclosure receipts (Wei et al., 2026); and multi-agent deliberation enforces self-anchored priors with $\ge 2/3$ signed receipt quorums (Berdoz, Rugli & Wattenhofer, 2026).

All loyalty, prompt-injection, sycophancy, and citation-fidelity invariants are tested continuously in the open `cin-evals` suite (`CIN-Comm` and `CIN-Align`) using programmatic verifiers and held-out splits.

## 5. Layer 4: Bifurcated Ledgers, Machine Transport, and Sampled Replay

### 5.1 Ledger Bifurcation and Dedicated `QUIC` Machine Transport

Across $B_h$, CIN enforces a strict two-ledger partition: the **Private Autobiographical Ledger ($L_{\mathrm{priv},h}$)** resides exclusively on local hardware holding $\mu_h$, while the **Public Attestation and Escrow Ledger ($L_{\mathrm{pub},h}$)** records solely expiring capability leases, `IETF SCITT` transparency receipts, non-executable state diffs, and selective zero-knowledge proofs.

Human institutional portals (courts, procurement boards, tax agencies, banks, insurers) implicitly rely on human reading and typing latency as an anti-spam rate limiter. Releasing autonomous agents over human browser sessions causes denial-of-service by plausibility and standing-credential sprawl. CIN routes automated traffic onto a dedicated machine lane running typed `MCP` and `A2A` schemas over multiplexed **`IETF QUIC`** streams and datagrams, keeping human web interfaces reserved for biological participants.

### 5.2 Optimistic Proof-Carrying Sampled Replay (`OPCSR`)

Message signatures and `SCITT` envelopes authenticate *which* agent signed an output claim, leaving open whether the claimed deterministic tool reducer actually ran or obeyed lease constraints. Re-executing every trajectory synchronously across verifiers multiplies compute cost and induces consensus forks on non-deterministic floating-point paths, whereas secondary LLM judges can be misled by polished post-hoc rationalizations.

Synthesizing Proof-Carrying Code (Necula, 1997), economic deterrence (Becker, 1968), Verifiable Random Functions (Micali, Rabin & Vadhan, 1999), and optimistic dispute bisection (Kalodner et al., 2018; Teutsch & Reitwiessner, 2019), Layer 4 verifies external task capsules through **Optimistic Proof-Carrying Sampled Replay (OPCSR)** (Baker, 2026b):
1. **Tier 1 (Synchronous $O(\log_2 T)$ Proof-Carrying Receipt Check):** For a $T$-step execution trace $s_0 \xrightarrow{a_1} s_1 \cdots \xrightarrow{a_T} s_T$, the worker posts a compact receipt binding lease HMACs, pinned test-harness digests, chain continuity, and a SHA-256 Merkle root $R$ over step transitions $\ell_t = \mathrm{SHA256}(t \parallel h(s_{t-1}) \parallel h(a_t, o_t) \parallel h(s_t))$. Tier 1 rejects structural forgery, expired capability leases, and tampered test harnesses synchronously in `~7.8 us` (`100%` recall on structural faults) before optimistic escrow entry.
2. **Tier 2 (VRF Sampled Deterministic Replay and $\lceil \log_2 T \rceil$ Bisection):** Upon entering an escrow window, a round VRF selects settled capsules with base audit probability $p_{\mathrm{audit}} \in (0,1]$ to replay pure deterministic tool reducers against content-addressed I/O snapshots. Under audit false-negative rate $p_{\mathrm{fn}}$ and challenge censorship probability $p_{\mathrm{censor}}$, effective detection probability is $p_{\mathrm{eff}} = p_{\mathrm{audit}}(1 - p_{\mathrm{fn}})(1 - p_{\mathrm{censor}})$. When a sampled replay diverges from the committed final digest $h(s_T)$, interactive binary search over Merkle state midpoints isolates the exact first divergent step $t^* \in \{1,\dots,T\}$ in $\lceil \log_2 T \rceil$ message rounds (`4, 6, 8` rounds for $T \in \{16, 64, 256\}$), allowing an adjudicator to execute a single-step reducer (`8x` to `107x` faster than full trace replay).
3. **Stake Deterrence Thresholds:** Let $G > 0$ denote illicit gain from semantic fabrication and $S = \rho G$ denote bonded worker escrow slashed upon proven fraud. When escrow holds task payout until the challenge window closes (reversible payout), expected cheating utility $(1 - p_{\mathrm{eff}})G - p_{\mathrm{eff}} S \le 0$ yields $\rho_{\mathrm{rev}}^*$; when the worker extracts an unrecoverable external benefit $G$ prior to settlement, $G - p_{\mathrm{eff}} S \le 0$ yields $\rho_{\mathrm{irrev}}^*$:

$$\rho_{\mathrm{rev}}^* = \frac{1 - p_{\mathrm{eff}}}{p_{\mathrm{eff}}}, \qquad \rho_{\mathrm{irrev}}^* = \frac{1}{p_{\mathrm{eff}}}$$

At $p_{\mathrm{audit}} = 0.10$, $p_{\mathrm{fn}} = 0.035$, and $p_{\mathrm{censor}} = 0$ ($p_{\mathrm{eff}} = 0.0965$), $\rho_{\mathrm{rev}}^* = 9.36$ and $\rho_{\mathrm{irrev}}^* = 10.36$; under heterogeneous lognormal cheating temptations ($\sigma_G = 0.35$), $\rho = 16$ deters `93.9%` of opportunistic fabrications and delivers `98.50%` faithful finality at `77%` lower verification cost than full synchronous replay (Baker, 2026b).

### 5.3 Observer-Class Corroboration and Operational Failover Standards

For physical-world attestations that cannot be settled by deterministic digital replay alone, $L_{\mathrm{pub}}$ requires $|\mathcal{C}_{\mathrm{corrob}}| \ge 3f + 1$ independent observer classes (Lamport, Shostak & Pease, 1982). Operational continuity across unreliable external suppliers is maintained by three protocol specifications in `cintnet/cin-protocols`: (i) persistent uncertain-commit logs with per-supplier idempotency keys and nonce-bound recipient mandates blocking duplicate side effects on supplier swap (Waghmare & Sufi, 2026), (ii) transaction-grain two-ledger API metering attributing compute spend per lease call (Acharya, 2026), and (iii) ten open JSON/Python wire schemas covering binding credentials, delegation tokens, evidence receipts, mortal contracts, and incident response.

## 6. Layer 5 & Economics: Audited Clearing, Decaying Claims, and Capital

### 6.1 Post-AGI Factor Compression, Sovereign Fiscal Squeeze, and Baumol Bifurcation

Task-based macroeconomic models (Acemoglu, 2025; Korinek & Suh, 2024) combined with physical-bottleneck growth accounting (Nordhaus, 2021) identify two structural pressures as cognitive labor marginal cost falls toward compute electricity cost:
1. **Wage-share and fiscal compression:** Rapid substitution across white-collar cognitive tasks compresses labor's share of national income while concentrating economic rents in scarce physical complements (power generation, grid transformers, fabs, land, logistics corridors). Because OECD households rely on wages for `55-65%` of consumption and states draw `70-85%` of tax revenue from personal income and payroll levies, productive capacity expands while household purchasing power and public tax bases contract simultaneously.
2. **Baumol physical bifurcation:** Digital cognitive services experience rapid deflation while multi-year energy, permitting, construction, semiconductor, and clinical bottlenecks remain inelastic, inducing simultaneous cognitive abundance and physical bottleneck inflation.

### 6.2 Minsky Working-Capital Freezes and the Hayekian Bandwidth Inversion

Financial markets historically performed four coordination tasks: compressing dispersed local conditions into scalar prices (Hayek, 1945), smoothing short-term working capital, allocating long-term infrastructure investment, and disciplining management. Autonomous cognitive competition destabilizes these channels when 18-month business-model obsolescence collides with 10-to-30-year leveraged equity and compute debt valuations: equity re-ratings trigger bank risk-engine contractions that freeze short-term working credit for physically solvent suppliers.

At the same time, once millions of fiduciary dyads and enterprise nodes maintain hardware-attested local inventory, capacity, and multi-attribute constraint logs over CIN's non-executable shared data plane, compressing multidimensional physical supply-and-demand graphs into a single speculative price ticker discards actionable local structure. Direct multilateral clearing over typed demand and capacity commitments communicates higher constraint fidelity without leveraged liquidity panics (Baker, 2026c).

### 6.3 Audited Cycle-Compressed Primal-Dual Clearing (`FP-PDIC`)

To align convex allocation efficiency with strategic truthfulness over an $N$-node, $D$-commodity production network with node-edge incidence matrix $\mathbf{B} \in \{-1,0,1\}^{N \times E}$, CIN executes a three-stage clearing pipeline:
1. **Multilateral in-kind cycle compression:** Any directed obligation flow matrix $\mathbf{F} \in \mathbb{R}_+^{E \times D}$ decomposes orthogonally into a divergence-free circulation component $\mathbf{F}_{\mathrm{cyc}}$ and an acyclic residual $\mathbf{F}_{\mathrm{res}}$:

$$\mathbf{F} = \mathbf{F}_{\mathrm{cyc}} + \mathbf{F}_{\mathrm{res}}, \qquad \mathbf{B}\mathbf{F}_{\mathrm{cyc}} = \mathbf{0}_{N \times D}$$

Closed supply-chain loops inside $\mathbf{F}_{\mathrm{cyc}}$ discharge atomically in physical units with zero cash borrowing (Fleischman et al., 2026).
2. **Bounded zero-interest mutual credit and ephemeral shadow multipliers:** Because pure cycle density thins as commodity dimension $D$ grows, acyclic timing residuals settle over turnover-capped, zero-interest reciprocal credit lines $b_i \in [-L_i, L_i]$ ($\sum_{i=1}^N b_i = 0$) backed by a pooled default reserve $R_{\mathrm{pool}}$, following the empirical counter-cyclical architecture of Switzerland's WIR network (Stodder, 2009) and Sardinia's Sardex clearinghouse (Iosifidis et al., 2018). Residual allocation solves the convex primal-dual program

$$\max_{\mathbf{x} \ge \mathbf{0},\; \mathbf{b} \in [-\mathbf{L},\mathbf{L}]} \sum_{i=1}^{N}\sum_{d=1}^{D} \theta_{i,d}\log\!\big(1 + x_{i,d}\big) \quad \text{s.t.} \quad \sum_{i=1}^{N} x_{i,d} \le \sum_{i=1}^{N} s_{i,d}\;\; (\lambda_d \ge 0), \quad \sum_{i=1}^{N} b_i = 0$$

via distributed ADMM (Arrow & Hurwicz, 1958). Echoing Gesell (1916) and Keynes (1936) on demurrage and non-hoardable clearing units, the KKT shadow multipliers $\boldsymbol{\lambda} \in \mathbb{R}_+^D$ exist strictly as ephemeral epoch clearing signals that expire upon settlement and cannot be hoarded or lent at compound interest (Baker, 2026a).
3. **Costly verification audits under impossibility bounds:** By the Hurwicz (1972) and Myerson-Satterthwaite (1983) impossibility theorems, no decentralized mechanism achieves Pareto efficiency, dominant-strategy truthfulness, individual rationality, and zero-cost budget balance simultaneously; unverified solvers invite urgency inflation ($\hat{\theta}_{i,d} > \theta_{i,d}$) and supply withholding ($\hat{s}_{i,d} < s_{i,d}$). CIN relaxes zero-cost budget balance via costly falsification testing (Perez-Richet & Skreta, 2022; Becker, 1968): VRF-selected cross-region physical audits sample fraction $\kappa_{\mathrm{audit}}$ against hardware-attested intake logs alongside sequential probability ratio drift tests (Wald, 1945). Whenever $\kappa_{\mathrm{audit}} \cdot S_{\mathrm{priority}}(\hat{\theta} - \theta) \ge \Delta U_{\mathrm{misreport}}$, truthful reporting is restored as the unique best response at bounded audit cost.

Circular fake-invoice rings and Sybil clusters are isolated using exact `k`-truss triangle decomposition (Hossain & Sariyuce, 2026), `e`-means clustering (Bessa et al., 2026), capacity-bounded flow reputation (Ramji et al., 2026), and asymmetric whistleblower leniency safe harbors (Harrington, 2008).

### 6.4 Capital Diffusion, Exploratory R&D, and the Residual Boundary of Money

Short-term clearing is paired with long-horizon capital ownership and explicit monetary boundary scope:
- **Statutory Meidner cooperative equity and UBS:** As automation raises capital's share of value added inside participating enterprises, a statutory share of automated surplus vests progressively into regional member-owned cooperative funds (Meidner, 1978), financing Universal Basic Services (healthcare, energy storage, transit, public compute) against audited physical build milestones without debt-monetized inflation.
- **Pluralistic non-consensus R&D pools:** Because majority committees systematically under-fund eccentric breakthroughs, `5-10%` of cooperative surplus is ring-fenced into pluralistic patronage pools where dissenting technical guilds back high-variance open R&D under bounded loss without leveraging household livelihoods.
- **Statutory tax compliance and residual monetary utility:** Every cleared commercial obligation reports full VAT/GST and income-tax liabilities in national legal tender. Inside high-trust regional federations, cycle netting and mutual credit replace interest-bearing working-capital debt; at external boundaries (anonymous spot exchange outside trust graphs, sovereign tax settlement, and concentrated global chokepoints such as EUV lithography or rare-earth refining), conventional currency and foreign-exchange rails remain active until federated trade corridors mature (Baker, 2026c).

## 7. Symmetric Reciprocity, Polycentric Governance, and Transition

### 7.1 Symmetric Capability-Indexed Reciprocity Under Jagged Physical ASI

Frontier AI capabilities advance along a sharply **jagged frontier** (Dell'Acqua et al., 2023), coupling superhuman synthesis in code, cyber-operations, molecular design, and autonomous logistics with brittle out-of-distribution failure modes. As this jagged frontier extends into physical robotics, automated wet labs, energy-grid switching, and high-frequency institutional execution, unilateral secrecy destabilizes society from both directions (Bostrom, 2019): if frontier corporations or small private cliques wield state-scale physical leverage behind proprietary black boxes, an unaccountable class acquires destabilizing superpowers; conversely, if states respond to catastrophic tail risks by abolishing household encryption, democracies slide into preemptive panopticon surveillance.

CIN resolves this escalation trap through **symmetric capability-indexed reciprocity** (Brin, 1998; Baker, 2026c), governed by the disclosure operator $\Psi(r)$:

$$\Psi(r) = \begin{cases} 0, & 0 \le r \le r_0 \quad \text{(autobiographical \& household interiority }\mu_h\text{)}, \\ \min\!\big(1,\; \alpha \log(r / r_0)\big), & r > r_0 \quad \text{(capability \& physical-externality thresholds)}. \end{cases}$$

Human interiority (thoughts, health, family life, private deliberation in $V_h$) remains `100%` encrypted ($\Psi = 0$). However, *neutrality applies symmetrically across every actor class*: whether an action originates from a sovereign ministry, a trillion-dollar cloud laboratory, a regional cooperative, or an individual operating high-capability autonomous hardware, crossing material externality thresholds $r > r_0$ (mass network dispatch, dual-use physical synthesis, critical-infrastructure actuation, or large-scale clearing claims) requires proportional cryptographic boundary transparency (zero-knowledge safety-compliance proofs, expiring `OCap` leases, blind cross-lineage eval receipts, and $|\mathcal{C}| \ge 3f + 1$ corroboration). Surrendering unilateral impunity above $r_0$ establishes a neutral verification commons that blocks private capability monopolies without surrendering personal interiority.

### 7.2 Six-Actor Interlocking Coalition and Ostrom Polycentric Self-Rule

Governance inside $\mathcal{W}$ follows Ostrom (1990, 2010): local, municipal, bioregional, and sector federations define their own operational rules, graduated human-contestable sanctions, and low-cost dispute panels bottom-up, expanding communities' temporal and spatial coordination horizon (Levin, 2019) without homogenizing individual dyads.

Adoption relies on aligned self-interest across six actor classes tracked across `348` organizations in `research/institutions/`:
1. **Households:** Gaining fiduciary privacy and solvency resilience.
2. **Public ministries:** Gaining procurement-enforced safety fuses and sovereign pause capacity via public open-weight compute.
3. **Alignment researchers:** Connecting internal probes (ELK/MAD) to live external circuit breakers.
4. **Frontier AI labs (`43` lab overlays):** Reducing catastrophic liability via standardized open lease and receipt hooks.
5. **Independent builders:** Shipping vendor-neutral local vaults and malleable software runtimes.
6. **Cooperatives, unions, and credit unions:** Insulating real supply chains from commercial credit freezes.

Opaque off-ledger agent pools are contained non-coercively through **interoperability gating**: unverified actors cannot clear through public procurement or high-trust mutual-credit rings until proportional boundary proofs are posted.

## 8. Empirical Validation, Reference Stack, and 2026-2035 Roadmap

### 8.1 Reproducible Deterministic Benchmarks

Every quantitative claim across Layers 1-5 is verified by deterministic Python simulation suites using paired Common-Random-Number (CRN) seeds, exact two-sided `95%` confidence intervals, and zero-drift conservation checks (`research/ledger_sim/` and `preprints/`):

| Benchmark Suite | Scale & Seed | Unprotected Baseline | CIN Defense Stack | Verified Invariant |
| :--- | :--- | :--- | :--- | :--- |
| **8-Vector Sensorium & Ledger Red-Team** (`sensorium_ledger_redteam_sim.py`) | `2,000` trials (`8 x 250`), seed `20261115` | `81.90%` failure; `100%` false penalties on `206` under-calibrated trials | **`0.05%`** overall failure (`0%` on `7/8` vectors); **`0.0%`** false penalties | `0 / 4,407,664` vault bytes leaked; `0`-cent drift |
| **`OPCSR` Sampled Replay Auditing** (`preprints/cin_sampled_replay_auditing/`) | `1,000` paired worlds (`T=16`), seed `20261201` | `38.00%` accepted corruption (Sig-Only); `26.20%` (Receipt-Only) | **`1.50%`** accepted corruption (**`98.50%`** faithful finality) at **`11.91 us`** | `100%` `ceil(log2 T)` bisection isolation (`4-8` rounds) |
| **Idempotent Supplier Failover** (`supplier_swap_idempotent_memory_sim.py`) | `3,000` episodes, `10` seeds (`20261126`) | `615` duplicate commits (`20.5%`); `286` mandate hijacks; `676 kB` leaked | **`0`** duplicate commits; **`0`** mandate hijacks; **`0`** ID bytes leaked | `0.0` RNG phase drift; `0`-cent drift |
| **`FP-PDIC` Clearing & Liquidity Shock** | `N=40`, `D in {8..64}`, `24` CRN worlds/dim | Barter `51.50%`; Cash drops `89.79% -> 63.24%` under `80%` cash shock | Mutual credit holds **`97.03%`** under `80%` shock; `FP-PDIC` hits **`98.06%`** | Exact $\sum_i b_i = 0$ conservation |
| **36-Month Capital Formation** (`unconditional_cash_vs_mutual_credit_sim.py`) | `100` seeds x `36` months | Unconditional cash baseline (`1.00x` equity; high rent leakage) | Cooperative mutual-credit GPO achieves **`2.22x`** net equity (**`-68.4%`** leakage) | `0`-cent drift across all `100` seeds |

Deterministic wind-tunnel simulations establish mechanism soundness and rule out conservation or incentive bugs under explicit adversary parameters; live hardware latency characterization, commercial credit-union pilots, and democratic rulemaking require field deployment.

### 8.2 Reference Stack (`v0.1`), Phased Rollout, and Bayesian Signposts

CIN targets four deployable open-source reference modules on commodity hardware:
- **`cin-vault-local`:** Local encrypted SQLite/Merkle + `C2PA` store with `SLH-DSA` archival roots (`< 15 W` idle power, `< 50 ms` append latency).
- **`cin-sandbox-local`:** Capability-bounded malleable software runner coupled to `7B-14B` local quantized models on `4-8 GB` consumer NPUs.
- **`cin-lease-proxy`:** `MCP`/`A2A` reverse proxy over `QUIC` enforcing expiring `OCap` leases, `CaMeL` taint isolation, `OPCSR` receipts, and two-ledger metering (`< 10 ms` signing overhead).
- **`cin-clearing-core`:** Tax-compliant `FP-PDIC` cycle-netting and mutual-credit engine with `k`-truss Sybil checks.

| Deployment Phase | Horizon | Engineering & Institutional Deliverables | Standards Targets |
| :--- | :--- | :--- | :--- |
| **Phase 1: Near-Term Fuses** | 2026-2027 | Ship `cin-lease-proxy`, `OPCSR` receipt verifiers, `cin-evals` public scorecards, and procurement clauses barring standing credentials. | `IETF SCITT`, `IETF RATS` (`RFC 9334`), `IETF QUIC`, `MCP`/`A2A` |
| **Phase 2: Local Vault & Credit Wedge** | 2028-2030 | Launch VAT-compliant regional B2B mutual-credit pilots with credit unions and municipal buyers; ship `cin-vault-local` + malleable software sandboxes under Information Fiduciary statutes. | `C2PA v2.1+`, `DMTF SPDM`, `TCG DICE`, `FIPS 203/205`, `IEC 61508` |
| **Phase 3: Capital & Treaty Scale** | 2030-2035 | Scale federated clearinghouses, public open-weight compute pause capacity, Meidner cooperative equity funds, and cross-bloc hardware-attested safety verification. | ISO/IEC safety-case profiles, multilateral AISI compacts |

Across the 2028-2035 horizon, CIN tracks three mutually exclusive macro trajectories summing to `100%`: **Trajectory A** (*Leveraged Oligopoly & Managed Dependency*, `40%` prior), **Trajectory B** (*Bottleneck Stagflation & Gridlock*, `35%` prior), and **Trajectory C** (*Open Clearing & Decoupled Transition*, `25%` prior). Four observable 12-24 month signposts update these priors: (i) OECD white-collar hiring dropping `> 25%` YoY while sector output holds, (ii) regional B2B cycle-netting volume expanding during commercial credit tightening, (iii) public agencies mandating expiring `OCap` leases and blind eval receipts in procurement, and (iv) states addressing wage-tax erosion via broad cooperative equity vesting and public compute versus debt-funded subsistence stipends.

## 9. Unsolved Problems, Self-Directed Red-Team, and Charter

### 9.1 Ledger of Unsolved Technical and Institutional Problems

Five open problems remain unresolved in the current specification:
1. **Takeoff timing asymmetry:** If automated AI R&D compresses capability jumps into a 24-to-36-month window, municipal clearing rings and statutory fiduciary protections may still be only partially deployed when macroeconomic and security shocks peak.
2. **Non-deterministic physical and external side effects:** `OPCSR` sampled deterministic replay binds pure or snapshot-logged tool reducers cleanly, whereas live external hardware actuation still depends on physical sensor corroboration ($|\mathcal{C}| \ge 3f+1$) and human-staffed inspection panels.
3. **Superhuman latent deception:** Blind airlocks, taint separation, and expiring leases bound external blast radius, yet mathematical completeness for ELK and Mechanistic Anomaly Detection against arbitrarily capable optimizers remains open across alignment research.
4. **Empirical patronage speed vs. venture equity:** Ring-fenced non-majority R&D pools address committee conservatism structurally, but whether cooperative patronage matches private venture speed on capital-intensive hardware moonshots requires empirical testing.
5. **Distributional covert channels:** Schema canonicalization and rate limits bound syntactic steganography, yet subtle shared priors across frontier models leave nonzero residual covert channel capacity.

### 9.2 Self-Directed Red-Team Audit and Anti-Capture Foundation Charter

We explicitly audit four ways CIN's own infrastructure could fail or invert:
- **Auditor clique capture:** Local commercial cliques capturing physical inspection panels could shield allies while harassing entrants; mitigated via VRF out-of-region auditor assignment, public auditor calibration logs, and Harrington whistleblower leniency.
- **Sensorium coercion inversion:** Employers, insurers, or states demanding continuous personal vault disclosure as a condition of employment or housing would invert Layer 1 into workplace surveillance; blocked by statutory Information Fiduciary bans on coerced $V_h$ inspection, zero-knowledge predicate minimization, and Axiom C2.
- **Clearinghouse bureaucratization:** Regional mutual-credit committees could ossify into insider gatekeepers; mitigated by deterministic turnover-formula credit limits, open `FP-PDIC` solvers, and Ostrom federation exit rights.
- **Cryptographic over-trust:** Treating valid `C2PA` or `SCITT` signatures as proof of uncontested physical truth violates Axiom C1; all conforming interfaces surface explicit uncertainty intervals and preserve human appeal.

To ensure the CIN Foundation never becomes a centralized gatekeeper, its charter enforces four permanent constraints: (1) **forkable open licensing** (`Apache-2.0` code, `CC-BY-4.0` specifications and datasets) with zero proprietary protocol extensions; (2) **zero key custody and zero user telemetry**; (3) **zero exclusive certification monopoly** across federated airlocks, `RATS` verifiers, and clearinghouses; and (4) **publicly auditable benchmarks, schemas, and errata** at `https://github.com/cintnet` and `https://cintnet.org`.

## 10. Primary Bibliographic References

1. Acemoglu, Daron (2025). "The Simple Macroeconomics of AI." *Economic Policy*, 40(121), 13-58. `https://doi.org/10.1093/epolic/eiae042`
2. Acharya, Vivek (2026). "The Two-Ledger Model: Transaction-Grain Cost Accounting for Multi-Agent AI Systems Across Clouds, Models, and Systems of Record." `arXiv:2611.06989`
3. Arrow, Kenneth J., and Leonid Hurwicz (1958). "On the Stability of the Competitive Equilibrium, I." *Econometrica*, 26(4), 522-552.
4. Bach, Joscha (2009). *Principles of Synthetic Intelligence: PSI: An Architecture of Motivated Cognition*. Oxford University Press.
5. Bach, Joscha (2012). "MicroPsi 2: The Next Generation of the MicroPsi Framework." *AGI 2012*, LNAI Vol. 7716, 11-20. Springer. `https://doi.org/10.1007/978-3-642-35506-6_2`
6. Bainbridge, Lisanne (1983). "Ironies of Automation." *Automatica*, 19(6), 775-779. `https://doi.org/10.1016/0005-1098(83)90046-8`
7. Baker, Dima (2026a). *Mortal Computation, Decaying Claims, and Asymmetric Transparency: Constitutional Political Economy for Sovereign Human-Model Dyads*. Collective Intelligence Network (`cintnet/cin-research`).
8. Baker, Dima (2026b). *Auditing Agent Work Through Sampled Deterministic Replay: Proof-Carrying Receipts, Stake Deterrence, and Bisection Dispute Bounds* (Version 1.0.0). Collective Intelligence Network. `https://doi.org/10.5281/zenodo.24710287`
9. Baker, Dima (2026c). *Local Malleable Software, Non-Executable Data Layers, and Network-Measured Trust* (Version 2.0.0). Collective Intelligence Network. `https://doi.org/10.5281/zenodo.24709209`
10. Balkin, Jack M. (2016). "Information Fiduciaries and the First Amendment." *UC Davis Law Review*, 49(4), 1183-1234.
11. Becker, Gary S. (1968). "Crime and Punishment: An Economic Approach." *Journal of Political Economy*, 76(2), 169-217.
12. Berdoz, Frederic, Leonardo Rugli, and Roger Wattenhofer (2026). "Can AI Agents Agree?" `arXiv:2603.01213`
13. Bessa, Swann, Pierre-Emmanuel Mazare, Gergely Szilvasy, et al. (2026). "e-means: Outperforming k-Means (in One-Tenth the Epochs)." `arXiv:2611.09501`
14. Birkholz, Henk, Dave Thaler, Michael Richardson, Ned Smith, and Wei Pan (2023). "Remote ATtestation procedureS (RATS) Architecture." IETF `RFC 9334`. `https://www.rfc-editor.org/rfc/rfc9334`
15. Bostrom, Nick (2019). "The Vulnerable World Hypothesis." *Global Policy*, 10(4), 455-476. `https://doi.org/10.1111/1758-5899.12718`
16. Brin, David (1998). *The Transparent Society: Will Technology Force Us to Choose Between Privacy and Freedom?* Addison-Wesley.
17. C2PA (2024). *Coalition for Content Provenance and Authenticity Technical Specification*, Version 2.1. `https://c2pa.org/specifications/specifications/2.1/specs/C2PA_Specification.html`
18. Cahyono, Joshua Adrian (2026). "Sticky Collusion: Persistence of LLM Agent Collusion after Incentive Removal and Partner Replacement." `arXiv:2610.39660`
19. Chen, Sizhe, Julien Piet, Chawin Sitawarin, and David Wagner (2024). "StruQ: Defending Against Prompt Injection with Structured Queries." `arXiv:2402.06363`
20. Christiano, Paul (2019). "What Failure Looks Like." Alignment Forum. `https://www.alignmentforum.org/posts/HBxe6wdjxK239zajf/what-failure-looks-like`
21. Christiano, Paul, Ajeya Cotra, and Mark Xu (2021). "Eliciting Latent Knowledge: How to Tell if Your Eyes Deceive You." Alignment Research Center (ARC).
22. Christiano, Paul, and Mark Xu (2022). "Mechanistic Anomaly Detection and ELK." Alignment Research Center. `https://www.alignment.org/blog/mechanistic-anomaly-detection-and-elk/`
23. Clark, Andy, and David J. Chalmers (1998). "The Extended Mind." *Analysis*, 58(1), 7-19. `https://doi.org/10.1093/analys/58.1.7`
24. Crawford, Kate (2013). "The Hidden Biases in Big Data." *Harvard Business Review*.
25. Debenedetti, Edoardo, Ilia Shumailov, Tianqi Fan, Jamie Hayes, et al. (2025). "Defeating Prompt Injections by Design." `arXiv:2503.18813`
26. Dell'Acqua, Fabrizio, Edward McFowland, Ethan R. Mollick, et al. (2023). "Navigating the Jagged Technological Frontier: Field Experimental Evidence of the Effects of AI on Knowledge Worker Productivity and Quality." Harvard Business School Working Paper 24-013.
27. Dennis, Jack B., and Earl C. Van Horn (1966). "Programming Semantics for Multiprogrammed Computations." *Communications of the ACM*, 9(3), 143-155. `https://doi.org/10.1145/365230.365252`
28. DMTF (2024). *Security Protocol and Data Model (SPDM) Specification*, `DSP0274`. `https://www.dmtf.org/standards/spdm`
29. Engel, Jakob, Kiran Somasundaram, Michael Goesele, et al. (2023). "Project Aria: A New Tool for Egocentric Multi-Modal AI Research." `arXiv:2308.13561`
30. Engelbart, Douglas C. (1962). *Augmenting Human Intellect: A Conceptual Framework*. Stanford Research Institute Report AFOSR-3223.
31. Falliere, Nicolas, Liam O Murchu, and Eric Chien (2011). *W32.Stuxnet Dossier*, Version 1.4. Symantec Security Response.
32. Fleischman, Tomaz, Ethan Buchman, et al. (2026). "Deepening the Secondary Market: Integrating Trade Credit into Market Clearing with the Cycles Protocol." `arXiv:2605.02436`
33. Friston, Karl (2013). "Life as We Know It." *Journal of the Royal Society Interface*, 10(86), 20130475. `https://doi.org/10.1098/rsif.2013.0475`
34. Friston, Karl (2019). "A Free Energy Principle for a Particular Physics." `arXiv:1906.10184`
35. Fu, Kevin, and Wenyuan Xu (2018). "Risks of Trusting the Physics of Sensors." *Communications of the ACM*, 61(2), 20-23. `https://doi.org/10.1145/3176402`
36. Gassend, Blaise, Dwaine Clarke, Marten van Dijk, and Srinivas Devadas (2002). "Silicon Physical Random Functions." *ACM CCS*, 148-160. `https://doi.org/10.1145/586110.586132`
37. Gesell, Silvio (1916). *Die naturliche Wirtschaftsordnung durch Freiland und Freigeld (The Natural Economic Order)*. Roman-Verlag.
38. Grauman, Kristen, Andrew Westbury, Eugene Byrne, et al. (2022). "Ego4D: Around the World in 3,000 Hours of Egocentric Video." *CVPR*, 18995-19012. `arXiv:2110.07058`
39. Grauman, Kristen, Andrew Westbury, Lorenzo Torresani, et al. (2024). "Ego-Exo4D: Understanding Skilled Human Activity from First- and Third-Person Perspectives." *CVPR*, 19383-19400. `arXiv:2311.18259`
40. Greenblatt, Ryan, Buck Shlegeris, Kshitij Sachan, and Fabien Roger (2024). "AI Control: Improving Safety Despite Intentional Subversion." *ICML*. `arXiv:2312.06942`
41. Harrington, Joseph E. (2008). "Optimal Corporate Leniency Programs." *Journal of Industrial Economics*, 56(2), 215-246. `https://doi.org/10.1111/j.1467-6451.2008.00339.x`
42. Hayek, Friedrich A. (1945). "The Use of Knowledge in Society." *American Economic Review*, 35(4), 519-530.
43. Hinton, Geoffrey (2022). "The Forward-Forward Algorithm: Some Preliminary Investigations." `arXiv:2212.13345`
44. Hossain, Jakir, and Ahmet Erdem Sariyuce (2026). "Core-Based Hierarchies for Efficient GraphRAG." `arXiv:2603.05207`
45. Hu, Miaobo, Shuhao Hu, Xiaobo Guo, et al. (2026). "CascadeLedger: Counterfactual Auditing of Information and Resource Integrity in LLM Cascades." `arXiv:2610.20668`
46. Hurwicz, Leonid (1972). "On Informationally Decentralized Systems." In C. B. McGuire & R. Radner (Eds.), *Decision and Organization*, 297-336. North-Holland.
47. Iosifidis, George, et al. (2018). "Cyclic Motifs in the Sardex Monetary Network." *Nature Human Behaviour*, 2, 822-829. `https://doi.org/10.1038/s41562-018-0450-0`
48. Kalodner, Harry, Steven Goldfeder, Xiaoqi Chen, S. Matthew Weinberg, and Edward W. Felten (2018). "Arbitrum: Scalable, Private Smart Contracts." *27th USENIX Security Symposium*, 1353-1370.
49. Keynes, John Maynard (1936). *The General Theory of Employment, Interest and Money*. Macmillan.
50. Kleppmann, Martin, Adam Wiggins, Peter van Hardenberg, and Mark McGranaghan (2019). "Local-First Software: You Own Your Data, in Spite of the Cloud." *ACM SIGPLAN Onward!*, 154-178. `https://doi.org/10.1145/3359591.3359737`
51. Korinek, Anton, and Donghyun Suh (2024). "Scenarios for the Transition to AGI." NBER Working Paper 32255. `https://doi.org/10.3386/w32255`
52. Kutasov, Jon, Chloe Loughridge, Yuqi Sun, et al. (2025). "Evaluating Control Protocols for Untrusted AI Agents." `arXiv:2511.02997`
53. Kwa, Thomas, Ben West, Joel Becker, et al. (2025). "Measuring AI Ability to Complete Long Software Tasks." `arXiv:2503.14499`
54. Lamport, Leslie, Robert Shostak, and Marshall Pease (1982). "The Byzantine Generals Problem." *ACM TOPLAS*, 4(3), 382-401. `https://doi.org/10.1145/357172.357176`
55. Leveson, Nancy G. (2011). *Engineering a Safer World: Systems Thinking Applied to Safety*. MIT Press.
56. Levin, Michael (2019). "The Computational Boundary of a 'Self': Developmental Bioelectricity Drives Multicellularity and Scale-Free Cognition." *Frontiers in Psychology*, 10, 2688. `https://doi.org/10.3389/fpsyg.2019.02688`
57. Meidner, Rudolf (1978). *Employee Investment Funds: An Approach to Collective Capital Formation*. George Allen & Unwin.
58. METR (2026). "Independent Assessment of AI R&D Acceleration at Anthropic in October 2026." `https://metr.org/blog/2026-11-05-anthropic-ai-rd-acceleration-assessment/`
59. Micali, Silvio, Michael Rabin, and Salil Vadhan (1999). "Verifiable Random Functions." *40th IEEE FOCS*, 120-130. `https://doi.org/10.1109/SFFCS.1999.814584`
60. Morris, Meredith Ringel, Jascha Sohl-Dickstein, Noah Fiedel, et al. (2024). "Position: Levels of AGI for Operationalizing Progress on the Path to AGI." *ICML*, PMLR 235, 36308-36321.
61. Myerson, Roger B., and Mark A. Satterthwaite (1983). "Efficient Mechanisms for Bilateral Trading." *Journal of Economic Theory*, 29(2), 265-281. `https://doi.org/10.1016/0022-0531(83)90048-0`
62. Nakamura, Mason, Abhinav Kumar, Saswat Das, et al. (2026). "Colosseum: Auditing Collusion in Cooperative Multi-Agent Systems." `arXiv:2602.15198`
63. Necula, George C. (1997). "Proof-Carrying Code." *ACM POPL*, 106-119. `https://doi.org/10.1145/263699.263712`
64. Nordhaus, William D. (2021). "Are We Approaching an Economic Singularity? Information Technology and the Future of Economic Growth." *AEJ: Macroeconomics*, 13(1), 299-332. `https://doi.org/10.1257/mac.20170105`
65. Ostrom, Elinor (1990). *Governing the Commons: The Evolution of Institutions for Collective Action*. Cambridge University Press.
66. Ostrom, Elinor (2010). "Beyond Markets and States: Polycentric Governance of Complex Economic Systems." *American Economic Review*, 100(3), 641-672. `https://doi.org/10.1257/aer.100.3.641`
67. Parr, Thomas, Giovanni Pezzulo, and Karl J. Friston (2022). *Active Inference: The Free Energy Principle in Mind, Brain, and Behavior*. MIT Press.
68. Perez-Richet, Eduardo, and Vasiliki Skreta (2022). "Test Design under Falsification." *Econometrica*, 90(3), 1109-1142. `https://doi.org/10.3982/ECTA16346`
69. Ramji, Reza, Preston Vander Vos, Ziming Zeng, et al. (2026). "Anduin: A Sybil-Resistant Agentic Marketplace Reputation System." `arXiv:2611.05586`
70. Rose, Aaron, Carissa Cullen, Sahar Abdelnabi, et al. (2026). "Detecting Multi-Agent Collusion Through Multi-Agent Interpretability." `arXiv:2604.01151`
71. Shi, Xinrui, Yanzhe Zhang, and Diyi Yang (2026). "Emergent Collusion in Long-Horizon LLM Agent Interaction." `arXiv:2609.24967`
72. Sjoding, Michael W., et al. (2020). "Racial Bias in Pulse Oximetry Measurement." *New England Journal of Medicine*, 383(25), 2477-2478. `https://doi.org/10.1056/NEJMc2029240`
73. Stodder, James (2009). "Complementary Credit Networks and Macroeconomic Stability: Switzerland's Wirtschaftsring." *Journal of Economic Behavior & Organization*, 72(1), 79-95. `https://doi.org/10.1016/j.jebo.2009.06.002`
74. Tailor, Om (2025). "Audit the Whisper: Detecting Steganographic Collusion in Multi-Agent LLMs." `arXiv:2510.04303`
75. Teutsch, Jason, and Christian Reitwiessner (2019). "A Scalable Verification Solution for Blockchains." `arXiv:1908.04756`
76. Trusted Computing Group (2020). *Hardware Requirements for a Device Identifier Composition Engine (DICE)*. TCG Specification.
77. Tulving, Endel (1972). "Episodic and Semantic Memory." In E. Tulving & W. Donaldson (Eds.), *Organization of Memory*, 381-403. Academic Press.
78. Tulving, Endel (2002). "Episodic Memory: From Mind to Brain." *Annual Review of Psychology*, 53, 1-25. `https://doi.org/10.1146/annurev.psych.53.100901.135114`
79. Waghmare, Deepak, and Shaad Sufi (2026). "Keep the Process, Change the Supplier: Runtime Governance for Tool-Using AI Agents." `arXiv:2611.26966`
80. Wald, Abraham (1945). "Sequential Tests of Statistical Hypotheses." *Annals of Mathematical Statistics*, 16(2), 117-186.
81. Wei, Kevin, Sumaya Nur Adan, Stephan Llerena, et al. (2026). "FraudBench: A Legal Evaluation of AI Deception." `arXiv:2611.12167`
82. Zhan, Zhonghao, Javad Forough, Yefan Zhang, et al. (2026). "Airlock: Bounding the Multi-Agent Blast Radius via Selective Online Containment." `arXiv:2611.06727`
