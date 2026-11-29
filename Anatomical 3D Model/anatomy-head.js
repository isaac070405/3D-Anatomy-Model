// Head and neck rebuild: the pharynx split into nasopharynx, oropharynx and laryngopharynx, a nasal cavity with scrolled conchae, meatuses,
// olfactory region and vestibule, and a larynx with shaped thyroid, cricoid, arytenoid and epiglottic cartilages and true and false vocal folds.
// The old placeholder meshes for these structures are removed first, so each label appears once.
import { THREE, V, model, G, M, reg } from './anatomy-part1.js';

const RS = 'respiratory', DG = 'digestive', SK = 'skeletal', SIDES = [-1, 1];
const sd = s => (s < 0 ? 'right' : 'left'), tg = s => ' (' + sd(s) + ')';
const DS = THREE.DoubleSide;
const drop = (sys, rx) => { const gone = []; model.traverse(o => { if (o.isMesh && o.userData.sys === sys && rx.test(o.userData.label || '')) gone.push(o); }); gone.forEach(o => o.parent.remove(o)); return gone.length; };
const add = (sys, name, geo, mt, label, pos) => { const m = new THREE.Mesh(geo, mt); if (pos) m.position.set(...pos); return reg(sys, name, m, { label }); };
const tint = (base, hex, name) => { const m = base.clone(); m.name = name; m.color.setHex(hex); return m; };

// the old placeholder meshes are made later in anatomy-part2.js, so this runs from there just before the model is handed to the stage
export function buildHead() {
model.updateMatrixWorld(true);
// ───────── pharynx: three regions of an open-fronted funnel ─────────
// The old wall was a round tube from y 1.575 to 1.52, so the nasopharynx was a 6 mm sliver and the tonsil, tubal torus and auditory tube structures above it had no wall.
// The new wall keeps the old centre line and radius (0.0155) but runs up to the skull base (y 1.6035) with a domed roof, and it is open at the front,
// where the choanae, the oropharyngeal isthmus and the laryngeal inlet lie, so the cut views look into one continuous airway and food passage.
{ let src = null; model.traverse(o => { if (o.isMesh && o.userData.sys === DG && o.userData.label === 'Pharynx') src = o; });
  if (src) {
    const cs = new THREE.CatmullRomCurve3([V(0, 1.575, 0), V(0, 1.545, -0.012), V(0, 1.52, -0.012)]).getSpacedPoints(60);
    const zc = y => { if (y >= 1.575) return 0; for (let i = 1; i < cs.length; i++) if (cs[i].y <= y) { const a = cs[i - 1], b = cs[i], t = (a.y - y) / ((a.y - b.y) || 1); return a.z + (b.z - a.z) * t; } return cs[cs.length - 1].z; };
    const radius = y => 0.0155 * (y > 1.595 ? Math.sqrt(Math.max(0.02, 1 - ((y - 1.595) / 0.0085) ** 2)) : 1), PHI = 2.5;
    const shell = (y0, y1) => { const nu = Math.max(6, Math.round((y1 - y0) / 0.0025)), nv = 30, P = [], I = [];
      for (let i = 0; i <= nu; i++) { const y = y1 - (y1 - y0) * i / nu, r = radius(y), z0 = zc(y); for (let j = 0; j <= nv; j++) { const ph = -PHI + 2 * PHI * j / nv; P.push(r * Math.sin(ph), y, z0 - r * Math.cos(ph)); } }
      for (let i = 0; i < nu; i++) for (let j = 0; j < nv; j++) { const a = i * (nv + 1) + j, b = a + nv + 1; I.push(a, a + 1, b, b, a + 1, b + 1); }
      const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setIndex(I); g.computeVertexNormals(); return g; };
    const bands = [{ k: 'nasopharynx', label: 'Nasopharynx (behind the nose, above the soft palate; holds the pharyngeal tonsil and the auditory tube openings)', hex: 0xd7a4a6, y0: 1.5685, y1: 1.6035 },
      { k: 'oropharynx', label: 'Oropharynx (behind the mouth, from the soft palate to the tip of the epiglottis; holds the palatine tonsils)', hex: 0xd98f86, y0: 1.548, y1: 1.5685 },
      { k: 'laryngopharynx', label: 'Laryngopharynx (hypopharynx, from the epiglottis to the cricoid cartilage; the piriform recesses lie beside the larynx)', hex: 0xc57a6c, y0: 1.52, y1: 1.548 }];
    const mt = src.material;
    bands.forEach(bd => { const m = new THREE.Mesh(shell(bd.y0, bd.y1), tint(mt, bd.hex, bd.k)); m.material.side = DS; reg(DG, bd.k, m, { label: bd.label }); });
    src.parent.remove(src);
  } }

// ───────── nasal cavity ─────────
drop(RS, /nasal concha/i); drop(SK, /^Inferior nasal concha/);
{ const A = 0.0125;   // distance of the lateral wall from the midline
  const mucosa = new THREE.MeshStandardMaterial({ name: 'nasal_mucosa', color: 0xe39a96, roughness: 0.5, side: DS, transparent: true, opacity: 0.85 });
  const boneM = M('bone', 0xe6d8b8, 0.6, { side: DS });
  const wallM = new THREE.MeshStandardMaterial({ name: 'nasal_wall', color: 0xefc1b6, roughness: 0.6, side: DS, transparent: true, opacity: 0.4, depthWrite: false });
  const meatM = new THREE.MeshStandardMaterial({ name: 'nasal_meatus', color: 0x7fb6d9, roughness: 0.4, side: DS, transparent: true, opacity: 0.5, depthWrite: false });
  // a curled plate: the polyline [a, y] (a = distance from the midline) thickened by th and extruded along z
  const scroll = (s, pts, th, z0, len) => { const L = [], R = [];
    pts.forEach(([a, y], i) => { const p = pts[Math.max(0, i - 1)], q = pts[Math.min(pts.length - 1, i + 1)], dx = q[0] - p[0], dy = q[1] - p[1], l = Math.hypot(dx, dy) || 1, nx = -dy / l, ny = dx / l; L.push(new THREE.Vector2(s * (a + nx * th / 2), y + ny * th / 2)); R.push(new THREE.Vector2(s * (a - nx * th / 2), y - ny * th / 2)); });
    // the curled outline is lofted along z and squeezed in height towards both ends, so the concha is a leaf with tapering tips and not a straight slab
    const ring = [...L, ...R.reverse()], m = ring.length, yc = ring.reduce((a, p) => a + p.y, 0) / m, N = 16, P = [], I = [];
    for (let j = 0; j <= N; j++) { const u = j / N, k = Math.max(0.1, Math.pow(Math.sin(Math.PI * u), 0.7)); ring.forEach(p => P.push(p.x, yc + (p.y - yc) * k, z0 + len * u)); }
    for (let j = 0; j < N; j++) for (let i = 0; i < m; i++) { const a = j * m + i, b = j * m + (i + 1) % m, c = (j + 1) * m + i, d = (j + 1) * m + (i + 1) % m; I.push(a, b, c, b, d, c); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setIndex(I); g.computeVertexNormals(); return g; };
  // a thin lens (flattened ellipsoid) for the meatuses and recess, with rounded ends
  const lens = (w, h, l) => { const e = new THREE.SphereGeometry(1, 18, 12); e.scale(w / 2, h / 2, l / 2); return e; };
  // the lateral wall follows the sagittal outline of the cavity: floor, choana behind, sloping roof, nostril in front
  const wallShape = () => { const sh = new THREE.Shape(); sh.moveTo(0.078, 1.5815); sh.lineTo(0.008, 1.5815); sh.quadraticCurveTo(0.002, 1.584, 0.003, 1.598); sh.lineTo(0.004, 1.616); sh.quadraticCurveTo(0.006, 1.6265, 0.016, 1.6272);
    sh.lineTo(0.038, 1.6283); sh.quadraticCurveTo(0.060, 1.6275, 0.070, 1.617); sh.quadraticCurveTo(0.080, 1.607, 0.080, 1.596); sh.quadraticCurveTo(0.080, 1.5835, 0.078, 1.5815);
    const g = new THREE.ShapeGeometry(sh, 10), p = g.attributes.position; for (let i = 0; i < p.count; i++) p.setXYZ(i, 0, p.getY(i), p.getX(i)); g.computeVertexNormals(); return g; };
  const prof = {
    inf: [[A, 1.5985], [0.0113, 1.5960], [0.0095, 1.5925], [0.0085, 1.5890], [0.0092, 1.5858], [0.0108, 1.5855], [0.0118, 1.5872]],
    mid: [[A, 1.6125], [0.0115, 1.6105], [0.0100, 1.6075], [0.0092, 1.6045], [0.0100, 1.6025], [0.0112, 1.6028]],
    sup: [[A, 1.6235], [0.0116, 1.6222], [0.0104, 1.6200], [0.0098, 1.6180], [0.0106, 1.6165]] };
  const vib = [];
  SIDES.forEach(s => {
    add(SK, 'inferior_concha_bone_' + sd(s), scroll(s, prof.inf, 0.0006, 0.020, 0.042), boneM, 'Inferior nasal concha' + tg(s));
    add(RS, 'inferior_concha_' + sd(s), scroll(s, prof.inf, 0.0016, 0.020, 0.042), mucosa, 'Inferior nasal concha (mucosa)' + tg(s));
    add(RS, 'middle_concha_' + sd(s), scroll(s, prof.mid, 0.0014, 0.026, 0.032), mucosa, 'Middle nasal concha' + tg(s));
    add(RS, 'superior_concha_' + sd(s), scroll(s, prof.sup, 0.0012, 0.026, 0.017), mucosa, 'Superior nasal concha' + tg(s));
    add(RS, 'lateral_nasal_wall_' + sd(s), wallShape(), wallM, 'Lateral nasal wall (mucosa)' + tg(s), [s * (A + 0.0013), 0, 0]);
    // meatuses lie under their conchae
    add(RS, 'superior_meatus_' + sd(s), lens(0.0016, 0.0040, 0.017), meatM, 'Superior meatus (posterior ethmoid cells open here)' + tg(s), [s * (A - 0.0004), 1.6130, 0.0345]);
    add(RS, 'middle_meatus_' + sd(s), lens(0.0016, 0.0042, 0.032), meatM, 'Middle meatus (frontal, maxillary and anterior ethmoid sinuses open here)' + tg(s), [s * (A - 0.0004), 1.6000, 0.042]);
    add(RS, 'inferior_meatus_' + sd(s), lens(0.0016, 0.0048, 0.042), meatM, 'Inferior meatus (nasolacrimal duct opens here)' + tg(s), [s * (A - 0.0004), 1.5835, 0.041]);
    const tor = (nm, label, r, p, mtl) => { const t = new THREE.Mesh(new THREE.TorusGeometry(r, r * 0.35, 8, 16), mtl); t.rotation.y = Math.PI / 2; reg(RS, nm + '_' + sd(s), t, { label: label + tg(s) }); t.position.set(s * (A - 0.0008), p[0], p[1]); };
    const dark = M('ostium', 0x5a2f33, 0.7, { side: DS });
    tor('nasolacrimal_opening', 'Opening of the nasolacrimal duct', 0.0008, [1.5842, 0.058], dark); tor('maxillary_ostium', 'Maxillary sinus opening (ostium)', 0.0011, [1.6015, 0.034], dark);
    add(RS, 'ethmoid_bulla_' + sd(s), new THREE.SphereGeometry(0.0027, 14, 10), M('ethmoid_bulla', 0xe7b0a8, 0.5), 'Ethmoid bulla' + tg(s), [s * 0.0112, 1.6080, 0.0405]);
    add(RS, 'sphenoethmoidal_recess_' + sd(s), lens(0.0016, 0.0042, 0.011), meatM, 'Sphenoethmoidal recess (sphenoid sinus opens here)' + tg(s), [s * (A - 0.0004), 1.6262, 0.0185]);
    add(RS, 'olfactory_epithelium_' + sd(s), new THREE.BoxGeometry(0.0078, 0.0006, 0.022), M('olfactory_epithelium', 0xd9b25a, 0.6), 'Olfactory region (olfactory epithelium on the roof)' + tg(s), [s * 0.0052, 1.6268, 0.048]);
    add(SK, 'cribriform_plate_' + sd(s), new THREE.BoxGeometry(0.0095, 0.0008, 0.020), boneM, 'Cribriform plate of ethmoid' + tg(s), [s * 0.0056, 1.6283, 0.048]);
    add(RS, 'nasal_floor_' + sd(s), new THREE.BoxGeometry(A - 0.0004, 0.0008, 0.074), mucosa, 'Floor of the nasal cavity (mucosa over the hard palate)' + tg(s), [s * (A / 2), 1.5810, 0.044]);
    // vestibule: the skin-lined entrance with its hairs
    const ves = new THREE.CylinderGeometry(0.0066, 0.0070, 0.013, 18, 1, true); ves.rotateX(Math.PI / 2);
    add(RS, 'nasal_vestibule_' + sd(s), ves, new THREE.MeshStandardMaterial({ name: 'nasal_vestibule', color: 0xe7c9bb, roughness: 0.6, side: DS, transparent: true, opacity: 0.55, depthWrite: false }), 'Nasal vestibule (skin-lined entrance)' + tg(s), [s * 0.0074, 1.5995, 0.0835]);
    for (let k = 0; k < 22; k++) { const a = k * 2.399963, z = 0.078 + (k % 5) * 0.002, c = V(s * 0.0074 + Math.cos(a) * 0.0063, 1.5995 + Math.sin(a) * 0.0063, z), d = V(-Math.cos(a), -Math.sin(a), 0.2).normalize().multiplyScalar(0.0030);
      const hg = new THREE.CylinderGeometry(0.00006, 0.00011, 0.003, 4, 1); hg.translate(0, 0.0015, 0); hg.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(V(0, 1, 0), d.clone().normalize())); hg.translate(c.x, c.y, c.z); hg.deleteAttribute('uv'); vib.push(hg); }
    // nasal cartilages around the nostril
    const al = new THREE.TorusGeometry(0.0058, 0.0007, 8, 20, Math.PI * 1.2); al.rotateY(Math.PI / 2); al.rotateZ(s < 0 ? 0.4 : Math.PI - 0.4);
    add(SK, 'alar_cartilage_' + sd(s), al, M('cartilage', 0xa3bdd1, 0.5, { side: DS }), 'Greater alar cartilage' + tg(s), [s * 0.0074, 1.5995, 0.0885]);
    const lc = new THREE.PlaneGeometry(0.0125, 0.0125); lc.rotateY(Math.PI / 2 + s * 0.5);
    add(SK, 'lateral_nasal_cartilage_' + sd(s), lc, M('cartilage', 0xa3bdd1, 0.5, { side: DS }), 'Lateral nasal cartilage' + tg(s), [s * 0.0100, 1.6120, 0.0830]);
  });
  { let nv = 0; const P = [], N = [], I = []; vib.forEach(g => { const p = g.attributes.position.array, nn = g.attributes.normal.array, ix = g.index.array; for (let i = 0; i < p.length; i++) { P.push(p[i]); N.push(nn[i]); } for (let i = 0; i < ix.length; i++) I.push(ix[i] + nv); nv += p.length / 3; });
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); g.setIndex(I);
    add(RS, 'vibrissae', g, M('vibrissae', 0x4a3a30, 0.8), 'Vibrissae (nasal hairs that filter dust)'); }
}

// ───────── larynx ─────────
drop(RS, /^(Thyroid cartilage|Cricoid cartilage|Arytenoid cartilage|Epiglottis$|Vocal fold|Vestibular fold|Aryepiglottic fold)/);
{ const cartM = M('laryngeal_cartilage', 0xa9c3d6, 0.35, { side: DS }), hyaline = M('thyroid_cartilage', 0xb4cbd9, 0.35, { side: DS, transparent: true, opacity: 0.92 });
  const fold = (c, name) => new THREE.MeshStandardMaterial({ name, color: c, roughness: 0.45, side: DS });
  // thyroid cartilage: two laminae that meet at the laryngeal prominence, with superior and inferior horns
  SIDES.forEach(s => {
    const sh = new THREE.Shape([[0, 0.0010], [0, 0.0290], [0.0100, 0.0300], [0.0215, 0.0285], [0.0255, 0.0375], [0.0268, 0.0285], [0.0272, 0.0070], [0.0262, -0.0035], [0.0245, 0.0030], [0.0140, 0.0020]].map(([u, v]) => new THREE.Vector2(u, v)));
    const g = new THREE.ExtrudeGeometry(sh, { depth: 0.0013, bevelEnabled: false }); g.translate(0, 0, -0.00065);
    const h = V(s * 0.0193, 0, -0.025).normalize(), up = V(0, 1, 0), n = new THREE.Vector3().crossVectors(h, up), mx = new THREE.Matrix4().makeBasis(h, up, n); mx.setPosition(s * 0.0010, 1.4965, 0.0215); g.applyMatrix4(mx);
    add(RS, 'thyroid_lamina_' + sd(s), g, hyaline, 'Thyroid cartilage (' + sd(s) + ' lamina, with superior and inferior horns)');
    // arytenoid cartilage: a pyramid on the cricoid lamina with a vocal process (forward) and a muscular process (sideways)
    const ar = new THREE.ConeGeometry(0.0044, 0.0118, 3); ar.translate(0, 0.0059, 0); ar.rotateZ(-s * 0.18); ar.rotateX(-0.12); ar.translate(s * 0.0062, 1.5050, -0.0100);
    add(RS, 'arytenoid_' + sd(s), ar, cartM, 'Arytenoid cartilage' + tg(s));
    const vp = new THREE.ConeGeometry(0.0012, 0.0062, 6); vp.rotateX(Math.PI / 2); vp.translate(s * 0.0044, 1.5058, -0.0055);
    add(RS, 'vocal_process_' + sd(s), vp, cartM, 'Vocal process of the arytenoid' + tg(s));
    const mp = new THREE.ConeGeometry(0.0012, 0.0050, 6); mp.rotateZ(s * -Math.PI / 2); mp.translate(s * 0.0100, 1.5056, -0.0100);
    add(RS, 'muscular_process_' + sd(s), mp, cartM, 'Muscular process of the arytenoid' + tg(s));
    add(RS, 'corniculate_' + sd(s), new THREE.ConeGeometry(0.0013, 0.0034, 6), cartM, 'Corniculate cartilage' + tg(s), [s * 0.0052, 1.5185, -0.0107]);
    // true vocal fold: a wedge from the thyroid angle to the vocal process, with a pale free edge
    const vf = new THREE.ExtrudeGeometry(new THREE.Shape([[s * 0.0090, 1.5020], [s * 0.0090, 1.5090], [s * 0.0030, 1.5060], [s * 0.0016, 1.5040], [s * 0.0030, 1.5030]].map(([x, y]) => new THREE.Vector2(x, y))), { depth: 0.0225, bevelEnabled: false }); vf.translate(0, 0, -0.0070);
    add(RS, 'vocal_fold_' + sd(s), vf, fold(0xf1e3dd, 'vocal_fold'), 'Vocal fold (true vocal cord)' + tg(s));
    const vv = new THREE.ExtrudeGeometry(new THREE.Shape([[s * 0.0090, 1.5105], [s * 0.0090, 1.5180], [s * 0.0050, 1.5170], [s * 0.0042, 1.5130]].map(([x, y]) => new THREE.Vector2(x, y))), { depth: 0.0178, bevelEnabled: false }); vv.translate(0, 0, -0.0030);
    add(RS, 'vestibular_fold_' + sd(s), vv, fold(0xd98b86, 'vestibular_fold'), 'Vestibular fold (false vocal cord)' + tg(s));
    const ve = new THREE.SphereGeometry(1, 14, 10); ve.scale(0.0032, 0.0019, 0.0092); ve.translate(s * 0.0078, 1.5095, 0.0060);
    add(RS, 'laryngeal_ventricle_' + sd(s), ve, new THREE.MeshStandardMaterial({ name: 'laryngeal_ventricle', color: 0x5a2f33, roughness: 0.7, transparent: true, opacity: 0.6, depthWrite: false }), 'Laryngeal ventricle' + tg(s));
    // aryepiglottic fold: a sheet from the arytenoid apex to the side of the epiglottis
    const sheet = new THREE.BufferGeometry(); sheet.setAttribute('position', new THREE.Float32BufferAttribute([s * 0.0050, 1.5165, -0.0105, s * 0.0072, 1.5395, 0.0100, s * 0.0044, 1.5200, 0.0160, s * 0.0050, 1.5165, -0.0105, s * 0.0044, 1.5200, 0.0160, s * 0.0030, 1.5170, 0.0100], 3)); sheet.computeVertexNormals();
    add(RS, 'aryepiglottic_fold_' + sd(s), sheet, fold(0xe39a96, 'aryepiglottic_fold'), 'Aryepiglottic fold' + tg(s));
  });
  // cricoid cartilage: a signet ring, narrow in front (arch) and tall behind (lamina)
  { const N = 48, ro = 0.0108, ri = 0.0092, y0 = 1.4835, P = [], I = [], hAt = f => 0.0055 + 0.0160 * Math.pow(0.5 - 0.5 * Math.cos(f), 1.6);
    for (let k = 0; k <= N; k++) { const f = k / N * Math.PI * 2, c = Math.cos(f), sn = Math.sin(f), h = hAt(f); [[ro, 0], [ro, h], [ri, 0], [ri, h]].forEach(([r, hh]) => P.push(r * sn, y0 + hh, r * c)); }
    for (let k = 0; k < N; k++) { const a = k * 4, b = (k + 1) * 4; [[0, 1], [2, 3], [1, 3], [0, 2]].forEach(([i, j]) => I.push(a + i, a + j, b + i, a + j, b + j, b + i)); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setIndex(I); g.computeVertexNormals();
    add(RS, 'cricoid_ring', g, cartM, 'Cricoid cartilage (signet ring: arch in front, lamina behind)'); }
  // epiglottis: a leaf of elastic cartilage on a stalk, leaning back over the laryngeal inlet
  { const sh = new THREE.Shape([[-0.0004, 0], [0.0004, 0], [0.0030, 0.0100], [0.0075, 0.0220], [0.0072, 0.0300], [0.0040, 0.0345], [0, 0.0355], [-0.0040, 0.0345], [-0.0072, 0.0300], [-0.0075, 0.0220], [-0.0030, 0.0100]].map(([x, y]) => new THREE.Vector2(x, y)));
    const g = new THREE.ExtrudeGeometry(sh, { depth: 0.0007, bevelEnabled: false, curveSegments: 6 }); g.translate(0, 0, -0.00035);
    const p = g.attributes.position; for (let i = 0; i < p.count; i++) { const y = p.getY(i), x = p.getX(i); p.setZ(i, p.getZ(i) + 0.00022 * (x * 1000) ** 2 * 0.25 * (y / 0.0355) - 0.0000); }   // curl the sides forward, more toward the tip
    g.computeVertexNormals(); g.rotateX(-0.42); g.translate(0, 1.5072, 0.0170);
    add(RS, 'epiglottis', g, M('epiglottis', 0xb7cbbd, 0.4, { side: DS }), 'Epiglottis (leaf of elastic cartilage)'); }
}
}
