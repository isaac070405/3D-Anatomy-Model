// Close-up models that exist only on the Close-ups page: a bisected eye, a coronal section of the ear, and a block section of the placenta.
// Each one sits in a hidden group beside the figure, like the single tooth, so it never shows in the main model, the layers or the explode view.
// Every label starts with "Magnified" so the tools that skip enlarged models skip these too.
//   Eye: pole on +y while building, then the whole eye turns so the cornea faces right on screen. Cut plane z = 0, kept half z <= 0.
//   Ear: lateral is -x (the figure's right ear), up is +y, the cut plane is z = 0 and the camera looks from +z.
//   Placenta: block section, maternal side at the bottom, fetal side on top, cut plane z = 0.
import { THREE, V, G, M, reg, model } from './anatomy-part1.js';

const B0 = [-0.44, 1.3, 0.0], DS = THREE.DoubleSide, PI = Math.PI;
let seed = 11; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;   // seeded, so every load looks the same

const solid = (name, c, rough = 0.5, glow = 0) => { const m = M(name, c, rough, { side: DS }); if (glow) { m.emissive = m.color.clone(); m.emissiveIntensity = glow; } return m; };
const glass = (name, c, op, glow = 0) => { const m = M(name, c, 0.35, { side: DS, transparent: true, opacity: op, depthWrite: false }); if (glow) { m.emissive = m.color.clone(); m.emissiveIntensity = glow; } return m; };

// one Group per focus, filled from the meshes registered while `build` runs
function focus(sys, gname, build, parent) {
  const n0 = G[sys].children.length;
  try { build(); } catch (e) { console.error('close-up model ' + gname + ' failed to build', e); }   // a failure here must not stop the main model from loading
  const g = new THREE.Group(); g.name = gname; g.visible = false; g.position.set(...B0);
  G[sys].children.slice(n0).forEach(o => g.add(o)); (parent || G[sys]).add(g);
  return g;
}
const mkAdd = (sys, prefix) => (name, label, geo, mt, pos = [0, 0, 0], o = {}) => {
  const m = new THREE.Mesh(geo, mt); m.position.set(...pos); if (o.rot) m.rotation.set(...o.rot); if (o.scale) m.scale.set(...o.scale);
  return reg(sys, name, m, { label: prefix + ': ' + label });
};
const tubeGeo = (pts, r, seg = 0, rad = 8) => new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts.map(p => p.isVector3 ? p : V(...p))), seg || Math.max(12, pts.length * 8), r, rad, false);
// a straight rod between two points (a tube with a taper)
const rod = (a, b, r0, r1 = r0, rad = 8) => { const A = V(...a), B = V(...b), d = B.clone().sub(A), g = new THREE.CylinderGeometry(r1, r0, d.length(), rad, 1);
  g.applyMatrix4(new THREE.Matrix4().compose(A.clone().add(B).multiplyScalar(0.5), new THREE.Quaternion().setFromUnitVectors(V(0, 1, 0), d.normalize()), V(1, 1, 1))); return g; };
const merge = list => {
  let nv = 0; const pos = [], nor = [], idx = [];
  list.forEach(g => { const p = g.attributes.position.array, n = g.attributes.normal.array, ix = g.index.array;
    for (let i = 0; i < p.length; i++) { pos.push(p[i]); nor.push(n[i]); } for (let i = 0; i < ix.length; i++) idx.push(ix[i] + nv); nv += p.length / 3; g.dispose(); });
  const o = new THREE.BufferGeometry(); o.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); o.setAttribute('normal', new THREE.Float32BufferAttribute(nor, 3)); o.setIndex(idx); return o;
};
// a closed outline given as [radius, height] points, turned half way round the y axis (z <= 0 kept), with flat faces on the cut plane
function halfSolid(poly, thin = false) {
  const prof = poly.map(([r, y]) => new THREE.Vector2(r, y)); prof.push(prof[0].clone());
  const lathe = new THREE.LatheGeometry(prof, 40, PI / 2, PI);
  const sh = new THREE.Shape(poly.map(([r, y]) => new THREE.Vector2(r, y))), cap = new THREE.ShapeGeometry(sh), capL = cap.clone(); capL.scale(-1, 1, 1);
  return [lathe, cap, capL];
}
const halfMesh = (poly, mt) => { const [l, c, c2] = halfSolid(poly); return [new THREE.Mesh(l, mt), new THREE.Mesh(c, mt), new THREE.Mesh(c2, mt)]; };
const arcPts = (cy, R, a0, a1, n = 18) => Array.from({ length: n + 1 }, (_, i) => { const a = a0 + (a1 - a0) * i / n; return [R * Math.sin(a), cy + R * Math.cos(a)]; });
// a thick shell of a sphere (or a cap) between radius rIn and rOut, from angle a0 to a1 measured from the +y pole
const shellPoly = (cy, rOut, rIn, a0, a1) => [...arcPts(cy, rOut, a0, a1), ...arcPts(cy, rIn, a0, a1).reverse()];

// ═════════════════════════ EYE ═════════════════════════
const eyeG = focus('senses', 'magnified_eye', () => {
  const add = mkAdd('senses', 'Magnified eye'), rotG = new THREE.Group();   // the eye is built with its axis on +y, then turned onto +x at the end
  const part = (name, label, mesh3, mt) => mesh3.forEach((m, i) => { m.userData.label = 'Magnified eye: ' + label; m.userData.sys = 'senses'; m.name = name + (i ? '_cut' + i : ''); G.senses.add(m); });
  const Rs = 0.036, Rc = 0.0234, yc = 0.01584, ths = 0.5074, thc = 0.8451;
  const mat = {
    sclera: solid('sclera', 0xf2eee6, 0.5, 0.35), cornea: glass('cornea', 0xcfe7f0, 0.5, 0.2), choroid: solid('choroid', 0x6b4636, 0.6, 0.35), retina: solid('retina', 0xe39a8d, 0.55, 0.35),
    vitreous: glass('vitreous_body', 0xcfe3ee, 0.28), aqueous: glass('aqueous_humour', 0xdff0f6, 0.3), lens: glass('lens', 0xf3efc8, 0.6, 0.15), iris: solid('iris', 0x5b7fa0, 0.5, 0.4),
    cil: solid('ciliary_body', 0xc58b62, 0.55, 0.35), zon: solid('suspensory_ligament', 0xf0e6c8, 0.5), nerve: solid('optic_nerve', 0xf1d77b, 0.5, 0.3), sheath: glass('optic_nerve_sheath', 0xe9e2cc, 0.35),
    macula: solid('macula', 0xd9a441, 0.5, 0.4), fovea: solid('fovea', 0x7a3b2a, 0.5), disc: solid('optic_disc', 0xf6e7b0, 0.5, 0.4), muscle: solid('extraocular_muscle', 0xa5473b, 0.6, 0.2),
    art: solid('central_retinal_artery', 0xc9402f, 0.45), vein: solid('central_retinal_vein', 0x3f5f8f, 0.45),
  };
  // layers of the wall: sclera (outer), choroid, retina (inner, to the ora serrata)
  part('sclera', 'Sclera (white of the eye)', halfMesh(shellPoly(0, Rs, 0.0332, ths, PI), mat.sclera));
  part('choroid', 'Choroid (blood vessels and pigment)', halfMesh(shellPoly(0, 0.0332, 0.0316, 0.62, PI), mat.choroid));
  part('retina', 'Retina (light-sensitive layer)', halfMesh(shellPoly(0, 0.0316, 0.0296, 1.0, PI), mat.retina));
  part('cornea', 'Cornea (clear window at the front)', halfMesh(shellPoly(yc, Rc, Rc - 0.0026, 0, thc), mat.cornea));
  // fluids and the lens
  part('vitreous', 'Vitreous body (clear gel behind the lens)', halfMesh([...arcPts(0, 0.0294, 0.9226, PI, 24), [0, 0.018]], mat.vitreous));
  part('aqueous', 'Aqueous humour (fluid between cornea and lens)', halfMesh([...arcPts(yc, Rc - 0.0027, 0, thc, 14), [0.0172, 0.0285], [0.006, 0.0285], [0, 0.0299]], mat.aqueous));
  const lens = []; for (let i = 0; i <= 28; i++) { const a = PI * i / 28; lens.push([0.0135 * Math.sin(a), 0.0239 + 0.006 * Math.cos(a)]); }
  part('lens', 'Lens (focuses light; held by the suspensory ligaments)', halfMesh(lens, mat.lens));
  part('iris', 'Iris (coloured ring; the opening is the pupil)', halfMesh([[0.006, 0.0268], [0.0172, 0.0268], [0.0172, 0.0283], [0.006, 0.0283]], mat.iris));
  part('ciliary_body', 'Ciliary body (muscle that changes the lens shape, and makes the aqueous humour)', halfMesh([[0.0172, 0.0283], [0.0185, 0.027], [0.0277, 0.018], [0.017, 0.02]], mat.cil));
  { const z = []; for (let k = 0; k < 40; k++) { const a = PI + PI * (k + 0.5) / 40, c = Math.cos(a), s = Math.sin(a); z.push(rod([0.0138 * c, 0.0239, 0.0138 * s], [0.0182 * c, 0.0224, 0.0182 * s], 0.00022)); }
    add('suspensory_ligaments', 'Suspensory ligaments of the lens (zonular fibres)', merge(z), mat.zon); }
  // retina landmarks on the cut plane: macula with its fovea at the back, optic disc on the nasal side (+x)
  const spot = (name, label, r, th, mt, lift = 0.00015) => { const R = 0.0296 - lift, p = V(R * Math.sin(th), R * Math.cos(th), 0), g = new THREE.SphereGeometry(r, 18, 10, PI, PI, 0, PI / 2); g.scale(1, 0.35, 1);
    const m = new THREE.Mesh(g, mt); m.position.copy(p); m.quaternion.setFromUnitVectors(V(0, 1, 0), p.clone().negate().normalize()); m.userData.label = 'Magnified eye: ' + label; m.userData.sys = 'senses'; m.name = name; G.senses.add(m); };
  spot('macula', 'Macula (central retina; sharpest vision)', 0.0045, PI - 0.02, mat.macula); spot('fovea', 'Fovea (pit at the centre of the macula)', 0.0018, PI - 0.02, mat.fovea, 0.0003);
  spot('optic_disc', 'Optic disc (where the optic nerve leaves; no photoreceptors, the blind spot)', 0.0034, PI - 0.3, mat.disc);
  // optic nerve: a half pipe along its own axis, leaving the globe at the optic disc, with a dural sheath, and the central retinal artery and vein inside
  { const n = V(Math.sin(PI - 0.3), Math.cos(PI - 0.3), 0), dir = V(0.34, -0.94, 0).normalize(), a = n.clone().multiplyScalar(0.0296), b = a.clone().addScaledVector(dir, 0.056);
    const halfPipe = (r, mt, name, label) => { const g = new THREE.CylinderGeometry(r, r, b.distanceTo(a), 20, 1, true, PI / 2, PI), m = new THREE.Mesh(g, mt); m.position.copy(a).add(b).multiplyScalar(0.5); m.quaternion.setFromUnitVectors(V(0, 1, 0), dir); m.userData.label = 'Magnified eye: ' + label; m.userData.sys = 'senses'; m.name = name; G.senses.add(m); };
    halfPipe(0.0056, mat.nerve, 'optic_nerve', 'Optic nerve (CN II, about a million retinal axons)'); halfPipe(0.0074, mat.sheath, 'optic_nerve_sheath', 'Meninges around the optic nerve (dura, arachnoid, pia)');
    const off = V(-dir.y, dir.x, 0).multiplyScalar(0.0016);
    add('central_retinal_artery', 'Central retinal artery (runs inside the optic nerve)', tubeGeo([a.clone().addScaledVector(dir, -0.0005).add(off), a.clone().addScaledVector(dir, 0.03).add(off)], 0.0007, 8, 6), mat.art);
    add('central_retinal_vein', 'Central retinal vein (leaves with the artery)', tubeGeo([a.clone().addScaledVector(dir, -0.0005).sub(off), a.clone().addScaledVector(dir, 0.03).sub(off)], 0.0007, 8, 6), mat.vein);
    // retinal vessels fan out from the disc over the inner surface
    const fan = []; for (let k = 0; k < 4; k++) { const sgn = k < 2 ? 1 : -1, th = PI - 0.3 + sgn * (0.35 + 0.25 * (k % 2)), p0 = [Math.sin(PI - 0.3) * 0.0294, Math.cos(PI - 0.3) * 0.0294, 0], p1 = [Math.sin(th) * 0.0294, Math.cos(th) * 0.0294, 0], mid = [(p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2, 0]; fan.push(tubeGeo([p0, mid, p1], 0.0004, 10, 5)); }
    add('retinal_vessels', 'Retinal vessels (branches of the central retinal artery and vein)', merge(fan), mat.art); }
  // two of the six extraocular muscles lie in this plane: the medial rectus on the nasal side (+x) and the lateral rectus on the temporal side (-x)
  [[1, 'Medial rectus (turns the eye toward the nose)'], [-1, 'Lateral rectus (turns the eye away from the nose)']].forEach(([s, label]) => {
    const ths2 = [1.15, 1.45, 1.75, 2.0], pts = ths2.map(t => V(s * 0.0382 * Math.sin(t), 0.0382 * Math.cos(t), 0)); pts.push(V(s * 0.014, -0.075, 0), V(s * 0.008, -0.088, 0));
    const m = add(s > 0 ? 'medial_rectus' : 'lateral_rectus', label, tubeGeo(pts, 0.0038, 40, 10), mat.muscle); m.scale.set(1, 1, 0.45); });
  // the whole eye turns so the cornea points right on screen; the cut face then looks toward the viewer (+z)
  G.senses.children.filter(o => o.userData.label && /^Magnified eye/.test(o.userData.label) && !o.parent.name.startsWith('magnified_')).forEach(o => rotG.add(o));
  rotG.rotation.z = -PI / 2; G.senses.add(rotG);
});

// ═════════════════════════ EAR ═════════════════════════
const earG = focus('senses', 'magnified_ear', () => {
  const add = mkAdd('senses', 'Magnified ear'), CUT = -0.0006;
  const mat = {
    car: solid('auricle_cartilage', 0xe6b8a6, 0.5, 0.3), meat: solid('external_acoustic_meatus', 0xd9a38f, 0.55, 0.25), bone: solid('bony_meatus', 0xe7dcc5, 0.55, 0.3), drum: glass('tympanic_membrane', 0xdfe3e6, 0.7, 0.3),
    cavity: glass('tympanic_cavity', 0xf3e9b8, 0.2), oss: solid('ossicle', 0xf1e8d2, 0.4, 0.3), tube: solid('pharyngotympanic_tube', 0xd9a38f, 0.55, 0.2), lab: glass('bony_labyrinth', 0xaecbe6, 0.45, 0.25),
    coch: solid('cochlea', 0xc3d6ea, 0.4, 0.3), nerve: solid('vestibulocochlear_nerve', 0xf1d77b, 0.5, 0.3), win: solid('window', 0x6a4a3a, 0.6), temporal: glass('temporal_bone', 0xe6d8b8, 0.16), amp: glass('ampulla', 0x8fb3d9, 0.6, 0.2),
  };
  const halfCylX = (name, label, x0, x1, r, mt) => { const g = new THREE.CylinderGeometry(r, r, x1 - x0, 28, 1, true, PI / 2, PI); g.rotateZ(-PI / 2); return add(name, label, g, mt, [(x0 + x1) / 2, 0, 0]); };
  // outer ear: the auricle seen edge-on (helix and concha as one curved plate), lobule and tragus
  { const mid = [[-0.046, 0.058], [-0.066, 0.056], [-0.082, 0.04], [-0.088, 0.012], [-0.081, -0.02], [-0.068, -0.05], [-0.052, -0.066]], th = 0.0042, L = [], R = [];
    const cv = new THREE.CatmullRomCurve3(mid.map(p => V(p[0], p[1], 0))), N = 40;
    for (let i = 0; i <= N; i++) { const t = i / N, p = cv.getPoint(t), tg = cv.getTangent(t), nx = -tg.y, ny = tg.x; L.push(new THREE.Vector2(p.x + nx * th, p.y + ny * th)); R.push(new THREE.Vector2(p.x - nx * th, p.y - ny * th)); }
    const sh = new THREE.Shape([...L, ...R.reverse()]); const g = new THREE.ExtrudeGeometry(sh, { depth: 0.024, bevelEnabled: false }); g.translate(0, 0, -0.024);
    add('auricle', 'Auricle (helix and concha, elastic cartilage under skin; it funnels sound into the canal)', g, mat.car);
    add('lobule', 'Lobule (earlobe, fat and skin without cartilage)', new THREE.SphereGeometry(0.0095, 20, 12, 0, PI * 2, 0, PI), mat.car, [-0.056, -0.07, -0.0095], { rot: [0, 0, 0], scale: [0.8, 1.15, 1] });
    add('tragus', 'Tragus (flap in front of the canal opening)', new THREE.SphereGeometry(0.006, 16, 10), mat.car, [-0.056, 0.01, -0.006], { scale: [0.8, 1.3, 1] }); }
  // external acoustic meatus: outer third cartilage, inner two thirds bone, to the tympanic membrane
  halfCylX('meatus_cartilaginous', 'External acoustic meatus, cartilaginous part (outer third; hairs and wax glands)', -0.064, -0.046, 0.0072, mat.meat);
  halfCylX('meatus_bony', 'External acoustic meatus, bony part (inner two thirds, in the temporal bone)', -0.046, -0.0125, 0.0072, mat.bone);
  { const g = new THREE.ConeGeometry(0.0095, 0.0028, 32, 1, true, PI / 2, PI); g.rotateZ(-PI / 2); add('tympanic_membrane', 'Tympanic membrane (eardrum; vibrates with sound; its centre, the umbo, is pulled inward by the malleus)', g, mat.drum, [-0.0125, 0, 0]); }
  // middle ear: air-filled cavity, three ossicles, pharyngotympanic tube
  add('tympanic_cavity', 'Tympanic cavity (middle ear, an air-filled space)', new THREE.BoxGeometry(0.0245, 0.034, 0.0135), mat.cavity, [-0.0003, 0.0015, -0.00675]);
  { const sp = (r, p, s = [1, 1, 1]) => { const g = new THREE.SphereGeometry(r, 16, 10); g.scale(...s); g.translate(...p); return g; };
    add('malleus', 'Malleus (hammer; its handle is fixed to the eardrum)', merge([rod([-0.0105, -0.0035, CUT], [-0.0035, 0.0105, CUT], 0.0009, 0.0007), sp(0.0027, [-0.0012, 0.0128, CUT]), rod([-0.0012, 0.0128, CUT], [0.0015, 0.0128, CUT], 0.0016)]), mat.oss);
    add('incus', 'Incus (anvil; links the malleus to the stapes)', merge([sp(0.0029, [0.0035, 0.0126, CUT], [1, 1.2, 1]), rod([0.0035, 0.0112, CUT], [0.0062, -0.0018, CUT], 0.0009, 0.0006), sp(0.0013, [0.0062, -0.0022, CUT]), rod([0.0035, 0.0132, CUT], [0.001, 0.0155, -0.0012], 0.0009, 0.0005)]), mat.oss);
    const arch = new THREE.TorusGeometry(0.0034, 0.0006, 8, 18, PI); arch.rotateZ(PI / 2); arch.translate(0.0085, -0.0042, CUT);
    add('stapes', 'Stapes (stirrup; the smallest bone in the body; its footplate sits in the oval window)', merge([sp(0.0013, [0.0062, -0.0036, CUT]), arch, sp(0.0016, [0.0112, -0.0044, CUT], [0.35, 1.5, 1])]), mat.oss); }
  add('pharyngotympanic_tube', 'Pharyngotympanic (Eustachian) tube (equalises air pressure; runs to the nasopharynx)', tubeGeo([[0.004, -0.014, CUT], [0.011, -0.03, CUT], [0.02, -0.052, CUT], [0.03, -0.07, CUT]], 0.0028, 20, 10), mat.tube);
  // inner ear: vestibule, three semicircular canals, cochlea, round and oval windows
  const ell = (r, p, s) => { const g = new THREE.SphereGeometry(r, 24, 16); g.scale(...s); return g; };
  add('vestibule', 'Vestibule (utricle and saccule: head position and linear acceleration)', ell(1, [0, 0, 0], [0.0075, 0.0095, 0.0075]), mat.lab, [0.0215, 0.002, -0.0045]);
  const canal = (name, label, c, R, rot, arc) => add(name, label, new THREE.TorusGeometry(R, 0.0014, 10, 36, arc), mat.lab, c, { rot });
  canal('canal_lateral', 'Lateral (horizontal) semicircular canal (head turning side to side)', [0.0275, 0.0035, -0.0045], 0.0078, [PI / 2, 0, 0.3], PI * 1.75);
  canal('canal_anterior', 'Anterior (superior) semicircular canal (nodding forward and back)', [0.0245, 0.0205, -0.003], 0.0082, [0, PI / 2, -0.5], PI * 1.75);
  canal('canal_posterior', 'Posterior semicircular canal (tilting toward a shoulder)', [0.0295, 0.0135, -0.0125], 0.0082, [0, 0, 0.7], PI * 1.75);
  [[0.0135, 0.0085, -0.0045], [0.0235, 0.0125, -0.0015], [0.0285, -0.0045, -0.0075]].forEach((p, i) => add('ampulla_' + i, 'Ampulla (swelling of a semicircular canal with its hair-cell crest)', new THREE.SphereGeometry(0.0021, 12, 8), mat.amp, p));
  { const N = 150, parts = []; let prev = null; const C = [0.034, -0.0185];   // spiral in the xy plane, climbing toward the viewer: the apex is at the cut plane
    for (let i = 0; i <= N; i++) { const t = i / N, a = t * PI * 5 + 3.6, R = 0.0092 * (1 - 0.72 * t), p = [C[0] + R * Math.cos(a), C[1] + R * Math.sin(a), -0.0125 + 0.0125 * t];
      if (prev) parts.push(rod(prev, p, 0.0021 * (1 - 0.62 * (i - 1) / N), 0.0021 * (1 - 0.62 * i / N), 8)); prev = p; }
    add('cochlea', 'Cochlea (2.5 turns; the organ of hearing, filled with fluid; high pitches near the base, low near the apex)', merge(parts), mat.coch); }
  add('oval_window', 'Oval window (the stapes pushes on its membrane; leads to the vestibule)', new THREE.TorusGeometry(0.0034, 0.0004, 8, 20), mat.win, [0.0125, -0.0044, CUT], { rot: [0, PI / 2, 0], scale: [1, 1.5, 1] });
  add('round_window', 'Round window (membrane that bulges out as the fluid moves)', new THREE.TorusGeometry(0.0025, 0.0004, 8, 20), mat.win, [0.0155, -0.0125, CUT], { rot: [0, PI / 2, 0] });
  add('vestibular_nerve', 'Vestibular nerve (balance)', tubeGeo([[0.024, 0.0, -0.0045], [0.04, 0.0, -0.0055], [0.058, -0.002, -0.0065]], 0.0014, 12, 8), mat.nerve);
  add('cochlear_nerve', 'Cochlear nerve (hearing)', tubeGeo([[0.034, -0.0185, -0.0125], [0.047, -0.016, -0.0095], [0.058, -0.0035, -0.0065]], 0.0014, 12, 8), mat.nerve);
  add('vestibulocochlear_nerve', 'Vestibulocochlear nerve (CN VIII) to the brainstem', tubeGeo([[0.058, -0.0025, -0.0065], [0.078, 0.0, -0.007], [0.098, 0.003, -0.007]], 0.0026, 12, 10), mat.nerve);
  // the temporal bone around the middle and inner ear, drawn as a faint block so the canal and the labyrinth read as hollow spaces in bone
  add('temporal_bone', 'Temporal bone (petrous part) around the middle and inner ear', new THREE.BoxGeometry(0.066, 0.085, 0.034), mat.temporal, [0.02, 0.0, -0.017]);
});

// ═════════════════════════ PLACENTA ═════════════════════════
const plG = focus('reproductive', 'magnified_placenta', () => {
  const add = mkAdd('reproductive', 'Magnified placenta'), W = 0.22, D = 0.11;
  const mat = {
    myo: glass('myometrium', 0xb9786a, 0.5, 0.3), dec: glass('decidua_basalis', 0xdf9a8a, 0.55, 0.4), ivs: glass('intervillous_space', 0xc3342b, 0.34, 0.1), chor: solid('chorionic_plate', 0xf0e0cf, 0.5, 0.4), amn: glass('amniotic_cavity', 0xbfdcec, 0.16),
    amnion: glass('amnion', 0xd6ecf5, 0.45), sept: solid('placental_septum', 0xe3b0a2, 0.55, 0.3), vill: solid('chorionic_villi', 0xf2c9bd, 0.5, 0.35), sa: solid('spiral_artery', 0xc9402f, 0.45, 0.2), uv: solid('uterine_vein', 0x3f5f8f, 0.45, 0.2),
    jelly: glass('whartons_jelly', 0xf1e6cf, 0.4), uva: solid('umbilical_artery', 0x6c4aa6, 0.45, 0.25), uvv: solid('umbilical_vein', 0x9a73d6, 0.45, 0.25), cv: solid('chorionic_vessel', 0x8a63c9, 0.45, 0.25),
  };
  const box = (name, label, w, h, d, y, mt, zc = -D / 2) => add(name, label, new THREE.BoxGeometry(w, h, d), mt, [0, y, zc]);
  box('myometrium', 'Myometrium (uterine muscle wall)', W, 0.03, D, -0.015, mat.myo);
  box('decidua_basalis', 'Decidua basalis (maternal uterine lining under the placenta; the maternal part of the placenta)', W, 0.006, D, 0.003, mat.dec);
  box('intervillous_space', 'Intervillous space (maternal blood bathes the villi here)', W, 0.034, D, 0.023, mat.ivs);
  box('chorionic_plate', 'Chorionic plate (roof of the placenta; the cord attaches here)', W, 0.004, D, 0.042, mat.chor);
  box('amnion', 'Amnion (membrane lining the amniotic cavity; fuses with the chorion)', W, 0.0014, D, 0.0447, mat.amnion);
  box('amniotic_cavity', 'Amniotic cavity (amniotic fluid around the fetus)', W, 0.05, D, 0.0704, mat.amn);
  // placental septa: ridges of decidua that rise from the floor and partly divide the placenta into lobes (cotyledons)
  [-0.037, 0.037].forEach((x, i) => add('septum_' + i, 'Placental septum (decidual wall between cotyledons)', new THREE.BoxGeometry(0.0022, 0.022, D), mat.sept, [x, 0.017, -D / 2]));
  // villous trees hang from the chorionic plate into the maternal blood; each trunk splits three times, ending in terminal villi
  { const segs = [], tips = [], trees = [[-0.085, -0.03], [-0.062, -0.075], [-0.04, -0.03], [-0.016, -0.08], [0.012, -0.032], [0.036, -0.078], [0.062, -0.03], [0.086, -0.07], [-0.07, -0.05], [0.05, -0.052]];
    const grow = (p, d, len, r, lvl) => { const q = p.clone().addScaledVector(d, len); segs.push(rod(p.toArray(), q.toArray(), r, r * 0.78, 6));
      if (lvl === 0) { const s = new THREE.SphereGeometry(r * 1.3, 8, 6); s.translate(q.x, q.y, q.z); tips.push(s); return; }
      const n = lvl === 3 ? 3 : 2; for (let k = 0; k < n; k++) { const nd = d.clone().add(V((rnd() - 0.5) * 1.0, -0.15 + (rnd() - 0.5) * 0.3, (rnd() - 0.5) * 1.0)); nd.y = Math.min(nd.y, -0.2); nd.normalize(); grow(q, nd, len * 0.72, r * 0.72, lvl - 1); } };
    trees.forEach(([x, z]) => grow(V(x, 0.0405, z), V(0, -1, 0), 0.0105, 0.0023, 3));
    add('chorionic_villi', 'Chorionic villi (fetal tissue; each carries fetal capillaries; the exchange surface, about 12 square metres at term)', merge([...segs, ...tips]), mat.vill); }
  // maternal vessels: spiral arteries open into the intervillous space, veins drain it
  [[-0.072, -0.02], [-0.01, -0.06], [0.047, -0.028], [0.088, -0.07]].forEach(([x, z], i) => { const pts = []; for (let k = 0; k <= 12; k++) { const t = k / 12, a = t * PI * 4; pts.push(V(x + Math.sin(a) * 0.0035 * (1 - t * 0.5), -0.03 + t * 0.0455, z + Math.cos(a) * 0.0035 * (1 - t * 0.5))); }
    add('spiral_artery_' + i, 'Spiral artery (maternal, oxygenated blood; remodelled in pregnancy into a wide, low-resistance vessel)', tubeGeo(pts, 0.0021, 48, 8), mat.sa);
    add('spiral_jet_' + i, 'Spiral artery (maternal, oxygenated blood; remodelled in pregnancy into a wide, low-resistance vessel)', new THREE.ConeGeometry(0.0035, 0.007, 12), mat.sa, [x, 0.0235, z]); });
  [[-0.047, -0.045], [0.012, -0.022], [0.066, -0.05]].forEach(([x, z], i) => add('uterine_vein_' + i, 'Uterine vein (maternal, deoxygenated blood drains from the intervillous space)', tubeGeo([[x, 0.006, z], [x, -0.012, z], [x + 0.004, -0.03, z]], 0.0024, 12, 8), mat.uv));
  // umbilical cord: two arteries and one vein twist inside Wharton's jelly (purple: their oxygen content is the reverse of the usual colour rule)
  { const cx = 0.0, cz = -0.022, H = 0.165, cg = new THREE.CylinderGeometry(0.0105, 0.0115, H - 0.044, 28, 1, true); cg.translate(cx, 0.044 + (H - 0.044) / 2, cz);
    add('umbilical_cord', "Umbilical cord (Wharton's jelly protects the vessels; about 50 cm at term)", cg, mat.jelly);
    const helix = (ph, mt, name, label) => { const pts = []; for (let k = 0; k <= 60; k++) { const t = k / 60, a = ph + t * PI * 6; pts.push(V(cx + Math.cos(a) * 0.0052, 0.044 + t * (H - 0.044), cz + Math.sin(a) * 0.0052)); } add(name, label, tubeGeo(pts, 0.0021, 120, 8), mt); };
    helix(0, mat.uva, 'umbilical_artery_0', 'Umbilical artery (carries deoxygenated fetal blood to the placenta)'); helix(PI * 2 / 3, mat.uva, 'umbilical_artery_1', 'Umbilical artery (carries deoxygenated fetal blood to the placenta)'); helix(PI * 4 / 3, mat.uvv, 'umbilical_vein', 'Umbilical vein (carries oxygenated blood from the placenta to the fetus)'); }
  // chorionic vessels: the umbilical vessels branch over the chorionic plate and send a branch into every villous tree
  { const list = []; for (let k = 0; k < 7; k++) { const a = PI + PI * (k + 0.5) / 7, ex = Math.cos(a) * 0.1, ez = -0.022 + Math.sin(a) * 0.085, ee = V(ex, 0.0456, Math.min(-0.003, ez)); list.push(tubeGeo([V(0, 0.0456, -0.022), V(ex * 0.5, 0.0462, (-0.022 + ee.z) / 2), ee], 0.0016, 10, 6)); }
    add('chorionic_vessels', 'Chorionic vessels (branches of the umbilical arteries and vein across the chorionic plate)', merge(list), mat.cv); }
  // placental barrier inset (thickness exaggerated): maternal blood on top, fetal blood below
  { const X = 0.17, w = 0.032, d = 0.024, layers = [['Syncytiotrophoblast (outer layer of the villus; transports nutrients, makes hCG and progesterone)', 0xe9a79a, 0.0046, 1], ['Cytotrophoblast (progenitor cells under it; the layer thins out and is patchy by late pregnancy)', 0xf3c6b8, 0.0026, 1], ['Villous stroma and basement membrane', 0xe7cf72, 0.0034, 0.9], ['Fetal capillary endothelium', 0xd98f8a, 0.0022, 1]];
    const mp = new THREE.Mesh(new THREE.BoxGeometry(w, 0.009, d), glass('maternal_blood_pool', 0xc3342b, 0.55)); mp.position.set(X, 0.0045 + 0.012, -d / 2 + 0.0); reg('reproductive', 'barrier_maternal', mp, { label: 'Magnified placenta: Maternal blood in the intervillous space' });
    let y = 0.012; layers.forEach(([l, c, t, op], i) => { const m = new THREE.Mesh(new THREE.BoxGeometry(w, t, d), solid('barrier_' + i, c, 0.5, 0.25)); m.position.set(X, y - t / 2, -d / 2); reg('reproductive', 'barrier_' + i, m, { label: 'Magnified placenta: ' + l }); y -= t; });
    const lum = new THREE.Mesh(new THREE.CylinderGeometry(0.0058, 0.0058, d, 20, 1, true, PI, PI), glass('fetal_capillary_lumen', 0x9a73d6, 0.55)); lum.rotation.x = PI / 2; lum.position.set(X, y, -d / 2); reg('reproductive', 'barrier_lumen', lum, { label: 'Magnified placenta: Fetal capillary (fetal blood; the two bloods never mix)' });
    for (let k = 0; k < 3; k++) { const rg = new THREE.Mesh(new THREE.TorusGeometry(0.0033, 0.0016, 10, 20), solid('fetal_red_blood_cell', 0xc0272d, 0.45)); rg.rotation.y = 0.6; rg.position.set(X + (k - 1) * 0.0098, y - 0.0028, -d / 2 + (k - 1) * 0.001); reg('reproductive', 'barrier_rbc_' + k, rg, { label: 'Magnified placenta: Fetal red blood cell (fetal haemoglobin binds oxygen more tightly than adult haemoglobin)' }); }
    const arrow = (xo, dir, c, l) => { const s = new THREE.Mesh(new THREE.CylinderGeometry(0.0006, 0.0006, 0.012, 8), solid('gas_arrow', c, 0.4)), h = new THREE.Mesh(new THREE.ConeGeometry(0.0017, 0.0035, 10), solid('gas_arrow', c, 0.4)); const y0 = 0.0; s.position.set(X + xo, y0, -d / 2); h.position.set(X + xo, y0 + (dir < 0 ? -0.0073 : 0.0073), -d / 2); if (dir < 0) h.rotation.z = PI; reg('reproductive', 'gas_shaft_' + xo, s, { label: 'Magnified placenta: ' + l }); reg('reproductive', 'gas_head_' + xo, h, { label: 'Magnified placenta: ' + l }); };
    arrow(-0.009, -1, 0x2f7fd0, 'Oxygen and nutrients cross from maternal to fetal blood'); arrow(0.009, 1, 0x7d7d7d, 'Carbon dioxide and wastes cross from fetal to maternal blood'); }
}, model);   // hangs off the model root: part 2 moves every child of the reproductive group into the male group, which would hide it for the female body

window.__groups = Object.assign(window.__groups || {}, { eyeG, earG, placentaG: plG });
