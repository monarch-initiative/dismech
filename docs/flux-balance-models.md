# Flux-balance models of inborn errors of metabolism

An inborn error of metabolism usually starts with one lost enzyme, and is
diagnosed by the metabolite that builds up or runs short because of it. A
genome-scale metabolic model can be asked the same question: remove the gene, and
see whether the known biomarker can move the way it does in patients.

dismech already records both ends, the causal gene and the biomarker with its
direction. That makes its entries a test set for the model, and makes the model a
check on the entries. This page describes the third kind of model folder, which
holds such predictions. Coverage and pilot results are in the
[coverage and results report](reports/recon3d-iem-coverage-2026-12-27.md),
and an illustrated summary in
<a href="../explainers/metabolic-models-for-inborn-errors.html" target="_self">the explainer</a>.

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
it accumulate. It is shut again after the reading, so no result depends on what was read
before it. A recorded biomarker the model cannot represent is listed with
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

A reaction that can only run from right to left is read in that direction, since
which way round a reversible reaction is written is a convention of the model.

## The full survey

The pilot's config lists its biomarkers by hand. The survey takes them from the gold
standard instead: every entry with a biomarker tied to its causal gene, on Recon3D and
on Human-GEM, with the pilot's diet and settings. `conf/fba_survey.yaml` holds the plan.

One **test** is one entry, gene, metabolite and recorded direction. Rows that record
opposite directions for the same metabolite are left out and counted, and so are the
entries whose gene does too much rather than too little, because a knockout is the
wrong experiment for them.

### Strong and weak matches

A match means little if losing any gene would do the same. So each biomarker is also
read under the loss of 100 random genes, in five draws of 20 from a fixed seed. A
background gene must cause no inborn error in dismech, and its loss must stop at least
one reaction that can carry flux; a gene that does nothing in the model would be an
easy one to beat.

A match is **strong** when at most 5% of the background moves the same biomarker the
same way by at least as much, and **weak** otherwise. By that definition chance alone
gives a strong match in no more than 5% of tests. The secondary procedure is ten times
as costly, so its background is computed only for the biomarkers it agrees on, which is
where the background decides something.

### Sorting the disagreements

Each disagreement is diagnosed by changing the model and predicting again. A nutrient
is added, a stand-in enzyme is removed, a product is drained. The first cause that
applies is reported.

| Kind | Causes |
|---|---|
| **Model gap**, in `model_gaps.tsv` | a gene rule lets another enzyme stand in; the diet lacks or limits a nutrient; a product has no way out or a substrate no source; the biomarker cannot be made or cannot leave the cell; the network makes glucose from fat |
| **Neither**, in `other_disagreements.tsv` | the lost reactions do not handle the biomarker; other routes compensate; one of several reactions can stay idle; the biomarker is a mineral or gas |
| **Curation lead**, in `curation_leads.tsv` | the biomarker is missing, has no `biochemical` row, has no direction a tool can read, or is limited to some genes only in prose |

`fix_confirmed` in the gaps table is `yes` only where supplying the missing piece
produced the recorded direction. The others are real defects that would not, on their
own, make the prediction right.

A model never puts an entry on the leads list by itself. Every lead in
`conf/fba_curation_leads.yaml` was read against the entry and quotes a cached reference,
and `just fba-check-leads` checks the quotes. Its `entry_has` field says what the entry
already records, because the finding is often there in prose. Three tables are unreviewed
starting points: `direction_conflicts.tsv`, where the lost reaction implies the other direction,
`unattributed_biomarkers.tsv`, where a biomarker moves for some of an entry's genes and
not others, and `rows_without_direction.tsv`.

## Running it

```bash
just fba-fetch                          # download the model file and check its hash
just fba-run                            # predictions -> exports/fba_runs/Recon3D.json
just fba-run --healthy-fraction 0.5     # try a setting: prints the summary, writes nothing
just fba-check                          # do the cited KB records still say this?
just fba-coverage                       # the counts in the report
just fba-gold-standard                  # -> exports/fba_gold_standard/iem_biomarkers.tsv
just fba-survey                         # the full survey -> exports/fba_survey/
just fba-refresh-leads                  # after rewording a lead: rewrites its table in seconds
just fba-check-leads                    # do the curation leads still quote their sources?
just test-fba                           # tests and doctests, on a toy model
```

`fba-run` takes one to two minutes. `fba-survey` solves tens of thousands of linear
programs and takes from ten minutes to over an hour, depending on what else the machine
is doing. A restart that stalls is cut off and solved from scratch. It uses HiGHS, which restarts from the last solution and is about ten times as
fast here as COBRApy with GLPK; a test checks that the two give the same readings. COBRApy needs pandas 2, so the recipes that solve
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
use only. Human-GEM is fetched the same way, from its tagged release.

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

### Proposal: recording an edge the model reproduces

`predictions.tsv` names the pathograph edges that end at each biomarker. Where the match
is strong on every model that can test it, the proposal is to record the result on the
node the edge leaves, with slots that already exist:

```yaml
computational_models:
- name: Recon3D with PAH knockout
  model_id: Recon3D
  modeled_mechanisms:
  - target: Hyperphenylalaninemia            # the node the edge leaves
    relationship: PARTIALLY_RECAPITULATES
    model_scale: MOLECULAR
    description: >-
      Losing PAH raises the phenylalanine that can be secreted, more than losing 95% of
      random genes does, on Recon3D and Human-GEM.
    readouts:
    - name: Maximal phenylalanine secretion
      target: Hyperphenylalaninemia
      direction: INCREASED
    divergences:
    - divergence_type: PROXY_QUANTITY
      materiality: QUALIFYING
      description: The model reads secretion capacity; the edge is about concentration.
```

- **The edge gets no flag.** An edge is reproduced when the node it leaves carries such a
  link and the readout's direction matches the biomarker the edge ends at. A tool can
  derive that, and a stored flag would go stale when either side changed.
- **The relationship is `PARTIALLY_RECAPITULATES`, never `RECAPITULATES`.** The model
  shows that the stoichiometry allows the change, not that it happens.
- **The prediction is not `evidence:`.** It adds no support for the edge, which still
  needs a paper.
- **Weak matches are not recorded.** They would read as support that a random gene gives
  too.
- **A failure is recorded only for a model gap worth a reader's attention**, with
  `FAILS_TO_RECAPITULATE`, which already requires a limitation and evidence.

No disorder entry has been edited. Whether to add these links, and to how many entries,
is a separate decision.

## Limits

- **No concentrations and no kinetics.** The model says what can be secreted, not
  what is. Competition for a transporter, enzyme inhibition by the metabolite that
  accumulates, and severity are outside it.
- **One cell, no organs.** Exchange between liver, muscle and kidney is absent, and
  so are biomarkers that depend on it.
- **A lost gene is a total loss.** Entries caused by overactive enzymes are left out, and
  partial deficiency and dominant-negative effects are read as a complete knockout.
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

## Recon3D and Human-GEM

The survey runs on both. They share much of their history, so agreement between them is
not independent confirmation. Human-GEM covers causal genes for more dismech entries and
is maintained and openly licensed (CC BY 4.0). Recon3D is one small file, and the pilot
and the Phenylketonuria entry already use it. Human-GEM is rewritten on loading into the
layout Recon3D arrives in, and the diet is translated through Human-GEM's own
cross-references; a nutrient that cannot be translated stops the run.
