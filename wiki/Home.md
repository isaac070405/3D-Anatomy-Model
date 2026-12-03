# Anatomical Planes 3D Model

Interactive three.js model of the human body. Systems can be toggled, parts searched and selected, layers peeled, regions dissected, and any plane cut as a live cross-section. Exports OBJ + MTL and GLB.

> [!NOTE]
> The model is approximate. See `known-limitations.html` for thin, approximate or missing areas. The Layers view opens at `layers.html`.

## Contents

- [Interface](Interface): pages, sidebar, preset views, cross-section panel
- [Body Layers](Body-Layers): 14 layers from skin to bone
- [Explode Mode](Explode-Mode): assemble and explode views, selection tab
- [Anatomy Review Additions](Anatomy-Review-Additions)
- [Modelling Notes](Modelling-Notes)

## Systems

988 parts across 13 systems, counted from the sidebar lists in `anatomy-part1.js` (the `SYS` array), `anatomy-extras.js` (the `more()` additions) and the female reproductive list in `anatomy-part2.js`. Group headings are not counted, and left and right copies count once. The male and female reproductive lists are both included, and a part that is also drawn but not listed in the sidebar is not counted.

| System | Parts |
|---|--:|
| [Skin](System-Skin) | 5 |
| [Subcutaneous fat](System-Subcutaneous-fat) | 1 |
| [Skeletal](System-Skeletal) | 103 |
| [Muscular](System-Muscular) | 174 |
| [Circulatory](System-Circulatory) | 172 |
| [Respiratory](System-Respiratory) | 76 |
| [Digestive](System-Digestive) | 163 |
| [Urinary](System-Urinary) | 29 |
| [Reproductive (male)](System-Reproductive-male) | 66 |
| [Reproductive (female) and breast](System-Reproductive-female-and-breast) | 35 |
| [Eye and ear](System-Eye-and-ear) | 25 |
| [Endocrine (thyroid, parathyroid, thymus)](System-Endocrine-thyroid-parathyroid-thymus) | 7 |
| [Nervous](System-Nervous) | 132 |
| **Total** | **988** |
