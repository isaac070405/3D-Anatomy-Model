# Part 2: Adult cardiovascular dimensions for the vessel graph

Literature research that supplies adult human measurements for `anatomy-cardiovasc-network/src/anatomy_cardiovasc_network/data/aorta_centerline.json`. The review reads PubMed abstracts only. It is not a PRISMA systematic review.

## Contents

| File | Description |
|---|---|
| [review.md](review.md) | Structured review: where evidence is strong, where method decides the number, where the literature is silent, and a 28-vessel comparison against the model. |
| [figures/review_figure1.webp](figures/review_figure1.webp) | Evidence landscape: sourced share per section, modality by population, radius by vessel class. |
| [figures/review_figure2.webp](figures/review_figure2.webp) | Published radii against the model's earlier placeholder values. |
| [../../anatomy-cardiovasc-network/research/research_findings.csv](../../anatomy-cardiovasc-network/research/research_findings.csv) | 146 rows with value, unit, radius, method, n, population, DOI, PMID and flags. |
| [../../anatomy-cardiovasc-network/research/research_findings.md](../../anatomy-cardiovasc-network/research/research_findings.md) | Section summaries A to D, recommended value per vessel, items with no source, references. |
| [../../anatomy-cardiovasc-network/research/research_findings_support/](../../anatomy-cardiovasc-network/research/research_findings_support/) | Reference list, DOI verification, target register and summary figure. |
| [../../anatomy-cardiovasc-network/research/RESEARCH_BRIEF.md](../../anatomy-cardiovasc-network/research/RESEARCH_BRIEF.md) | The brief the search followed. |

## Main findings

1. 102 of 146 register rows carry an adult measurement. 44 record that none was found.
2. The thoracic aorta is fixed at seven levels by one healthy CT series (n = 70). The abdominal aorta comes from 400 healthy adults on ultrasound.
3. Of 28 vessels with both a published radius and a model value, 20 agree within 25%. The sinus of Valsalva estimate of 15.0 mm against 14.9 mm measured is the closest.
4. Coronary lengths in the literature are visualised CT segments, so they are lower bounds. No adult iliac vessel length was found.
5. Every valve annulus value retrieved came from a surgical or transcatheter cohort, so none is offered as normal.
6. The right and left pulmonary artery diameters print "cm" in the source abstract. The same abstract prints chest diameters of 172 and 247 "cm", so mm is assumed.

## Figures of the vessel graph

These figures are generated from the vessel graph (`aorta_centerline.json`, 484 nodes, 499 edges) by `anatomy-cardiovasc figures`.

### Figure 1. Vessel graph topology

![Network diagram of arteries, veins and the hepatic portal vein](../../anatomy-cardiovasc-network/figures/fig1_graph_layout.png)

*Line width represents vessel radius, and paler lines mark estimated radii. Positions come from a Kamada-Kawai layout, so distances and directions are not anatomical.*

### Figure 2. Modelled blood flow

**2A. Arterial tree**

![Sankey diagram of modelled flow through the arterial tree](../../anatomy-cardiovasc-network/figures/fig2_flow_sankey_arterial.png)

**2B. Venous tree**

![Sankey diagram of modelled flow through the venous tree](../../anatomy-cardiovasc-network/figures/fig2_flow_sankey_venous.png)

*Link width represents modelled flow, green marks sourced radii and red marks estimated radii. Flow is an assumed Murray's law split of 5 L/min and was not measured. The split sends about 65% of cardiac output to the legs and under 10% to the kidneys, so it is not physiologically valid without organ demand data.*

### Figure 3. Vessel hierarchy

**3A. Systemic arteries from the aortic valve**

![Sunburst chart of the systemic arterial hierarchy](../../anatomy-cardiovasc-network/figures/fig3_hierarchy_arterial.png)

**3B. Systemic veins from the right atrium**

![Sunburst chart of the systemic venous hierarchy](../../anatomy-cardiovasc-network/figures/fig3_hierarchy_venous.png)

*Segment size represents path length and colour represents radius in mm.*

### Figure 4. Evidence map of vessel radii

![Coronal and sagittal views of the vessel graph coloured by radius evidence, with the sourced share for each vessel group](../../anatomy-cardiovasc-network/figures/fig4_evidence_map.png)

*Green marks radii sourced from literature and red marks estimates. Vessels are classified by name, so tapered ends may still be estimates.*

### Figure 7. Radius taper along vessel routes

![Radius against path length for six arterial, venous, pulmonary and portal routes](../../anatomy-cardiovasc-network/figures/fig7_radius_profiles.png)

*Steps between segments mark changes of measurement method between sources, so they are not anatomical narrowings or widenings.*

## Where the values were applied

- Radii from Sections A, C and D are in `anatomy-cardiovasc-network/src/anatomy_cardiovasc_network/build_centerline.py`, which regenerates the JSON.
- The pulmonary trunk, both pulmonary arteries and four pulmonary veins are edges `PUL01` to `PUL07`.
- Chamber volume indices, wall thicknesses and left atrial volume sit in the `reference` field of four chamber nodes.
- Coronary and abdominal aorta lengths are documented in `anatomy-cardiovasc-network/README.md` and not applied to geometry.

## Limits

- Values come from abstracts. Full-text protocols are often unread.
- Scite and SciSpace were not connected, so DOIs were checked against Crossref and retractions against Europe PMC.
- Several applied values come from patient series, flagged in the CSV `flag` column.
- Absence of a value shows that it is hard to find, not that it does not exist.
