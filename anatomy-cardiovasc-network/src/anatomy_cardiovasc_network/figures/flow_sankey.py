"""Figure 2: Sankey diagrams. Link width = modelled flow (mL/s) from flow.py (Murray's law, an assumption)."""
import plotly.graph_objects as go

from ..flow import compute
from ._util import write_plotly

NAME = "flow_sankey"
GROUPS = {
    "arterial": lambda e: (e["vessel_type"] == "artery" and e["circuit"] == "systemic") or (e["circuit"] == "pulmonary" and e["vessel_type"] == "artery"),
    "venous": lambda e: e["vessel_type"] in ("vein", "portal_vein") or (e["circuit"] == "pulmonary" and e["vessel_type"] == "vein"),
}
PAL = {"sourced": "rgba(27,120,55,0.55)", "estimate": "rgba(214,96,77,0.55)"}


def run(out_dir, data=None, png=True, **_):
    d = compute(data)
    written = []
    for name, sel in GROUPS.items():
        links = [e for e in d["edges"] if sel(e) and e["flow_mL_s"]]
        nid = {}
        for e in links:
            for n in (e["source"], e["target"]):
                nid.setdefault(n, len(nid))
        through = {}
        for e in links:
            through[e["target"]] = through.get(e["target"], 0) + e["flow_mL_s"]
            through.setdefault(e["source"], 0)
        labels = [n if through.get(n, 0) > 8 else "" for n in nid]     # label only busy junctions
        fig = go.Figure(go.Sankey(
            arrangement="snap",
            node=dict(label=labels, pad=6, thickness=8, color="#555", customdata=list(nid), hovertemplate="%{customdata}<extra></extra>"),
            link=dict(source=[nid[e["source"]] for e in links], target=[nid[e["target"]] for e in links],
                      value=[e["flow_mL_s"] for e in links], color=[PAL[e["evidence"]] for e in links],
                      customdata=[f'{e["vessel_name"]}<br>radius {e["radius_mm"]} mm<br>radius evidence: {e["evidence"]}' for e in links],
                      hovertemplate="%{customdata}<br>modelled flow %{value:.2f} mL/s<extra></extra>")))
        fig.update_layout(title=f"{name.capitalize()} tree: link width = modelled flow (Murray's law split of 5 L/min, assumed, not measured). "
                                "Green = sourced radius, red = estimated radius", font_size=9, width=1900, height=1100)
        written += write_plotly(fig, out_dir, f"fig2_flow_sankey_{name}", png=png)
    return written
