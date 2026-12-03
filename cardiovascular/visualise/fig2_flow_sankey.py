"""Method 2: Sankey diagrams, link width = modelled flow (mL/s). Flow comes from flow_model.py (Murray's law, assumed)."""
import plotly.graph_objects as go
from flow_model import compute
from common import FIG, base_name

d = compute()
E = d["edges"]
GROUPS = {
    "arterial": lambda e: e["vessel_type"] == "artery" and e["circuit"] == "systemic" or e["id"] in ("PUL01", "PUL02", "PUL03"),
    "venous": lambda e: e["vessel_type"] in ("vein", "portal_vein") or e["id"] in ("PUL04", "PUL05", "PUL06", "PUL07"),
}
PAL = {"sourced": "rgba(27,120,55,0.55)", "estimate": "rgba(214,96,77,0.55)"}
for name, sel in GROUPS.items():
    links = [e for e in E if sel(e) and e["flow_mL_s"]]
    nid = {}
    for e in links:
        for n in (e["source"], e["target"]):
            nid.setdefault(n, len(nid))
    # label only nodes that carry more than 8 mL/s through them
    through = {}
    for e in links:
        through[e["target"]] = through.get(e["target"], 0) + e["flow_mL_s"]
        through.setdefault(e["source"], 0)
    labels = [n if through.get(n, 0) > 8 else "" for n in nid]
    fig = go.Figure(go.Sankey(
        arrangement="snap",
        node=dict(label=labels, pad=6, thickness=8, color="#555",
                  customdata=list(nid), hovertemplate="%{customdata}<extra></extra>"),
        link=dict(source=[nid[e["source"]] for e in links], target=[nid[e["target"]] for e in links],
                  value=[e["flow_mL_s"] for e in links], color=[PAL[e["evidence"]] for e in links],
                  customdata=[f'{e["vessel_name"]}<br>radius {e["radius_mm"]} mm<br>radius evidence: {e["evidence"]}' for e in links],
                  hovertemplate="%{customdata}<br>modelled flow %{value:.2f} mL/s<extra></extra>")))
    fig.update_layout(title=f"{name.capitalize()} tree: link width = modelled flow (Murray's law split of 5 L/min, assumed, not measured). Green = sourced radius, red = estimated radius",
                      font_size=9, width=1900, height=1100)
    fig.write_html(FIG / f"fig2_flow_sankey_{name}.html", include_plotlyjs="cdn")
    try:
        fig.write_image(FIG / f"fig2_flow_sankey_{name}.png", scale=1)
    except Exception as ex:
        print("png failed", name, str(ex)[:120])
    print(name, len(links), "links")
