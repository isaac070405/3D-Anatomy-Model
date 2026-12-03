# Adult cardiovascular measurements for the vessel graph

**Status: interim.** This review covers Sections A–D of the brief. Of the 129 register items,
102 measurement rows were extracted from 41 papers and
44 items returned no usable adult human measurement. Every value in `research_findings.csv`
was read from the source text and carries its DOI or PMID.

## Methods and deviations from the brief

Searching used PubMed (`search_articles`, `get_article_metadata`, `convert_article_ids`) across
211
distinct queries, yielding 1494 unique abstracts. Two tools the brief specifies were unavailable:
**Scite** (`verify_papers`, `read_fulltext`, `bibliography`) and **SciSpace** are attached to this
workspace but not connected. DOI verification was therefore performed against the **Crossref** works API
and retraction screening against **Europe PMC** publication types; all 38 DOIs in the findings resolved
and none is retracted (`doi_verification.csv`). References below were built from PubMed and Crossref
metadata rather than the `bibliography` tool. Four sources carry no registered DOI and are identified by
PMID only; these are flagged in the `flag` column rather than dropped, because PubMed verifies their
existence even though Crossref cannot.

Values were extracted in two passes. The first pass used a model-assisted extraction in which every
candidate number had to be returned with a verbatim quotation that was then checked programmatically as
an exact substring of the abstract; rows failing that check were discarded. The second pass, covering
Sections B–D, was a deterministic sentence search followed by direct reading of the candidate sentences.
No number in the table was transcribed from memory. A `flag` column was added beyond the brief's
specified columns to hold implausible-value reasons, as rule 8 requires.

## Section A — replacing estimated radii

The strongest result is that a single healthy-cohort CT series (n = 70, ages 17–89) supplies all seven
thoracic aortic levels in one internally consistent set, including the diaphragm (24.3 mm) and the aortic
valve sinus (29.8 mm), which had no source previously. An ultrasound series of 400 healthy adults supplies
the abdominal aorta at three levels down to the bifurcation (12.9 mm), the level the existing sources did
not reach. The sinus-of-Valsalva estimate of 15.0 mm radius proves almost exactly right (14.9 mm measured).
For the arch branches only a patient series was found, so the brachiocephalic, left common carotid and left
subclavian ostial diameters are marked "patient". The most consequential correction is the profunda femoris
artery: a multidetector CT series of 400 gives 5.62 mm, resolving the implausible "cm" units in the cadaver
paper already on file. Of 28 vessels where a published radius could be set beside the model's placeholder,
20 agree within 25 per cent; the eight that do not are listed in panel b of the summary figure.

## Section B — lengths that disagree with anatomy

Length evidence is markedly weaker than diameter evidence, and the reason is methodological: the available
coronary numbers are **visualised segment lengths** from CT angiography, not anatomical vessel lengths, so
they are lower bounds. Two independent series give left anterior descending lengths of 65 ± 26 mm and
112 ± 34 mm, circumflex 45 ± 20 mm and 80 ± 29 mm, and right coronary 58 ± 24 mm and 116 ± 33 mm. Against
these the model's paths of 150.0, 141.6 and 178.6 mm are long by factors of roughly 1.3 to 2.3, consistent
with the mismatch the repository already documents for the great cardiac vein. One 1975 angiographic series of living subjects
(PMID 1217982, Russian-language, no DOI) gives the abdominal aorta a mean length of 177.1 mm, rising from
172.1 mm below 40 years to 203.7 mm at 71 to 75 years, against the model's 236.3 mm, a ratio of 1.33. No adult
length was found for the common or external iliac arteries or veins, or the ascending aorta, despite targeted
searching, so the model's iliac shortening remains undocumented rather than resolved.

## Section C — veins not yet modelled

A cadaver study of 200 fixed hearts is the single most productive source here, giving ostial diameter,
cannulation distance from the coronary sinus and take-off angle for the middle cardiac vein (1.8 mm, 5.3 mm,
82°), the inferolateral vein of the left ventricle, the left marginal vein and the oblique vein of the left
atrium, together with how often each is present. That is enough to place all four. A silicone-cast study of
40 livers supplies the portal branch lengths missing from Huang 2023, and a CT angiographic study of the
deep cerebral veins gives the internal cerebral vein diameter at both ends (1.49 to 2.05 mm), its length
and the lengths of the straight sinus and the vein of Galen. The azygos system is now covered at all three
levels by a 300-subject CT series. Eight Section C structures returned nothing usable, the small cardiac
and anterior cardiac veins among them.

## Section D — pulmonary circuit, chambers and valve annuli

Chamber data are the best-evidenced material in this review: a Bayesian meta-analysis of 52 cardiovascular
magnetic resonance studies gives sex-specific normative ranges for left and right ventricular end-diastolic
volume index, and a 486-subject echocardiographic cohort gives septal thickness, left ventricular internal
diameter and posterior wall thickness separately for men and women. The pulmonary trunk is well covered
(25.9 mm in healthy participants; 26.5 mm men, 25.8 mm women) and the four pulmonary vein ostia come from a
normative multidetector CT analysis with distances to first bifurcation. Three gaps persist and matter for
the next build stage: the pulmonary bifurcation angle, the lobar artery diameters, and **normal valve annulus
diameters** — every tricuspid, mitral, pulmonary and aortic annulus figure retrieved came from surgical or
transcatheter patient cohorts, so no healthy-adult annulus value is offered rather than a patient value
presented as normal.

## Recommended value per vessel

| Section | Vessel | Measure | Value | Unit | Radius (mm) | Method | n | Population | PMID |
|---|---|---|---|---|---|---|---|---|---|
| A | thoracic aorta | diameter at aortic valve sinus | 2.98 +/- 0.46 | cm | 14.9 | CT (helical, non-contrast) | 70 | healthy (no cardiovascular disease, age 17-89) | 12063451 |
| A | thoracic aorta | diameter at ascending aorta | 3.09 +/- 0.41 | cm | 15.45 | CT (helical, non-contrast) | 70 | healthy (no cardiovascular disease, age 17-89) | 12063451 |
| A | thoracic aorta | diameter at aorta proximal to innominate artery | 2.94 +/- 0.42 | cm | 14.7 | CT (helical, non-contrast) | 70 | healthy (no cardiovascular disease, age 17-89) | 12063451 |
| A | thoracic aorta | diameter at proximal transverse arch | 2.77 +/- 0.37 | cm | 13.85 | CT (helical, non-contrast) | 70 | healthy (no cardiovascular disease, age 17-89) | 12063451 |
| A | thoracic aorta | diameter at distal transverse arch | 2.61 +/- 0.41 | cm | 13.05 | CT (helical, non-contrast) | 70 | healthy (no cardiovascular disease, age 17-89) | 12063451 |
| A | thoracic aorta | diameter at aortic isthmus | 2.47 +/- 0.40 | cm | 12.35 | CT (helical, non-contrast) | 70 | healthy (no cardiovascular disease, age 17-89) | 12063451 |
| A | thoracic aorta | diameter at thoracic aorta at the diaphragm | 2.43 +/- 0.35 | cm | 12.15 | CT (helical, non-contrast) | 70 | healthy (no cardiovascular disease, age 17-89) | 12063451 |
| A | abdominal aorta | diameter upper abdominal aorta (D1) | 1.58 ± 0.24 | cm | 7.9 | ultrasound | 400 | healthy adults | 32134028 |
| A | abdominal aorta | diameter at the level of the renal arteries (D2) | 1.40 ± 0.20 | cm | 7.0 | ultrasound | 400 | healthy adults | 32134028 |
| A | abdominal aorta | diameter at the aortic bifurcation (D3) | 1.29 ± 0.23 | cm | 6.45 | ultrasound | 400 | healthy adults | 32134028 |
| A | brachiocephalic trunk | origin (trunk) diameter | 12.2±1.7 | mm | 6.1 | CT angiography | 33 | patient (total endovascular arch repair candidates) | 32495679 |
| A | left common carotid artery | origin (trunk) diameter | 7.5±1.4 | mm | 3.75 | CT angiography | 33 | patient (total endovascular arch repair candidates) | 32495679 |
| A | left subclavian artery | origin (trunk) diameter | 8.0±0.8 | mm | 4.0 | CT angiography | 33 | patient (total endovascular arch repair candidates) | 32495679 |
| A | posterior intercostal artery (third) | outer diameter at the midaxillary line | 0.78 +/- 0.33 | mm | 0.39 | cadaver | 198 | healthy | 14619589 |
| B | right coronary artery | length visualised on multislice spiral CT | 116+/-33 | mm |  | CT angiography (retrospectively ECG-gated) | not stated | patient | 11104739 |
| A | radial artery | lumen diameter | 2.2 ± 0.4 | mm | 1.1 | ultrasound | 195 | healthy (anaesthetised surgical patients, no vascular disease) | 26013978 |
| A | ulnar artery (distal) | diameter, men | 2.2 +/- 0.46 | mm | 1.1 | ultrasound | not stated | healthy men | 9842685 |
| A | superficial palmar arch | diameter between 2nd and 3rd common palmar digital arteries | 1.86 ± 0.08 | mm | 0.93 | cadaver | 40 | healthy | 38167619 |
| A | ulnar artery, deep palmar branch | diameter at origin | 1.90 ± 0.36 | mm | 0.95 | fixed cadaver | 30 | healthy | 35145780 |
| A | thoracoacromial artery | mean vessel diameter | 4.2 | mm | 2.1 | fixed cadaver | 12 | healthy | 31018692 |
| A | suprascapular artery | external diameter | 2.2 | mm | 1.1 | cadaver | 18 | healthy | 12973471 |
| A | facial artery | main trunk diameter | 3.05 ± 0.69 | mm | 1.53 | cadaver | 74 sides | healthy | 41366554 |
| A | axillary artery | mean diameter | 6.79 | mm | 3.4 | CT | 48 | patient | 40094171 |
| A | brachial artery | mean diameter | 3.8 | mm | 1.9 | not stated in abstract | 94 | patient (dialysis access assessment) | 32389064 |
| A | profunda femoris (deep femoral) artery | average diameter | 5.62 | mm | 2.81 | CT angiography (multidetector) | 400 | reference population | 35727119 |
| A | subclavian vein | mean diameter (supraclavicular ultrasound) | 9.47 ± 1.78 | mm | 4.74 | ultrasound | not stated | patient (catheterisation candidates) | 42034986 |
| A | azygos vein | mean diameter | 6.37 | mm | 3.19 | CT (thoracic) | 300 | adults aged 18-87 | 41256082 |
| C | hemiazygos vein | mean diameter | 3.95 | mm | 1.98 | CT (thoracic) | 300 | adults aged 18-87 | 41256082 |
| C | accessory hemiazygos vein | mean diameter | 3.12 | mm | 1.56 | CT (thoracic) | 300 | adults aged 18-87 | 41256082 |
| A | brachiocephalic vein (left) | cross-sectional diameter, mid segment | 13 (+/-5.0) x 13 (+/-4.8) | mm | 6.5 | CT angiography | 30 | patient | 17377181 |
| A | superior sagittal sinus | diameter | 6.4 ± 1 | mm | 3.2 | MR venography | not stated | mixed clinical | 40656806 |
| A | sigmoid sinus | diameter | 7.7 ± 1.4 | mm | 3.85 | imaging-based endovascular access review | not stated | adult | 34101849 |
| A | transverse sinus | diameter | 6.2 ± 1.4 | mm | 3.1 | imaging-based endovascular access review | not stated | adult | 34101849 |
| A | inferior petrosal sinus | mean diameter | 1.4 (SD ±0.51) | mm | 0.7 | angiography | not stated | patient | 41469204 |
| A | middle cardiac vein | diameter | 1.8 ± 0.5 | mm | 0.9 | fixed cadaver heart | 200 | healthy (mean age 48.7) | 30740749 |
| C | right hepatic vein | diameter at rest | 8.64 ± 1.85 | mm | 4.32 | ultrasound | not stated | healthy volunteers | 28319252 |
| C | right portal vein | length, men | 2.096±0.602 | cm |  | cadaver silicone cast | 40 livers | healthy | 30637156 |
| C | left portal vein | length, men | 3.450±0.661 | cm |  | cadaver silicone cast | 40 livers | healthy | 30637156 |
| C | internal cerebral vein | diameter at origin | 1.49 ± 0.39 | mm | 0.75 | CT angiography | not stated | adult | 33746586 |
| C | internal cerebral vein | diameter at termination | 2.05 ± 0.47 | mm | 1.03 | CT angiography | not stated | adult | 33746586 |
| C | internal cerebral vein | length | 36.86 ± 3.74 | mm |  | CT angiography | not stated | adult | 33746586 |
| C | great cerebral vein of Galen | length | 9.30 ± 4.76 | mm |  | CT angiography | not stated | adult | 33746586 |
| C | occipital emissary vein | maximum diameter, proximal (control group) | 1.6 | mm | 0.8 | CT venography | not stated | control (non-pseudotumor) | 31072972 |
| C | venovertebral (vertebral) veins | mean diameter | 2.24+/-0.74 | mm | 1.12 | cadaver | 37 veins | healthy | 18046171 |
| C | occipital vein | mean diameter before dilation | 1.85 (0.85) | mm | 0.93 | cadaver dissection | 6 | healthy | 39749724 |
| D | pulmonary trunk | mean diameter, healthy participants | 25.9 | mm | 12.95 | CT | not stated | healthy | 25955036 |
| D | right superior pulmonary vein | mean ostial diameter | 17.6 | mm | 8.8 | multidetector CT | not stated | patient (pre-ablation) | 17236990 |
| D | left superior pulmonary vein | mean ostial diameter | 16.6 | mm | 8.3 | multidetector CT | not stated | patient (pre-ablation) | 17236990 |
| D | right inferior pulmonary vein | mean ostial diameter | 17.1 | mm | 8.55 | multidetector CT | not stated | patient (pre-ablation) | 17236990 |
| D | left inferior pulmonary vein | mean ostial diameter | 14.8 | mm | 7.4 | multidetector CT | not stated | patient (pre-ablation) | 17236990 |
| D | left ventricle | end-diastolic volume index, pooled normative range (men) | 60 to 109 | mL/m^2 |  | cardiovascular magnetic resonance (meta-analysis) | 12,812 healthy adults screened; 52 studies meta-analysed | healthy men | 38377242 |
| D | left ventricle | end-diastolic volume index, pooled normative range (women) | 56 to 96 | mL/m^2 |  | cardiovascular magnetic resonance (meta-analysis) | 12,812 healthy adults screened; 52 studies meta-analysed | healthy women | 38377242 |
| D | right ventricle | end-diastolic volume index, pooled normative range (men) | 64 to 115 | mL/m^2 |  | cardiovascular magnetic resonance (meta-analysis) | 12,812 healthy adults screened; 52 studies meta-analysed | healthy men | 38377242 |
| D | right ventricle | end-diastolic volume index, pooled normative range (women) | 57 to 99 | mL/m^2 |  | cardiovascular magnetic resonance (meta-analysis) | 12,812 healthy adults screened; 52 studies meta-analysed | healthy women | 38377242 |
| D | interventricular septum | end-diastolic thickness, men (median [IQR]) | 10[9-12] | mm |  | echocardiography | 202 men | healthy community population | 37354384 |
| D | left ventricle | internal diameter at end-diastole, men | 45[43-49] | mm |  | echocardiography | 202 men | healthy | 37354384 |
| D | left atrium | mean volume | 37+/-8 | mL |  | echocardiography | not stated | healthy | 16501294 |

## Items with no usable adult source

These 44 items returned no adult human measurement. The exact queries tried are recorded in the
`note` column of each row in `research_findings.csv`.

- **inferior mesenteric artery** (ABD08) — Section A
- **vertebral artery (healthy cohort)** (HNL01/HNR01) — Section A
- **lingual artery** (HNL/HNR lingual) — Section A
- **maxillary artery (lumen diameter)** (HNL/HNR maxillary) — Section A
- **thyrocervical trunk** (TCL01/TCR01) — Section A
- **inferior thyroid artery** (TCL02/TCR02) — Section A
- **dorsal scapular artery** (TCL04/TCR04) — Section A
- **common interosseous artery** (ARL07/ARR07) — Section A
- **profunda brachii (deep brachial) artery** (AXL09/AXR09) — Section A
- **inferior epigastric artery** (LGL04) — Section B
- **tibioperoneal trunk** (LGL07/LGR07) — Section B
- **renal vein** (VAB renal) — Section A
- **external iliac vein (healthy cohort)** (VLGL02/VLGR02) — Section B
- **internal iliac vein** (VLGL04/VLGR04) — Section B
- **popliteal vein** (VLGL06/VLGR06) — Section B
- **radial and ulnar veins** (VAL/VAR radial-ulnar) — Section A
- **brachial veins (healthy cohort)** (VAL/VAR brachial) — Section A
- **median cubital and median antebrachial veins** (VAL/VAR mediancubital) — Section A
- **anterior and posterior tibial veins** (VLGL/VLGR tibial) — Section B
- **small saphenous vein** (VLGL/VLGR ssv) — Section B
- **great saphenous vein below the saphenofemoral junction** (VLGL/VLGR gsv) — Section B
- **external jugular vein (mean diameter)** (VHL/VHR ejv) — Section A
- **lingual, superficial temporal, retromandibular and maxillary veins** (VHL/VHR face) — Section A
- **supraorbital, supratrochlear, angular and inferior ophthalmic veins** (VHL/VHR orbit) — Section A
- **common and external iliac artery length** (LGL01/LGR01) — Section B
- **common and external iliac vein length** (VLGL02-03) — Section B
- **great cardiac vein length (second source)** (VCV01) — Section B
- **ascending aorta length (independent source)** (AOE02) — Section B
- **inferior mesenteric vein** ((not modelled)) — Section C
- **superficial middle cerebral vein** ((not modelled)) — Section C
- **basal vein of Rosenthal** ((not modelled)) — Section C
- **anterior cardiac veins** ((not modelled)) — Section C
- **small cardiac vein** ((not modelled)) — Section C
- **superior, middle and inferior thyroid veins** ((not modelled)) — Section C
- **profunda femoris vein** ((not modelled)) — Section C
- **lumbar veins (normal adult diameter)** ((not modelled)) — Section C
- **pulmonary trunk bifurcation angle** ((next build stage)) — Section D
- **lobar pulmonary arteries** ((next build stage)) — Section D
- **common pulmonary venous ostium frequency** ((next build stage)) — Section D
- **tricuspid annulus diameter (healthy adults)** ((next build stage)) — Section D
- **mitral annulus diameter (healthy adults)** ((next build stage)) — Section D
- **pulmonary valve annulus diameter (healthy adults)** ((next build stage)) — Section D
- **aortic annulus diameter (healthy adults)** ((next build stage)) — Section D
- **right atrium volume and dimensions** ((next build stage)) — Section D

## References

1. Achenbach S; Ulzheimer S; Baum U; Kachelriess M; Ropers D; Giesler T (2000). Noninvasive coronary angiography by retrospectively ECG-gated multislice spiral CT. *Circulation*. https://doi.org/10.1161/01.cir.102.23.2823
2. Aktaş GD; Koplay M; Karabulut AK; Sindel M (2025). Mapping the Azygos System: An Evaluation from Age and Sex Perspectives. *Journal of clinical practice and research*. https://doi.org/10.14744/cpr.2025.63396
3. Aktekin M; Demiryürek D; Bayramoglu A; Tüccar E (2003). The significance of the neurovascular structures passing through the spinoglenoid notch. *Saudi medical journal*. PMID: 12973471
4. Basavanthappa R; Luthra L; Gangadharan AN; A RK; M AK; Jp VV (2020). Single-stage basilic vein transposition-An effective and viable autogenous access for dialysis. *Vascular*. https://doi.org/10.1177/1708538120923179
5. Berk AZ; Balaban O; Eman A; Dikmen B (2026). Sono-anatomy of the supraclavicular region for ultrasound-guided subclavian vein catheterization: revaluation of a former method. *BMC anesthesiology*. https://doi.org/10.1186/s12871-026-03857-1
6. Chassin-Trubert L; Gandet T; Ozdemir BA; Lounes Y; Alric P; Canaud L (2020). Aortic Arch Anatomy Pattern in Patients Treated Using Double Homemade Fenestrated Stent-Grafts for Total Endovascular Aortic Arch Repair. *Journal of endovascular therapy : an official journal of the International Society of Endovascular Specialists*. https://doi.org/10.1177/1526602820931787
7. Chernoff DM; Ritchie CJ; Higgins CB (1997). Evaluation of electron beam CT coronary angiography in healthy subjects. *AJR. American journal of roentgenology*. https://doi.org/10.2214/ajr.169.1.9207507
8. Choi NR; Gil YC (2025). Correlation between facial artery types and the diameter of its main trunk in Korea cadavers. *Surgical and radiologic anatomy : SRA*. https://doi.org/10.1007/s00276-025-03789-4
9. Chung MH; Gil BM; Kwon SS; Park HI; Song SW; Jung NY (2018). Computed tomographic thoracic morphologic indices in normal subjects and patients with chronic obstructive pulmonary disease: Comparison with spiral CT densitometry and pulmonary function tests. *European journal of radiology*. https://doi.org/10.1016/j.ejrad.2018.01.014
10. Cronin P; Kelly AM; Desjardins B; Patel S; Gross BH; Kazerooni EA (2007). Normative analysis of pulmonary vein drainage patterns on multidetector CT with measurements of pulmonary vein ostial diameter and distance to first bifurcation. *Academic radiology*. https://doi.org/10.1016/j.acra.2006.11.004
11. Dawani P; Mahajan A; Vasudeva N; Mishra S (2022). Variations in the Pattern of the Deep Palmar Arch of the Hand and Its Surgical Importance. *Cureus*. https://doi.org/10.7759/cureus.20873
12. Ezenwugo UM; Okwudire EG; Njeze NR; Maduforo CO; Moemenam OO (2020). Abdominal aortic diameter and its determinants among healthy adults in Port Harcourt, Nigeria. *Nigerian journal of clinical practice*. https://doi.org/10.4103/njcp.njcp_33_19
13. Gloviczki P; Comerota AJ; Dalsing MC; Eklof BG; Gillespie DL; Gloviczki ML (2011). The care of patients with varicose veins and associated chronic venous diseases: clinical practice guidelines of the Society for Vascular Surgery and the American Venous Forum. *Journal of vascular surgery*. https://doi.org/10.1016/j.jvs.2011.01.079
14. Hager A; Kaemmerer H; Rapp-Bernhardt U; Blücher S; Rapp K; Bernhardt TM (2002). Diameters of the thoracic aorta throughout life as measured with helical computed tomography. *The Journal of thoracic and cardiovascular surgery*. https://doi.org/10.1067/mtc.2002.122310
15. Hedjoudje A; Piveteau A; Gonzalez-Campo C; Moghekar A; Gailloud P; San Millán D (2019). The Occipital Emissary Vein: A Possible Marker for Pseudotumor Cerebri. *AJNR. American journal of neuroradiology*. https://doi.org/10.3174/ajnr.A6061
16. Hou K; Ji T; Luan T; Yu J (2021). CT angiographic study of the cerebral deep veins around the vein of Galen. *International journal of medical sciences*. https://doi.org/10.7150/ijms.54891
17. Ipek-Ugay S; Tzschätzsch H; Braun J; Fischer T; Sack I (2017). Physiologic Reduction of Hepatic Venous Blood Flow by the Valsalva Maneuver Decreases Liver Stiffness. *Journal of ultrasound in medicine : official journal of the American Institute of Ultrasound in Medicine*. https://doi.org/10.7863/ultra.16.07046
18. Lee D; Kim JY; Kim HS; Lee KC; Lee SJ; Kwak HJ (2016). Ultrasound evaluation of the radial artery for arterial catheterization in healthy anesthetized patients. *Journal of clinical monitoring and computing*. https://doi.org/10.1007/s10877-015-9704-9
19. Lee H; Hwang SJ; Koh KH (2026). Topographic anatomy of suprascapular artery branches in the supraspinatus fossa: surgical implications for rotator cuff and muscle advancement. *Surgical and radiologic anatomy : SRA*. https://doi.org/10.1007/s00276-026-03970-3
20. Lee SH; Kim YJ; Lee HJ; Kim HY; Kang YA; Park MS (2015). Comparison of CT-Determined Pulmonary Artery Diameter, Aortic Diameter, and Their Ratio in Healthy and Diverse Clinical Conditions. *PloS one*. https://doi.org/10.1371/journal.pone.0126646
21. Li H; Song Y; Dai S; Chen Q; Zhu L; Jing S (2003). [An applied anatomy study on bronchial artery and posterior intercostal artery]. *Sichuan da xue xue bao. Yi xue ban = Journal of Sichuan University. Medical science edition*. PMID: 14619589
22. Liu J; Chen DF; Chen WY; Guo H; Li ZH (2013). Clinical anatomy related to the hepatic veins for right lobe living donor liver transplantation. *Clinical anatomy (New York, N.Y.)*. https://doi.org/10.1002/ca.22052
23. Maeng DH; Kim SY; Lee SH; Jang JS (2007). Venovertebral vein: morphometric analysis and significance for the transabdominal spine surgeon. *Journal of spinal disorders & techniques*. https://doi.org/10.1097/BSD.0b013e31803755bf
24. Matur AV; Johnson MD; Palmisciano P; Na J; Hoz SS; Smith MS (2026). Venous Drainage Patterns of the Cavernous Sinus: A Retrospective Angiographic Analysis. *AJNR. American journal of neuroradiology*. https://doi.org/10.3174/ajnr.A9152
25. Mazur M; Żabówka A; Bolechała F; Kopacz P; Klimek-Piotrowska W; Hołda MK (2019). Variations and angulation of the coronary sinus tributaries: Implications for left ventricular pacing. *Pacing and clinical electrophysiology : PACE*. https://doi.org/10.1111/pace.13618
26. Opie NL; O'Brien TJ (2022). The potential of closed-loop endovascular neurostimulation as a viable therapeutic approach for drug-resistant epilepsy: A critical review. *Artificial organs*. https://doi.org/10.1111/aor.14007
27. Paudel S; Sah R; Singh RK; Kayastha P; Katwal S (2024). Dural Venous Sinus Variations Observed in Magnetic Resonance Venography at a Tertiary Care Hospital: An Observational Study. *JNMA; journal of the Nepal Medical Association*. https://doi.org/10.31729/jnma.8795
28. Portenard AC; Auquit-Auckbur I; Gardeil L; Elbaz B; Carricaburu A; Duparc F (2019). Anatomical study of the perforator flap based on the acromial branch of the thoraco-acromial artery (abTAA flap): a cadaveric study. *Surgical and radiologic anatomy : SRA*. https://doi.org/10.1007/s00276-019-02322-8
29. Salik E; Daftary A; Tal MG (2007). Three-dimensional anatomy of the left central veins: implications for dialysis catheter placement. *Journal of vascular and interventional radiology : JVIR*. https://doi.org/10.1016/j.jvir.2006.12.721
30. Shrikantaiah VC; Basappa M; Hazrika S; Ravindranath R (2018). Study of surgical anatomy of portal vein of liver segments by cast method and its clinical implications. *Anatomy & cell biology*. https://doi.org/10.5115/acb.2018.51.4.232
31. Simić M; Bumbaširević M; Jović D; Bogosavljević N; Vujačić M; Erić D (2024). Persistent median artery and communicating branch related to the superficial palmar arch. *Scientific reports*. https://doi.org/10.1038/s41598-023-50935-2
32. Taute BM; Behrmann C; Cappeller WA; Podhaisky H (1998). [Ultrasound image of the hypothenar hammer syndrome]. *Ultraschall in der Medizin (Stuttgart, Germany : 1980)*. https://doi.org/10.1055/s-2007-1000494
33. Trainotti S; Hoffmann TK; Rotter N; Greve J; Veit JA; Schuler P (2019). Pectoralis Major Muscle Free Flap: Anatomical Studies on Pedicle Length and Vessel Diameter. *Ear, nose, & throat journal*. https://doi.org/10.1177/0145561319840821
34. Turan B; Tuncer MC; Ertuğrul ÖZ; Çetinçakmak MG (2023). Morphological investigation of deep femoral artery variations using multidetector computed tomography angiography. *Acta chirurgica Belgica*. https://doi.org/10.1080/00015458.2022.2092962
35. Valdes CA; Drew K; Sharaf OM; Ahmed MM; Parker AM; Vilaro JR (2025). Anatomic Suitability for Axillary Intra-Aortic Balloon Pump Circulatory Support. *Artificial organs*. https://doi.org/10.1111/aor.14994
36. Vandroux D; Houehanou YC; Magne J; Saka D; Sonou A; Amidou S (2023). Normal reference values of cardiac chamber sizes and functional parameters in a beninese community population: the TAHES study. *The international journal of cardiovascular imaging*. https://doi.org/10.1007/s10554-023-02892-0
37. Vos DJ; Hadford S; Ciolek PJ; Genther DJ; Fritz MA (2025). Use of Occipital Vessels in Head and Neck Microvascular Reconstruction: A Comprehensive Preclinical Evaluation. *The Laryngoscope*. https://doi.org/10.1002/lary.31994
38. Yamaguchi K; Tanabe K; Tani T; Yagi T; Fujii Y; Konda T (2006). Left atrial volume in normal Japanese adults. *Circulation journal : official journal of the Japanese Circulation Society*. https://doi.org/10.1253/circj.70.285
39. Zhan Y; Friedrich MG; Dendukuri N; Lu Y; Chetrit M; Schiller I (2024). Meta-Analysis of Normal Reference Values for Right and Left Ventricular Quantification by Cardiovascular Magnetic Resonance. *Circulation. Cardiovascular imaging*. https://doi.org/10.1161/CIRCIMAGING.123.016090
40. de la Peña-Salcedo JA; López-Monjardin H (2000). Sleeve anastomosis in head and neck reconstruction. *Microsurgery*. https://doi.org/10.1002/1098-2752(2000)20:4<193::aid-micr9>3.0.co;2-u
41. Shendrik IuG (1975). [X-ray anatomy of the abdominal aorta and its branches according to angiographic findings in living subjects]. *Arkhiv anatomii, gistologii i embriologii*, 69(12), 42-47. PMID: 1217982
