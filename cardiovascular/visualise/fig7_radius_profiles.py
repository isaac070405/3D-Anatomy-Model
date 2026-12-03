"""Method 7: radius against path length along chosen routes. Marker colour = radius evidence."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import networkx as nx
import numpy as np
from common import load, FIG

COL = {"sourced": "#1b7837", "estimate": "#d6604d"}
d = load()
G = nx.DiGraph()
for e in d["edges"]:
    G.add_edge(e["source"], e["target"], e=e)
ROUTES = [
    ("Aortic valve to right foot (dorsalis pedis)", "AO_VALVE", "DPA_FOOT_END_R"),
    ("Aortic valve to right radial artery end", "AO_VALVE", "RAD_END_R"),
    ("Right great saphenous vein origin to right atrium", "GSV_START_R", "RA_IVC_ORIFICE"),
    ("Right radial vein origin to right atrium", "RADV_START_R", "RA_SVC_ORIFICE"),
    ("Pulmonary valve to left lung hilum (lung bed not modelled)", "PV_VALVE", "PA_HILUM_L"),
    ("Superior mesenteric vein origin to left portal vein end", "SMV_START", "LPV_END"),
]
fig, axes = plt.subplots(3, 2, figsize=(13, 11)); axes = axes.ravel()
for ax, (title, s, t) in zip(axes, ROUTES):
    if t is None:
        # follow edges to the first reachable chamber-side orifice node
        cands = [n for n in nx.descendants(G, s) if G.out_degree(n) == 0]
        t = cands[0] if cands else s
    try:
        path = nx.shortest_path(G, s, t)
    except nx.NetworkXNoPath:
        ax.set_title(title + " (no path)"); continue
    x0 = 0.0; xt = []; lab = []
    for u, v in zip(path[:-1], path[1:]):
        e = G[u][v]["e"]; c = np.array(e["centerline"])
        seg = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(c[:, :3], axis=0), axis=1))])
        ax.plot(x0 + seg, c[:, 3], color=COL[e["evidence"]], lw=2.2)
        xt.append(x0); lab.append(e["vessel_name"].split(" (")[0][:22])
        x0 += seg[-1]
    ax.set_title(title, fontsize=10); ax.set_xlabel("path length (mm)"); ax.set_ylabel("radius (mm)")
    ax.set_xticks(xt[:: max(1, len(xt) // 6)]); ax.set_xticklabels([f"{x:.0f}" for x in xt[:: max(1, len(xt) // 6)]], fontsize=8)
    ax.grid(alpha=.3)
axes[0].plot([], [], color=COL["sourced"], label="sourced"); axes[0].plot([], [], color=COL["estimate"], label="estimate"); axes[0].legend()
fig.suptitle("Radius taper along vessel routes (steps mark method changes between sources)")
fig.tight_layout(); fig.savefig(FIG / "fig7_radius_profiles.png", dpi=150); print("ok")
