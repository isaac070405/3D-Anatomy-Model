#!/usr/bin/env python3
"""Builds src/anatomy_cardiovasc_network/data/aorta_centerline.json: the thoracic and abdominal aorta as graph edges with 4D centerlines.

Path: the aorta spline of the viewer (AP in "Anatomical 3D Model/anatomy-part1.js", metres) so the centerline
sits inside the existing heart and spine. Coordinates are converted to mm, the schema unit of this project.
Radii: literature adult values, set at anatomical landmarks and interpolated by arc length.
Run: python3 build_aorta_centerline.py   (needs numpy)
"""
import json
import numpy as np
from pathlib import Path

# aorta control points from anatomy-part1.js (x right-to-left, y up, z front), metres
AP = np.array([[0.006, 1.288, 0.042], [0.004, 1.33, 0.044], [0.01, 1.37, 0.036], [0.026, 1.388, 0.012],
               [0.038, 1.375, -0.018], [0.036, 1.34, -0.03], [0.03, 1.28, -0.032], [0.026, 1.2, -0.03],
               [0.02, 1.12, -0.03], [0.014, 1.05, -0.03], [0.005, 0.96, -0.025], [0, 0.9, -0.02]]) * 1000.0

# arch branch origins taken from the viewer's brachiocephalic trunk, left common carotid and left subclavian paths (mm)
BRANCH_PTS = {"AO_BRACHIO": [12, 1386, 30], "AO_LCCA": [22, 1390, 22], "AO_LSA": [34, 1384, 2]}


def centripetal_catmull_rom(p, per_seg=200, alpha=0.5):
    """Dense polyline through p (Barry-Goldman), end points duplicated by reflection."""
    pts = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    out = []
    for i in range(1, len(pts) - 2):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[i + 1], pts[i + 2]
        t0 = 0.0
        t1 = t0 + np.linalg.norm(p1 - p0) ** alpha
        t2 = t1 + np.linalg.norm(p2 - p1) ** alpha
        t3 = t2 + np.linalg.norm(p3 - p2) ** alpha
        for t in np.linspace(t1, t2, per_seg, endpoint=False):
            a1 = (t1 - t) / (t1 - t0) * p0 + (t - t0) / (t1 - t0) * p1
            a2 = (t2 - t) / (t2 - t1) * p1 + (t - t1) / (t2 - t1) * p2
            a3 = (t3 - t) / (t3 - t2) * p2 + (t - t2) / (t3 - t2) * p3
            b1 = (t2 - t) / (t2 - t0) * a1 + (t - t0) / (t2 - t0) * a2
            b2 = (t3 - t) / (t3 - t1) * a2 + (t - t1) / (t3 - t1) * a3
            out.append((t2 - t) / (t2 - t1) * b1 + (t - t1) / (t2 - t1) * b2)
    out.append(p[-1])
    return np.array(out)


dense = centripetal_catmull_rom(AP)
seg = np.linalg.norm(np.diff(dense, axis=0), axis=1)
arc = np.concatenate([[0.0], np.cumsum(seg)])           # arc length (mm) of every dense point


def at(s):
    """Point on the centerline at arc length s (mm)."""
    return np.array([np.interp(s, arc, dense[:, k]) for k in range(3)])


def s_nearest(xyz):
    return float(arc[np.argmin(np.linalg.norm(dense - np.array(xyz, float), axis=1))])


def s_at_y(y):
    """Arc length where the descending centerline crosses height y (last crossing, going downward)."""
    i = np.where((dense[:-1, 1] >= y) & (dense[1:, 1] < y))[0][-1]
    f = (dense[i, 1] - y) / (dense[i, 1] - dense[i + 1, 1])
    return float(arc[i] + f * seg[i])


# Literature anchors (Xu et al. 2023, J Biorheol 37(2):162-169, doi 10.17106/jbr.37.162, Fig. 1, model built from published aortic dimensions):
# annulus D 22.0 mm, ascending aorta D 25.4 mm, distal arch D 21.3 mm, coronary orifices 15 mm above the annulus,
# left coronary D 4.5 mm, right coronary D 4.0 mm, annulus to brachiocephalic centerline 49.6 mm, arch centerline 102.3 mm.
CORONARY = [("AO_RCA_OSTIUM", "Right Coronary Ostium", 15.0, 2.0), ("AO_LCA_OSTIUM", "Left Coronary Ostium", 15.0, 2.25)]
# landmarks: id, label, type, region, arc position (mm), lumen radius (mm)
# Radii from AO_BRACHIO to AO_HIATUS = half the diameters of 70 healthy adults on non-contrast helical CT, Hager 2002 (PMID 12063451, doi 10.1067/mtc.2002.122310):
# proximal to innominate 29.4, proximal arch 27.7, distal arch 26.1, isthmus 24.7, diaphragm 24.3 mm. Celiac, renal and bifurcation radii = half of 15.8, 14.0 and 12.9 mm,
# ultrasound of 400 healthy adults, Ezenwugo 2020 (PMID 32134028, doi 10.4103/njcp.njcp_33_19); SMA and IMA are interpolated.
# The CT (hiatus 12.15) to ultrasound (celiac 7.9) step is a method difference between two cohorts, not an anatomical narrowing.
s_stj = 25.0                                              # sinotubular junction, 25 mm above the valve plane
s_br, s_lc, s_ls = (s_nearest(BRANCH_PTS[k]) for k in ("AO_BRACHIO", "AO_LCCA", "AO_LSA"))
s_isth = s_ls + 20.0                                      # isthmus, just beyond the ligamentum arteriosum
L = [
    ("AO_VALVE", "Aortic Valve Annulus", "junction", "thorax", 0.0, 11.0),
    ("AO_STJ", "Sinotubular Junction", "junction", "thorax", s_stj, 12.7),
    ("AO_BRACHIO", "Brachiocephalic Trunk Origin", "bifurcation", "thorax", s_br, 14.7),
    ("AO_LCCA", "Left Common Carotid Origin", "bifurcation", "thorax", s_lc, 13.85),
    ("AO_LSA", "Left Subclavian Origin", "bifurcation", "thorax", s_ls, 13.05),
    ("AO_ISTHMUS", "Aortic Isthmus", "junction", "thorax", s_isth, 12.35),
    ("AO_HIATUS", "Aortic Hiatus (T12)", "junction", "abdomen", s_at_y(1135), 12.15),
    ("AO_CELIAC", "Celiac Trunk Origin", "bifurcation", "abdomen", s_at_y(1120), 7.9),
    ("AO_SMA", "Superior Mesenteric Origin", "bifurcation", "abdomen", s_at_y(1085), 7.45),
    ("AO_RENAL", "Renal Arteries Origin", "bifurcation", "abdomen", s_at_y(1058), 7.0),
    ("AO_IMA", "Inferior Mesenteric Origin", "bifurcation", "abdomen", s_at_y(945), 6.7),
    ("AO_BIF", "Aortic Bifurcation (L4)", "bifurcation", "abdomen", float(arc[-1]), 6.45),
]
assert all(L[i][4] < L[i + 1][4] for i in range(len(L) - 1)), "landmarks out of order"

# (edge name, from id, to id, extra radius knots as (mm from edge start, radius mm))
EDGES = [
    ("Aortic Root (Sinuses of Valsalva)", "AO_VALVE", "AO_STJ", [(10.0, 14.9)]),   # sinus bulge radius 14.9 mm = half of 29.8 mm, healthy CT n=70, Hager 2002 (PMID 12063451)
    ("Ascending Aorta", "AO_STJ", "AO_BRACHIO", [((s_br - s_stj) / 2, 15.45)]),   # ascending diameter 30.9 mm, Hager 2002
    ("Aortic Arch, Proximal", "AO_BRACHIO", "AO_LCCA", []),
    ("Aortic Arch, Middle", "AO_LCCA", "AO_LSA", []),
    ("Aortic Arch, Distal", "AO_LSA", "AO_ISTHMUS", []),
    ("Descending Thoracic Aorta", "AO_ISTHMUS", "AO_HIATUS", []),
    ("Abdominal Aorta, Celiac Segment", "AO_HIATUS", "AO_CELIAC", []),
    ("Abdominal Aorta, Celiac to SMA", "AO_CELIAC", "AO_SMA", []),
    ("Abdominal Aorta, SMA to Renal", "AO_SMA", "AO_RENAL", []),
    ("Abdominal Aorta, Infrarenal", "AO_RENAL", "AO_IMA", []),
    ("Abdominal Aorta, Distal", "AO_IMA", "AO_BIF", []),
]
byid = {n[0]: n for n in L}
SAMPLES = 12


def r2(v):
    return round(float(v), 2)


nodes = [{"id": n[0], "label": n[1], "type": n[2], "region": n[3], "pos": [r2(c) for c in at(n[4])]} for n in L]
for cid, clabel, cs, cr in CORONARY:
    nodes.append({"id": cid, "label": clabel, "type": "bifurcation", "region": "thorax",
                  "pos": [r2(c) for c in at(cs)], "branch_radius_mm": cr})
edges = []
for k, (name, a, b, knots) in enumerate(EDGES, start=1):
    sa, sb = byid[a][4], byid[b][4]
    ra, rb = byid[a][5], byid[b][5]
    kx = [0.0] + [kn[0] for kn in knots] + [sb - sa]
    ky = [ra] + [kn[1] for kn in knots] + [rb]
    n = SAMPLES if sb - sa > 15 else 6
    ss = np.linspace(sa, sb, n)
    cl = [[*(r2(c) for c in at(s)), r2(np.interp(s - sa, kx, ky))] for s in ss]
    length = sum(np.linalg.norm(np.array(cl[i][:3]) - np.array(cl[i - 1][:3])) for i in range(1, len(cl)))
    edges.append({"id": f"AOE{k:02d}", "source": a, "target": b, "vessel_name": name, "circuit": "systemic",
                  "vessel_type": "artery", "depth_layer": "deep_visceral", "length_mm": r2(length),
                  "radius_mm": r2(np.mean([p[3] for p in cl])), "oxygenated": True, "centerline": cl})

# ---- arch branches: paths follow the viewer's brachiocephalic trunk, common carotid and subclavian tubes (anatomy-part1.js), mm ----
# (id, name, source node, target node id, target label, target type, control points after the source (mm), radius at start, radius at end)
# Origin radii of the brachiocephalic trunk (6.1), left common carotid (3.75) and left subclavian (4.0) = half of 12.2, 7.5 and 8.0 mm, CT angiography of 33 patients, Chassin-Trubert 2020 (PMID 32495679, doi 10.1177/1526602820931787); a patient series. Other radii are estimates. The first point of each path is the source node itself.
ARCH = [
    ("Brachiocephalic Trunk", "AO_BRACHIO", "BCT_BIF", "Brachiocephalic Bifurcation", "bifurcation",
     [[2, 1405, 26], [-8, 1420, 22]], 6.1, 6.0),
    ("Right Common Carotid Artery", "BCT_BIF", "CCA_BIF_R", "Right Carotid Bifurcation", "bifurcation",
     [[-16, 1460, 20], [-22, 1500, 22], [-26, 1527, 26]], 3.05, 2.95),
    ("Right Subclavian Artery", "BCT_BIF", "SCA_END_R", "Right Subclavian Artery, Lateral Border of First Rib", "junction",
     [[-40, 1430, 12], [-90, 1425, 12], [-150, 1402, 0]], 5.0, 4.0),
    ("Left Common Carotid Artery", "AO_LCCA", "CCA_BIF_L", "Left Carotid Bifurcation", "bifurcation",
     [[24, 1430, 22], [26, 1480, 24], [26, 1527, 26]], 3.75, 2.95),
    ("Left Subclavian Artery", "AO_LSA", "SCA_END_L", "Left Subclavian Artery, Lateral Border of First Rib", "junction",
     [[50, 1410, 0], [100, 1426, 10], [150, 1402, 0]], 4.0, 4.0),
]
ABD = [
    # ostial radii (start of celiac, SMA, renals) = half the median ostial diameters of 50 non-dilated aortas, Mazzaccaro 2015 (10.1016/j.ejvs.2014.10.005) Table 2: CT 7.2, SMA 7.3, RRA 5.4, LRA 5.4 mm
    # renal end radii = half the divisional artery diameters (right 4.4, left 4.8 mm), Thatipelli 2007 (10.1016/j.jvir.2007.04.030) Table 2
    # celiac trunk (Adachi Type I: common hepatic, splenic and left gastric arteries arise together), paths from the viewer
    ("Celiac Trunk", "AO_CELIAC", "CELIAC_BIF", "Celiac Trifurcation", "bifurcation",
     [[26, 1113, -20], [30, 1108, -8]], 3.6, 3.2),
    ("Common Hepatic Artery", "CELIAC_BIF", "HEPATIC_BIF", "Gastroduodenal and Proper Hepatic Bifurcation", "bifurcation",
     [[12, 1104, 0], [-14, 1102, 6], [-30, 1104, 10]], 2.5, 2.2),
    ("Splenic Artery", "CELIAC_BIF", "SPLENIC_HILUM", "Splenic Hilum", "junction",
     [[55, 1110, -10], [90, 1118, -20], [125, 1124, -40]], 2.5, 2.0),
    ("Left Gastric Artery", "CELIAC_BIF", "LGA_END", "Left Gastric Artery, Lesser Curvature", "junction",
     [[32, 1122, -5], [34, 1138, -2]], 1.6, 1.2),
    ("Superior Mesenteric Artery", "AO_SMA", "SMA_END", "Superior Mesenteric Artery, Ileocolic End", "junction",
     [[8, 1030, -18], [5, 990, 0], [4, 965, 24], [2, 940, 32]], 3.65, 2.5),
    # renal arteries end at the hilum of the viewer's kidney model (anatomy-part2.js)
    ("Right Renal Artery", "AO_RENAL", "RENAL_HILUM_R", "Right Renal Hilum", "junction",
     [[-8, 1058, -45], [-30, 1054, -47], [-53.6, 1051.5, -50.7]], 2.7, 2.2),
    ("Left Renal Artery", "AO_RENAL", "RENAL_HILUM_L", "Left Renal Hilum", "junction",
     [[34, 1061, -36], [53.6, 1065.5, -50.7]], 2.7, 2.4),
    ("Inferior Mesenteric Artery", "AO_IMA", "IMA_END", "Inferior Mesenteric Artery, Sigmoid End", "junction",
     [[20, 930, -12], [30, 915, -10]], 1.8, 1.5),
]
pos_of = {n["id"]: n["pos"] for n in nodes}


def add_branches(specs, prefix, region):
    for k, (name, src, tgt, tlabel, ttype, ctrl, r0, r1) in enumerate(specs, start=1):
        path = np.array([pos_of[src]] + ctrl, float)
        d = centripetal_catmull_rom(path)
        a = np.concatenate([[0.0], np.cumsum(np.linalg.norm(np.diff(d, axis=0), axis=1))])
        ss = np.linspace(0.0, a[-1], 10)
        pts = [[*(r2(np.interp(t, a, d[:, c])) for c in range(3)), r2(r0 + (r1 - r0) * t / a[-1])] for t in ss]
        if tgt not in pos_of:
            pos_of[tgt] = pts[-1][:3]
            nodes.append({"id": tgt, "label": tlabel, "type": ttype, "region": region, "pos": pts[-1][:3]})
        pts[-1][:3] = pos_of[tgt]
        length = sum(np.linalg.norm(np.array(pts[i][:3]) - np.array(pts[i - 1][:3])) for i in range(1, len(pts)))
        edges.append({"id": f"{prefix}{k:02d}", "source": src, "target": tgt, "vessel_name": name,
                      "circuit": "systemic", "vessel_type": "artery", "depth_layer": "deep_visceral",
                      "length_mm": r2(length), "radius_mm": r2((r0 + r1) / 2), "oxygenated": True, "centerline": pts})


add_branches(ARCH, "ABE", "thorax")
add_branches(ABD, "ABD", "abdomen")


def split_edge(eid, target, mid_id, mid_label, region):
    """Split edge eid at the point nearest to target (mm); the node is placed on the edge's own smooth curve."""
    k = next(i for i, e in enumerate(edges) if e["id"] == eid)
    e = edges[k]
    cl = np.array(e["centerline"], float)
    d = centripetal_catmull_rom(cl[:, :3])
    a = np.concatenate([[0.0], np.cumsum(np.linalg.norm(np.diff(d, axis=0), axis=1))])
    a0 = np.concatenate([[0.0], np.cumsum(np.linalg.norm(np.diff(cl[:, :3], axis=0), axis=1))])
    i = int(np.argmin(np.linalg.norm(d - np.array(target, float), axis=1)))
    mid = [r2(c) for c in d[i]]
    pos_of[mid_id] = mid
    nodes.append({"id": mid_id, "label": mid_label, "type": "bifurcation", "region": region, "pos": mid})

    def piece(s0, s1, src, tgt, suffix):
        ss = np.linspace(s0, s1, 7)
        pts = [[*(r2(np.interp(t, a, d[:, c])) for c in range(3)), r2(np.interp(t * a0[-1] / a[-1], a0, cl[:, 3]))] for t in ss]
        pts[0][:3], pts[-1][:3] = pos_of[src], pos_of[tgt]
        ln = sum(np.linalg.norm(np.array(pts[j][:3]) - np.array(pts[j - 1][:3])) for j in range(1, len(pts)))
        return {**e, "id": e["id"] + suffix, "source": src, "target": tgt, "length_mm": r2(ln),
                "radius_mm": r2(np.mean([q[3] for q in pts])), "centerline": pts}

    edges[k:k + 1] = [piece(0.0, a[i], e["source"], mid_id, "A"), piece(a[i], a[-1], mid_id, e["target"], "B")]


# vertebral origins sit on the subclavians: split the subclavian edges there (viewer origin (+-50, 1420, 5))
split_edge("ABE03", [-50, 1420, 5], "VA_ORIGIN_R", "Right Vertebral Artery Origin", "thorax")
split_edge("ABE05", [50, 1420, 5], "VA_ORIGIN_L", "Left Vertebral Artery Origin", "thorax")

# ---- head and neck: paths from anatomy-part1.js and anatomy-part2.js (left side in mm, right side mirrored in x) ----
# per side: (name, source, target, target label, target type, control points after the source, radius at start, radius at end); radii are estimates
# sourced radii here: common carotid 3.05 mm (lumen D 5.8 to 6.1 mm, PMID 17203830 and 34184750), internal carotid start 3.0 and external carotid start 2.45
# (lumen D 6.0 and 4.9 mm, Nigerian adults, 10.5603/FM.a2021.0062), superficial temporal 0.85 and maxillary 1.3 (outer D 1.7 and 2.6 mm, 10.1097/SCS.0000000000001521),
# basilar 1.5 (outer D 3.05 mm, 10.4103/ajns.AJNS_321_16), facial artery trunk 1.53 (D 3.05 mm, cadavers n=74 sides, PMID 41366554). Every other head and neck radius is an estimate.
HN_SIDE = [
    ("Internal Carotid Artery", "CCA_BIF", "ICA_END", "Internal Carotid Terminus", "bifurcation",
     [[26, 1550, 18], [26, 1568, 10], [22, 1585, 22], [16, 1605, 32], [12, 1615, 30]], 3.0, 2.0),
    ("External Carotid Artery, Proximal", "CCA_BIF", "ECA_BR", "External Carotid, Lingual Facial Occipital Origin", "bifurcation",
     [[30, 1538, 25]], 2.45, 2.2),
    ("External Carotid Artery, Distal", "ECA_BR", "ECA_END", "External Carotid Terminus", "bifurcation",
     [[34, 1550, 24], [48, 1575, 2], [58, 1600, -8]], 2.2, 1.6),
    ("Superior Thyroid Artery", "CCA_BIF", "STH_END", "Superior Thyroid Artery, Thyroid Apex", "junction",
     [[25, 1516, 24], [21, 1500, 16], [17, 1489, 11]], 0.9, 0.7),
    ("Lingual Artery", "ECA_BR", "LING_END", "Lingual Artery, Tongue", "junction",
     [[22, 1534, 30], [14, 1540, 40], [8, 1550, 55]], 1.1, 0.8),
    ("Facial Artery", "ECA_BR", "FAC_END", "Facial Artery, Angular End", "junction",
     [[40, 1534, 34], [50, 1537, 44], [54, 1548, 50], [42, 1560, 68], [26, 1568, 80], [20, 1595, 85], [14, 1625, 86]], 1.53, 0.6),
    ("Occipital Artery", "ECA_BR", "OCC_END", "Occipital Artery, Scalp", "junction",
     [[40, 1560, -10], [50, 1580, -45], [40, 1610, -80]], 1.0, 0.7),
    ("Superficial Temporal Artery", "ECA_END", "STA_END", "Superficial Temporal Artery, Frontal End", "junction",
     [[72, 1615, -6], [79, 1640, -4], [80, 1670, 0], [76, 1690, 30]], 0.85, 0.8),
    ("Maxillary Artery", "ECA_END", "MAX_END", "Maxillary Artery, Pterygopalatine End", "junction",
     [[50, 1602, 4], [42, 1606, 18], [34, 1610, 30]], 1.3, 1.1),
    ("Vertebral Artery", "VA_ORIGIN", "VB_JUNC", "Vertebrobasilar Junction", "bifurcation",
     [[30, 1430, -20], [22, 1500, -40], [20, 1545, -45], [12, 1565, -40], [6, 1585, -12], [0, 1592, -4]], 1.9, 1.7),
    ("Middle Cerebral Artery", "ICA_END", "MCA_END", "Middle Cerebral Artery, Lateral Fissure", "junction",
     [[26, 1620, 34], [42, 1628, 30]], 1.4, 1.2),
    ("Anterior Cerebral Artery, A1", "ICA_END", "ACOM_JUNC", "Anterior Communicating Junction", "bifurcation",
     [[6, 1622, 40]], 1.2, 1.1),
    ("Anterior Cerebral Artery, A2", "ACOM_JUNC", "ACA_END", "Anterior Cerebral Artery, Callosal End", "junction",
     [[4, 1640, 50], [4, 1665, 45]], 1.1, 0.9),
    ("Posterior Communicating Artery", "ICA_END", "PCOM_JUNC", "Posterior Communicating Junction", "bifurcation",
     [[12, 1622, 26], [12, 1622, 16], [8, 1621, 6]], 0.8, 0.8),
    ("Posterior Cerebral Artery, P1", "BASILAR_TIP", "PCOM_JUNC", "Posterior Communicating Junction", "bifurcation",
     [[4, 1620, 8]], 1.1, 1.0),
    ("Posterior Cerebral Artery, P2", "PCOM_JUNC", "PCA_END", "Posterior Cerebral Artery, Occipital End", "junction",
     [[16, 1624, -4], [22, 1630, -16]], 1.0, 0.8),
]
CENTRAL = {"VB_JUNC", "BASILAR_TIP"}
for sd, sg, pre in (("L", 1, "HNL"), ("R", -1, "HNR")):
    side = []
    for nm, sa, ta, tl, tt, ct, r0, r1 in HN_SIDE:
        side_nm = f"{nm} ({'left' if sd == 'L' else 'right'})"
        sid = lambda n: n if n in CENTRAL else f"{n}_{sd}"
        if sa == "BASILAR_TIP":
            continue
        side.append((side_nm, sid(sa), sid(ta), f"{tl} ({'left' if sd == 'L' else 'right'})" if ta not in CENTRAL else tl, tt,
                     [[c[0] * sg, c[1], c[2]] for c in ct], r0, r1))
    add_branches(side, pre, "head_neck")
    if sd == "L":
        # basilar artery once, between the two vertebrals and the posterior cerebral arteries
        add_branches([("Basilar Artery", "VB_JUNC", "BASILAR_TIP", "Basilar Tip", "bifurcation", [[0, 1605, 4], [0, 1618, 10]], 1.5, 1.5)], "HNC", "head_neck")
        # anterior communicating artery: right A1 junction to left A1 junction (direction arbitrary, flow runs either way)
# the P1 segments depend on BASILAR_TIP, so they are added after it exists
for sd, sg in (("L", 1), ("R", -1)):
    nm, sa, ta, tl, tt, ct, r0, r1 = HN_SIDE[14]
    add_branches([(f"{nm} ({'left' if sd == 'L' else 'right'})", "BASILAR_TIP", f"PCOM_JUNC_{sd}", f"{tl} ({'left' if sd == 'L' else 'right'})", tt,
                   [[c[0] * sg, c[1], c[2]] for c in ct], r0, r1)], "HNP" + sd, "head_neck")
add_branches([("Anterior Communicating Artery", "ACOM_JUNC_R", "ACOM_JUNC_L", "Anterior Communicating Junction", "junction", [[0, 1622, 40]], 0.7, 0.7)], "HNA", "head_neck")

# ---- upper-limb arteries beyond the subclavians: left-arm paths from anatomy-part1.js (viewer metres x1000), right arm mirrored in x ----
# (name, source, target, target label, target type, control points after the source, radius at start, radius at end); radii are estimates unless named here
# Findings 2026 (research/research_findings.md): radial lumen D 2.2 mm, healthy anaesthetised adults n=195 (PMID 26013978) and ulnar D 2.2 mm, healthy men (PMID 9842685) give the wrist radius 1.1;
# axillary mean D 6.79 mm, CT of 48 patients (PMID 40094171) gives 3.4; brachial mean D 3.8 mm, 94 dialysis patients (PMID 32389064) gives 1.9; superficial palmar arch D 1.86 mm, cadavers n=40 (PMID 38167619) gives 0.93.
ARM = [
    # wrist radii = half the mean internal diameters of 24 cadaver casts, Riekkinen 2003 (10.1016/S0003-4975(02)04557-5) Table 2: radial 3.2 right, 3.0 left (3.1 used); ulnar 2.5 and 2.4 (2.45 used)
    ("Axillary Artery", "SCA_END", "AXA_END", "Axillary Artery, Teres Major Border", "junction",
     [[146, 1386, 12], [172, 1368, 22], [190, 1340, 16], [204, 1310, 20]], 3.6, 3.2),
    ("Brachial Artery", "AXA_END", "BRACH_BIF", "Brachial Bifurcation, Cubital Fossa", "bifurcation",
     [[210, 1260, 22], [214, 1200, 25], [224, 1140, 25], [232, 1090, 26], [237, 1058, 27]], 2.0, 1.8),
    ("Ulnar Artery, Proximal", "BRACH_BIF", "ULN_CIA", "Common Interosseous Origin", "bifurcation",
     [[234, 1035, 22]], 1.7, 1.6),
    ("Ulnar Artery, Distal", "ULN_CIA", "ULN_END", "Ulnar Artery, Wrist", "bifurcation",
     [[234, 1000, 18], [240, 950, 18], [248, 900, 20], [256, 866, 26], [262, 848, 40], [264, 832, 36]], 1.6, 1.1),
    ("Radial Artery", "BRACH_BIF", "RAD_END", "Radial Artery, Deep Palmar Arch Origin", "bifurcation",
     [[244, 1020, 26], [250, 980, 24], [257, 930, 25], [274, 890, 28], [279, 862, 31], [285, 850, 30], [294, 840, 22],
      [296, 828, 10], [290, 814, 2], [290, 804, 6], [290, 798, 14]], 1.6, 1.1),
    ("Common Interosseous Artery", "ULN_CIA", "CIA_BIF", "Common Interosseous Bifurcation", "bifurcation",
     [[238, 1025, 16], [242, 1020, 12]], 1.0, 0.9),
    ("Anterior Interosseous Artery", "CIA_BIF", "AIA_END", "Anterior Interosseous Artery, Pronator Quadratus", "junction",
     [[237, 995, 10], [239.4, 950, 10.4], [247.5, 880, 13.7], [252, 866, 12]], 0.9, 0.7),
    ("Posterior Interosseous Artery", "CIA_BIF", "PIA_END", "Posterior Interosseous Artery, Wrist", "junction",
     [[246, 1012, 0], [252, 1000, -9], [257.6, 950, -5.4], [268.4, 880, 0.5], [270, 845, 0], [270, 832, 1]], 0.8, 0.6),
    ("Superficial Palmar Arch", "ULN_END", "SPA_END", "Superficial Palmar Arch, Radial End", "junction",
     [[263, 815, 36], [266, 800, 35], [274, 793, 34], [283, 797, 34], [290, 808, 32]], 0.93, 0.93),
    ("Deep Palmar Arch", "RAD_END", "DPA_END", "Deep Palmar Arch, Ulnar End", "junction",
     [[285, 796, 25], [274, 797, 27], [264, 799, 26], [256, 802, 24]], 1.1, 1.0),
]
for sd, sg, pre in (("L", 1, "ARL"), ("R", -1, "ARR")):
    side = [(f"{nm} ({'left' if sd == 'L' else 'right'})",
             sa if sa == "SCA_END" else f"{sa}_{sd}", f"{ta}_{sd}", f"{tl} ({'left' if sd == 'L' else 'right'})", tt,
             [[c[0] * sg, c[1], c[2]] for c in ct], r0, r1) for nm, sa, ta, tl, tt, ct, r0, r1 in ARM]
    side = [(a, f"SCA_END_{sd}" if b == "SCA_END" else b, *rest) for a, b, *rest in side]
    add_branches(side, pre, "upper_limb")

# ---- pelvis and leg arteries: left-leg paths from anatomy-part1.js (femoral artery spline) and anatomy-extras.js (iliac, popliteal, leg arteries), right leg mirrored in x ----
# The viewer draws one femoral spline from the aortic end to the knee and labels its first part common iliac (to y 880 mm) and external iliac (below).
# Radii = half the median inner diameters (mean of left and right) of 636 men on contrast-enhanced MRA, Reference values study, PLoS One 2018 (10.1371/journal.pone.0197559) Table 2:
# common iliac 9.7 mm, internal iliac 5.1, external iliac 8.1, proximal femoral 8.1, distal femoral 5.9, popliteal 5.2, anterior tibial 3.5, posterior tibial 3.1, fibular 3.0 mm.
# Ultrasound check, 228 healthy adults, 10.1016/j.advms.2019.10.001: common femoral 8.1 mm (agrees), dorsalis pedis 2.0 mm, posterior tibial 2.1 mm, popliteal 6.1 mm (larger than MRA 5.2 mm, so the MRA value is used throughout for one method).
# Profunda femoris mean D 5.62 mm (radius 2.81, used as 2.9 to 2.7 along the vessel), multidetector CT angiography n=400, Turan 2023 (PMID 35727119, doi 10.1080/00015458.2022.2092962); this replaces the estimate.
# Profunda origin 4.7 to 5.2 cm below the mid-inguinal point, cadavers n=41, 10.47717/turkjsurg.2025.6571. Every radius not named above (taper ends, profunda, epigastric, tibioperoneal trunk) is an estimate.
FEM = [[0, 900, -20], [40, 870, 0], [85, 800, 22], [86, 700, 24], [80, 620, 6], [84, 580, -10]]
LEG_TAIL = [  # (name, source, target, target label, target type, control points after the source, r0, r1)
    ("Popliteal Artery", "ADDUCTOR_HIATUS", "POP_BIF", "Popliteal Bifurcation, Anterior Tibial Origin", "bifurcation",
     [[90, 540, -24], [95, 500, -34], [98, 460, -40], [100, 420, -32], [100, 390, -24]], 2.6, 2.4),
    ("Tibioperoneal Trunk", "POP_BIF", "TPT_END", "Tibioperoneal Trunk End", "bifurcation",
     [[99.5, 380, -25], [99, 370, -26]], 1.9, 1.7),
    ("Anterior Tibial Artery", "POP_BIF", "ATA_END", "Anterior Tibial Artery, Dorsalis Pedis Origin", "bifurcation",
     [[112, 386, -14], [115.2, 380, -4], [117, 340, 6], [116, 260, 12], [112, 180, 16], [108, 100, 20]], 1.75, 1.25),
    ("Posterior Tibial Artery", "TPT_END", "PTA_END", "Posterior Tibial Artery, Ankle", "junction",
     [[98, 340, -26], [94, 280, -28], [90, 200, -30], [88, 130, -28], [87, 85, -22], [88, 62, -24]], 1.55, 1.05),
    ("Fibular Artery", "TPT_END", "FIB_END", "Fibular Artery, Ankle", "junction",
     [[108, 340, -26], [116, 280, -24], [120, 200, -24], [121, 120, -24], [120, 90, -24]], 1.5, 1.1),
    ("Dorsalis Pedis Artery", "ATA_END", "DPA_FOOT_END", "Dorsalis Pedis Artery, First Metatarsal Space", "junction",
     [[104, 75, 32], [100, 58, 42], [97, 50, 58], [95, 46, 75]], 1.0, 0.9),
]


def spline_chain(ctrl, cuts, ids, labels, types, radii, prefix, sd, region):
    """Cut one smooth spline into consecutive edges. cuts are arc positions (mm) of the interior nodes, ids has one more entry than cuts at both ends."""
    d = centripetal_catmull_rom(np.array(ctrl, float))
    a = np.concatenate([[0.0], np.cumsum(np.linalg.norm(np.diff(d, axis=0), axis=1))])
    marks = [0.0] + list(cuts) + [a[-1]]
    for k, nid in enumerate(ids):
        if nid not in pos_of:
            pos_of[nid] = [r2(np.interp(marks[k], a, d[:, c])) for c in range(3)]
            nodes.append({"id": nid, "label": labels[nid], "type": types[nid], "region": region, "pos": pos_of[nid]})
    for k, (name, r0, r1) in enumerate(radii, start=1):
        ss = np.linspace(marks[k - 1], marks[k], 8)
        pts = [[*(r2(np.interp(t, a, d[:, c])) for c in range(3)), r2(r0 + (r1 - r0) * (t - ss[0]) / (ss[-1] - ss[0]))] for t in ss]
        pts[0][:3], pts[-1][:3] = pos_of[ids[k - 1]], pos_of[ids[k]]
        ln = sum(np.linalg.norm(np.array(pts[j][:3]) - np.array(pts[j - 1][:3])) for j in range(1, len(pts)))
        edges.append({"id": f"{prefix}{k:02d}", "source": ids[k - 1], "target": ids[k], "vessel_name": f"{name} ({sd})",
                      "circuit": "systemic", "vessel_type": "artery", "depth_layer": "deep_visceral",
                      "length_mm": r2(ln), "radius_mm": r2((r0 + r1) / 2), "oxygenated": True, "centerline": pts})


for sdn, sg, pre in (("left", 1, "L"), ("right", -1, "R")):
    sx = "L" if sg == 1 else "R"
    ctrl = [[c[0] * sg, c[1], c[2]] for c in FEM]
    dd = centripetal_catmull_rom(np.array(ctrl, float))
    aa = np.concatenate([[0.0], np.cumsum(np.linalg.norm(np.diff(dd, axis=0), axis=1))])
    s_y = lambda y: float(aa[int(np.argmax(dd[:, 1] <= y))])
    s_ing = s_y(850)
    ids = ["AO_BIF", f"ILIAC_BIF_{sx}", f"INGUINAL_{sx}", f"PFA_ORIGIN_{sx}", f"ADDUCTOR_HIATUS_{sx}"]
    labels = {ids[1]: f"Common Iliac Bifurcation ({sdn})", ids[2]: f"Inguinal Ligament, Femoral Artery Entry ({sdn})",
              ids[3]: f"Profunda Femoris Origin ({sdn})", ids[4]: f"Adductor Hiatus, Popliteal Start ({sdn})"}
    types = {ids[1]: "bifurcation", ids[2]: "junction", ids[3]: "bifurcation", ids[4]: "junction"}
    spline_chain(ctrl, [s_y(880), s_ing, s_ing + 50.0], ids, labels, types,
                 [("Common Iliac Artery", 4.85, 4.85), ("External Iliac Artery", 4.05, 4.05),
                  ("Common Femoral Artery", 4.05, 4.05), ("Superficial Femoral Artery", 3.4, 2.95)], f"LG{pre}", sdn, "lower_limb")
    sfx = lambda x: f"{x}_{sx}"
    specs = [
        ("Internal Iliac Artery", ids[1], sfx("IIA_END"), f"Internal Iliac Artery, Pelvic End ({sdn})", "junction",
         [[12 * sg, -20, -20], [20 * sg, -45, -36], [24 * sg, -70, -50]], 2.55, 2.0),
        ("Inferior Epigastric Artery", ids[2], sfx("IEA_END"), f"Inferior Epigastric Artery, Rectus Sheath ({sdn})", "junction",
         [[50 * sg, 868, 74], [45 * sg, 920, 90], [40 * sg, 980, 96]], 1.5, 1.2),
        ("Profunda Femoris Artery", ids[3], sfx("PFA_END"), f"Profunda Femoris Artery, Perforator End ({sdn})", "junction",
         [[88 * sg, 770, 2], [86 * sg, 730, -12], [84 * sg, 690, -18], [82 * sg, 650, -18]], 2.9, 2.7),
    ]
    # the internal iliac points are offsets from the bifurcation in the viewer: make them absolute
    b = pos_of[ids[1]]
    specs[0] = (*specs[0][:5], [[b[0] + c[0], b[1] + c[1], b[2] + c[2]] for c in specs[0][5]], *specs[0][6:])
    add_branches(specs, f"LB{pre}", "lower_limb")
    tail = [(nm, ids[4] if sa == "ADDUCTOR_HIATUS" else sfx(sa), sfx(ta), f"{tl} ({sdn})", tt,
             [[c[0] * sg, c[1], c[2]] for c in ct], r0, r1) for nm, sa, ta, tl, tt, ct, r0, r1 in LEG_TAIL]
    tail = [(f"{nm} ({sdn})", *rest) for nm, *rest in tail]
    add_branches(tail, f"LT{pre}", "lower_limb")


# ---- shoulder and arm branches: left paths from anatomy-part1.js (viewer metres x1000), right side mirrored in x ----
# Sourced radii: subscapular origin D 3.86 mm, circumflex scapular origin 2.41, thoracodorsal origin 2.29 (MDCT angiography, 92 patients, 10.1002/micr.22499);
# posterior circumflex humeral D 3.38 mm (CT angiography, 54 shoulders, 10.1055/s-0044-1787774); radial recurrent D 1.84 mm at 20 mm from its origin (18 cadavers, 10.1055/s-0031-1301071).
# Thoracoacromial artery mean D 4.2 mm, 12 fixed cadavers (PMID 31018692), gives radius 2.1 (used as 2.2 to 2.0). # Every other radius here is an estimate (the viewer draws these vessels thicker than adult anatomy, so its radii are not used).
Wv = lambda x, y, z: [1000 * (0.055 + 0.93937 * x - 0.3429 * z), 1000 * (1.292 + y), 1000 * (-0.106 + 0.3429 * x + 0.93937 * z)]  # scapula-local (m) to world (mm), left


def split_nearest(vname, target, mid_id, mid_label, region):
    """Split whichever piece of the vessel called vname passes closest to target (mm)."""
    best = min((e for e in edges if e["vessel_name"] == vname),
               key=lambda e: min(np.linalg.norm(np.array(q[:3]) - np.array(target)) for q in e["centerline"]))
    split_edge(best["id"], target, mid_id, mid_label, region)


for sdn, sg, sx in (("left", 1, "L"), ("right", -1, "R")):
    N_ = lambda nid: f"{nid}_{sx}"
    M_ = lambda pts: [[c[0] * sg, c[1], c[2]] for c in pts]
    lab = lambda t: f"{t} ({sdn})"
    ax, br = f"Axillary Artery ({sdn})", f"Brachial Artery ({sdn})"
    for nid, tgt, nm in (("AX_STA", [148, 1394, 6], "Superior Thoracic Artery Origin"), ("AX_TAA", [146, 1386, 12], "Thoracoacromial Artery Origin"),
                         ("AX_LTA", [172, 1368, 22], "Lateral Thoracic Artery Origin"), ("AX_SSA", [190, 1340, 16], "Subscapular Artery Origin"),
                         ("AX_PCHA", [200, 1322, 16], "Posterior Circumflex Humeral Artery Origin")):
        split_nearest(ax, [tgt[0] * sg, tgt[1], tgt[2]], N_(nid), lab(nm), "upper_limb")
    for nid, tgt, nm in (("BR_PBA", [208, 1285, 22], "Profunda Brachii Origin"), ("BR_SUC", [212, 1250, 22], "Superior Ulnar Collateral Origin"),
                         ("BR_IUC", [230, 1100, 26], "Inferior Ulnar Collateral Origin")):
        split_nearest(br, [tgt[0] * sg, tgt[1], tgt[2]], N_(nid), lab(nm), "upper_limb")
    split_nearest(f"Radial Artery ({sdn})", [242 * sg, 1040, 26], N_("RAD_RR"), lab("Radial Recurrent Artery Origin"), "upper_limb")
    split_nearest(f"Posterior Interosseous Artery ({sdn})", [252 * sg, 1000, -9], N_("PIA_IRA"), lab("Interosseous Recurrent Artery Origin"), "upper_limb")
    wp = lambda *a: Wv(*a)
    AXB = [  # (name, source, target, target label, target type, control points after the source, r0, r1)
        ("Superior Thoracic Artery", "AX_STA", "SUPTHOR_END", "Superior Thoracic Artery, Chest Wall", "junction", [[140, 1392, 30], [130, 1380, 50]], 1.2, 1.0),
        ("Thoracoacromial Artery", "AX_TAA", "TAA_BIF", "Thoracoacromial Artery, Branching", "bifurcation", [[155, 1388, 20], [166, 1402, 30]], 2.2, 2.0),
        ("Acromial Branch", "TAA_BIF", "ACR_END", "Acromial Branch, Acromion", "junction", [[178, 1406, 28], [190, 1406, 20], [200, 1410, 8]], 1.2, 0.9),
        ("Deltoid Branch", "TAA_BIF", "DELT_END", "Deltoid Branch, Deltoid", "junction", [[174, 1392, 33], [186, 1372, 33], [200, 1345, 30]], 1.2, 0.9),
        ("Pectoral Branch", "TAA_BIF", "PECT_END", "Pectoral Branch, Pectoralis", "junction", [[155, 1395, 42], [140, 1380, 58], [125, 1360, 68]], 1.3, 0.9),
        ("Lateral Thoracic Artery", "AX_LTA", "LTA_END", "Lateral Thoracic Artery, Chest Wall", "junction", [[170, 1350, 22], [162, 1300, 30], [156, 1240, 36]], 1.4, 1.0),
        ("Subscapular Artery", "AX_SSA", "SSA_BIF", "Subscapular Artery, Branching", "bifurcation", [[186, 1325, 0], [178, 1310, -20], [165, 1300, -40]], 1.93, 1.6),
        ("Circumflex Scapular Artery", "SSA_BIF", "CSA_END", "Circumflex Scapular Artery, Infraspinous Fossa", "junction",
         [[157, 1305, -58], wp(0.092, 0.012, -0.006), wp(0.075, 0.004, -0.008), wp(0.055, -0.006, -0.008), wp(0.03, -0.016, -0.008)], 1.2, 0.9),
        ("Thoracodorsal Artery", "SSA_BIF", "TDA_END", "Thoracodorsal Artery, Latissimus Dorsi", "junction", [[168, 1270, -56], [164, 1230, -68], [158, 1180, -76]], 1.15, 0.9),
        ("Anterior Circumflex Humeral Artery", "AXA_END", "ACHA_END", "Anterior Circumflex Humeral Artery, Humeral Neck", "junction", [[212, 1322, 16], [219, 1330, 10], [222, 1336, 0]], 0.9, 0.7),
        ("Posterior Circumflex Humeral Artery", "AX_PCHA", "PCHA_END", "Posterior Circumflex Humeral Artery, Deltoid", "junction",
         [[191, 1320, 13], [189, 1318, -6], [198, 1326, -20], [214, 1335, -20], [226, 1342, -6]], 1.69, 1.3),
    ]
    add_branches([(f"{nm} ({sdn})", N_(a), N_(b), lab(tl), tt, M_(c), r0, r1) for nm, a, b, tl, tt, c, r0, r1 in AXB], f"AX{sx}", "upper_limb")
    # second pectoral branch and the circumflex scapular side branch leave their parents' own curves
    split_nearest(f"Pectoral Branch ({sdn})", [155 * sg, 1395, 42], N_("PECT_BIF"), lab("Pectoral Branch, Second Branch Origin"), "upper_limb")
    split_nearest(f"Circumflex Scapular Artery ({sdn})", M_([wp(0.075, 0.004, -0.008)])[0], N_("CSA_BIF"), lab("Circumflex Scapular Artery, Side Branch Origin"), "upper_limb")
    add_branches([(f"Pectoral Branch, Second ({sdn})", N_("PECT_BIF"), N_("PECT2_END"), lab("Pectoral Branch, Second Branch End"), "junction", M_([[148, 1370, 50], [140, 1340, 60]]), 1.0, 0.8),
                  (f"Circumflex Scapular Artery, Side Branch ({sdn})", N_("CSA_BIF"), N_("CSA2_END"), lab("Circumflex Scapular Side Branch, Scapula"), "junction",
                   M_([wp(0.06, -0.025, -0.008), wp(0.045, -0.045, -0.008)]), 0.8, 0.6)], f"AY{sx}", "upper_limb")
    # brachial branches and the elbow arterial anastomosis (shared end nodes where the viewer paths meet)
    BRB = [
        ("Profunda Brachii Artery", "BR_PBA", "PBA_BIF", "Profunda Brachii, Branching", "bifurcation", [[194, 1279, 14], [194, 1266, -4], [204, 1250, -16], [222, 1220, -22], [230, 1190, -26]], 2.0, 1.6),
        ("Middle Collateral Artery", "PBA_BIF", "ANAST_MID", "Elbow Anastomosis, Posterior Medial Point", "junction", [[234, 1160, -26], [238, 1120, -24], [242, 1095, -20]], 1.0, 0.7),
        ("Radial Collateral Artery", "PBA_BIF", "ANAST_LAT", "Elbow Anastomosis, Lateral Point", "junction", [[242, 1168, -8], [251, 1140, 0], [256, 1115, 10]], 1.1, 0.8),
        ("Superior Ulnar Collateral Artery", "BR_SUC", "ANAST_POST", "Elbow Anastomosis, Posterior Point", "junction", [[202, 1220, 10], [206, 1180, -2], [213, 1140, -6], [216, 1095, -12]], 1.2, 0.9),
        ("Inferior Ulnar Collateral Artery, Anterior", "BR_IUC", "ANAST_ANT", "Elbow Anastomosis, Anterior Point", "junction", [[222, 1100, 20], [214, 1095, 12]], 1.0, 0.9),
        ("Inferior Ulnar Collateral Artery, Posterior", "ANAST_ANT", "IUC_END", "Inferior Ulnar Collateral Artery, Medial Epicondyle", "junction", [[208, 1088, 4], [206, 1090, -6]], 0.9, 0.8),
    ]
    add_branches([(f"{nm} ({sdn})", N_(a), N_(b), lab(tl), tt, M_(c), r0, r1) for nm, a, b, tl, tt, c, r0, r1 in BRB], f"BR{sx}", "upper_limb")
    RCB = [
        ("Radial Recurrent Artery", "RAD_RR", "ANAST_LAT", "Elbow Anastomosis, Lateral Point", "junction", [[252, 1050, 26], [258, 1075, 20], [258, 1100, 14], [256, 1115, 10]], 0.92, 0.8),
        ("Ulnar Recurrent Artery, Anterior", "ULN_CIA", "ANAST_ANT", "Elbow Anastomosis, Anterior Point", "junction", [[226, 1045, 20], [216, 1070, 20], [214, 1095, 12]], 0.9, 0.8),
        ("Ulnar Recurrent Artery, Posterior", "ULN_CIA", "ANAST_POST", "Elbow Anastomosis, Posterior Point", "junction", [[224, 1048, 6], [214, 1068, -22], [216, 1095, -12]], 0.9, 0.8),
        ("Interosseous Recurrent Artery", "PIA_IRA", "ANAST_MID", "Elbow Anastomosis, Posterior Medial Point", "junction", [[252, 1030, -16], [250, 1060, -20], [246, 1085, -18]], 0.7, 0.6),
    ]
    add_branches([(f"{nm} ({sdn})", N_(a), N_(b), lab(tl), tt, M_(c), r0, r1) for nm, a, b, tl, tt, c, r0, r1 in RCB], f"RC{sx}", "upper_limb")


# ---- coronary arteries: viewer paths (anatomy-part1.js), joined to the ostium nodes on the aortic axis (15 mm above the annulus, Xu 2023) ----
# Sourced radii (half the lumen diameter): left main 4.5 mm, proximal LAD 3.7, distal LAD 1.9, circumflex 3.4 (right dominant), right coronary 3.9 (right dominant),
# angiograms of 83 normal studies, Circulation 1992 (10.1161/01.cir.86.1.232). Left main length 9.1 mm (angiography, 10.7759/cureus.45023) and 10.5 mm (CT, 10.4244/EIJV12I7A139).
# The viewer starts its coronary tubes at valve level, 15 mm below the ostia, so the left main here is longer than in adults. Taper ends are estimates.
COR = [
    ("Left Main Coronary Artery", "AO_LCA_OSTIUM", "LM_BIF", "Left Main Bifurcation", "bifurcation", [[12, 1288, 46], [16, 1292, 60]], 2.25, 2.25),
    ("Left Anterior Descending Artery", "LM_BIF", "LAD_END", "Left Anterior Descending Artery, Apical End", "junction",
     [[20, 1292, 70], [22, 1265, 88], [30, 1230, 92], [42, 1195, 86], [56, 1168, 72]], 1.85, 0.95),
    ("Left Circumflex Artery", "LM_BIF", "LCX_END", "Left Circumflex Artery, Posterolateral End", "junction",
     [[45, 1290, 45], [62, 1270, 30], [68, 1240, 12], [64, 1200, -2]], 1.7, 1.0),
    ("Right Coronary Artery", "AO_RCA_OSTIUM", "RCA_END", "Right Coronary Artery, Posterior Interventricular End", "junction",
     [[2, 1290, 55], [-12, 1285, 70], [-30, 1262, 68], [-42, 1235, 60], [-35, 1200, 45], [-12, 1170, 30]], 1.95, 1.2),
]
add_branches(COR, "COR", "thorax")

# ---- thyrocervical trunk and branches: left paths from anatomy-part1.js, right side mirrored ----
# Sourced: transverse cervical artery D 2.65 mm (72 cadaver necks, 10.1097/PRS.0000000000003085) and 2.5 mm (22 necks, 10.1177/01945998211000432), length 4 to 7 cm.
# Suprascapular radius 1.4 to 1.0 brackets the cadaver values D 2.2 mm (PMID 12973471, n=18) and D 2.48 mm at the notch, unchanged. Trunk, inferior thyroid and dorsal scapular radii are estimates (the viewer radii are thicker than adult anatomy).
for sdn, sg, sx in (("left", 1, "L"), ("right", -1, "R")):
    N_ = lambda nid: f"{nid}_{sx}"
    M_ = lambda pts: [[c[0] * sg, c[1], c[2]] for c in pts]
    lab = lambda t: f"{t} ({sdn})"
    split_nearest(f"{'Left' if sg == 1 else 'Right'} Subclavian Artery", [64 * sg, 1418, 3], N_("TC_ORIGIN"), lab("Thyrocervical Trunk Origin"), "head_neck")
    TCB = [
        ("Thyrocervical Trunk", "TC_ORIGIN", "TCT_BIF", "Thyrocervical Trunk, Branching", "bifurcation", [[65, 1438, 5], [66, 1452, 4]], 1.9, 1.7),
        ("Inferior Thyroid Artery", "TCT_BIF", "ITA_END", "Inferior Thyroid Artery, Thyroid Gland", "junction", [[50, 1460, 2], [35, 1470, 6], [24, 1476, 12]], 1.0, 0.8),
        ("Suprascapular Artery", "TCT_BIF", "SSCA_END", "Suprascapular Artery, Infraspinous Fossa", "junction",
         [[85, 1450, 4], [105, 1440, -2], [118, 1410, -30], [122, 1378, -58], Wv(0.073, 0.06, 0.003), Wv(0.074, 0.056, -0.005), Wv(0.083, 0.054, -0.013),
          Wv(0.103, 0.044, -0.012), Wv(0.09, 0.026, -0.011), Wv(0.07, 0.01, -0.01), Wv(0.05, -0.004, -0.01)], 1.4, 1.0),
        ("Transverse Cervical Artery", "TCT_BIF", "TCA_BIF", "Transverse Cervical Artery, Dorsal Scapular Origin", "bifurcation", [[80, 1462, -8], [95, 1462, -30]], 1.33, 1.25),
        ("Superficial Branch of Transverse Cervical Artery", "TCA_BIF", "TCA_END", "Transverse Cervical Artery, Trapezius", "junction",
         [[100, 1452, -55], [98, 1430, -80], [92, 1400, -100]], 1.25, 1.0),
        ("Dorsal Scapular Artery", "TCA_BIF", "DSA_END", "Dorsal Scapular Artery, Medial Scapular Border", "junction",
         [[78, 1450, -60], [62, 1420, -88], Wv(-0.004, 0.065, -0.008), Wv(-0.008, 0.03, -0.008), Wv(-0.004, -0.01, -0.008), Wv(0.008, -0.05, -0.008), Wv(0.026, -0.078, -0.008)], 1.0, 0.7),
    ]
    add_branches([(f"{nm} ({sdn})", N_(a), N_(b), lab(tl), tt, M_(c), r0, r1) for nm, a, b, tl, tt, c, r0, r1 in TCB], f"TC{sx}", "head_neck")
    for nid, tgt, nm in (("DSA_B1", Wv(-0.006, 0, -0.008), "Dorsal Scapular Branch 1 Origin"), ("DSA_B2", Wv(0.004, -0.04, -0.008), "Dorsal Scapular Branch 2 Origin")):
        split_nearest(f"Dorsal Scapular Artery ({sdn})", [tgt[0] * sg, tgt[1], tgt[2]], N_(nid), lab(nm), "head_neck")
    add_branches([(f"Dorsal Scapular Branch 1 ({sdn})", N_("DSA_B1"), N_("DSA_B1_END"), lab("Dorsal Scapular Branch 1 End"), "junction", M_([Wv(0.015, -0.02, -0.008), Wv(0.035, -0.03, -0.008)]), 0.6, 0.5),
                  (f"Dorsal Scapular Branch 2 ({sdn})", N_("DSA_B2"), N_("DSA_B2_END"), lab("Dorsal Scapular Branch 2 End"), "junction", M_([Wv(0.025, -0.05, -0.008), Wv(0.04, -0.06, -0.008)]), 0.6, 0.5)], f"TD{sx}", "head_neck")



# ---- veins, stage 1: caval trunks, brachiocephalic, jugular, subclavian, axillary, azygos, renal, gonadal, iliac and femoral veins ----
# Paths are the viewer's vein splines (anatomy-part1.js, anatomy-part2.js, anatomy-extras.js; metres x1000 = mm), reversed so every edge runs toward the heart.
# Patient right is x negative. Sourced radii (diameter / 2):
#   SVC: median cross-sectional area 297.2 mm2, 1336 chest CTs (10.1177/02841851231181468), equivalent radius 9.73 mm.
#   IVC: adult normal 17 to 21 mm (10.4103/njcp.njcp_1801_21, introduction), mid value 19 mm.
#   Common iliac vein: right 13.1 mm, left 12.7 mm, 10.1016/j.jvsv.2025.102282 (adolescents and young adults, MR venography).
#   Axillary vein: 8.4 mm, CT, arm without fistula (10.5301/jva.5000035).
#   Internal jugular vein: 9.2 mm supine neutral, ultrasound (10.1007/BF03018243). Other series give 6.3 mm open at 0 degrees on low-field MRI (10.1002/jmri.28182) and 13.5 mm (10.1136/emj.2004.019257).
#   Azygos vein at its origin: 3.86 mm, meta-analysis of 40 studies (10.5603/fm.101166).
# Findings 2026 (research/research_findings.md): superior sagittal sinus 3.2, transverse 3.1, sigmoid 3.85, inferior petrosal 0.7 (PMIDs 40656806, 34101849, 41469204); subclavian vein 4.74 (PMID 42034986, patients);
# brachiocephalic vein 6.5 (PMID 17377181, patients); azygos arch end 3.19 (PMID 41256082, CT n=300). Every other vein radius here is an estimate. Lengths follow the viewer paths, so they differ from adult dissection values.
def vein_edge(eid, name, pts, src, tgt, region, r0, r1, vtype="vein", circuit="systemic", layer="deep_visceral"):
    pts = [list(map(float, q)) for q in pts]
    d = centripetal_catmull_rom(np.array(pts, float))
    a = np.concatenate([[0.0], np.cumsum(np.linalg.norm(np.diff(d, axis=0), axis=1))])
    ss = np.linspace(0.0, a[-1], 10)
    cl = [[*(r2(np.interp(t, a, d[:, c])) for c in range(3)), r2(r0 + (r1 - r0) * t / a[-1])] for t in ss]
    cl[0][:3], cl[-1][:3] = pos_of[src], pos_of[tgt]
    ln = sum(np.linalg.norm(np.array(cl[j][:3]) - np.array(cl[j - 1][:3])) for j in range(1, len(cl)))
    edges.append({"id": eid, "source": src, "target": tgt, "vessel_name": name, "circuit": circuit, "vessel_type": vtype,
                  "depth_layer": layer, "length_mm": r2(ln), "radius_mm": r2((r0 + r1) / 2), "oxygenated": False, "centerline": cl})


def vein_node(nid, label, ntype, region, pos):
    if nid not in pos_of:
        pos_of[nid] = [r2(c) for c in pos]
        nodes.append({"id": nid, "label": label, "type": ntype, "region": region, "pos": pos_of[nid]})


def vein_chain(ctrl, cuts, ids, labels, types, segs, prefix, region):
    """Cut one spline into consecutive vein edges. cuts: arc positions (mm) of interior nodes. segs: (name, r0, r1) per edge."""
    d = centripetal_catmull_rom(np.array(ctrl, float))
    a = np.concatenate([[0.0], np.cumsum(np.linalg.norm(np.diff(d, axis=0), axis=1))])
    marks = [0.0] + list(cuts) + [a[-1]]
    for k, nid in enumerate(ids):
        vein_node(nid, labels[nid], types[nid], region, [np.interp(marks[k], a, d[:, c]) for c in range(3)])
    for k, (name, r0, r1) in enumerate(segs, start=1):
        ss = np.linspace(marks[k - 1], marks[k], 8)
        pts = [[*(r2(np.interp(t, a, d[:, c])) for c in range(3)), r2(r0 + (r1 - r0) * (t - ss[0]) / (ss[-1] - ss[0]))] for t in ss]
        pts[0][:3], pts[-1][:3] = pos_of[ids[k - 1]], pos_of[ids[k]]
        ln = sum(np.linalg.norm(np.array(pts[j][:3]) - np.array(pts[j - 1][:3])) for j in range(1, len(pts)))
        edges.append({"id": f"{prefix}{k:02d}", "source": ids[k - 1], "target": ids[k], "vessel_name": name, "circuit": "systemic",
                      "vessel_type": "vein", "depth_layer": "deep_visceral", "length_mm": r2(ln), "radius_mm": r2((r0 + r1) / 2),
                      "oxygenated": False, "centerline": pts})


def arc_at_y(ctrl, y):
    d = centripetal_catmull_rom(np.array(ctrl, float))
    a = np.concatenate([[0.0], np.cumsum(np.linalg.norm(np.diff(d, axis=0), axis=1))])
    return float(a[int(np.argmin(np.abs(d[:, 1] - y)))])


# inferior vena cava: confluence of the common iliac veins up to the right atrium (viewer path anatomy-part1.js, midline to right of midline)
IVC = [[0, 900, -22], [-12, 1000, -30], [-22, 1100, -26], [-26, 1140, -10], [-25, 1170, 12], [-22, 1215, 30], [-20, 1238, 40]]
ivc_ids = ["IVC_CONFLUENCE", "IVC_RENAL", "IVC_HEPATIC", "RA_IVC_ORIFICE"]
ivc_lab = {"IVC_CONFLUENCE": "IVC Confluence of the Common Iliac Veins (L5)", "IVC_RENAL": "IVC at the Renal Veins (L1)",
           "IVC_HEPATIC": "IVC at the Hepatic Veins", "RA_IVC_ORIFICE": "Right Atrium, IVC Orifice"}
ivc_typ = {"IVC_CONFLUENCE": "bifurcation", "IVC_RENAL": "bifurcation", "IVC_HEPATIC": "bifurcation", "RA_IVC_ORIFICE": "junction"}
vein_chain(IVC, [arc_at_y(IVC, 1058), arc_at_y(IVC, 1140)], ivc_ids, ivc_lab, ivc_typ,
           [("Infrarenal Inferior Vena Cava", 9.5, 9.5), ("Renal Segment of the Inferior Vena Cava", 9.5, 9.5),
            ("Suprahepatic Inferior Vena Cava", 9.5, 9.5)], "VCA", "abdomen")
# note: the hepatic segment edge VCA03 ends at the right atrium orifice

# superior vena cava: confluence of the brachiocephalic veins to the right atrium
vein_node("SVC_ORIGIN", "SVC Origin, Confluence of the Brachiocephalic Veins", "bifurcation", "thorax", [-24, 1405, 30])
vein_node("RA_SVC_ORIFICE", "Right Atrium, SVC Orifice", "junction", "thorax", [-26, 1295, 44])
vein_edge("VSV01", "Superior Vena Cava", [[-24, 1405, 30], [-26, 1370, 36], [-27, 1330, 40], [-26, 1295, 44]],
          "SVC_ORIGIN", "RA_SVC_ORIFICE", "thorax", 9.73, 9.73)

# azygos vein: viewer path with the arch re-routed to enter the superior vena cava at about T4 (the viewer arch ends 25 mm above the SVC origin); joins by splitting the SVC
split_edge("VSV01", [-27, 1340, 38], "AZYGOS_JOIN", "SVC at the Azygos Arch", "thorax")
vein_node("AZYGOS_ORIGIN", "Azygos Vein Origin (right ascending lumbar and subcostal veins)", "junction", "abdomen", [-18, 990, -40])
vein_edge("VAZ01", "Azygos Vein", [[-18, 990, -40], [-20, 1100, -45], [-20, 1250, -45], [-20, 1360, -35], [-24, 1372, -8], [-26, 1343, 30]],
          "AZYGOS_ORIGIN", "AZYGOS_JOIN", "thorax", 1.93, 3.19)

for sdn, sg, sx in (("left", 1, "L"), ("right", -1, "R")):
    M = lambda pts: [[c[0] * sg, c[1], c[2]] for c in pts]
    sfx = lambda t: f"{t}_{sx}"
    # confluence of the internal jugular and subclavian veins (viewer origin of both: (+-32, 1430, 16 to 18))
    conf = sfx("BCV_ORIGIN")
    vein_node(conf, f"Brachiocephalic Vein Origin, Jugulosubclavian Confluence ({sdn})", "bifurcation", "thorax", [32 * sg, 1430, 16])
    if sg == 1:   # left brachiocephalic vein crosses to the right, anterior to the arch branches
        bcv = [[32, 1430, 16], [30, 1422, 26], [10, 1414, 34], [-12, 1410, 34], [-24, 1405, 30]]
    else:
        bcv = [[-32, 1430, 18], [-28, 1410, 26], [-24, 1400, 30]]
    vein_edge(f"VBC{sx}1", f"Brachiocephalic Vein ({sdn})", bcv, conf, "SVC_ORIGIN", "thorax", 6.5, 6.5)
    # internal jugular vein: jugular bulb at the skull base to the confluence
    vein_node(sfx("IJV_BULB"), f"Jugular Bulb, Internal Jugular Vein Start ({sdn})", "junction", "head_neck", [26 * sg, 1565, -22])
    vein_edge(f"VIJ{sx}1", f"Internal Jugular Vein ({sdn})", M([[26, 1565, -22], [30, 1545, -10], [38, 1500, 6], [32, 1430, 16]]),
              sfx("IJV_BULB"), conf, "head_neck", 4.6, 4.6)
    # subclavian vein: first rib to the confluence; axillary vein beyond it
    vein_node(sfx("SCV_START"), f"Subclavian Vein Start at the First Rib ({sdn})", "junction", "thorax", [150 * sg, 1394, 20])
    vein_edge(f"VSC{sx}1", f"Subclavian Vein ({sdn})", M([[150, 1394, 20], [110, 1400, 20], [70, 1412, 26], [32, 1430, 16]]),
              sfx("SCV_START"), conf, "thorax", 4.74, 4.74)
    vein_node(sfx("AXV_DIST"), f"Axillary Vein, Distal End ({sdn})", "junction", "upper_limb", [194 * sg, 1310, 16])
    vein_edge(f"VAX{sx}1", f"Axillary Vein ({sdn})", M([[194, 1310, 16], [178, 1345, 30], [166, 1372, 32], [158, 1388, 30], [150, 1394, 20]]),
              sfx("AXV_DIST"), sfx("SCV_START"), "upper_limb", 4.2, 4.2)
    # renal vein: kidney hilum to the IVC, anterior to the renal artery (left vein crosses anterior to the aorta)
    vein_node(sfx("RENAL_VEIN_HILUM"), f"Renal Vein Hilum ({sdn})", "junction", "abdomen", [53.6 * sg, 1062 if sg == 1 else 1054, -42])
    rv = [[53.6, 1062, -42], [34, 1062, -26], [12, 1062, -20], [-16, 1060, -26]] if sg == 1 else [[-53.6, 1054, -42], [-36, 1056, -34], [-18, 1058, -30]]
    vein_edge(f"VRN{sx}1", f"Renal Vein ({sdn})", rv, sfx("RENAL_VEIN_HILUM"), "IVC_RENAL", "abdomen", 4.0, 4.0)
    # gonadal (testicular) vein: viewer path, drains to the IVC on the right and to the left renal vein on the left
    vein_node(sfx("GV_ORIGIN"), f"Gonadal Vein Origin, Pampiniform End ({sdn})", "junction", "abdomen", [56 * sg, 859, 64])
    if sg == 1:
        split_edge("VRNL1", [36, 1050, -26], "GONADAL_JOIN_L", "Left Renal Vein at the Gonadal Vein", "abdomen")
        gv_end, gv_tail = "GONADAL_JOIN_L", [[36, 1000, -28], [36, 1046, -26]]
    else:
        split_edge("VCA01", [-22, 1020, -22], "GONADAL_JOIN_R", "IVC at the Right Gonadal Vein", "abdomen")
        gv_end, gv_tail = "GONADAL_JOIN_R", [[-30, 990, -26], [-22, 1020, -22]]
    vein_edge(f"VGO{sx}1", f"Gonadal Vein ({sdn})",
              [[56 * sg, 859, 64], [64 * sg, 871, 44], [60 * sg, 900, 10], [52 * sg, 950, -21]] + gv_tail[:-1] + [pos_of[gv_end]],
              sfx("GV_ORIGIN"), gv_end, "abdomen", 1.5, 2.0)
    # iliac and femoral veins: viewer femoral vein path (right as drawn, left mirrored), reversed toward the IVC
    fem = [[0, 900, -25], [-30, 872, -26], [-74, 800, 8], [-74, 700, 10], [-70, 620, -4], [-74, 580, -22]]
    ctrl = [[-c[0] * sg, c[1], c[2]] for c in reversed(fem)]          # right path x is negative, so -c[0]*sg gives patient-left positive
    ids = [sfx("FV_ADDUCTOR"), sfx("FV_INGUINAL"), sfx("ILIAC_VEIN_BIF"), "IVC_CONFLUENCE"]
    lab = {ids[0]: f"Femoral Vein at the Adductor Hiatus ({sdn})", ids[1]: f"Femoral Vein at the Inguinal Ligament ({sdn})",
           ids[2]: f"Internal and External Iliac Vein Junction ({sdn})", "IVC_CONFLUENCE": ivc_lab["IVC_CONFLUENCE"]}
    typ = {ids[0]: "junction", ids[1]: "junction", ids[2]: "bifurcation", "IVC_CONFLUENCE": "bifurcation"}
    crc = 6.55 if sg == -1 else 6.35
    vein_chain(ctrl, [arc_at_y(ctrl, 850), arc_at_y(ctrl, 880)], ids, lab, typ,
               [(f"Femoral Vein ({sdn})", 4.5, 4.5), (f"External Iliac Vein ({sdn})", 5.5, 5.5), (f"Common Iliac Vein ({sdn})", crc, crc)],
               f"VLG{sx}", "lower_limb")
    b = pos_of[ids[2]]
    internal = [[b[0] + 14 * sg, b[1] - 20, b[2] - 24], [b[0] + 22 * sg, b[1] - 45, b[2] - 40], [b[0] + 26 * sg, b[1] - 68, b[2] - 54]]
    vein_node(sfx("IIV_END"), f"Internal Iliac Vein, Pelvic End ({sdn})", "junction", "pelvis", internal[-1])
    vein_edge(f"VII{sx}1", f"Internal Iliac Vein ({sdn})", list(reversed([b] + internal)), sfx("IIV_END"), ids[2], "pelvis", 3.5, 3.5)



# ---- veins, stage 2: arm and leg veins (viewer paths, anatomy-part1.js and anatomy-extras.js, left side in mm, right side mirrored in x) ----
# Sourced radii (healthy veins, duplex, maximum diameter during a Valsalva manoeuvre, so upper bounds): common femoral vein 11.2 mm, femoral vein 6.9 mm,
# great saphenous vein 4.2 mm (Jeanneret 2007, 10.1016/j.ejvs.2007.03.018). All other arm and leg vein radii are estimates.
# The viewer draws no great or small saphenous path (its surface profile is computed at runtime), so both are drawn here along the medial thigh and calf.
for sdn, sg, sx in (("left", 1, "L"), ("right", -1, "R")):
    M = lambda pts: [[c[0] * sg, c[1], c[2]] for c in pts]
    sfx = lambda t: f"{t}_{sx}"
    # deep arm veins: radial and ulnar comitantes join at the cubital fossa, then two brachial veins reach the distal axillary vein
    vein_node(sfx("CVJ"), f"Deep Veins Junction, Cubital Fossa ({sdn})", "bifurcation", "upper_limb", [237 * sg, 1056, 27])
    vein_node(sfx("RADV_START"), f"Radial Veins, Wrist End ({sdn})", "junction", "upper_limb", [289 * sg, 850, 27])
    vein_node(sfx("ULNV_START"), f"Ulnar Veins, Wrist End ({sdn})", "junction", "upper_limb", [258 * sg, 848, 37])
    vein_edge(f"VRV{sx}1", f"Radial Veins ({sdn})", M([[289, 850, 27], [283, 862, 28], [278, 890, 25], [261, 930, 22], [254, 980, 21], [248, 1020, 23], [237, 1056, 27]]),
              sfx("RADV_START"), sfx("CVJ"), "upper_limb", 1.2, 1.2)
    vein_edge(f"VUV{sx}1", f"Ulnar Veins ({sdn})", M([[258, 848, 37], [252, 866, 23], [244, 900, 17], [236, 950, 15], [230, 1000, 15], [230, 1035, 19], [237, 1056, 27]]),
              sfx("ULNV_START"), sfx("CVJ"), "upper_limb", 1.2, 1.2)
    vein_edge(f"VBR{sx}1", f"Brachial Vein, Medial ({sdn})", M([[237, 1056, 27], [226, 1090, 25], [218, 1140, 24], [208, 1200, 24], [204, 1260, 21], [194, 1310, 16]]),
              sfx("CVJ"), sfx("AXV_DIST"), "upper_limb", 2.0, 2.0)
    vein_edge(f"VBR{sx}2", f"Brachial Vein, Lateral ({sdn})", M([[237, 1056, 27], [238, 1090, 22], [230, 1140, 21], [220, 1200, 21], [219, 1260, 21], [213, 1280, 30], [199, 1300, 30], [194, 1310, 16]]),
              sfx("CVJ"), sfx("AXV_DIST"), "upper_limb", 2.0, 2.0)
    # superficial arm veins
    vein_node(sfx("CEPH_START"), f"Cephalic Vein Start, Dorsal Hand ({sdn})", "junction", "upper_limb", [296 * sg, 800, 0])
    vein_node(sfx("BAS_START"), f"Basilic Vein Start, Dorsal Hand ({sdn})", "junction", "upper_limb", [250 * sg, 800, 0])
    vein_node(sfx("MAV_START"), f"Median Antebrachial Vein Start ({sdn})", "junction", "upper_limb", [270 * sg, 850, 35])
    split_edge(f"VAX{sx}1", [158 * sg, 1388, 30], sfx("CEPH_JOIN"), f"Axillary Vein at the Cephalic Vein ({sdn})", "upper_limb")
    vein_edge(f"VCE{sx}1", f"Cephalic Vein ({sdn})", M([[296, 800, 0], [296, 820, 6], [290, 860, 20], [282, 920, 30], [270, 980, 35], [262, 1030, 35], [256, 1080, 35],
                                                          [248, 1140, 35], [240, 1200, 40], [228, 1270, 45], [205, 1340, 50], [185, 1385, 45], [170, 1398, 32], [158, 1388, 30]]),
              sfx("CEPH_START"), sfx("CEPH_JOIN"), "upper_limb", 1.8, 2.5, layer="superficial")
    vein_edge(f"VBA{sx}1", f"Basilic Vein ({sdn})", M([[250, 800, 0], [248, 830, 0], [238, 900, 12], [232, 960, 20], [226, 1020, 20], [218, 1080, 18], [210, 1130, 18],
                                                         [204, 1180, 14], [197, 1240, 16], [192, 1290, 18], [194, 1310, 16]]),
              sfx("BAS_START"), sfx("AXV_DIST"), "upper_limb", 2.0, 3.0, layer="superficial")
    split_edge(f"VCE{sx}1", [262 * sg, 1030, 35], sfx("CEPH_MCV"), f"Cephalic Vein at the Median Cubital Vein ({sdn})", "upper_limb")
    split_edge(f"VBA{sx}1", [218 * sg, 1080, 18], sfx("BAS_MCV"), f"Basilic Vein at the Median Cubital Vein ({sdn})", "upper_limb")
    vein_edge(f"VMC{sx}1", f"Median Cubital Vein ({sdn})", M([[262, 1030, 35], [250, 1050, 35], [236, 1070, 30], [218, 1080, 18]]),
              sfx("CEPH_MCV"), sfx("BAS_MCV"), "upper_limb", 1.5, 1.5, layer="superficial")
    split_edge(f"VMC{sx}1", [250 * sg, 1050, 35], sfx("MCV_JOIN"), f"Median Cubital Vein at the Median Antebrachial Vein ({sdn})", "upper_limb")
    vein_edge(f"VMA{sx}1", f"Median Antebrachial Vein ({sdn})", M([[270, 850, 35], [262, 910, 40], [254, 970, 40], [246, 1030, 38], [250, 1050, 35]]),
              sfx("MAV_START"), sfx("MCV_JOIN"), "upper_limb", 1.2, 1.2, layer="superficial")
    vein_edge(f"VDN{sx}1", f"Dorsal Venous Network of the Hand ({sdn})", M([[250, 800, 0], [260, 786, -4], [272, 782, -4], [285, 786, -4], [296, 800, 0]]),
              sfx("BAS_START"), sfx("CEPH_START"), "upper_limb", 1.2, 1.2, layer="superficial")

    # leg: popliteal and tibial veins (anatomy-extras.js), flow reversed toward the adductor hiatus
    vein_node(sfx("POPV_START"), f"Popliteal Vein Start, Tibial Confluence ({sdn})", "bifurcation", "lower_limb", [103 * sg, 390, -40])
    vein_node(sfx("PTV_ANKLE"), f"Posterior Tibial Veins, Ankle End ({sdn})", "junction", "lower_limb", [92 * sg, 62, -34])
    vein_node(sfx("ATV_ANKLE"), f"Anterior Tibial Veins, Ankle End ({sdn})", "junction", "lower_limb", [110 * sg, 75, 36])
    vein_edge(f"VPO{sx}1", f"Popliteal Vein ({sdn})", M([[103, 390, -40], [103, 420, -50], [101, 460, -56], [98, 500, -50], [88, 540, -40], [74, 580, -22]]),
              sfx("POPV_START"), sfx("FV_ADDUCTOR"), "lower_limb", 3.5, 3.5)
    vein_edge(f"VPT{sx}1", f"Posterior Tibial Veins ({sdn})", M([[92, 62, -34], [91, 85, -34], [92, 130, -40], [94, 200, -42], [98, 280, -40], [102, 340, -36], [103, 390, -40]]),
              sfx("PTV_ANKLE"), sfx("POPV_START"), "lower_limb", 1.5, 2.5)
    vein_edge(f"VAT{sx}1", f"Anterior Tibial Veins ({sdn})", M([[110, 75, 36], [114, 100, 26], [118, 200, 20], [121, 300, 12], [121, 360, 6], [115.5, 392, -8], [112, 395, -22], [103, 390, -40]]),
              sfx("ATV_ANKLE"), sfx("POPV_START"), "lower_limb", 1.5, 2.5)
    # small saphenous vein: lateral malleolus, back of the calf, joins the popliteal vein
    split_edge(f"VPO{sx}1", [101 * sg, 460, -56], sfx("SPJ"), f"Saphenopopliteal Junction ({sdn})", "lower_limb")
    vein_node(sfx("SSV_START"), f"Small Saphenous Vein Start, Lateral Malleolus ({sdn})", "junction", "lower_limb", [116 * sg, 62, -34])
    vein_edge(f"VSS{sx}1", f"Small Saphenous Vein ({sdn})", M([[116, 62, -34], [112, 160, -52], [108, 280, -58], [106, 380, -62], [103, 450, -56]]),
              sfx("SSV_START"), sfx("SPJ"), "lower_limb", 1.5, 2.5, layer="superficial")
    # great saphenous vein: medial malleolus, medial calf and thigh, joins the femoral vein just below the inguinal ligament
    fi = pos_of[sfx("FV_INGUINAL")]
    split_edge(f"VLG{sx}01", [fi[0], fi[1] - 12, fi[2]], sfx("SFJ"), f"Saphenofemoral Junction ({sdn})", "lower_limb")
    vein_node(sfx("GSV_START"), f"Great Saphenous Vein Start, Medial Malleolus ({sdn})", "junction", "lower_limb", [78 * sg, 65, -6])
    vein_edge(f"VGS{sx}1", f"Great Saphenous Vein ({sdn})",
              M([[78, 65, -6], [78, 150, -10], [80, 300, -12], [84, 420, -22], [76, 500, -32], [66, 590, -14], [52, 700, 0], [46, 800, 4]]) + [pos_of[sfx("SFJ")]],
              sfx("GSV_START"), sfx("SFJ"), "lower_limb", 1.6, 2.1, layer="superficial")
    # femoral vein radii: femoral vein below the junction, common femoral vein above it
    for eid, rr, nm in ((f"VLG{sx}01A", 3.45, f"Femoral Vein ({sdn})"), (f"VLG{sx}01B", 5.6, f"Common Femoral Vein ({sdn})")):
        e = next(q for q in edges if q["id"] == eid)
        for q in e["centerline"]:
            q[3] = rr
        e["radius_mm"], e["vessel_name"] = rr, nm



# ---- veins, stage 3: head and neck veins and dural sinuses (viewer paths, anatomy-part1.js lines 899 to 921 and anatomy-part2.js lines 832 to 847; left side in mm, right mirrored) ----
# Sourced radii: superior ophthalmic vein 2.6 +/- 0.4 mm in healthy controls (colour Doppler, 10.1016/S0140-6736(99)80013-0);
# common facial vein mean 5 mm after distension (17 harvested veins, 10.1111/j.1445-2197.2007.04399.x, an upper bound).
# Every other head and neck vein radius is an estimate. The ten small pterygoid plexus loops are one node. The cavernous sinus is one node.
# The viewer draws no petrosal sinus, so the inferior petrosal sinus is drawn from the cavernous sinus to the jugular bulb (estimate).
# The external jugular vein ends on the subclavian vein 14 mm from the viewer's end point so that it joins the vein.
vein_node("SSS_START", "Superior Sagittal Sinus Start", "junction", "head_neck", [0, 1712, 74])
vein_node("SINUS_CONFLUENCE", "Confluence of the Sinuses", "bifurcation", "head_neck", [0, 1676, -86])
vein_node("STRAIGHT_START", "Straight Sinus Start, Great Cerebral Vein", "junction", "head_neck", [0, 1655, -30])
vein_edge("VHSSS1", "Superior Sagittal Sinus", [[0, 1712, 74], [0, 1716, 40], [0, 1716, 0], [0, 1712, -40], [0, 1700, -70], [0, 1676, -86]],
          "SSS_START", "SINUS_CONFLUENCE", "head_neck", 3.2, 3.2)
vein_edge("VHSTR1", "Straight Sinus", [[0, 1655, -30], [0, 1664, -60], [0, 1676, -86]], "STRAIGHT_START", "SINUS_CONFLUENCE", "head_neck", 2.0, 2.0)
for sdn, sg, sx in (("left", 1, "L"), ("right", -1, "R")):
    M = lambda pts: [[c[0] * sg, c[1], c[2]] for c in pts]
    sfx = lambda t: f"{t}_{sx}"
    bulb = sfx("IJV_BULB")
    # dural sinuses to the jugular bulb
    vein_node(sfx("TS_SIG"), f"Transverse and Sigmoid Sinus Junction ({sdn})", "junction", "head_neck", [40 * sg, 1625, -78])
    vein_edge(f"VHTS{sx}1", f"Transverse Sinus ({sdn})", M([[0, 1676, -86], [20, 1646, -88], [40, 1625, -78]]), "SINUS_CONFLUENCE", sfx("TS_SIG"), "head_neck", 3.1, 3.1)
    vein_edge(f"VHSG{sx}1", f"Sigmoid Sinus ({sdn})", M([[40, 1625, -78], [46, 1595, -50], [36, 1570, -30], [26, 1565, -22]]), sfx("TS_SIG"), bulb, "head_neck", 3.85, 3.85)
    # orbit and cavernous sinus
    vein_node(sfx("CAV"), f"Cavernous Sinus ({sdn})", "bifurcation", "head_neck", [10.5 * sg, 1603, 20])
    vein_node(sfx("NASOFRONTAL"), f"Nasofrontal Vein Junction ({sdn})", "bifurcation", "head_neck", [13 * sg, 1641, 85])
    vein_node(sfx("SOV_START"), f"Supraorbital Vein Start ({sdn})", "junction", "head_neck", [30 * sg, 1665, 87])
    vein_node(sfx("STV_START"), f"Supratrochlear Vein Start ({sdn})", "junction", "head_neck", [11 * sg, 1678, 89])
    vein_node(sfx("IOV_START"), f"Inferior Ophthalmic Vein Start ({sdn})", "junction", "head_neck", [30 * sg, 1627, 76])
    vein_edge(f"VHOS{sx}1", f"Superior Ophthalmic Vein ({sdn})", M([[13, 1641, 85], [22, 1649, 72], [28, 1646, 56], [20, 1625, 40], [12, 1607, 22]]), sfx("NASOFRONTAL"), sfx("CAV"), "head_neck", 1.3, 1.3)
    vein_edge(f"VHOI{sx}1", f"Inferior Ophthalmic Vein ({sdn})", M([[30, 1627, 76], [28, 1626, 58], [22, 1614, 40], [12, 1605, 22]]), sfx("IOV_START"), sfx("CAV"), "head_neck", 0.9, 0.9)
    vein_edge(f"VHIP{sx}1", f"Inferior Petrosal Sinus ({sdn})", M([[10.5, 1603, 20], [16, 1588, 2], [22, 1572, -12], [26, 1565, -22]]), sfx("CAV"), bulb, "head_neck", 0.7, 0.7)
    # face: supraorbital, supratrochlear, angular, facial, common facial veins to the internal jugular vein
    vein_node(sfx("ANG_END"), f"Angular Vein End, Facial Vein Start ({sdn})", "junction", "head_neck", [20 * sg, 1600, 84])
    vein_node(sfx("FACIAL_END"), f"Facial Vein End, Common Facial Vein Start ({sdn})", "bifurcation", "head_neck", [42 * sg, 1525, 16])
    vein_edge(f"VHSO{sx}1", f"Supraorbital Vein ({sdn})", M([[30, 1665, 87], [20, 1652, 87], [13, 1641, 85]]), sfx("SOV_START"), sfx("NASOFRONTAL"), "head_neck", 0.8, 0.8, layer="superficial")
    vein_edge(f"VHSR{sx}1", f"Supratrochlear Vein ({sdn})", M([[11, 1678, 89], [12, 1660, 88], [13, 1641, 85]]), sfx("STV_START"), sfx("NASOFRONTAL"), "head_neck", 0.8, 0.8, layer="superficial")
    vein_edge(f"VHAN{sx}1", f"Angular Vein ({sdn})", M([[13, 1641, 85], [16, 1620, 85], [20, 1600, 84]]), sfx("NASOFRONTAL"), sfx("ANG_END"), "head_neck", 1.1, 1.1, layer="superficial")
    vein_edge(f"VHFA{sx}1", f"Facial Vein ({sdn})", M([[20, 1600, 84], [30, 1575, 76], [50, 1550, 54], [55, 1538, 46], [47, 1528, 30], [42, 1525, 16]]), sfx("ANG_END"), sfx("FACIAL_END"), "head_neck", 1.3, 1.5, layer="superficial")
    split_edge(f"VIJ{sx}1", [37 * sg, 1508, 6], sfx("CFV_JOIN"), f"Internal Jugular Vein at the Common Facial Vein ({sdn})", "head_neck")
    vein_edge(f"VHCF{sx}1", f"Common Facial Vein ({sdn})", M([[42, 1525, 16], [39, 1515, 10], [37, 1508, 6]]), sfx("FACIAL_END"), sfx("CFV_JOIN"), "head_neck", 2.5, 2.5, layer="superficial")
    # lingual vein joins the common facial vein
    split_edge(f"VHCF{sx}1", [38 * sg, 1518, 12], sfx("LING_JOIN"), f"Common Facial Vein at the Lingual Vein ({sdn})", "head_neck")
    vein_node(sfx("LING_START"), f"Lingual Vein Start ({sdn})", "junction", "head_neck", [12 * sg, 1550, 50])
    vein_edge(f"VHLI{sx}1", f"Lingual Vein ({sdn})", M([[12, 1550, 50], [22, 1534, 31], [36, 1522, 12]]), sfx("LING_START"), sfx("LING_JOIN"), "head_neck", 0.9, 0.9)
    # superficial temporal, retromandibular and external jugular veins
    vein_node(sfx("STEMP_START"), f"Superficial Temporal Vein Start ({sdn})", "junction", "head_neck", [81 * sg, 1680, -8])
    vein_node(sfx("RMV_START"), f"Retromandibular Vein Start ({sdn})", "junction", "head_neck", [74 * sg, 1618, -13])
    vein_node(sfx("RMV_BIF"), f"Retromandibular Vein Division ({sdn})", "bifurcation", "head_neck", [52 * sg, 1555, -4])
    vein_edge(f"VHTV{sx}1", f"Superficial Temporal Vein ({sdn})", M([[81, 1680, -8], [80, 1645, -9], [74, 1618, -13]]), sfx("STEMP_START"), sfx("RMV_START"), "head_neck", 1.0, 1.0, layer="superficial")
    vein_edge(f"VHRM{sx}1", f"Retromandibular Vein ({sdn})", M([[74, 1618, -13], [62, 1598, -14], [56, 1575, -10], [52, 1555, -4]]), sfx("RMV_START"), sfx("RMV_BIF"), "head_neck", 2.0, 2.0)
    vein_edge(f"VHRA{sx}1", f"Retromandibular Vein, Anterior Division ({sdn})", M([[52, 1555, -4], [46, 1535, 10], [42, 1525, 16]]), sfx("RMV_BIF"), sfx("FACIAL_END"), "head_neck", 1.5, 1.5, layer="superficial")
    split_edge(f"VSC{sx}1", [64 * sg, 1416, 24], sfx("EJV_JOIN"), f"Subclavian Vein at the External Jugular Vein ({sdn})", "head_neck")
    vein_edge(f"VHEJ{sx}1", f"External Jugular Vein ({sdn})", M([[52, 1555, -4], [60, 1530, -12], [62, 1480, -10], [60, 1450, 10], [64, 1416, 24]]), sfx("RMV_BIF"), sfx("EJV_JOIN"), "head_neck", 2.0, 2.0, layer="superficial")
    # deep face: pterygoid plexus, deep facial, maxillary, inferior alveolar veins
    vein_node(sfx("PTERY"), f"Pterygoid Venous Plexus ({sdn})", "bifurcation", "head_neck", [47 * sg, 1598, 8])
    split_edge(f"VHFA{sx}1", [40 * sg, 1563, 66], sfx("DFV_JOIN"), f"Facial Vein at the Deep Facial Vein ({sdn})", "head_neck")
    vein_edge(f"VHDF{sx}1", f"Deep Facial Vein ({sdn})", M([[40, 1563, 66], [45, 1585, 36], [46, 1597, 16], [47, 1598, 8]]), sfx("DFV_JOIN"), sfx("PTERY"), "head_neck", 0.8, 0.8)
    split_edge(f"VHRM{sx}1", [62 * sg, 1598, -14], sfx("RMV_MAX"), f"Retromandibular Vein at the Maxillary Vein ({sdn})", "head_neck")
    vein_edge(f"VHMX{sx}1", f"Maxillary Vein ({sdn})", M([[47, 1598, 8], [55, 1598, -6], [62, 1598, -14]]), sfx("PTERY"), sfx("RMV_MAX"), "head_neck", 1.1, 1.1)
    split_edge(f"VHMX{sx}1", [55 * sg, 1598, -5], sfx("IAV_JOIN"), f"Maxillary Vein at the Inferior Alveolar Vein ({sdn})", "head_neck")
    vein_node(sfx("IAV_START"), f"Inferior Alveolar Vein Start ({sdn})", "junction", "head_neck", [20 * sg, 1539, 64])
    vein_edge(f"VHIA{sx}1", f"Inferior Alveolar Vein ({sdn})", M([[20, 1539, 64], [35, 1543.5, 55], [50, 1551.5, 30], [58, 1566.5, 10], [55, 1598, -4]]), sfx("IAV_START"), sfx("IAV_JOIN"), "head_neck", 0.5, 0.5)



# ---- veins, stage 4: portal system (viewer paths, anatomy-part1.js lines 1263 to 1265, mm) ----
# Radii are half the effective diameters measured on 4D flow MRI in 44 healthy fasting adults (Huang 2023, 10.1007/s00261-023-03892-3, Table 4):
# splenic vein 11.9 mm at the hilum and 11.8 mm at the confluence, superior mesenteric vein 13.7 mm, portal vein 15.8 mm at the confluence and 16.4 mm near the bifurcation.
# Main portal vein on CT: 15.5 +/- 1.9 mm in 191 healthy adults (10.1007/s00261-016-0785-9), consistent.
vein_node("SMV_START", "Superior Mesenteric Vein Start, Ileocolic Tributaries", "junction", "abdomen", [-8, 940, 32])
vein_node("SPLENIC_HILUM", "Splenic Vein Start, Splenic Hilum", "junction", "abdomen", [120, 1070, -48])
vein_node("PORTAL_CONFLUENCE", "Splenomesenteric Confluence", "bifurcation", "abdomen", [-8, 1000, -12])
vein_node("PORTA_HEPATIS", "Porta Hepatis, Portal Vein End", "junction", "abdomen", [-40, 1065, 32])
vein_edge("VPV01", "Superior Mesenteric Vein", [[-8, 940, 32], [-9, 965, 24], [-10, 990, 4], [-8, 1000, -12]],
          "SMV_START", "PORTAL_CONFLUENCE", "abdomen", 6.85, 6.85, vtype="portal_vein", circuit="hepatic_portal")
vein_edge("VPV02", "Splenic Vein", [[120, 1070, -48], [90, 1065, -50], [50, 1045, -48], [10, 1025, -36], [-8, 1000, -12]],
          "SPLENIC_HILUM", "PORTAL_CONFLUENCE", "abdomen", 5.95, 5.9, vtype="portal_vein", circuit="hepatic_portal")
vein_edge("VPV03", "Portal Vein", [[-8, 1000, -12], [-20, 1030, 0], [-32, 1055, 25], [-40, 1065, 32]],
          "PORTAL_CONFLUENCE", "PORTA_HEPATIS", "abdomen", 7.9, 8.2, vtype="portal_vein", circuit="hepatic_portal")

# Portal branches: right 15.7 mm and left 13.4 mm effective diameter, 4D flow MRI, 44 healthy adults (Huang 2023, 10.1007/s00261-023-03892-3), radius = half.
# Path lengths: right 20.96 mm and left 34.5 mm in men, silicone casts of 40 livers (PMID 30637156, doi 10.5115/acb.2018.51.4.232); the end points inside the viewer liver are hand-drawn.
vein_node("RPV_END", "Right Portal Vein End, Right Lobe Division", "junction", "abdomen", [-60, 1070, 28])
vein_node("LPV_END", "Left Portal Vein End, Umbilical Portion", "junction", "abdomen", [-8, 1073, 38])
vein_edge("VPV04", "Right Portal Vein", [[-40, 1065, 32], [-50, 1068, 30], [-60, 1070, 28]],
          "PORTA_HEPATIS", "RPV_END", "abdomen", 7.85, 7.85, vtype="portal_vein", circuit="hepatic_portal")
vein_edge("VPV05", "Left Portal Vein", [[-40, 1065, 32], [-26, 1069, 36], [-8, 1073, 38]],
          "PORTA_HEPATIS", "LPV_END", "abdomen", 6.7, 6.7, vtype="portal_vein", circuit="hepatic_portal")
# Inferior mesenteric vein: radius 2.7 mm (D 5.4 +/- 0.9 mm, CT, 28 rectal cancer patients without venous invasion, PMID 31582328, doi 10.1016/j.carj.2019.06.006).
# The viewer draws no such vein, so path, length and the join with the splenic vein are estimates.
split_edge("VPV02", [30, 1035, -42], "IMV_JOIN", "Splenic Vein at the Inferior Mesenteric Vein", "abdomen")
vein_node("IMV_START", "Inferior Mesenteric Vein Start, Superior Rectal Vein", "junction", "abdomen", [40, 900, 20])
vein_edge("VPV06", "Inferior Mesenteric Vein", [[40, 900, 20], [42, 950, 10], [38, 1000, -20], [30, 1035, -42]],
          "IMV_START", "IMV_JOIN", "abdomen", 2.7, 2.7, vtype="portal_vein", circuit="hepatic_portal")



# ---- veins, stage 5: cardiac veins (viewer paths, anatomy-part1.js lines 767 to 769, mm) ----
# Sourced radii: coronary sinus mean D 8.7 mm in 276 patients without heart failure (64-slice CT angiography, 10.1016/j.ejrad.2012.03.007);
# great cardiac vein mean width 2.76 mm in 52 fixed adult hearts (cadaver, 10.7759/cureus.23460). The two methods differ, so radius steps from 1.38 to 4.35 at the junction.
# Middle cardiac vein radius 0.9 mm (D 1.8 mm, 200 fixed hearts, PMID 30740749). The anterior interventricular vein is the great cardiac vein's first segment here.
vein_node("GCV_START", "Great Cardiac Vein Start, Apex", "junction", "thorax", [56, 1170, 76])
vein_node("CS_START", "Coronary Sinus Start, Great Cardiac Vein Junction", "bifurcation", "thorax", [50, 1256, -4])
vein_node("MCV_START", "Middle Cardiac Vein Start, Apex", "junction", "thorax", [30, 1165, 20])
vein_node("RA_CS_ORIFICE", "Right Atrium, Coronary Sinus Orifice", "junction", "thorax", [-20, 1236, 30])
vein_edge("VCV01", "Great Cardiac Vein", [[56, 1170, 76], [40, 1200, 90], [28, 1232, 95], [24, 1268, 90], [34, 1290, 60], [60, 1274, 26], [50, 1256, -4]],
          "GCV_START", "CS_START", "thorax", 1.38, 1.38)
vein_edge("VCV02", "Coronary Sinus", [[50, 1256, -4], [20, 1260, -8], [-10, 1248, 8], [-20, 1236, 30]],
          "CS_START", "RA_CS_ORIFICE", "thorax", 4.35, 4.35)
split_edge("VCV02", [12, 1252, -6], "MCV_JOIN", "Coronary Sinus at the Middle Cardiac Vein", "thorax")
vein_edge("VCV03", "Middle Cardiac Vein", [[30, 1165, 20], [20, 1200, -4], [12, 1250, -6]], "MCV_START", "MCV_JOIN", "thorax", 0.9, 0.9)

# ---- pulmonary circuit (viewer paths, anatomy-part1.js lines 753 to 795, mm) ----
# Radii from research/research_findings.csv, Section D. Pulmonary trunk D 25.9 mm, CT of healthy participants, Lee 2015 (PMID 25955036, doi 10.1371/journal.pone.0126646).
# Right and left pulmonary artery D 20.3 and 19.7 mm, CT of normal subjects, Chung 2018 (PMID 29496074, doi 10.1016/j.ejrad.2018.01.014); the abstract prints "cm", and the same abstract prints chest diameters of 172 and 247 "cm", so mm is assumed.
# Pulmonary vein ostial D 17.6 (right superior), 16.6 (left superior), 17.1 (right inferior) and 14.8 mm (left inferior), multidetector CT of pre-ablation patients, Cronin 2007 (PMID 17236990, doi 10.1016/j.acra.2006.11.004).
# The same series gives ostium to first bifurcation distances of 14.5, 17.6, 7.0 and 13.5 mm (not drawn). Each vein keeps its ostial radius along its whole path.
# The right ventricle, the lung capillary bed and the left atrium are not modelled: the trunk starts at a pulmonary valve node, the arteries end at the hila, the veins start at the hila and end at left atrium orifice nodes.


def pul_edge(eid, name, ctrl, src, tgt, vtype, r, oxy):
    d = centripetal_catmull_rom(np.array(ctrl, float))
    a = np.concatenate([[0.0], np.cumsum(np.linalg.norm(np.diff(d, axis=0), axis=1))])
    cl = [[*(r2(np.interp(t, a, d[:, c])) for c in range(3)), r] for t in np.linspace(0.0, a[-1], 10)]
    cl[0][:3], cl[-1][:3] = pos_of[src], pos_of[tgt]
    ln = sum(np.linalg.norm(np.array(cl[j][:3]) - np.array(cl[j - 1][:3])) for j in range(1, len(cl)))
    edges.append({"id": eid, "source": src, "target": tgt, "vessel_name": name, "circuit": "pulmonary", "vessel_type": vtype,
                  "depth_layer": "deep_visceral", "length_mm": r2(ln), "radius_mm": r, "oxygenated": oxy, "centerline": cl})


vein_node("PV_VALVE", "Pulmonary Valve", "junction", "thorax", [12, 1286, 70])
vein_node("PT_BIF", "Pulmonary Trunk Bifurcation", "bifurcation", "thorax", [22, 1345, 18])
pul_edge("PUL01", "Pulmonary Trunk", [[12, 1286, 70], [16, 1310, 60], [20, 1335, 40], [22, 1345, 18]], "PV_VALVE", "PT_BIF", "artery", 12.95, False)
PUL_SIDES = (
    ("right", "R", [[22, 1345, 18], [0, 1345, 10], [-30, 1330, 4], [-50, 1304, -8]], 10.15,
     (("RSPV", "Superior", [[-50, 1275, -6], [-25, 1285, -2], [-10, 1290, 0]], 8.8), ("RIPV", "Inferior", [[-50, 1261, -12], [-30, 1268, -8], [-12, 1280, -4]], 8.55))),
    ("left", "L", [[22, 1345, 18], [40, 1345, 10], [55, 1330, 0], [50, 1304, -12]], 9.85,
     (("LSPV", "Superior", [[50, 1275, -8], [35, 1285, -4], [30, 1290, 0]], 8.3), ("LIPV", "Inferior", [[50, 1261, -14], [40, 1272, -8], [32, 1280, -4]], 7.4))))
for k, (sd, sx, pa, pr, veins) in enumerate(PUL_SIDES, start=2):
    vein_node(f"PA_HILUM_{sx}", f"Pulmonary Artery, {sd.capitalize()} Lung Hilum", "junction", "thorax", pa[-1])
    pul_edge(f"PUL{k:02d}", f"Pulmonary Artery ({sd})", pa, "PT_BIF", f"PA_HILUM_{sx}", "artery", pr, False)
    for j, (vid, lvl, vc, vr) in enumerate(veins):
        vein_node(f"{vid}_HILUM", f"{lvl} Pulmonary Vein, {sd.capitalize()} Lung Hilum", "junction", "thorax", vc[0])
        vein_node(f"LA_{vid}_ORIFICE", f"Left Atrium, {sd.capitalize()} {lvl} Pulmonary Vein Orifice", "junction", "thorax", vc[-1])
        pul_edge(f"PUL{4 + (k - 2) * 2 + j:02d}", f"{lvl} Pulmonary Vein ({sd})", vc, f"{vid}_HILUM", f"LA_{vid}_ORIFICE", "vein", vr, True)



# ---- veins, stage 6: hepatic and deep cerebral veins (hand-drawn inside the viewer's liver and brain, which have no vein paths) ----
# The hepatic vein entry on the IVC (node IVC_HEPATIC) sits at y 1140, just above the viewer liver dome (about y 1122).
# Right hepatic vein radius 4.32 mm at the IVC = half of 8.64 mm at rest, ultrasound of healthy volunteers (PMID 28319252, doi 10.7863/ultra.16.07046); the start radius 3.2 and the path length are estimates.
# The middle and left hepatic veins share a common trunk of 11.2 mm (cadavers, common trunk present in 60.3%, PMID 22411712, doi 10.1002/ca.22052); trunk, middle and left hepatic radii and paths are estimates.
# Internal cerebral vein radius 0.75 at the foramen of Monro and 1.03 at the termination, length 36.86 mm (CT angiography, PMID 33746586, doi 10.7150/ijms.54891).
# The great cerebral vein (vein of Galen) is 9.3 mm long in the same paper; no diameter was reported, so its radius runs 1.03 to 2.0 mm between its neighbours (estimate).
vein_node("HV_TRUNK", "Middle and Left Hepatic Vein Common Trunk Start", "bifurcation", "abdomen", [-21, 1133, -3])
vein_node("RHV_START", "Right Hepatic Vein Start, Right Lobe", "junction", "abdomen", [-92, 1086, 14])
vein_node("MHV_START", "Middle Hepatic Vein Start, Interlobar Plane", "junction", "abdomen", [-8, 1084, 46])
vein_node("LHV_START", "Left Hepatic Vein Start, Left Lobe", "junction", "abdomen", [48, 1104, 50])
vein_edge("VLV01", "Right Hepatic Vein", [[-92, 1086, 14], [-72, 1100, 8], [-50, 1118, -1], [-26, 1140, -10]],
          "RHV_START", "IVC_HEPATIC", "abdomen", 3.2, 4.32)
vein_edge("VLV02", "Middle and Left Hepatic Vein Common Trunk", [[-21, 1133, -3], [-26, 1140, -10]],
          "HV_TRUNK", "IVC_HEPATIC", "abdomen", 3.8, 3.8)
vein_edge("VLV03", "Middle Hepatic Vein", [[-8, 1084, 46], [-12, 1104, 30], [-16, 1122, 14], [-21, 1133, -3]],
          "MHV_START", "HV_TRUNK", "abdomen", 2.5, 3.4)
vein_edge("VLV04", "Left Hepatic Vein", [[48, 1104, 50], [28, 1112, 36], [6, 1122, 18], [-21, 1133, -3]],
          "LHV_START", "HV_TRUNK", "abdomen", 2.2, 3.2)
vein_node("ICV_CONFLUENCE", "Confluence of the Internal Cerebral Veins, Great Cerebral Vein Start", "bifurcation", "head_neck", [0, 1650, -22])
for sdn, sg, sx in (("left", 1, "L"), ("right", -1, "R")):
    vein_node(f"ICV_START_{sx}", f"Internal Cerebral Vein Start, Foramen of Monro ({sdn})", "junction", "head_neck", [3 * sg, 1664, 12])
    vein_edge(f"VCB0{1 if sx == 'L' else 2}", f"Internal Cerebral Vein ({sdn})",
              [[3 * sg, 1664, 12], [3 * sg, 1662, -2], [2.5 * sg, 1657, -14], [0, 1650, -22]],
              f"ICV_START_{sx}", "ICV_CONFLUENCE", "head_neck", 0.75, 1.03)
vein_edge("VCB03", "Great Cerebral Vein (Vein of Galen)", [[0, 1650, -22], [0, 1655, -30]],
          "ICV_CONFLUENCE", "STRAIGHT_START", "head_neck", 1.03, 2.0)

# ---- heart chambers: one reference node each, no edges (viewer chamber centres, anatomy-part1.js lines 709 to 716, mm) ----
# Values are adult reference data from research/research_findings.csv, Section D, stored under "reference" and not used for geometry.
# Ventricular volume indices: cardiac MRI meta-analysis of 52 studies, healthy adults, Zhan 2024 (PMID 38377242), papillary muscles and trabeculations counted in the volume.
# Septum, left ventricular internal diameter and posterior wall: echocardiography, 202 men and 284 women, Vandroux 2023 (PMID 37354384); West African cohort, median [IQR].
# Left atrium: mean volume 37 +/- 8 mL, healthy adults, Yamaguchi 2006 (PMID 16501294); indexed upper limit 38 mL/m2 (PMID 37354384).
# No adult right atrium volume and no healthy-adult valve annulus diameter was found, so none is stored.
CHAMBERS = [
    ("CH_LV", "Left Ventricle", [40, 1214, 38], {
        "end_diastolic_volume_index_mL_per_m2": {"men": "60 to 109", "women": "56 to 96"},
        "internal_diameter_end_diastole_mm": {"men": "45 [43 to 49]", "women": "43 [41 to 46]"},
        "posterior_wall_thickness_mm": {"men": "9 [8 to 11]"},
        "interventricular_septum_thickness_mm": {"men": "10 [9 to 12]", "women": "9 [7 to 10]"},
        "sources": ["PMID 38377242", "PMID 37354384"]}),
    ("CH_RV", "Right Ventricle", [-10, 1224, 66], {
        "end_diastolic_volume_index_mL_per_m2": {"men": "64 to 115", "women": "57 to 99"},
        "sources": ["PMID 38377242"]}),
    ("CH_LA", "Left Atrium", [12, 1292, 0], {
        "mean_volume_mL": "37 +/- 8", "volume_index_upper_limit_mL_per_m2": 38,
        "sources": ["PMID 16501294", "PMID 37354384"]}),
    ("CH_RA", "Right Atrium", [-27, 1262, 40], {"sources": []}),
]
for cid, clabel, cpos, cref in CHAMBERS:
    pos_of[cid] = cpos
    nodes.append({"id": cid, "label": clabel, "type": "chamber", "region": "thorax", "pos": cpos, "reference": cref})

# Round 2 measurements (research/research_findings_round2.csv). Radius in mm, then PMID. Each value sets the widest
# point of the vessel and the taper is scaled with it. "Name|left" or "Name|right" overrides one side.
MEASURED = {
    "Splenic Artery": (2.96, "36197345"), "Common Hepatic Artery": (2.6, None), "Left Gastric Artery": (1.8, None),
    "Inferior Mesenteric Artery": (1.87, "41257504"), "Superior Thyroid Artery": (1.05, None),
    "Lingual Artery": (1.1, None), "Occipital Artery": (1.13, None), "Vertebral Artery": (1.85, "28394897"),
    "Middle Cerebral Artery": (1.68, None), "Anterior Cerebral Artery, A1": (1.05, None),
    "Anterior Cerebral Artery, A2": (1.15, None), "Anterior Communicating Artery": (0.75, None),
    "Posterior Communicating Artery": (0.61, None), "Posterior Cerebral Artery, P1": (1.0, None),
    "Posterior Cerebral Artery, P2": (1.1, None), "Brachial Artery": (2.4, "9610508"),
    "Anterior Interosseous Artery": (1.13, None), "Posterior Interosseous Artery": (0.7, None),
    "Superficial Palmar Arch": (1.04, None), "Deep Palmar Arch": (0.76, None),
    "Inferior Epigastric Artery": (1.8, None), "Tibioperoneal Trunk|right": (2.32, "32424241"),
    "Tibioperoneal Trunk|left": (2.28, "32424241"), "Acromial Branch": (0.55, None), "Deltoid Branch": (0.74, None),
    "Pectoral Branch": (0.8, None), "Pectoral Branch, Second": (0.8, None), "Lateral Thoracic Artery": (1.1, None),
    "Anterior Circumflex Humeral Artery": (0.69, None), "Profunda Brachii Artery": (1.43, None),
    "Middle Collateral Artery": (0.35, "37538523"), "Superior Ulnar Collateral Artery": (1.0, None),
    "Interosseous Recurrent Artery": (0.55, None), "Suprascapular Artery": (1.24, None),
    "Dorsal Scapular Artery": (1.33, None), "Pulmonary Artery|right": (10.1, None), "Pulmonary Artery|left": (10.05, None),
    "Renal Vein|right": (4.82, None), "Renal Vein|left": (4.66, None), "Gonadal Vein|left": (2.25, None),
    "Gonadal Vein|right": (2.2, None), "Popliteal Vein": (2.66, "34262477"), "Radial Veins": (1.04, None),
    "Ulnar Veins": (0.85, None), "Anterior Tibial Veins": (1.32, None), "Posterior Tibial Veins": (1.0, None),
    "Brachial Vein, Medial": (1.4, None), "Brachial Vein, Lateral": (1.4, None), "Median Cubital Vein": (0.9, None),
    "Small Saphenous Vein": (1.55, None), "Cephalic Vein": (1.55, None), "Basilic Vein": (2.3, None),
    "Dorsal Venous Network of the Hand": (0.64, None), "Straight Sinus": (2.3, None),
    "Facial Vein": (0.97, None), "Superficial Temporal Vein": (0.85, None), "Angular Vein": (0.65, "20491800"),
    "Inferior Alveolar Vein": (0.29, None), "Middle Hepatic Vein": (3.0, None),
    "Great Cerebral Vein": (2.04, "36216783"),
}


def measured_key(name):
    side = next((x for x in ("left", "right") if f"({x}" in name or name.startswith(x.title() + " ")), None)
    base = name.split(" (")[0]
    for x in ("Left ", "Right "):
        base = base.removeprefix(x) if base.removeprefix(x) == "Pulmonary Artery" else base
    return (f"{base}|{side}" if f"{base}|{side}" in MEASURED else base), (base, side)


groups = {}
for e in edges:
    key, vessel = measured_key(e["vessel_name"])
    if key in MEASURED:
        groups.setdefault((key, vessel), []).append(e)
unused = set(MEASURED) - {key for key, _ in groups}
assert not unused, f"no edge matches {sorted(unused)}"
for (key, _), members in groups.items():
    factor = MEASURED[key][0] / max(pt[3] for e in members for pt in e["centerline"])
    for e in members:
        for pt in e["centerline"]:
            pt[3] = r2(pt[3] * factor)
        e["radius_mm"] = r2(e["radius_mm"] * factor)

# ---- round 2, Section E and fetal vessels: the viewer has no paths for these, so every path here is hand-drawn (estimate) ----
# Radii at the junction are from research/research_findings_round2.csv where the name is in network.SOURCED, else estimates.
# Each path runs from the parent vessel outwards; vein paths are reversed so that edges follow the flow. Taper ends are estimates.
def _pieces(eid):
    """The edge called eid, or the pieces it was split into (suffixes A and B), in flow order."""
    return [q for q in edges if q["id"].startswith(eid) and set(q["id"][len(eid):]) <= {"A", "B"}]


def _join(at):
    """at = node id, "<edge id>_SRC|DST|MID", or (vessel name, point) to split that vessel at the point."""
    if isinstance(at, str):
        head, _, side = at.rpartition("_")
        parts = _pieces(head) if side in ("SRC", "DST", "MID") else []
        if parts and side == "SRC":
            return parts[0]["source"]
        if parts and side == "DST":
            return parts[-1]["target"]
        if parts:
            e, mid = parts[0], f"{head}_MIDPOINT"
            split_edge(e["id"], e["centerline"][4][:3], mid, f"{e['vessel_name']} Midpoint", "branch")
            return mid
        return at
    vname, target = at

    def gap(e):
        curve = centripetal_catmull_rom(np.array(e["centerline"], float)[:, :3])
        dist = np.linalg.norm(curve - np.array(target, float), axis=1)
        return dist.min(), curve[dist.argmin()]

    best = min((e for e in edges if e["vessel_name"] == vname), key=lambda e: gap(e)[0])
    point = gap(best)[1]
    for nid in (best["source"], best["target"]):  # reuse a junction that is already there
        if np.linalg.norm(np.array(pos_of[nid]) - point) < 4:
            return nid
    nid = f"J_{sum(q['id'].startswith('J_') for q in nodes) + 1:03d}"
    split_edge(best["id"], target, nid, f"{vname} Branch Point", "branch")
    return nid


def extra(eid, name, at, path, r0, r1, vtype="artery", circuit="systemic", end=None, oxy=None):
    """Add one vessel from junction `at` along `path`. end = existing junction or (vessel, point) at the far end."""
    a = _join(at)
    b = _join(end) if end else f"{eid}_END"
    if not end:
        pos_of[b] = [r2(c) for c in path[-1]]
        nodes.append({"id": b, "label": f"{name}, Distal End", "type": "junction", "region": "branch", "pos": pos_of[b]})
    pts = np.array([pos_of[a]] + list(path[:-1]) + [pos_of[b]], float)
    d = centripetal_catmull_rom(pts)
    arc = np.concatenate([[0.0], np.cumsum(np.linalg.norm(np.diff(d, axis=0), axis=1))])
    cl = [[*(r2(np.interp(t, arc, d[:, c])) for c in range(3)), r2(r0 + (r1 - r0) * t / arc[-1])] for t in np.linspace(0, arc[-1], 9)]
    cl[0][:3], cl[-1][:3] = pos_of[a], pos_of[b]
    if vtype == "vein" and circuit == "systemic":
        a, b, cl = b, a, cl[::-1]
    ln = sum(np.linalg.norm(np.array(cl[j][:3]) - np.array(cl[j - 1][:3])) for j in range(1, len(cl)))
    edges.append({"id": eid, "source": a, "target": b, "vessel_name": name, "circuit": circuit, "vessel_type": vtype,
                  "depth_layer": "deep_visceral", "length_mm": r2(ln), "radius_mm": r2((r0 + r1) / 2),
                  "oxygenated": (vtype == "artery") if oxy is None else oxy, "centerline": cl})


AOT, AOA = "Descending Thoracic Aorta", "Abdominal Aorta, Infrarenal"
# thoracic aorta branches
extra("EXA01", "Bronchial Artery (right)", (AOT, [32, 1320, -28]), [[10, 1318, -22], [-20, 1310, -20], [-45, 1300, -15]], 0.82, 0.5)
extra("EXA02", "Bronchial Artery (left)", (AOT, [31, 1305, -29]), [[36, 1304, -18], [48, 1298, -12]], 0.74, 0.5)
extra("EXA03", "Esophageal Artery", (AOT, [29, 1270, -30]), [[14, 1262, -18], [8, 1240, -14]], 0.71, 0.4)
extra("EXA04", "Pericardial Artery", (AOT, [28, 1245, -30]), [[30, 1240, 0], [34, 1232, 28]], 0.5, 0.3)
extra("EXA05", "Mediastinal Artery", (AOT, [30, 1290, -30]), [[15, 1290, -12], [8, 1292, 4]], 0.5, 0.3)
extra("EXA06", "Superior Phrenic Artery", (AOT, [23, 1160, -30]), [[40, 1158, -20], [60, 1162, -5]], 0.6, 0.4)
# abdominal aorta branches
for k, (sd, g) in enumerate((("left", 1), ("right", -1))):
    extra(f"EXB0{k+1}", f"Inferior Phrenic Artery ({sd})", ("Abdominal Aorta, Celiac Segment", [21, 1130, -30]), [[20 + 20 * g, 1145, -22], [20 + 50 * g, 1158, -10]], 0.9, 0.5)
    extra(f"EXB0{k+3}", f"Middle Suprarenal Artery ({sd})", ("Abdominal Aorta, Celiac to SMA", [19, 1103, -30]), [[18 + 18 * g, 1102, -42], [18 + 30 * g, 1100, -45]], 0.6, 0.4)
    extra(f"EXB0{k+5}", f"Gonadal Artery ({sd})", (AOA, [14, 1040, -30]), [[14 + 15 * g, 1000, -10], [48 * g, 930, 25], [55 * g, 862, 60]], 0.75, 0.5)
    for n, y in enumerate((1045, 1018, 992, 968)):
        x = 4 + 11 * (y - 945) / 113
        extra(f"EXL{sd[0].upper()}{n+1}", f"Lumbar Artery, L{n+1} ({sd})", (AOA, [x, y, -28]), [[x + 14 * g, y, -48], [x + 34 * g, y - 4, -60], [x + 60 * g, y - 8, -55]], 1.35, 0.8)
extra("EXB07", "Cystic Artery", ("Common Hepatic Artery", [-18, 1105, 10]), [[-35, 1092, 25], [-55, 1085, 35]], 0.96, 0.6)
extra("EXB08", "Median Sacral Artery", ("Abdominal Aorta, Distal", [1, 910, -21]), [[0, 870, -45], [0, 830, -75], [0, 795, -80]], 0.99, 0.6)
extra("EXB09", "Inferior Pancreaticoduodenal Artery", ("Superior Mesenteric Artery", [13, 1055, -8]), [[-12, 1048, -4], [-35, 1062, 2]], 0.67, 0.5)
extra("EXB10", "Dorsal Pancreatic Artery", ("Splenic Artery", [55, 1112, -22]), [[52, 1095, -16], [40, 1078, -10]], 1.03, 0.6)
# head, neck and chest wall
for sd, g, c in (("left", 1, "L"), ("right", -1, "R")):
    m = lambda pts: [[q[0] * g, q[1], q[2]] for q in pts]
    at = lambda v, q: (f"{v} ({sd})", [q[0] * g, q[1], q[2]])
    extra(f"EXH{c}1", f"Ophthalmic Artery ({sd})", at("Internal Carotid Artery", [13, 1606, 29]), m([[14, 1618, 48], [20, 1628, 70], [24, 1634, 86]]), 0.91 if c == "R" else 0.88, 0.6)
    extra(f"EXH{c}2", f"Internal Thoracic Artery ({sd})", (f"{sd.title()} Subclavian Artery", [58 * g, 1420, 4]), m([[40, 1390, 48], [25, 1320, 72], [24, 1240, 88], [28, 1175, 92]]), 1.10 if c == "R" else 1.07, 0.8)
    # legs
    extra(f"EXG{c}1", f"Lateral Circumflex Femoral Artery ({sd})", ("Profunda Femoris Artery", [82 * g, 780, 8]), m([[105, 775, 22], [120, 740, 25], [125, 680, 22]]), 1.72, 1.0)
    extra(f"EXG{c}2", f"Descending Genicular Artery ({sd})", at("Superficial Femoral Artery", [84, 620, 0]), m([[66, 590, 0], [62, 540, 4], [66, 500, 8]]), 0.89, 0.6)
    extra(f"EXG{c}3", f"Superior Lateral Genicular Artery ({sd})", at("Popliteal Artery", [92, 490, -22]), m([[115, 495, -20], [130, 490, 0], [125, 475, 15]]), 1.0, 0.6)
    extra(f"EXG{c}4", f"Medial Plantar Artery ({sd})", f"PTA_END_{c}", m([[78, 40, -5], [75, 28, 35], [78, 22, 70]]), 0.75, 0.5)
    extra(f"EXG{c}5", f"Lateral Plantar Artery ({sd})", f"PTA_END_{c}", m([[95, 35, -10], [118, 22, 30], [122, 18, 60]]), 0.85, 0.7)
    extra(f"EXG{c}6", f"Plantar Arch ({sd})", f"EXG{c}5_END", m([[110, 18, 75], [95, 18, 80], [85, 20, 78]]), 0.8, 0.7)
    extra(f"EXG{c}7", f"Arcuate Artery of the Foot ({sd})", f"DPA_FOOT_END_{c}", m([[105, 46, 80], [118, 40, 78], [128, 34, 72]]), 0.7, 0.5)
    extra(f"EXG{c}8", f"Plantar Digital Artery, Great Toe ({sd})", f"EXG{c}6_END", m([[80, 14, 105], [76, 12, 140]]), 0.74, 0.5)
    extra(f"EXG{c}9", f"Plantar Digital Artery, Second Toe ({sd})", f"EXG{c}6_END", m([[90, 14, 108], [92, 12, 135]]), 0.61, 0.4)

    # trunk, head and limb veins (path drawn from the draining vein outwards)
    V = "vein"
    bcv, iiv = f"Brachiocephalic Vein ({sd})", f"Internal Iliac Vein ({sd})"
    extra(f"EVM{c}1", f"Mediastinal Vein ({sd})", (bcv, [-2, 1412, 35] if c == "L" else [-28, 1416, 28]), m([[6, 1385, 40], [10, 1355, 48]]), 0.95 if c == "L" else 1.02, 0.6, V)
    extra(f"EVM{c}2", f"Internal Thoracic Vein ({sd})", (bcv, [15, 1418, 30] if c == "L" else [-31, 1424, 24]), m([[28, 1390, 46], [20, 1320, 74], [19, 1240, 90], [23, 1175, 94]]), 1.35, 0.8, V)
    extra(f"EVA{c}1", f"Subscapular Vein ({sd})", at("Axillary Vein", [184, 1352, 31]), m([[180, 1328, 5], [172, 1310, -22], [160, 1298, -40]]), 2.0, 1.4, V)
    extra(f"EVA{c}2", f"Palmar Venous Arch ({sd})", f"VUV{c}1_SRC", m([[268, 820, 36], [285, 815, 32]]), 0.8, 0.7, V, end=f"VRV{c}1_SRC")
    extra(f"EVA{c}3", f"Palmar Digital Vein ({sd})", f"EVA{c}2_MID", m([[280, 780, 32], [284, 735, 30]]), 0.36, 0.3, V)
    extra(f"EVL{c}1", f"Lateral Circumflex Femoral Vein ({sd})", at("Femoral Vein", [58, 780, -14]), m([[108, 770, 18], [124, 735, 20], [129, 680, 18]]), 1.54, 1.0, V)
    extra(f"EVL{c}2", f"Fibular Vein ({sd})", at("Posterior Tibial Veins", [103, 340, -40]), m([[112, 280, -36], [122, 180, -32], [124, 92, -30]]), 1.72, 1.1, V)
    extra(f"EVP{c}1", f"Superior Gluteal Vein ({sd})", (iiv, [34 * g, 860, -48]), m([[55, 885, -75], [85, 895, -90], [105, 890, -85]]), 2.82, 1.8, V)
    extra(f"EVP{c}2", f"Inferior Gluteal Vein ({sd})", (iiv, [42 * g, 840, -63]), m([[62, 820, -88], [78, 790, -92], [85, 750, -80]]), 2.98, 1.8, V)
    extra(f"EVP{c}3", f"Lateral Sacral Vein ({sd})", (iiv, [30 * g, 868, -38]), m([[16, 850, -62], [14, 820, -78]]), 1.5, 1.0, V)
    extra(f"EVP{c}4", f"Internal Pudendal Vein ({sd})", (iiv, [46 * g, 825, -72]), m([[45, 792, -60], [30, 782, -25], [15, 790, 15]]), 1.5, 1.0, V)
    extra(f"EVP{c}5", f"Obturator Vein ({sd})", (iiv, [38 * g, 850, -55]), m([[52, 830, -25], [48, 805, 5], [52, 775, 15]]), 1.49, 1.0, V)
    extra(f"EVF{c}1", f"Medial Plantar Vein ({sd})", f"VPT{c}1_SRC", m([[75, 40, -8], [72, 28, 33], [75, 22, 68]]), 1.69, 1.0, V)
    extra(f"EVF{c}2", f"Lateral Plantar Vein ({sd})", f"VPT{c}1_SRC", m([[98, 35, -13], [121, 22, 28], [125, 18, 58]]), 1.69, 1.0, V)
    extra(f"EVF{c}3", f"Plantar Venous Arch ({sd})", f"EVF{c}2_SRC", m([[112, 17, 76], [94, 17, 82], [80, 20, 80]]), 1.0, 0.8, V)
    extra(f"EVF{c}4", f"Plantar Digital Vein ({sd})", f"EVF{c}3_SRC", m([[78, 13, 110], [74, 11, 140]]), 0.4, 0.3, V)
    extra(f"EVF{c}5", f"Dorsal Venous Arch of the Foot ({sd})", f"VGS{c}1_SRC", m([[85, 52, 45], [105, 48, 60], [122, 40, 62]]), 1.2, 1.0, V)

# unpaired or one-sided veins and sinuses
extra("EVT01", "Esophageal Vein", ("Azygos Vein", [-24, 1240, -36]), [[-4, 1240, -20], [8, 1215, -14]], 1.0, 0.6, "vein")
extra("EVT02", "Left Superior Intercostal Vein", ("Brachiocephalic Vein (left)", [20, 1427, 20]), [[36, 1412, -20], [30, 1385, -48], [62, 1378, -55]], 1.5, 0.9, "vein")
extra("EVT03", "Inferior Phrenic Vein (right)", ("Suprahepatic Inferior Vena Cava", [-24, 1175, 10]), [[-45, 1170, 8], [-70, 1168, 0]], 1.0, 0.6, "vein")
extra("EVT04", "Inferior Phrenic Vein (left)", ("Suprahepatic Inferior Vena Cava", [-23, 1185, 15]), [[10, 1172, 0], [55, 1165, -8]], 1.0, 0.6, "vein")
extra("EVT05", "Adrenal Vein (left)", ("Renal Vein (left)", [20, 1061, -28]), [[28, 1080, -34], [38, 1098, -44]], 2.5, 1.5, "vein")
extra("EVT06", "Adrenal Vein (right)", ("Renal Segment of the Inferior Vena Cava", [-22, 1095, -28]), [[-30, 1100, -40], [-38, 1100, -46]], 1.75, 1.2, "vein")
extra("EVS01", "Inferior Sagittal Sinus", "VHSTR1_SRC", [[0, 1678, -8], [0, 1680, 25], [0, 1668, 52]], 0.61, 0.5, "vein")
extra("EVS02", "Occipital Sinus", "VHSTR1_DST", [[0, 1645, -90], [0, 1615, -72], [0, 1592, -40]], 0.54, 0.4, "vein")

# fetal shunts and umbilical vessels: circuit "fetal", left out of the adult flow model; edges follow fetal blood flow
extra("FET01", "Ductus Arteriosus", ("Pulmonary Artery (left)", [30, 1335, 8]), [[34, 1355, -4]], 1.75, 1.75, "artery", "fetal", end=("Aortic Arch, Distal", [36, 1381, -10]), oxy=False)
for k, (sd, g, c) in enumerate((("left", 1, "L"), ("right", -1, "R"))):
    extra(f"FET0{k+2}", f"Umbilical Artery ({sd})", ("Internal Iliac Artery", [42 * g, 838, -32]), [[30 * g, 840, 20], [22 * g, 890, 75], [8 * g, 950, 102], [0, 985, 108]], 1.25, 1.25, "artery", "fetal", oxy=False)
extra("FET04", "Umbilical Vein", "VPV05_DST", [[-4, 1060, 70], [0, 1020, 100], [2, 985, 112]], 3.8, 3.8, "vein", "fetal", oxy=True)
e = edges[-1]; e["source"], e["target"], e["centerline"] = e["target"], e["source"], e["centerline"][::-1]
extra("FET05", "Ductus Venosus", "VPV05_DST", [[-18, 1105, 14]], 1.25, 1.25, "vein", "fetal", end=("Suprahepatic Inferior Vena Cava", [-26, 1145, -6]), oxy=True)
extra("FET06", "Foramen Ovale", "CH_RA", [[-6, 1280, 20]], 2.53, 2.53, "vein", "fetal", end="CH_LA", oxy=True)

out = {"directed": True,
       "metadata": {"system": "Systemic arteries and veins (aorta and branches, caval, portal, hepatic, deep cerebral and cardiac veins) and the pulmonary trunk, arteries and veins, edges directed with blood flow", "units": "mm, mL/s",
                    "coordinate_space": "world_mm",
                    "source": "path from anatomy-part1.js AP spline; root, ascending, arch and coronary radii from Xu 2023 (doi 10.17106/jbr.37.162); vein radii are sourced where noted in the README and otherwise estimates; descending thoracic and abdominal aorta from Hager 2002 and Ezenwugo 2020, arch branch origins from Chassin-Trubert 2020, other findings from research/research_findings.md; remaining radii are estimates",
                    "length_notes": "Path lengths follow the viewer splines and are not rescaled. Literature lengths are visualised CT segments (lower bounds): left anterior descending 65 and 112 mm against 150.0 mm here, circumflex 45 and 80 against 141.6, right coronary 58 and 116 against 178.6 (PMIDs 9207507, 11104739; research_findings.csv). No adult length was found for the common or external iliac arteries or veins, the great cardiac vein (second source) or the ascending aorta.",
                    "references": ["10.17106/jbr.37.162", "10.1002/jhbp.70120", "10.1067/mtc.2002.122310", "10.4103/njcp.njcp_33_19", "10.1177/1526602820931787", "10.1371/journal.pone.0126646", "10.1016/j.ejrad.2018.01.014", "10.1016/j.acra.2006.11.004", "10.1080/00015458.2022.2092962"]},
       "nodes": nodes, "edges": edges}
dest = Path(__file__).parent / "data" / "aorta_centerline.json"
dest.write_text(json.dumps(out, indent=1))
print(f"{len(nodes)} nodes, {len(edges)} edges, total length {sum(e['length_mm'] for e in edges):.0f} mm -> {dest}")
for e in edges:
    print(f"{e['id']} {e['vessel_name']:<36} {e['length_mm']:>6.1f} mm  r {e['centerline'][0][3]}->{e['centerline'][-1][3]}")
