# Research

Literature research that backs the physiological and size data in the model. Each part has its own folder with a report, data files, figures and scripts.

| Part | Topic | Report |
|---|---|---|
| 1 | Reference organ size and mass against the model's organs | [part1-organ-size/README.md](part1-organ-size/README.md) |
| 2 | Adult cardiovascular dimensions for the vessel graph | [part2-cardiovascular-dimensions/README.md](part2-cardiovascular-dimensions/README.md) |
| 3 | Tendons: audit and literature targets | [part3-tendons/README.md](part3-tendons/README.md) |
| 4 | Limb muscles: audit and literature targets | [part4-limb-muscles/README.md](part4-limb-muscles/README.md) |

Notes:

- Data files are CSV and carry a source ID, DOI or PMID, licence status and evidence grade (A to D) on every value.
- `part1-organ-size/scripts/extract_model_geometry.mjs` imports `./js/anatomy-part1.js` and `./js/anatomy-part2-geom.js`. Those paths come from the research workspace. In this repo the files sit in `Anatomical 3D Model/`, so copy the script there and edit the two import paths before running it.
- Reference values from paywalled papers are numbers only, taken from PubMed abstracts.
- Part 2 keeps its data files in `anatomy-cardiovasc-network/research/`, and the builder in `anatomy-cardiovasc-network/src/` that uses them.
