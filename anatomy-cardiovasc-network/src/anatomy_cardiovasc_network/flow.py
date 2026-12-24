"""Modelled flow (mL/s) per edge. This is NOT measured. The graph stores no flow.

Rule: Murray's law. Flow splits at a branch in proportion to child radius cubed.
Arteries: 5 L/min (83.3 mL/s) leaves the aortic valve, 5% of it enters the two coronary ostia.
Veins: flow is traced backwards from the right atrium orifices (SVC 30%, IVC 65%, coronary sinus 5%).
Pulmonary arteries: all cardiac output leaves the pulmonary valve. Pulmonary veins: traced back from the left atrium.
Fetal vessels carry no flow in this adult model.
The portal system gets 20% of cardiac output, traced back from the two portal branch ends.
"""
import networkx as nx
from .network import load

CO = 5000 / 60  # mL/s
ART_ROOT = "AO_VALVE"


def _acyclic(G):
    """Drop edges that close a directed cycle (anterior and posterior communicating arteries)."""
    G = G.copy()
    while True:
        try:
            cyc = nx.find_cycle(G)
        except nx.NetworkXNoCycle:
            return G
        u, v = cyc[-1][:2]
        G.remove_edge(u, v)


def _propagate(G, sources):
    """Push flow from source nodes downstream, splitting by child radius cubed. Returns {(u,v): flow}."""
    G = _acyclic(G)
    node_flow = {n: 0.0 for n in G}
    for n, f in sources.items():
        node_flow[n] += f
    out = {}
    for n in nx.topological_sort(G):
        kids = list(G.successors(n))
        if not kids or node_flow[n] == 0:
            continue
        w = [G[n][k]["r"] ** 3 for k in kids]
        for k, wi in zip(kids, w):
            f = node_flow[n] * wi / sum(w)
            out[(n, k)] = f
            node_flow[k] += f
    return out


def compute(path=None):
    d = load(path)
    E = d["edges"]
    flow = {}
    # arterial: systemic arteries + pulmonary trunk and arteries
    GA = nx.DiGraph()
    for e in E:
        if e["vessel_type"] == "artery" and e["circuit"] != "fetal":
            GA.add_edge(e["source"], e["target"], r=e["radius_mm"], id=e["id"])
    GA.add_edge(ART_ROOT, "AO_RCA_OSTIUM", r=1.0, id=None)
    GA.add_edge(ART_ROOT, "AO_LCA_OSTIUM", r=1.0, id=None)
    # force 5% to the coronaries by splitting manually: seed coronary ostia directly, root gets the rest
    G2 = GA.copy(); G2.remove_edge(ART_ROOT, "AO_RCA_OSTIUM"); G2.remove_edge(ART_ROOT, "AO_LCA_OSTIUM")
    f = _propagate(G2, {ART_ROOT: CO * 0.95, "AO_RCA_OSTIUM": CO * 0.05 * 0.5, "AO_LCA_OSTIUM": CO * 0.05 * 0.5})
    for (u, v), val in f.items():
        flow[G2[u][v]["id"]] = val
    # pulmonary arteries (circuit pulmonary, flow forward from PV_VALVE)
    GP = nx.DiGraph()
    for e in E:
        if e["circuit"] == "pulmonary" and e["vessel_type"] == "artery":
            GP.add_edge(e["source"], e["target"], r=e["radius_mm"], id=e["id"])
    for (u, v), val in _propagate(GP, {"PV_VALVE": CO}).items():
        flow[GP[u][v]["id"]] = val
    # veins: reverse graphs, sources are the sinks
    def reverse_flow(types, circuits, sinks, skip=()):
        GR = nx.DiGraph()
        for e in E:
            if e["id"] in skip or e["vessel_type"] not in types or e["circuit"] not in circuits:
                continue
            GR.add_edge(e["target"], e["source"], r=e["radius_mm"], id=e["id"])
        for (u, v), val in _propagate(GR, sinks).items():
            flow[GR[u][v]["id"]] = val
    reverse_flow({"vein"}, {"systemic"}, {"RA_SVC_ORIFICE": CO * .30, "RA_IVC_ORIFICE": CO * .65, "RA_CS_ORIFICE": CO * .05})
    reverse_flow({"portal_vein"}, {"hepatic_portal"}, {"RPV_END": CO * .20 * .6, "LPV_END": CO * .20 * .4})
    GV = nx.DiGraph()
    pv = {e["id"] for e in E if e["circuit"] == "pulmonary" and e["vessel_type"] == "vein"}
    for e in E:
        if e["id"] in pv:
            flow[e["id"]] = CO * e["radius_mm"] ** 3  # placeholder, normalised below
    tot = sum(flow[i] for i in pv)
    for i in pv:
        flow[i] = flow[i] / tot * CO
    # parallel edges share one graph edge in networkx (for example medial and lateral brachial veins): split equally
    groups = {}
    for e in E:
        groups.setdefault((e["source"], e["target"]), []).append(e["id"])
    for ids in groups.values():
        have = [flow[i] for i in ids if i in flow]
        if len(ids) > 1 and have:
            for i in ids:
                flow[i] = have[0] / len(ids)
    for e in E:
        e["flow_mL_s"] = 0.0 if e["circuit"] == "fetal" else flow.get(e["id"])
    return d


if __name__ == "__main__":
    d = compute()
    miss = [e["id"] for e in d["edges"] if e["flow_mL_s"] is None]
    print("edges without flow:", len(miss), miss[:20])
    for i in ("AOE01", "ABD01", "LGL01", "VSV01B", "VCA01", "VCA03", "VPV03", "PUL01"):
        e = next((x for x in d["edges"] if x["id"] == i), None)
        if e: print(i, e["vessel_name"], round(e["flow_mL_s"] or 0, 1))
