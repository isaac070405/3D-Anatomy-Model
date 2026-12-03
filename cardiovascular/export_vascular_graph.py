import bpy
import json
import math
from mathutils import Vector

# ================= CONFIGURATION =================
OUTPUT_PATH = bpy.path.abspath("//vascular_network.json")
SCALE_TO_MM = 1000.0        # Set to 1000.0 if Blender scene units are meters; 1.0 if already mm
BASE_RADIUS_MM = 1.0        # Multiplier for Blender point.radius (Alt+S)
SNAP_TOLERANCE_MM = 1.5     # Distance threshold to merge endpoints into a single junction node
SAMPLES_PER_SPLINE = 16     # Number of evaluated points along each Bezier/NURBS curve
# =================================================


def infer_metadata_from_name(obj_name):
    """Infers vessel_type, circuit, and oxygenation from object name if custom props aren't set."""
    lower = obj_name.lower()
    is_pulmonary = "pulm" in lower
    is_portal = "portal" in lower or "hepatic_portal" in lower

    if is_pulmonary:
        circuit = "pulmonary"
        is_vein = "vein" in lower or "venous" in lower
        vessel_type = "vein" if is_vein else "artery"
        oxygenated = True if is_vein else False
    elif is_portal:
        circuit = "hepatic_portal"
        vessel_type = "portal_vein"
        oxygenated = False
    else:
        circuit = "systemic"
        is_vein = any(k in lower for k in ["vein", "vena", "venous", "saphenous", "jugular", "cephalic", "basilic"])
        vessel_type = "vein" if is_vein else "artery"
        oxygenated = not is_vein

    depth_layer = "superficial" if any(k in lower for k in ["superficial", "saphenous", "cephalic", "basilic"]) else "deep_visceral"
    return circuit, vessel_type, depth_layer, oxygenated


def sample_curve_world_points(obj, samples=SAMPLES_PER_SPLINE):
    """Evaluates world-space [x, y, z, radius_mm] points along a Bezier or NURBS curve."""
    depsgraph = bpy.context.evaluated_depsgraph_get()
    eval_obj = obj.evaluated_get(depsgraph)
    mesh = eval_obj.to_mesh()

    world_verts = [obj.matrix_world @ v.co for v in mesh.vertices]
    eval_obj.to_mesh_clear()

    if len(world_verts) < 2:
        return []

    spline = obj.data.splines[0]
    if spline.type == 'BEZIER':
        raw_radii = [p.radius * BASE_RADIUS_MM for p in spline.bezier_points]
    else:
        raw_radii = [p.radius * BASE_RADIUS_MM for p in spline.points]

    if not raw_radii:
        raw_radii = [1.0]

    total_verts = len(world_verts)
    step_indices = [
        min(total_verts - 1, round(i * (total_verts - 1) / max(1, samples - 1)))
        for i in range(samples)
    ]

    sampled = []
    for idx_pos, v_idx in enumerate(step_indices):
        co = world_verts[v_idx] * SCALE_TO_MM
        t = idx_pos / max(1, samples - 1)
        r_float = t * (len(raw_radii) - 1)
        r0 = int(math.floor(r_float))
        r1 = min(len(raw_radii) - 1, r0 + 1)
        frac = r_float - r0
        radius_mm = raw_radii[r0] * (1.0 - frac) + raw_radii[r1] * frac

        sampled.append([
            round(co.x, 2),
            round(co.y, 2),
            round(co.z, 2),
            round(radius_mm, 2)
        ])

    return sampled


def compute_length_mm(centerline):
    """Calculates total arc length in mm from sampled [x, y, z, r] points."""
    length = 0.0
    for i in range(1, len(centerline)):
        p0 = Vector(centerline[i - 1][:3])
        p1 = Vector(centerline[i][:3])
        length += (p1 - p0).length
    return round(length, 2)


class NodeRegistry:
    """Deduplicates and snaps vessel endpoints into shared graph junction nodes."""
    def __init__(self, tolerance_mm):
        self.tolerance = tolerance_mm
        self.nodes = []

    def get_or_create(self, pos_xyz, custom_label=None, node_type="junction"):
        p = Vector(pos_xyz)
        for node in self.nodes:
            if (Vector(node["pos"]) - p).length <= self.tolerance:
                if custom_label and node["label"].startswith("Junction "):
                    node["label"] = custom_label
                    node["type"] = node_type
                return node["id"], node["pos"]

        node_id = f"N{len(self.nodes) + 1:03d}"
        pos_rounded = [round(p.x, 2), round(p.y, 2), round(p.z, 2)]
        self.nodes.append({
            "id": node_id,
            "label": custom_label or f"Junction {len(self.nodes) + 1}",
            "type": node_type,
            "pos": pos_rounded
        })
        return node_id, pos_rounded


def export_vascular_json():
    selected_curves = [o for o in bpy.context.selected_objects if o.type == 'CURVE']
    if not selected_curves:
        selected_curves = [o for o in bpy.context.scene.objects if o.type == 'CURVE' and o.visible_get()]

    selected_curves.sort(key=lambda o: o.name)

    registry = NodeRegistry(SNAP_TOLERANCE_MM)
    edges = []

    for obj in bpy.context.scene.objects:
        if obj.type == 'EMPTY' and obj.name.startswith("NODE_"):
            pos = (obj.matrix_world.translation * SCALE_TO_MM)
            label = obj.get("label", obj.name.replace("NODE_", "").replace("_", " "))
            n_type = obj.get("node_type", "capillary_bed" if "cap" in obj.name.lower() else "chamber")
            registry.get_or_create([pos.x, pos.y, pos.z], custom_label=label, node_type=n_type)

    for idx, obj in enumerate(selected_curves, start=1):
        centerline = sample_curve_world_points(obj)
        if len(centerline) < 2:
            continue

        start_id, start_pos = registry.get_or_create(centerline[0][:3])
        end_id, end_pos = registry.get_or_create(centerline[-1][:3])

        centerline[0][:3] = start_pos
        centerline[-1][:3] = end_pos

        def_circuit, def_type, def_layer, def_oxy = infer_metadata_from_name(obj.name)

        vessel_name = obj.get("vessel_name", obj.name.replace("_", " "))
        circuit = obj.get("circuit", def_circuit)
        vessel_type = obj.get("vessel_type", def_type)
        depth_layer = obj.get("depth_layer", def_layer)
        oxygenated = bool(obj.get("oxygenated", def_oxy))

        mean_radius = round(sum(pt[3] for pt in centerline) / len(centerline), 2)
        length_mm = compute_length_mm(centerline)

        edges.append({
            "id": f"E{idx:03d}",
            "source": start_id,
            "target": end_id,
            "vessel_name": vessel_name,
            "circuit": circuit,
            "vessel_type": vessel_type,
            "depth_layer": depth_layer,
            "length_mm": length_mm,
            "radius_mm": mean_radius,
            "oxygenated": oxygenated,
            "centerline": centerline
        })

    output_data = {
        "directed": True,
        "metadata": {
            "system": "Human Systemic, Pulmonary & Hepatic Portal Circulation",
            "units": "mm, mL/s",
            "coordinate_space": "world_mm"
        },
        "nodes": registry.nodes,
        "edges": edges
    }

    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(output_data, f, indent=2)

    print(f"Exported {len(registry.nodes)} nodes and {len(edges)} vessels to {OUTPUT_PATH}")


if __name__ == "__main__":
    export_vascular_json()
