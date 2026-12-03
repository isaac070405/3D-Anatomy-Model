"""Method 4: data-quality map. Edges coloured by radius evidence (sourced or estimate)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from collections import defaultdict
from common import load, FIG

COL = {"sourced": "#1b7837", "estimate": "#d6604d"}
d = load()
views = [("Coronal (x, y)", 0, 1), ("Sagittal (z, y)", 2, 1)]
fig, axes = plt.subplots(1, 3, figsize=(15, 8), gridspec_kw={"width_ratios": [1, 0.7, 0.9]})
for ax, (title, a, b) in zip(axes[:2], views):
    for e in d["edges"]:
        c = np.array(e["centerline"])
        r = c[:, 3]
        ax.plot(c[:, a], c[:, b], color=COL[e["evidence"]], lw=0.6 + 0.35 * r.mean(), solid_capstyle="round", alpha=0.9)
    ax.set_title(title); ax.set_aspect("equal"); ax.set_xlabel("mm"); ax.set_ylabel("mm")
axes[0].plot([], [], color=COL["sourced"], label="radius sourced from literature")
axes[0].plot([], [], color=COL["estimate"], label="radius estimated")
axes[0].legend(loc="lower left", fontsize=8)
# share of total path length by region group (edge id prefix is not a region, so use vessel_type and circuit)
tot = defaultdict(lambda: defaultdict(float))
for e in d["edges"]:
    g = "pulmonary" if e["circuit"] == "pulmonary" else ("portal" if e["circuit"] == "hepatic_portal" else e["vessel_type"])
    tot[g][e["evidence"]] += e["length_mm"]
groups = ["artery", "vein", "portal", "pulmonary"]
ax = axes[2]
s = [tot[g]["sourced"] for g in groups]; u = [tot[g]["estimate"] for g in groups]
ax.barh(groups, [x / (x + y) * 100 if x + y else 0 for x, y in zip(s, u)], color=COL["sourced"], label="sourced")
ax.barh(groups, [y / (x + y) * 100 if x + y else 0 for x, y in zip(s, u)],
        left=[x / (x + y) * 100 if x + y else 0 for x, y in zip(s, u)], color=COL["estimate"], label="estimate")
for i, g in enumerate(groups):
    ax.text(2, i, f"{(s[i]+u[i])/1000:.1f} m", va="center", color="white", fontsize=9)
ax.set_xlabel("% of path length"); ax.set_title("Evidence share by vessel group"); ax.legend(fontsize=8, loc="lower right")
fig.suptitle("Radius evidence in the vascular graph (classified by vessel name, taper ends may still be estimates)")
fig.tight_layout(); fig.savefig(FIG / "fig4_evidence_map.png", dpi=150)
print("ok")
