# Part 3: tendon audit and literature targets

Phase 1 only. No model code was changed. Model commit audited: `57e7a7a` (28 December 2026).

**Phase 2 status (30 December 2026).** Items 1 to 6 are built. The hand skin was refitted to the bones first, so the cause described below no longer applies. The CSV files and the text below describe the model before that change. See `figures/after_*.jpg`.

## Files

| File | Content |
|---|---|
| `tendon_audit.csv` | 39 tendon labels (55 meshes per side) and 132 muscle entries without a tendon |
| `tendon_targets.csv` | 46 proposed tendon paths or landmarks, with literature sizes and measured bone clearance |
| `source_register.csv` | 45 sources: 44 used, 1 screened with no value taken |
| `figures/` | Viewer photographs of the current model |

Coordinates are in metres for the left side: x is lateral, y is up, z is forward. Mirror x for the right side.

## Terms

- **Tendon**: cord or sheet that joins muscle to bone. **Aponeurosis**: a broad flat tendon.
- **Origin** and **insertion**: the fixed and the moving attachment. **Footprint**: the area of bone a tendon covers.
- **Retinaculum**: a strap that holds tendons against bone. **Extensor compartments**: the six tunnels under the strap at the back of the wrist.

## Method

- The viewer was served locally and opened in Chromium with Playwright, in English, with the full model shown.
- World coordinates of every bone, muscle and skin mesh were read from the running page, after `coverMuscles` had moved them.
- A point counts as inside a bone when the winding number of the bone mesh around it exceeds 0.5.
- A tendon ring counts as collapsed when its short axis is under 60% of its long axis.
- Distances to bone are measured from the tendon centre line, so subtract the radius for the visible gap.
- Origins and insertions are standard anatomy. Sizes carry a source ID.

## Checked and not checked

- Checked in the viewer: all 39 tendon labels on the left side, photographed from four directions. Tensor veli palatini is hidden by bone in all four.
- Checked in the viewer: 18 muscles without a tendon individually, and 9 more in regional views.
- Checked by measurement only: the right side (its collapse and bone overlap closely match the left).
- Not checked: 78 of the 79 entries with priority `none`, 22 other muscles that were measured only, the female setting beyond one hand photograph, explode mode, and the look of the proposed paths.
- The privacy dialog button reads "Show everything" in English. "Show all" is not on the page.

## Main cause of the hand damage

The finger bones do not sit inside the finger skin. In the male model every sampled point of the distal phalanges of the index, middle, ring and little fingers is outside the skin on at least one bone mesh. `coverMuscles` pulls tendon vertices to the nearest skin, which is often the next finger. Rebuilt finger tendons need `userData.noCover`, as the perineal muscles already use, or they will collapse again. They will then show outside the skin wherever the bones already do.

## Evidence limits

- Scite refused every call because it needs a paid plan. All 45 records were matched exactly by OpenAlex `resolve_references` and read in PubMed.
- Most values come from abstracts. `source_register.csv` states what was read for each source.
- Upper limb diameters marked as a regional mean are circles with the same area as the mean cross-section in T01. They are not values for that tendon.
- Per-tendon areas for 31 upper limb and 19 lower limb tissues exist in the T01 data set (https://doi.org/10.7910/DVN/LXN3EH) and the T45 supplement. Neither could be opened here.
- No verified size was found for fibularis longus and brevis, extensor hallucis longus, the distal hamstring tendons, popliteus or gluteus minimus.
- T14 and T15 disagree on the supraspinatus footprint (23 x 16 mm against 12.6 x 6.9 mm).

## Top 15 refinements

| Rank | Refinement | Fault in the model | Evidence |
|--:|---|---|---|
| 1 | Finger flexors (profundus, superficialis) | Fused sheets across the palm; 24 to 43% collapsed; ends 5 to 11 mm from bone | T09, T10 |
| 2 | Extensor digitorum in the fingers | 45 to 56% collapsed into fragments, partly inside bone | T03, T04 |
| 3 | Quadriceps tendon and patellar ligament | Round tubes 22 and 15 mm thick, against 7 to 8 and 3 to 5 mm | T30, T31 |
| 4 | Rotator cuff, four tendons | Tubes start 9 to 31 mm from their muscles | T14, T15, T16 |
| 5 | Thumb and index extensors (longus, brevis, indicis) | Muscles and tendons absent | T02, T04, T05, T06 |
| 6 | Extensor carpi ulnaris and digiti minimi | Muscles and tendons absent | T02, T03, T08 |
| 7 | Long toe extensors | Stop at the metatarsals; one slip goes to the wrong toe | T02, T41 |
| 8 | Fibularis longus and brevis | About 30% inside bone; longus never crosses the sole | T33, T34 |
| 9 | Pes anserinus | One stub for three tendons; ends 9 mm from the tibia | T32 |
| 10 | Biceps femoris and semimembranosus | No tendons; biceps ends on the femur | T25, T27, T28 |
| 11 | Pectoralis major | Tube floats 13 to 18 mm from the humerus | T17 |
| 12 | Tibialis posterior | 31% inside the talus and navicular | T35 |
| 13 | Gluteus medius and minimus | No tendons; medius ends 12 mm from the femur | T22, T23 |
| 14 | Plantaris and calcaneal tendon | Plantaris stops about 10 cm above the heel; calcaneal tendon is a plain tube | T02, T37, T38 |
| 15 | Iliopsoas | No tendon, and the lesser trochanter is missing | T24 |

The ranking is a judgement from two things: how easily the fault is seen with muscles and bones on, and how wrong the attachment is.
