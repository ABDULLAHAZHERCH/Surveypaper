# Resource-Constrained Optimization for Privacy-Preserving Decentralized Federated Learning over Wireless Networks: A Survey

**Author:** Abdullah Azher Chaudhary  
**Affiliation:** Department of Computer Science, University of the Punjab (PUCIT), Lahore, Pakistan  
**Format:** IEEE Open Journal of the Communications Society (`ojcoms.pdf`, 16 pages — 5 figures, 8 tables, 13 equations)

---

## Overview

Decentralized Federated Learning (DFL) removes the central parameter server of conventional Federated Learning (FL), eliminating uplink bottlenecks, single points of failure, and centralized trust assumptions. Deploying DFL over wireless edge networks, however, tightly couples three competing challenges:

1. **Wireless Resource Scarcity:** Limited radio spectrum, transmit power caps, and finite or harvested battery energy over fading, interference-limited channels.
2. **Dynamic & Asynchronous Topologies:** Time-varying peer graphs, packet drops, and asynchronous updates that break mixing-matrix symmetry and slow consensus convergence.
3. **Expanded Privacy & Adversarial Surfaces:** Honest-but-curious one-hop neighbors, wireless eavesdroppers, and Byzantine or ledger-layer adversaries over untrusted peer links.

Existing surveys treat centralized wireless FL resource allocation and overlay DFL security separately. This survey bridges that gap through a cross-layer analysis of **22 fundamental and recent studies (2020–2026)**:
- **6 prior surveys** spanning wireless/6G FL and overlay DFL
- **9 native wireless or blockchained DFL studies**
- **7 transferable centralized wireless FL baselines** focusing on wireless system modeling

---

## Paper Structure & Scope

| Section | Focus |
| :--- | :--- |
| **I. Introduction** | Motivation, comparison of prior surveys (Table 1), 22-paper corpus breakdown (Fig. 1), and main abbreviations (Table 2). |
| **II. Background & Fundamentals** | CFL-to-DFL architecture spectrum (Fig. 2), recurring notation (Table 3), six wireless PHY/MAC models (OFDMA/FDMA with packet errors, stochastic-geometry mesh interference, overlapped D2D clustering, full-duplex MIMO AirComp, RISs, and energy harvesting; Table 4), and threat/privacy primitives. |
| **III. Resource-Constrained Optimization** | Taxonomy and reported gains (Fig. 3) plus solver/complexity comparison (Table 5) across orthogonal/D2D reuse, solar energy-harvesting MDPs, MIMO AirComp & RIS co-design, dynamic/asynchronous topologies, compression, and silent-client OOD generalization. |
| **IV. Privacy & Byzantine Resilience** | Algorithmic DP, channel-noise-assisted AirComp DP, physical-layer clash with digital per-peer Byzantine filtering (Fig. 4), blockchained DFL latency-optimal PoW consensus, and defense trade-offs (Table 6). |
| **V. Joint Trade-Offs & Synthesis** | Cross-layer trade-off triangle and empirical 5-axis coverage matrix (Fig. 5), plus a side-by-side synthesis of all 16 technical studies (Table 7). |
| **VI. Open Challenges & Future Directions** | Five 6G co-design directions and target metrics (Table 8): EH + RIS-aided DP-DFL, DP-compatible Byzantine defense, silent-client OOD generalization, scalable online DFL control, and lightweight verifiability/benchmarks. |
| **VII. Conclusion** | Synthesis of key takeaways toward scalable, trustworthy 6G edge intelligence. |

---

## Key Findings

- **Joint Co-Design Gap:** Across the 16 technical studies analyzed, **only one** natively combines serverless wireless DFL with analog power allocation and formal $(\epsilon, \delta)$-DP, and **none** jointly unifies wireless resource control, formal DP, and Byzantine resilience.
- **Analog AirComp vs. Byzantine Filtering Clash:** Uncoded analog AirComp amplifies $(\epsilon, \delta)$-DP at rate $O(1/\sqrt{N})$ by superposing peer signals in the radio waveform, which inherently blocks per-neighbor Byzantine screening (e.g., BALANCE, Krum, Median) that requires individual digital updates.
- **Transferability Limits:** Centralized wireless FL solvers achieve up to 55%–59.5% energy reductions and $30\times$ latency cuts, but removing the base station invalidates global CSI, centralized RIS/cluster orchestration, and synchronous Secure Aggregation masks under peer churn.

---

## Key Files

- [ojcoms.pdf](ojcoms.pdf) — Compiled 16-page survey manuscript
- [ojcoms.tex](ojcoms.tex) & [sections/](sections/) — Modular IEEE Open Journal LaTeX source
- [notes/literature_matrix.md](notes/literature_matrix.md) & [notes/literature_matrix.csv](notes/literature_matrix.csv) — Verified 22-paper literature review matrix and gap synthesis
- [references.bib](references.bib) — Complete BibTeX references for all 22 surveyed works
