"""Method 3: vessel hierarchy. Sunburst from the aortic valve (arteries) and from the right atrium (veins, traced backwards)."""
import networkx as nx
import plotly.graph_objects as go
from common import load, FIG

d = load()
E = d["edges"]


def tree(edges, root, reverse, extra_children=()):
    """BFS tree. Returns rows (id, parent, label, length, radius, gen, evidence). Each edge is a tree node, its parent is the edge that feeds it."""
    G = nx.DiGraph()
    for e in edges:
        u, v = (e["target"], e["source"]) if reverse else (e["source"], e["target"])
        G.add_edge(u, v, e=e)
    for u, v in extra_children:
        G.add_edge(u, v, e=None)
    rows, seen, parent_edge = [], set(), {root: "ROOT"}
    q = [root]
    while q:
        n = q.pop(0)
        for k in G.successors(n):
            e = G[n][k]["e"]
            if k in seen and e is not None:
                continue
            if e is None:
                parent_edge[k] = "ROOT"; q.append(k); continue
            if e["id"] in seen:
                continue
            seen.add(e["id"]); seen.add(k)
            rows.append((e["id"], parent_edge[n], e["vessel_name"], e["length_mm"], e["radius_mm"], e["evidence"]))
            parent_edge[k] = e["id"]
            q.append(k)
    return rows


def sunburst(rows, title, fname, rootlabel):
    ids = ["ROOT"] + [r[0] for r in rows]
    par = [""] + [r[1] for r in rows]
    lab = [rootlabel] + [r[2].split(" (")[0] for r in rows]
    val = [0] + [max(r[3], 1) for r in rows]
    rad = [0] + [r[4] for r in rows]
    ev = [""] + [r[5] for r in rows]
    fig = go.Figure(go.Sunburst(ids=ids, parents=par, labels=lab, values=val, branchvalues="remainder", maxdepth=-1,
                                marker=dict(colors=rad, colorscale="Viridis", reversescale=True, showscale=True,
                                            colorbar=dict(title="radius (mm)")),
                                customdata=[[r, e] for r, e in zip(rad, ev)],
                                hovertemplate="%{label}<br>radius %{customdata[0]} mm (%{customdata[1]})<br>id %{id}<extra></extra>"))
    fig.update_layout(title=title, width=1100, height=1100, margin=dict(t=60, l=0, r=0, b=0))
    fig.write_html(FIG / f"{fname}.html", include_plotlyjs="cdn")
    fig.update_traces(maxdepth=8)
    fig.write_image(FIG / f"{fname}.png", scale=1)
    print(fname, len(rows), "vessel segments")


art = [e for e in E if e["vessel_type"] == "artery" and e["circuit"] == "systemic"]
sunburst(tree(art, "AO_VALVE", False, [("AO_VALVE", "AO_RCA_OSTIUM"), ("AO_VALVE", "AO_LCA_OSTIUM")]),
         "Systemic arterial hierarchy from the aortic valve (segment size = path length, colour = radius). Click a sector to zoom. Anastomosing segments that rejoin a visited node are not drawn.",
         "fig3_hierarchy_arterial", "Aortic valve")
ven = [e for e in E if e["vessel_type"] == "vein" and e["circuit"] == "systemic"]
sunburst(tree(ven, "RA", True, [("RA", "RA_SVC_ORIFICE"), ("RA", "RA_IVC_ORIFICE"), ("RA", "RA_CS_ORIFICE")]),
         "Systemic venous hierarchy from the right atrium, traced against flow (segment size = path length, colour = radius).",
         "fig3_hierarchy_venous", "Right atrium")
