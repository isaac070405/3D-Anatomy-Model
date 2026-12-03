"""Method 6 (runs here): build tubes with per-point radius from the centerlines and write a GLB for Blender, Three.js or any 3D viewer.

Axes: the graph uses x = patient left, y = up, z = anterior (millimetres). GLB is metres and Y-up, so no axis swap is needed.
Blender's glTF importer converts Y-up to Z-up itself.
"""
import numpy as np
from ..network import load
from ._util import out_path

NAME = "mesh_export"
SEG = 14


def tube(c, seg=SEG):
    """Parallel-transport frames along the polyline c (n x 4: x, y, z, radius). Returns vertices and faces."""
    p, r = c[:, :3], c[:, 3]
    t = np.gradient(p, axis=0)
    t /= np.linalg.norm(t, axis=1, keepdims=True) + 1e-12
    n0 = np.cross(t[0], [0, 0, 1.0])
    if np.linalg.norm(n0) < 1e-6:
        n0 = np.cross(t[0], [1.0, 0, 0])
    n = n0 / np.linalg.norm(n0)
    verts, ang = [], np.linspace(0, 2 * np.pi, seg, endpoint=False)
    for i in range(len(p)):
        if i:
            b = np.cross(t[i - 1], t[i])
            if np.linalg.norm(b) > 1e-9:
                b /= np.linalg.norm(b)
                th = np.arccos(np.clip(np.dot(t[i - 1], t[i]), -1, 1))
                n = n * np.cos(th) + np.cross(b, n) * np.sin(th) + b * np.dot(b, n) * (1 - np.cos(th))
        m = np.cross(t[i], n)
        for a in ang:
            verts.append(p[i] + r[i] * (np.cos(a) * n + np.sin(a) * m))
    faces = []
    for i in range(len(p) - 1):
        for j in range(seg):
            a, b = i * seg + j, i * seg + (j + 1) % seg
            faces += [[a, b, b + seg], [a, b + seg, a + seg]]
    return np.array(verts), np.array(faces)


def run(out_dir, data=None, **_):
    import trimesh   # imported here so the other figures work without it
    d = load(data)
    scene = trimesh.Scene()
    for e in d["edges"]:
        v, f = tube(np.array(e["centerline"], float))
        if e["circuit"] == "pulmonary":
            col = (230, 120, 40, 255) if e["vessel_type"] == "artery" else (60, 170, 200, 255)
        else:
            col = {"artery": (200, 40, 40, 255), "vein": (50, 90, 190, 255), "portal_vein": (120, 50, 150, 255)}[e["vessel_type"]]
        m = trimesh.Trimesh(v * 0.001, f, process=False)
        m.visual.face_colors = col
        scene.add_geometry(m, node_name=f'{e["id"]} {e["vessel_name"]}', geom_name=e["id"])
    p = out_path(out_dir, "vascular_network.glb")
    scene.export(p)
    return [p]
