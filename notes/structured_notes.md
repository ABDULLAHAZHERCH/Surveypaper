# Structured Literature Notes (Papers 01–22)

**Survey Title:** Resource-Constrained Optimization for Privacy-Preserving Decentralized Federated Learning over Wireless Networks: A Survey  
**Grounding Policy:** Every entry below is extracted directly from the corresponding PDF in `notes/` (`01`–`22`) and matched verbatim to citation keys in `references.bib`. Details absent from a PDF are marked `Not specified in PDF`.

---

## Master Corpus Classification Matrix

| # | BibKey | Year / Venue | Type | Arch. | Wireless / PHY-MAC Scope | Resource Optimization | Privacy / Security |
|---|---|---|---|---|---|---|---|
| 01 | `das2024survey` | 2024, IEEE OJCOMS | Survey (+CE sim) | CFL (BS) | RIS/RIM, AirComp, FDMA, 6G mmWave/THz | CE, PBF, RA, EFL, WPT/SWIPT | FL locality, PLS (Sec. VII-D) |
| 02 | `hallaji2024decentralized` | 2024, IEEE TBDATA | Survey | DFL (BC/P2P) | Overlay P2P/blockchain only | Overhead noted qualitatively | Comprehensive attacks, DP/HE/SMC, Verifiable DFL |
| 03 | `yuan2024decentralized` | 2024, IEEE IoTJ | Survey | DFL (5 topologies) | Graph/P2P protocols; brief wireless mentions | Continual vs. Aggregate; compression/topo | Brief security/DP/blockchain/incentives |
| 04 | `chen2022decentralized` | 2022, IEEE TII | Technical | **DFL (P2P)** | Single-hop Gaussian MAC, analog OTA | Power split ($\alpha_k,\beta_k$), alignment | $(\epsilon,\delta)$-DP, $O(1/\sqrt{N})$ OTA amplification |
| 05 | `alabiad2023decentralized` | 2023, IEEE TCOM | Technical | **DFL** (BS ctrl) | Overlapped D2D clusters + BDs, spatial RRB reuse | Joint clustering, RRB, CPU freq → min energy | FL locality only |
| 06 | `beltran2023decentralized` | 2023, IEEE COMST | Survey | DFL / SDFL | Overlay topologies; network-layer KPIs | 3-pillar KPIs & node/comm/model opts | Malware, adversarial attacks, DP/HE/SMC/MTD/DLT |
| 07 | `lim2020federated` | 2020, IEEE COMST | Survey | CFL / HFL | MEC cellular/Wi-Fi, OFDMA, AirComp | Compression, scheduling, joint radio-compute | Inference/poisoning attacks, DP/HE/SMC (siloed) |
| 08 | `blika2025federated` | 2025, IEEE OJCOMS | Survey | CFL (brief DFL) | 5G/6G, AirComp/IRS, VLC, O-RAN, NTN | Qualitative challenges only | Attacks, DP/HE/SMC/Byzantine, ZTA, QFL, XAI, PLA |
| 09 | `chen2021joint` | 2021, IEEE TWC | Technical | CFL (BS) | Cellular OFDMA, Rayleigh, inter-cell interf., PER | Joint user selection, RB, power (Hungarian) | FL locality only |
| 10 | `yang2021energy` | 2021, IEEE TWC | Technical | CFL (BS) | Cellular FDMA, path loss + shadowing | Joint CPU freq, BW, power, local acc. $\eta$ | FL locality only |
| 11 | `zhai2024decentralized` | 2024, IEEE TWC | Technical | **DFL (P2P)** | IBFD MIMO D2D AirComp, Rayleigh fading | Joint beamformers + mixing matrix $\mathbf{W}$ (AO) | FL locality only |
| 12 | `zhang2026decentralized` | 2026, IEEE TWC | Technical | **DFL (P2P)** | FSMC Rayleigh D2D, co-channel interf., PER | Energy harvesting; 2-hop decentralized MDP | FL locality only |
| 13 | `li2026decentralized` | 2026, IEEE TMC | Technical | **DFL (P2P)** | Time-varying mobile D2D, FDMA | Joint latency/energy, BW, power, CPU, $W^t$ (FW) | Benign assumed; class prototypes reduce inversion risk |
| 14 | `xie2024decentralized` | 2024, IEEE IoTJ | Technical | **DFL (P2P)** | Large-scale PPP IoT, Rayleigh, interf., async | SINR scheduling + KKT BW alloc. → min delay $\Gamma$ | FL locality only |
| 15 | `salama2023decentralized` | 2023, IEEE Access | Technical | **DFL (WMN)** | 1-hop wireless mesh, PPP, Slotted ALOHA, SIR/SINR | GA-based CNN compression (~50% reduction) | Krum & Median tested (no explicit attack simulation) |
| 16 | `wei2020federated` | 2020, IEEE TIFS | Technical | CFL (BS) | Abstracted uplink/downlink channels | Optimal rounds $T$ & $K$-client random scheduling | NbAFL: $(\epsilon,\delta)$-DP (client + server noise) |
| 17 | `liu2021privacy` | 2021, IEEE JSAC | Technical | CFL (BS) | Uncoded analog OMA/NOMA (AirComp), Rician | Adaptive power control (offline KKT + online) | Channel-noise $(\epsilon,\delta)$-DP ("Privacy for Free") |
| 18 | `yan2024overtheair` | 2024, IEEE TCOM | Technical | CFL (BS) | Analog OTA MAC, complex fading + AWGN | Peak/sum power budgets, scheduling $\mathcal{K}$, $\theta$, $I$ | Channel-noise $(\epsilon,\xi)$-DP (honest-but-curious BS) |
| 19 | `liu2021reconfigurable` | 2021, IEEE TWC | Technical | CFL (BS) | Passive RIS-aided OTA MAC, block/Rician fading | Joint device selection (Gibbs) + beamformer/RIS (SCA) | FL locality only |
| 20 | `fang2024byzantine` | 2024, ACM CCS | Technical | **DFL (P2P)** | Arbitrary/time-varying P2P graphs (no PHY) | No extra rounds vs. FedAvg; $O(d|\mathcal{N}_i|)$ | BALANCE Byzantine-robust similarity filtering (9 attacks) |
| 21 | `kim2020blockchained` | 2020, IEEE CommL | Technical | **BlockFL (DFL)** | LTE Cat. M1 wireless + FDMA miner links | End-to-end latency model; optimal PoW rate $\lambda^*$ | PoW blockchain, cross-verification, rewards, fork/overtake |
| 22 | `wu2025advocating` | 2025, IEEE TNNLS | Technical | CFL (BS) | Edge/IoT churn motivation (no PHY model) | Partial selection ($K \le M \le N$), MaxEnt, Minimax/Hull | HE/SMPC for scalar entropy; TV-norm + Trimmed-Mean |

**BibTeX Verification Notes Flagged Earlier:**
- **Paper 13 (`li2026decentralized`):** Page 1 of the PDF lists 9 authors (*Baosheng Li, Weifeng Gao, Xiumei Deng, Jin Xie, Zehui Xiong, Marie Siew, Binquan Guo, Shiwen Mao, and Zhu Han*), whereas `references.bib` currently lists only the first 3 authors (left untouched per `RULES.md`).
- **Paper 22 (`wu2025advocating`):** PDF title spells "Non-Participating" with a hyphen, while `references.bib` uses "Nonparticipating" (journal spelling).

---

## Detailed Paper Extractions

### Paper 01 — `das2024survey`
- **File:** `01-A_Survey_on_Federated_Learning_for_Reconfigurable_Intelligent_Metasurfaces-Aided_Wireless_Networks.pdf`
- **Type:** Survey (with an illustrative Expanded FL [EFL] formulation and a CE simulation); **Architecture:** Centralized FL (BS/central server orchestrating $K$ distributed UEs; DFL mentioned only briefly in one URLLC use case).
- **Wireless / Network Setting:** 6G/B5G mmWave and THz networks assisted by Reconfigurable Intelligent Metasurfaces (RIMs/RISs)—passive, active, semi-passive, discrete/contiguous, DMA, SRS-RIM, STAR-RIM, and XL-MIMO near-field architectures across centralized, distributed, hybrid, and aerial (UAV/balloon) deployments. Models direct + cascaded BS–RIM–UE channels, **AirComp** for joint BS/RIM PBF (Sec. V-C), and **orthogonal FDMA** multi-RIM uplink for RA (Sec. VI-C).
- **Resource Constraints & Optimization:** UE compute limits/stragglers, battery/energy limits, unreliable fading, bandwidth, and CSI/pilot feedback overhead. Surveys FL-based **Channel Estimation (CE)**, **Passive Beamforming (PBF)** (AirComp aggregation MSE minimization over BS receive beamformer, UE transmit power, and RIM phase shifts), and **Resource Allocation (RA)** (power, bandwidth, user–RIM association, RIM phase shifts, SNR-thresholded aggregation maximizing reliable updates per round latency, WPT/SWIPT). Introduces **EFL** ($K_1$ active training UEs, $K_2$ unseen inference UEs).
- **Privacy & Security Mechanisms:** Baseline FL raw-data/CSI locality, brief mention of upload encryption and AirComp privacy. Sec. VII-D covers **Physical-Layer Security (PLS)** (concealed eavesdroppers, pilot spoofing, STAR-RIM 360° wiretapping risk, combining PLS with FL to avoid heavy cryptography); Sec. VII-F notes RIM signal-manipulation privacy leakage. Formal DP/LDP, SecAgg, Byzantine resilience, blockchain: `Not specified in PDF`.
- **Core Contributions / Key Findings:**
  - Reviews wireless FL fundamentals (HFL/VFL, 7-step round workflow, URLLC/XR/Metaverse use cases) and RIM hardware/deployment principles.
  - Surveys conventional, centralized ML, and FL methods for CE, PBF (AirComp), and RA (multi-RIM FDMA) with complexity comparisons.
  - Formulates Expanded FL (EFL) trading slight generalization loss for lower transmission overhead.
  - *Gap w.r.t. this survey:* Almost exclusively centralized BS-coordinated FL for RIM PHY-layer tasks; omits serverless/D2D DFL topologies, formal DP/SecAgg/Byzantine protocols, and joint privacy–resource co-design in DFL.
- **Datasets / Metrics / Evaluation:** Illustrative CE simulation on DeepMIMO (20,000 ray-traced samples, $K=10$ UEs, $N=64$ RIM elements, $K_1=5$ EFL) comparing NMSE vs. SNR against LS, MMSE, and full FL; also describes a USRP/GNU Radio I/Q setup.
- **Limitations / Open Challenges Stated:** Broadband time-varying CE; multi-RIM/multi-cell PBF with interference suppression; doubly-selective channels and heterogeneous QoS in RA; 7 STAR-RIM XL-MIMO directions (near-field beam training, beam squint, ISAC, PLS/360° wiretapping, NF-WPT/SWIPT, distortion-robust aggregation, data/channel heterogeneity).

---

### Paper 02 — `hallaji2024decentralized`
- **File:** `02-2401.17319v1.pdf`
- **Type:** Survey; **Architecture:** Decentralized FL (predominantly blockchain-backed DFL, plus non-blockchain P2P/gossip DFL such as BrainTorrent and P2P-FL).
- **Wireless / Network Setting:** Overlay P2P and blockchain networks (public, private, consortium, hybrid). Wireless/mobile/IoT networks cited only qualitatively as motivating settings; wireless channel models, D2D, RIS, OTA: `Not specified in PDF`.
- **Resource Constraints & Optimization:** Discusses compute/comm overhead as a bottleneck of HE, SMC, ZKP, pruning, blockchain consensus (PoW mining delay, serialized blocks), verifier resource exhaustion in Verifiable DFL, and straggler delays. Wireless radio resource optimization: `Not specified in PDF`.
- **Privacy & Security Mechanisms:**
  - *Threats (Sec. IV, Table III):* Performance attacks—data poisoning (DDoS spam, backdoors/label flipping, Crashing DoS, GDPR "privacy poisoning"), model poisoning (objective tampering, gradient manipulation, Byzantine Gaussian noise), evasion, routing (BGP hijacking), consensus attacks (51%, Sybil, double spending). Privacy attacks—model inversion (GAN/gradient leakage), membership/feature inference, private key hijacking, smart-contract exploits.
  - *Defenses (Sec. V, Table IV):* HE (full/partial/substantial), SMC, DP (centralized/local/distributed, Gaussian/$f$-DP, user- vs. instance-level, subsampling), hybrid SMC+DP, anomaly detection (Multi-KRUM, FoolsGold, BAD), robust aggregation + blockchain consensus, gradient pruning, TEE, ZKP, knowledge distillation, regularization.
  - *Verifiable DFL (Sec. VI):* Verifying trainers (BlockFL, proof-of-correctness, VRF, reliability ranking) and workers (VFChain rotating committee).
- **Core Contributions / Key Findings:**
  - Traces DFL evolution (2018–2023) and compares 20 SOTA DFL methods (Table V) across blockchain use, encryption/DP, threat models, and attack resilience.
  - Bridges FL performance/privacy attacks with blockchain-layer vulnerabilities and scores viability/defensibility.
  - Analyzes 11 defense families and establishes the role of Verifiable DFL for trustability.
  - *Gap w.r.t. this survey:* Application-layer/blockchain lens; lacks wireless PHY/MAC dynamics (fading, D2D, RIS, AirComp), channel-aided privacy, and joint radio-resource–privacy optimization.
- **Datasets / Metrics / Evaluation:** N/A (survey; qualitative 20-method comparison in Table V).
- **Limitations / Open Challenges Stated:** Privacy–utility–compute trade-offs and auditing gaps in HE/SMC/DP; heavy compute cost of multi-threat defenses and smart contracts on edge devices; blockchain consensus/smart-contract vulnerabilities; asynchronous/heterogeneous DFL breaking SecAgg and distributed DP (forcing weaker LDP); verifier overhead and lack of privacy-preserving reputation tracking.

---

### Paper 03 — `yuan2024decentralized`
- **File:** `03-2306.01603v2.pdf`
- **Type:** Survey & Perspective; **Architecture:** Decentralized FL (contrasted with CFL and 5 CFL variants; organized into Line, Ring, Mesh, Star, and Hybrid topologies).
- **Wireless / Network Setting:** Graph/topology-level P2P protocols (pointing, gossip, broadcast, broadcast-gossip) and static/dynamic topologies. Mentions V2V, UAVs/ISLs, D2D fading/interference, and analog OTA as examples without deep PHY/MAC modeling.
- **Resource Constraints & Optimization:** Contrasts **Continual** vs. **Aggregate** DFL (Continual avoids multi-model storage/aggregation and lowers per-round payload at the cost of more rounds, order sensitivity, and forgetting; Aggregate converges faster/stabler with higher compute/comm/storage). Reviews CoCo (adaptive topology + compression), Matcha, geocentric star/hybrid leaders, transfer-learning layer freezing, and zeroth-order optimization for LLMs.
- **Privacy & Security Mechanisms:** Brief overview in Sec. V-C (P2P data poisoning, free-riding, Byzantine faults; cites blockchain, DP, trust-based push-sum, Biscotti [Multi-Krum+DP+SecAgg], BDFL random leader selection, unilateral link cut-off); discusses fairness/trust conflicts in Star DFL.
- **Core Contributions / Key Findings:**
  - Defines a 5-axis DFL taxonomy: Iteration Order, Communication Protocol, Network Topology, Paradigm (Continual vs. Aggregate), and Temporal Variability (static vs. dynamic).
  - Maps SOTA DFL works across 7 domains (CAVs, Healthcare, IIoT, Mobile Services, UAVs/Satellites, Social Networks, AGI/LLMs) and 5 topology variants.
  - *Gap w.r.t. this survey:* Algorithmic/topological perspective; treats wireless PHY/MAC optimization (power, energy, spectrum, fading, RIS, OTA noise) and formal privacy/security trade-offs only briefly.
- **Datasets / Metrics / Evaluation:** N/A (survey; 9-axis CFL vs. DFL radar comparison and 12-work summary table).
- **Limitations / Open Challenges Stated:** High communication overhead; client compute/storage load in Aggregate DFL; variant-specific cybersecurity; leaderless incentive mechanisms against free-riding; lack of central management (version confusion, deadlocks); unexplored combinations (e.g., Continual + Mesh + async DFL).

---

### Paper 04 — `chen2022decentralized`
- **File:** `04-2109.09142v3.pdf`
- **Type:** Technical Paper; **Architecture:** Fully Decentralized FL (serverless, single-hop fully connected P2P).
- **Wireless / Network Setting:** Single-hop wireless IoT network of $N$ synchronous workers over a **Gaussian Multiple Access Channel (MAC)** via **analog OTA superposition**. Worker $i$ receives $v_i^{(t)} = \sum_{k \neq i} h_k \tilde{x}_k^{(t)} + m_i^{(t)}$ with phase-compensated time-invariant channel gains $h_k$ and Gaussian channel noise $m_i^{(t)} \sim \mathcal{N}(0, \sigma_m^2)$. Uniform all-to-all mixing matrix $W = (\mathbf{1}_N - \mathbf{I})/(N-1)$.
- **Resource Constraints & Optimization:** Non-orthogonal analog OTA eliminates orthogonal bandwidth bottlenecks. Per-worker transmit power budget $P_k$ is split between signal fraction $\alpha_k$ and artificial DP noise fraction $\beta_k$ ($\alpha_k + \beta_k \le 1$), with power alignment $\sqrt{\alpha_i P_i}|h_i| = c = \min_j \sqrt{|h_j|^2 P_j}$ limited by worst effective SNR. Proves $O(1/\sqrt{TN})$ non-convex convergence rate matching centralized SGD, with leading term independent of $\epsilon$. Energy/latency/scheduling: `Not specified in PDF`.
- **Privacy & Security Mechanisms:** Provable **$(\epsilon, \delta)$-DP** via Gaussian mechanism (clipped gradients $\|g_k^{(t)}\|_2 \le g_{\max}^{(t)}$) against curious observing peer workers. Artificial noise power $\beta_i P_i$ + channel noise $m_i$ + OTA superposition of $N-1$ peers yields **per-worker privacy budget scaling $\epsilon_i = O(1/\sqrt{N})$** (Theorem 4.1), beating orthogonal P2P's $O(1)$ scaling. Byzantine/crypto/blockchain: `Not specified in PDF`.
- **Core Contributions / Key Findings:**
  - Proposes **DWFL**, serverless OTA wireless DFL with provable $(\epsilon,\delta)$-DP.
  - Proves $O(1/\sqrt{N})$ privacy amplification via analog superposition and $O(1/\sqrt{TN})$ convergence matching PS-based FL.
  - Outperforms orthogonal P2P DP-FL (which nearly fails at $\epsilon=0.1, N=10$) and centralized analog DP-FL on CIFAR-10.
- **Datasets / Metrics / Evaluation:** CIFAR-10 (exact NN architecture `Not specified in PDF`), $P \in \{20,40,60,80\}$ dBm, $N \in \{10..30\}$, $\epsilon \in \{0.1,0.25,0.5,1\}$, 160 epochs; metric: training loss (test accuracy `Not specified in PDF`).
- **Limitations / Open Challenges Stated:** Future work highlights further reducing communication cost in decentralized wireless DP-FL (assumptions also include single-hop full connectivity, sender-only static gains, worst-SNR bottleneck).

---

### Paper 05 — `alabiad2023decentralized`
- **File:** `05-2206.02981v1.pdf`
- **Type:** Technical Paper; **Architecture:** Decentralized FL model aggregation with BS-assisted control plane (no global model aggregation at BS; BS coordinates clustering, RRB scheduling, and CPU frequency via CNPC channels).
- **Wireless / Network Setting:** Partially connected half-duplex D2D network ($900\text{ m}$ cell, $400\text{ m}$ D2D range) partitioned into local devices, Cluster Heads (CHs), and **Bridge Devices (BDs)** in cluster overlaps. Orthogonal RRBs ($W=2$ MHz each) spatially reused across non-adjacent clusters; D2D path loss $148 + 40\log_{10}(d\text{ [km]})$, 4 dB shadowing, Rayleigh fading, perfect CSI, Shannon links.
- **Resource Constraints & Optimization:** Minimizes total compute + comm energy under global FL latency deadline $\tau \le T_{\max}$, single-CH/RRB assignment, single-BD overlap, and CPU frequency caps. Decomposes NP-hard MINLP into: (i) conflict-graph MWIS + greedy cluster-graph search ($O(|\mathcal{F}|^2 + N N_{\text{avg}} + NZ)$) for CH/BD/RRB scheduling and (ii) closed-form CPU frequency allocation (Lemma 2).
- **Privacy & Security Mechanisms:** Standard FL raw-data locality only; DP/LDP/SecAgg/Byzantine/blockchain/PLS: `Not specified in PDF`.
- **Core Contributions / Key Findings:**
  - Proposes **FL-EOCD** using overlapped D2D clustering and Bridge Devices to propagate models across clusters while subtracting previously known models to avoid redundancy.
  - Spatial RRB reuse increases scheduled devices by **>25%** over star-based FL when $N > Z$.
  - Cuts total energy by **~55% vs. star FL** and **~30%–35% vs. hierarchical FL**, and reduces FL time by **~30%–35% vs. star FL** and **~50% vs. hierarchical FL** with negligible accuracy impact (3–5 extra rounds at 80%, parity at >93%–96%).
- **Datasets / Metrics / Evaluation:** Non-IID MNIST (2 labels/device, 9,098-param CNN, $s=9.1$ KB, $N \in [10,50]$, $Z \in \{25,30,50\}$, 200 MC runs). Metrics: test accuracy, energy (J), FL time (s), scheduled devices vs. Star FL & Hierarchical FL.
- **Limitations / Open Challenges Stated:** Lacks analytical convergence proof; still relies on central BS for scheduling/CSI (eliminating via game theory is future work); slight initial convergence lag and ~7% fewer scheduled devices when RRBs are abundant ($Z=50$).

---

### Paper 06 — `beltran2023decentralized`
- **File:** `06-2211.08413v5.pdf`
- **Type:** Survey; **Architecture:** Decentralized FL (DFL) and Semi-Decentralized FL (SDFL), contrasted with CFL.
- **Wireless / Network Setting:** Overlay topologies (fully connected, star, ring, random/Erdős–Rényi, similarity/proxy clusters), sync/async/semi-sync gossip & P2P protocols; wireless domains (5G/6G, D2D, UAV/FANET, V2X) treated mostly via network-layer KPIs rather than PHY-layer RF models.
- **Resource Constraints & Optimization:** 3-pillar KPI taxonomy (Nodes, Communications, Models) and 3-pillar DFL optimizations: Nodes (selection, DSGD, DFedAvgM), Communications (DGD, ADMM, EXTRA, FL-EOCD, QSGD/sparsification), Models (DFedSAM, SwarmSGD, distillation, DLT reputation).
- **Privacy & Security Mechanisms:** Surveys malware (P2P botnets/rootkits), adversarial attacks (poisoning, Byzantine, Sybil/DDoS, Eclipse, Free-Rider, evasion, inversion, MIA), and defenses (DP, hybrid DP+SecAgg+HE, anomaly detection, Moving Target Defense, SMC, TEE/SGX, lightweight DLT).
- **Core Contributions / Key Findings:**
  - Proposes a 6-part DFL fundamentals taxonomy (Architecture, Topology, Comm Mechanisms, Security/Privacy, KPIs, Optimizations).
  - Compares **19 open-source DFL frameworks** (6 mature + 13 incipient) and maps SOTA works across 5 application domains (Healthcare, Industry 4.0, Mobile, Military/UAV, V2X).
  - *Gap w.r.t. this survey:* Broad horizontal DFL & software-framework coverage, but minimal wireless PHY-layer modeling (fading, power/energy/spectrum, RIS, AirComp, PLS) and no joint privacy–wireless-resource optimization (5G/6G ranked lowest priority `!` in Table X).
- **Datasets / Metrics / Evaluation:** N/A (survey; 19-framework comparison and domain dataset catalogs).
- **Limitations / Open Challenges Stated:** Prioritized challenges (Table X): Critical (`!!!`)—scalability, scenario-adaptive cybersecurity, inter-participant trust/reputation, modular frameworks; High (`!!`)—resource-constrained node participation, mobility/resilient sync, adversarial benchmarking vs. CFL, RL-based dynamic resource optimization, standardization; Low (`!`)—5G/6G communications and dynamic scheduling.

---

### Paper 07 — `lim2020federated`
- **File:** `07-1909.11875v2.pdf`
- **Type:** Survey; **Architecture:** Primarily Centralized FL and Hierarchical FL (HierFAVG), with brief mention of BlockFL and D2D cluster-head relaying only as future work.
- **Wireless / Network Setting:** Mobile Edge Computing (MEC) end–edge–cloud networks (cellular/LTE, Wi-Fi, IoT, IoV), contrasting OFDMA with Broadband Analog Aggregation (BAA/AirComp).
- **Resource Constraints & Optimization:** Communication reduction (local steps, compression/quantization, federated dropout, importance updating); resource allocation (deadline/data-aware client selection, fairness, joint radio–compute BAA/AirComp, async aggregation, Stackelberg/contract/blockchain incentives).
- **Privacy & Security Mechanisms:** Inference attacks (inversion, extraction, membership/property, GAN) and defenses (DP-SGD, random selection, SMPC, HE, hybrid HE+DP); security attacks (data/model poisoning, Sybil/FoolsGold, backdoors, free-riding) and wireless threats (DDoS, RF jamming noted in open issues).
- **Core Contributions / Key Findings:**
  - Two-branch taxonomy: *FL at mobile edge networks* (comm cost, resource allocation, privacy/security) and *FL for mobile edge networks* (IDS, caching/offloading, BS association, vehicular).
  - *Gap w.r.t. this survey:* Overwhelmingly centralized/hierarchical MEC FL; omits serverless/gossip wireless DFL and treats wireless resource allocation (Sec. IV) and privacy/security (Sec. V) in separate silos.
- **Datasets / Metrics / Evaluation:** N/A (survey; lists TFF, PySyft, LEAF, FATE).
- **Limitations / Open Challenges Stated:** Unreliable connectivity/dropouts; privacy–accuracy–compute tradeoffs; unlabeled data; inter-device interference & AirComp scalability; wireless security (DDoS, jamming); async non-IID/non-convex convergence; cooperative D2D relaying.

---

### Paper 08 — `blika2025federated`
- **File:** `08-Federated_Learning_For_Enhanced_Cybersecurity_And_.pdf`
- **Type:** Survey; **Architecture:** Primarily Centralized FL (brief P2P/DFL, blockchain FL, and HFL mentions in satellite/O-RAN use cases).
- **Wireless / Network Setting:** 5G/B5G and 6G ecosystems (IoV, UAVs, LEO/MEO satellites, IIoT, smart grids, healthcare, VR/AR) and 6G enablers: Quantum Comms, O-RAN, AirComp + IRS, VLC/RF, Zero-Touch Network Management (ZTM).
- **Resource Constraints & Optimization:** Discussed qualitatively as implementation challenges (comm bottlenecks, bandwidth/power/energy, stragglers, dropout, non-IID); no formal resource-allocation optimization taxonomy.
- **Privacy & Security Mechanisms:** Core focus—detailed 5G FL attack taxonomy (data/model poisoning, backdoors, inference/DLG/iDLG) and defenses (Central/Local/Distributed DP, PHE/SHE/FHE, SMC, hybrid SMC+DP/HE+DP, Krum/Trimmed Mean/Median/Bulyan, ZTA, QFL, XAI, AirComp intrinsic DP, IRS privacy, VLC PLS, ZTM PLA).
- **Core Contributions / Key Findings:**
  - Surveys 92 5G/B5G security/privacy FL cases across 7 verticals under EU Trustworthy AI regulations (GDPR, EU AI Act, NIS2).
  - Maps 6G threats across 5 architectural segments and evaluates how FL + 6G enablers strengthen them.
  - *Gap w.r.t. this survey:* Application- and centralized-FL-centric; minimal coverage of serverless DFL topologies/consensus or joint wireless resource–privacy optimization.
- **Datasets / Metrics / Evaluation:** N/A (survey).
- **Limitations / Open Challenges Stated:** Standalone FL insufficient for privacy/security; DP accuracy loss; HE/SMC heavy overhead and sync limits on IoT; QFL hardware/noise; O-RAN GPU cost; AirComp interference/sync; VLC blockage; ZTM attack surfaces.

---

### Paper 09 — `chen2021joint`
- **File:** `09-1909.07972v4.pdf`
- **Type:** Technical Paper; **Architecture:** Centralized FL (1 BS + $U$ wireless users).
- **Wireless / Network Setting:** Single-cell cellular OFDMA ($R$ RBs, $1\text{ MHz}$/RB uplink, $20\text{ MHz}$ downlink), Rayleigh fading + path loss, inter-cell interference, CRC-checked exponential SINR waterfall **packet error rate (PER)** (corrupted updates dropped without retransmission).
- **Resource Constraints & Optimization:** MINLP jointly optimizing user selection, uplink RB allocation, and transmit power to minimize expected FL loss under delay ($\le \gamma_T$), energy (CPU + uplink $\le \gamma_E$), peak power, and 1-RB orthogonality. Solved via closed-form transmit power + **Hungarian bipartite matching** ($O(U^2 R)$).
- **Privacy & Security Mechanisms:** Standard FL locality only; DP/encryption/SecAgg/Byzantine/PLS: `Not specified in PDF`.
- **Core Contributions / Key Findings:**
  - Models wireless PER in FL aggregation and proves a closed-form strongly convex convergence bound (Theorem 1) revealing a non-vanishing gap from partial participation and PER.
  - Decouples joint learning–comms MINLP into closed-form power control + optimal Hungarian RB/user matching.
  - Improves accuracy by up to 1.4%–4.1% over random/FL-agnostic baselines; theory matches simulation within <9%.
- **Datasets / Metrics / Evaluation:** Synthetic linear regression (FNN) and MNIST (FNN + CNN, $U=15$). Metrics: loss, convergence gap, identification accuracy.
- **Limitations / Open Challenges Stated:** Strongly convex twice-differentiable theory (non-convex deferred); single-output model; static resource allocation across rounds; no inter-cell interference coordination; single-packet upload; ignores BS energy and local compute delay in $\gamma_T$.

---

### Paper 10 — `yang2021energy`
- **File:** `10-1911.02417v2.pdf`
- **Type:** Technical Paper; **Architecture:** Centralized FL (1 BS + $K$ users running DANE-based local GD).
- **Wireless / Network Setting:** Single-cell cellular FDMA ($B=20\text{ MHz}$, $K=50$ users), path loss + 8 dB log-normal shadowing, error-free Shannon capacity links; downlink time/energy neglected.
- **Resource Constraints & Optimization:** Minimizes total CPU + uplink transmission energy over $(\mathbf{t},\mathbf{b},\mathbf{f},\mathbf{p},\eta)$ subject to completion time $\le T$, bandwidth $B$, peak CPU frequency, and max transmit power. Iterative alternating solver ($O(L_{\text{it}}SK)$ linear in $K$) combining Dinkelbach ($\eta^*$), closed-form $(t_k^*, f_k^*)$, and Lambert-$W$ water-filling $(b_k^*, p_k^*)$, initialized via globally optimal bisection for completion-time minimization.
- **Privacy & Security Mechanisms:** Standard FL locality only; DP/encryption/SecAgg/Byzantine/PLS: `Not specified in PDF`.
- **Core Contributions / Key Findings:**
  - Derives DANE local ($v\log_2(1/\eta)$) and global ($a/(1-\eta)$) iteration complexities plus quadratic regularization for bounded non-convex losses.
  - Proves convexity of completion-time feasibility in $\eta$ and gives linear-complexity closed-form energy minimization.
  - Reduces total energy by up to 59.5% vs. Random Selection, 53.9% vs. fixed-$\eta$ FDMA, and 12.8% vs. equal-BW FDMA; cuts completion time up to 27.3% vs. TDMA.
- **Datasets / Metrics / Evaluation:** BlogFeedback (60k samples, 281 features) + IID/non-IID digit-shard test. Metrics: loss, iteration counts, completion time (s), total/compute/comm energy (J).
- **Limitations / Open Challenges Stated:** Single-output model; offline static channel allocation; error-free Shannon links (no PER/interference); neglects downlink/BS energy; Algorithm 3 reaches local optimum.

---

### Paper 11 — `zhai2024decentralized`
- **File:** `11-2310.05075v1.pdf`
- **Type:** Technical Paper; **Architecture:** Fully Decentralized FL (serverless ad hoc D2D over undirected graph $G=(V,E)$ with symmetric doubly stochastic mixing matrix $\mathbf{W}$).
- **Wireless / Network Setting:** In-band full-duplex (IBFD) MIMO D2D wireless network ($N_T$ TX, $N_R$ RX antennas/device, assumed self-interference cancellation), block-fading Rayleigh MIMO MAC, AWGN, simultaneous analog **MIMO Over-the-Air Computation (OA-DFL)** with global CSI and unified clock sync.
- **Resource Constraints & Optimization:** Per-device power cap $\|\mathbf{u}_i\|^2 \le P_0/2$, antenna DoF, topology sparsity constraints. Jointly optimizes multicast beamformers $\mathbf{u}$, receive combiners $\mathbf{f}$, and mixing matrix $\mathbf{W}$ per round via Alternating Optimization (QCQP dual for $\mathbf{u}$, closed-form $\mathbf{f}$, convex interior-point for $\mathbf{W}$ leveraging monotonicity in spectral parameter $\delta(\mathbf{W})$). Complexity: $O(J_{\max}(I_{1\max}M N_T^{3.5} + I_{2\max}M^7))$.
- **Privacy & Security Mechanisms:** Standard FL/DFL locality only; DP/encryption/SecAgg/Byzantine/PLS: `Not specified in PDF`.
- **Core Contributions / Key Findings:**
  - Proposes MIMO OA-DFL integrating full-duplex MIMO AirComp with doubly stochastic consensus over arbitrary connected graphs.
  - Proves non-convex convergence bound depending monotonically on $\delta(\mathbf{W})$ and wireless AirComp error matrices.
  - Reveals topology–antenna tradeoff: sparser topologies reduce AirComp NMSE and improve accuracy when antennas are scarce, whereas denser topologies improve worst-case device accuracy when antennas are abundant; achieves $M\times$ ($30\times$) lower latency than sequential OA and $2\times$ lower than centralized FL.
- **Datasets / Metrics / Evaluation:** Non-IID class-disjoint MNIST ($M=30$ devices, 21,880-param CNN, 30 MC trials). Metrics: min & avg test accuracy, communication NMSE (dB) vs. antennas, SNR, device count.
- **Limitations / Open Challenges Stated:** Static topology, global CSI, unified clock sync, ideal IBFD self-interference cancellation, $O(M^7)$ mixing-matrix complexity; local compute energy/battery not modeled.

---

### Paper 12 — `zhang2026decentralized`
- **File:** `12-2602.14051v1.pdf`
- **Type:** Technical Paper; **Architecture:** Fully Decentralized FL with fully decentralized control (two-hop localized policy iteration; no central FL server or MDP controller).
- **Wireless / Network Setting:** Connected D2D wireless network with symmetric doubly stochastic mixing matrix $\mathbf{A}$, Rayleigh links modeled as finite-state Markov channels (FSMC), co-channel interference from simultaneous neighbors, and SINR-dependent exponential waterfall **PER** (dropped packets omitted from aggregation).
- **Resource Constraints & Optimization:** Energy harvesting (EH) devices with finite rechargeable batteries ($b_{\max}$), stochastic EH arrivals, strict energy causality ($e_{i,t}^{\text{cmp}} + e_{i,t}^{\text{com}} \le b_{i,t}$), and discrete transmit power levels. Joint scheduling & discrete power control cast as a finite-horizon multi-agent MDP and solved via **fully decentralized two-hop Policy Iteration** (offline two-hop Q-value averaging + multiplicative weights, lightweight online lookup).
- **Privacy & Security Mechanisms:** Standard FL/DFL locality only; DP/encryption/SecAgg/Byzantine/PLS: `Not specified in PDF`.
- **Core Contributions / Key Findings:**
  - Proves non-convex convergence bound for EH wireless DFL quantifying persistent error from partial participation and SINR-dependent D2D packet drops (Theorem 1).
  - Designs decentralized two-hop policy iteration eliminating central coordination and exponential global state-action spaces, with geometric asymptotic optimality $O(D^R)$ (Theorem 2).
  - Using real-world solar irradiance traces, closely matches centralized optimal PI and beats myopic SCA and uncoordinated baselines across IID/non-IID splits and battery sizes (2-hop achieves 84.2% IID / 79.9% non-IID vs. 75.9% / 65.2% for 1-hop).
- **Datasets / Metrics / Evaluation:** Fashion-MNIST (CNN) and CIFAR-10 (ResNet-18), IID & $\text{Dir}(0.8)$ non-IID, paired with real solar irradiance traces. Metrics: test accuracy vs. slots, battery size, hop scope ($k\in\{0..3\}$), iterations $R$.
- **Limitations / Open Challenges Stated:** Tabular localized Q-functions scale poorly in dense graphs ($O(d^2)$ two-hop neighborhoods—neural function approximation/link pruning noted); fixed 2-hop scope; offline policy recomputation required when topology/channel/EH statistics shift.

---

### Paper 13 — `li2026decentralized`
- **File:** `13-TMC-Baosheng-Accept_Version.pdf`
- **Exact PDF Authors:** Baosheng Li, Weifeng Gao, Xiumei Deng, Jin Xie, Zehui Xiong, Marie Siew, Binquan Guo, Shiwen Mao, and Zhu Han.
- **Type:** Technical Paper; **Architecture:** Fully Decentralized FL (serverless P2P over mobile computing networks / MANETs).
- **Wireless / Network Setting:** Time-varying topology $G^t=(V,E^t)$ with dynamic adjacency $A^t$ and doubly stochastic mixing matrix $W^t$ as mobile devices reposition ($300\text{ m}$ radius, connection prob. $p \in \{0.3, 0.5, 0.7\}$). Direct D2D FDMA links ($r_{i,j} = b_{i,j}\log_2(1 + p_{i,j}h_{i,j}/N_0)$) with path loss $128.1 + 37.6\log_{10}(d)$; link failures captured via $a_{ij} \in \{0,1\}$.
- **Resource Constraints & Optimization:** Joint one-round MINLP minimizing $\tilde{\Gamma}\cdot((1-\alpha)\psi + \alpha e)$ over worst-case compute+comm latency $\psi$, total energy $e$, bandwidth $\le B$, per-device power $\le P_i^{\max}$, CPU frequency $f_i \in [f_i^{\min}, f_i^{\max}]$, and mixing matrix $W^t$. Decomposed into: (i) KKT primal-dual BW & CPU allocation, (ii) convex CVX power allocation, and (iii) **Topology-Aware Frank-Wolfe** + doubly stochastic projection for $W^t$.
- **Privacy & Security Mechanisms:** Formal privacy/security/threat model: `Not specified in PDF` (assumes benign devices). Qualitatively notes exchanging compact class-level prototypes ($c \ll d$) instead of mini-batch gradients reduces gradient-inversion risk.
- **Core Contributions / Key Findings:**
  - Proposes **DFL-TL**, introducing neighborhood heterogeneity metric $\tilde{\Gamma}$ combining SLEM ($\rho$) and inter-device divergence, approximated via lightweight class prototypes ($O(n\cdot c\cdot K)$, independent of model size $d$).
  - Proves $O(1/s)$ convergence for Topology-Aware Frank-Wolfe and non-convex convergence for time-varying DFL.
  - Achieves ~2.6% higher accuracy on HAR, ~3× fewer rounds to >80% accuracy on PAMAP2, nearly 4× energy reduction vs. DFedAvg at target loss 0.1, lowest latency, and ~94% accuracy with ResNet-18.
- **Datasets / Metrics / Evaluation:** HAR (30 devices, feature shift), PAMAP2 (9 devices, feature shift + label skew), plus CIFAR-100 illustration; 5-layer CNN and ResNet-18 vs. DFedAvg, DFedAvgM, DFedSAM, STL-FW, CDF-S.
- **Limitations / Open Challenges Stated:** Spectral-gap/stationary graph assumption can fail under poor connectivity or energy depletion; assumes benign devices without stragglers; needs larger-scale and richer wireless validation.

---

### Paper 14 — `xie2024decentralized`
- **File:** `14-2401.07122v1.pdf`
- **Type:** Technical Paper; **Architecture:** Fully Decentralized FL with **asynchronous** peer-to-peer parameter sharing (multi-branch local $w_i$ + shared $w_{i|\text{sh}}$).
- **Wireless / Network Setting:** Large-scale IoT network modeled via homogeneous PPP in Voronoi cells ($500\text{ m}$ radius), Rayleigh block fading, path loss $d^{-\alpha}$ ($\alpha=4$), out-of-cell interference, AWGN, orthogonal spectrum bands $B_i$ ($\sum B_i \le 10\text{ MHz}$), and SINR-threshold scheduling ($\text{SINR}_{j,i} > \gamma$) with bounded async staleness $\Gamma = \Gamma_W + \Gamma_T$.
- **Resource Constraints & Optimization:** Total bandwidth cap $B$, stochastic waiting + transmission delay/staleness $\Gamma$, SINR threshold $\gamma$, 16-bit parameter quantization, and GPU training latency $T$. Convex min-delay / max-min rate bandwidth allocation solved in closed form via KKT (Proposition 1) alongside SINR-threshold scheduling to minimize $\Gamma$ and tighten convergence bound $U(\Gamma)$.
- **Privacy & Security Mechanisms:** Standard FL locality only; formal privacy/security/threat model: `Not specified in PDF`.
- **Core Contributions / Key Findings:**
  - Applies **Shapley-Folkman lemma** to bound normalized duality gap by $2\alpha_{\max}$ ($2/I$ under uniform partitions), proving the problem becomes progressively less non-convex as device count $I$ grows.
  - Designs asynchronous distributed gradient-projection DFL with $O(1/(IJ))$ convergence rate showing explicit $\Gamma^2$ delay degradation.
  - Derives closed-form KKT bandwidth allocation + SINR-threshold scheduling ($\gamma=0\text{ dB}$ balances waiting vs. transmission delay).
  - Outperforms FedAv, AdaFL, FedAP, FedSA, and uniform/random BWA on MNIST and CIFAR-10.
- **Datasets / Metrics / Evaluation:** Uniformly partitioned MNIST and CIFAR-10 ($I \in \{5,10,15\}$), 9-layer CNN. Metrics: training loss and test accuracy vs. iterations, $I$, $\Gamma$, and $\gamma$.
- **Limitations / Open Challenges Stated:** Assumes uniform/IID data for $2/I$ duality gap reduction and homogeneous compute latency $T$; $\gamma$ requires grid search; future work targets non-IID divergence and small-sample gradient methods.

---

### Paper 15 — `salama2023decentralized`
- **File:** `15-2311.01186v1.pdf`
- **Type:** Technical Paper (with comparative review in Sec. II); **Architecture:** Decentralized FL over one-hop Wireless Mesh Networks (benchmarked against CFL).
- **Wireless / Network Setting:** One-hop WMN with PPP-distributed edge devices ($\lambda \in [10^{-3}, 10^{-1}]$ in $500\text{ m}$ disk, one-hop radius $200\text{ m}$), **Slotted ALOHA** MAC ($p=0.3$), Rayleigh fading, path loss $r^{-\alpha}$, physical interference model (analytical SIR $\ge \theta$; simulated SINR $\ge -16\text{ dBm}$ with orthogonal one-hop channels).
- **Resource Constraints & Optimization:** Targets edge communication/compute overhead, density-driven co-channel interference, and diffusion delay. Applies **Genetic Algorithm (GA)-based CNN compression** (pruning filters/dense units to nearly half size) and conceptually outlines HMM-based device weighting. Formal energy/power/BW optimization: `Not specified in PDF`.
- **Privacy & Security Mechanisms:** Raw-data locality (GDPR) and SPoF elimination; evaluates **Krum** and **Median** alongside FedAvg in DFL, but explicitly does **not** simulate malicious attacks; no DP/crypto/formal threat model.
- **Core Contributions / Key Findings:**
  - Uses stochastic geometry (PPP + Laplace transform of interference under Slotted ALOHA) to derive closed-form transmission success probability $p_{\text{succ}}$ and spatial convergence condition.
  - Embeds realistic wireless transmission success into a FedML/PyTorch WMN DFL simulator.
  - Shows DFL closely approaches CFL at $\lambda=0.01$ (97.59% vs. 98.92% at 200 epochs; 13.8% diffusion-delay overhead to reach 95%), reveals inverse density–accuracy scaling due to interference, and retains >93% accuracy with GA-compressed models across FedAvg, Median, and Krum.
- **Datasets / Metrics / Evaluation:** EMNIST digits (60k images, GA-compressed CNN, 200 iterations, 20-fold avg). Metrics: $P(\text{SINR}\ge\gamma)$, accuracy, cross-entropy loss, epochs to 95%.
- **Limitations / Open Challenges Stated:** ~13.8% decentralized diffusion latency overhead; accuracy degrades at high density $\lambda$; attacks not modeled. Future work: low-power WMN protocols (e.g., Thread) and blockchain integration with compressed DFL.

---

### Paper 16 — `wei2020federated`
- **File:** `16-1911.00222v2.pdf`
- **Type:** Technical Paper; **Architecture:** Centralized FL (1 honest server + $N$ clients, full and $K$-client random scheduling).
- **Wireless / Network Setting:** Abstracted uplink/downlink channels (no PHY fading/interference model); assumes uplink is less exposed ($L \le T$ exposures via dynamic slot/band switching) than broadcast downlink ($T$ exposures).
- **Resource Constraints & Optimization:** Physical wireless/energy/BW constraints: `Not specified in PDF`. Optimizes algorithmic privacy–comm–utility levers: max communication rounds $T$, total clients $N$, proximal regularization, and partial **$K$-client random scheduling** ($1 < K < N$).
- **Privacy & Security Mechanisms:**
  - *Threat model:* Honest central server; external eavesdroppers observing uplink ($L \le T$) and broadcast downlink ($T$) parameters.
  - *Mechanism:* **NbAFL** — parameter clipping ($\|w_i\|\le C$) + client-side Gaussian noise before upload + conditional server-side downlink Gaussian noise when $T > L\sqrt{N}$ (full) or $T > \epsilon/\gamma$ ($K$-random subsampling amplification), guaranteeing global $(\epsilon,\delta)$-DP.
- **Core Contributions / Key Findings:**
  - Proves global $(\epsilon,\delta)$-DP for NbAFL under full and $K$-random scheduling (Theorem 1, Lemma 4).
  - Derives closed-form convergence bounds under convex + PL-condition assumptions (Theorems 2–3).
  - Reveals four foundational DP-FL tradeoffs: privacy–utility, larger $N$ improves utility at fixed $\epsilon$, existence of an **optimal round count $T$**, and existence of an **optimal partial scheduling size $K < N$** beating full participation.
- **Datasets / Metrics / Evaluation:** MNIST (single-hidden-layer 256-unit MLP, $N \in \{50..100\}$, $K \in [10,50]$, $\epsilon \in \{50..100\}$, $\delta=0.01$, $T \le 40$). Metrics: training loss vs. theory and test accuracy.
- **Limitations / Open Challenges Stated:** Explicit limitations section `Not specified in PDF`; assumptions include convex + PL loss, full-batch updates, equal dataset sizes, and an honest (not honest-but-curious) server.

---

### Paper 17 — `liu2021privacy`
- **File:** `17-2006.05459v4.pdf`
- **Type:** Technical Paper; **Architecture:** Centralized FL (1 single-antenna edge server + $K$ single-antenna edge devices).
- **Wireless / Network Setting:** Shared noisy uplink with **uncoded analog gradient transmission** over flat-fading blocks (AR(1) Rician for online CSI), perfect CSI, noiseless downlink. Compares **OMA (TDMA)** ($I=KT$) vs. **NOMA / AirComp** ($I=T$, symbol-synchronized gradient alignment) under AWGN.
- **Resource Constraints & Optimization:** Per-block power cap $\mathbb{E}[\|x_k^{[i]}\|^2] \le P$ ($\text{SNR}_{\max}$) and fixed block budget $I$ under cumulative $(\epsilon,\delta)$-DP. Offline convex optimization via KKT/bisection gives closed-form **adaptive power allocation (PA)** (Theorems 1–2), paired with heuristic **online PA** using MMSE Rician CSI prediction and gradient clipping.
- **Privacy & Security Mechanisms:**
  - *Threat model:* **Honest-but-curious edge server**; peer devices implicitly trusted.
  - *Mechanism:* **Channel-noise-induced $(\epsilon,\delta)$-DP** via uncoded transmission and transmit power scaling. Proves injecting artificial Gaussian noise is **suboptimal**—power scaling alone achieves the same DP with strictly less transmit power, further amplified by NOMA superposition.
- **Core Contributions / Key Findings:**
  - Proves **"Privacy for Free"** for OMA (Theorem 1) and NOMA (Theorem 2): below a closed-form $\text{SNR}_{\max}$ threshold (relaxed by larger local datasets $D_k$), full-power uncoded transmission satisfies $(\epsilon,\delta)$-DP with zero accuracy loss.
  - Shows optimal adaptive PA concentrates power in later iterations (as early noise decays exponentially) and monotonically improves with block budget $I$ (unlike static PA).
  - Demonstrates NOMA/AirComp substantially outperforms OMA under DP constraints, especially at large $I$ and $K$.
- **Datasets / Metrics / Evaluation:** Synthetic ridge regression ($K=10, d=10$) and MNIST regularized multinomial logistic regression ($d=7650$) vs. static PA and non-private baselines. Metrics: normalized optimality gap, training loss, test error probability.
- **Limitations / Open Challenges Stated:** Small model fitting in one coherence block, perfect CSI, ideal downlink, smooth+PL loss, trusted peers; NOMA degrades more under dataset-size skew. Future work: multi-block large models, channel-inversion threshold under DP, honest-but-curious peers, **multi-hop D2D topologies**, non-IID objectives, digital quantization + channel noise.

---

### Paper 18 — `yan2024overtheair`
- **File:** `18-2305.03547v1.pdf`
- **Type:** Technical Paper; **Architecture:** Centralized FL (BS + $N$ edge devices running DP-OTA-FedAvg).
- **Wireless / Network Setting:** Uncoded analog OTA gradient aggregation over a shared wireless MAC with perfect time sync, time-invariant complex fading $h_k$, phase pre-compensation, power scaling, and AWGN at BS reused for privacy.
- **Resource Constraints & Optimization:** Peak per-device power ($P^{\text{dev}}$ uniform or $P_k$ heterogeneous), **overall sum power budget** $P^{\text{tot}}$ across $I$ rounds, fixed total training steps $T$ ($E=T/I$ local steps/round), and per-round $(\epsilon,\xi)$-DP budget. Decouples minimizing optimality gap into P2 (device scheduling $\mathcal{K}$ + alignment factor $\theta$) and P3 (aggregation rounds $I$), solved via reduced-search-space closed-form candidate sets (Algorithms 1–2).
- **Privacy & Security Mechanisms:** Honest-but-curious BS; per-round $(\epsilon_k,\xi)$-DP solely from wireless channel noise (no artificial noise), where $\epsilon_k = \frac{2\$\nu}{\sigma}\sqrt{2\ln(1.25/\xi)}$ links alignment coefficient $\nu$ directly to privacy vs. aggregation error.
- **Core Contributions / Key Findings:**
  - Quantifies per-round $(\epsilon_k,\xi)$-DP vs. alignment $\nu$ and proves both strongly convex (Theorem 1) and non-convex (Theorem 2) convergence bounds.
  - Jointly resolves two coupled tradeoffs under power + privacy budgets: scheduled count $|\mathcal{K}|$ vs. alignment $\theta$ (straggler bottleneck vs. variance) and rounds $I$ vs. local steps $E$ (channel distortion vs. local drift).
  - Proves optimal P2 lies in at most $|\mathcal{Q}|+1$ closed-form candidates and gives an analytical criterion for partial participation beating full participation (Lemma 7).
  - Outperforms uniform/full scheduling on MNIST (especially under poor worst-case channel $h_{\min}=0.1$).
- **Datasets / Metrics / Evaluation:** IID MNIST ($N=100$, CNN with $d=21{,}840$, $T=200$, $P_k=1\text{ W}$, $P^{\text{tot}}=1000\text{ W}$). Metrics: test accuracy and training loss vs. uniform/full scheduling and random $I$.
- **Limitations / Open Challenges Stated:** Explicit limitations section `Not specified in PDF`; assumptions include equal-sized IID datasets, time-invariant channels, perfect synchronization, and relaxed integer $E=T/I$.

---

### Paper 19 — `liu2021reconfigurable`
- **File:** `19-2011.10282v4.pdf`
- **Type:** Technical Paper; **Architecture:** Centralized FL ($N$-antenna PS + $M$ single-antenna devices + $L$-element passive RIS).
- **Wireless / Network Setting:** Analog OTA wireless MAC assisted by a passive RIS (continuous and $b$-bit discrete unit-modulus phase shifts), direct + cascaded channels, AWGN, perfect CSI, block fading (plus time-varying Rician fading), error-free OMA upload of scalar gradient means/variances.
- **Resource Constraints & Optimization:** Per-device transmit power cap $P_0$, unit-norm PS beamformer, unit-modulus RIS phase shifts, binary device selection under near–far stragglers and unequal dataset sizes $K_m$. Minimizes unified convergence loss metric $d(\mathcal{M},\mathbf{f},\boldsymbol{\theta})$ via **Gibbs sampling** (device selection) + **SCA Lagrange duality** (beamformer & RIS), complexity $O(J_{\max}I_{\max}M^4)$ vs. $O(I_{\max}(N^6+L^6))$ for DC matrix lifting.
- **Privacy & Security Mechanisms:** Standard FL locality only; explicit DP/encryption/Byzantine defenses: `Not specified in PDF`.
- **Core Contributions / Key Findings:**
  - Designs local-statistics OTA transceiver strictly enforcing per-device power caps with closed-form MSE-optimal equalization (Lemma 2).
  - Proves convergence rate and asymptotic gap depend monotonically on a single unified parameter-free metric $d(\mathcal{M},\mathbf{f},\boldsymbol{\theta})$ combining selection and communication errors.
  - Approaches error-free accuracy under severe two-cluster near–far stragglers, requires far fewer RIS elements ($L\ge 10/30$ vs. $30/60$), tolerates $b\ge 3$-bit phase quantization, and generalizes to mini-batch FedAvg and time-varying Rician fading.
- **Datasets / Metrics / Evaluation:** IID Fashion-MNIST ($M=40$, CNN $D=21{,}921$, equal & unequal $K_m$, 50 MC trials). Metric: test accuracy vs. Error-Free, DC w/o Device Selection, DC w/o RIS, Diff. Geometry w/o RIS.
- **Limitations / Open Challenges Stated:** Strongly convex smooth theory; Conclusion identifies **non-i.i.d. data** and **gradient compression/quantization** as key future directions.

---

### Paper 20 — `fang2024byzantine`
- **File:** `20-2406.10416v4.pdf`
- **Type:** Technical Paper; **Architecture:** Fully Decentralized FL (serverless P2P over arbitrary undirected graph $\mathcal{G}=(\mathcal{V},\mathcal{E})$).
- **Wireless / Network Setting:** Graph-level P2P communication (12 static topologies + time-varying graphs with 20% disconnection probability); physical-layer wireless channel model: `Not specified in PDF`.
- **Resource Constraints & Optimization:** Zero extra communication rounds over standard FedAvg (1 exchange/neighbor/round vs. LEARN's $\lceil\log_2 t\rceil+1$) and $O(d|\mathcal{N}_i|)$ aggregation complexity. Evaluates communication volume (MB) and runtime (s). Wireless power/energy/BW budgets: `Not specified in PDF`.
- **Privacy & Security Mechanisms:**
  - *Threat model:* Full-knowledge worst-case Byzantine adversary (20% default, up to 80%) crafting arbitrary/neighbor-specific poisoned updates; benign clients know neither attacks, graph $\mathcal{G}$, nor malicious neighbor ratio $c_i$.
  - *Defense (**BALANCE**):* Uses each client's own intermediate model as a similarity reference with exponentially decaying threshold $\|\mathbf{w}_i^{t+1/2}-\mathbf{w}_j^{t+1/2}\| \le \gamma\exp(-\kappa\lambda(t))\|\mathbf{w}_i^{t+1/2}\|$, filtering magnitude & direction anomalies before weighted averaging.
  - *Privacy:* Explicitly out of scope (Sec. 2.2).
- **Core Contributions / Key Findings:**
  - Achieves Byzantine robustness in DFL on incomplete graphs without knowing malicious ratios or adding communication rounds.
  - Proves optimal Byzantine-free convergence rates (linear strongly convex; $O(1/T)$ non-convex) to a neighborhood given a connected benign subgraph $\mathcal{G}_B$.
  - Beats 8 baselines (FedAvg, Krum, Trim-mean, Median, FLTrust, UBAR, LEARN, SCCLIP) across 5 datasets, 9 attacks (LF, Feature, Gaussian, Krum, Trim, Backdoor, Adaptive, LIE, Dissensus), 12 graphs, time-varying graphs, extreme Non-IID, and up to 50%–80% attackers.
- **Datasets / Metrics / Evaluation:** Synthetic (linear reg), MNIST & Fashion-MNIST (CNN, Non-IID), HAR (30 users, log. reg), CelebA (200k images, CNN). Metrics: Max.MSE, Max.TER, Max.ASR, Consensus Error, Comm (MB), Runtime (s).
- **Limitations / Open Challenges Stated:** Theory assumes IID gradients and connected benign subgraph $\mathcal{G}_B$; privacy out of scope; heterogeneous $\alpha$/mixed rules weaken defense; future work: dynamically selecting aggregation rules and $\alpha$.

---

### Paper 21 — `kim2020blockchained`
- **File:** `21-1808.03949v2.pdf`
- **Type:** Technical Paper (Letter); **Architecture:** Blockchained FL (**BlockFL** — serverless decentralized FL with $N_D$ devices and $N_M$ miners maintaining a distributed ledger).
- **Wireless / Network Setting:** 3GPP LTE Cat. M1 wireless network ($300\text{ kHz}$ uplink/downlink/miner BW, SNR $8\text{–}10\text{ dB}$), AWGN device–miner links and FDMA miner–miner cross-verification/block-propagation links.
- **Resource Constraints & Optimization:** Models end-to-end learning completion latency $T_o$ (local/global compute, uplink/downlink, cross-verification, PoW mining $\text{mean } 1/\lambda$, block propagation, and geometric forking restarts). Derives closed-form **latency-optimal PoW block generation rate $\lambda^*$** (Proposition 1); evaluates miner battery participation threshold $\theta_e$ and convex latency vs. device count $N_D$.
- **Privacy & Security Mechanisms:** Raw-data locality; PoW consensus (notes PoS/BFT alternatives); miner cross-verification checking sample size $N_i$ vs. compute time (Intel SGX); proportional data & mining rewards; ACK fork detection; resilience to miner malfunctions (eliminating SPoF) and decaying malicious-miner overtake probability.
- **Core Contributions / Key Findings:**
  - Replaces central FL server with a 7-step blockchain-verified wireless FL workflow with proportional incentives.
  - Derives closed-form latency-optimal $\lambda^*$ balancing mining delay vs. forking (within 1.5% of simulated optimum).
  - Achieves lower completion latency than vanilla FL under miner malfunctions while matching accuracy, and characterizes optimal $N_D$ and overtake probability decay.
- **Datasets / Metrics / Evaluation:** Distributed MSE regression (SVRG + distributed approx. Newton; specific dataset name `Not specified in PDF`), $N_D=N_M=10$ default, LTE Cat. M1 params. Metrics: avg learning completion latency, test accuracy, overtake probability.
- **Limitations / Open Challenges Stated:** Rewards only sample *size* $N_i$ (incorporating **data quality** noted as improvement); PoS/BFT alternatives add complexity; synchronous PoW approximation yields latency upper bound.

---

### Paper 22 — `wu2025advocating`
- **File:** `22-2310.07171v7.pdf`
- **Type:** Technical Paper; **Architecture:** Centralized FL (server coordinating $M$ participating clients, selecting $K$ per round, generalizing to $N$ total clients including non-participating/silent clients).
- **Wireless / Network Setting:** Motivated by cross-device edge/IoT networks with unstable links, client churn, and limited compute/comm resources causing abstention; explicit PHY channel model: `Not specified in PDF`.
- **Resource Constraints & Optimization:** Partial client selection ($K \le M \le N$), one-time scalar empirical entropy upload, dynamic server table for churn. Proposes Maximum Entropy Aggregation ($\alpha_i \propto \exp(\hat{H}_i)$) and two diversity-seeking client selectors: **Minimax Gradient Similarity** and **Convex Hull (Quickhull)**.
- **Privacy & Security Mechanisms:** Scalar empirical entropy upload protectable via low-overhead HE/SMPC; integrates TV-norm penalty and Trimmed-Mean against symmetric label noise. Differential privacy: `Not specified in PDF`.
- **Core Contributions / Key Findings:**
  - Proves three VC-dimension OOD generalization bounds for non-participating clients (entropy-aware, mutual-information correlation gap, and cross-entropy discrepancy).
  - Derives Maximum Entropy Aggregation and Minimax / Convex Hull client selection to cover unseen distributions with minimal redundancy.
  - Consistently improves OOD accuracy over 9 baselines across 5 datasets (EMNIST-10, CIFAR-10, Shakespeare, CIFAR-100, NICO) and remains resilient under noisy labels with TV-norm / Trimmed-Mean.
- **Datasets / Metrics / Evaluation:** EMNIST-10, CIFAR-10 (CNN), Shakespeare (RNN), CIFAR-100, NICO Animal (ResNet-18); 100 clients (40 participating, 60 non-participating), Dirichlet non-IID. Metrics: ID & OOD test accuracy (% ± std).
- **Limitations / Open Challenges Stated:** Empirical entropy verified only under label skew (assumes stationary distributions; degraded by noisy labels); Convex Hull trails Minimax on complex ResNet-18 tasks; future work: balancing rare-example emphasis vs. overall distribution performance.
