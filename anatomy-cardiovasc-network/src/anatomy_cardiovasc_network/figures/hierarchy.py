"""Figure 3: vessel hierarchy as a sunburst, from the aortic valve (arteries) and from the right atrium (veins, traced backwards)."""
import networkx as nx
import plotly.graph_objects as go

from ..network import load
from ._util import write_plotly

NAME = "hierarchy"


def tree(edges, root, reverse, extra_children=()):
    """Breadth-first tree. Each edge is a tree node whose parent is the edge that feeds it.
    Edges that rejoin an already visited junction (anastomoses, parallel veins) are skipped."""
    G = nx.DiGraph()
    for e in edges:
        u, v = (e["target"], e["source"]) if reverse else (e["source"], e["target"])
        G.add_edge(u, v, e=e)
    for u, v in extra_children:
        G.add_edge(u, v, e=None)
    rows, seen, parent_edge, q = [], set(), {root: "ROOT"}, [root]
    while q:
        n = q.pop(0)
        for k in G.successors(n):
            e = G[n][k]["e"]
            if e is None:
                parent_edge[k] = "ROOT"; q.append(k); continue
            if k in seen or e["id"] in seen:
                continue
            seen.add(e["id"]); seen.add(k)
            rows.append((e["id"], parent_edge[n], e["vessel_name"], e["length_mm"], e["radius_mm"], e["evidence"]))
            parent_edge[k] = e["id"]; q.append(k)
    return rows


def sunburst(rows, title, rootlabel):
    ids = ["ROOT"] + [r[0] for r in rows]
    fig = go.Figure(go.Sunburst(
        ids=ids, parents=[""] + [r[1] for r in rows], labels=[rootlabel] + [r[2].split(" (")[0] for r in rows],
        values=[0] + [max(r[3], 1) for r in rows], branchvalues="remainder", maxdepth=-1,
        marker=dict(colors=[0] + [r[4] for r in rows], colorscale="Viridis", reversescale=True, showscale=True, colorbar=dict(title="radius (mm)")),
        customdata=[[0, ""]] + [[r[4], r[5]] for r in rows],
        hovertemplate="%{label}<br>radius %{customdata[0]} mm (%{customdata[1]})<br>id %{id}<extra></extra>"))
    fig.update_layout(title=title, width=1100, height=1100, margin=dict(t=60, l=0, r=0, b=0))
    return fig


def run(out_dir, data=None, png=True, **_):
    d = load(data); E = d["edges"]
    written = []
    art = [e for e in E if e["vessel_type"] == "artery" and e["circuit"] == "systemic"]
    fig = sunburst(tree(art, "AO_VALVE", False, [("AO_VALVE", "AO_RCA_OSTIUM"), ("AO_VALVE", "AO_LCA_OSTIUM")]),
                   "Systemic arterial hierarchy from the aortic valve (segment size = path length, colour = radius). Click a sector to zoom. "
                   "Anastomosing segments that rejoin a visited node are not drawn.", "Aortic valve")
    written += write_plotly(fig, out_dir, "fig3_hierarchy_arterial", png=png)
    ven = [e for e in E if e["vessel_type"] == "vein" and e["circuit"] == "systemic"]
    fig = sunburst(tree(ven, "RA", True, [("RA", "RA_SVC_ORIFICE"), ("RA", "RA_IVC_ORIFICE"), ("RA", "RA_CS_ORIFICE")]),
                   "Systemic venous hierarchy from the right atrium, traced against flow (segment size = path length, colour = radius).", "Right atrium")
    written += write_plotly(fig, out_dir, "fig3_hierarchy_venous", png=png)
    return written
