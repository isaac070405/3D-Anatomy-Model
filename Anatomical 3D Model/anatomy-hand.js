// Hand pose correction for the fitted skin. The retargeted skin hands leave the wrist angled outward, up to 4 cm from the
// skeleton hand, so finger bones, tendons, vessels and nerves lay outside the skin. The skeleton keeps its anatomical
// position and the skin hand is moved onto it: each skin finger is centred on its finger skeleton, and the
// thumb is turned and lengthened to cover the thumb bones. The sculpted fingers are about 10 mm across after the
// retarget, so they are widened to take the bones and both tendons. Left side, metres; x is mirrored for the right.
// SKIN: centres [y, x, z] of the four fingers as the retarget leaves them (little, ring, middle, index) and the thumb axis.
const SKIN = {
  male: { fingers: [
    [[0.765, 0.267, 0.028], [0.735, 0.260, 0.032], [0.715, 0.257, 0.035]],
    [[0.765, 0.287, 0.027], [0.735, 0.289, 0.030], [0.705, 0.286, 0.034], [0.685, 0.285, 0.038]],
    [[0.765, 0.302, 0.026], [0.735, 0.307, 0.028], [0.705, 0.308, 0.031], [0.685, 0.308, 0.035]],
    [[0.765, 0.318, 0.031], [0.735, 0.326, 0.033], [0.705, 0.328, 0.036]],
  ], thumb: [[0.312, 0.848, 0.030], [0.342, 0.795, 0.052]] },
  female: { fingers: [
    [[0.765, 0.257, 0.018], [0.735, 0.252, 0.026], [0.715, 0.251, 0.030]],
    [[0.765, 0.276, 0.016], [0.735, 0.279, 0.022], [0.705, 0.278, 0.028], [0.685, 0.279, 0.033]],
    [[0.765, 0.292, 0.014], [0.735, 0.298, 0.018], [0.705, 0.301, 0.023], [0.685, 0.302, 0.027]],
    [[0.765, 0.309, 0.017], [0.735, 0.319, 0.019], [0.705, 0.325, 0.024]],
  ], thumb: [[0.312, 0.855, 0.015], [0.340, 0.808, 0.027]] },
};
// the skeleton: x of each finger ray at height y (as built by digit() in anatomy-part1.js), and the thumb from carpus to pad
const BONE_X = y => [0.252 - 0.14 * (0.812 - y), 0.262 - 0.06 * (0.812 - y), 0.272, 0.282 + 0.07 * (0.812 - y)];
const BONE_Z = 0.021, THUMB = [[0.290, 0.820, 0.020], [0.342, 0.727, 0.042]];
// depth factor by height [y, factor]: the sculpted palm thins to a blade above the finger webs
const DEEPEN = [[0.805, 1, 0], [0.795, 1.35, 0], [0.785, 2.2, 0], [0.775, 3.4, 0], [0.765, 3.7, 0]];
// how far each skin fingertip stops short of its bone tip (little, ring, middle, index)
const TIP = [0.007, 0, 0.011, 0.023];

const smooth = (a, b, v) => { const t = Math.min(1, Math.max(0, (v - a) / (b - a))); return t * t * (3 - 2 * t); };
const at = (rows, y) => {
  if (y >= rows[0][0]) return rows[0];
  for (let i = 1; i < rows.length; i++) if (y >= rows[i][0]) { const a = rows[i - 1], b = rows[i], t = (y - b[0]) / (a[0] - b[0]); return [y, b[1] + (a[1] - b[1]) * t, b[2] + (a[2] - b[2]) * t]; }
  return rows[rows.length - 1];
};

// Move one skin point [x, y, z] of the left hand.
export function handPoint(sex, x, y, z) {
  // the female forearm is shallower than the shared internals: ease its front over the palmaris longus tendon
  if (sex === 'female' && x > 0.19) z += 0.016 * smooth(0.82, 0.845, y) * smooth(0.93, 0.89, y) * smooth(0.015, 0.04, z);
  if (y > 0.865 || x < 0.19) return [x, y, z];
  const S = SKIN[sex], c = S.fingers.map(r => at(r, y)), bone = BONE_X(y);
  // fingers: blend the four rays, sharply where the fingers are separate and broadly across the palm
  const d2 = c.map(q => (x - q[1]) ** 2 + (z - q[2]) ** 2), near = Math.min(...d2), sg = 0.005 + 0.009 * smooth(0.76, 0.80, y);
  const t = smooth(0.80, 0.765, y), sx = 1 + 1.15 * t, sz = at(DEEPEN, y)[1];
  let px = 0, pz = 0, dy = 0, sum = 0;
  c.forEach((q, k) => { const w = Math.exp(-(d2[k] - near) / (2 * sg * sg)); sum += w; dy += w * TIP[k]; px += w * (bone[k] + (x - q[1]) * sx); pz += w * (BONE_Z + (z - q[2]) * sz); });
  const al = smooth(0.865, 0.79, y);
  let out = [x + (px / sum - x) * al, y - dy / sum * smooth(0.765, 0.70, y), z + (pz / sum - z) * al];
  // thumb: carry the skin thumb's axis onto the thumb bones
  const [a, b] = S.thumb, u = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], L = Math.hypot(...u), p = [x - a[0], y - a[1], z - a[2]];
  u.forEach((v, i) => u[i] = v / L);
  const s = (p[0] * u[0] + p[1] * u[1] + p[2] * u[2]) / L, sc = Math.min(1.2, Math.max(0, s));
  const r = p.map((v, i) => v - u[i] * s * L), dist = Math.hypot(...p.map((v, i) => v - u[i] * sc * L));
  const wt = smooth(0.030, 0.021, dist) * smooth(0, 0.4, s);
  if (wt > 0) {
    const [ta, tb] = THUMB, v = [tb[0] - ta[0], tb[1] - ta[1], tb[2] - ta[2]], M = Math.hypot(...v);
    v.forEach((q, i) => v[i] = q / M);
    // rotate the radial offset by the rotation that takes u onto v (Rodrigues)
    const k = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]], cs = u[0] * v[0] + u[1] * v[1] + u[2] * v[2];
    const kr = [k[1] * r[2] - k[2] * r[1], k[2] * r[0] - k[0] * r[2], k[0] * r[1] - k[1] * r[0]], kd = k[0] * r[0] + k[1] * r[1] + k[2] * r[2];
    const q = r.map((v2, i) => v2 * cs + kr[i] + k[i] * kd / (1 + cs));
    out = out.map((v2, i) => v2 + (ta[i] + v[i] * s * M + q[i] * 1.75 - (i === 2 ? 0.0025 : 0) - v2) * wt);
  }
  return out;
}
