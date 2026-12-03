"""Figure 4: data-quality map. Edges coloured by radius evidence (sourced or estimate), plus share by vessel group."""
from collections import defaultdict

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from ..network import load
from ._util import out_path

NAME = "evidence_map"
COL = {"sourced": "#1b7837", "estimate": "#d6604d"}


def run(out_dir, data=None, **_):
    d = load(data)
    fig, axes = plt.subplots(1, 3, figsize=(15, 8), gridspec_kw={"width_ratios": [1, 0.7, 0.9]})
    for ax, (title, a, b) in zip(axes[:2], [("Coronal (x, y)", 0, 1), ("Sagittal (z, y)", 2, 1)]):
        for e in d["edges"]:
            c = np.array(e["centerline"])
            ax.plot(c[:, a], c[:, b], color=COL[e["evidence"]], lw=0.6 + 0.35 * c[:, 3].mean(), solid_capstyle="round", alpha=0.9)
        ax.set_title(title); ax.set_aspect("equal"); ax.set_xlabel("mm"); ax.set_ylabel("mm")
    axes[0].plot([], [], color=COL["sourced"], label="radius sourced from literature")
    axes[0].plot([], [], color=COL["estimate"], label="radius estimated")
    axes[0].legend(loc="lower left", fontsize=8)
    tot = defaultdict(lambda: defaultdict(float))
    for e in d["edges"]:
        g = "pulmonary" if e["circuit"] == "pulmonary" else ("portal" if e["circuit"] == "hepatic_portal" else e["vessel_type"])
        tot[g][e["evidence"]] += e["length_mm"]
    groups = ["artery", "vein", "portal", "pulmonary"]
    s = [tot[g]["sourced"] for g in groups]; u = [tot[g]["estimate"] for g in groups]
    share = [x / (x + y) * 100 if x + y else 0 for x, y in zip(s, u)]
    ax = axes[2]
    ax.barh(groups, share, color=COL["sourced"], label="sourced")
    ax.barh(groups, [100 - v for v in share], left=share, color=COL["estimate"], label="estimate")
    for i in range(len(groups)):
        ax.text(2, i, f"{(s[i] + u[i]) / 1000:.1f} m", va="center", color="white", fontsize=9)
    ax.set_xlabel("% of path length"); ax.set_title("Evidence share by vessel group"); ax.legend(fontsize=8, loc="lower right")
    fig.suptitle("Radius evidence in the vascular graph (classified by vessel name, taper ends may still be estimates)")
    fig.tight_layout()
    p = out_path(out_dir, "fig4_evidence_map.png"); fig.savefig(p, dpi=150); plt.close(fig)
    return [p]
