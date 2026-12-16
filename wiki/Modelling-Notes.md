# Modelling Notes

- Organ sizes vary by organ. Most solid organs are within about 70 to 120% of reference volumes (see research/part1-organ-size). The lungs, bladder and gallbladder are drawn at rest: lungs at end-expiration, bladder at first desire to void and gallbladder fasting. The lungs reach about 70% of the resting volume because the rib cage limits them.
- Vessels that join major trunks (renal, testicular, gut arteries) belong to Circulatory so connections stay intact when systems are hidden.
- Translucent walls (kidney cortex, stomach, bladder, prostate, scrotum) expose internal structure; subsurface effects are approximated with sheen and clearcoat.
- Fine surface textures (gastric pits, filiform papillae, skin micro-rugae) are omitted because textures don't survive OBJ export.
- A small disclaimer under the page lede links to `known-limitations.html`, which lists the areas that are approximate, thin or missing.
- Reproductive system has male and female variants, switched with the Sex control; penis shown flaccid.
- The male and female skin are the Blender Studio Realistic base meshes (`assets/Male_Realistic_BaseMesh.glb`, `Female_Realistic_BaseMesh.glb`, CC0). They have no skeleton, so capsule bones measured on each mesh feed the limb retarget and layered fit.
- The menstrual cycle slider (day 1 to 28) is on the Close-ups page and changes endometrial thickness, the dominant follicle on the right ovary, the released oocyte on day 14 and the corpus luteum in the luteal phase.

- The `anatomy-cardiovasc-network/` folder holds a graph-based arterial network (nodes, edges and 4D centerlines with radii in mm) with a Blender exporter and a three.js loader. Radii cite PubMed sources where one was found and are estimates elsewhere (see `cardiovascular/README.md`). The viewer does not load it yet.

---
[← Anatomy review additions](Anatomy-Review-Additions.md) · [Home](Home.md)

## Eye geometry

The eyeball (sclera, choroid, retina, vitreous body, cornea, iris, pupil, lens, suspensory ligament) is built in code from spheres, open spherical shells and rings in `anatomy-part2.js`, scaled to the sclera radius of the model, with the left eye mirrored for the right. It uses no external mesh. The retinal vessels and ciliary body are not shown.

## Brain from the MNI template

The cerebral cortex, cerebral white matter and cerebellum come from the skull-stripped T1 MNI template (`tpl-mni_T1w`). `scripts/mni_brain_to_glb.py` thresholds grey and white matter with multi-Otsu, cuts the cerebellum and brainstem with landmark planes and an ellipsoid fitted by eye to this template, and writes `assets/mni_brain.glb`, fitted to the model's head size. The cerebellum edges and the cut below the temporal lobes are approximate, because the template has no atlas labels. Lobes, gyri and sulcus lines are gone, since they cannot be cut from an unlabelled volume. The brainstem, deep nuclei and ventricles are still the procedural parts. If the GLB is missing, the procedural cortex is used.

The brain axial series now shows the template's own 1 mm T1 slices (`assets/mni_brain_t1.bin`, 3.5 MB, with `mni_brain_t1.json` for the voxel to metre mapping), lined up with the 3D brain. It has no structure labels or lobe colours, and the Atlas button is hidden, because the template carries no labels. If the volume or the brain GLB is missing, the old procedural series is used.
