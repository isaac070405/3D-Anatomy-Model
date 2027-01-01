// Tendons, rebuilt from the Part 3 audit (tendon_targets.csv, Part 3 research).
// Left side, metres: x lateral, y up, z front. anatomy-part1.js mirrors x for the right side.
// Each entry: [label, points from the muscle to the bone, options].
//   w, t    full width and thickness along the course (one number each, or [muscle end, bone end])
//   foot    width of the flare at the bone end
//   c       centre of a rounded bone; the tendon then lies flat against it
// Sizes come from the sources named in tendon_targets.csv. Where no measured value was found (quadriceps width,
// calcaneal width, cuff thickness, hamstring and toe tendons) the value is an estimate.

const d = (v, o = {}) => ({ w: v, t: v, ...o });
const HUM = [0.188, 1.388, 0];

export const TENDONS = [
  // shoulder and arm
  ['Biceps brachii, tendon of long head', [[0.171, 1.396, -0.012], [0.184, 1.417, 0.003], [0.199, 1.413, 0.018], [0.204, 1.39, 0.028], [0.2, 1.37, 0.028]], d(0.0064)],
  ['Biceps brachii, tendon of insertion', [[0.242, 1.12, 0.018], [0.248, 1.085, 0.02], [0.2495, 1.06, 0.016], [0.249, 1.04, 0.0135]], { w: [0.009, 0.011], t: [0.007, 0.004] }],
  ['Triceps brachii, tendon', [[0.231, 1.14, -0.028], [0.2315, 1.115, -0.0265], [0.232, 1.0902, -0.0279], [0.232, 1.079, -0.0265]], { w: [0.02, 0.0237], t: 0.0068 }],
  ['Brachialis, tendon', [[0.238, 1.08, 0.021], [0.2385, 1.065, 0.0185], [0.2375, 1.05, 0.0095]], { w: 0.009, t: 0.005 }],
  ['Pronator teres, tendon', [[0.258, 0.97, 0.016], [0.266, 0.955, 0.014], [0.268, 0.94, 0.011]], d(0.006)],
  ['Supraspinatus, tendon', [[0.1645, 1.415, -0.0222], [0.1799, 1.418, -0.0122], [0.2109, 1.4192, -0.0023], [0.208, 1.3905, 0.003]], { w: [0.012, 0.012], foot: 0.018, t: 0.004, c: HUM }],
  ['Infraspinatus, tendon', [[0.1714, 1.3825, -0.0539], [0.1878, 1.3867, -0.028], [0.2038, 1.3868, -0.0214], [0.2115, 1.382, -0.006]], { w: [0.014, 0.014], foot: 0.022, t: 0.004, c: HUM }],
  ['Teres minor, tendon', [[0.175, 1.345, -0.058], [0.187, 1.357, -0.036], [0.2001, 1.3668, -0.0251], [0.2095, 1.3705, -0.007]], { w: [0.009, 0.01], foot: 0.018, t: 0.004, c: HUM }],
  ['Subscapularis, tendon', [[0.162, 1.362, 0.01], [0.175, 1.373, 0.026], [0.188, 1.374, 0.0265], [0.1945, 1.372, 0.0245]], { w: [0.014, 0.014], foot: 0.02, t: 0.004, c: HUM }],
  ['Latissimus dorsi, tendon', [[0.178, 1.325, -0.01], [0.184, 1.332, 0.004], [0.194, 1.338, 0.0125]], { w: 0.012, t: 0.0025 }],

  // forearm: flexors
  ['Brachioradialis, tendon', [[0.268, 0.93, 0.026], [0.278, 0.89, 0.0275], [0.2835, 0.862, 0.0265], [0.2835, 0.848, 0.025]], { w: [0.0044, 0.006], foot: 0.011, t: [0.0044, 0.002] }],
  ['Flexor carpi radialis, tendon', [[0.2621, 0.9001, 0.0264], [0.2681, 0.862, 0.0353], [0.275, 0.838, 0.037], [0.278, 0.822, 0.036], [0.2805, 0.808, 0.0255]], d(0.0044)],
  ['Palmaris longus, tendon', [[0.256, 0.92, 0.03], [0.25, 0.87, 0.038], [0.262, 0.848, 0.039], [0.268, 0.836, 0.0385]], { w: 0.0042, t: 0.0025 }],
  ['Flexor carpi ulnaris, tendon', [[0.246, 0.89, 0.004], [0.244, 0.864, 0.022], [0.255, 0.836, 0.025]], d(0.0055)],
  ['Flexor pollicis longus, tendon', [[0.268, 0.88, 0.026], [0.272, 0.852, 0.034], [0.282, 0.828, 0.036], [0.3085, 0.779, 0.037], [0.325, 0.753, 0.044], [0.333, 0.74, 0.047]], d(0.0044)],
  ['Abductor pollicis longus, tendon', [[0.274, 0.88, 0.02], [0.288, 0.858, 0.025], [0.298, 0.832, 0.027], [0.297, 0.81, 0.025]], d(0.0048)],

  // forearm: extensors
  ['Extensor carpi radialis longus, tendon', [[0.272, 0.88, 0.01], [0.281, 0.85, 0.002], [0.2815, 0.83, 0.002], [0.2825, 0.807, 0.0105]], d(0.0044)],
  ['Extensor carpi radialis brevis, tendon', [[0.268, 0.92, 0.0], [0.27, 0.87, -0.002], [0.272, 0.835, 0.0], [0.272, 0.805, 0.0105]], d(0.004)],
  ['Extensor carpi ulnaris, tendon', [[0.252, 0.93, -0.0225], [0.2535, 0.88, -0.0185], [0.2541, 0.8472, -0.0166], [0.2486, 0.8291, 0.0], [0.2495, 0.8115, 0.011]], d(0.0044)],
  ['Extensor digiti minimi, tendon', [[0.257, 0.905, -0.0205], [0.2605, 0.865, -0.0195], [0.2617, 0.8475, -0.0169], [0.2537, 0.8245, 0.0026], [0.2495, 0.79, 0.0105], [0.2455, 0.764, 0.0095], [0.243, 0.75, 0.0104], [0.24, 0.73, 0.0111], [0.2385, 0.7205, 0.0125]], { w: 0.003, t: 0.0022 }],
  ['Extensor indicis, tendon', [[0.263, 0.885, -0.01], [0.2665, 0.858, -0.007], [0.2713, 0.83, 0.002], [0.2793, 0.79, 0.009], [0.2835, 0.75, 0.0095], [0.286, 0.735, 0.0105]], { w: 0.003, t: 0.0022 }],
  ['Extensor pollicis longus, tendon', [[0.262, 0.91, -0.008], [0.268, 0.87, 0.0], [0.2735, 0.848, 0.004], [0.287, 0.828, 0.008], [0.302, 0.8, 0.018], [0.314, 0.781, 0.025], [0.324, 0.764, 0.031], [0.3325, 0.75, 0.036], [0.3385, 0.7425, 0.04]], d(0.0034)],
  ['Extensor pollicis brevis, tendon', [[0.272, 0.9, 0.008], [0.284, 0.862, 0.012], [0.2894, 0.8435, 0.0133], [0.2986, 0.8204, 0.017], [0.3082, 0.7961, 0.024], [0.3157, 0.7785, 0.029], [0.3185, 0.7725, 0.031]], d(0.003)],

  // shoulder girdle
  // hip
  ['Gluteus medius, tendon', [[0.14, 0.885, -0.022], [0.138, 0.86, -0.016], [0.1345, 0.836, -0.006]], { w: [0.012, 0.012], foot: 0.02, t: 0.005 }],
  ['Gluteus minimus, tendon', [[0.127, 0.875, -0.003], [0.128, 0.855, 0.006], [0.1235, 0.836, 0.013]], { w: 0.008, foot: 0.012, t: 0.004 }],
  ['Iliopsoas, tendon', [[0.086, 0.868, 0.044], [0.089, 0.84, 0.035], [0.082, 0.8207, 0.0263], [0.0935, 0.806, 0.004]], { w: 0.012, foot: 0.015, t: 0.007 }],

  // thigh and knee
  ['Quadriceps tendon', [[0.098, 0.548, 0.04], [0.098, 0.51, 0.0395], [0.098, 0.489, 0.04]], { w: [0.036, 0.03], t: 0.0075 }],
  ['Patellar ligament', [[0.098, 0.449, 0.044], [0.098, 0.437, 0.039], [0.098, 0.429, 0.0325]], { w: [0.03, 0.024], t: [0.0032, 0.005] }],
  ['Biceps femoris, tendon', [[0.121, 0.52, -0.034], [0.1265, 0.485, -0.0355], [0.1285, 0.462, -0.0255], [0.1285, 0.4445, -0.0178]], { w: [0.007, 0.006], foot: 0.012, t: 0.005 }],
  ['Semimembranosus, tendon', [[0.0865, 0.51, -0.038], [0.0816, 0.4749, -0.0379], [0.0796, 0.4549, -0.0329], [0.0795, 0.4435, -0.0245], [0.0815, 0.4425, -0.0215]], { w: 0.008, foot: 0.013, t: 0.0055 }],
  ['Semitendinosus, tendon', [[0.083, 0.5, -0.037], [0.0685, 0.47, -0.0365], [0.0605, 0.448, -0.018], [0.066, 0.42, 0.0], [0.0835, 0.396, 0.008]], d(0.004)],
  ['Gracilis, tendon', [[0.0727, 0.5001, -0.0221], [0.0652, 0.4721, -0.0181], [0.0615, 0.448, -0.008], [0.069, 0.425, 0.008], [0.0835, 0.405, 0.01]], d(0.0036)],
  ['Sartorius, gracilis and semitendinosus (pes anserinus)', [[0.08, 0.463, 0.02], [0.0765, 0.435, 0.022], [0.0835, 0.41, 0.0135]], { w: [0.007, 0.012], foot: 0.02, t: 0.0025 }],
  ['Adductor magnus, tendon', [[0.086, 0.56, -0.019], [0.082, 0.525, -0.016], [0.0785, 0.503, -0.01], [0.0785, 0.4935, -0.008]], d(0.005)],
  ['Popliteus, tendon', [[0.112, 0.447, -0.0305], [0.122, 0.455, -0.032], [0.131, 0.463, -0.022], [0.1295, 0.4665, -0.009]], { w: 0.006, t: 0.0035 }],

  // ankle and foot
  ['Calcaneal (Achilles) tendon', [[0.102, 0.22, -0.026], [0.103, 0.14, -0.03], [0.104, 0.08, -0.046], [0.104, 0.042, -0.069]], { w: [0.022, 0.013], foot: 0.021, t: [0.004, 0.006] }],
  ['Plantaris, tendon', [[0.109, 0.4, -0.03], [0.1, 0.3, -0.0345], [0.0945, 0.2, -0.033], [0.0935, 0.11, -0.036], [0.0935, 0.07, -0.046], [0.0935, 0.049, -0.055]], { w: 0.0024, t: 0.001 }],
  ['Tibialis anterior, tendon', [[0.097, 0.16, 0.026], [0.093, 0.1, 0.02], [0.092, 0.05, 0.04], [0.0905, 0.035, 0.056]], { w: [0.007, 0.008], foot: 0.012, t: 0.004 }],
  ['Extensor hallucis longus, tendon', [[0.1, 0.18, 0.023], [0.099, 0.09, 0.032], [0.094, 0.052, 0.062], [0.0925, 0.033, 0.095], [0.0915, 0.0282, 0.1191], [0.0906, 0.0237, 0.14], [0.0906, 0.0223, 0.1537], [0.09, 0.018, 0.159]], d(0.004)],
  ['Fibularis longus, tendon', [[0.1195, 0.15, -0.0205], [0.1205, 0.09, -0.025], [0.119, 0.062, -0.0265], [0.1255, 0.042, -0.006], [0.128, 0.022, 0.012], [0.12, 0.0105, 0.026], [0.109, 0.0095, 0.042], [0.099, 0.0085, 0.058]], d(0.0048)],
  ['Fibularis brevis, tendon', [[0.1185, 0.14, -0.02], [0.1185, 0.09, -0.0215], [0.1186, 0.065, -0.0249], [0.1282, 0.0446, -0.0072], [0.1335, 0.034, 0.02], [0.1335, 0.024, 0.045], [0.1335, 0.018, 0.062]], d(0.0044)],
  ['Fibularis tertius, tendon', [[0.114, 0.12, 0.022], [0.118, 0.06, 0.03], [0.124, 0.032, 0.05], [0.128, 0.025, 0.08]], d(0.0034)],
  ['Tibialis posterior, tendon (behind medial malleolus to navicular tuberosity)', [[0.096, 0.13, -0.0205], [0.088, 0.09, -0.0225], [0.08, 0.0702, -0.015], [0.075, 0.0522, 0.004], [0.0729, 0.0399, 0.0189], [0.079, 0.0285, 0.03]], { w: [0.007, 0.007], foot: 0.012, t: [0.005, 0.0035] }],
  ['Flexor hallucis longus, tendon (groove on talus, under sustentaculum tali)', [[0.106, 0.14, -0.0245], [0.103, 0.09, -0.027], [0.0906, 0.06, -0.0321], [0.0786, 0.0322, -0.0166], [0.0839, 0.0113, 0.0098], [0.091, 0.004, 0.05], [0.0915, 0.0, 0.1], [0.0892, -0.0037, 0.1288], [0.0898, 0.001, 0.153]], d(0.005)],
  ['Flexor digitorum longus, tendon', [[0.092, 0.16, -0.018], [0.089, 0.09, -0.022], [0.079, 0.06, -0.018], [0.079, 0.024, 0.0], [0.098, 0.006, 0.04]], d(0.0055)],
];

// flexor digitorum longus slips to toes 2 to 5
[[0.1015, 0.16], [0.112, 0.154], [0.122, 0.144], [0.133, 0.137]].forEach(([x, z]) => TENDONS.push(['Flexor digitorum longus, tendon', [[0.098, 0.006, 0.04], [(0.098 + x) / 2, 0.005, 0.078], [x, 0.004, 0.11], [x, 0.001, z]], d(0.0032)]));

// extensor digitorum longus: one slip to the middle and distal phalanges of each of toes 2 to 5
[
  [[0.108, 0.17, 0.027], [0.1055, 0.1, 0.034], [0.103, 0.052, 0.062], [0.101, 0.031, 0.095], [0.102, 0.0255, 0.1265], [0.1021, 0.022, 0.1553], [0.102, 0.014, 0.1715]],
  [[0.109, 0.17, 0.027], [0.1072, 0.1, 0.034], [0.109, 0.052, 0.062], [0.111, 0.031, 0.095], [0.112, 0.0255, 0.123], [0.1121, 0.0232, 0.1473], [0.112, 0.0142, 0.1615]],
  [[0.11, 0.17, 0.027], [0.1089, 0.1, 0.034], [0.115, 0.052, 0.062], [0.121, 0.031, 0.095], [0.122, 0.0259, 0.1171], [0.122, 0.0237, 0.1415], [0.122, 0.0142, 0.155]],
  [[0.111, 0.17, 0.027], [0.1106, 0.1, 0.034], [0.121, 0.052, 0.062], [0.132, 0.031, 0.095], [0.1331, 0.0259, 0.1141], [0.1333, 0.0225, 0.1359], [0.133, 0.0147, 0.148]],
].forEach(p => TENDONS.push(['Extensor digitorum longus, tendon', p, { w: [0.0034, 0.0028], t: [0.0028, 0.002] }]));

// fingers 2 to 5, index first
const FDP = [
  [[0.2611, 0.9002, 0.0259], [0.2684, 0.8521, 0.0337], [0.2776, 0.7999, 0.0308], [0.2845, 0.75, 0.0265], [0.288, 0.733, 0.0261], [0.289, 0.7093, 0.0258], [0.2905, 0.6925, 0.0236]],
  [[0.2587, 0.9001, 0.0253], [0.2659, 0.852, 0.034], [0.2714, 0.7998, 0.031], [0.272, 0.752, 0.0269], [0.272, 0.733, 0.0261], [0.272, 0.7041, 0.0277], [0.272, 0.685, 0.0236]],
  [[0.2567, 0.9, 0.0245], [0.2636, 0.852, 0.0337], [0.2627, 0.7999, 0.0306], [0.259, 0.758, 0.0265], [0.258, 0.74, 0.026], [0.256, 0.7147, 0.0271], [0.255, 0.696, 0.0236]],
  [[0.2547, 0.9, 0.024], [0.2619, 0.852, 0.0338], [0.2569, 0.7998, 0.031], [0.2465, 0.764, 0.0265], [0.243, 0.751, 0.0255], [0.241, 0.7323, 0.0257], [0.239, 0.7175, 0.0236]],
];
// superficialis: the common course, then the point where the two slips pass to the sides of the middle phalanx
const FDS = [
  [[0.2653, 0.895, 0.03], [0.2693, 0.852, 0.0358], [0.2775, 0.8, 0.033], [0.2845, 0.75, 0.0308], [0.2858, 0.7336, 0.0336], [0.285, 0.711, 0.0215]],
  [[0.2631, 0.895, 0.03], [0.2671, 0.852, 0.0358], [0.2715, 0.8, 0.033], [0.272, 0.752, 0.0308], [0.2699, 0.7336, 0.0334], [0.268, 0.708, 0.0215]],
  [[0.2609, 0.895, 0.03], [0.2649, 0.852, 0.0358], [0.263, 0.8, 0.033], [0.259, 0.758, 0.0308], [0.2563, 0.7405, 0.0325], [0.252, 0.718, 0.0215]],
  [[0.2587, 0.895, 0.03], [0.2627, 0.852, 0.0358], [0.2565, 0.8, 0.033], [0.2465, 0.764, 0.0308], [0.2419, 0.751, 0.0313], [0.237, 0.732, 0.0215]],
];
// the finger bones splay from the palm (digit() in anatomy-part1.js): carry each finger's points sideways with them, index first
const SPLAY = [0.08, 0, -0.06, -0.16], splay = (k, p) => [p[0] + SPLAY[k] * Math.max(0, 0.812 - p[1]), p[1], p[2]];
[FDP, FDS].forEach(set => set.forEach((ray, k) => ray.forEach((p, i) => ray[i] = splay(k, p))));
FDP.forEach(p => TENDONS.push(['Flexor digitorum profundus, tendon', p, { w: [0.0032, 0.0032], foot: 0.0055, t: [0.0032, 0.0022] }]));
FDS.forEach((p, i) => {
  const split = p[p.length - 2], end = p[p.length - 1], mid = (split[1] + end[1]) / 2;
  const axis = y => [0.282, 0.272, 0.262, 0.252][i] + [0.15, 0, -0.12, -0.3][i] * (0.812 - y); // centre line of the finger
  TENDONS.push(['Flexor digitorum superficialis, tendon', p.slice(0, -1), { w: [0.0034, 0.0044], t: [0.0032, 0.0022] }]);
  for (const side of [-1, 1]) TENDONS.push(['Flexor digitorum superficialis, tendon', [split, [axis(mid) + side * 0.005, mid, 0.0262], [axis(end[1]) + side * 0.0052, end[1], 0.0205]], { w: 0.0024, t: 0.0019 }]);
});

// extensor digitorum (forearm): under the retinaculum, then along the dorsum of fingers 2 to 5
{ const DG4 = [[0.282, 0.15, [0.062, 0.032, 0.019, 0.016]], [0.272, 0, [0.06, 0.036, 0.022, 0.017]], [0.262, -0.12, [0.054, 0.033, 0.021, 0.016]], [0.252, -0.3, [0.048, 0.025, 0.014, 0.014]]];
  const onDigit = (k, a) => { const [x0, dx] = DG4[k], n = Math.hypot(dx, 1); return [x0 + dx / n * a, 0.812 - a / n]; };
  DG4.forEach(([, , ls], k) => { const xw = [0.2735, 0.2655, 0.2575, 0.249][k], zw = [-0.003, -0.006, -0.016, -0.018][k], m = onDigit(k, ls[0] * 0.15), p1 = onDigit(k, ls[0] + 0.012), p2 = onDigit(k, ls[0] + ls[1] + 0.004), p3 = onDigit(k, ls[0] + ls[1] + ls[2] + 0.0045);
    TENDONS.push(['Extensor digitorum (forearm), tendon', [[0.262, 0.905, -0.016], [(0.262 + xw) / 2, 0.88, (-0.016 + zw) / 2], [xw, 0.858, zw], [xw, 0.84, zw * 0.8], [m[0], m[1], 0.0085], [p1[0], p1[1], 0.0105], [p2[0], p2[1], 0.0115], [p3[0], p3[1], 0.0125]], { w: [0.0034, 0.0038], t: [0.003, 0.0018] }]); }); }

for (const t of TENDONS) { const k = ['Extensor indicis, tendon', '', '', 'Extensor digiti minimi, tendon'].indexOf(t[0]); if (k >= 0) t[1] = t[1].map(p => splay(k, p)); }

// pectoralis major: a flat sheet between an upper and a lower edge, attached to the lateral lip of the intertubercular groove
export const PEC = [
  [[0.19, 1.348, 0.03], [0.198, 1.344, 0.022], [0.2055, 1.34, 0.0145]],
  [[0.195, 1.285, 0.034], [0.206, 1.278, 0.024], [0.214, 1.268, 0.0165]],
];

// Flattened tube along a centripetal curve, closed at both ends.
export function tendonGeo(THREE, pts, o) {
  const V3 = p => new THREE.Vector3(...p), c = new THREE.CatmullRomCurve3(pts.map(V3), false, 'centripetal'), C = o.c && V3(o.c);
  const nu = Math.max(24, pts.length * 10), nv = 14, pos = [], idx = [], at = (v, u) => Array.isArray(v) ? v[0] + (v[1] - v[0]) * u : v;
  for (let i = 0; i <= nu; i++) {
    const u = i / nu, p = c.getPointAt(u), T = c.getTangentAt(u).normalize();
    let N = C ? p.clone().sub(C) : new THREE.Vector3(0, 0, 1);
    if (Math.abs(N.clone().normalize().dot(T)) > 0.9) N.set(0, 1, 0);
    N.addScaledVector(T, -N.dot(T)).normalize();
    const S = new THREE.Vector3().crossVectors(N, T).normalize();
    let w = at(o.w, u), t = at(o.t, u);
    if (o.foot) { const k = Math.max(0, (u - 0.75) / 0.25); w += (o.foot - w) * k * k; }
    for (let j = 0; j <= nv; j++) { const a = j / nv * Math.PI * 2, q = p.clone().addScaledVector(S, Math.cos(a) * w / 2).addScaledVector(N, Math.sin(a) * t / 2); pos.push(q.x, q.y, q.z); }
  }
  for (let i = 0; i < nu; i++) for (let j = 0; j < nv; j++) { const a = i * (nv + 1) + j, b = a + nv + 1; idx.push(a, a + 1, b, b, a + 1, b + 1); }
  for (const [ring, u, flip] of [[0, 0, true], [nu * (nv + 1), 1, false]]) {
    const k = pos.length / 3, p = c.getPointAt(u); pos.push(p.x, p.y, p.z);
    for (let j = 0; j < nv; j++) idx.push(k, ring + j + (flip ? 1 : 0), ring + j + (flip ? 0 : 1));
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals(); return g;
}

// Sheet of thickness th between two edge curves.
export function sheetGeo(THREE, A, B, th) {
  const cv = p => new THREE.CatmullRomCurve3(p.map(q => new THREE.Vector3(...q))), a = cv(A), b = cv(B), nu = 12, nv = 16, pos = [], idx = [];
  const at = (u, v) => a.getPoint(u).lerp(b.getPoint(u), v);
  for (const side of [-1, 1]) for (let i = 0; i <= nu; i++) for (let j = 0; j <= nv; j++) {
    const u = i / nu, v = j / nv, p = at(u, v);
    const du = at(Math.min(1, u + 0.02), v).sub(at(Math.max(0, u - 0.02), v)), dv = at(u, Math.min(1, v + 0.02)).sub(at(u, Math.max(0, v - 0.02)));
    p.addScaledVector(du.cross(dv).normalize(), side * th / 2); pos.push(p.x, p.y, p.z);
  }
  const n = (nu + 1) * (nv + 1), id = (s, i, j) => s * n + i * (nv + 1) + j;
  for (let i = 0; i < nu; i++) for (let j = 0; j < nv; j++) for (const s of [0, 1]) {
    const q = [id(s, i, j), id(s, i + 1, j), id(s, i + 1, j + 1), id(s, i, j + 1)];
    if (s) idx.push(q[0], q[1], q[2], q[0], q[2], q[3]); else idx.push(q[0], q[2], q[1], q[0], q[3], q[2]);
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setIndex(idx); g.computeVertexNormals(); return g;
}
