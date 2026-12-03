// Graph-driven vascular network: tapered tubes built at load time from cardiovascular/data/vascular_network.json (directed graph, 4D centerlines in mm).
// It is a separate system, off by default, so it does not replace the hand-built arteries and veins in the circulatory system.
import { THREE, model, SYS, G } from './anatomy-part1.js';
import { VascularNetworkManager } from './cardiovascular/VascularNetworkLoader.js';

const DATA = './cardiovascular/data/vascular_network.json';
try {
  const data = await (await fetch(DATA)).json();
  const net = new VascularNetworkManager({ scale: 0.001 });   // the model is in metres, the data in millimetres
  const root = await net.load(data);
  const g = new THREE.Group(); g.name = 'vascular_network'; g.visible = false; G.vascular_network = g; model.add(g); g.add(root);
  for (const rec of net.vesselRecords) { Object.assign(rec.mesh.userData, { label: rec.edge.vessel_name, sys: 'vascular_network' }); rec.mesh.castShadow = false; }
  SYS.push({ k: 'vascular_network', name: 'Vascular network (graph)', color: '#d9383a', on: false,
    blurb: 'A vessel network built from a directed graph of nodes and edges. Each vessel is a tube along a centerline with its own radius at every point, so it tapers from trunk to branch. Red vessels carry oxygenated blood, blue vessels deoxygenated blood, purple vessels the hepatic portal blood. The sample covers the aorta from the left ventricle to the left renal artery, and the left renal vein and inferior vena cava back to the right atrium.',
    parts: ['#Vessels', ...net.vesselRecords.map(r => r.edge.vessel_name)] });
} catch (e) { console.warn('Vascular network not loaded:', e); }
