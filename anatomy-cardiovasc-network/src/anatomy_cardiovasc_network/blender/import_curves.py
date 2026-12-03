"""Method 6 (run inside Blender 3.x or 4.x): Scripting tab, open this file, Run Script.

Creates one POLY curve per edge with a radius per point, bevel depth 1 so the point radius sets the tube radius,
and groups the curves into collections by vessel type. Units: the graph is in mm, the scene scale 0.001 gives metres.
Set DATA below to the full path of aorta_centerline.json when the file is run from Blender's text editor.
Print the path with: anatomy-cardiovasc data-path
"""
import json
import bpy

try:
    from pathlib import Path
    DATA = str(Path(__file__).resolve().parent.parent / "data" / "aorta_centerline.json")
except NameError:   # Blender text editor has no __file__
    DATA = "/full/path/to/aorta_centerline.json"
SCALE = 0.001

COLORS = {"artery": (0.78, 0.12, 0.12, 1), "vein": (0.2, 0.35, 0.75, 1), "portal_vein": (0.47, 0.2, 0.6, 1),
          "pulmonary_artery": (0.9, 0.47, 0.16, 1), "pulmonary_vein": (0.24, 0.67, 0.78, 1)}


def material(name):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.diffuse_color = COLORS[name]
    return m


with open(DATA) as f:
    g = json.load(f)

cols = {}
for e in g["edges"]:
    key = e["vessel_type"]
    if e["circuit"] == "pulmonary":
        key = "pulmonary_" + ("artery" if e["vessel_type"] == "artery" else "vein")
    if key not in cols:
        cols[key] = bpy.data.collections.new(key)
        bpy.context.scene.collection.children.link(cols[key])
    cu = bpy.data.curves.new(e["id"], "CURVE")
    cu.dimensions = "3D"
    cu.bevel_depth = 1.0          # multiplied by each point radius
    cu.bevel_resolution = 4
    cu.use_fill_caps = True
    sp = cu.splines.new("POLY")
    pts = e["centerline"]
    sp.points.add(len(pts) - 1)
    for p, (x, y, z, r) in zip(sp.points, pts):
        # graph axes: x left, y up, z anterior. Blender is Z-up, so map (x, y, z) to (x, -z, y)
        p.co = (x * SCALE, -z * SCALE, y * SCALE, 1.0)
        p.radius = r * SCALE
    ob = bpy.data.objects.new(f'{e["id"]} {e["vessel_name"]}', cu)
    ob["radius_mm"] = e["radius_mm"]
    ob["length_mm"] = e["length_mm"]
    ob["evidence_note"] = "see cardiovascular/README.md"
    ob.data.materials.append(material(key))
    cols[key].objects.link(ob)
print("imported", len(g["edges"]), "vessels")
