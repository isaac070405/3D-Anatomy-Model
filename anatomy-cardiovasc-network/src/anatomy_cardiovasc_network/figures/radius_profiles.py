"""Figure 7: radius against path length along chosen routes. Line colour = radius evidence."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import networkx as nx
import numpy as np

from ..network import load
from ._util import out_path

NAME = "radius_profiles"
COL = {"sourced": "#1b7837", "estimate": "#d6604d"}
# (title, start node, end node). Any pair of node ids joined by a directed path works.
ROUTES = [
    ("Aortic valve to right foot (dorsalis pedis)", "AO_VALVE", "DPA_FOOT_END_R"),
    ("Aortic valve to right radial artery end", "AO_VALVE", "RAD_END_R"),
    ("Right great saphenous vein origin to right atrium", "GSV_START_R", "RA_IVC_ORIFICE"),
    ("Right radial vein origin to right atrium", "RADV_START_R", "RA_SVC_ORIFICE"),
    ("Pulmonary valve to left lung hilum (lung bed not modelled)", "PV_VALVE", "PA_HILUM_L"),
    ("Superior mesenteric vein origin to left portal vein end", "SMV_START", "LPV_END"),
]


def run(out_dir, data=None, routes=None, **_):
    d = load(data)
    G = nx.DiGraph()
    for e in d["edges"]:
        G.add_edge(e["source"], e["target"], e=e)
    routes = routes or ROUTES
    rows = (len(routes) + 1) // 2
    fig, axes = plt.subplots(rows, 2, figsize=(13, 3.7 * rows)); axes = np.atleast_1d(axes).ravel()
    for ax, (title, s, t) in zip(axes, routes):
        try:
            path = nx.shortest_path(G, s, t)
        except (nx.NetworkXNoPath, nx.NodeNotFound):
            ax.set_title(title + " (no path)"); continue
        x0, xt = 0.0, []
        for u, v in zip(path[:-1], path[1:]):
            e = G[u][v]["e"]; c = np.array(e["centerline"])
            seg = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(c[:, :3], axis=0), axis=1))])
            ax.plot(x0 + seg, c[:, 3], color=COL[e["evidence"]], lw=2.2)
            xt.append(x0); x0 += seg[-1]
        ax.set_title(title, fontsize=10); ax.set_xlabel("path length (mm)"); ax.set_ylabel("radius (mm)")
        step = max(1, len(xt) // 6)
        ax.set_xticks(xt[::step]); ax.set_xticklabels([f"{x:.0f}" for x in xt[::step]], fontsize=8); ax.grid(alpha=.3)
    axes[0].plot([], [], color=COL["sourced"], label="sourced"); axes[0].plot([], [], color=COL["estimate"], label="estimate"); axes[0].legend()
    fig.suptitle("Radius taper along vessel routes (steps mark method changes between sources)")
    fig.tight_layout()
    p = out_path(out_dir, "fig7_radius_profiles.png"); fig.savefig(p, dpi=150); plt.close(fig)
    return [p]
