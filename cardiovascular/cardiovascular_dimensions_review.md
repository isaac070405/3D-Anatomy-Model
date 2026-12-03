# Adult reference dimensions of the human cardiovascular system

*A structured review of the measurement literature, written to support anatomical 3D modelling*

Reference calibres for the human cardiovascular system are not evenly known. A single helical computed
tomography (CT) series of 70 adults without cardiovascular disease fixes the thoracic aorta at seven named
levels in one internally consistent set — 2.98 ± 0.46 cm at the aortic valve sinus falling to 2.43 ± 0.35 cm
at the diaphragm ([Hager et al. 2002](https://doi.org/10.1067/mtc.2002.122310)) — while the diameter of the
facial vein, the lingual vein or a normal tricuspid annulus cannot be stated from the published literature at
all. That asymmetry, rather than any single number, is the main finding of this review: of 146 table rows
covering a 129-item register that spans the aorta to the minor cardiac veins, 102 (70%) carry an adult human
measurement and 44 record that none could be found, with the shortfall distributed evenly across arteries,
veins, lengths and cardiac structures (Figure 1a). The practical consequence for a geometric model is that the
large vessels can be built on measured values, the small superficial veins must remain declared estimates,
and the two cannot be presented to a reader as equally well founded.

A second structural finding concerns *what kind* of measurement is available. Of 102 measurement rows
assembled here, cadaver and cast series contribute 27 and every one of them describes a healthy or
unselected population, whereas CT and CT angiography contribute 48 rows split between healthy cohorts
(24), explicit patient series (16) and series whose population is not characterised in the abstract (8)
(Figure 1b). A modeller who treats "CT" as a single evidence class will therefore mix normative and
diseased geometry; a modeller who prefers cadaver work for its clean population inherits fixation shrinkage
and post-mortem collapse instead. Neither modality is the safe default, and the choice has to be made per
vessel.

![Figure 1](research_findings_support/review_figure1.webp)

**Figure 1.** Evidence landscape across 146 register items. (a) Items with at least one retrieved adult
measurement against items with none, by section of the audit: A, estimated radii; B, segment lengths;
C, structures not yet modelled; D, pulmonary circuit and cardiac chambers. Percentages give the unsourced
share. (b) Measurement rows by imaging modality and population type. (c) Retrieved radii by anatomical
class, one point per measurement, red tick at the class median; n = 64 rows carrying a derived radius.

## Where the evidence is strong

### The aorta is the best-characterised vessel in the body

Aortic reference data are abundant, internally consistent and stratified by level, sex and age, which is
unsurprising given that aneurysm thresholds depend on them. Beyond the seven-level CT series above, an
ultrasound study of 400 healthy adults supplies the abdominal segment at three levels, falling from
1.58 ± 0.24 cm in the upper abdomen through 1.40 ± 0.20 cm at the renal arteries to 1.29 ± 0.23 cm at the
bifurcation ([Ezenwugo et al. 2020](https://doi.org/10.4103/njcp.njcp_33_19)). The gradient matters as much
as the absolute values: the aorta tapers by roughly 18% between the diaphragm and the bifurcation, so a
model built with a constant abdominal radius is wrong in a way that no single published diameter will
reveal.

The aortic root is covered by an older but still-cited body of echocardiographic nomograms
([Roman et al. 1989](https://doi.org/10.1016/0002-9149%2889%2990430-x)) and by non-contrast CT normal
limits indexed to age, sex and body surface area
([Wolak et al. 2008](https://doi.org/10.1016/j.jcmg.2007.11.005)), both of which report root dimensions
scaled to body size rather than as a single number. This is the one region where consensus documents can be
used directly rather than primary series, since the European and American imaging societies both publish
measurement conventions and normal ranges for the thoracic aorta
([Authors/Task Force members et al. 2014](https://doi.org/10.1093/eurheartj/ehu281);
[Goldstein et al. 2015](https://doi.org/10.1016/j.echo.2014.11.015)). For modelling purposes the sinus of
Valsalva is well enough constrained that a 14.9 mm radius can be asserted rather than estimated.

### Cardiac chambers rest on pooled normative data

Chamber geometry is the strongest evidence in this review, because it is the one area where the field has
done the synthesis itself. A Bayesian hierarchical meta-analysis of cardiovascular magnetic resonance
studies — 254 studies reviewed, 52 pooled, representing 12,812 healthy adults — reports sex-specific
normative ranges for left ventricular end-diastolic volume index of 60 to 109 mL/m² in men and 56 to
96 mL/m² in women, and for the right ventricle 64 to 115 and 57 to 99 mL/m²
([Zhan et al. 2024](https://doi.org/10.1161/CIRCIMAGING.123.016090)). Critically, the same analysis reports
separate ranges depending on whether papillary muscles and trabeculations are counted in the ventricular
volume or in the mass — a methodological fork that shifts the upper limit of left ventricular end-diastolic
volume index from 109 to 97 mL/m² in men. A model that quotes a chamber volume without declaring which
tracing convention it follows is quoting a number with a 12% ambiguity built in.

Linear chamber dimensions come from population echocardiography rather than meta-analysis. A community
cohort of 486 healthy, normotensive, non-diabetic, non-obese adults gives end-diastolic interventricular
septal thickness of 10 mm (interquartile range 9 to 12) in men and 9 mm (7 to 10) in women, with left
ventricular internal diameters of 45 mm (43 to 49) and 43 mm (41 to 46) respectively
([Vandroux et al. 2023](https://doi.org/10.1007/s10554-023-02892-0)). The authors note explicitly that these
West African values differ from Caucasian-derived references, with greater left ventricular mass and wall
thickness — a reminder that "normal" in this literature is population-specific and that a general anatomical
model inherits whichever population its sources sampled. Absolute left atrial volume is smaller and less
variable than chamber volumes generally, at 37 ± 8 mL
([Yamaguchi et al. 2006](https://doi.org/10.1253/circj.70.285)).

### The pulmonary circuit is adequately but unevenly covered

The pulmonary trunk is well constrained at 25.9 mm in healthy participants, with sex-specific means of
26.5 mm in men and 25.8 mm in women ([Lee et al. 2015](https://doi.org/10.1371/journal.pone.0126646)). This
is a case where the clinically familiar number is the wrong one to use: the widely quoted 29 mm figure is a
receiver-operating-characteristic cut-off separating pulmonary hypertension from normal, not a central
estimate, and building a model on it would inflate the trunk by more than 10%.

The four pulmonary vein ostia are covered by a normative multidetector CT analysis reporting mean ostial
diameters of 17.6 mm (right superior), 16.6 mm (left superior), 17.1 mm (right inferior) and 14.8 mm (left
inferior), together with distances from ostium to first bifurcation ranging from 7.0 mm on the right inferior
vein to 17.6 mm on the left superior ([Cronin et al. 2007](https://doi.org/10.1016/j.acra.2006.11.004)).
Those bifurcation distances are the more useful quantity for a graph model, because they define how far a
vein can be drawn as a single segment before it must branch. The right and left pulmonary arteries, by
contrast, are represented only by a single comparison study whose normal-group values of 20.3 and 19.7 are
printed with the unit "cm" ([Chung et al. 2018](https://doi.org/10.1016/j.ejrad.2018.01.014)); the magnitudes
are plainly millimetres, and the row is retained with the discrepancy flagged rather than silently corrected.

## Where method determines the number

### Lumen, outer wall and fixation are not interchangeable

The most consistent source of apparent disagreement in this literature is not biological variation but
measurement definition. Cadaver studies of small arteries typically report an *external* diameter: the third
posterior intercostal artery measures 0.78 ± 0.33 mm at the midaxillary line in 198 specimens
(Li et al. 2003, PMID 14619589), the suprascapular artery 2.2 mm externally in 18 specimens
(Aktekin et al. 2003, PMID 12973471), and the superficial temporal artery 1.7 to 2.4 mm externally in fresh
cadavers (de la Peña-Salcedo & López-Monjardin 2000, PMID 10980520). Contrast imaging reports a lumen. For a
vessel whose wall is a substantial fraction of its radius — which is to say every vessel below about 3 mm —
the two differ enough to matter, and a model that needs lumen radii should treat cadaver external diameters
as upper bounds.

The same vessel measured by different modalities illustrates the spread directly. A fixed-cadaver study
reports the deep palmar branch of the radial artery at 4.02 ± 0.48 mm
([Dawani et al. 2022](https://doi.org/10.7759/cureus.20873)), yet ultrasound in 195 healthy adults puts the
radial artery trunk itself at only 2.2 ± 0.4 mm ([Lee et al. 2015](https://doi.org/10.1007/s10877-015-9704-9)).
A terminal branch cannot exceed its parent, so one of these is measuring something other than what its label
suggests; the row is flagged rather than averaged away. This is the generalisable lesson — when two sources
conflict by more than the stated variance, the resolution is almost always in the measurement protocol, and
pooling them produces a number that describes neither.

### Venous calibre is a posture and manoeuvre measurement

Veins are compliant, so a venous diameter without a stated posture and manoeuvre is close to meaningless.
The point is made cleanly by hepatic venous ultrasound, where the right hepatic vein measures 8.64 ± 1.85 mm
at rest and 6.55 ± 1.84 mm during a Valsalva manoeuvre in the same volunteers — a 24% reduction from
respiratory physiology alone ([Ipek-Ugay et al. 2017](https://doi.org/10.7863/ultra.16.07046)). Any venous
value in a geometric model is therefore implicitly a value for one physiological state, and the choice
should be declared.

Within that constraint the large systemic veins are reasonably covered. The subclavian vein measures
9.47 ± 1.78 mm on supraclavicular ultrasound
([Berk et al. 2026](https://doi.org/10.1186/s12871-026-03857-1)), nearly twice the 5.0 mm radius commonly
assumed. The azygos system is characterised at all three levels in a 300-subject CT series — azygos 6.37 mm,
hemiazygos 3.95 mm, accessory hemiazygos 3.12 mm — which also establishes that the azygos vein joins the
superior vena cava most commonly at the fifth thoracic vertebra
([Aktaş 2025](https://doi.org/10.14744/cpr.2025.63396)). The left brachiocephalic vein is elliptical rather
than circular, reported as 13 (± 5.0) × 13 (± 4.8) mm at its mid segment
([Salik et al. 2007](https://doi.org/10.1016/j.jvir.2006.12.721)), a shape a cylindrical model cannot
represent without choosing an equivalent radius.

The dural sinuses behave the same way and are larger than commonly assumed. Magnetic resonance venography
gives the superior sagittal sinus a diameter of 6.4 ± 1 mm
([Paudel et al. 2024](https://doi.org/10.31729/jnma.8795)), independently corroborated at 6.5 ± 1.7 mm, with
the sigmoid sinus at 7.7 ± 1.4 mm and the transverse sinus at 6.2 ± 1.4 mm
([Opie & O'Brien 2021](https://doi.org/10.1111/aor.14007)). The inferior petrosal sinus is an order of
magnitude smaller at 1.4 ± 0.51 mm on the right and 1.57 ± 0.56 mm on the left
([Matur et al. 2025](https://doi.org/10.3174/ajnr.A9152)). Since sinuses are triangular in cross-section, all
of these are equivalent diameters rather than true radii.

## Where the literature is silent

### Segment length is measured as an imaging artefact, not an anatomical quantity

Vessel *length* is systematically worse served than vessel diameter, and the reason is methodological rather
than one of neglect. The coronary length literature reports the extent of vessel *visualised* by a given
imaging protocol, not the anatomical length of the artery: electron-beam CT in 11 healthy subjects visualised
65 ± 26 mm of the left anterior descending and 58 ± 24 mm of the right coronary artery
([Chernoff et al. 1997](https://doi.org/10.2214/ajr.169.1.9207507)), while retrospectively gated multislice
spiral CT visualised 112 ± 34 mm and 116 ± 33 mm of the same two vessels
([Achenbach et al. 2000](https://doi.org/10.1161/01.cir.102.23.2823)). The near-doubling between the two is a
statement about scanner generation, not about anatomy. Both are lower bounds on true vessel length, and any
model-versus-literature length ratio computed against them overstates the discrepancy by an unknown margin.

Where a genuine anatomical length exists it is often old. The abdominal aorta measures 177.1 mm on
angiography in living subjects, rising with age from 172.1 mm below 40 years to 203.7 mm at 71 to 75 years
([Shendrik 1975](https://pubmed.ncbi.nlm.nih.gov/1217982/), PMID 1217982) — a usable figure, but one from a 1975 Russian-language report with no registered
digital object identifier. For the common and external iliac arteries and veins, targeted searching returned
no adult length at all; the available iliac literature reports device-selection criteria, such as a common
iliac length below 50 mm as an exclusion for branched endografts, rather than normal anatomy. This is a real
gap rather than a search failure, and it is the single most consequential one for any model that registers
vessel paths to a body mesh.

### Small superficial veins are largely unmeasured

The veins of the face, orbit and neck are the clearest absence. Targeted searching across microsurgical,
ultrasound and orbital Doppler literature returned no usable adult diameter for the lingual, superficial
temporal, retromandibular or maxillary veins, nor for the supraorbital, supratrochlear, angular or inferior
ophthalmic veins. These vessels are routinely *named* in surgical anatomy and routinely *not* measured,
because surgical reports describe them qualitatively as suitable or unsuitable recipients. The same holds
for the small cardiac vein, the anterior cardiac veins, the inferior mesenteric vein and the thyroid veins.
Where a number exists it often comes from an incidental observation rather than a morphometric study — the
occipital vein at 1.85 ± 0.85 mm in six dissections, present in only 20% of them
([Vos et al. 2025](https://doi.org/10.1002/lary.31994)), or venovertebral veins at 2.24 ± 0.74 mm measured
during anterior spinal exposure ([Maeng et al. 2007](https://doi.org/10.1097/BSD.0b013e31803755bf)).

The coronary venous tributaries are the informative exception, and the reason is instrumentation. Because
left ventricular pacing leads must be passed into them, a single study of 200 formaldehyde-fixed hearts
reports ostial diameter, cannulation distance from the coronary sinus and take-off angle for four
tributaries: the middle cardiac vein (1.8 ± 0.5 mm, 5.3 ± 3.2 mm, 82.0 ± 12.8°), the inferolateral vein of
the left ventricle (1.3 ± 0.5 mm, 21.1 ± 9.8 mm, 98.1 ± 13.5°), the left marginal vein (0.9 ± 0.5 mm,
46.0 ± 12.0 mm, 92.0 ± 13.4°, present in 39.5%) and the oblique vein of the left atrium (1.3 ± 0.8 mm,
27.2 ± 9.4 mm, 136.8 ± 16.6°, present in 71.0%)
([Mazur et al. 2019](https://doi.org/10.1111/pace.13618)). That is everything a graph model needs — calibre,
junction position and branch angle — for vessels that are otherwise undescribed. The pattern generalises:
small vessels become measured when a device has to enter them.

### No healthy-adult valve annulus diameter

Every tricuspid, mitral, pulmonary and aortic annulus measurement retrieved came from a surgical or
transcatheter cohort — aortic annulus diameters of 23 to 33 mm in valve-replacement candidates, or
transcatheter eligibility windows of 18 to 29 mm. Annular dimensions in these populations are the reason for
the intervention. Reporting them as normal anatomy would be a category error, so no annulus value is offered
here. The gap is narrow and well defined: three-dimensional echocardiographic annular geometry in healthy
volunteers exists as a literature, but did not surface within the search strategy used, and retrieving it
would require a dedicated search rather than an extension of this one.

## Application to a geometric vessel model

Setting the retrieved values against the placeholder radii of a 327-edge cardiovascular graph gives a
concrete test of how much of a procedurally built model survives contact with the measurement literature.
For the 28 vessels where both a published radius and a model value exist, 20 agree within 25% (Figure 2) —
including the sinus of Valsalva, where a 15.0 mm working estimate proves almost exactly right at 14.9 mm,
and the left main coronary and left anterior descending arteries, which match to two decimal places.

The eight disagreements are informative about where procedural estimation fails. The model is too thin at
the thoracoacromial artery (ratio 0.57), the facial artery (0.72) and the sigmoid sinus (0.78), all vessels
whose true calibre is larger than intuition suggests. It is too thick at the inferior petrosal sinus (2.14),
the suprascapular artery (1.55), the radial artery (1.41), the abdominal aorta at the renal arteries (1.39)
and the middle cardiac vein (1.33). The failure mode is systematic rather than random: small vessels drawn
for visibility are too thick, and vessels adjacent to much larger ones are drawn too thin by comparison.

![Figure 2](research_findings_support/review_figure2.webp)

**Figure 2.** Published radii against the values currently used in a 327-edge vessel graph. (a) Paired
comparison on a logarithmic radius axis; filled markers are the published measurement recommended by this
review, open markers the model's current value. (b) Ratio of model to published radius, with a reference
line at unity; vessels outside a 0.8 to 1.25 tolerance band are highlighted and named. Vessels are ordered by
ratio in both panels.

## What remains open

Three gaps are worth stating as research questions rather than as missing table entries. First, normal valve
annulus geometry in healthy adults, which is almost certainly available in the three-dimensional
echocardiographic literature but was not reached here. Second, anatomical — as opposed to visualised —
lengths for the iliac arteries and veins and for the coronary arteries, which would require centreline
measurement on CT angiography rather than the segment-extent reporting that currently dominates. Third,
morphometry of the superficial veins of the face and orbit, which appears genuinely absent rather than
merely unretrieved, and which no amount of further abstract searching is likely to fix.

A fourth, more tractable gap is procedural: several near-miss papers identified here report their numbers
only in tables, so the next increment of coverage is more likely to come from reading PubMed Central full
text for the specific vessels still unsourced than from further keyword searching.

## Methods

Searching was performed in PubMed across 211 distinct queries covering the aorta and its branches, limb and
head-and-neck arteries, systemic and regional veins, dural sinuses, cardiac veins, segment lengths, the
pulmonary circuit, cardiac chambers and valve annuli, yielding 1,528 unique abstracts. Candidate values were
extracted under a constraint that every number be accompanied by a verbatim quotation, which was then
checked programmatically as an exact substring of the source abstract; rows failing that check were
discarded. Sections covering lengths, unmodelled veins and the pulmonary circuit were additionally screened
by deterministic sentence search and read directly. Citation neighbourhoods of the three most central papers
were expanded one step in each direction through OpenAlex to capture seminal and superseding work that
keyword searching missed.

Inclusion required adult human subjects; paediatric, fetal, animal and inseparably mixed series were
excluded. Patient series were admitted only where no healthy or reference cohort existed and are labelled as
such. Values are reported as printed, with derived radii given as half the printed diameter and
cross-sectional areas converted to equivalent-circle radii where stated. Identifiers were resolved against
Crossref and screened for retraction notices through Crossref update records and Europe PMC publication
types. Four sources carry no registered digital object identifier and are cited by PubMed identifier, since
PubMed confirms their existence where Crossref cannot.

Two limitations bear on how the synthesis should be read. Most values are drawn from abstracts rather than
full text, so measurement protocols are often incompletely characterised — the population of eight CT rows
could not be determined at all. And the corpus is a convenience sample of what the search strategy reached,
not a systematic review in the PRISMA sense; absence of a measurement here is evidence that it is hard to
find, not proof that it does not exist.
