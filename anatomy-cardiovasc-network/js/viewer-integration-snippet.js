import * as THREE from 'three';
import { VascularNetworkManager } from './VascularNetworkLoader.js';

renderer.localClippingEnabled = true;

const vascular = new VascularNetworkManager({ scale: 0.001 });
const vascularGroup = await vascular.load('./data/vascular_network.json');
scene.add(vascularGroup);

vascular.setLayerVisibility({
  showArteries: true,
  showVeins: true,
  showPortal: true,
  showSuperficial: false,
  showDeep: true
});

vascular.setAnatomicalSlice('transverse', 0.965);
