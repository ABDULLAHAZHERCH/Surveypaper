"""Generate Fig. F1: 22-paper corpus breakdown from notes/literature_matrix.csv."""
import csv
import pathlib
import re
from collections import Counter

import matplotlib.pyplot as plt
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "notes" / "literature_matrix.csv"
OUT_PDF = ROOT / "figures" / "fig_corpus_breakdown.pdf"
PREVIEW_PNG = pathlib.Path(
    r"C:\Users\abdul\.gemini\antigravity\brain\126616cd-7d37-40dc-bc8b-bb4b2295dc6e\scratch\fig_f1_preview.png"
)

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Arial"],
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "axes.linewidth": 0.7,
})

NAVY = "#0B3954"
BLUE = "#00629B"
TEAL = "#1F7A8C"
AMBER = "#D48806"
SLATE = "#5D6D7E"

with CSV_PATH.open(encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

assert len(rows) == 22, f"Expected 22 rows, got {len(rows)}"

buckets = [
    ("Existing Survey", "Existing Surveys", SLATE),
    ("Resource-Constrained Optimization", "Resource Opt.", BLUE),
    ("Decentralized & Topology-Aware FL", "Decentralized / Topo.", TEAL),
    ("Privacy-Preserving Mechanisms", "Privacy-Preserving", AMBER),
]

years = sorted({int(re.search(r"(20\d\d)", r["Authors_Year"]).group(1)) for r in rows})
counts = {b[0]: Counter() for b in buckets}
arch_counts = Counter()

for r in rows:
    yr = int(re.search(r"(20\d\d)", r["Authors_Year"]).group(1))
    tb = r["Theme_Bucket"].strip()
    counts[tb][yr] += 1
    if tb == "Existing Survey":
        arch_counts["Existing Surveys"] += 1
    elif "Centralized FL" in r["Decentralization_Topology"]:
        arch_counts["Transferable CFL"] += 1
    else:
        arch_counts["Native DFL / BlockFL"] += 1

assert arch_counts["Existing Surveys"] == 6
assert arch_counts["Native DFL / BlockFL"] == 9
assert arch_counts["Transferable CFL"] == 7

fig = plt.figure(figsize=(3.5, 2.95), dpi=300)
gs = fig.add_gridspec(2, 1, height_ratios=[3.6, 1.15], hspace=0.48)
ax = fig.add_subplot(gs[0])
ax_arch = fig.add_subplot(gs[1])

x = np.arange(len(years))
bottom = np.zeros(len(years))
bar_w = 0.62

for raw_key, short_lbl, col in buckets:
    vals = np.array([counts[raw_key][y] for y in years], dtype=float)
    total_b = int(vals.sum())
    ax.bar(
        x,
        vals,
        width=bar_w,
        bottom=bottom,
        color=col,
        edgecolor="white",
        linewidth=0.6,
        label=f"{short_lbl} ({total_b})",
        zorder=3,
    )
    bottom += vals

for xi, tot in zip(x, bottom):
    ax.text(
        xi,
        tot + 0.18,
        f"{int(tot)}",
        ha="center",
        va="bottom",
        fontsize=7.2,
        fontweight="bold",
        color=NAVY,
    )

ax.set_xticks(x)
ax.set_xticklabels([str(y) for y in years], fontsize=7.3, color=NAVY)
ax.set_yticks([0, 2, 4, 6, 8])
ax.set_yticklabels(["0", "2", "4", "6", "8"], fontsize=7.1, color=NAVY)
ax.set_ylim(0, 10.6)
ax.set_ylabel("Papers (n = 22)", fontsize=7.5, fontweight="bold", color=NAVY)
ax.set_title("(a) Publication Timeline by Theme Bucket", fontsize=7.9, fontweight="bold", color=NAVY, pad=5)
ax.yaxis.grid(True, linestyle="--", linewidth=0.5, color="#D0DCE5", zorder=0)
ax.set_axisbelow(True)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_color("#8EA3B5")
ax.spines["bottom"].set_color("#8EA3B5")
ax.tick_params(axis="both", length=2.5, width=0.6, color="#8EA3B5")

ax.legend(
    loc="upper center",
    bbox_to_anchor=(0.5, 0.99),
    ncol=2,
    frameon=True,
    facecolor="white",
    edgecolor="#D5E0E9",
    framealpha=0.97,
    fontsize=6.1,
    handlelength=1.0,
    columnspacing=0.85,
    handletextpad=0.4,
    borderpad=0.32,
)

# Bottom horizontal stacked bar: Architecture Split (two-line crisp labels)
segments = [
    ("Surveys\n(6)", arch_counts["Existing Surveys"], SLATE, "white"),
    ("Native DFL /\nBlockFL (9)", arch_counts["Native DFL / BlockFL"], TEAL, "white"),
    ("Transferable\nCFL (7)", arch_counts["Transferable CFL"], BLUE, "white"),
]
left = 0
for lbl, val, col, tc in segments:
    ax_arch.barh(0, val, left=left, height=0.80, color=col, edgecolor="white", linewidth=1.1)
    ax_arch.text(
        left + val / 2.0,
        0,
        lbl,
        ha="center",
        va="center",
        fontsize=6.25,
        fontweight="bold",
        color=tc,
        linespacing=1.18,
    )
    left += val

ax_arch.set_xlim(0, 22)
ax_arch.set_ylim(-0.52, 0.52)
ax_arch.axis("off")
ax_arch.set_title("(b) Architectural Composition of Corpus", fontsize=7.9, fontweight="bold", color=NAVY, pad=2)

fig.subplots_adjust(left=0.14, right=0.98, top=0.92, bottom=0.03)
OUT_PDF.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(OUT_PDF, bbox_inches="tight", pad_inches=0.04)
if PREVIEW_PNG.parent.exists():
    fig.savefig(PREVIEW_PNG, dpi=240, bbox_inches="tight", pad_inches=0.04)
print(f"Regenerated {OUT_PDF} cleanly.")
