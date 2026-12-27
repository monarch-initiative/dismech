# Flux-balance models of inborn errors of metabolism

An inborn error of metabolism usually starts with one lost enzyme, and is
diagnosed by the metabolite that builds up or runs short because of it. A
genome-scale metabolic model can be asked the same question: remove the gene, and
see whether the known biomarker can move the way it does in patients.

dismech already records both ends, the causal gene and the biomarker with its
direction. That makes its entries a test set for the model, and makes the model a
check on the entries. This page describes the third kind of model folder, which
holds such predictions. Coverage and pilot results are in the
[Recon3D coverage and pilot report](reports/recon3d-iem-coverage-2026-12-27.md),
and an illustrated summary in
<a href="../explainers/recon3d-iem-pilot.html" target="_self">the explainer</a>.

## What a prediction is

A prediction is a hypothesis about direction. It is not a concentration, it is not
evidence, and it never goes into an entry's `evidence:`. Agreement says that the
network's stoichiometry is enough to produce the recorded change. Disagreement is a
question with three possible answers: the model lacks something, the entry is
wrong, or the biology is not stoichiometric.

Nothing is fitted. The settings are those of two published procedures, one diet
serves every gene, and each gene and biomarker cites the KB record it came from.

## One model, many disorders

The other two kinds of model folder hold a model for one disease. Here one model is
shared, so the folder is named after the model, and the disorders are scenarios in
it:

```
models/Recon3D/fba.yaml            genes, diets, readouts, settings
data/recon3d/MANIFEST.yaml         where the model file comes from, and its sha256
data/recon3d/Recon3D.json.gz       downloaded, never committed
exports/fba_runs/Recon3D.json      committed predictions
```

```yaml
scenarios:
  PAH_knockout:
    gene: PAH
    hgnc_id: hgnc:8582
    entrez_id: '5053'            # how Recon3D names genes
    effect: knockout             # or reduced_flux, with residual_activity: 0.1
    diet: mixed
    entry: Phenylketonuria
    gene_ref: Phenylketonuria:pathophysiology#Hepatic PAH Enzyme Deficiency
    readouts:
    - {kb_ref: 'Phenylketonuria:biochemical#Blood Phenylalanine', metabolite: phe__L, known: INCREASED}
    - {kb_ref: 'Phenylketonuria:biochemical#Phenylalanine to Tyrosine Ratio', known: INCREASED,
       not_modelled: 'a ratio of two metabolites, each read separately'}
```

**Gene effect.** `knockout` evaluates each reaction's gene rule with every
transcript of the gene removed, so a reaction with a surviving isozyme keeps
running. `reduced_flux` leaves a fraction of the healthy maximum, for partial
deficiency; the limit applies to each reaction and to their total.

**Diet.** A diet lists what may be taken up. Every other inflow is closed,
including Recon3D's own sinks, which would otherwise supply amino acids from
nothing. Organic nutrients all share one limit, so a diet says what is eaten and
not how much. All genes are scored on `mixed`; `fasting` and `galactose_free` are
side scenarios.

**Readout.** A biomarker is read from its exchange reaction. One that never leaves
the cell, such as galactose-1-phosphate, gets a temporary demand reaction that lets
it accumulate. A recorded biomarker the model cannot represent is listed with
`not_modelled` and a reason rather than left out.

## The two procedures

| | `secretion` | `interval` |
|---|---|---|
| Source | COBRA Toolbox, `performIEMAnalysis` and `checkIEM_WBM` | PMID:19401675 |
| Healthy state | the gene's reactions together carry at least 75% of their largest total flux | each reaction carries at least one unit, one reaction at a time |
| Disease state | those reactions carry nothing | the same |
| What is compared | the largest net secretion of the biomarker | the whole range of its exchange |
| Several reactions | summed | majority vote; a tie is no change |

Both ignore a change under 10%, the threshold in PMID:19401675. Two differences
from the sources matter. The COBRA Toolbox runs its procedure on a whole-body model
with separate blood and urine; here it runs on the single-cell Recon3D, so "blood"
and "urine" readouts of one metabolite are the same number. And the interval
procedure removes all of the gene's reactions in the disease state, because a
patient lacks all of them, where the paper removed one at a time.

Report both. They fail differently, and picking whichever agrees would inflate the
score.

**The control.** Holding a reaction near its maximum uses up material, which can
lower the ceiling on unrelated metabolites, and removing it then makes them look
raised. So every gene is also read against the biomarkers of the *other* diseases in
the config, and results show those calls beside the agreements. An unrelated call is
not proven false, because a biomarker nobody recorded may still move, but a
procedure that called most of them would be uninformative.

## Running it

```bash
just fba-fetch                          # download the model file and check its hash
just fba-run                            # predictions -> exports/fba_runs/Recon3D.json
just fba-run --healthy-fraction 0.5     # try a setting: prints the summary, writes nothing
just fba-check                          # do the cited KB records still say this?
just fba-coverage                       # the counts in the report
just fba-gold-standard                  # -> exports/fba_gold_standard/iem_biomarkers.tsv
just test-fba                           # tests and doctests, on a toy model
```

`fba-run` takes one to two minutes. COBRApy needs pandas 2, so the recipes that solve
a model add a pinned copy with `uv run --with` and the locked environment is
unchanged. The coverage and gold-standard commands need no solver.

The predictions carry the sha256 of the config and of the model file. A test fails
when either has changed and the predictions have not been regenerated. `fba-check`
reads the live KB and runs in the nightly sweep, so a renamed node is noticed without
failing an unrelated curation PR.

**The model file.** BiGG publishes Recon3D as SBML and as COBRA JSON with the same
reactions, bounds and gene sets. The JSON is pinned because it loads in seconds and
carries ChEBI and Entrez annotations. It is not committed: it is a download that
anyone can repeat, and BiGG's licence covers educational, research and non-profit
use only.

## The gold standard

`just fba-gold-standard` writes one row per gene and biomarker: gene, disease,
biomarker, direction, matched metabolite, KB reference and the references cited
there. Inborn errors are the entries whose `disease_term` falls under MONDO's
*inborn errors of metabolism* (`MONDO:0019052`).

Biomarkers come from two sections. A `biochemical` row gives its own direction in
`presence`. A phenotype gives it through HPO's logical definition, which names the
chemical and whether it is raised or lowered; those definitions are cached in
`cache/metabolite_biomarkers/`. A metabolite is matched by ChEBI identifier or by
exact name, never by similarity. Where a term's label exactly names a different
metabolite from the one its identifier finds, the name is used: Recon3D annotates
creatine with the ChEBI identifier of creatinine. A ratio is not matched to its
numerator. A term that fits two metabolites, such as *lactate*
without D or L, stays unmatched.

`specimen` is taken from the HPO definition, or from the row's name, and is blank when
neither says. One gene can have opposing rows for one metabolite: carnitine is low in
blood and high in urine in primary carnitine deficiency, and other pairs describe
different patients or disease states. A scorer should compare a prediction with one
specimen, and leave out any gene, disease and metabolite whose rows still disagree. The
single-cell model has one exchange per metabolite, so it cannot satisfy both.

`gene_attribution` says how a biomarker was tied to a gene. In an entry with several
causal genes it is certain only when the row's `subtype` names one of them.
`UNRESOLVED` rows pair the biomarker with every causal gene and should be left out of
a score.

## How KB records use a model

A disorder points at the shared model the way it points at any other, with a
`computational_models` record whose `model_id` is the folder name. The
Phenylketonuria entry already has one for Recon3D, and its card now links to the
generated model page. No schema change is needed:

- `perturbations` names the gene;
- `variables[].dataset_identifier` holds the reaction read, such as `EX_phe__L_e`;
- `modeled_mechanisms` links the node, with `model_scale: MOLECULAR`, a
  `relationship`, and a readout whose `direction` is the prediction;
- `divergences` types the caveat: `BOUNDARY_OMISSION` for missing organs,
  `PROXY_QUANTITY` because secretion capacity stands in for concentration.

A pathograph edge counts as **reproduced by the model** when the node it leaves
carries such a link and the readout's direction matches the biomarker it points to.
That is derivable from the link, so it needs no flag on the edge. A mismatch is
recorded with `FAILS_TO_RECAPITULATE`, which already requires a stated limitation
and evidence.

This change edits no disorder entry. Links are worth adding once a reviewer has
accepted the predictions they would cite.

## Limits

- **No concentrations and no kinetics.** The model says what can be secreted, not
  what is. Competition for a transporter, enzyme inhibition by the metabolite that
  accumulates, and severity are outside it.
- **One cell, no organs.** Exchange between liver, muscle and kidney is absent, and
  so are biomarkers that depend on it.
- **Isozymes hide defects.** A gene rule treats an alternative enzyme as a full
  replacement, whatever tissue it is found in.
- **The network allows impossible routes.** Recon3D makes net glucose from palmitate
  alone, which human metabolism cannot do, so its glucose predictions carry little
  weight.
- **Supply can cap a biomarker.** Where a biomarker needs a dietary partner, such as
  carnitine for an acylcarnitine, a limited supply can hold it constant.
- **Diet as treatment is only partly expressible.** The model makes galactose from
  glucose, so removing dietary galactose does not lower its galactose biomarkers.
- **Shared defects are not independent tests.** Subunits of one enzyme usually remove
  the same reactions, so results count KB records and not genes.

## Relation to gemgo

A separate project, gemgo, compares genome-scale models with curated gene function
and already loads Recon3D. dismech does not depend on it. It is a private repository
that is not on PyPI, so neither CI nor an outside contributor could install it; its
knockout code scores growth and has no biomarker readout; and it pulls in annotation
downloads this work does not use. What overlaps is small: loading the file, and
collapsing transcript identifiers to genes. If gemgo is published, those two steps
and the pinned download are what to take from it, and the biomarker procedures could
move there.

## Recon3D or Human-GEM

Recon3D is used because the biomarker procedures come from the same family of
models, the Phenylketonuria entry already cites it, and one small file carries the
identifiers needed. Human-GEM is maintained, openly licensed, and covers causal genes
for more dismech entries (505 against 415, by the counts in the report), so it is the
better candidate for scoring the whole gold standard. Adding it means a second folder
and manifest; the procedures do not depend on the model, but the loader and the
metabolite names do.
