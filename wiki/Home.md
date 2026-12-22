# Anatomical Planes 3D Model

Interactive three.js model of the human body. Systems can be toggled, parts searched and selected, layers peeled, regions dissected, and any plane cut as a live cross-section. Exports OBJ + MTL and GLB.

> [!NOTE]
> The model is approximate. See `known-limitations.html` for thin, approximate or missing areas. The Layers view opens at `layers.html`.

## Contents

- [Interface](Interface.md): pages, sidebar, preset views, cross-section panel
- [Body Layers](Body-Layers.md): 14 layers from skin to bone
- [Explode Mode](Explode-Mode.md): assemble and explode views, selection tab
- [Anatomy Review Additions](Anatomy-Review-Additions.md)
- [Modelling Notes](Modelling-Notes.md)
- [Vessel Coverage](Vessel-Coverage.md): present, partial and missing blood vessels

## Systems

1048 parts across 14 systems, counted from the sidebar lists in `anatomy-part1.js` (the `SYS` array), `anatomy-extras.js` (the `more()` additions), the female reproductive list in `anatomy-part2.js` and the lymphatic list in `anatomy-lymph.js`. Group headings are not counted, and left and right copies count once. The male and female reproductive lists are both included, and a part that is also drawn but not listed in the sidebar is not counted.

| System | Parts |
|---|--:|
| [Skin](System-Skin.md) | 5 |
| [Subcutaneous fat](System-Subcutaneous-fat.md) | 1 |
| [Skeletal](System-Skeletal.md) | 103 |
| [Muscular](System-Muscular.md) | 189 |
| [Circulatory](System-Circulatory.md) | 172 |
| [Respiratory](System-Respiratory.md) | 76 |
| [Digestive](System-Digestive.md) | 164 |
| [Urinary](System-Urinary.md) | 29 |
| [Reproductive (male)](System-Reproductive-male.md) | 66 |
| [Reproductive (female) and breast](System-Reproductive-female-and-breast.md) | 35 |
| [Eye and ear](System-Eye-and-ear.md) | 25 |
| [Endocrine (thyroid, parathyroid, thymus)](System-Endocrine-thyroid-parathyroid-thymus.md) | 7 |
| [Nervous](System-Nervous.md) | 132 |
| Lymphatic | 44 |
| **Total** | **1048** |
