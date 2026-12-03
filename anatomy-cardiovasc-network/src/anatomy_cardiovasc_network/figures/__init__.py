"""Figure modules. Each has NAME and run(out_dir, data=None, **options) -> list of written files."""
from . import evidence_map, flow_sankey, graph_layout, hierarchy, mesh_export, radius_profiles

# Figure number in the project notes -> module. Figure 5 (anatomical overlay in the viewer) is not scripted.
REGISTRY = {
    1: graph_layout,
    2: flow_sankey,
    3: hierarchy,
    4: evidence_map,
    6: mesh_export,
    7: radius_profiles,
}
