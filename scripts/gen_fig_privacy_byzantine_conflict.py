"""Generate Fig. F3: Physical-Layer Clash Between Analog AirComp DP and Digital Byzantine Filtering."""
import pathlib

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT_PDF = ROOT / "figures" / "fig_privacy_byzantine_conflict.pdf"
PREVIEW_PNG = pathlib.Path(
    r"C:\Users\abdul\.gemini\antigravity\brain\126616cd-7d37-40dc-bc8b-bb4b2295dc6e\scratch\fig_f3_preview.png"
)

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Arial"],
    "mathtext.fontset": "dejavusans",
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

NAVY = "#0B3954"
BLUE = "#00629B"
TEAL = "#1F7A8C"
AMBER = "#C87D20"
CORAL = "#C0392B"
SLATE = "#34495E"
LIGHT_BLUE = "#EBF4FA"
LIGHT_TEAL = "#E8F6F5"
LIGHT_CORAL = "#FDEDEC"
LIGHT_AMBER = "#FEF6E4"

fig = plt.figure(figsize=(7.16, 3.35), dpi=300)
ax = fig.add_axes([0.005, 0.01, 0.99, 0.98])
ax.set_xlim(0, 100)
ax.set_ylim(0, 47.5)
ax.axis("off")

def box(x, y, w, h, fc, ec, lw=1.05, r=0.9, ls="-", zorder=2):
    p = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0.2,rounding_size={r}",
        facecolor=fc, edgecolor=ec, linewidth=lw, linestyle=ls, zorder=zorder
    )
    ax.add_patch(p)

# =====================================================================
# LEFT PANEL (a): Uncoded Analog AirComp DP (DWFL / DP-OTA-FedAvg)
# =====================================================================
box(0.8, 7.8, 47.6, 38.4, LIGHT_BLUE, BLUE, lw=1.15, r=1.0, zorder=1)
ax.text(24.6, 44.3, "(a) Analog AirComp DP (DWFL / DP-OTA-FedAvg)",
        ha="center", va="center", fontsize=7.55, fontweight="bold", color=BLUE)
ax.text(24.6, 41.7, "Waveform superposition amplifies privacy, but blocks per-peer screening",
        ha="center", va="center", fontsize=5.7, color=SLATE, style="italic")

# Left peers (shifted slightly lower so header tag has plenty of air)
peers_a = [
    (6.2, 33.8, "Peer 1", "Clean", "white", BLUE, NAVY),
    (6.2, 27.3, "Peer 2", "Clean", "white", BLUE, NAVY),
    (6.2, 20.8, "Byz.", "Poisoned", LIGHT_CORAL, CORAL, CORAL),
]
for px, py, plbl, psub, pfc, pec, ptc in peers_a:
    box(px - 4.0, py - 2.25, 8.0, 4.5, pfc, pec, lw=1.0, r=0.7, zorder=4)
    ax.text(px, py + 0.72, plbl, ha="center", va="center", fontsize=6.05, fontweight="bold", color=ptc, zorder=5)
    ax.text(px, py - 1.08, psub, ha="center", va="center", fontsize=5.15, color=ptc, zorder=5)

# Cleanly positioned tag above link arrows (zero overlap with Peer 1)
ax.text(16.8, 38.3, r"Clip + Power Split ($\alpha_k$ signal, $\beta_k$ AN)",
        ha="center", va="center", fontsize=5.35, color=NAVY,
        bbox=dict(boxstyle="round,pad=0.22", facecolor="white", edgecolor="#B5C9D8", lw=0.7), zorder=5)

# Shared Gaussian MAC mixer
box(18.2, 20.1, 13.6, 14.4, "white", AMBER, lw=1.2, r=1.2, zorder=3)
ax.text(25.0, 32.0, "Shared Analog", ha="center", va="center", fontsize=6.1, fontweight="bold", color=AMBER, zorder=5)
ax.text(25.0, 29.7, "Gaussian MAC", ha="center", va="center", fontsize=6.1, fontweight="bold", color=AMBER, zorder=5)
ax.text(25.0, 26.2, r"$\sum h_{ik}\tilde{\mathbf{x}}_k + \mathbf{m}_i$",
        ha="center", va="center", fontsize=6.35, color=NAVY, zorder=5)
ax.text(25.0, 22.5, "AWGN + AN +\npoisoned signal mix", ha="center", va="center", fontsize=5.2, color=CORAL, zorder=5)

for px, py, _, _, _, pec, _ in peers_a:
    ax.annotate("", xy=(18.0, 27.3 + (py - 27.3) * 0.45), xytext=(px + 4.2, py),
                arrowprops=dict(arrowstyle="-|>", color=pec, lw=1.05, mutation_scale=8), zorder=4)

# Receiver Node i
box(35.8, 21.9, 11.1, 10.8, NAVY, NAVY, lw=1.1, r=1.0, zorder=4)
ax.text(41.35, 30.0, "Receiver", ha="center", va="center", fontsize=6.25, fontweight="bold", color="white", zorder=5)
ax.text(41.35, 27.7, "Node i", ha="center", va="center", fontsize=6.25, fontweight="bold", color="white", zorder=5)
ax.text(41.35, 24.4, "Sees only\n" + r"sum $\mathbf{v}_i^{(t)}$",
        ha="center", va="center", fontsize=5.55, color="#D6EAF8", linespacing=1.25, zorder=5)

ax.annotate("", xy=(35.6, 27.3), xytext=(32.0, 27.3),
            arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.35, mutation_scale=9), zorder=4)

# Outcome badges (Panel a) — clean horizontal margins
box(2.1, 13.7, 45.0, 4.2, "#DFF2EC", TEAL, lw=0.85, r=0.6, zorder=3)
ax.text(24.6, 15.8, r"+ Gain: $O(1/\sqrt{N})$ $(\epsilon,\delta)$-DP & single-shot MAC aggregation",
        ha="center", va="center", fontsize=5.35, fontweight="bold", color="#115563", zorder=5)

box(2.1, 8.8, 45.0, 4.2, LIGHT_CORAL, CORAL, lw=0.85, r=0.6, zorder=3)
ax.text(24.6, 10.9, "× Conflict: Poisoned update merges in waveform—no per-peer check",
        ha="center", va="center", fontsize=5.3, fontweight="bold", color=CORAL, zorder=5)

# =====================================================================
# RIGHT PANEL (b): Digital P2P Byzantine Filtering (BALANCE / Krum)
# =====================================================================
box(51.6, 7.8, 47.6, 38.4, LIGHT_TEAL, TEAL, lw=1.15, r=1.0, zorder=1)
ax.text(75.4, 44.3, "(b) Digital P2P Filtering (BALANCE / Krum / BlockFL)",
        ha="center", va="center", fontsize=7.55, fontweight="bold", color=TEAL)
ax.text(75.4, 41.7, "Individual vector checks stop attacks, but sacrifice OTA DP amplification",
        ha="center", va="center", fontsize=5.7, color=SLATE, style="italic")

peers_b = [
    (57.0, 33.8, "Peer 1", "+ LDP?", "white", TEAL, NAVY),
    (57.0, 27.3, "Peer 2", "+ LDP?", "white", TEAL, NAVY),
    (57.0, 20.8, "Byz.", "Poisoned", LIGHT_CORAL, CORAL, CORAL),
]
for px, py, plbl, psub, pfc, pec, ptc in peers_b:
    box(px - 4.0, py - 2.25, 8.0, 4.5, pfc, pec, lw=1.0, r=0.7, zorder=4)
    ax.text(px, py + 0.72, plbl, ha="center", va="center", fontsize=6.05, fontweight="bold", color=ptc, zorder=5)
    ax.text(px, py - 1.08, psub, ha="center", va="center", fontsize=5.15, color=ptc, zorder=5)

# Orthogonal digital packet slots
slots = [
    (71.5, 33.8, r"$\mathbf{w}_1$ (RB 1)", TEAL),
    (71.5, 27.3, r"$\mathbf{w}_2$ (RB 2)", TEAL),
    (71.5, 20.8, r"$\mathbf{w}_{\mathrm{byz}}$ (RB 3)", CORAL),
]
ax.text(71.5, 38.3, "Orthogonal Digital Links (OFDMA / FDMA / ALOHA)",
        ha="center", va="center", fontsize=5.35, color=NAVY,
        bbox=dict(boxstyle="round,pad=0.22", facecolor="white", edgecolor="#B5D8D5", lw=0.7), zorder=5)
for sx, sy, slbl, sec in slots:
    box(sx - 4.8, sy - 1.7, 9.6, 3.4, "white", sec, lw=0.95, r=0.5, zorder=3)
    ax.text(sx, sy, slbl, ha="center", va="center", fontsize=5.65, color=sec, zorder=5)
    ax.annotate("", xy=(sx - 5.0, sy), xytext=(61.2, sy),
                arrowprops=dict(arrowstyle="-|>", color=sec, lw=1.0, mutation_scale=7.5), zorder=4)

# Receiver Node i with BALANCE anchor filter
box(81.5, 19.3, 16.4, 16.2, "white", NAVY, lw=1.15, r=1.0, zorder=3)
hdr = FancyBboxPatch((81.8, 31.9), 15.8, 3.3, boxstyle="round,pad=0.1,rounding_size=0.6",
                     facecolor=NAVY, edgecolor="none", zorder=4)
ax.add_patch(hdr)
ax.text(89.7, 33.55, "Node i Filter", ha="center", va="center", fontsize=6.1, fontweight="bold", color="white", zorder=5)
ax.text(89.7, 29.3, r"$\|\mathbf{w}_i - \mathbf{w}_j\|_2 \leq$",
        ha="center", va="center", fontsize=5.95, color=NAVY, zorder=5)
ax.text(89.7, 26.8, r"$\gamma e^{-\kappa\lambda(t)}\|\mathbf{w}_i\|_2$",
        ha="center", va="center", fontsize=5.95, color=NAVY, zorder=5)
ax.text(89.7, 23.4, r"$\mathbf{w}_1, \mathbf{w}_2$: Accept ✓",
        ha="center", va="center", fontsize=5.55, fontweight="bold", color=TEAL, zorder=5)
ax.text(89.7, 20.9, r"$\mathbf{w}_{\mathrm{byz}}$: Drop ✗",
        ha="center", va="center", fontsize=5.55, fontweight="bold", color=CORAL, zorder=5)

for sx, sy, _, sec in slots:
    ls = ":" if sec == CORAL else "-"
    ax.annotate("", xy=(81.3, sy), xytext=(sx + 5.0, sy),
                arrowprops=dict(arrowstyle="-|>", color=sec, lw=1.05, ls=ls, mutation_scale=8), zorder=4)

# Outcome badges (Panel b) — clean horizontal margins
box(52.9, 13.7, 45.0, 4.2, "#DFF2EC", TEAL, lw=0.85, r=0.6, zorder=3)
ax.text(75.4, 15.8, "+ Gain: Filters 50–80% attackers on partial & dynamic graphs",
        ha="center", va="center", fontsize=5.35, fontweight="bold", color="#115563", zorder=5)

box(52.9, 8.8, 45.0, 4.2, LIGHT_CORAL, CORAL, lw=0.85, r=0.6, zorder=3)
ax.text(75.4, 10.9, r"× Conflict: $O(1)$ P2P DP; LDP inflates $\|\mathbf{w}_i-\mathbf{w}_j\|_2$ (false drops)",
        ha="center", va="center", fontsize=5.25, fontweight="bold", color=CORAL, zorder=5)

# Center tension badge between panels
ax.text(50.0, 27.3, "VS.", ha="center", va="center", fontsize=6.9, fontweight="bold", color="white",
        bbox=dict(boxstyle="circle,pad=0.35", facecolor=CORAL, edgecolor="white", lw=1.1), zorder=6)

# Bottom spanning co-design bridge bar
box(0.8, 1.0, 98.4, 5.2, LIGHT_AMBER, AMBER, lw=1.1, r=0.8, zorder=2)
ax.text(
    50.0, 3.6,
    "Open Co-Design Target (Sec. VI-B): Hybrid two-stage screening (digital metadata/prototypes + analog AirComp) and noise-aware\n"
    "similarity thresholds that separate DP perturbation variance and non-IID drift from Byzantine poisoning under wireless churn.",
    ha="center", va="center", fontsize=5.85, fontweight="bold", color="#7A4B00", linespacing=1.35, zorder=5
)

OUT_PDF.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(OUT_PDF, bbox_inches="tight", pad_inches=0.04)
if PREVIEW_PNG.parent.exists():
    fig.savefig(PREVIEW_PNG, dpi=240, bbox_inches="tight", pad_inches=0.04)
print(f"Regenerated {OUT_PDF} cleanly.")
