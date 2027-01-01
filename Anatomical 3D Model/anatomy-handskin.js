// Hand skin built around the hand itself. The retargeted base mesh hands are thin, low in polygons and angled away from
// the skeleton, so they are cut off above the wrist and replaced by a surface made from the structures they have to hold.
// The surface is the zero level of a distance field: rounded volumes for the palm, fingers and thumb, joined with a thin
// shell around every bone, tendon, muscle, vessel and nerve vertex, so those stay inside by construction.
// Left side, metres: x lateral, y up, z front (the palm). The right hand is built from mirrored data.

export const CUT = 0.895;                 // height of the seam with the forearm skin
const H = 0.0016, MARGIN = 0.0019;        // grid step; skin thickness kept over the internal structures
const LO = [0.20, 0.655, -0.040], HI = [0.375, CUT + 3 * H, 0.075];
const N = LO.map((v, i) => Math.ceil((HI[i] - v) / H) + 1);
export const GRID = { LO, H, N };
const BOX = [[0.205, 0.66, -0.04], [0.37, CUT + 0.004, 0.075]]; // the left hand and wrist
const RAY_HALF = 0.0085; // a finger structure lies within this distance of its finger's axis
// fingers 2 to 5 (index first): x at the carpus, x drift per metre, knuckle height, fingertip height
const RAY = [[0.282, 0.15, 0.750, 0.6775], [0.272, 0, 0.752, 0.6715], [0.262, -0.12, 0.758, 0.6825], [0.252, -0.3, 0.764, 0.7045]];
const axisX = (k, y) => RAY[k][0] + RAY[k][1] * (0.812 - y);

const smin = (a, b, k) => { const h = Math.max(0, k - Math.abs(a - b)) / k; return Math.min(a, b) - h * h * k / 4; };
// tapered capsule with an elliptical section: radii [x, z] at each end
function cone(x, y, z, a, b, ra, rb) {
  const bx = b[0] - a[0], by = b[1] - a[1], bz = b[2] - a[2];
  const t = Math.min(1, Math.max(0, ((x - a[0]) * bx + (y - a[1]) * by + (z - a[2]) * bz) / (bx * bx + by * by + bz * bz)));
  const rx = ra[0] + (rb[0] - ra[0]) * t, rz = ra[1] + (rb[1] - ra[1]) * t, s = rx / rz;
  return Math.hypot(x - a[0] - bx * t, y - a[1] - by * t, (z - a[2] - bz * t) * s) - rx;
}
function base(x, y, z) {
  let palm = 1, fingers = 1;
  RAY.forEach(([, , yk, yt], k) => {
    const w = k === 3 ? 0.0062 : 0.0068;
    palm = smin(palm, cone(x, y, z, [0.270 + (axisX(k, 0.81) - 0.270) * 0.8, 0.825, 0.018], [axisX(k, yk), yk - 0.004, 0.0215], [0.012, 0.0155], [0.0088, 0.0135]), 0.006);
    fingers = Math.min(fingers, cone(x, y, z, [axisX(k, yk + 0.006), yk + 0.006, 0.0215], [axisX(k, yt), yt + 0.002, 0.020], [w, 0.0118], [0.0052, 0.0068]));
  });
  let d = smin(palm, fingers, 0.004);
  // distal forearm and wrist
  d = smin(d, cone(x, y, z, [0.262, 0.905, 0.008], [0.266, 0.850, 0.010], [0.032, 0.029], [0.0265, 0.028]), 0.006);
  d = smin(d, cone(x, y, z, [0.266, 0.850, 0.010], [0.270, 0.815, 0.015], [0.0265, 0.028], [0.029, 0.022]), 0.008);
  // thenar eminence
  d = smin(d, cone(x, y, z, [0.278, 0.832, 0.022], [0.298, 0.784, 0.028], [0.012, 0.018], [0.009, 0.0155]), 0.014);
  d = smin(d, cone(x, y, z, [0.298, 0.790, 0.030], [0.316, 0.762, 0.034], [0.0085, 0.0165], [0.0065, 0.0095]), 0.010);
  // thumb and thenar eminence
  d = smin(d, cone(x, y, z, [0.284, 0.828, 0.022], [0.309, 0.782, 0.029], [0.0135, 0.018], [0.0105, 0.0125]), 0.010);
  d = smin(d, cone(x, y, z, [0.309, 0.782, 0.029], [0.342, 0.729, 0.043], [0.0105, 0.0115], [0.0068, 0.0068]), 0.004);
  d = smin(d, cone(x, y, z, [0.309, 0.782, 0.027], [0.290, 0.752, 0.022], [0.005, 0.007], [0.004, 0.006]), 0.012); // first web
  return d;
}

// points spread over the internal structures of the left hand, one per 1.5 mm voxel
export function handPoints(THREE, model, groups) {
  model.updateMatrixWorld(true);
  const out = [], seen = new Set(), inv = model.matrixWorld.clone().invert(), m = new THREE.Matrix4(), v = [new THREE.Vector3(), new THREE.Vector3(), new THREE.Vector3()], q = new THREE.Vector3();
  for (const G of groups) G.traverse(o => {
    if (!o.isMesh) return; const g = o.geometry, p = g.attributes.position, ix = g.index && g.index.array, n = ix ? ix.length : p.count;
    m.multiplyMatrices(inv, o.matrixWorld);
    for (let t = 0; t + 2 < n; t += 3) {
      v.forEach((u, k) => u.fromBufferAttribute(p, ix ? ix[t + k] : t + k).applyMatrix4(m));
      // skip triangles wholly outside the sampling box; points of the others are tested one by one
      if (['x', 'y', 'z'].some((a, c) => v.every(u => u[a] <= BOX[0][c]) || v.every(u => u[a] >= BOX[1][c]))) continue;
      const s = Math.max(1, Math.ceil(Math.max(v[0].distanceTo(v[1]), v[1].distanceTo(v[2]), v[2].distanceTo(v[0])) / 0.002));
      for (let i = 0; i <= s; i++) for (let j = 0; i + j <= s; j++) { q.set(0, 0, 0).addScaledVector(v[0], i / s).addScaledVector(v[1], j / s).addScaledVector(v[2], 1 - (i + j) / s); if (![q.x, q.y, q.z].every((x, c) => x > BOX[0][c] && x < BOX[1][c])) continue; const key = Math.round(q.x / 0.0015) * 1e8 + Math.round(q.y / 0.0015) * 1e4 + Math.round(q.z / 0.0015); if (!seen.has(key)) { seen.add(key); out.push(q.x, q.y, q.z); } }
    }
  });
  return out;
}

// loop: [x, z] points of the forearm skin section at the seam, in order
export function field(points, loop) {
  const F = new Float32Array(N[0] * N[1] * N[2]), id = (i, j, k) => (k * N[1] + j) * N[0] + i;
  const section = (x, z) => { let d = 1, inside = false;
    for (let i = 0, j = loop.length - 1; i < loop.length; j = i++) { const [ax, az] = loop[i], [bx, bz] = loop[j], ex = bx - ax, ez = bz - az;
      const t = Math.min(1, Math.max(0, ((x - ax) * ex + (z - az) * ez) / (ex * ex + ez * ez || 1))); d = Math.min(d, Math.hypot(x - ax - ex * t, z - az - ez * t));
      if ((az > z) !== (bz > z) && x < ax + ex * (z - az) / ez) inside = !inside; }
    return inside ? -d : d; };
  const sec = new Float32Array(N[0] * N[2]); for (let k = 0; k < N[2]; k++) for (let i = 0; i < N[0]; i++) sec[k * N[0] + i] = section(LO[0] + i * H, LO[2] + k * H);
  for (let k = 0; k < N[2]; k++) for (let j = 0; j < N[1]; j++) for (let i = 0; i < N[0]; i++) {
    const x = LO[0] + i * H, y = LO[1] + j * H, z = LO[2] + k * H; let d = base(x, y, z);
    // morph the forearm section into the palm between the seam and the carpus
    if (y > 0.835) { const t = Math.min(1, Math.max(0, (CUT - y) / (CUT - 0.835))), w = t * t * (3 - 2 * t); d = sec[k * N[0] + i] * (1 - w) + Math.min(d, 0.03) * w; }
    F[id(i, j, k)] = d;
  }
  const R = Math.ceil((MARGIN + 2 * H) / H);
  for (let p = 0; p < points.length; p += 3) {
    const px = points[p], py = points[p + 1], pz = points[p + 2], c = [px, py, pz].map((v, a) => Math.round((v - LO[a]) / H));
    let ray = -1, off = 0; if (py < 0.738) { let best = RAY_HALF; for (let r = 0; r < 4; r++) { const e = Math.abs(px - axisX(r, py)); if (e < best) { best = e; ray = r; off = e; } } }
    for (let k = Math.max(0, c[2] - R); k <= Math.min(N[2] - 1, c[2] + R); k++) for (let j = Math.max(0, c[1] - R); j <= Math.min(N[1] - 1, c[1] + R); j++) for (let i = Math.max(0, c[0] - R); i <= Math.min(N[0] - 1, c[0] + R); i++) {
      const x = LO[0] + i * H, y = LO[1] + j * H, z = LO[2] + k * H, n = id(i, j, k);
      let d = Math.hypot(x - px, y - py, z - pz) - MARGIN;
      if (ray >= 0) d = Math.max(d, Math.abs(x - axisX(ray, y)) - Math.max(0.0069, off + MARGIN)); // keep neighbouring fingers apart
      if (d < F[n]) F[n] = d;
    }
  }
  // blur the field so single structures do not show through as ridges
  for (let pass = 0; pass < 2; pass++) for (const step of [1, N[0], N[0] * N[1]]) { const G = F.slice(); for (let n = step; n < F.length - step; n++) F[n] = (G[n - step] + 2 * G[n] + G[n + step]) / 4; }
  return F;
}

// surface nets: one vertex per cell that the surface crosses, one quad per crossed grid edge
function surface(F) {
  const pos = [], idx = [], cell = new Int32Array(N[0] * N[1] * N[2]).fill(-1), at = (i, j, k) => (k * N[1] + j) * N[0] + i;
  for (let k = 0; k < N[2] - 1; k++) for (let j = 0; j < N[1] - 1; j++) for (let i = 0; i < N[0] - 1; i++) {
    let sx = 0, sy = 0, sz = 0, n = 0;
    for (let a = 0; a < 3; a++) for (let u = 0; u < 2; u++) for (let v = 0; v < 2; v++) {
      const p = [i, j, k]; p[(a + 1) % 3] += u; p[(a + 2) % 3] += v; const q = [...p]; q[a]++;
      const f = F[at(...p)], g = F[at(...q)]; if ((f < 0) === (g < 0)) continue;
      const t = f / (f - g); sx += p[0] + (a === 0 ? t : 0); sy += p[1] + (a === 1 ? t : 0); sz += p[2] + (a === 2 ? t : 0); n++;
    }
    if (n) { cell[at(i, j, k)] = pos.length / 3; pos.push(LO[0] + H * sx / n, LO[1] + H * sy / n, LO[2] + H * sz / n); }
  }
  for (let k = 1; k < N[2] - 1; k++) for (let j = 1; j < N[1] - 1; j++) for (let i = 1; i < N[0] - 1; i++) for (let a = 0; a < 3; a++) {
    const p = [i, j, k], q = [...p]; q[a]++; const f = F[at(...p)] < 0; if (f === (F[at(...q)] < 0)) continue;
    const u = (a + 1) % 3, v = (a + 2) % 3, c = [[1, 1], [0, 1], [0, 0], [1, 0]].map(([du, dv]) => { const r = [...p]; r[u] -= du; r[v] -= dv; return cell[at(...r)]; });
    if (c.some(n => n < 0)) continue;
    if (!f) c.reverse();
    idx.push(c[0], c[1], c[2], c[0], c[2], c[3]);
  }
  return { pos, idx };
}

// keep the part of a triangle list below (or above) the seam height; new seam vertices are collected in `ring`
export function clip(pos, tris, keepBelow, ring, add, level = CUT) {
  const out = [], made = new Map(), y = i => pos[i * 3 + 1] - level, keep = i => (y(i) <= 0) === keepBelow;
  const cross = (a, b) => { const key = a < b ? a + ':' + b : b + ':' + a; let v = made.get(key);
    if (v === undefined) { v = add(a, b, y(a) / (y(a) - y(b))); made.set(key, v); ring.push(v); } return v; };
  for (let t = 0; t < tris.length; t += 3) {
    const poly = [];
    for (let k = 0; k < 3; k++) { const a = tris[t + k], b = tris[t + (k + 1) % 3]; if (keep(a)) poly.push(a); if (keep(a) !== keep(b)) poly.push(cross(a, b)); }
    for (let k = 1; k + 1 < poly.length; k++) out.push(poly[0], poly[k], poly[k + 1]);
  }
  return out;
}

// Split every edge longer than `len` that lies below `top`, so the forearm skin at the join is as fine as the hand. Both
// triangles on an edge split it at the same midpoint, so no gaps open. Midpoints of seam edges are added to `ring`.
export function refine(pos, tris, ring, add, top, len = 0.0028) {
  const onRing = new Set(ring);
  for (let pass = 0; pass < 6; pass++) {
    const made = new Map(), out = [];
    const mid = (a, b) => { const key = a < b ? a + ':' + b : b + ':' + a; let v = made.get(key);
      if (v === undefined) { const d = Math.hypot(pos[a * 3] - pos[b * 3], pos[a * 3 + 1] - pos[b * 3 + 1], pos[a * 3 + 2] - pos[b * 3 + 2]);
        v = d > len && (pos[a * 3 + 1] + pos[b * 3 + 1]) / 2 < top ? add(a, b, 0.5) : -1; made.set(key, v);
        if (v >= 0 && onRing.has(a) && onRing.has(b)) { onRing.add(v); ring.push(v); } }
      return v; };
    for (let t = 0; t < tris.length; t += 3) {
      let c = [tris[t], tris[t + 1], tris[t + 2]], m = [mid(c[0], c[1]), mid(c[1], c[2]), mid(c[2], c[0])];
      const n = m.filter(v => v >= 0).length;
      if (!n) { out.push(...c); continue; }
      // turn the triangle so that the split edges come first
      for (let r = 0; r < 2 && !(m[0] >= 0 && (n !== 2 || m[1] >= 0)); r++) { c = [c[1], c[2], c[0]]; m = [m[1], m[2], m[0]]; }
      const [a, b, d] = c, [x, y, z] = m;
      if (n === 1) out.push(a, x, d, x, b, d);
      else if (n === 2) out.push(x, b, y, a, x, y, a, y, d);
      else out.push(a, x, z, x, b, y, z, y, d, x, y, z);
    }
    tris = out;
    if (![...made.values()].some(v => v >= 0)) break;
  }
  return tris;
}

// The new hand below the seam as { pos, idx, ring }; ring lists its vertices on the seam.
export function buildHand(points, loop) {
  const m = surface(field(points, loop)), n = m.pos.length / 3, nb = Array.from({ length: n }, () => new Set());
  for (let t = 0; t < m.idx.length; t += 3) for (let k = 0; k < 3; k++) { const a = m.idx[t + k], b = m.idx[t + (k + 1) % 3]; nb[a].add(b); nb[b].add(a); }
  let P = m.pos; // Taubin smoothing takes out the grid steps without shrinking the surface
  for (let it = 0; it < 10; it++) for (const f of [0.5, -0.53]) { const Q = P.slice(); for (let w = 0; w < n; w++) { if (!nb[w].size) continue; for (let c = 0; c < 3; c++) { let s = 0; for (const q of nb[w]) s += P[q * 3 + c]; Q[w * 3 + c] += f * (s / nb[w].size - P[w * 3 + c]); } } P = Q; }
  const ring = [], idx = clip(P, m.idx, true, ring, (a, b, t) => { const v = P.length / 3; for (let c = 0; c < 3; c++) P.push(P[a * 3 + c] + (P[b * 3 + c] - P[a * 3 + c]) * t); return v; }, CUT - 0.005); // 5 mm is left for the joining band
  return { pos: P, idx, ring };
}
