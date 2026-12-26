"""Generate Fig. F2: Wireless DFL Resource-Optimization Taxonomy & Grounded Reported Gains."""
import pathlib

import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT_PDF = ROOT / "figures" / "fig_resource_opt_taxonomy.pdf"
PREVIEW_PNG = pathlib.Path(
    r"C:\Users\abdul\.gemini\antigravity\brain\126616cd-7d37-40dc-bc8b-bb4b2295dc6e\scratch\fig_f2_preview.png"
)

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Arial"],
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "axes.linewidth": 0.65,
})

NAVY = "#0B3954"
BLUE = "#00629B"
TEAL = "#1F7A8C"
AMBER = "#C87D20"
SLATE = "#34495E"
LIGHT_BLUE = "#EBF4FA"
LIGHT_TEAL = "#E8F6F5"
LIGHT_AMBER = "#FEF6E4"

fig = plt.figure(figsize=(7.16, 3.72), dpi=300)

# Clean horizontal separation between Panel (a) and Panel (b) y-tick labels
ax_tax = fig.add_axes([0.004, 0.04, 0.478, 0.91])
ax_e = fig.add_axes([0.672, 0.548, 0.318, 0.312])
ax_t = fig.add_axes([0.672, 0.130, 0.318, 0.322])

# =====================================================================
# LEFT PANEL (a): Wireless DFL Resource-Optimization Taxonomy
# =====================================================================
ax_tax.set_xlim(0, 100)
ax_tax.set_ylim(0, 100)
ax_tax.axis("off")

fig.text(
    0.245, 0.962, "(a) Wireless FL/DFL Resource-Optimization Taxonomy",
    ha="center", va="center", fontsize=8.0, fontweight="bold", color=NAVY
)

# Root node on far left
root_x, root_y, root_w, root_h = 0.8, 30.5, 16.6, 36.0
root_box = FancyBboxPatch(
    (root_x, root_y), root_w, root_h,
    boxstyle="round,pad=0.3,rounding_size=2.0",
    facecolor=NAVY, edgecolor=NAVY, lw=1.1
)
ax_tax.add_patch(root_box)
ax_tax.text(
    root_x + root_w / 2, root_y + root_h / 2,
    "Wireless\nResource\nCo-Design\nLevers",
    ha="center", va="center", fontsize=6.9, fontweight="bold", color="white", linespacing=1.32
)

branches = [
    (
        74.0, "1. Orthogonal & D2D Reuse",
        "OFDMA/FDMA, Hungarian, Dinkelbach, MWIS",
        "Chen '21, Yang '21, Al-Abiad '23",
        "BS CSI / ctrl", BLUE, LIGHT_BLUE
    ),
    (
        51.0, "2. Energy Harvesting (EH)",
        "2-Hop Multi-Agent MDP, Battery Causality",
        "Zhang '26 (real solar traces)",
        "Serverless", TEAL, LIGHT_TEAL
    ),
    (
        28.0, "3. AirComp, MIMO & RIS",
        "IBFD MIMO QCQP/MMSE, RIS Gibbs + SCA",
        "Zhai '24, Liu '21, Das '24",
        "Global CSI/sync", AMBER, LIGHT_AMBER
    ),
    (
        5.0, "4. Mobile, Async & Prune",
        "DFL-TL Frank-Wolfe, KKT Async, GA, OOD",
        "Li '26, Xie '24, Salama '23, Wu '25",
        "Serverless/OOD", TEAL, LIGHT_TEAL
    ),
]

bx, bw, bh = 23.8, 74.8, 18.6
trunk_x = 20.5
ax_tax.plot([root_x + root_w + 0.3, trunk_x], [48.5, 48.5], color=SLATE, lw=1.05)
ax_tax.plot([trunk_x, trunk_x], [5.0 + bh / 2, 74.0 + bh / 2], color=SLATE, lw=1.05)

for by, title, mech, works, badge, ec, fc in branches:
    cy = by + bh / 2
    ax_tax.annotate(
        "", xy=(bx - 0.5, cy), xytext=(trunk_x, cy),
        arrowprops=dict(arrowstyle="-|>", color=SLATE, lw=1.0, mutation_scale=7.5)
    )
    box = FancyBboxPatch(
        (bx, by), bw, bh,
        boxstyle="round,pad=0.25,rounding_size=1.8",
        facecolor=fc, edgecolor=ec, lw=1.05
    )
    ax_tax.add_patch(box)

    # Top title (left) + right control-scope pill with generous gap
    ax_tax.text(bx + 2.0, by + bh - 4.1, title, ha="left", va="center",
                fontsize=6.45, fontweight="bold", color=ec)
    pill_w = 21.8
    pill = FancyBboxPatch(
        (bx + bw - pill_w - 1.3, by + bh - 6.6), pill_w, 5.0,
        boxstyle="round,pad=0.14,rounding_size=1.1",
        facecolor=ec, edgecolor="none"
    )
    ax_tax.add_patch(pill)
    ax_tax.text(bx + bw - pill_w / 2 - 1.3, by + bh - 4.1, badge,
                ha="center", va="center", fontsize=5.35, fontweight="bold", color="white")

    ax_tax.text(bx + 2.0, by + 8.6, mech, ha="left", va="center",
                fontsize=5.85, color=NAVY)
    ax_tax.text(bx + 2.0, by + 3.3, f"Works: {works}", ha="left", va="center",
                fontsize=5.65, color=SLATE, style="italic")

# =====================================================================
# RIGHT PANEL (b): Grounded Reported Reductions (Per Source Baseline)
# =====================================================================
fig.text(
    0.755, 0.962, "(b) Paper-Reported Resource Reductions",
    ha="center", va="center", fontsize=8.0, fontweight="bold", color=NAVY
)

# Top sub-axis: Energy reductions (%)
energy_items = [
    ("Li '26 (vs. DFedAvg)", 75.0, "~75% (~4×)", TEAL, None),
    ("Yang '21 (vs. Random)", 59.5, "59.5%", BLUE, None),
    ("Al-Abiad '23 (vs. Star FL)", 55.0, "~55%", TEAL, None),
    ("Yang '21 (vs. Fixed-η)", 53.9, "53.9%", BLUE, None),
    ("Al-Abiad '23 (vs. HFL)", 32.5, "30–35%", TEAL, 2.5),
]
ey = np.arange(len(energy_items))
ax_e.barh(
    ey, [it[1] for it in energy_items],
    height=0.62, color=[it[3] for it in energy_items],
    edgecolor="white", linewidth=0.5, zorder=3
)
for i, (_, val, lbl, _, err) in enumerate(energy_items):
    if err is not None:
        ax_e.errorbar(val, i, xerr=err, fmt="none", ecolor=NAVY, elinewidth=0.9, capsize=2.2, zorder=4)
        tx = val + err + 2.6
    else:
        tx = val + 2.0
    ax_e.text(tx, i, lbl, va="center", ha="left", fontsize=5.95, fontweight="bold", color=NAVY)

ax_e.set_yticks(ey)
ax_e.set_yticklabels([it[0] for it in energy_items], fontsize=5.9, color=NAVY)
ax_e.invert_yaxis()
ax_e.set_xlim(0, 114)
ax_e.set_xticks([0, 25, 50, 75, 100])
ax_e.set_xticklabels(["0%", "25%", "50%", "75%", "100%"], fontsize=5.8, color=SLATE)
ax_e.set_title("Reported Energy Reduction (%)", fontsize=6.7, fontweight="bold", color=NAVY, pad=4)
ax_e.xaxis.grid(True, linestyle="--", linewidth=0.45, color="#D5E0E8", zorder=0)
ax_e.spines["top"].set_visible(False)
ax_e.spines["right"].set_visible(False)
ax_e.spines["left"].set_color("#8EA3B5")
ax_e.spines["bottom"].set_color("#8EA3B5")
ax_e.tick_params(axis="both", length=2, width=0.6, color="#8EA3B5")

# Bottom sub-axis: Latency, rounds, and payload reductions (% equivalent)
time_items = [
    ("Zhai '24 (vs. Seq. OA)", 96.7, "30× delay", TEAL, None),
    ("Li '26 (vs. DFedAvg)", 66.7, "3× rounds", TEAL, None),
    ("Zhai '24 (vs. CFL)", 50.0, "2× delay", TEAL, None),
    ("Salama '23 (GA Prune)", 50.0, "~50% size", TEAL, None),
    ("Al-Abiad '23 (vs. Star)", 32.5, "30–35% time", TEAL, 2.5),
    ("Yang '21 (vs. TDMA)", 27.3, "27.3% time", BLUE, None),
]
ty = np.arange(len(time_items))
ax_t.barh(
    ty, [it[1] for it in time_items],
    height=0.62, color=[it[3] for it in time_items],
    edgecolor="white", linewidth=0.5, zorder=3
)
for i, (_, val, lbl, _, err) in enumerate(time_items):
    if err is not None:
        ax_t.errorbar(val, i, xerr=err, fmt="none", ecolor=NAVY, elinewidth=0.9, capsize=2.0, zorder=4)
        tx = val + err + 2.8
    else:
        tx = val + 2.0
    ax_t.text(tx, i, lbl, va="center", ha="left", fontsize=5.85, fontweight="bold", color=NAVY)

ax_t.set_yticks(ty)
ax_t.set_yticklabels([it[0] for it in time_items], fontsize=5.9, color=NAVY)
ax_t.invert_yaxis()
ax_t.set_xlim(0, 132)
ax_t.set_xticks([0, 25, 50, 75, 100])
ax_t.set_xticklabels(["0%", "25%", "50%", "75%", "100%"], fontsize=5.8, color=SLATE)
ax_t.set_title("Reported Latency / Rounds / Payload Cut (% equiv.)", fontsize=6.7, fontweight="bold", color=NAVY, pad=4)
ax_t.xaxis.grid(True, linestyle="--", linewidth=0.45, color="#D5E0E8", zorder=0)
ax_t.spines["top"].set_visible(False)
ax_t.spines["right"].set_visible(False)
ax_t.spines["left"].set_color("#8EA3B5")
ax_t.spines["bottom"].set_color("#8EA3B5")
ax_t.tick_params(axis="both", length=2, width=0.6, color="#8EA3B5")

# Legend & baseline caveat below Panel (b)
leg_patches = [
    patches.Patch(facecolor=TEAL, label="Native / Clustered DFL"),
    patches.Patch(facecolor=BLUE, label="Transferable CFL"),
]
fig.legend(
    handles=leg_patches, loc="lower center", bbox_to_anchor=(0.79, 0.025),
    ncol=2, frameon=False, fontsize=6.0, handlelength=1.1, columnspacing=1.0
)
fig.text(
    0.79, 0.004, "*Each bar reflects reduction vs. its own source baseline (not cross-benchmarked).",
    ha="center", va="bottom", fontsize=5.35, color=SLATE, style="italic"
)

OUT_PDF.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(OUT_PDF, bbox_inches="tight", pad_inches=0.04)
if PREVIEW_PNG.parent.exists():
    fig.savefig(PREVIEW_PNG, dpi=240, bbox_inches="tight", pad_inches=0.04)
print(f"Regenerated {OUT_PDF} cleanly.")
