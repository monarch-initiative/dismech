# Predicting the biomarkers of inborn errors of metabolism: coverage and results

*Counts from the knowledge base on 2026-12-27. Regenerate with `just fba-coverage`,
`just fba-survey` and `just fba-run`. The method is described in
[Flux-balance models](../flux-balance-models.md).*

Genome-scale metabolic models reproduce about one recorded biomarker in five well enough
to mean something. On Recon3D, **65 of 332** biomarkers (20%) moved the recorded way when
the causal gene was removed, and did so more than when almost any random gene was removed.
On Human-GEM it was **78 of 421** (19%). Another 9% on each moved the right way but no more
than a random gene would manage. **51** biomarkers were strong on both models.

Most disagreements say nothing against dismech. **264** were traced to a defect in one of
the models. Reading the results against the entries and their cited papers gave **17
curation leads**, and no recorded direction turned out to be wrong.

## Results of the full survey

Every entry whose biomarker is tied to its causal gene was scored: 162 on Recon3D's
metabolites, of which 5 were left out because their gene is overactive, not lost.
Human-GEM covers 146 of the remaining 157 and 46 more.

| | Recon3D | Human-GEM |
|---|---:|---:|
| Entries scored | 157 | 192 |
| Biomarkers tested | 332 | 421 |
| **Strong match** | **65 (20%)** | **78 (19%)** |
| Weak match | 29 (9%) | 38 (9%) |
| No change predicted | 134 (40%) | 136 (32%) |
| Opposite direction | 20 (6%) | 40 (10%) |
| Not testable: losing the gene stops nothing | 84 (25%) | 129 (31%) |
| *Matches expected from an unrelated gene* | *54* | *75* |
| *Strong matches expected by chance, at most* | *17* | *21* |

These are the secretion procedure's results, the better of the two in the pilot. The
interval procedure agreed on 27 biomarkers (8%) on Recon3D and 37 (9%) on Human-GEM; all
were strong and none weak. It misses more, but a random gene hardly ever
matches what it finds.

**Why weak matches should not be counted.** Counting every match gives 94 of 332 on
Recon3D, but a random unrelated gene would be expected to match 54 of the same tests.
Losing any busy reaction frees material, which raises the ceiling on many metabolites at
once: 25% of background readings on Recon3D and 30% on Human-GEM were "raised", against about 1%
"lowered".

**How firm the strong matches are.** The background is five draws of 20 random genes. 49
of the 65 strong matches on Recon3D beat every gene in every draw, and 31 of the 78 on
Human-GEM. On the entries both models score, Human-GEM does slightly better: 76 of 343
strong against 63 of 316. This measure depends heavily on which genes are drawn: when the
survey was repeated with a few different background genes, it rose to 59 of 93 on Human-GEM
although only 15 strong matches were added. The strong grade itself moved much less.

The 51 strong on both models fall in 31 entries. They include all three phenylketonuria
biomarkers, four in OTC deficiency, five in CPS1 deficiency, three each in tyrosinemia
type I and hydroxykynureninuria, and homogentisate in alkaptonuria. 36 of them already end
a pathograph edge, 49 edges in all; the proposal for marking such edges is in
[Flux-balance models](../flux-balance-models.md#proposal-recording-an-edge-the-model-reproduces).
The two models share much of their history, so agreement between them is not independent
confirmation.

## Where the models are wrong

`exports/fba_survey/model_gaps.tsv` lists 264 gaps with the gene, the metabolite, the likely
missing piece and what showed it: 109 on Recon3D from 44 distinct defects, and 155 on
Human-GEM from 66.

| Cause | Recon3D | Human-GEM | Example |
|---|---:|---:|---|
| Another enzyme stands in, by the gene rule | 67 | 78 | `AHCY` can be replaced by a paralogue, so its loss stops nothing |
| Glucose is made from fat | 31 | 35 | low blood glucose cannot appear |
| Nutrient missing or limiting | 7 | 9 | octanoylcarnitine is capped by the lysine that carnitine is made from |
| Reaction blocked: no way out for a product, or no source | 0 | 25 | nothing uses the iron-sulfur clusters that `ISCA1` and `ISCA2` make |
| Biomarker cannot be made | 2 | 5 | Recon3D has no source of D-serine |
| Biomarker cannot leave the cell | 2 | 3 | Human-GEM has no export for D-lactate |

In 51 of the 264, supplying the missing piece produced the recorded direction, and
`fix_confirmed` says so. In the rest the defect is real but repairing it alone would not
be enough. A gene rule that lets a paralogue stand in is a statement about the whole body;
in the tissue that is ill the paralogue may be absent.

Another 279 disagreements are neither kind, and are in `other_disagreements.tsv`. In 178 the
lost reactions do not handle the biomarker at all: it changes through some later effect of
the disease. In 51 the biomarker is a mineral or gas. In 50 the network has other routes, or the
healthy state can be met while the relevant reaction is idle.

## Curation leads

17 leads were read against the whole entry and a paper dismech already caches. Most of the
findings are already in the entry, in prose, in a mechanism node or in a diagnosis row. What
is missing is the structured form that a tool can read. Check what an entry already says
before adding a row.

| What is wrong | Leads |
|---|---:|
| Recorded elsewhere in the entry, but with no `biochemical` row | 6 |
| The row holds for some causal genes, and only its prose says so: no `subtype` | 5 |
| Not recorded as a finding | 4 |
| The row has no `presence`, so its direction cannot be read | 1 |
| The row's term names something other than what it measures | 1 |

The first ten, with rows that a tool reads wrongly first:

| Entry (`kb/disorders/`) | What the entry has, and what is missing | Evidence |
|---|---|---|
| `Congenital_Adrenal_Hyperplasia.yaml` | The 17-hydroxyprogesterone row is named "elevated", and a `diagnosis` row flags high values, but the row has no `presence` | PMID:41250536: "markedly elevated 17-hydroxyprogesterone (92%, 58/63)" |
| `Peroxisomal_Acyl-CoA_Oxidase_Deficiency.yaml` | A separate row has raised very-long-chain fatty acids; the row for low C26:0 *oxidation* is described correctly but bound to C26:0 itself, so it reads as a low level of a fatty acid that accumulates | PMID:16773508: "elevated concentrations of VLCFAs, deficient oxidation of C26:0" |
| `Urea_Cycle_Disorder.yaml` | The citrulline row's prose limits it to proximal defects; with no `subtype`, "lowered" also applies to ASS1, where it is greatly raised | PMID:20301631: "elevated plasma citrulline concentration (usually >500" |
| `Homocystinuria.yaml` | A mechanism node records low methionine in MTHFR deficiency, but the methionine row says only "raised", and the entry has no subtypes to limit it to CBS | PMID:40440437: "low plasma methionine, increased plasma and urine homocysteine" |
| `Encephalopathy_Due_To_Hydroxykynureninuria.yaml` | Metabolites before the block have rows; the fall in 3-hydroxyanthranilate after it is not stated | PMID:31923704: "a decrease in 3-hydroxyanthranilate, picolinate, and quinolinate" |
| `Hereditary_Xanthinuria.yaml` | A mechanism node and a `diagnosis` row cover raised hypoxanthine; there is no `biochemical` section | PMID:20228523: "xanthine and hypoxanthine concentrations were markedly elevated" |
| `Lesch-Nyhan_Syndrome.yaml` | A mechanism node says hypoxanthine accumulates; it has no biochemical row | PMID:18067674: "increased hypoxanthine and xanthine concentrations" |
| `Inherited_Porphyria.yaml` | The porphobilinogen row's prose names ALAD porphyria as the exception; it has no `subtype` | PMID:9516683: "patients excrete a large amount of ALA, but not PBG, into urine" |
| `Disorder_of_Catecholamine_Synthesis.yaml` | The phenylalanine row's prose leaves out TH and DDC but not SPR; with no `subtype` it applies to all three | DOI:10.1038/s41467-021-25515-5 lists the disorders that raise phenylalanine |
| `Gaucher_Disease.yaml` | Glucosylceramide storage is described throughout; only its lyso form has a biochemical row | PMID:19587377: "a 3-fold increase in cellular glucosylceramide" |

`just fba-check-leads` checks every quote. The full list is in
`exports/fba_survey/curation_leads.tsv`, with both models' verdicts and an `entry_has` column
saying what the entry already records. The paper supports each lead, not the model: neither
model moves glucosylceramide in Gaucher disease, and the lead stands. Two of the 17 need a
better source before the entry changes: 21-deoxycortisol in congenital adrenal hyperplasia
was measured in zebrafish, and the Krabbe disease quote is a background statement.

**No wrong direction was found.** Where a model predicted the opposite of a record, the
model or the way the record had been read was at fault. `direction_conflicts.tsv` holds the
one record where the lost reaction itself implies the other direction, 2,3-bisphosphoglycerate
in `Familial_Erythrocytosis_8.yaml`. The record is right: the cited patient had under 3% of the
normal level. BPGM both makes and breaks down this metabolite, and Human-GEM lets other genes do
the making, so it loses only the breakdown.

Two tables are starting points that nobody has reviewed:

- `rows_without_direction.tsv`: 53 `biochemical` rows whose name says raised or lowered while
  `presence` is empty or says only that the finding is present.
- `unattributed_biomarkers.tsv`: 25 biomarkers that move for some of an entry's causal genes
  and not others.

### After the leads were curated

*2026-12-28. The tables above describe the entries before curation. The files in
`exports/fba_survey/` are from the run described here.*

16 of the 17 leads were curated, and 46 of the 53 rows with no direction were filled in. Of
the other seven, four were misread by the tool: a carbohydrate-deficient transferrin pattern
is a shape, not a low amount. The evidence for the last three conflicts, varies between
patients or lacks a healthy comparison.

**One lead had the wrong direction.** It expected galactosylceramide to be raised in Krabbe
disease, from a background sentence in one paper. Measured in the brains of 18 patients
(PMID:7354254), it was 10 to 20% of normal. The entry now records it as lowered.

`Homocystinuria.yaml` was not changed. It covers CBS and MTHFR deficiency with no subtypes, and
its 40 phenotypes describe CBS deficiency. It needs either subtypes throughout or a separate
entry for MTHFR deficiency.

| Entries that were edited | Recon3D before | after | Human-GEM before | after |
|---|---:|---:|---:|---:|
| Biomarkers tested | 13 | 33 | 22 | 46 |
| Strong match | 3 | 16 | 5 | 20 |
| Weak match | 1 | 3 | 2 | 3 |

| All entries | Recon3D before | after | Human-GEM before | after |
|---|---:|---:|---:|---:|
| Biomarkers tested | 332 | 353 | 421 | 447 |
| Strong match | 65 (20%) | 78 (22%) | 78 (19%) | 93 (21%) |
| *Matches expected from an unrelated gene* | *54* | *60* | *75* | *82* |
| Strong matches that beat every gene in every draw | 49 | 52 | 31 | 59 |
| Model gaps | 109 | 110 | 155 | 158 |

61 biomarkers are now strong on both models, up from 51.

No biomarker that was already tested in an edited entry changed grade. The whole gain comes from
biomarkers that could not be tested before. It is not independent support for the
models: most leads were found by looking at what the models predicted, so the new tests
favour them. Some of it is also one row counted once per gene: raised urinary porphobilinogen
adds three strong matches on each model, for CPOX, HMBS and PPOX. In other entries six matches moved between strong and weak, three each way. A few
new tests and the redrawn random genes come from unrelated curation merged in between.

## Coverage

| Entries | Count | Share |
|---|---:|---:|
| Inborn errors of metabolism (MONDO:0019052 and below) | 781 | 100% |
| with a causal gene recorded | 763 | 98% |
| with a causal gene in a Recon3D gene rule | 415 | 53% |
| with a `biochemical` section | 517 | 66% |
| with a biomarker whose direction is clear | 576 | 74% |
| with a biomarker matching a Recon3D metabolite | 304 | 39% |
| with both a gene and a biomarker in the model | 189 | 24% |
| and the biomarker tied to that gene | 162 | 21% |

A gene counts as causal when its `relationship_type` is `CAUSATIVE` or absent. The
biomarker counts take `biochemical` rows and phenotypes that HPO defines as a raised
or lowered chemical. The exported gold standard holds the 1,047 gene-biomarker rows
that match a metabolite, over 144 metabolites; 434 of them have a gene in the model
and a settled gene.

### What limits it

- **The genes.** 348 entries with a causal gene have none in Recon3D. A metabolic
  network holds enzymes and transporters, so causes that act through organelle
  assembly, protein synthesis or trafficking are outside it.
- **Biomarkers with no term.** 240 entries have at least one directional
  `biochemical` row with no `biomarker_term`, 488 rows in all. Binding them to ChEBI
  is the largest gain available from curation.
- **Lactate.** 237 KB records say *lactate* or *lactic acid* without the L form.
  The model has both forms, so the match is refused.
- **Entries with several genes.** 252 rows cannot be assigned to a gene because the
  biomarker names no subtype.

### Against Human-GEM

The same count, matching biomarkers by ChEBI identifier only so that both models are
treated alike:

| Entries | Recon3D | Human-GEM 2.2.0 |
|---|---:|---:|
| with a causal gene in the model | 415 | 505 |
| with a biomarker matching a metabolite | 270 | 265 |
| scorable, biomarker tied to the gene | 149 | 170 |

## Pilot

The method was first tried on five well-understood diseases, with biomarkers chosen by
hand from the entries. It reproduced 11 of 21 with the secretion procedure and 6 of 21 with
the interval procedure, which is why secretion leads the survey above. Each gene was
removed on the same mixed diet. ✓ the predicted direction is the recorded one; – no
change predicted; ✗ the opposite direction.

| Disease (gene) | Biomarker | Recorded | Secretion | Interval |
|---|---|---|:-:|:-:|
| Phenylketonuria (PAH) | Phenylalanine | ↑ | ✓ | ✓ |
| | Tyrosine | ↓ | ✓ | ✓ |
| | Phenylpyruvate | ↑ | ✓ | – |
| OTC deficiency (OTC) | Ammonia | ↑ | ✓ | – |
| | Glutamine | ↑ | ✓ | – |
| | Citrulline | ↓ | ✓ | ✓ |
| | Uracil | ↑ | ✓ | – |
| | Orotic acid | ↑ | ✓ | – |
| Classic galactosemia (GALT) | Galactose-1-phosphate | ↑ | ✓ | ✗ |
| | Galactitol | ↑ | ✓ | – |
| | Galactose | ↑ | ✓ | – |
| | Glucose | ↓ | ✗ | – |
| Maple syrup urine disease (BCKDHA, BCKDHB, DBT) | Leucine | ↑ | – | ✓ |
| | Isoleucine | ↑ | – | ✓ |
| | Valine | ↑ | – | ✓ |
| | 2-oxoisocaproate (KIC) | ↑ | – | – |
| | 2-oxoisovalerate (KIV) | ↑ | – | – |
| | 2-oxo-3-methylvalerate (KMV) | ↑ | – | – |
| MCAD deficiency (ACADM) | Octanoylcarnitine | ↑ | – | – |
| | Glucose | ↓ | ✗ | – |
| | Ammonia | ↑ | – | – |

| | Agrees | No change | Opposite | Changes called among other diseases' biomarkers |
|---|---:|---:|---:|---:|
| Secretion | 11 | 8 | 2 | 9 of 74 |
| Interval | 6 | 14 | 1 | 0 of 74 |

The last column is the control: each gene read against the biomarkers of the other
four diseases. The secretion procedure called nine of those 74, all raised:

| Gene removed | Other diseases' biomarkers called raised |
|---|---|
| OTC | galactose, galactose-1-phosphate, galactitol, glucose |
| ACADM | galactose, galactose-1-phosphate, galactitol |
| GALT | orotic acid, uracil |

All but glucose are biomarkers counted as successes above. All three galactosemia agreements,
and two of the five for OTC deficiency, are also predicted for a gene that does not
cause the disease: 5 of the 11. The other six, in phenylketonuria and OTC deficiency
(ammonia, glutamine, citrulline), were called for their own gene only. The interval
procedure's six agreements have no such overlap. The three maple syrup urine disease genes gave the same results
and are counted once. Five diseases chosen because they are well understood say
nothing about accuracy across the other entries.

Five more recorded biomarkers were not tested, because the model has no matching
metabolite: the phenylalanine to tyrosine ratio, alloisoleucine, and three classes of
compound in MCAD deficiency (ketone bodies, dicarboxylic acids, acylglycines).

### Settings

The results above use the published settings, fixed before the first run. Changing one
at a time shows how much rests on them:

| Setting changed | Secretion agrees / opposite | Secretion control | Interval agrees / opposite | Interval control |
|---|---:|---:|---:|---:|
| none | 11 / 2 | 9 of 74 | 6 / 1 | 0 of 74 |
| healthy state at 50% of maximum, not 75% | 11 / 1 | 2 of 74 | 6 / 1 | 0 of 74 |
| healthy state at 90% | 17 / 2 | 13 of 74 | 6 / 1 | 0 of 74 |
| each reaction forced to 0.3 units, not 1 | 11 / 2 | 9 of 74 | 6 / 1 | 0 of 74 |
| changes over 5% count, not 10% | 11 / 2 | 11 of 74 | 10 / 1 | 2 of 74 |
| changes over 15% count | 11 / 2 | 7 of 74 | 6 / 0 | 0 of 74 |

The gain at 90% is the six maple syrup urine disease biomarkers, for the reason given
below. It is not adopted, because it was seen only after the results and it also
raises the control calls. The interval procedure is sensitive to the size of change
that counts, which here depends on the arbitrary uptake limits in the diet.

### Why the misses happen

Each explanation was tested by changing one thing in the model. These runs came after
the results and are not counted in them.

- **MCAD deficiency, octanoylcarnitine.** Octanoylcarnitine needs carnitine, and the
  diet supplies the same limited amount in health and disease. With carnitine
  unlimited, its secretion rises from 156 to 210 units.
- **Maple syrup urine disease.** The lost enzyme complex runs seven reactions in
  Recon3D. The healthy state must reach 75% of their total, and it can do that while
  any one of the branched-chain steps is idle, so no single amino acid is forced to
  be consumed. Tested on the three branched-chain steps alone, all six biomarkers
  rise.
- **Glucose, in both diseases.** Recon3D makes glucose from palmitate alone: 20 units
  from 10. Human metabolism cannot do that, so low blood glucose is out of its reach.

Two diet scenarios were also run. Fasting did not change any MCAD result. Removing
dietary galactose did not lower the galactose biomarkers, because the model makes
galactose from glucose.

## What to do next

1. Decide whether `Homocystinuria.yaml` gets subtypes or is split. It is the one lead still open.
2. Decide whether to record the 61 matches that are strong on both models, as proposed.
3. Bind the 488 `biochemical` rows that have no term, starting with entries whose gene is
   already in a model.
4. Repeat the survey with gene rules restricted to the affected tissue. Stand-in enzymes are
   the largest cause of failure that a repair could remove.
