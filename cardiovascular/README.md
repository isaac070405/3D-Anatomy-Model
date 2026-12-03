# Cardiovascular System: Procedural 3D Vascular Network

A graph-driven cardiovascular module for **3D Anatomy Model** (`isaac070405.github.io/3D-Anatomy-Model`). Vessels are stored as a directed graph (`nodes` + `edges`) with 4D centerlines (`[x, y, z, radius_mm]`). The viewer builds tapered tubes, layer peeling, flow-path tracing and solid lumen cross-sections on transverse, coronal and sagittal planes.

## Files

| File | Role |
| :--- | :--- |
| `export_vascular_graph.py` | Blender (bpy) exporter, curves to JSON |
| `data/vascular_network.json` | Sample graph (aorta to left kidney to IVC) |
| `VascularNetworkLoader.js` | Three.js module (`VascularNetworkManager`) |
| `viewer-integration-snippet.js` | Wiring example for the viewer |

## Architecture

```text
Blender Curves (Bezier / NURBS + Alt+S radii)
       |
       v  export_vascular_graph.py (bpy)
vascular_network.json  (Directed Graph + 4D Centerlines)
       |
       v  VascularNetworkLoader.js (Three.js)
  1. Tapered tube BufferGeometry
  2. Layer peeling (artery / vein / portal)
  3. Anatomical plane slicing + lumen caps
  4. Raycast inspection and graph pathfinding
```

## Data schema (`vascular_network.json`)

`source` to `target` follows the direction of blood flow. Coordinates are world millimetres.

| Field | Scope | Description |
| :--- | :--- | :--- |
| `nodes[].type` | Node | `"chamber"`, `"junction"`, `"bifurcation"` or `"capillary_bed"`. |
| `nodes[].pos` | Node | `[x, y, z]` in mm, aligned to the skeletal/organ origin. |
| `edges[].circuit` | Edge | `"systemic"`, `"pulmonary"` or `"hepatic_portal"`. |
| `edges[].vessel_type` | Edge | `"artery"`, `"vein"` or `"portal_vein"`. |
| `edges[].depth_layer` | Edge | `"superficial"` or `"deep_visceral"`, used for peeling. |
| `edges[].oxygenated` | Edge | Drives colour. True for systemic arteries and pulmonary veins, false for systemic veins and pulmonary arteries. |
| `edges[].centerline` | Edge | `[x, y, z, radius_mm]` control points for spline interpolation and slice intersection. |

## Authoring in Blender

1. Model Bezier or NURBS curves in the same coordinate space and origin as the skeletal and visceral meshes.
2. Draw curves in flow direction (heart to organs for arteries, organs to heart for veins). Use Edit Mode, Segments, Switch Direction to reverse.
3. Set taper with `Alt + S` (Set Curve Radius) on control points in Edit Mode.
4. Optional: place Empty objects named `NODE_<Name>` (e.g. `NODE_Left_Ventricle`, `NODE_CAP_Left_Kidney`) within 1.5 mm of curve endpoints to name junctions as chambers or capillary beds.
5. Optional: add custom properties (`vessel_name`, `circuit`, `vessel_type`, `depth_layer`, `oxygenated`) on a curve to override name-based inference.

Run: open the Scripting workspace, load `export_vascular_graph.py`, check `SCALE_TO_MM` (1000.0 for metre scenes, 1.0 for mm scenes) and `SNAP_TOLERANCE_MM` (1.5), select the curves (none selected exports all visible curves), then Run Script.

## Three.js integration

```javascript
import { VascularNetworkManager } from './VascularNetworkLoader.js';

renderer.localClippingEnabled = true; // required for plane clipping

const vascular = new VascularNetworkManager({ scale: 0.001, tubularSegments: 48, radialSegments: 16 });
scene.add(await vascular.load('./data/vascular_network.json'));
```

Layer peeling:

```javascript
vascular.setLayerVisibility({ showArteries: true, showVeins: true, showPortal: true, showSuperficial: false, showDeep: true });
```

Slicing clips the tubes and adds elliptic lumen caps (semi-axes `r / cos(theta)` and `r`) so oblique cuts look sealed:

```javascript
vascular.setAnatomicalSlice('transverse', 0.965, false); // 'transverse' (Y), 'coronal' (Z), 'sagittal' (X)
vascular.setAnatomicalSlice(null);                       // clear
```

Raycast inspection (`mesh.userData` holds the vessel attributes):

```javascript
const hits = raycaster.intersectObjects(vascular.vesselsGroup.children);
if (hits.length) {
  const v = hits[0].object.userData;
  vascular.highlightVessel(v.id);
  console.log(v.vessel_name, v.circuit, `${v.radius_mm} mm`);
}
```

## Sources

| Source | Used for |
| :--- | :--- |
| Xu et al. 2023, J Biorheol 37(2):162-169, [10.17106/jbr.37.162](https://doi.org/10.17106/jbr.37.162) | Aortic root, ascending and arch radii (annulus D 22.0, ascending D 25.4, distal arch D 21.3 mm), coronary ostia (15 mm above annulus, D 4.5 left, 4.0 right), reference lengths (annulus to brachiocephalic 49.6 mm, arch 102.3 mm). |
| Muro, Nimura and Akita 2026, J Hepatobiliary Pancreat Sci 33(8):596-604, [10.1002/jhbp.70120](https://doi.org/10.1002/jhbp.70120) | Celiac trunk and SMA branching. Adachi Type I (Form 1, 55.6% of 252 cadavers): celiac trunk gives the common hepatic, splenic and left gastric arteries, and the SMA arises separately. Build this as the default topology. |

Descending and abdominal aortic radii, all branch radii (arch and visceral), and the sinus bulge (15.0 mm) are estimates with no source yet. Visceral branches (celiac Adachi Type I, SMA, renals, IMA) are in `data/aorta_centerline.json` as edges `ABD01` to `ABD08`; paths follow the viewer and end at the viewer kidney hilum. Upper-limb arteries are edges `ARL01` to `ARL10` (left) and `ARR01` to `ARR10` (right, x-mirrored): axillary, brachial, radial, ulnar, interosseous and both palmar arches. Their radii are estimates. Recurrent, collateral and digital branches are not modelled.
