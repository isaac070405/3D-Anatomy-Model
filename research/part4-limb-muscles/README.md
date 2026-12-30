# Part 4: limb muscle audit and literature targets

Phase 1 only. No model code was changed. Model commit audited: `57e7a7a` (28 December 2026).

**Phase 2 status (30 December 2026).** Items 1 and 2 are fixed by a true inside test in `coverMuscles`. Extensor carpi ulnaris, extensor digiti minimi, both thumb extensors and extensor indicis (item 4) were added with the tendon work. The CSV files and the text below describe the model before these changes. See `figures/after_arm_thigh.jpg`.

## Files

| File | Content |
|---|---|
| `muscle_audit.csv` | 83 limb muscle labels in the model and 26 muscles or muscle groups that are absent |
| `muscle_targets.csv` | 75 targets: 41 with a proposed path and size, 34 with an action and a size only |
| `source_register.csv` | 39 sources: 28 used, 11 screened with no value taken |
| `figures/` | Viewer photographs: 12 sheets of single muscles and two comparison figures |

The set covers the arm, forearm, hand, hip, thigh, leg and foot, plus the trunk muscles that move the shoulder. Coordinates are in metres for the left side: x is lateral, y is up, z is forward. Mirror x for the right side.

## Terms

- **Belly**: the fleshy part of a muscle. **Origin** and **insertion**: its fixed and its moving attachment.
- **Intrinsic muscle**: a muscle that starts and ends within the hand or foot. **Thenar**: the thumb pad. **Hypothenar**: the pad on the little finger side.
- **Rotator cuff**: supraspinatus, infraspinatus, teres minor and subscapularis, the four muscles that hold the shoulder joint.
- **Adductors**: the inner thigh muscles that draw the leg inward.

## Method

- The viewer was served locally and opened in Chromium with Playwright, in English, with the full model shown.
- World coordinates of every bone, muscle and skin mesh were read from the running page.
- A second copy was read with the two `coverMuscles` calls removed by the test server. The difference between the copies is the shift caused by the skin fit. The repository file was not edited.
- Volume is the enclosed volume of the mesh. Single open sheets have no volume, so none is given.
- A point counts as inside a bone when the winding number of the bone mesh around it exceeds 0.5.
- Cadaver mass was turned into volume by dividing by 1.056 g/cm3, the muscle density used in M30.
- Proposed paths start and end 1 mm from the named bone where a bone is named. Width and depth follow from the target volume and the path length for a tapered ellipse.
- Origins and insertions are standard anatomy. Sizes carry a source ID.

## Checked and not checked

- Checked in the viewer: all 83 muscles on the left side, each photographed alone with the bones from four directions, and six regions together. Pronator quadratus, the gemelli, quadratus femoris and extensor digitorum brevis are mostly hidden by bone.
- Checked in the viewer without the skin fit: the arm, inner thigh and hip.
- Checked by measurement only: volume and skin-fit shift on the right side. The sides match closely except for the acromial deltoid, which is intact on the left and shifted 61 mm on the right.
- Checked in the label list only: the 26 absent entries.
- Not checked: the look of the proposed paths, overlap between neighbouring muscles, whether the skin can hold the larger volumes, the female setting, and explode mode.
- Skin distances in `muscle_targets.csv` near the armpit, groin and hand are unreliable, because the nearest skin point can belong to another body part.

## Main cause of the arm and thigh damage

`coverMuscles` moves each muscle point behind the nearest skin. It may choose skin from the wrong body part.

- **Arm.** The rule accepts trunk skin for arm muscles. All 252 strongly shifted points of brachialis were nearest to trunk skin.
- **Deltoid and coracobrachialis.** The region is set by the centre of each muscle. These centres fall just inside the trunk limit (x below 0.19 m), so only trunk skin is searched.
- **Inner thigh.** Adductor and gracilis points were drawn to skin 0 to 11 mm from the midline that faces the thigh. From its position this is probably the external genital surface. That identity is inferred, not confirmed.

Without the fit, the same muscles are smooth and close to normal in shape. The fit also inflates them: biceps brachii goes from 184 to 276 cm3, against 178.7 cm3 in older men (M01). A limit to skin of the same limb, with a cap on each shift, should repair 15 muscles without redrawing them. This has not been tested.

## Evidence limits

- Scite refuses calls without a paid plan. All 39 records were matched exactly by OpenAlex `resolve_references` and read in PubMed.
- Tables were read through a page reader that returns extracted text. Twenty-four key values were read twice and agreed. The rest were read once.
- Upper limb volumes come from men with a mean age of 75 years (M01). Young adults are probably larger, so the model gaps are probably underestimated. M02 covers young adults, but only its abstract was available.
- Thigh and leg volumes come from ten young adults of both sexes (M03). Cadaver data (M04) are much lower for some muscles: vastus intermedius is about 163 cm3 in M04 and 521 cm3 in M03.
- Forearm extensors and hand muscles rest on one donor (M11). Several small foot muscles rest on one volunteer (M08). Extensor digiti minimi, tensor fasciae latae and plantaris rest on one donor aged 104 years (M12).
- M22 and M23 disagree on whether gluteus maximus inserts mainly on the femur or the fascia lata.
- M24 gives hip abductor volumes far below every other source, so they were not used.
- No size was found for flexor digiti minimi brevis of the hand or extensor hallucis brevis. Articularis genus was not searched.
- Twelve proposed paths still overlap bone by 0.9 to 10.4 mm at full size, worst for iliacus and adductor pollicis. The `note` column marks them. The model bones are simple solids, so exact contact is not possible everywhere.

## Top 15 refinements

| Rank | Refinement | Fault in the model | Evidence |
|--:|---|---|---|
| 1 | Upper arm: biceps, triceps, brachialis, deltoid, coracobrachialis | Torn into flaps; points shifted 23 to 76 mm by the skin fit | M01, M17 |
| 2 | Inner thigh: three adductors, gracilis, vastus medialis | Sheets reach the midline; shifted 67 to 84 mm; one spike | M03, M27, M28 |
| 3 | Sole of the foot | No muscle at all; seven muscles, about 93 cm3 in young men | M07, M09 |
| 4 | Missing extensors: carpi ulnaris, digiti minimi, pollicis longus and brevis, indicis | Absent; the back of the forearm is half bare | M11, M12 |
| 5 | Gluteus medius and minimus | Stand 47 and 25 mm from the ilium; medius has 37% of the reference volume | M04, M06 |
| 6 | Rotator cuff, four bellies | Three float 20 to 26 mm off the scapula; subscapularis has 25% of the volume | M01, M20, M21 |
| 7 | Hand: thumb pad, adductor pollicis, little finger pad | One misplaced lump; the rest absent | M11, M14 |
| 8 | Gluteus maximus | Ends at the ischium and never reaches the femur | M04, M22, M23 |
| 9 | Iliacus | Passes through the ilium to its outer side; ends 21 mm from the femur | M04 |
| 10 | Deep forearm: flexor digitorum profundus, pronator quadratus, supinator, flexor and abductor pollicis longus | 45 to 74% of the surface inside bone; pronator quadratus is 0.5 against 8.2 cm3 | M01, M18, M19 |
| 11 | Biceps femoris, short head | Free spindle 12 mm from the femur, ending in the condyle; 19% of the volume | M03, M04 |
| 12 | Extensor digitorum brevis | Trapped between tarsal bones, 67% inside bone | M08 |
| 13 | Deep hip rotators and obturator externus | Slivers of 5 to 24% of the volume; externus absent | M06, M25, M26 |
| 14 | Vastus lateralis and intermedius, soleus | 32%, 15% and 40% of the reference volume | M03, M04 |
| 15 | Front and side of the leg | Long extensors start on the tibia, not the fibula; fibularis muscles 40 to 44% inside the fibula | M03, M30 |

The ranking is a judgement from two things: how easily the fault is seen with muscles and bones on, and how wrong the attachment or size is.
