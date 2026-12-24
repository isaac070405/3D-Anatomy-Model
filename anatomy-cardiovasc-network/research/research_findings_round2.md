# Adult cardiovascular measurements, round 2

The table `research_findings_round2.csv` holds 344 rows: 295 measurements from 166 sources and 49 "none found" entries. Every value was matched by code to the abstract, sentence or table cell that prints it.

## Methods

- Searches covered PubMed, PubMed Central full text, Europe PMC, Scholar Gateway and Scite. Queries for unresolved items are listed in their CSV rows.
- Each quote is a fragment of at most 15 words around the number. The full sentence sits in the abstract or the table named in `note`.
- The 166 sources carry 160 DOIs. Scite verified 156 and lists no retraction or correction notice for them. The other four are registered at doi.org but absent from Scite, so their retraction status rests on PubMed. Six sources have a PMID but no DOI, and three have a DOI but no PubMed record. PubMed marks none of the papers it indexes as retracted.
- Radius is half the printed diameter, with two exceptions: the inferior sagittal sinus is printed as a radius, and the occipital sinus as a perimeter.
- Parent vessels and most junction points are standard anatomical naming, marked "standard anatomy" in the CSV. They were not measured in the cited papers unless marked "source".
- No textbook values were used, because no textbook with page access was available.

## Task 1. Section E, vessels not yet modelled

Of the 50 unmodelled items, 38 now have a radius measured on the vessel itself, although nine of those values come from patient series and the obturator vein was measured only as a variant. The strongest radii are pooled bronchial (0.82 mm right, 0.74 mm left) and cystic (0.96 mm) arteries, and the circle of Willis from 133 MR angiograms, with diameter and length for every segment of the ring. The five fetal structures all have human fetal data with gestational age. Twelve items have no radius of their own: pericardial, mediastinal, superior phrenic and middle suprarenal arteries, the arcuate artery, the plantar arterial arch, the subscapular vein, the palmar, plantar and dorsal foot venous arches, foot digital veins and the internal pudendal vein. Normal esophageal and inferior phrenic veins were found only as dilated veins in portal hypertension, so those values should stay out of the model.

## Task 2. Round 1 gaps

New queries closed most round 1 gaps. Renal veins measure 9.63 mm (right) and 9.32 mm (left) on CT in 128 adults, against 12 mm in 100 cadaver kidney pairs; the CT value is recommended because it was measured in living adults. The inferior mesenteric artery (3.74 mm in men), tibioperoneal trunk (4.63 mm) and profunda brachii (2.86 mm) are now sourced. Healthy popliteal and deep femoral veins come from 37 young men. The common iliac artery is 51 mm long in a health-check cohort, so the model path of about 38 mm is short. Healthy MRI cohorts supply the right atrium and the tricuspid, mitral and aortic annuli. Still missing, among others, are the internal iliac, external jugular, lingual, supraorbital and supratrochlear veins, both named cerebral veins, the anterior cardiac veins and the lobar pulmonary arteries. An external jugular value (1.9 mm) was rejected because the study measured rats.

## Task 3. Remaining estimated edges

All 196 edges tagged "estimate" were matched to a row in the table; the full list is in the appendix. Large corrections downward include the middle collateral artery (0.35 mm against 0.7 to 1.0 mm), the acromial branch (0.55 mm) and the angular vein (0.65 mm). The clearest upward are the splenic artery (2.96 mm against 2.0 to 2.5 mm) and the great cerebral vein (2.04 mm). The left hepatic vein (6.00 mm) is a cadaver ostium, about twice the ultrasound radius of the middle vein (3.00 mm), so treat it cautiously. Two cadaver values for the collateral arteries (3.5 and 4.0 mm) are flagged because they exceed the parent vessel at its division (1.90 mm). No radius was found for the right subclavian, superior thoracic, inferior ulnar collateral and ulnar recurrent arteries, the deep facial vein or the common hepatic venous trunk.

## Task 4. Replacements for patient-only values

Healthy replacements exist for four of the six groups. The arch branches come from 45 healthy controls: brachiocephalic trunk 14.2 mm, left common carotid 10.2 mm and left subclavian 11.2 mm. These exceed the 33-patient values in use (12.2, 7.5 and 8.0 mm), so the controls may have been measured at the flared ostium. The four pulmonary veins come from autopsy hearts without atrial fibrillation (13.3 to 14.3 mm), 1.5 to 3.4 mm below the patient CT values. The subclavian vein measures 9.2 mm in 40 volunteers, close to the 9.47 mm patient value. The brachial artery measures 4.8 mm in a control group. Two groups stay open: no healthy series was found for the axillary artery, and the brachiocephalic vein has a healthy length (32.7 mm) but no healthy diameter. A study of 61 healthy arches (PMID 28479453) also measured the branches, but its abstract omits those diameters.

## Task 5. Pulmonary artery units (PMID 29496074)

Verdict: the unit is a misprint, and the values are millimetres. The abstract prints 20.3 cm (right) and 19.7 cm (left). It also prints a chest depth of 172.3 cm and a chest width of 247.0 cm in the same sentence, which are impossible in centimetres and normal in millimetres, so every length in that sentence is wrong by a factor of 10. An independent MRI study of 120 healthy volunteers supports the reading, with systolic diameters of 20.2 mm (right) and 20.1 mm (left) in men. One correction to round 1 follows. The "normal" group in that sentence is male smokers with normal lung function, not non-COPD subjects in general. The healthy MRI values are therefore the better source: 10.10 mm (right) and 10.05 mm (left) radius for men, 8.90 and 9.20 mm for women. The paper's full text is paywalled, so the authors' own tables were not seen.

## Recommended value per vessel

Model radius is the current range along the edges. A dash means the vessel is not modelled or the row is a length, volume, angle or frequency.

| Section | Vessel | Side | Value | Radius (mm) | Model radius (mm) | Method | n | Source |
|---|---|---|---|---|---|---|---|---|
| E | bronchial artery | right | 1.64 mm | 0.82 | – | meta-analysis (CT and cadaver) | 37 studies | Ostrowski et al. 2024 |
| E | bronchial artery | left | 1.48 mm | 0.74 | – | meta-analysis (CT and cadaver) | 37 studies | Ostrowski et al. 2024 |
| E | esophageal artery (lower thoracic segment) | not stated | 1.42 +/- 0.49 mm | 0.71 | – | cadaver | not stated in abstract | Yan et al. 1998 |
| E | inferior phrenic artery | right | 1.8±0.18 mm | 0.90 | – | CT angiography (64 slice) | 35 | Ozbülbül et al. 2011 |
| E | inferior phrenic artery | left | 1.8±0.19 mm | 0.90 | – | CT angiography (64 slice) | 35 | Ozbülbül et al. 2011 |
| E | cystic artery | right | 1.91 mm | 0.96 | – | meta-analysis | 53 studies | Asghar et al. 2024 |
| E | lumbar artery (all levels) | both | 2.7 mm | 1.35 | – | cadaver | 16 cadavers, 80 vertebral levels | Caglar et al. 2004 |
| E | median sacral artery | midline | 1.98 ± 0.12 mm | 0.99 | – | embalmed cadaver, injected | 16 arteries in 19 cadavers | Dimov et al. 2021 |
| E | ovarian artery, women | not stated | 1.50 ± 0.35 mm | 0.75 | – | CT angiography | 10 | Huang et al. 2024 |
| E | inferior pancreaticoduodenal artery | midline | 1.33 mm | 0.67 | – | CT | 20 | Muranushi et al. 2026 |
| E | dorsal pancreatic artery | midline | 2.05 mm | 1.03 | – | CT angiography | 488 visible arteries in 747 scans | Sharma et al. 2023 |
| E | ophthalmic artery | right | 1.81 +/- 0.36 mm | 0.91 | – | fixed cadaver | 58 heads | Govsa et al. 1999 |
| E | ophthalmic artery | left | 1.75 +/- 0.37 mm | 0.88 | – | fixed cadaver | 58 heads | Govsa et al. 1999 |
| E | internal thoracic artery, men | right | 2.19 +/- 0.46 mm | 1.10 | – | duplex ultrasound | 100 (both sexes) | Ohtani et al. 2001 |
| E | internal thoracic artery, men | left | 2.13 +/- 0.32 mm | 1.07 | – | duplex ultrasound | 100 (both sexes) | Ohtani et al. 2001 |
| E | anterior cerebral artery A1 | both pooled | 2.09 mm | 1.05 | 1.1 to 1.2 | MR angiography | 133 | Shatri et al. 2017 |
| E | anterior communicating artery | both pooled | 1.5 mm | 0.75 | 0.7 | MR angiography | 133 | Shatri et al. 2017 |
| E | posterior communicating artery | both pooled | 1.22 mm | 0.61 | 0.8 | MR angiography | 133 | Shatri et al. 2017 |
| E | posterior cerebral artery P1 | both pooled | 1.99 mm | 1.00 | 1 to 1.1 | MR angiography | 133 | Shatri et al. 2017 |
| E | middle cerebral artery M1 | both pooled | 3.35 mm | 1.68 | 1.2 to 1.4 | MR angiography | 133 | Shatri et al. 2017 |
| E | lateral circumflex femoral artery | not stated | 3.44 mm | 1.72 | – | CT angiography | 400 | Turan et al. 2023 |
| E | descending genicular artery | not stated | 1.77 mm | 0.89 | – | cadaver | 20 limbs | García-Pumarino 2014 |
| E | superior lateral genicular artery | not stated | 2 ± 0.5 mm | 1.00 | – | cadaver | 28 cadavers | Parvizi et al. 2016 |
| E | medial plantar artery, deep branch | not stated | 1.5 mm +/- 0.3 | 0.75 | – | cadaver | 20 legs | Wei et al. 2009 |
| E | lateral plantar artery, deep branch | not stated | 1.7 mm +/- 0.4 | 0.85 | – | cadaver | 50 feet | Ozer et al. 2005 |
| E | deep plantar artery | not stated | 1.7 mm +/- 0.4 | 0.85 | – | cadaver | 50 feet | Ozer et al. 2005 |
| E | plantar digital artery, great toe (lateral) | not stated | 1.48 mm | 0.74 | – | CT angiography (320 row) | 72 feet, 36 adults | Nguyen et al. 2021 |
| E | plantar digital artery, second toe (medial) | not stated | 1.21 mm | 0.61 | – | CT angiography (320 row) | 72 feet, 36 adults | Nguyen et al. 2021 |
| E | mediastinal (thymic) vein | right | 2.04 ± 0.6 mm | 1.02 | – | CT | 289 | Yang et al. 2026 |
| E | mediastinal (thymic) vein | left | 1.90 ± 0.52 mm | 0.95 | – | CT | 289 | Yang et al. 2026 |
| E | internal thoracic vein (medial) | not stated | 2.7 mm | 1.35 | – | fresh cadaver | 34 cadavers, 61 veins | Arnez et al. 1995 |
| E | left superior intercostal vein | left | 3.0 ± 1.04 mm | 1.50 | – | cadaver | 66 (present in 50%) | Liu et al. 2024 |
| E | adrenal vein | left | 5 mm | 2.50 | – | cadaver | 40 | Saadi et al. 2022 |
| E | adrenal vein | right | 3.5 mm | 1.75 | – | cadaver, secondary citation | not stated | Chayovan et al. 2019 |
| E | inferior sagittal sinus | midline | 0.61 ± 0.04 mm (radius) | 0.61 | – | 7 T MRI | 1 volunteer, 3 segments | Ward et al. 2017 |
| E | occipital sinus | midline | 3.4 mm (perimeter) | 0.54 | – | 3D T1 MRI | 100 patients, adults a subgroup | Gaumont-Darcissac et al. 2015 |
| E | digital vein of hand (proximal nail bed) | not stated | 0.72 mm | 0.36 | – | intraoperative | 9 fingers | Cheng et al. 2026 |
| E | lateral circumflex femoral vein, descending branch | not stated | 3.08 +/- 0.02 mm | 1.54 | – | fresh cadaver | 5 | Feng et al. 2010 |
| E | fibular (peroneal) vein | both | 3.43 ± 1.24 mm | 1.72 | – | cadaver | 132 legs | Yi et al. 2021 |
| E | inferior gluteal vein | not stated | 5.96 mm | 2.98 | – | MR venography | 16 hemi-sections | Turin et al. 2020 |
| E | superior gluteal vein | not stated | 5.63 mm | 2.82 | – | MR venography | 16 hemi-sections | Turin et al. 2020 |
| E | lateral sacral vein | not stated | 3 mm | 1.50 | – | cadaver | 5 sacral veins (2 lateral, 3 median) | Stringer et al. 2012 |
| E | obturator vein (variant or accessory) | not stated | 2.98 mm (SD = 0.56 mm) | 1.49 | – | systematic review | not stated | Marvanova 2024 |
| E | plantar vein (medial and lateral pooled) | not stated | 3.38 mm | 1.69 | – | ultrasound | 88 patients, 97 feet | Limon et al. 2026 |
| E | ductus arteriosus | midline | 1.34 to 3.49 mm | 1.75 | – | fetal cadaver, digital image analysis | 131 fetuses | Szpinda et al. 2007 |
| E | ductus venosus | midline | 2.5 mm [1.6-3.4] | 1.25 | – | post-mortem CT | 18 stillborns | Eifinger et al. 2018 |
| E | foramen ovale | midline | 5.06 +/- 1.29 mm | 2.53 | – | echocardiography | 102 fetuses | Zielinsky et al. 2004 |
| E | umbilical artery | not stated | 2.5 ± 0.6 mm | 1.25 | – | ultrasound | 200 controls | Contro et al. 2023 |
| E | umbilical vein | midline | 7.6 mm (SD 0.98) | 3.80 | – | ultrasound | 136 pregnancies | Najafzadeh et al. 2016 |
| A | inferior mesenteric artery, men | midline | 3.74 mm | 1.87 | 1.5 to 1.8 | CT angiography | 74 (both sexes) | Wrona et al. 2026 |
| A | vertebral artery | not stated | 3.7 ± 0.7 mm | 1.85 | 1.7 to 1.9 | MR angiography and duplex | 80 controls plus 80 patients | Liu et al. 2017 |
| A | lingual artery | not stated | 2.2 ± 1.1 mm | 1.10 | 0.8 to 1.1 | 3 T phase-contrast MRI | 31 | Bettoni et al. 2018 |
| A | maxillary artery (lumen) | not stated | 2.6 ± 1.4 mm | 1.30 | 1.1 to 1.3 | 3 T phase-contrast MRI | 31 | Bettoni et al. 2018 |
| A | thyrocervical trunk | right | 3.2 mm | 1.60 | 1.7 to 1.9 | cadaver | 1 | Uemura et al. 2007 |
| A | inferior thyroid artery | right | 2.0 mm | 1.00 | 0.8 to 1 | cadaver | 1 | Uemura et al. 2007 |
| A | dorsal scapular artery | both | 2.66 mm | 1.33 | 0.7 to 1 | fresh cadaver, latex | 10 cadavers, 20 sides | Fok 2026 |
| A | anterior interosseous artery | not stated | 2.25 mm | 1.13 | 0.7 to 0.9 | cadaver | not stated in abstract | Carlson et al. 2020 |
| A | posterior interosseous artery | not stated | 1.4 ± 0.2 mm | 0.70 | 0.6 to 0.8 | cadaver | 30 specimens | Ai et al. 2025 |
| A | profunda brachii artery | both | 2.86 mm | 1.43 | 1.6 to 2 | cadaver | 25 | Przybycień et al. 2026 |
| A | inferior epigastric artery (deep) | not stated | 3.6 mm | 1.80 | 1.2 to 1.5 | cadaver | 40 dissections | Heitmann et al. 2000 |
| A | tibioperoneal trunk | right | 4.63 ± 0.85 mm | 2.32 | 1.7 to 1.9 | CT angiography | 170 | Oner 2020 |
| A | tibioperoneal trunk | left | 4.56 ± 0.78 mm | 2.28 | 1.7 to 1.9 | CT angiography | 170 | Oner 2020 |
| A | popliteal vein, men | right | 5.32 mm | 2.66 | 3.5 | duplex ultrasound | 37 | Mateus et al. 2021 |
| A | popliteal vein, men | left | 5.32 mm | 2.66 | 3.5 | duplex ultrasound | 37 | Mateus et al. 2021 |
| A | radial vein | not stated | 2.07 mm | 1.04 | 1.2 | ultrasound | 12 | Zhang et al. 2002 |
| A | ulnar vein | not stated | 1.69 mm | 0.85 | 1.2 | ultrasound | 12 | Zhang et al. 2002 |
| A | anterior tibial vein | not stated | 2.63 mm | 1.32 | 1.5 to 2.5 | ultrasound | 12 | Zhang et al. 2002 |
| A | posterior tibial vein | not stated | 1.99 mm | 1.00 | 1.5 to 2.5 | ultrasound | 12 | Zhang et al. 2002 |
| A | brachial vein | both | 2.8 mm | 1.40 | 2 | ultrasound | 63 | Kadiwar et al. 2021 |
| A | median cubital vein | not stated | 1.8 +/- 1.1 mm | 0.90 | 1.5 | cadaver | 52 | Shima et al. 1996 |
| A | small saphenous vein | both | 3.1 ± 1.3 mm | 1.55 | 1.5 to 2.5 | ultrasound | 777 patients examined | Joh 2013 |
| A | great saphenous vein, mid calf | not stated | 3.1 ± 1.1 mm | 1.55 | 1.6 to 2.1 | ultrasound | 22 | Jiang et al. 2022 |
| A | superficial temporal vein | both | 1.7 ± 0.5 mm | 0.85 | 1 | fresh cadaver | 10 heads | Marzi Manfroni et al. 2023 |
| A | angular vein | not stated | 1.3 ± 0.8 mm | 0.65 | 1.1 | cadaver | 13 veins | Zhang 2010 |
| A | renal vein | right | 9.63 ± 2.54 mm | 4.82 | 4 | CT angiography | 128 | Al Lawati et al. 2025 |
| A | renal vein | left | 9.32 ± 1.94 mm | 4.66 | 4 | CT angiography | 128 | Al Lawati et al. 2025 |
| B | external iliac vein length | right | 73 mm | – | – | CT venography | 22 | Jayaraj 2022 |
| B | external iliac vein length | left | 88 mm | – | – | CT venography | 22 | Jayaraj 2022 |
| B | common iliac artery length | both | 51.075 ± 14.407 mm | – | – | CT | 3,692 screened at a health check | Kim et al. 2022 |
| B | great cardiac vein length | – | 182.4±23.5 mm | – | – | CT | 54 | Kulkarni et al. 2022 |
| B | ascending aorta length | – | 63.3 ± 8.7 mm | – | – | non-contrast CT | 513 | Rajbanshi et al. 2025 |
| C | small cardiac vein | right | 1.7 ± 0.4 mm | 0.85 | – | cadaver | 200 hearts | Hołda et al. 2021 |
| C | superior thyroid vein | both | 1.67 ± 0.71 mm | 0.84 | – | fresh cadaver | 10 heads | Marzi Manfroni et al. 2023 |
| C | profunda femoris vein, men | right | 6.75 mm | 3.38 | – | duplex ultrasound | 37 | Mateus et al. 2021 |
| C | profunda femoris vein, men | left | 6.39 mm | 3.20 | – | duplex ultrasound | 37 | Mateus et al. 2021 |
| C | ascending lumbar vein | right | 2.0 mm +/- 0.8 | 1.00 | – | ultrasound | 14 of 20 | Manor et al. 1982 |
| D | pulmonary trunk bifurcation angle | – | 86° ± 9 degrees | – | – | CT-derived 3D models | 10 matched human cases | Goubergrits et al. 2025 |
| D | common left pulmonary venous ostium frequency | left | 4.44% | – | – | cadaver | 135 hearts | Klimek-Piotrowska et al. 2016 |
| D | tricuspid annulus, men | – | 3.2 ± 0.5 cm | 16.00 | – | cardiac MRI | 721 (both sexes) | Ricci et al. 2020 |
| D | mitral annulus, men | – | 2.9 ± 0.4 cm | 14.50 | – | cardiac MRI | 721 (both sexes) | Ricci et al. 2020 |
| D | aortic annulus, men | – | 24.4 ± 5.4 mm | 12.20 | – | cardiac MRI | 208 men of 447 | Davis et al. 2014 |
| D | pulmonary valve annulus | – | 2.34 +/- 0.21 cm | 11.70 | – | see paper | 40 | Li et al. 2008 |
| D | right atrium, men | – | 109 (64, 154) mL | – | – | cardiac MRI | 60 men | Maceira et al. 2013 |
| T3 | posterior cerebral artery P2 | both | 2.2+/-0.2 mm | 1.10 | 0.8 to 1 | cadaver | 10 sides, 5 cadavers | Ulku et al. 2004 |
| T3 | common hepatic artery | – | 5.2 (SD 1.2) mm | 2.60 | 2.2 to 2.5 | cadaver | 26 blocks | Saldarriaga et al. 2023 |
| T3 | splenic artery | – | 5.92mm (±1.2) | 2.96 | 2 to 2.5 | CT | 1,235 | Moraes et al. 2022 |
| T3 | left gastric artery | – | 3.6 (SD 0.8) mm | 1.80 | 1.2 to 1.6 | cadaver | 26 blocks | Saldarriaga et al. 2023 |
| T3 | superior thyroid artery | not stated | 2.1 ± 1.4 mm | 1.05 | 0.7 to 0.9 | 3 T phase-contrast MRI | 31 | Bettoni et al. 2018 |
| T3 | facial artery | not stated | 2.7 ± 1.6 mm | 1.35 | 0.6 to 1.53 | 3 T phase-contrast MRI | 31 | Bettoni et al. 2018 |
| T3 | occipital artery | both | 2.26 mm | 1.13 | 0.7 to 1 | meta-analysis | 65 studies | Ostrowski et al. 2023 |
| T3 | anterior cerebral artery A2 | right | 2.3 (0.33) mm | 1.15 | 0.9 to 1.1 | MR angiography | 200 | Madolo et al. 2025 |
| T3 | superficial palmar arch | both | 2.07 ± 0.62 mm | 1.04 | 0.93 | cadaver | 81 hands | Ellis et al. 2025 |
| T3 | deep palmar arch | both | 1.52 ± 0.47 mm | 0.76 | 1 to 1.1 | cadaver | 89 hands | Ellis et al. 2025 |
| T3 | acromial branch of thoracoacromial artery, men | both | 1.10±0.28 mm | 0.55 | 0.9 to 1.2 | fixed cadaver | 36 shoulders | Nonthasaen et al. 2025 |
| T3 | deltoid branch of thoracoacromial artery, men | both | 1.48±0.50 mm | 0.74 | 0.9 to 1.2 | fixed cadaver | 36 shoulders | Nonthasaen et al. 2025 |
| T3 | pectoral branch of thoracoacromial artery, men | both | 1.59±0.49 mm | 0.80 | 0.8 to 1.3 | fixed cadaver | 36 shoulders | Nonthasaen et al. 2025 |
| T3 | lateral thoracic artery | not stated | 2.2 ± 0.40 mm | 1.10 | 1 to 1.4 | cadaver | 16 flaps, 9 cadavers | Tinhofer et al. 2017 |
| T3 | anterior circumflex humeral artery | both | 1.38 ± 0.39 mm | 0.69 | 0.7 to 0.9 | cadaver | 19 cadavers, 38 shoulders | Xiang et al. 2022 |
| T3 | middle collateral artery, men | both | 0.7 mm | 0.35 | 0.7 to 1 | fresh frozen cadaver | 8 arms | Greco et al. 2023 |
| T3 | posterior radial collateral artery | not stated | 1.5–2.5 mm | 1.00 | 0.8 to 1.1 | clinical flap report | 8 | Jung et al. 2025 |
| T3 | superior ulnar collateral artery | not stated | 2.0 ± 0.01 mm | 1.00 | 0.9 to 1.2 | cadaver | 15 limbs | Morro-Martí et al. 2026 |
| T3 | interosseous recurrent artery, men | both | 1.1 mm | 0.55 | 0.6 to 0.7 | fresh frozen cadaver | 8 arms | Greco et al. 2023 |
| T3 | suprascapular artery | not stated | 2.47 ± 0.53 mm | 1.24 | 1 to 1.4 | cadaver | 20 shoulders | Lee et al. 2026 |
| T3 | gonadal (ovarian) vein, women | left | 4.5 +/- 1.3 mm | 2.25 | 1.5 to 2 | MR venography | 13 of 22 | Nascimento et al. 2002 |
| T3 | gonadal (ovarian) vein, women | right | 4.4 +/- 0.5 mm | 2.20 | 1.5 to 2 | MR venography | 8 of 22 | Nascimento et al. 2002 |
| T3 | cephalic vein | right | 3.1 mm | 1.55 | 1.8 to 2.5 | ultrasound | 63 | Kadiwar et al. 2021 |
| T3 | basilic vein | right | 4.6 mm | 2.30 | 2 to 3 | ultrasound | 63 | Kadiwar et al. 2021 |
| T3 | dorsal venous network of the hand | not stated | 1.27 mm | 0.64 | 1.2 | cadaver | 16 limbs, 8 cadavers | Kiray et al. 2013 |
| T3 | straight sinus | midline | 4.6 ± 1.1 mm | 2.30 | 2 | MR venography | 102 of 145 | Zhou et al. 2024 |
| T3 | facial vein | both | 1.93 ± 0.58 mm | 0.97 | 1.3 to 1.5 | fresh cadaver | 10 heads | Marzi Manfroni et al. 2023 |
| T3 | inferior alveolar vein | not stated | 0.58 mm | 0.29 | 0.5 | cadaver histology | 49 half-mandibles, 26 cadavers | Kilic et al. 2010 |
| T3 | middle hepatic vein | – | 0.60±0.15 cm | 3.00 | 2.5 to 3.4 | Doppler ultrasound | 30 | Bang et al. 2015 |
| T3 | left hepatic vein | – | 1.2 (0.7-2.6) cm | 6.00 | 2.2 to 3.2 | cadaver | 69 livers | Joshi et al. 2009 |
| T3 | great cerebral vein of Galen | midline | 4.08±1.04 mm | 2.04 | 1.03 to 2 | CT venography | about 100 | S, G. S., et al. 2023 |
| T4 | brachiocephalic trunk | right | 14.2±2.5 mm | 7.10 | 6 to 6.1 | dual-source CT angiography | 45 | Huang et al. 2019 |
| T4 | left common carotid artery | left | 10.2±1.9 mm | 5.10 | 2.95 to 3.75 | dual-source CT angiography | 45 | Huang et al. 2019 |
| T4 | left subclavian artery | left | 11.2±2.5 mm | 5.60 | 4 | dual-source CT angiography | 45 | Huang et al. 2019 |
| T4 | superior pulmonary vein | left | 13.8 (SD 2.9) mm | 6.90 | 8.3 | fixed cadaver heart | 92 of 135 hearts | Klimek-Piotrowska et al. 2016 |
| T4 | inferior pulmonary vein | left | 13.3 (SD 3.4) mm | 6.65 | 7.4 | fixed cadaver heart | 92 of 135 hearts | Klimek-Piotrowska et al. 2016 |
| T4 | superior pulmonary vein | right | 14.3 (SD 2.9) mm | 7.15 | 8.8 | fixed cadaver heart | 92 of 135 hearts | Klimek-Piotrowska et al. 2016 |
| T4 | inferior pulmonary vein | right | 13.7 (SD 3.3) mm | 6.85 | 8.55 | fixed cadaver heart | 92 of 135 hearts | Klimek-Piotrowska et al. 2016 |
| T4 | brachial artery | not stated | 4.8 +/- 0.7 mm | 2.40 | 1.8 to 2 | duplex ultrasound | 53 patients plus controls | Rath et al. 1998 |
| T4 | axillary artery | left | 6.52 mm | 3.26 | 3.2 to 3.6 | CT angiography, secondary citation | 96 | Jadhav 2024 |
| T4 | subclavian vein | not stated | 0.92 cm | 4.60 | 4.74 | ultrasound | 40 | Zhu et al. 2015 |
| T5 | right pulmonary artery, men | right | 20.2 ± 2.9 mm | 10.10 | 10.15 | cine cardiac MRI | 60 men | Burman et al. 2016 |
| T5 | left pulmonary artery, men | left | 20.1 ± 2.4 mm | 10.05 | 9.85 | cine cardiac MRI | 60 men | Burman et al. 2016 |

## Lengths to use

| Section | Vessel | Side | Measure | Value | Source |
|---|---|---|---|---|---|
| E | cystic artery | right | mean length (pooled) | 20.77 mm | Asghar et al. 2024 |
| E | lumbar artery | not stated | average length across the vertebral body | 3.8 cm | Alkadhim et al. 2015 |
| E | ophthalmic artery | both | average length | 80.6 (18.7) mm | Li et al. 2023 |
| E | internal thoracic artery | left | mean length | 182.60 mm | Paliouras et al. 2015 |
| E | internal thoracic artery | right | mean length | 185 mm | Paliouras et al. 2015 |
| E | anterior cerebral artery A1 | both pooled | length | 13.96 mm | Shatri et al. 2017 |
| E | anterior communicating artery | both pooled | length | 2.74 mm | Shatri et al. 2017 |
| E | posterior communicating artery | both pooled | length | 12.93 mm | Shatri et al. 2017 |
| E | posterior cerebral artery P1 | both pooled | length | 6.59 mm | Shatri et al. 2017 |
| E | middle cerebral artery M1 | both pooled | length | 15.75 mm | Shatri et al. 2017 |
| E | basilar artery | both pooled | length | 30.2 mm | Shatri et al. 2017 |
| E | lateral circumflex femoral artery, descending branch | not stated | mean harvestable length | 14.2 cm | Ebisudani et al. 2020 |
| E | descending genicular artery | not stated | mean length | 7.5 cm (±1.5) | Silva et al. 2018 |
| E | superior lateral genicular artery | not stated | average pedicle length | 38 ± 10 mm | Parvizi et al. 2016 |
| E | medial plantar artery, deep branch | not stated | length | 8.9 +/- 0.2 cm | Wei et al. 2009 |
| E | left superior intercostal vein | left | length by portion (paraspinal, horizontal, vertical) | 18.1, 30.7, 24.4 mm | Liu et al. 2024 |
| E | adrenal vein | left | average length | 21 mm | Saadi et al. 2022 |
| E | adrenal vein | right | length | 9 mm | Saadi et al. 2024 |
| E | occipital sinus | midline | average length, adults | 15.28 mm | Gaumont-Darcissac et al. 2015 |
| E | lateral plantar vein | both | average length | 84 mm (6.6 mm) | Corley et al. 2010 |
| E | medial plantar vein | both | average length | 38 mm (14.3 mm) | Corley et al. 2010 |
| E | plantar venous arch (deep) | both | average length | 48 mm (13.5 mm) | Corley et al. 2010 |
| E | ductus arteriosus | midline | mean length, 15 to 34 weeks | 3.95 mm for the 15 week gestational group to 12.20 | Szpinda et al. 2007 |
| E | umbilical cord (artery and vein length) | – | mean cord length | 58.7±13.0 cm | Räisänen et al. 2013 |
| A | inferior mesenteric artery | midline | mean length | 30.57 ± 10.0 mm | Sinkeet et al. 2013 |
| A | anterior interosseous artery | not stated | average length | 12 cm | Carlson et al. 2020 |
| A | profunda brachii artery | both | median length | 57.64 mm | Przybycień et al. 2026 |
| A | inferior epigastric artery (deep) | not stated | average length | 10.3 cm | Heitmann et al. 2000 |
| A | tibioperoneal trunk | right | mean length | 31.30 ± 12.13 mm | Oner 2020 |
| A | tibioperoneal trunk | left | mean length | 28.41 ± 13.34 mm | Oner 2020 |
| A | renal vein | left | mean length | 5.9 +/- 1.5 cm | Satyapal et al. 1995 |
| A | renal vein | right | mean length | 2.4 +/- 0.7 cm | Satyapal et al. 1995 |
| A | maxillary vein | not stated | mean length | 22.2 ± 3.2 mm | Odaka 2020 |
| A | angular vein | not stated | mean length | 19.1 ± 5.5 mm | Zhang 2010 |
| T3 | posterior cerebral artery P2 | both | mean length | 52 mm | Gunnal et al. 2015 |
| T3 | common hepatic artery | – | mean length | 26.7 (SD 11.0) mm | Saldarriaga et al. 2023 |
| T3 | splenic artery | – | mean length | 92.5±16.9 mm | Saldarriaga et al. 2023 |
| T3 | left gastric artery | – | mean length | 30.1 (SD 8.8) mm | Saldarriaga et al. 2023 |
| T3 | occipital artery | both | mean length | 134.25 mm | de Magalhães et al. 1998 |
| T3 | anterior cerebral artery A2 | right | average internal length | 23.4 (3.94) mm | Madolo et al. 2025 |
| T3 | deep palmar arch | both | mean length | 4.1 ± 0.5 cm | Dawani et al. 2022 |
| T3 | pectoral branch of thoracoacromial artery | both | mean length, first branch from the trunk | 71.68 (SD 5.21) mm | Bonczar et al. 2022 |
| T3 | lateral thoracic artery | not stated | average length to first perforator | 8.9 cm | Denariyakoon et al. 2025 |
| T3 | interosseous recurrent artery | both | average length | 36.4 mm | Greco et al. 2023 |
| T3 | great cerebral vein of Galen | midline | mean length | 9.8±2.7 mm | S, G. S., et al. 2023 |
| T4 | superior pulmonary vein | left | ostium to last tributary distance | 15.1 (SD 4.6) mm | Klimek-Piotrowska et al. 2016 |
| T4 | inferior pulmonary vein | left | ostium to last tributary distance | 13.5 (SD 4.0) mm | Klimek-Piotrowska et al. 2016 |
| T4 | superior pulmonary vein | right | ostium to last tributary distance | 11.8 (SD 4.0) mm | Klimek-Piotrowska et al. 2016 |
| T4 | inferior pulmonary vein | right | ostium to last tributary distance | 11.0 (SD 3.7) mm | Klimek-Piotrowska et al. 2016 |
| T4 | brachiocephalic vein | right | mean length, expiration | 32.7±7.3 mm | Hashimoto et al. 2019 |

## Unresolved gaps

- **pericardial artery (aortic branch)** (section E): see the pericardiacophrenic proxy rows
- **mediastinal artery** (section E)
- **superior phrenic artery** (section E)
- **middle suprarenal (adrenal) artery** (section E): the 2.17 mm value found belongs to a gastric branch
- **ovarian artery length** (section E): diameter rows exist, length not found
- **dorsal (arcuate) arch of foot** (section E): first dorsal metatarsal and lateral tarsal arteries are the nearest measured vessels
- **plantar arch (arterial) lumen and length** (section E): only the two feeding arteries are measured (1.7 mm each)
- **esophageal veins (healthy adult)** (section E): only cirrhosis patients found
- **phrenic veins (healthy adult)** (section E): only gastric varices patients found
- **inferior sagittal sinus length** (section E): radius found, full length not found
- **subscapular vein (trunk)** (section E): tributaries measured, trunk not measured
- **palmar venous arches** (section E)
- **digital veins of hand (healthy adult)** (section E): patient value given
- **internal pudendal vein** (section E): an external pudendal vein value (1.9 mm, PMID 9734426) is a different vessel
- **obturator vein (normal trunk)** (section E): variant veins pooled at 2.98 mm
- **plantar venous arch diameter** (section E): length found
- **dorsal venous arch of foot** (section E)
- **digital veins of foot** (section E)
- **ductus venosus length** (section E): diameter found
- **common interosseous artery diameter** (section A): one variant length found
- **external iliac vein diameter (healthy cohort)** (section A): one healthy ultrasound study (PMID 42835201) prints only position differences
- **internal iliac vein** (section A)
- **median antebrachial vein** (section A)
- **external jugular vein (healthy cohort)** (section A): PMID 17136675 prints 1.9 mm but measured rats; PMID 38239545 measured cadavers after cardiac arrest
- **lingual vein** (section A)
- **retromandibular vein mean diameter and anterior division** (section A): threshold only (over 2 mm)
- **maxillary vein diameter** (section A): length found
- **supraorbital vein** (section A)
- **supratrochlear vein** (section A): position data only (PMID 19275108)
- **inferior ophthalmic vein diameter** (section A): the Clin Anat cadaver paper lists lengths of 7.2 to 31.7 mm; the diameters it prints are for the superior vein
- **external iliac artery length alone** (section B): total aortic to femoral bifurcation length found
- **common iliac vein length alone** (section B): external and total lengths found
- **superficial middle cerebral vein** (section C): the sphenoparietal sinus it drains to is 2.5 to 3 mm (PMID 17297360)
- **basal vein of Rosenthal** (section C): only a classification: under 0.5 mm in 68% of 97 patients (PMID 38181493)
- **anterior cardiac veins** (section C): frequency only: 10% at one site in 200 hearts (PMID 34441885)
- **middle and inferior thyroid vein diameter** (section C): junction distance found for the inferior vein
- **segmental lumbar veins** (section C): ascending lumbar vein found
- **lobar pulmonary arteries** (section D): radiographic cut-offs only: over 16 to 17 mm suggests pulmonary hypertension (PMID 7216709, 3353884)
- **pulmonary valve annulus (healthy adults)** (section D): patient value given
- **right subclavian artery** (section T3)
- **superior thoracic artery** (section T3): one trauma case estimates about 1 mm (PMID 23476874)
- **inferior ulnar collateral artery, anterior and posterior** (section T3)
- **ulnar recurrent arteries, anterior and posterior** (section T3): perforator sizes only
- **dorsal scapular branches 1 and 2** (section T3): perforators measure 0.8 mm (PMID 35502939), not the named branches
- **deep facial vein** (section T3)
- **middle and left hepatic vein common trunk diameter** (section T3)
- **testicular vein (healthy men)** (section T3): varicocele patients only
- **axillary artery (healthy adults)** (section T4): patient and cadaver values given
- **brachiocephalic vein diameter (healthy adults)** (section T4): healthy length found; the study measured diameter but the abstract prints none

## Values not to apply

- **esophageal vein (preaortic)**, 3.1 mm (Ibukuro et al. 1998): patient; portal hypertension dilates these veins, so do not use as normal
- **inferior phrenic vein**, 9.0 ± 4.2 mm (Fujii et al. 2022): patient; implausible as normal because the vein is a portosystemic shunt
- **great saphenous vein, ankle**, 8.90±0.76 mm (Kumar et al. 2026): implausible: twice the groin diameter of 4.2 mm; likely a unit or caliper error
- **middle (medial) collateral artery**, 4.0 mm (Welle et al. 2022): implausible: wider than the parent profunda brachii at division (1.90 mm)
- **radial collateral artery**, 3.5 mm (Welle et al. 2022): implausible: wider than the parent profunda brachii at division (1.90 mm)

## Appendix. Coverage of the 196 estimated edges

| Vessel | Edge IDs | Section | Outcome |
|---|---|---|---|
| Right Subclavian Artery | ABE03A, ABE03BA, ABE03BB | T3 | none found |
| Common Hepatic Artery | ABD02 | T3 | radius 2.60 mm |
| Splenic Artery | ABD03 | T3 | radius 2.96 mm |
| Left Gastric Artery | ABD04 | T3 | radius 1.80 mm |
| Inferior Mesenteric Artery | ABD08 | A | radius 1.87 mm |
| Superior Thyroid Artery | HNL04, HNR04 | T3 | radius 1.05 mm |
| Lingual Artery | HNL05, HNR05 | A | radius 1.10 mm |
| Facial Artery | HNL06, HNR06 | T3 | radius 1.35 mm |
| Occipital Artery | HNL07, HNR07 | T3 | radius 1.13 mm |
| Vertebral Artery | HNL10, HNR10 | A | radius 1.85 mm |
| Middle Cerebral Artery | HNL11, HNR11 | E | radius 1.68 mm |
| Anterior Cerebral Artery, A1 | HNL12, HNR12 | E | radius 1.05 mm |
| Anterior Cerebral Artery, A2 | HNL13, HNR13 | T3 | radius 1.15 mm |
| Posterior Communicating Artery | HNL14, HNR14 | E | radius 0.61 mm |
| Posterior Cerebral Artery, P2 | HNL15, HNR15 | T3 | radius 1.10 mm |
| Posterior Cerebral Artery, P1 | HNPL01, HNPR01 | E | radius 1.00 mm |
| Anterior Communicating Artery | HNA01 | E | radius 0.75 mm |
| Axillary Artery | ARL01A, ARL01BA, ARL01BBA, ARL01BBBA, ARL01BBBBA, ARL01BBBBB, ARR01A, ARR01BA, ARR01BBA, ARR01BBBA, ARR01BBBBA, ARR01BBBBB | T4 | radius 3.26 mm |
| Brachial Artery | ARL02A, ARL02BA, ARL02BBA, ARL02BBB, ARR02A, ARR02BA, ARR02BBA, ARR02BBB | T4 | radius 2.40 mm |
| Common Interosseous Artery | ARL06, ARR06 | A | length only |
| Anterior Interosseous Artery | ARL07, ARR07 | A | radius 1.13 mm |
| Posterior Interosseous Artery | ARL08A, ARL08B, ARR08A, ARR08B | A | radius 0.70 mm |
| Superficial Palmar Arch | ARL09, ARR09 | T3 | radius 1.04 mm |
| Deep Palmar Arch | ARL10, ARR10 | T3 | radius 0.76 mm |
| Inferior Epigastric Artery | LBL02, LBR02 | A | radius 1.80 mm |
| Tibioperoneal Trunk | LTL02, LTR02 | A | radius 2.32 mm (right); radius 2.28 mm (left) |
| Superior Thoracic Artery | AXL01, AXR01 | T3 | none found |
| Acromial Branch | AXL03, AXR03 | T3 | radius 0.55 mm |
| Deltoid Branch | AXL04, AXR04 | T3 | radius 0.74 mm |
| Pectoral Branch | AXL05A, AXL05B, AXR05A, AXR05B | T3 | radius 0.80 mm |
| Lateral Thoracic Artery | AXL06, AXR06 | T3 | radius 1.10 mm |
| Anterior Circumflex Humeral Artery | AXL10, AXR10 | T3 | radius 0.69 mm |
| Pectoral Branch, Second | AYL01, AYR01 | T3 | radius 0.80 mm |
| Profunda Brachii Artery | BRL01, BRR01 | A | radius 1.43 mm |
| Middle Collateral Artery | BRL02, BRR02 | T3 | radius 0.35 mm |
| Radial Collateral Artery | BRL03, BRR03 | T3 | radius 1.00 mm |
| Superior Ulnar Collateral Artery | BRL04, BRR04 | T3 | radius 1.00 mm |
| Inferior Ulnar Collateral Artery, Anterior | BRL05, BRR05 | T3 | none found |
| Inferior Ulnar Collateral Artery, Posterior | BRL06, BRR06 | T3 | none found |
| Ulnar Recurrent Artery, Anterior | RCL02, RCR02 | T3 | none found |
| Ulnar Recurrent Artery, Posterior | RCL03, RCR03 | T3 | none found |
| Interosseous Recurrent Artery | RCL04, RCR04 | T3 | radius 0.55 mm |
| Thyrocervical Trunk | TCL01, TCR01 | A | radius 1.60 mm |
| Inferior Thyroid Artery | TCL02, TCR02 | A | radius 1.00 mm |
| Suprascapular Artery | TCL03, TCR03 | T3 | radius 1.24 mm |
| Dorsal Scapular Artery | TCL06A, TCL06BA, TCL06BB, TCR06A, TCR06BA, TCR06BB | A | radius 1.33 mm |
| Dorsal Scapular Branch 1 | TDL01, TDR01 | T3 | none found |
| Dorsal Scapular Branch 2 | TDL02, TDR02 | T3 | none found |
| Renal Vein | VRNL1A, VRNL1B, VRNR1 | A | radius 4.82 mm (right); radius 4.66 mm (left) |
| Gonadal Vein | VGOL1, VGOR1 | T3 | radius 2.25 mm (left); radius 2.20 mm (right) |
| External Iliac Vein | VLGL02, VLGR02 | A, B | length only |
| Internal Iliac Vein | VIIL1, VIIR1 | A | none found |
| Radial Veins | VRVL1, VRVR1 | A | radius 1.04 mm |
| Ulnar Veins | VUVL1, VUVR1 | A | radius 0.85 mm |
| Brachial Vein, Medial | VBRL1, VBRR1 | A | radius 1.40 mm |
| Brachial Vein, Lateral | VBRL2, VBRR2 | A | radius 1.40 mm |
| Cephalic Vein | VCEL1A, VCEL1B, VCER1A, VCER1B | T3 | radius 1.55 mm |
| Basilic Vein | VBAL1A, VBAL1B, VBAR1A, VBAR1B | T3 | radius 2.30 mm |
| Median Cubital Vein | VMCL1A, VMCL1B, VMCR1A, VMCR1B | A | radius 0.90 mm |
| Median Antebrachial Vein | VMAL1, VMAR1 | A | none found |
| Dorsal Venous Network of the Hand | VDNL1, VDNR1 | T3 | radius 0.64 mm |
| Popliteal Vein | VPOL1A, VPOL1B, VPOR1A, VPOR1B | A | radius 2.66 mm (right); radius 2.66 mm (left) |
| Posterior Tibial Veins | VPTL1, VPTR1 | A | radius 1.00 mm |
| Anterior Tibial Veins | VATL1, VATR1 | A | radius 1.32 mm |
| Small Saphenous Vein | VSSL1, VSSR1 | A | radius 1.55 mm |
| Straight Sinus | VHSTR1 | T3 | radius 2.30 mm |
| Inferior Ophthalmic Vein | VHOIL1, VHOIR1 | A | none found |
| Supraorbital Vein | VHSOL1, VHSOR1 | A | none found |
| Supratrochlear Vein | VHSRL1, VHSRR1 | A | none found |
| Angular Vein | VHANL1, VHANR1 | A | radius 0.65 mm |
| Facial Vein | VHFAL1A, VHFAL1B, VHFAR1A, VHFAR1B | T3 | radius 0.97 mm |
| Lingual Vein | VHLIL1, VHLIR1 | A | none found |
| Superficial Temporal Vein | VHTVL1, VHTVR1 | A | radius 0.85 mm |
| Retromandibular Vein | VHRML1A, VHRML1B, VHRMR1A, VHRMR1B | A | none found |
| Retromandibular Vein, Anterior Division | VHRAL1, VHRAR1 | A | none found |
| External Jugular Vein | VHEJL1, VHEJR1 | A | none found |
| Deep Facial Vein | VHDFL1, VHDFR1 | T3 | none found |
| Maxillary Vein | VHMXL1A, VHMXL1B, VHMXR1A, VHMXR1B | A | length only |
| Inferior Alveolar Vein | VHIAL1, VHIAR1 | T3 | radius 0.29 mm |
| Middle and Left Hepatic Vein Common Trunk | VLV02 | T3 | none found |
| Middle Hepatic Vein | VLV03 | T3 | radius 3.00 mm |
| Left Hepatic Vein | VLV04 | T3 | radius 6.00 mm |
| Great Cerebral Vein (Vein of Galen) | VCB03 | T3 | radius 2.04 mm |

## References

Aboulhoda, B. E., Ahmed, R. K., & Awad, A. S. (2019). Clinically-relevant morphometric parameters and anatomical variations of the aortic arch branching pattern. *Surgical and Radiologic Anatomy*, *41*(7), 731–744. https://doi.org/10.1007/s00276-019-02215-w

Ahmad Alwi, A. A., Low, C. L., Kow, R. Y., Tajudin, F. A., Lim, B. C., Halim Lim, A. A., & Md Ralib Md Raghib, A. R. (2023). Evaluation of Feasibility of Medial Plantar Artery Flap With Computed Tomography Angiography in Diabetic Patients: A Pilot Radioanatomic Study. *Cureus*, *15*(10), e48067. https://doi.org/10.7759/cureus.48067

Ai, V. H., Anh, H. T., Nam, N. V., Nghia, P. T., Hung, N. T., & Son, T. T. (2025). Anatomy of the Posterior Interosseous Artery Flap in Adult Vietnamese Cadavers: Skin Mapping and Surgical Landmarks for Clinical Applications. *Medical Archives (Sarajevo, Bosnia and Herzegovina)*, *79*(4), 262–266. https://doi.org/10.5455/medarh.2025.79.262-266

Al Lawati, A., Abduwani, A., Al Khudhuri, A., Alhabsi, A. N., Balushi, K. A., Das, S., & Baawain, S. (2025). Computed tomography evaluation of the renal blood vessels in the Omani population. *Applied Sciences*, *15*(18), 9967. https://doi.org/10.3390/app15189967

Alkadhim, M., Zoccali, C., Abbasifard, S., Avila, M. J., Patel, A. S., Sattarov, K., Walter, C. M., & Baaj, A. A. (2015). The surgical vascular anatomy of the minimally invasive lateral lumbar interbody approach: a cadaveric and radiographic analysis. *European Spine Journal*, *24 Suppl 7*, 906–911. https://doi.org/10.1007/s00586-015-4267-5

Arnez, Z. M., Valdatta, L., Tyler, M. P., & Planinsek, F. (1995). Anatomy of the internal mammary veins and their use in free TRAM flap breast reconstruction. *British Journal of Plastic Surgery*, *48*(8), 540–545. https://doi.org/10.1016/0007-1226(95)90041-1

Arslan, M., Comert, A., Acar, H. I., Ozdemir, M., Elhan, A., Tekdemir, I., Tubbs, R. S., & Ugur, H. C. (2011). Surgical view of the lumbar arteries and their branches: an anatomical study. *Neurosurgery*, *68*(1 Suppl Operative), 16–22; discussion 22. https://doi.org/10.1227/NEU.0b013e318205e307

Asghar, A., Priya, A., Prasad, N., Patra, A., & Agrawal, D. (2024). Variations in morphology of cystic artery: systematic review and meta-analysis. *La Clinica Terapeutica*, *175*(3), 184–192. https://doi.org/10.7417/CT.2024.5061

Bai, L., Peng, Y. B., Liu, S. B., Xie, X. X., & Zhang, X. M. (2021). Anatomical basis of a pedicled cuboid bone graft based on the lateral tarsal artery for talar avascular necrosis. *Surgical and Radiologic Anatomy*, *43*(10), 1703–1709. https://doi.org/10.1007/s00276-021-02789-4

Balak, N., Ersoy, G., Uslu, U., Tanriöver, N., Tapul, L., Cetin, G., Işik, N., & Elmaci, I. (2010). Microsurgical and histomorphometric study of the occipital sinus: quantitative measurements using a novel approach of stereology. *Clinical Anatomy (New York, N.Y.)*, *23*(4), 386–393. https://doi.org/10.1002/ca.20947

Bang, D. H., Son, Y., Lee, Y. H., & Yoon, K. H. (2015). Doppler ultrasonography measurement of hepatic hemodynamics during Valsalva maneuver: healthy volunteer study. *Ultrasonography (Seoul, Korea)*, *34*(1), 32–38. https://doi.org/10.14366/usg.14029

Berger, C., Brandhorst, P., Asen, E., Grallert, S., Treskatsch, S., & Weigeldt, M. (2024). Impact of arm position compared to tourniquet and general anesthesia on peripheral vein width in supine adult patients: a prospective, monocentric, cross-sectional study. *BMC Anesthesiology*, *24*(1), 379. https://doi.org/10.1186/s12871-024-02765-6

Bettoni, J., Pagé, G., Salsac, A. V., Constans, J. M., Testelin, S., Devauchelle, B., Balédent, O., & Dakpé, S. (2018). 3T non-injected phase-contrast MRI sequences for the mapping of the external carotid branches: In vivo radio-anatomical pilot study for feasibility analysis. *Journal of Cranio-maxillo-facial Surgery*, *46*(1), 98–106. https://doi.org/10.1016/j.jcms.2017.09.005

Bonczar, M., Gabryszuk, K., Ostrowski, P., Batko, J., Rams, D. J., Krawczyk-Ożóg, A., Wojciechowski, W., Walocha, J., & Koziej, M. (2022). The thoracoacromial trunk: a detailed analysis. *Surgical and Radiologic Anatomy*, *44*(10), 1329–1338. https://doi.org/10.1007/s00276-022-03016-4

Burman, E. D., Keegan, J., & Kilner, P. J. (2016). Pulmonary artery diameters, cross sectional areas and area changes measured by cine cardiovascular magnetic resonance in healthy volunteers. *Journal of Cardiovascular Magnetic Resonance*, *18*, 12. https://doi.org/10.1186/s12968-016-0230-9

Caglar, S., Dolgun, H., Ugur, H. C., Torun, F., Attar, A., Uz, A., Tekdemir, I., & Elhan, A. (2004). Extraforaminal lumbar arterial anatomy. *Surgical Neurology*, *61*(1), 29–33; discussion 33. https://doi.org/10.1016/s0090-3019(03)00541-x

Carlson, T. L., Bhandari, L., Chang, J., & Konofaos, P. (2020). Pronator quadratus muscle flap: a preliminary cadaveric study. *European Journal of Orthopaedic Surgery & Traumatology*, *30*(1), 103–107. https://doi.org/10.1007/s00590-019-02534-z

Chayovan, T., Limumpornpetch, P., & Hongsakul, K. (2019). Success rate of adrenal venous sampling and predictors for success: a retrospective study. *Polish Journal of Radiology*, *84*, e136–e141. https://doi.org/10.5114/pjr.2019.84178

Chen, Y. G., Cook, P. A., McClinton, M. A., Espinosa, R. A., & Wilgis, E. F. (1998). Microarterial anatomy of the lesser toe proximal interphalangeal joints. *The Journal of Hand Surgery*, *23*(2), 256–260. https://doi.org/10.1016/s0363-5023(98)80123-8

Chen, Y. L., Zheng, B. G., Zhu, J. M., Zheng, B. X., Gu, Y. D., Wu, M. M., & Li, H. R. (1985). Microsurgical anatomy of the lateral skin flap of the leg. *Annals of Plastic Surgery*, *15*(4), 313–318. https://doi.org/10.1097/00000637-198510000-00007

Cheng, H., Xie, H., Liu, S., Dong, S., Ju, J., Zhao, Q., Wang, B., Guo, Q., Yu, X., & Wang, K. (2026). Replantation of amputated fingertips: reconstruction of circulation via proximal subungual arch artery or nail bed vein anastomosis. *Frontiers in Surgery*, *13*, 1851574. https://doi.org/10.3389/fsurg.2026.1851574

Chung, M. H., Gil, B. M., Kwon, S. S., Park, H. I., Song, S. W., Jung, N. Y., & Yoo, W. J. (2018). Computed tomographic thoracic morphologic indices in normal subjects and patients with chronic obstructive pulmonary disease: Comparison with spiral CT densitometry and pulmonary function tests. *European Journal of Radiology*, *100*, 147–153. https://doi.org/10.1016/j.ejrad.2018.01.014

Contro, E., Larcher, L., Lenzi, J., Valeriani, M., Farina, A., & Jauniaux, E. (2023). Changes in Artery Diameters and Fetal Growth in Cases of Isolated Single Umbilical Artery. *Diagnostics (Basel, Switzerland)*, *13*(3). https://doi.org/10.3390/diagnostics13030571

Corley, G. J., Broderick, B. J., Nestor, S. M., Breen, P. P., Grace, P. A., Quondamatteo, F., & Olaighin, G. (2010). The anatomy and physiology of the venous foot pump. *Anatomical Record*, *293*(3), 370–378. https://doi.org/10.1002/ar.21085

Dandekar, U., & Dandekar, K. (2016). Cystic Artery: Morphological Study and Surgical Significance. *Anatomy Research International*, *2016*, 7201858. https://doi.org/10.1155/2016/7201858

Davis, A. E., Lewandowski, A. J., Holloway, C. J., Ntusi, N. A., Banerjee, R., Nethononda, R., Pitcher, A., Francis, J. M., Myerson, S. G., Leeson, P., Donovan, T., Neubauer, S., & Rider, O. J. (2014). Observational study of regional aortic size referenced to body size: production of a cardiovascular magnetic resonance nomogram. *Journal of Cardiovascular Magnetic Resonance*, *16*(1), 9. https://doi.org/10.1186/1532-429X-16-9

Dawani, P., Mahajan, A., Vasudeva, N., & Mishra, S. (2022). Variations in the Pattern of the Deep Palmar Arch of the Hand and Its Surgical Importance. *Cureus*, *14*(1), e20873. https://doi.org/10.7759/cureus.20873

de Magalhães, R. P., Ferraz, A. R., Brandão, L. G., & Magalhães, M. G. (1998). Osteogaleal pedicle flap of the occipital region for head and neck reconstruction--anatomic study. *The Journal of Otolaryngology*, *27*(4), 195–199. PMID: 9711513

Denariyakoon, S., Meevassana, J., Lipisuwanchote, P., Suantawee, K., Thongvitokomarn, S., Zangpo, S., Chatamra, K., & Pungrasmi, P. (2025). Mapping lateral chest wall perforators: A cadaveric study on anatomical details for oncoplastic breast surgery. *Journal of Plastic, Reconstructive & Aesthetic Surgery*, *111*, 10–16. https://doi.org/10.1016/j.bjps.2025.09.020

Dimov, I., Sobczak, S., Grabs, D., & Nayouf, A. (2021). The median sacral artery in rectal blood supply: A cadaveric study. *Clinical Anatomy (New York, N.Y.)*, *34*(3), 342–347. https://doi.org/10.1002/ca.23611

Ebisudani, S., Inagawa, K., Suzuki, Y., & Osugi, I. (2020). Anatomical Study of the Descending Branch of the Lateral Femoral Circumflex Artery and Veins in Vascular Grafting in Japanese Cadavers. *Plastic and Reconstructive Surgery. Global Open*, *8*(12), e3288. https://doi.org/10.1097/GOX.0000000000003288

Eifinger, F., Fuchs, Z., Koerber, F., Persigehl, T., & Scaal, M. (2018). Investigation of umbilical venous vessels anatomy and diameters as a guideline for catheter placement in newborns. *Clinical Anatomy (New York, N.Y.)*, *31*(2), 269–274. https://doi.org/10.1002/ca.22998

Ellis, C., Thibault, D., Lencke, J., & Hemric, L. D. (2025). Prevalence and anatomical significance of the persistent median artery: A cadaveric study. *PloS One*, *20*(3), e0320288. https://doi.org/10.1371/journal.pone.0320288

Erdogmus, S., & Govsa, F. (2006). Anatomic features of the intracranial and intracanalicular portions of ophthalmic artery: for the surgical procedures. *Neurosurgical Review*, *29*(3), 213–218. https://doi.org/10.1007/s10143-006-0028-6

Esparza-Hernández, C. N., Ramírez-González, J. M., Cuéllar-Lozano, R. A., Morales-Avalos, R., González-Arocha, C. S., Martínez-González, B., Quiroga-Garza, A., Pinales-Razo, R., Elizondo-Riojas, G., Elizondo-Omaña, R. E., & Guzmán-López, S. (2017). Morphological Analysis of Bronchial Arteries and Variants with Computed Tomography Angiography. *BioMed Research International*, *2017*, 9785896. https://doi.org/10.1155/2017/9785896

Feng, L. J. (1997). Recipient vessels in free-flap breast reconstruction: a study of the internal mammary and thoracodorsal vessels. *Plastic and Reconstructive Surgery*, *99*(2), 405–416. https://doi.org/10.1097/00006534-199702000-00015

Feng, Y., Li, W. T., Wang, N. L., Tang, P. Z., Xu, Z. G., & Zhang, B. (2010). Anatomic study of anterolateral thigh perforators flap and its clinical significance in reconstruction of head and neck defects [Article in Chinese]. *Zhongguo Yi Xue Ke Xue Yuan Xue Bao. Acta Academiae Medicinae Sinicae*, *32*(1), 81–84. https://doi.org/10.3881/j.issn.1000-503X.2010.01.019

Fok, D. S. F., & Tan, B. K. (2026). Co-dominance of the transverse cervical artery and dorsal scapular artery in the blood supply of the trapezius muscle: Anatomical study and clinical validation. *JPRAS Open*, *51*, 65–75. https://doi.org/10.1016/j.jpra.2026.03.021

Fortune, J. B., & Feustel, P. (2003). Effect of patient position on size and location of the subclavian vein for percutaneous puncture. *Archives of Surgery*, *138*(9), 996–1000; discussion 1001. https://doi.org/10.1001/archsurg.138.9.996

Fujii, Y., Koizumi, J., Sekiguchi, Y., Ono, S., Sekiguchi, T., Hara, T., & Hashimoto, J. (2022). Morphometric assessment of the left inferior phrenic vein in patients with portal hypertension. *Scientific Reports*, *12*(1), 15275. https://doi.org/10.1038/s41598-022-19610-w

García-Pumarino, R., & Franco, J. M. (2014). Anatomical variability of descending genicular artery. *Annals of Plastic Surgery*, *73*(5), 607–611. https://doi.org/10.1097/SAP.0b013e318276d964

Gaumont-Darcissac, M., Viart, L., Foulon, P., Le Gars, D., Havet, E., & Peltier, J. (2015). The occipital sinus: a radioanatomic study [Article in French]. *Morphologie*, *99*(324), 18–22. https://doi.org/10.1016/j.morpho.2015.01.001

Gebhard, C., Krasniqi, N., Stähli, B. E., Klaeser, B., Fuchs, T. A., Ghadri, J. R., Haegeli, L., Lüscher, T. F., Kaufmann, P. A., & Duru, F. (2014). Characterization of Pulmonary Vein Dimensions Using High-Definition 64-Slice Computed Tomography prior to Radiofrequency Catheter Ablation for Atrial Fibrillation. *Cardiology Research and Practice*, *2014*, 179632. https://doi.org/10.1155/2014/179632

Goubergrits, L., Yevtushenko, P., Schlief, A., Romberg, J., Kuehne, T., Arndt, A., & Bruening, J. (2025). Translation of Animal Study to Human: In Silico Based Development of Implantable Pulmonary Artery Pressure Sensor. *International Journal for Numerical Methods in Biomedical Engineering*, *41*(6), e70050. https://doi.org/10.1002/cnm.70050

Govsa, F., Erturk, M., Kayalioglu, G., Pinar, Y., Ozer, M. A., & Ozgur, T. (1999). Neuro-arterial relations in the region of the optic canal. *Surgical and Radiologic Anatomy*, *21*(5), 329–335. https://doi.org/10.1007/BF01631334

Greco, V. E., Wroblewski, A., Kharlamov, A., Miller, M. C., Winek, N., Hammarstedt, J. E., & Regal, S. (2023). "Safe dissection parameters of the anconeus rotational flap for soft tissue coverage at the elbow". *Shoulder & Elbow*, *15*(4), 436–441. https://doi.org/10.1177/17585732221095492

Gregorczyk, M., Dabkowska, A., Tarka, S., & Ciszek, B. (2008). The anatomy of the fundic branches of the stomach: preliminary results. *Folia Morphologica*, *67*(2), 120–125. PMID: 18521810

Gunnal, S. A., Farooqui, M. S., & Wabale, R. N. (2015). Study of Posterior Cerebral Artery in Human Cadaveric Brain. *Anatomy Research International*, *2015*, 681903. https://doi.org/10.1155/2015/681903

Hashimoto, T., Koizumi, J., Yamamoto, K., Nishibe, T., Dardik, A., & Shibamoto, Y. (2019). Respiratory changes in the length of the vena cava: implications for optimal positioning of inferior vena cava filter. *International Angiology*, *38*(2), 90–95. https://doi.org/10.23736/S0392-9590.19.04021-5

Heitmann, C., Felmerer, G., Durmus, C., Matejic, B., & Ingianni, G. (2000). Anatomical features of perforator blood vessels in the deep inferior epigastric perforator flap. *British Journal of Plastic Surgery*, *53*(3), 205–208. https://doi.org/10.1054/bjps.1999.3257

Henriquez-Pino, J., Mandiola-Lagunas, E., & Prates, J. C. (1993). Origin of the internal thoracic artery and its relationship to the phrenic nerves. *Surgical and Radiologic Anatomy*, *15*(1), 31–34. https://doi.org/10.1007/BF01629858

Hołda, J., Słodowska, K., Strona, M., Malinowska, K., Bolechała, F., Jasińska, K. A., Koziej, M., Piątek-Koziej, K., Walocha, J. A., & Hołda, M. K. (2021). Mutual Arrangements of Coronary Blood Vessels within the Right Atrial Appendage Vestibule. *Journal of Clinical Medicine*, *10*(16). https://doi.org/10.3390/jcm10163588

Huang, C., Lin, S., Xu, M., Cheng, A., Liu, Y., Lin, Z., Gao, M., & Lu, H. (2024). Feasibility of the "cuff-sleeve" suture method in improving the uterine blood supply after radical trachelectomy: A retrospective analysis. *Gynecologic Oncology Reports*, *54*, 101432. https://doi.org/10.1016/j.gore.2024.101432

Huang, F., Liu, W. X., Wu, H., Lai, Q. Q., & Cai, C. (2019). The Role of Dual-Source Computed Tomography Angiography in Evaluating the Aortic Arch Vessels in Acute Type A Aortic Dissection: A Retrospective Study of 42 Patients. *Medical Science Monitor*, *25*, 9933–9938. https://doi.org/10.12659/MSM.919678

Hurley, M., Neu, D., Douglas, S., Stevens, T., & Olivieri, M. (2018). Variations in the pattern of the interosseus arteries of the forearm [Conference abstract]. *The FASEB Journal*, *32*(S1). https://doi.org/10.1096/fasebj.2018.32.1_supplement.512.10

Ibukuro, K., Tsukiyama, T., Mori, K., & Inoue, Y. (1998). Preaortic esophageal veins: CT appearance. *AJR. American Journal of Roentgenology*, *170*(6), 1535–1538. https://doi.org/10.2214/ajr.170.6.9609169

Ilić, M., Lesić, A., & Bumbasirević, M. (2010). Main morphological characteristics of the vascular pedicle of Latissimus dorsi muscle and their relevance in operative treatment [Article in Serbian]. *Srpski Arhiv Za Celokupno Lekarstvo*, *138*(7-8), 449–455. https://doi.org/10.2298/sarh1008449i

Ito, K., Kim, M. J., Mitchell, D. G., & Honjo, K. (2001). Inferior phrenic arteries: depiction with thin-section three-dimensional contrast-enhanced dynamic MR imaging with fat suppression. *Journal of Magnetic Resonance Imaging*, *13*(2), 201–206. https://doi.org/10.1002/1522-2586(200102)13:2<201::aid-jmri1030>3.0.co;2-l

Jadhav, S., & Stephen, A. (2024). Percutaneous Cannulation of the Axillary Artery: Does the Position of the Brachial Plexus Correlate With Bony Landmarks That Could Be Used to Reduce the Risk of Complications?. *Cureus*, *16*(8), e67926. https://doi.org/10.7759/cureus.67926

Jayaraj, A., & Raju, S. (2022). Iliofemoral venous configurations from three-dimensional computed tomography venogram and their relevance to stent design. *Journal of Vascular Surgery. Venous and Lymphatic Disorders*, *10*(6), 1310–1317.e1. https://doi.org/10.1016/j.jvsv.2022.04.021

Ji, T., Hou, K., Li, C., & Yu, J. (2021). Imaging features of internal maxillary artery and extracranial middle meningeal artery and their relationships on head CTA. *The Neuroradiology Journal*, *34*(6), 629–641. https://doi.org/10.1177/19714009211019380

Jiang, T., Song, K., Yao, Y., Zhuang, Z., Shen, Y., Li, X., Xu, Z., & Jiang, Q. (2022). Thigh-length graduated compression stocking cannot increase blood velocity of the common femoral vein in patients awaiting total hip arthroplasty. *BMC Musculoskeletal Disorders*, *23*(1), 765. https://doi.org/10.1186/s12891-022-05737-4

Joh, J. H., & Park, H. C. (2013). The cutoff value of saphenous vein diameter to predict reflux. *Journal of the Korean Surgical Society*, *85*(4), 169–174. https://doi.org/10.4174/jkss.2013.85.4.169

Joshi, S. D., Joshi, S. S., & Siddiqui, A. U. (2009). Anatomy of retrohepatic segment of inferior vena cava and termination of hepatic veins. *Indian Journal of Gastroenterology*, *28*(6), 216–220. https://doi.org/10.1007/s12664-009-0081-5

Jung, S., Yi, S., & Eun, S. (2025). Usefulness of Lateral Arm Free Flap in Heel Reconstructions After Malignant Skin Tumor Excision: An Observational Study. *Journal of Clinical Medicine*, *15*(1). https://doi.org/10.3390/jcm15010192

Kadiwar, S., Griffiths, J., Ailoaei, S., Barton, B., Samchkuashvili, N., Adams, L., Browne, S., Paynter, A., Kempny, A., & Ernst, S. (2021). *Peripheral vascular access from the arms for electrophysiology procedures using ultrasound guidance* [Preprint]. https://doi.org/10.22541/au.161865182.29595670/v1

Kawai, M., Tani, M., Ina, S., Hirono, S., Nishioka, R., Miyazawa, M., Uchiyama, K., Shimamoto, T., & Yamaue, H. (2008). CLIP method (preoperative CT image-assessed ligation of inferior pancreaticoduodenal artery) reduces intraoperative bleeding during pancreaticoduodenectomy. *World Journal of Surgery*, *32*(1), 82–87. https://doi.org/10.1007/s00268-007-9305-y

Kilic, C., Kamburoğlu, K., Ozen, T., Balcioglu, H. A., Kurt, B., Kutoglu, T., & Ozan, H. (2010). The position of the mandibular canal and histologic feature of the inferior alveolar nerve. *Clinical Anatomy (New York, N.Y.)*, *23*(1), 34–42. https://doi.org/10.1002/ca.20889

Kim, H., Kwon, T. W., Choi, E., Jeong, S., Kim, H. K., Han, Y., Cho, Y. P., Yoon, H. K., Choe, J., & Kim, W. H. (2022). Aortoiliac diameter and length in a healthy cohort. *PloS One*, *17*(5), e0268077. https://doi.org/10.1371/journal.pone.0268077

Kiray, A., Ergür, I., Tayefi, H., Bağriyanik, H. A., & Bacakoğlu, A. K. (2013). Anatomical evaluation of the superficial veins of the upper extremity as graft donor source in microvascular reconstructions: a cadaveric study. *Acta Orthopaedica et Traumatologica Turcica*, *47*(6), 405–410. https://doi.org/10.3944/aott.2013.3194

Kiserud, T., & Rasmussen, S. (1998). How repeat measurements affect the mean diameter of the umbilical vein and the ductus venosus. *Ultrasound in Obstetrics & Gynecology*, *11*(6), 419–425. https://doi.org/10.1046/j.1469-0705.1998.11060419.x

Kiserud, T., & Rasmussen, S. (2001). Ultrasound assessment of the fetal foramen ovale. *Ultrasound in Obstetrics & Gynecology*, *17*(2), 119–124. https://doi.org/10.1046/j.1469-0705.2001.00331.x

Klimek-Piotrowska, W., Hołda, M. K., Piątek, K., Koziej, M., & Hołda, J. (2016). Normal distal pulmonary vein anatomy. *PeerJ*, *4*, e1579. https://doi.org/10.7717/peerj.1579

Koziej, M., Toppich, J., Wilk, J., Plutecki, D., Ostrowski, P., Rams, D., Fijałkowska, M., Ghosh, S. K., Mazur, M., Pacholczak-Madej, R., Walocha, J., & Bonczar, M. (2025). The anatomy of the common iliac artery: a meta-analysis based on 5785 cases. *Anatomical Science International*, *100*(1), 25–35. https://doi.org/10.1007/s12565-024-00808-z

Kulkarni, V., Ht, G., & Lokanathan, T. H. (2022). Morphometry of the Great Cardiac Vein in Cadaveric Hearts of South Indian Origin. *Cureus*, *14*(3), e23460. https://doi.org/10.7759/cureus.23460

Kumar, S., Swain, C. S., Mohanty, B. B., & Potu, B. K. (2026). Diameter of the great saphenous vein and its distance from the saphenous nerve at medial malleolus: An ultrasonographic evaluation correlated with anthropometric variables. *Morphologie*, *110*(371), 101244. https://doi.org/10.1016/j.morpho.2026.101244

Laing, M. R., & McKerrow, W. S. (1988). Intraparotid anatomy of the facial nerve and retromandibular vein. *The British Journal of Surgery*, *75*(4), 310–312. https://doi.org/10.1002/bjs.1800750405

Lee, H., Hwang, S. J., & Koh, K. H. (2026). Topographic anatomy of suprascapular artery branches in the supraspinatus fossa: surgical implications for rotator cuff and muscle advancement. *Surgical and Radiologic Anatomy*, *48*(1). https://doi.org/10.1007/s00276-026-03970-3

Lhuaire, M., Hivelin, M., Dramé, M., Abrahams, P., Kianmanesh, R., Fontaine, C., & Lantieri, L. (2017). Determining the best recipient vessel site for autologous microsurgical breast reconstruction with DIEP flaps: An anatomical study. *Journal of Plastic, Reconstructive & Aesthetic Surgery*, *70*(6), 781–791. https://doi.org/10.1016/j.bjps.2017.01.008

Li, W. B., Xu, X. F., Zhang, J. Q., Song, S. Q., Peng, J. F., Wang, S. X., Liu, W., Zhou, H. P., Wang, Z. H., Liu, H. Y., & Zhou, Q. W. (2008). Effect of pulmonary autograft transplantation in the surgical treatment of aortic valve disease. *Chinese Medical Journal*, *121*(17), 1643–1645. PMID: 19024091

Li, X. R., Hong, W. J., Luo, S. K., Zhang, Y. L., Li, W. M., Moellhoff, N., Freytag, D. L., Nikolis, A., Alfertshofer, M., & Cotofana, S. (2023). A Computed Tomographic Investigation of the Ophthalmic Artery Volume and Its Relevance to Soft Tissue Filler Injections. *Aesthetic Surgery Journal*, *43*(9), 1025–1032. https://doi.org/10.1093/asj/sjad051

Limon, Y. K., Özgür, Ö., Gündüz, D., Heperenler, E., & Oktay, C. (2026). Possible early sign of venous insufficiency: Presence of hematocrit effect in plantar veins. *Medicine*, *105*(19), e48768. https://doi.org/10.1097/MD.0000000000048768

Link, G., Clark, K. E., & Lang, U. (2007). Umbilical blood flow during pregnancy: evidence for decreasing placental perfusion. *American Journal of Obstetrics and Gynecology*, *196*(5), 489.e1–7. https://doi.org/10.1016/j.ajog.2006.11.017

Liu, H. F., Xiong, Y. L., Kim, I. B., Won, H. S., & Jin, C. Z. (2024). Morphologic variations of the superior intercostal vein: An anatomical study with clinical applications. *Clinical Anatomy (New York, N.Y.)*, *37*(6), 613–619. https://doi.org/10.1002/ca.24106

Liu, I. W., Ho, B. L., Chen, C. F., Han, K., Lin, C. J., Sheng, W. Y., Hu, H. H., & Chao, A. C. (2017). Vertebral artery terminating in posterior inferior cerebellar artery: A normal variation with clinical significance. *PloS One*, *12*(4), e0175264. https://doi.org/10.1371/journal.pone.0175264

Macchi, V., Porzionato, A., Picardi, E. E., Stecco, C., Morra, A., Bardini, R., & De Caro, R. (2014). Clinical anatomy of the caudal pancreatic arteries and their relevance in the surgery of the splenic trauma. *Italian Journal of Anatomy and Embryology*, *119*(2), 141–147. PMID: 25665283

Maceira, A. M., Cosín-Sales, J., Roughton, M., Prasad, S. K., & Pennell, D. J. (2013). Reference right atrial dimensions and volume estimation by steady state free precession cardiovascular magnetic resonance. *Journal of Cardiovascular Magnetic Resonance*, *15*(1), 29. https://doi.org/10.1186/1532-429X-15-29

Madolo, M., Gunston, G., More, S., & Mpolokeng, K. (2025). An angiographic study on the morphometry of the anterior communicating artery complex- a South African sample. *Surgical and Radiologic Anatomy*, *47*(1), 159. https://doi.org/10.1007/s00276-025-03670-4

Manor, A., Itzchak, Y., Strauss, S., & Graif, M. (1982). Sonographic demonstration of the right ascending lumbar vein. *AJR. American Journal of Roentgenology*, *138*(2), 339–341. https://doi.org/10.2214/ajr.138.2.339

Marvanova, Z., & Kachlik, D. (2024). The anatomical variability of obturator vessels: Systematic review of literature. *Annals of Anatomy*, *251*, 152167. https://doi.org/10.1016/j.aanat.2023.152167

Marzi Manfroni, A., Marvi, M. V., Lodi, S., Breque, C., Vara, G., Ruggeri, A., Badiali, G., Manzoli, L., Tarsitano, A., & Ratti, S. (2023). Anatomical Study of the Application of a Galeo-Pericranial Flap in Oral Cavity Defects Reconstruction. *Journal of Clinical Medicine*, *12*(24). https://doi.org/10.3390/jcm12247533

Mateus, S., Paulo, R., Coelho, P., Rodrigues, F., Marques, V., Neiva, H. P., & Duarte-Mendes, P. (2021). Evaluation of Lower Limb Arteriovenous Diameters in Indoor Soccer Athletes: Arterial Doppler Ultrasound Study. *Frontiers in Physiology*, *12*, 687613. https://doi.org/10.3389/fphys.2021.687613

Monteith, S., Goren, O., Sampath, R., Lehr, E., Patel, A., Choi, P. J., Iwanaga, J., Loukas, M., & Tubbs, R. S. (2018). Internal Thoracic Artery to Middle Cerebral Artery Bypass Surgery: Cadaveric Feasibsility Study. *World Neurosurgery*, *112*, e298–e301. https://doi.org/10.1016/j.wneu.2018.01.040

Moraes, D. M. V., Gutierres, A., Colleoni Neto, R., Lindemann, I. L., Rottenfusser, R., & Carlotto, J. R. M. (2022). Anatomy of the splenic artery: what does the surgeon need to know?. *Revista Do Colegio Brasileiro de Cirurgioes*, *49*, e20223294. https://doi.org/10.1590/0100-6991e-20223294-en

Morro-Martí, M. R., Martínez-Collado, P., Mustafa-Gondolbeu, A., Tarnawski-Español, G., Carrera-Burgaya, A., Casañas-Sintes, J., Fornieles-Espinel, A., & Llusá-Pérez, M. (2026). Vascularization of the Ulnar Nerve: Anatomical Feasibility as a Vascularized Nerve Graft for Contralateral C7 Transfer. *Clinical Anatomy (New York, N.Y.)*. https://doi.org/10.1002/ca.70159

Muranushi, R., Yoshioka, I., Kimura, N., Fukasawa, M., Sakai, A., Shirai, Y., Watanabe, T., Hirano, K., Shibuya, K., & Fujii, T. (2026). Diameter of IPDA Is Associated With Maintenance of Hepatic Arterial Blood Flow in DP-CAR. *Anticancer Research*, *46*(5), 2671–2681. https://doi.org/10.21873/anticanres.18147

Najafzadeh, A., Jacoby, P., Mattes, E., & Dickinson, J. E. (2016). The umbilical vein in the human fetus has a non-linear growth pattern across gestation. *Australasian Journal of Ultrasound in Medicine*, *19*(3), 99–104. https://doi.org/10.1002/ajum.12018

Nascimento, A. B., Mitchell, D. G., & Holland, G. (2002). Ovarian veins: magnetic resonance imaging findings in an asymptomatic population. *Journal of Magnetic Resonance Imaging*, *15*(5), 551–556. https://doi.org/10.1002/jmri.10098

Ng, Z. Y., Lee, S. W., Mitchell, J. H., Fogg, Q. A., & Hart, A. M. (2012). Functional anconeus free flap for thenar reconstruction: a cadaveric study. *Hand (New York, N.Y.)*, *7*(3), 286–292. https://doi.org/10.1007/s11552-012-9412-6

Nguyen, V. T., Lam, K., & Le, V. D. (2021). Using 320-detector row computed tomography angiography to investigate the arterial anatomy of the toe flaps on living humans. *Surgical and Radiologic Anatomy*, *43*(10), 1711–1719. https://doi.org/10.1007/s00276-021-02793-8

Nieto-Tolosa, J., Rodríguez-Sánchez, D., Hurtado-Martínez, J. A., Pinar-Bermúdez, E., Peñafiel-Verdú, P., Sánchez-Muñoz, J. J., Valdés-Chávarri, M., & García-Alberola, A. (2011). Phrenic nerve identification with cardiac multidetector computed tomography [Article in Spanish]. *Revista Espanola de Cardiologia*, *64*(10), 942–944. https://doi.org/10.1016/j.recesp.2011.02.023

Nonthasaen, P., Chaimongkhol, T., Chobpenthai, T., & Mahakkanukrauh, P. (2025). Anatomical variations and surgical implications of axillary artery branches: an anatomical study of the coracoid process region. *Anatomy & Cell Biology*, *58*(1), 35–43. https://doi.org/10.5115/acb.24.215

Odaka, K., & Matsunaga, S. (2020). Course of the Maxillary Vein and its Positional Relationship With the Mandibular Ramus Require Attention During Mandibuloplasty. *The Journal of Craniofacial Surgery*, *31*(3), 861–864. https://doi.org/10.1097/SCS.0000000000006174

Ogami, K., Saiki, K., Okamoto, K., Wakebe, T., Manabe, Y., Imamura, T., & Tsurumoto, T. (2016). Marked lateral deviation of the phrenic nerve due to variant origin and course of the thyrocervical trunk: a cadaveric study. *Surgical and Radiologic Anatomy*, *38*(4), 485–488. https://doi.org/10.1007/s00276-015-1557-x

Ohtani, N., Kiyokawa, K., Asada, H., Kawakami, T., Haga, M., & Akasaka, N. (2001). Evaluation of an internal thoracic artery as a coronary artery bypass graft by intercostal duplex scanning ultrasonography. *The Japanese Journal of Thoracic and Cardiovascular Surgery*, *49*(6), 343–346. https://doi.org/10.1007/BF02913147

Oner, S., & Oner, Z. (2020). Popliteal Artery Branching Variations: A Study on Multidetector CT Angiography. *Scientific Reports*, *10*(1), 8147. https://doi.org/10.1038/s41598-020-65045-6

Ordenana, C., Dallapozza, E., Said, S., & Zins, J. E. (2020). Objectifying the Risk of Vascular Complications in Gluteal Augmentation With Fat Grafting: A Latex Casted Cadaveric Study. *Aesthetic Surgery Journal*, *40*(4), 402–409. https://doi.org/10.1093/asj/sjz237

Ostrowski, P., Bonczar, M., Glądys, K., Klimeczek-Chrapusta, M., Musiał, A., Matuszyk, A., Balawender, K., Walocha, J., Koziej, M., Clarke, E., Polguj, M., Smędra, A., Żytkowski, A., & Wysiadecki, G. (2024). The complex anatomy of the bronchial arteries: a meta-analysis with potential implications for thoracic surgery and hemoptysis treatment. *Scientific Reports*, *14*(1), 30942. https://doi.org/10.1038/s41598-024-81935-5

Ostrowski, P., Bonczar, M., Plutecki, D., Kwiecińska, M., Rams, D., Dziedzic, M., Piątek-Koziej, K., Przybycien, W., Sporek, M., Walocha, J., & Koziej, M. (2023). The occipital artery: a meta-analysis of its anatomy with clinical correlations. *Anatomical Science International*, *98*(1), 12–21. https://doi.org/10.1007/s12565-022-00693-4

Ozbülbül, N. I., Yurdakul, M., & Tola, M. (2011). Does the right inferior phrenic artery have a supplying role in liver cirrhosis without hepatocellular carcinoma? A 64-slice CT study. *Diagnostic and Interventional Radiology (Ankara, Turkey)*, *17*(3), 239–242. https://doi.org/10.4261/1305-3825.DIR.3395-10.1

Ozer, M. A., Govsa, F., & Bilge, O. (2005). Anatomic study of the deep plantar arch. *Clinical Anatomy (New York, N.Y.)*, *18*(6), 434–442. https://doi.org/10.1002/ca.20126

Paliouras, D., Rallis, T., Gogakos, A., Asteriou, C., Chatzinikolaou, F., Georgios, T., Tsirgogianni, K., Tsakiridis, K., Mpakas, A., Sachpekidis, N., Zarogoulidis, K., Papaiwannou, A., Organtzis, J., Karapantzos, I., Karapantzou, C., Zarogoulidis, P., & Barbetakis, N. (2015). Surgical anatomy of the internal thoracic arteries and their branching pattern: a cadaveric study. *Annals of Translational Medicine*, *3*(15), 212. https://doi.org/10.3978/j.issn.2305-5839.2015.09.03

Panagouli, E., Antonopoulos, I., Protogerou, V., & Troupis, T. (2021). Anatomical study of the common iliac arteries. *Folia Morphologica*, *80*(4), 845–849. https://doi.org/10.5603/FM.a2020.0109

Parvizi, D., Vasilyeva, A., Wurzer, P., Tuca, A., Lebo, P., Winter, R., Clayton, R. P., Rappl, T., Schintler, M. V., Kamolz, L. P., & Buerger, H. K. (2016). Anatomy of the Vascularized Lateral Femoral Condyle Flap. *Plastic and Reconstructive Surgery*, *137*(6), 1024e–1032e. https://doi.org/10.1097/PRS.0000000000002182

Peterson, J., Hage, A. N., Diljak, S., Long, B. D., Marcusa, D. P., Stribley, J. M., Brzezinski, D. W., & Eliason, J. (2017). Incidental Anatomic Finding of Celiacomesenteric Trunk Associated with 'Nutcracker Phenomenon,' or Compression of the Left Renal Vein. *The American Journal of Case Reports*, *18*, 1334–1342. https://doi.org/10.12659/ajcr.906283

Poyraz, A. K., Firdolas, F., Onur, M. R., & Kocakoc, E. (2013). Evaluation of left renal vein entrapment using multidetector computed tomography. *Acta Radiologica*, *54*(2), 144–148. https://doi.org/10.1258/ar.2012.120355

Przybycień, W., Bonczar, M., Ostrowski, P., Koziej, M., Mizia, E., Wysiadecki, G., Loukas, M., & Walocha, J. (2022). The deep brachial artery-A meta-analysis of its origin and diameter with a review of the literature. *Clinical Anatomy (New York, N.Y.)*, *35*(7), 838–846. https://doi.org/10.1002/ca.23853

Przybycień, W., Ostrowski, P., Dziedzic, M., Mizia, E., Korman, M., Martyka-Łaś, M., Staszewski, F., Żytkowski, A., Koziej, M., & Walocha, J. A. (2026). A cadaveric morphometric analysis of the deep brachial artery. *Folia Morphologica*, *85*, e01726093. https://doi.org/10.5603/fm.105743

Rajbanshi, B. G., Kayastha, B., Biswakarma, G., Kc, S., Khadka, P., Joshi, D., Shrestha, M. L., Mestres, C. A., & Ghimire, R. K. (2025). Aortic Dimensions in a South Asian Population: Establishing Normative Data and Implications for Clinical Practice. *Aorta (Stamford, Conn.)*, *13*(5-06), 94–100. https://doi.org/10.1055/a-2776-6270

Rath, J., Ganschow, U. S., Kelm, M., Leschke, M., Vester, E. G., Heintzen, M. P., Schwartzkopff, B., & Strauer, B. E. (1998). Duplex ultrasound risk stratification of percutaneous puncture of the brachial artery for diagnostic and interventional coronary angiography [Article in German]. *Zeitschrift Fur Kardiologie*, *87*(4), 249–257. https://doi.org/10.1007/s003920050177

Ricci, F., Aung, N., Gallina, S., Zemrak, F., Fung, K., Bisaccia, G., Paiva, J. M., Khanji, M. Y., Mantini, C., Palermi, S., Lee, A. M., Piechnik, S. K., Neubauer, S., & Petersen, S. E. (2020). Cardiovascular magnetic resonance reference values of mitral and tricuspid annular dimensions: the UK Biobank cohort. *Journal of Cardiovascular Magnetic Resonance*, *23*(1), 5. https://doi.org/10.1186/s12968-020-00688-y

Ricci, S., Moro, L., & Antonelli Incalzi, R. (2014). The foot venous system: anatomy, physiology and relevance to clinical practice. *Dermatologic Surgery*, *40*(3), 225–233. https://doi.org/10.1111/dsu.12381

Räisänen, S., Sokka, A., Georgiadis, L., Harju, M., Gissler, M., Keski-Nisula, L., Kälviäinen, R., & Heinonen, S. (2013). Infertility treatment and umbilical cord length-novel markers of childhood epilepsy?. *PloS One*, *8*(2), e55394. https://doi.org/10.1371/journal.pone.0055394

S, G. S., K, A., Veeramani, R., V, D. K., & Krishnan, N. (2023). Morphometric evaluation of great vein of Galen and its clinical implications. *Anatomy & Cell Biology*, *56*(1), 32–38. https://doi.org/10.5115/acb.22.051

Saadi, A., Bedoui, M. A., Mokadem, S., Zaghbib, S., Boussaffa, H., Bellali, M., Ayed, H., Bouzouita, A., Derouiche, A., Allouche, M., Chakroun, M., & Slama, R. B. (2024). Anatomy and anatomical variations of adrenal veins and its application to adrenal venous sampling. *Surgical and Radiologic Anatomy*, *46*(4), 543–550. https://doi.org/10.1007/s00276-024-03331-y

Saadi, A., Mokadem, S., Chakroun, M., Hermi, A., Boussaffa, H., Ayed, H., Allouche, M., Bouzouita, A., Derouiche, A., Ben Slama, M. R., Hamdoun, M., & Chebil, M. (2022). A cadaveric anatomical study: anatomy and anatomical variations of left adrenal vein. *Surgical and Radiologic Anatomy*, *44*(5), 689–695. https://doi.org/10.1007/s00276-022-02930-x

Sae-Jung, S., Khamanarong, K., Woraputtaporn, W., & Amarttayakong, P. (2015). Awareness of the median sacral artery during lumbosacral spinal surgery: an anatomic cadaveric study of its relationship to the lumbosacral spine. *European Spine Journal*, *24*(11), 2520–2524. https://doi.org/10.1007/s00586-014-3641-z

Saldarriaga, B., Larrotta, O., & Ballesteros, L. (2023). Morphological characteristics of the left gastric, common hepatic and splenic arteries. A descriptive study in human cadaveric specimens. *Revista Do Colegio Brasileiro de Cirurgioes*, *50*, e20233403. https://doi.org/10.1590/0100-6991e-20233403-en

Saliba, T., Giandotti Gomar, G., Cappeliez, O., Alemán-Gómez, Y., Fahrni, G., & Rotzinger, D. (2026). Ascending aortic length across a large population presenting to the emergency room, a retrospective cross-sectional study. *International Journal of Cardiology. Heart & Vasculature*, *62*, 101874. https://doi.org/10.1016/j.ijcha.2026.101874

Satyapal, K. S., Rambiritch, V., & Pillai, G. (1995). Morphometric analysis of the renal veins. *The Anatomical Record*, *241*(2), 268–272. https://doi.org/10.1002/ar.1092410213

Senevirathne, S. A. M. D. R. U., Nimana, H. K. V., Pirannavan, R., Fernando, P., Salvin, K. A., Liyanage, U. A., Malalasekera, A. P., Mathangasinghe, Y., & Anthony, D. J. (2023). Anatomic description of the distal great saphenous vein to facilitate peripheral venous access during resuscitation: a cadaveric study. *Patient Safety in Surgery*, *17*(1), 2. https://doi.org/10.1186/s13037-023-00351-2

Seong, I. H., & Woo, K. J. (2020). Comparison of the second and third intercostal spaces regarding the use of internal mammary vessels as recipient vessels in DIEP flap breast reconstruction: An anatomical and clinical study. *Archives of Plastic Surgery*, *47*(4), 333–339. https://doi.org/10.5999/aps.2019.01312

Sharma, S., Sureka, B., Varshney, V., Soni, S., Yadav, T., Garg, P. K., & Khera, P. S. (2023). MDCT evaluation of Dorsal Pancreatic Artery and Intrapancreatic arcade anatomy. *Surgical and Radiologic Anatomy*, *45*(11), 1471–1476. https://doi.org/10.1007/s00276-023-03235-3

Shatri, J., Bexheti, D., Bexheti, S., Kabashi, S., Krasniqi, S., Ahmetgjekaj, I., & Zhjeqi, V. (2017). Influence of Gender and Age on Average Dimensions of Arteries Forming the Circle of Willis Study by Magnetic Resonance Angiography on Kosovo's Population. *Open Access Macedonian Journal of Medical Sciences*, *5*(6), 714–719. https://doi.org/10.3889/oamjms.2017.160

Shima, H., Ohno, K., Michi, K., Egawa, K., & Takiguchi, R. (1996). An anatomical study on the forearm vascular system. *Journal of Cranio-maxillo-facial Surgery*, *24*(5), 293–299. https://doi.org/10.1016/s1010-5182(96)80062-x

Silva, G. B., Vellosa, M. T., Cho, A. B., Costa, R. B. I. D., Camargo, O. P., & Mattar, R. (2018). MEDIAL FEMORAL CONDYLE CORTICOPERIOSTEAL FLAP: ANATOMIC STUDY. *Acta Ortopedica Brasileira*, *26*(3), 179–182. https://doi.org/10.1590/1413-785220182603190661

Singhatanadgige, W., Kang, D. G., Wiranuwat, D., Tanavalee, C., Yingsakmongkol, W., & Limthongkul, W. (2018). Awareness of middle sacral artery pathway: A cadaveric study of the presacral area. *Journal of Orthopaedic Surgery (Hong Kong)*, *26*(1), 2309499017754094. https://doi.org/10.1177/2309499017754094

Sinkeet, S., Mwachaka, P., Muthoka, J., & Saidi, H. (2013). Branching pattern of inferior mesenteric artery in a black african population: a dissection study. *ISRN Anatomy*, *2013*, 962904. https://doi.org/10.5402/2013/962904

Steve, A. K., White, C. P., Alkhawaji, A., Hayakawa, T. E. J., Buchel, E. W., & Morris, S. F. (2018). Computed Tomographic Angiography Used for Localization of the Cutaneous Perforators and Selection of Anterolateral Thigh Flap "Bail-Out" Branches. *Annals of Plastic Surgery*, *81*(1), 87–95. https://doi.org/10.1097/SAP.0000000000001433

Stringer, M. D., Restieaux, M., Fisher, A. L., & Crosado, B. (2012). The vertebral venous plexuses: the internal veins are muscular and external veins have valves. *Clinical Anatomy (New York, N.Y.)*, *25*(5), 609–618. https://doi.org/10.1002/ca.21281

Szpinda, M., Szwesta, A., & Szpinda, E. (2007). Morphometric study of the ductus arteriosus during human development. *Annals of Anatomy*, *189*(1), 47–52. https://doi.org/10.1016/j.aanat.2006.06.008

Sánchez-Quintana, D., Cabrera, J. A., Climent, V., Farré, J., Mendonça, M. C., & Ho, S. Y. (2005). Anatomic relations between the esophagus and left atrium and relevance for ablation of atrial fibrillation. *Circulation*, *112*(10), 1400–1405. https://doi.org/10.1161/CIRCULATIONAHA.105.551291

Tinhofer, I. E., Meng, S., Steinbacher, J., Roka-Palkovits, J., Györi, E., Reissig, L. F., Cheng, M. H., Weninger, W. J., & Tzou, C. H. (2017). The surgical anatomy of the vascularized lateral thoracic artery lymph node flap-A cadaver study. *Journal of Surgical Oncology*, *116*(8), 1062–1068. https://doi.org/10.1002/jso.24783

Tomita, H., Yamada, T., Murakami, K., Hashimoto, K., Tazawa, Y., Kumano, R., & Nakajima, Y. (2015). Anatomical variation of thyroid veins on contrast-enhanced multi-detector row computed tomography. *European Journal of Radiology*, *84*(5), 872–876. https://doi.org/10.1016/j.ejrad.2015.02.009

Tribus, C. B., & Belanger, T. (2001). The vascular anatomy anterior to the L5-S1 disk space. *Spine*, *26*(11), 1205–1208. https://doi.org/10.1097/00007632-200106010-00007

Turan, B., Tuncer, M. C., Ertuğrul, Ö. Z., & Çetinçakmak, M. G. (2023). Morphological investigation of deep femoral artery variations using multidetector computed tomography angiography. *Acta Chirurgica Belgica*, *123*(5), 509–516. https://doi.org/10.1080/00015458.2022.2092962

Turin, S. Y., Fracol, M., Keller, E., Markl, M., Collins, J., Krochmal, D., & Kim, J. Y. S. (2020). Gluteal Vein Anatomy: Location, Caliber, Impact of Patient Positioning, and Implications for Fat Grafting. *Aesthetic Surgery Journal*, *40*(6), 642–649. https://doi.org/10.1093/asj/sjz260

Uemura, M., Takemura, A., & Suwa, F. (2007). Bilateral subclavian arteries passing in front of the scalenus anterior muscles. *Anatomical Science International*, *82*(3), 180–185. https://doi.org/10.1111/j.1447-073X.2006.00162.x

Ulku, C. H., Ustun, M. E., Buyukmumcu, M., Cicekcibasi, A. E., & Ziylan, T. (2004). Radial artery graft for bypass of the maxillary to proximal posterior cerebral artery: an anatomical and technical study. *Acta Oto-laryngologica*, *124*(7), 858–862. https://doi.org/10.1080/00016480410017477

Ward, P. G., Fan, A. P., Raniga, P., Barnes, D. G., Dowe, D. L., Ng, A. C., & Egan, G. F. (2017). Improved Quantification of Cerebral Vein Oxygenation Using Partial Volume Correction. *Frontiers in Neuroscience*, *11*, 89. https://doi.org/10.3389/fnins.2017.00089

Wei, Z. R., Wang, D. L., Wang, Y. M., Sun, G. F., Tang, X. J., & Wang, B. (2009). Applied anatomy of medial plantar artery combined flaps and repairing heel and adjacent vast soft tissue defects [Article in Chinese]. *Zhonghua Yi Xue Za Zhi*, *89*(22), 1553–1557. PMID: 19953884

Welle, K., Prangenberg, C., Hackenberg, R. K., Gathen, M., Dehghani, F., & Kabir, K. (2022). Surgical Anatomy of the Radial Nerve at the Dorsal Region of the Humerus: A Cadaveric Study. *The Journal of Bone and Joint Surgery. American Volume*, *104*(13), 1172–1178. https://doi.org/10.2106/JBJS.21.00482

Woraputtaporn, W., Ananteerakul, T., Iamsaard, S., & Namking, M. (2019). Incidence of vertebral artery of aortic arch origin, its level of entry into transverse foramen, length, diameter and clinical significance. *Anatomical Science International*, *94*(4), 275–279. https://doi.org/10.1007/s12565-019-00482-6

Wrona, A., Bonczar, M., Gliwa, J., Papież, M., Szczepanek, E., Sporek, M., Wojciechowski, W., Burdan, F., Walocha, J., & Koziej, M. (2026). Which classification system best represents the inferior mesenteric artery? An imaging-based analysis and literature review. *Folia Morphologica*, *85*, e01726210. https://doi.org/10.5603/fm.108838

Xiang, H., Wang, Y., Yang, Y., Liu, F., Lu, Q., Kong, L., Li, M., Han, Y., & Wang, F. (2022). Anatomical study for the treatment of proximal humeral fracture through the medial approach. *Journal of Orthopaedic Surgery and Research*, *17*(1), 35. https://doi.org/10.1186/s13018-021-02897-2

Xie, Y., Zhang, H., Cao, Z., Zhou, Y., Lu, C., Yin, L., Zhu, S., Su, Y., Niu, X., Ma, L., Yuan, Y., Zhang, Y., Wang, Z., Liu, H., Ren, X., & Shi, Y. (2025). Associations Among Obstructive Sleep Apnea, Thyroid Function and Morphology Changes. *Nature and Science of Sleep*, *17*, 1727–1741. https://doi.org/10.2147/NSS.S507318

Yan, Y., Chen, C., Chen, Y., Wu, Y., & Shi, Z. (1998). Arterial patterns in the thoracic and abdominal segments of the esophagus: anatomy and clinical significance. *Surgical and Radiologic Anatomy*, *20*(6), 399–402. https://doi.org/10.1007/BF01653129

Yang, Y., Dong, H., Song, H., Qiao, L., Cao, S., Wang, L., Ji, B., Guo, M., & Liu, K. (2026). Variation of Normal Thymic Veins With Age And Gender in a Large Series of Subjects on Enhanced Multidetector Computed Tomography. *Current Medical Imaging*, *22*, e15734056473336. https://doi.org/10.2174/0115734056473336260407214814

Yener, Ö., Türkvatan, A., Yüce, G., & Yener, A. Ü. (2015). The normal anatomy and variations of the bronchial arteries: evaluation with multidetector computed tomography. *Canadian Association of Radiologists Journal*, *66*(1), 44–52. https://doi.org/10.1016/j.carj.2014.07.001

Yi, K. H., Lee, J. J., Hur, H. W., & Kim, H. J. (2021). Anatomical consideration of deep calf veins: application to catheter-directed thrombolysis. *Surgical and Radiologic Anatomy*, *43*(12), 2071–2076. https://doi.org/10.1007/s00276-021-02821-7

Zhang, C., Li, A., & Li, F. (2020). The angiographic anatomy of the inferior mesenteric artery in elder [Article in Chinese]. *Zhonghua Wai Ke Za Zhi [Chinese Journal of Surgery]*, *58*(2), 119–124. https://doi.org/10.3760/cma.j.issn.0529-5815.2020.02.009

Zhang, J., & Stringer, M. D. (2010). Ophthalmic and facial veins are not valveless. *Clinical & Experimental Ophthalmology*, *38*(5), 502–510. https://doi.org/10.1111/j.1442-9071.2010.02325.x

Zhang, Y., Zhao, G., Hua, Y., & Li, Y. (2002). Quantitative assessment of Parkinsonian rigidity by vessel Doppler ultrasonography [Article in Chinese]. *Zhonghua Yi Xue Za Zhi*, *82*(14), 952–954. PMID: 12181086

Zhou, Z., Zhao, F., & Yu, J. (2024). The effect of the occipital sinus on the torcular Herophili and neighboring structures. *Heliyon*, *10*(4), e25547. https://doi.org/10.1016/j.heliyon.2024.e25547

Zhu, P., Zhang, X., Luan, H., Feng, J., Cui, J., Wu, Y., & Zhao, Z. (2015). Ultrasonographic measurement of the subclavian vein diameter for assessment of intravascular volume status in patients undergoing gastrointestinal surgery: comparison with central venous pressure. *The Journal of Surgical Research*, *196*(1), 102–106. https://doi.org/10.1016/j.jss.2015.02.063

Zielinsky, P., Sallum, M., Satler, F., Gus, E. I., Nicoloso, L. H., Mânica, J. L., & Piccoli, A. L. (2004). Mobility of the Septum primum does not depend on the foramen ovale diameter in normal fetuses. *Arquivos Brasileiros de Cardiologia*, *83*(4), 304–7; 300–3. https://doi.org/10.1590/s0066-782x2004001600005
