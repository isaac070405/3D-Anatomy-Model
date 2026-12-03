import * as THREE from 'three';

const DEFAULT_COLORS = {
  artery_oxy: 0xd9383a,     // Systemic arterial / Pulmonary venous
  vein_deoxy: 0x2b6cb0,     // Systemic venous / Pulmonary arterial
  portal_vein: 0x7b4b94,    // Hepatic portal system
  junction: 0x9e3b3b
};

function createTaperedTubeGeometry(centerline, tubularSegments = 48, radialSegments = 16) {
  const controlPoints = centerline.map((pt) => new THREE.Vector3(pt[0], pt[1], pt[2]));
  const controlRadii = centerline.map((pt) => pt[3]);

  const curve = new THREE.CatmullRomCurve3(controlPoints, false, 'centripetal', 0.5);
  const frames = curve.computeFrenetFrames(tubularSegments, false);

  const vertices = [];
  const normals = [];
  const uvs = [];
  const indices = [];

  const vertex = new THREE.Vector3();
  const normal = new THREE.Vector3();

  const sampleRadius = (t) => {
    const scaled = t * (controlRadii.length - 1);
    const i0 = Math.floor(scaled);
    const i1 = Math.min(controlRadii.length - 1, i0 + 1);
    const frac = scaled - i0;
    return controlRadii[i0] * (1 - frac) + controlRadii[i1] * frac;
  };

  for (let i = 0; i <= tubularSegments; i++) {
    const u = i / tubularSegments;
    const P = curve.getPointAt(u);
    const N = frames.normals[i];
    const B = frames.binormals[i];
    const r = sampleRadius(u);

    for (let j = 0; j <= radialSegments; j++) {
      const v = (j / radialSegments) * Math.PI * 2;
      const sin = Math.sin(v);
      const cos = -Math.cos(v);

      normal.x = cos * N.x + sin * B.x;
      normal.y = cos * N.y + sin * B.y;
      normal.z = cos * N.z + sin * B.z;
      normal.normalize();

      vertex.x = P.x + r * normal.x;
      vertex.y = P.y + r * normal.y;
      vertex.z = P.z + r * normal.z;

      vertices.push(vertex.x, vertex.y, vertex.z);
      normals.push(normal.x, normal.y, normal.z);
      uvs.push(u, j / radialSegments);
    }
  }

  for (let j = 1; j <= tubularSegments; j++) {
    for (let i = 1; i <= radialSegments; i++) {
      const a = (radialSegments + 1) * (j - 1) + (i - 1);
      const b = (radialSegments + 1) * j + (i - 1);
      const c = (radialSegments + 1) * j + i;
      const d = (radialSegments + 1) * (j - 1) + i;

      indices.push(a, b, d);
      indices.push(b, c, d);
    }
  }

  const geometry = new THREE.BufferGeometry();
  geometry.setIndex(indices);
  geometry.setAttribute('position', new THREE.Float32BufferAttribute(vertices, 3));
  geometry.setAttribute('normal', new THREE.Float32BufferAttribute(normals, 3));
  geometry.setAttribute('uv', new THREE.Float32BufferAttribute(uvs, 2));
  geometry.computeBoundingSphere();

  return { geometry, curve, controlRadii };
}

export class VascularNetworkManager {
  constructor(options = {}) {
    this.scale = options.scale ?? 0.001;
    this.tubularSegments = options.tubularSegments ?? 48;
    this.radialSegments = options.radialSegments ?? 16;

    this.rootGroup = new THREE.Group();
    this.rootGroup.name = 'CardiovascularSystem';

    this.vesselsGroup = new THREE.Group();
    this.vesselsGroup.name = 'VesselTubes';

    this.capsGroup = new THREE.Group();
    this.capsGroup.name = 'CrossSectionLumenCaps';

    this.rootGroup.add(this.vesselsGroup);
    this.rootGroup.add(this.capsGroup);

    this.vesselRecords = [];
    this.nodesMap = new Map();
    this.activeClipPlane = null;
    this.capGeometry = new THREE.CircleGeometry(1, 32);
  }

  async load(source) {
    const data = typeof source === 'string' ? await (await fetch(source)).json() : source;

    this.clear();

    for (const node of data.nodes) {
      this.nodesMap.set(node.id, {
        ...node,
        worldPos: new THREE.Vector3(...node.pos).multiplyScalar(this.scale)
      });
    }

    for (const edge of data.edges) {
      this._buildVesselEdge(edge);
    }

    return this.rootGroup;
  }

  _resolveVesselColor(edge) {
    if (edge.vessel_type === 'portal_vein' || edge.circuit === 'hepatic_portal') {
      return DEFAULT_COLORS.portal_vein;
    }
    return edge.oxygenated ? DEFAULT_COLORS.artery_oxy : DEFAULT_COLORS.vein_deoxy;
  }

  _buildVesselEdge(edge) {
    const scaledCenterline = edge.centerline.map(([x, y, z, r]) => [
      x * this.scale,
      y * this.scale,
      z * this.scale,
      r * this.scale
    ]);

    const { geometry, curve, controlRadii } = createTaperedTubeGeometry(
      scaledCenterline,
      this.tubularSegments,
      this.radialSegments
    );

    const baseColor = this._resolveVesselColor(edge);

    const material = new THREE.MeshPhysicalMaterial({
      color: baseColor,
      roughness: 0.38,
      metalness: 0.05,
      clearcoat: 0.25,
      side: THREE.DoubleSide,
      clipShadows: true
    });

    const mesh = new THREE.Mesh(geometry, material);
    mesh.name = edge.vessel_name;
    mesh.userData = {
      id: edge.id,
      vessel_name: edge.vessel_name,
      circuit: edge.circuit,
      vessel_type: edge.vessel_type,
      depth_layer: edge.depth_layer,
      oxygenated: edge.oxygenated,
      length_mm: edge.length_mm,
      radius_mm: edge.radius_mm,
      source: this.nodesMap.get(edge.source),
      target: this.nodesMap.get(edge.target)
    };

    const denseSamples = 96;
    const sampledPoints = [];
    const sampledRadii = [];
    for (let i = 0; i <= denseSamples; i++) {
      const t = i / denseSamples;
      sampledPoints.push(curve.getPointAt(t));

      const scaled = t * (controlRadii.length - 1);
      const i0 = Math.floor(scaled);
      const i1 = Math.min(controlRadii.length - 1, i0 + 1);
      const frac = scaled - i0;
      sampledRadii.push(controlRadii[i0] * (1 - frac) + controlRadii[i1] * frac);
    }

    this.vesselsGroup.add(mesh);
    this.vesselRecords.push({
      edge,
      mesh,
      material,
      baseColor,
      sampledPoints,
      sampledRadii
    });
  }

  setLayerVisibility({
    showArteries = true,
    showVeins = true,
    showPortal = true,
    showSuperficial = true,
    showDeep = true
  } = {}) {
    for (const rec of this.vesselRecords) {
      const { vessel_type, depth_layer } = rec.edge;

      const typeMatch =
        (vessel_type === 'artery' && showArteries) ||
        (vessel_type === 'vein' && showVeins) ||
        (vessel_type === 'portal_vein' && showPortal);

      const depthMatch =
        (depth_layer === 'superficial' && showSuperficial) ||
        (depth_layer !== 'superficial' && showDeep);

      rec.mesh.visible = Boolean(typeMatch && depthMatch);
    }

    if (this.activeClipPlane) {
      this._rebuildSliceCaps(this.activeClipPlane);
    }
  }

  setAnatomicalSlice(planeType, positionWorld = 0, invert = false) {
    if (!planeType) {
      this.activeClipPlane = null;
      for (const rec of this.vesselRecords) {
        rec.material.clippingPlanes = null;
      }
      this._clearSliceCaps();
      return null;
    }

    const normal = new THREE.Vector3();
    if (planeType === 'transverse') normal.set(0, invert ? 1 : -1, 0);
    if (planeType === 'coronal')    normal.set(0, 0, invert ? 1 : -1);
    if (planeType === 'sagittal')   normal.set(invert ? 1 : -1, 0, 0);

    const constant = invert ? -positionWorld : positionWorld;
    const plane = new THREE.Plane(normal, constant);
    this.activeClipPlane = plane;

    for (const rec of this.vesselRecords) {
      rec.material.clippingPlanes = [plane];
    }

    this._rebuildSliceCaps(plane);
    return plane;
  }

  _rebuildSliceCaps(plane) {
    this._clearSliceCaps();
    const planeNormal = plane.normal;
    const zAxis = new THREE.Vector3(0, 0, 1);

    for (const rec of this.vesselRecords) {
      if (!rec.mesh.visible) continue;

      const pts = rec.sampledPoints;
      const radii = rec.sampledRadii;

      for (let i = 0; i < pts.length - 1; i++) {
        const p0 = pts[i];
        const p1 = pts[i + 1];
        const d0 = plane.distanceToPoint(p0);
        const d1 = plane.distanceToPoint(p1);

        if ((d0 <= 0 && d1 > 0) || (d0 >= 0 && d1 < 0)) {
          const t = Math.abs(d0) / (Math.abs(d0) + Math.abs(d1));
          const hitPos = new THREE.Vector3().lerpVectors(p0, p1, t);
          const radius = THREE.MathUtils.lerp(radii[i], radii[i + 1], t);

          const tangent = new THREE.Vector3().subVectors(p1, p0).normalize();
          const cosTheta = Math.max(0.25, Math.abs(tangent.dot(planeNormal)));

          const majorDir = tangent
            .clone()
            .sub(planeNormal.clone().multiplyScalar(tangent.dot(planeNormal)));

          const capMat = new THREE.MeshBasicMaterial({
            color: new THREE.Color(rec.baseColor).offsetHSL(0, 0.08, 0.08),
            side: THREE.DoubleSide
          });

          const capMesh = new THREE.Mesh(this.capGeometry, capMat);
          capMesh.position.copy(hitPos).addScaledVector(planeNormal, 0.05 * this.scale);

          const alignQuat = new THREE.Quaternion().setFromUnitVectors(zAxis, planeNormal);
          capMesh.quaternion.copy(alignQuat);

          if (majorDir.lengthSq() > 1e-6) {
            majorDir.normalize();
            const localX = new THREE.Vector3(1, 0, 0).applyQuaternion(alignQuat);
            const angle = Math.atan2(
              new THREE.Vector3().crossVectors(localX, majorDir).dot(planeNormal),
              localX.dot(majorDir)
            );
            capMesh.rotateZ(angle);
          }

          capMesh.scale.set(radius / cosTheta, radius, 1);
          this.capsGroup.add(capMesh);
        }
      }
    }
  }

  _clearSliceCaps() {
    while (this.capsGroup.children.length > 0) {
      const child = this.capsGroup.children.pop();
      child.material.dispose();
    }
  }

  highlightVessel(vesselId) {
    for (const rec of this.vesselRecords) {
      const isSelected = rec.edge.id === vesselId;
      rec.material.emissive.setHex(isSelected ? rec.baseColor : 0x000000);
      rec.material.emissiveIntensity = isSelected ? 0.45 : 0.0;
    }
  }

  clear() {
    this._clearSliceCaps();
    while (this.vesselsGroup.children.length > 0) {
      const child = this.vesselsGroup.children.pop();
      child.geometry.dispose();
      child.material.dispose();
    }
    this.vesselRecords = [];
    this.nodesMap.clear();
  }
}
