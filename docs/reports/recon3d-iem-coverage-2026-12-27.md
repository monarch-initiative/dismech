# Recon3D and dismech's inborn errors of metabolism: coverage and pilot

*Counts from the knowledge base on 2026-12-27. Regenerate with `just fba-coverage`
and `just fba-run`. The method is described in
[Flux-balance models](../flux-balance-models.md).*

dismech has **781** entries for inborn errors of metabolism. Recon3D contains a
causal gene for **415** of them, and **162** can be scored today: they have a causal
gene in the model and a biomarker, with a direction, that matches a model metabolite
and is tied to that gene. A pilot on five well-understood diseases reproduced
**11 of 21** recorded biomarkers with one published procedure and **6 of 21** with
another. Five of the 11 are weak support, because the same procedure also raises those
biomarkers when an unrelated gene is removed. Nine of the first procedure's ten failures were traced, all to the model or
the procedure and none to a dismech entry; the tenth, ammonia in MCAD deficiency,
was not looked into.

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
or lowered chemical. The exported gold standard holds the 1,048 gene-biomarker rows
that match a metabolite, over 144 metabolites; 435 of them have a gene in the model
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

Each gene was removed on the same mixed diet and its recorded biomarkers were read
with two published procedures. ✓ the predicted direction is the recorded one; – no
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

1. Score all 162 entries, on Human-GEM as well as Recon3D, before reading anything
   into an agreement rate.
2. Bind the 488 untyped `biochemical` rows, starting with entries whose gene is
   already in a model.
3. Group a gene's reactions by substrate before setting the healthy state, which is
   what maple syrup urine disease needs, and test the change on diseases outside this
   pilot.
4. Add model links to entries for agreements a curator has reviewed.
