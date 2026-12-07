# Research brief for Claude Science

Task: find published adult human measurements that replace the estimated values in the cardiovascular graph model, and report them in a fixed format. Do not edit code. A second session applies the values.

## Context

- The model is a directed vessel graph in `anatomy-cardiovasc-network/src/anatomy_cardiovasc_network/data/aorta_centerline.json` (331 nodes, 341 edges). Each edge carries `radius_mm` as a start and end pair.
- `anatomy-cardiovasc-network/src/anatomy_cardiovasc_network/build_centerline.py` generates the JSON. Every radius is set per edge in that file, and each unsourced one is labelled "estimate" in a code comment.
- `anatomy-cardiovasc-network/README.md` lists the sources already used, with DOIs. Do not re-research those (section "Sources" and the "Vein sources" subsections).
- The reader is a Year 3 Bachelor of Science student (Nutrition Sciences and Marine Science, University of Sydney), so the write-up uses an academic register.

## Rules

1. Only adult human data. Mark paediatric, animal, fetal and mixed series as unusable.
2. Prefer healthy or reference-population series. A patient series is allowed only if marked "patient" in the output.
3. Report the value as printed, with its unit. Diameter and radius are different. The model needs radius (diameter divided by 2), so give both.
4. State the method (cadaver, ultrasound, CT, MRI, angiography) and the sample size. Cadaver, fixed tissue, Valsalva and contrast CT give different sizes.
5. Read the full text (PubMed Central, Scite `read_fulltext`, SciSpace `fetch`) when the abstract has no number. Mark each row "abstract" or "full text".
6. Check every DOI with the `verify_papers` tool. Drop retracted and unverifiable papers.
7. No invented numbers. If nothing usable exists, write "none found" and list the queries tried.
8. A value outside the plausible range for the vessel goes in a flag column with the reason. Do not silently discard it.

## Output

Create `anatomy-cardiovasc-network/research/research_findings.csv` with these columns:

`edge_or_item, vessel, side, measure, value, unit, radius_mm, method, n, population, evidence_level, doi, pmid, note`

- `edge_or_item`: the edge id or group from the tables below.
- `evidence_level`: "abstract", "full text" or "none found".
- One row per measurement. Several papers for one vessel get several rows. Recommend one value per vessel in the `note` column ("recommended").

Then create `anatomy-cardiovasc-network/research/research_findings.md`: a short academic summary per section (150 words each), with APA 7 references from the `bibliography` tool and a list of vessels where nothing was found.

## Section A: replace estimated radii (highest priority)

Current values are placeholders. Edge ids are in the generator.

| Group | Vessels and current radius (mm) | Wanted |
|---|---|---|
| Aorta | descending thoracic, abdominal (suprarenal, infrarenal), aortic taper ends. See `ABD*` edges and the aorta rows in the generator | Radius at the diaphragm, at the celiac origin, below the renal arteries, at the bifurcation |
| Aortic branches | brachiocephalic, left common carotid, left subclavian, celiac, SMA, renal, IMA, intercostal | Origin diameter, normal adult |
| Arm arteries | axillary, brachial, radial, ulnar, interosseous, palmar arches, shoulder branches (thoracoacromial, subscapular, circumflex humeral, profunda brachii) | Healthy diameter, ultrasound or MRA |
| Head and neck arteries | vertebral, external carotid branches (facial, lingual, maxillary, superficial temporal), thyrocervical branches | Diameter, normal adult |
| Leg arteries | profunda femoris (the source paper prints implausible units), epigastric, tibioperoneal trunk | Origin diameter |
| Coronary | taper ends of the four coronary arteries | Distal diameters |
| Systemic veins | brachiocephalic 7.0, subclavian 5.0, renal 4.0, gonadal 1.5 to 2.0, external iliac 5.5, internal iliac 3.5, femoral 4.5, azygos taper 3.0, popliteal 3.5 | Diameter, healthy adult, supine |
| Arm veins | radial and ulnar 1.2, brachial 2.0, cephalic 1.8 to 2.5, basilic 2.0 to 3.0, median cubital 1.5, median antebrachial 1.2 | Ultrasound diameters (van Loon 2021 gives only a ranking) |
| Leg veins | tibial 1.5 to 2.5, small saphenous 1.5 to 2.5, great saphenous below the junction 1.6 | Ultrasound diameters at named levels |
| Dural sinuses | superior sagittal 3.0, straight 2.0, transverse and sigmoid 3.0, inferior petrosal 1.5 | MR venography or cadaver widths |
| Face and neck veins | external jugular 2.0, facial 1.3 to 1.5, lingual 0.9, superficial temporal 1.0, retromandibular 2.0, maxillary 1.1, supraorbital, supratrochlear, angular 0.8 to 1.1, inferior ophthalmic 0.9 | Diameter, any method |
| Cardiac veins | middle cardiac vein 1.2 | Cadaver or CT diameter |
| Sinus of Valsalva | bulge radius 15.0 | Sinus diameter, healthy adult |

## Section B: lengths that disagree with anatomy

The graph keeps the viewer's path lengths. Report adult mean length (mm) with range, so the mismatch can be documented or corrected:

- Common and external iliac veins and arteries (model about half of adult length).
- Great cardiac vein (model 229 mm, cadaver mean 68 mm).
- Ascending aorta, abdominal aorta, left anterior descending, circumflex and right coronary arteries.

## Section C: veins and branches

Modelled since the first brief (edge IDs in `research_targets.csv`). Each still needs a sourced radius and length, because the network values are estimates:

- Hepatic veins, right, middle and left (VLV01, VLV03, VLV04), where they enter the IVC.
- Right and left portal branches (VPV04, VPV05). Huang 2023 gives right 15.7 mm and left 13.4 mm, confirm and add length.
- Inferior mesenteric vein (VPV06).
- Internal cerebral veins (VCB01, VCB02) and the great cerebral vein of Galen (VCB03).

Not yet modelled. For each, give typical radius, length and the point where it joins its parent, plus a source:

- Lumbar veins, hemiazygos and accessory hemiazygos veins.
- Superficial middle cerebral vein, basal vein of Rosenthal, emissary veins.
- Anterior, posterior and left marginal cardiac veins, small cardiac vein, oblique vein of the left atrium.
- Profunda femoris vein, perforating veins, vertebral and occipital veins, thyroid veins.

## Section D: pulmonary circuit and heart chambers

Modelled as edges PUL01 to PUL07 with radii from the README table: pulmonary trunk, right and left pulmonary arteries, and the four pulmonary veins. Still to collect for the next build stage:

- Lobar pulmonary arteries: diameter and length. Trunk, right and left arteries: length and bifurcation angle.
- Four pulmonary veins: ostial diameter, length to the left atrium, common ostium frequency.
- Chambers: end-diastolic volume, wall thickness (septum, free wall), long axis and short axis dimensions for right atrium, right ventricle, left atrium, left ventricle. Give sex-specific reference ranges (cardiac MRI or echocardiography guidelines).
- Valve annulus diameters (tricuspid, pulmonary, mitral, aortic).

## Section E: vessels missing from the reference diagrams

Found by comparing the 3D page against textbook vessel diagrams (2026-12-07). Rows are in `research_findings_support/research_targets.csv` with section E and `in_model` False. For each, give typical radius, length and the parent it joins, plus a source:

- Thoracic aorta branches: bronchial, pericardial, mediastinal, esophageal, superior phrenic arteries.
- Abdominal aorta branches: inferior phrenic, middle suprarenal, cystic, lumbar, median sacral, ovarian, pancreaticoduodenal and pancreatic arteries.
- Head and neck: ophthalmic artery, internal thoracic artery, the arterial circle as one ring.
- Leg arteries: lateral circumflex femoral, genicular, medial and lateral plantar, dorsal (arcuate) arch, plantar arch, foot digital arteries.
- Trunk veins: esophageal, mediastinal, internal thoracic, intercostal, phrenic, adrenal.
- Head veins: inferior sagittal and occipital sinuses.
- Arm veins: subscapular, palmar venous arches, hand digital veins.
- Leg and pelvic veins: femoral circumflex, fibular, gluteal, lateral sacral, internal pudendal, obturator, medial and lateral plantar, plantar and dorsal venous arches, foot digital veins.
- Fetal circulation: ductus arteriosus, ductus venosus, foramen ovale, umbilical arteries and vein.

## Search tools to use

PubMed (`search_articles`, `get_article_metadata`, `get_full_text_article`), Scite (`search_literature`, `read_fulltext`, `verify_papers`, `bibliography`), SciSpace (`search`, `fetch`, `extract_data`). Journal sites are blocked by the proxy, so open access full text comes through PubMed Central.

Work section by section and write the CSV rows as you go. Report progress after each section.

## Done when

- `research_findings.csv` has a row or a "none found" entry for every item in sections A to E.
- `research_findings.md` lists the recommended value per vessel and the unresolved gaps.
- Every DOI passed `verify_papers`.
