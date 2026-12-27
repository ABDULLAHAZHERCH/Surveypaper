"""Generate Fig. 2: Architectural progression and cross-layer structure of wireless DFL."""
import pathlib

import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch, Circle
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT_PDF = ROOT / "figures" / "fig_wireless_dfl_architecture.pdf"
PREVIEW_PNG = pathlib.Path(
    r"C:\Users\abdul\.gemini\antigravity\brain\126616cd-7d37-40dc-bc8b-bb4b2295dc6e\scratch\fig1_preview.png"
)

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Arial"],
    "axes.edgecolor": "none",
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

fig = plt.figure(figsize=(11.5, 4.50), dpi=300)
ax = fig.add_axes([0.005, 0.015, 0.99, 0.955])
ax.set_xlim(0, 100)
ax.set_ylim(-0.2, 40.6)
ax.axis("off")

NAVY = "#0B3954"
BLUE = "#00629B"
TEAL = "#1F7A8C"
LIGHT_BLUE = "#EBF4FA"
LIGHT_TEAL = "#E8F6F5"
LIGHT_AMBER = "#FEF6E4"
AMBER = "#C87D20"
CORAL = "#C0392B"
LIGHT_CORAL = "#FDEDEC"
SLATE = "#34495E"
BORDER = "#9FB6C8"


def draw_box(x, y, w, h, fc, ec, lw=1.2, r=0.8, ls='-'):
    box = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0.2,rounding_size={r}",
                         facecolor=fc, edgecolor=ec, linewidth=lw, linestyle=ls)
    ax.add_patch(box)


# =====================================================================
# TOP PANEL: Architectural Spectrum
# =====================================================================
ax.text(50, 38.3, "(a) Evolution from Centralized Wireless FL to Serverless and Blockchained Wireless DFL",
        ha="center", va="center", fontsize=9.8, fontweight="bold", color=NAVY)

panel_y = 20.2
panel_h = 16.4
panels = [
    (1.0,  22.6, "1. Centralized Wireless FL", "Star Topology (BS/PS)", LIGHT_BLUE, BLUE),
    (25.7, 23.0, "2. Clustered D2D DFL", "Overlapped Clusters + BDs", LIGHT_TEAL, TEAL),
    (50.8, 24.4, "3. Serverless Wireless DFL", "Mesh / Mobile / MIMO AirComp", LIGHT_TEAL, NAVY),
    (77.3, 21.7, "4. Blockchained DFL", "Miner-Verified Ledger", LIGHT_AMBER, AMBER),
]

for px, pw, title, sub, fc, ec in panels:
    draw_box(px, panel_y, pw, panel_h, fc, ec, lw=1.2, r=0.9)
    ax.text(px + pw/2, panel_y + panel_h - 1.35, title, ha="center", va="center",
            fontsize=8.3, fontweight="bold", color=ec)
    ax.text(px + pw/2, panel_y + panel_h - 2.95, sub, ha="center", va="center",
            fontsize=7.0, color=SLATE, style="italic")

# --- Panel 1: Centralized Star CFL ---
cx, cy = 12.3, 28.1
bs = FancyBboxPatch((cx-2.1, cy-1.05), 4.2, 2.1, boxstyle="round,pad=0.14,rounding_size=0.35",
                    facecolor=BLUE, edgecolor=NAVY, lw=1.0, zorder=4)
ax.add_patch(bs)
ax.text(cx, cy, "BS / PS", ha="center", va="center", fontsize=6.9, fontweight="bold", color="white", zorder=5)
angles1 = np.linspace(0, 2*np.pi, 6, endpoint=False) + np.pi/6
for i, ang in enumerate(angles1):
    nx = cx + 6.4 * np.cos(ang)
    ny = cy + 3.55 * np.sin(ang)
    ax.annotate("", xy=(cx + 2.25*np.cos(ang), cy + 1.25*np.sin(ang)),
                xytext=(nx - 1.05*np.cos(ang), ny - 0.85*np.sin(ang)),
                arrowprops=dict(arrowstyle="<->", color=BLUE, lw=0.95, shrinkA=0, shrinkB=0))
    c = Circle((nx, ny), 0.98, facecolor="white", edgecolor=BLUE, lw=1.1, zorder=4)
    ax.add_patch(c)
    ax.text(nx, ny, f"u{i+1}", ha="center", va="center", fontsize=6.2, color=NAVY, zorder=5)
ax.text(12.3, 21.6, "Uplink bottleneck, SPoF,\nhonest-but-curious BS",
        ha="center", va="center", fontsize=6.3, color=SLATE)

# --- Panel 2: Clustered D2D DFL (FL-EOCD) ---
c1x, c1y = 32.4, 28.2
c2x, c2y = 42.0, 28.2
ell1 = patches.Ellipse((c1x, c1y), 11.4, 8.2, facecolor="white", alpha=0.58, edgecolor=TEAL, lw=1.0, ls="--")
ell2 = patches.Ellipse((c2x, c2y), 11.4, 8.2, facecolor="white", alpha=0.58, edgecolor=TEAL, lw=1.0, ls="--")
ax.add_patch(ell1)
ax.add_patch(ell2)
nodes2 = [
    (c1x-1.2, c1y, "CH1", TEAL, "white"),
    (c2x+1.2, c2y, "CH2", TEAL, "white"),
    (37.2, c1y, "BD", AMBER, "white"),
    (c1x-3.8, c1y+2.15, "d1", "white", NAVY),
    (c1x-3.6, c1y-2.15, "d2", "white", NAVY),
    (c2x+3.8, c2y+2.15, "d3", "white", NAVY),
    (c2x+3.6, c2y-2.15, "d4", "white", NAVY),
]
for a, b in [(0,3), (0,4), (0,2), (1,2), (1,5), (1,6)]:
    ax.plot([nodes2[a][0], nodes2[b][0]], [nodes2[a][1], nodes2[b][1]], color=TEAL, lw=1.05, zorder=2)
for nx, ny, lbl, fc, tc in nodes2:
    r = 1.22 if lbl in ("CH1","CH2","BD") else 0.92
    c = Circle((nx, ny), r, facecolor=fc, edgecolor=NAVY, lw=0.95, zorder=4)
    ax.add_patch(c)
    ax.text(nx, ny, lbl, ha="center", va="center", fontsize=5.8,
            fontweight="bold" if fc != "white" else "normal", color=tc, zorder=5)
ax.text(37.2, 21.6, "Spatial RRB reuse, BD relaying;\nBS control plane only",
        ha="center", va="center", fontsize=6.3, color=SLATE)

# --- Panel 3: Serverless Wireless DFL ---
nodes3 = [
    (55.4, 30.6, "v1", "white", NAVY),
    (62.4, 31.3, "v2", "white", NAVY),
    (70.5, 30.2, "Byz", LIGHT_CORAL, CORAL),
    (56.1, 25.8, "v4", "white", NAVY),
    (63.4, 26.5, "v5", "white", NAVY),
    (70.3, 25.7, "v6", "white", NAVY),
]
for a, b in [(0,1), (1,2), (0,3), (0,4), (1,4), (2,4), (2,5), (3,4), (4,5)]:
    is_byz = (a == 2 or b == 2)
    ax.plot([nodes3[a][0], nodes3[b][0]], [nodes3[a][1], nodes3[b][1]],
            color=CORAL if is_byz else NAVY, lw=1.1, ls=":" if is_byz else "-", zorder=2)
for i, (nx, ny, lbl, fc, tc) in enumerate(nodes3):
    c = Circle((nx, ny), 1.12, facecolor=fc, edgecolor=CORAL if i==2 else NAVY, lw=1.1, zorder=4)
    ax.add_patch(c)
    ax.text(nx, ny, lbl, ha="center", va="center", fontsize=5.9,
            fontweight="bold" if i==2 else "normal", color=tc, zorder=5)
ax.text(63.0, 21.6, "Doubly stochastic W(t), AirComp/D2D,\nEH-MDP, async & peer threats",
        ha="center", va="center", fontsize=6.2, color=SLATE)

# --- Panel 4: Blockchained DFL ---
bxs = [79.4, 86.0, 92.6]
for k, bx in enumerate(bxs):
    b = FancyBboxPatch((bx, 29.7), 4.1, 2.2, boxstyle="round,pad=0.12,rounding_size=0.3",
                       facecolor=AMBER, edgecolor=NAVY, lw=0.95, zorder=4)
    ax.add_patch(b)
    ax.text(bx+2.05, 30.8, f"Blk {k+1}", ha="center", va="center", fontsize=6.2, fontweight="bold", color="white", zorder=5)
    if k < 2:
        ax.annotate("", xy=(bxs[k+1]-0.2, 30.8), xytext=(bx+4.3, 30.8),
                    arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.0, mutation_scale=8))
m_coords = [(81.45, 25.8, "M1"), (88.05, 25.8, "M2"), (94.65, 25.8, "M3")]
for mx, my, ml in m_coords:
    c = Circle((mx, my), 1.12, facecolor="white", edgecolor=AMBER, lw=1.1, zorder=4)
    ax.add_patch(c)
    ax.text(mx, my, ml, ha="center", va="center", fontsize=6.0, fontweight="bold", color=NAVY, zorder=5)
    ax.plot([mx, mx], [my+1.18, 29.55], color=AMBER, lw=0.95, ls="--")
ax.plot([82.65, 86.85], [25.8, 25.8], color=AMBER, lw=0.95)
ax.plot([89.25, 93.45], [25.8, 25.8], color=AMBER, lw=0.95)
ax.text(88.1, 21.6, "Cross-verification & PoW mining\nrate vs. forking",
        ha="center", va="center", fontsize=6.3, color=SLATE)

for ax_x in [23.85, 48.95, 75.45]:
    ax.annotate("", xy=(ax_x+1.65, 28.4), xytext=(ax_x, 28.4),
                arrowprops=dict(arrowstyle="-|>", color=SLATE, lw=1.45, mutation_scale=11))

# =====================================================================
# BOTTOM PANEL: Three-Layer Coupled Stack
# =====================================================================
ax.text(50, 17.8, "(b) Cross-Layer Coupling Across Radio Resources, Decentralized Consensus, and Trust Primitives",
        ha="center", va="center", fontsize=9.8, fontweight="bold", color=NAVY)

ly = 4.6
lh = 11.4
lw_box = 28.2
xs = [1.0, 35.9, 70.8]
layers = [
    (xs[0], "Layer 1: Wireless PHY/MAC & Budgets", LIGHT_BLUE, BLUE,
     "• OFDMA/FDMA, Rayleigh/Rician, FSMC, PPP\n"
     "• Analog AirComp (MIMO/IBFD) & RIS phases\n"
     "• Transmit power, CPU freq., EH battery, PER"),
    (xs[1], "Layer 2: Decentralized Topology & Learning", LIGHT_TEAL, TEAL,
     "• Mixing matrix W(t) & SLEM ρ(W) vs. non-IID\n"
     "• Static, mobile, overlapped D2D, async staleness\n"
     "• Compression (GA, 16-bit) & silent-client OOD"),
    (xs[2], "Layer 3: Privacy & Adversarial Security", LIGHT_CORAL, CORAL,
     "• Curious peers, eavesdroppers, Byzantine/Sybil\n"
     "• Gaussian (ε,δ)-DP, AirComp AWGN DP, PLS\n"
     "• BALANCE, Krum/Median, PoW/SGX verification"),
]

for lx, ltitle, lfc, lec, lbody in layers:
    draw_box(lx, ly, lw_box, lh, lfc, lec, lw=1.2, r=0.9)
    hdr = FancyBboxPatch((lx+0.4, ly+lh-3.1), lw_box-0.8, 2.7, boxstyle="round,pad=0.1,rounding_size=0.5",
                         facecolor=lec, edgecolor="none")
    ax.add_patch(hdr)
    ax.text(lx + lw_box/2, ly+lh-1.75, ltitle, ha="center", va="center", fontsize=7.5, fontweight="bold", color="white")
    ax.text(lx + 0.95, ly+lh-4.0, lbody, ha="left", va="top", fontsize=6.55, color=NAVY, linespacing=1.68)

# Clean coupling arrows & labels in the 6.7-unit gaps between Layer 1-2 and Layer 2-3
gaps = [
    (xs[0]+lw_box+0.35, xs[1]-0.35, "SNR / PER /\nInterference"),
    (xs[1]+lw_box+0.35, xs[2]-0.35, "Power Split /\nPeer Trust"),
]
for gx1, gx2, glbl in gaps:
    gmid = 0.5*(gx1+gx2)
    ax.annotate("", xy=(gx2, ly+6.5), xytext=(gx1, ly+6.5),
                arrowprops=dict(arrowstyle="<->", color=NAVY, lw=1.4, mutation_scale=10))
    ax.text(gmid, ly+3.4, glbl, ha="center", va="center", fontsize=5.85, fontweight="bold", color=NAVY,
            bbox=dict(boxstyle="round,pad=0.25", facecolor="white", edgecolor=BORDER, lw=0.85))

# Clean bottom coupling bracket connecting Layer 1 <-> Layer 3 without touching boxes
y_br = 2.55
x_l1 = xs[0] + lw_box/2
x_l3 = xs[2] + lw_box/2
ax.plot([x_l1, x_l1], [ly-0.35, y_br], color=CORAL, lw=1.25, ls="--")
ax.plot([x_l3, x_l3], [ly-0.35, y_br], color=CORAL, lw=1.25, ls="--")
ax.annotate("", xy=(x_l3, y_br), xytext=(x_l1, y_br),
            arrowprops=dict(arrowstyle="<->", color=CORAL, lw=1.35, ls="--", mutation_scale=10))
ax.annotate("", xy=(x_l1, ly-0.25), xytext=(x_l1, ly-0.95),
            arrowprops=dict(arrowstyle="-|>", color=CORAL, lw=1.25, mutation_scale=9))
ax.annotate("", xy=(x_l3, ly-0.25), xytext=(x_l3, ly-0.95),
            arrowprops=dict(arrowstyle="-|>", color=CORAL, lw=1.25, mutation_scale=9))
ax.text(50.0, 0.95, "Direct PHY-to-Privacy Coupling: Uncoded AirComp AWGN & RIS Beamforming Trade Power/Bandwidth Directly Against DP & PLS",
        ha="center", va="center", fontsize=6.9, fontweight="bold", color=CORAL)

OUT_PDF.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(OUT_PDF, bbox_inches="tight", pad_inches=0.14)
if PREVIEW_PNG.parent.exists():
    fig.savefig(PREVIEW_PNG, dpi=220, bbox_inches="tight", pad_inches=0.14)
print(f"Regenerated {OUT_PDF} cleanly.")
