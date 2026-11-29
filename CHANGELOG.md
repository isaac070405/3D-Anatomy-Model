# Changelog

All notable changes to this project are listed here, newest first. Dates are in ISO format.

## Unreleased

- Add a Close-ups page next to Explore Anatomy (`index.html`, `closeups.js`, `regions.js`, `anatomy-closeups.js`, `anatomy-alveolus.js`, `anatomy-part2.js`, language packs). Two tabs at the top of the panel switch pages, and the address `#closeups` opens the second one. The heart chambers and valves (with the cutaway slider), the single alveolar unit and the menstrual cycle moved off the Explore page onto it, and the page has no sex setting: entering it switches the body to female behind the scenes for the cycle view and leaving it restores the earlier sex. The alveolar unit is split into three focuses (terminal bronchiole to alveolar duct, atrium and alveolar sac with the pores of Kohn, and the cutaway wall with the blood-air barrier), each with its own copy of the arteriole and venule it needs. New focuses for the eye (a bisected eye, about 3 times life size), the ear (a coronal section with outer, middle and inner ear, about 2 times) and the placenta (a block section with villi, spiral arteries, the umbilical cord and a placental-barrier inset). These three are procedural meshes in hidden groups, so they never show in the main model, the layers or the explode view. The region engine now switches on every hidden container above a magnified group and switches it off again on reset. The new three focuses and the page were checked for syntax and for the panel layout only; the 3D shapes have not been viewed in a browser yet.
- Add the missing upper limb tendons and the extensor retinaculum (`anatomy-part1.js`). The rotator cuff tendons (supraspinatus, infraspinatus, teres minor, subscapularis) run as arcs on the humeral head up to the edge of their tubercle, and the pectoralis major, brachialis and pronator teres tendons are added. On the back of the wrist and hand, four extensor digitorum tendons run under the new extensor retinaculum and along the fingers to the distal phalanges, and the extensor carpi radialis longus and brevis tendons end on the bases of the second and third metacarpals. Names are added to the Latin and Spanish packs and the Chinese packs. Tendons of muscles that are not in the model (extensor carpi ulnaris, extensor digiti minimi, extensor pollicis longus and brevis, extensor indicis) are not added.
- Rearrange the upper limb nerves and tendons (`anatomy-part1.js`, `anatomy-part2.js`). The brachial plexus cords and the median, ulnar, radial, axillary, musculocutaneous and cutaneous nerves ran into the humeral head, the humerus, the radius and the ulna by 8 to 10 mm. The cords now end around the axillary artery (lateral, medial and posterior to it), the median nerve crosses in front of the brachial artery, and the ulnar nerve passes behind the medial epicondyle and in front of the ulna. The long head of biceps tendon arches over the humeral head, the biceps insertion tendon reaches the radial tuberosity beside the brachial vessels, and the triceps tendon ends on the olecranon. The flexor tendon starts leave the radius and ulna, the flexor carpi ulnaris tendon ends at the pisiform, and the radial artery lies on the front of the distal radius with the brachioradialis and abductor pollicis longus tendons clear of it. Crowding inside the carpal tunnel (median nerve, flexor tendons, ulnar artery) still overlaps by up to 4 mm.
- Rebuild the pharyngeal wall (`anatomy-head.js`). The old wall was a round tube from y 1.575 to 1.52, so the nasopharynx was 6.5 mm tall and the pharyngeal tonsil, tubal torus and auditory tube structures above it had no wall. The three regions are now one open-fronted funnel of the same radius (15.5 mm) that rises to the skull base at y 1.6035 with a domed roof and leaves the front open for the choanae, the oropharyngeal isthmus and the laryngeal inlet. Labels, colours and the spine fit of the laryngopharynx are unchanged.
- Reshape the nasal cavity (`anatomy-head.js`). The three conchae are lofted leaves that taper to both ends instead of straight slabs, the lateral wall follows the sagittal outline (floor, choana behind, sloping roof, rounded nostril end) instead of a box, and the meatuses and the sphenoethmoidal recess are thin lenses instead of boxes. Names, labels and positions are unchanged.
- Add a Cut the model with this plane option to the cross-section panel (`anatomy-part2.js`, `regions.js`, `index.html`). The slider then clips one half of the model in the main view and the camera flies to the side the cut looks out of. The cut in the main view stays open (no filled face); only the panel is filled. A transverse cut keeps the lower part, the other cuts keep the half behind or to the left. Region views keep their own midline plane (`window.__regionClip`) and both can apply together. The cut turns off when the panel is closed. Explode mode and the single magnified views are not handled.
- Fill the cross-section panel (`anatomy-part2.js`). The model is made of surface meshes, so a cut used to show only thin outlines with empty space inside. Each visible mesh is now intersected with the cut plane, the segments are chained into closed loops and the loops are filled flat, back to front: body outline (new Other tissue colour), muscle, bone, organs, nerves, vessels. The separate skin pieces (torso, arms) are stitched together at their open joints within 3 mm. Meshes whose cut does not close, such as a vessel cut along its length, keep their outline only. Clicking a filled area still selects through the existing outline test only.
- Rearrange the lower limb vessels (`anatomy-part1.js`, `anatomy-extras.js`). The femoral artery and vein now end at the adductor hiatus and continue as the popliteal vessels behind the femur and knee, where before they ran on through the femoral condyles and the tibia down to the ankle. Add the anterior tibial, posterior tibial, fibular and dorsalis pedis arteries and the anterior and posterior tibial veins, with names in all language packs. The femoral vein sits behind the artery in the pelvis instead of overlapping it by 7 mm.
- Rearrange the upper limb vessels (`anatomy-part1.js`). The subclavian vein runs in front of and below the artery instead of inside it, and the axillary vein follows as its anterior companion. The artery passes behind and below the clavicle and medial to the coracoid process instead of through them. The axillary, posterior circumflex humeral, deep brachial, superior ulnar collateral and both ulnar recurrent arteries clear the humeral head, surgical neck and humeral condyle. The lateral brachial vein crosses in front of the artery instead of through it. The median cubital and median antebrachial veins now end on their parent veins, and the common palmar digital arteries to the 3rd and 4th web spaces leave the superficial palmar arch.
- Show the resting state for the lungs, bladder and gallbladder (`anatomy-rescale.js`). The lungs grow from 1.7 to 2.3 L with a fuller profile, and ribs 6 to 10 deepen up to 16 mm backwards (`ribcage` in `anatomy-rescale.js`) with the lung envelope following, the bladder from 107 to 191 mL (first desire to void) with its neck fixed at the prostatic urethra, and the gallbladder from 9 to 18 mL (fasting). The reference values and grades are in `research/part1-organ-size/data/resting_state_references.csv`.
- Widen the diaphragm dome ellipse on the left (0.176 m) and behind (0.106 m) so the spleen sits under the dome instead of being flattened at its rim. The left and right kidneys also stop being flattened and both reach 136 mL.
- Rescale the spleen, pancreas, prostate, uterus and brain to reference sizes from the Part 1 research (`anatomy-rescale.js`). The spleen grows from 63 to 126 mL, the prostate from 9.5 to 25.5 mL, the uterus from 44.5 to 73 mL and the brain from about 740 to 1,060 mL, and the pancreas radius grows by 25%. Replace the "60 to 80% of textbook size" statement in the README, CONTRIBUTING, wiki and known limitations with per-organ wording.
- Add `research/part1-organ-size/`: a literature-based comparison of 17 model organs against reference size and mass (46 sources screened, report, CSV data, figures and the geometry extraction script). It finds that organ sizes vary from 14% to 122% of reference, not a uniform 60 to 80%.
- Turn the language switch into a dropdown at the top right: a button showing the current language opens the list, and Escape or a click outside closes it. Give the view buttons a "View" subtitle like the Body section, with no box around them. The pressed view button is highlighted.
- Swap two controls. The view buttons and the two checkboxes (zoom on click, white snapshot background) move into the left panel under the skin tone section. The language switch moves to the top right of the page.
- Show Latin names in the Body layers list and in search. Search now finds parts by Latin name (hepar, arteria carotis, costa V) and each result shows its Latin name. The Latin language pack already shows Latin beside names, so nothing is added twice.

- Add the Latin language pack (`lang/la/`, Issue #42). Each structure shows its Terminologia Anatomica style Latin name in italics beside the English one (Liver Hepar, Left kidney Ren sinister). `names.js` is generated by `scripts/build_la_pack.js` from the `lang/latin/data/` lists, so the pack and the Word origin add-on share one source. Enable the Latin entry in the language list of every pack and add `'la'` to `PACKS` in `lang/loader.js`. The interface stays English.
- Build Latin names from a direction list (`directions.txt`) and a structure list with gender (`structures.txt`), so a label such as Left kidney or Right superior lobe gets a name even when it is not listed. Sides use full Latin with gender agreement (Ren sinister, Costa V sinistra), and ribs and vertebrae use Roman numerals (Vertebra lumbalis V (L5)). Add `scripts/test_latin_names.js`.
- Name the first two cervical vertebrae Atlas and Axis (`Vertebra C1`, `Vertebra C2`) with their numbered Latin names in brackets.
- Add Latin names for the 1,357 structure labels, shown at the top of the sidebar card.
- Add the Latin and Greek word-origin add-on in `lang/latin/`. It loads after any language pack (`ADDONS` in `lang/loader.js`) and adds a Word origin card to the selection sidebar, for example hepatic = liver related, with 35 roots, 17 prefixes and 23 suffixes. Glosses are English, or Traditional Chinese when that pack is on.

## Milestone: panel layout and view fixes

- Move Anatomical directions under the intro text and the Language switch below Body and Skin tone, and place the model disclaimer at the bottom of the side panel.
- Hide lymphatic vessels, trunks and ducts in organ and airway views. They still show in the lymph, neck and tonsil views.
- Zoom closer to the single alveolar unit by framing only its visible meshes.
- Document that the nasal cavity, oral cavity and pharynx views are cut along the midline on purpose (`known-limitations.html`).

- Replace the GPL-3.0 eye meshes (feelpp/mesh.eye, `eye.glb`) with an eye built in code, remove the eye conversion scripts and the `cadquery-ocp` requirement, and make the whole repository MIT apart from the third-party data in `THIRD_PARTY_NOTICES.md`.
- Use the Blender Studio Realistic base meshes as the male and female skin. They have no skeleton, so capsule bones measured on each mesh feed the existing limb retarget and layered fit.
- Release language pack 1.0.3 and 1.0.2 (same files as 1.0.1) and 1.0.1 (`@isaac070405/anatomy-lang-zh-hant`) with the npm install steps in its README.
- Add the Traditional Chinese (繁體中文) language pack in `lang/zh-Hant/`, a folder that can be copied in or deleted. It puts names beside every structure, group, system and layer, with Chinese search and an on/off button.
- Translate the interface (buttons, headings, descriptions) into Traditional Chinese when the Chinese button is on (`lang/zh-Hant/ui.js`).
- Add a worksheet of interface strings that still need translation (`lang/zh-Hant/worksheet.txt`).
- Add project documents: ACCESSIBILITY, CHANGELOG, CITATION, CODE_OF_CONDUCT, CONTRIBUTING, SECURITY, SUPPORT and THIRD_PARTY_NOTICES.

## 2026-11-05

- Rebuild the oral cavity, tonsils and neck, and fit the oesophagus and lower pharynx onto the spine.

## 2026-11-04

- Rebuild the nasal cavity and larynx, split the pharynx into three regions, and add six groups of body-part views, a new alveolar unit, a tooth page and the lymphatic system.

## 2026-11-01 to 2026-11-02

- Add the TotalSegmentator conversion scripts, and the eye and MNI brain meshes.

## 2026-10-31

- Deploy the demo to GitHub Pages from `Anatomical 3D Model/`.

## 2026-10-28

- Add the 14-layer body atlas, explode and assemble modes, the accuracy disclaimer, the known-limitations page and the wiki pages.
- Rebuild the female reproductive and breast model.

## 2026-10-07 to 2026-10-10

- First commit, import of the project from Claude Design, and the split of the model script into `anatomy-part1.js` and `anatomy-part2.js`.
