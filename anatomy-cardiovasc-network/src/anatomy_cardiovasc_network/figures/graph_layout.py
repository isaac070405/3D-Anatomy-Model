"""Figure 1: network graph layout. Node = junction, line width = radius, colour = vessel type and evidence."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import networkx as nx

from ..network import load
from ._util import out_path

NAME = "graph_layout"
CIRC = {("artery", "sourced"): "#b2182b", ("artery", "estimate"): "#f4a582",
        ("vein", "sourced"): "#2166ac", ("vein", "estimate"): "#92c5de",
        ("portal_vein", "sourced"): "#762a83", ("portal_vein", "estimate"): "#c2a5cf"}
LABELLED = ("AO_VALVE", "RA_SVC_ORIFICE", "RA_IVC_ORIFICE", "PV_VALVE", "AO_BRACHIO", "CELIAC_BIF", "PORTA_HEPATIS")


def run(out_dir, data=None, **_):
    d = load(data)
    G = nx.DiGraph()
    for n in d["nodes"]:
        G.add_node(n["id"], t=n["type"])
    for e in d["edges"]:
        G.add_edge(e["source"], e["target"], e=e)
    pos = nx.kamada_kawai_layout(G.to_undirected())   # needs scipy
    fig, ax = plt.subplots(figsize=(15, 15))
    for u, v, a in G.edges(data=True):
        e = a["e"]
        ax.annotate("", xy=pos[v], xytext=pos[u],
                    arrowprops=dict(arrowstyle="-", color=CIRC[(e["vessel_type"], e["evidence"])], lw=0.6 + 0.5 * e["radius_mm"], alpha=.85))
    nx.draw_networkx_nodes(G, pos, node_size=[40 if G.nodes[n]["t"] == "chamber" else 8 for n in G], node_color="#333", ax=ax)
    for n in G:
        if G.nodes[n]["t"] == "chamber" or n in LABELLED:
            ax.text(*pos[n], n, fontsize=8, weight="bold")
    for k, c in CIRC.items():
        ax.plot([], [], color=c, lw=3, label=f"{k[0]}, {k[1]}")
    ax.legend(loc="lower left"); ax.set_axis_off()
    ax.set_title("Vessel graph topology (Kamada-Kawai layout, line width = radius)")
    fig.tight_layout()
    p = out_path(out_dir, "fig1_graph_layout.png"); fig.savefig(p, dpi=130); plt.close(fig)
    return [p]
