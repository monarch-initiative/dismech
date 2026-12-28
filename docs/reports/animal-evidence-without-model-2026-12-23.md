# Animal evidence with no model record: the census and how to read it

Run on 2026-12-23 against `main`, for issue
[#22095](https://github.com/monarch-initiative/dismech/issues/22095) step 2.

A `MODEL_ORGANISM` evidence item says a claim rests on animal work. An
`animal_models` record with a `modeled_mechanisms` link says *which* animal,
and which mechanism node it bears on. An entry can have the first and not the
second, and then the animal exists in the entry only inside a snippet: no
mechanism node knows about it, and none of the model checks has anything to
look at. Netherton syndrome's Spink5 conditional knock-out was in that state
until [#22101](https://github.com/monarch-initiative/dismech/pull/22101).

This report is the corpus view of that, and the input to the decision #22095
defers: whether to sweep.

```bash
just animal-evidence-without-model                    # the census
just animal-evidence-without-model --sample 20        # the hand-read worklist
just animal-evidence-without-model --format tsv --out worklist.tsv
just animal-evidence-without-model kb/disorders/Netherton_Syndrome.yaml --format list
```

The per-reference detail behind every number here is committed beside this
report as
[`data/animal-evidence-without-model-2026-12-23.tsv`](data/animal-evidence-without-model-2026-12-23.tsv),
one row per entry and reference, carrying every status rather than only the
worklist (10,428 rows: 5,181 unmodelled, 5,122 carried by an `animal_models`
record, 125 carried only by another model section).

## A count here is not a defect count

Three cases sit inside the one number, and they have different right outcomes:

| Case | Outcome |
|---|---|
| The paper is a model of this disease and the entry has a node it bears on | **Promote** it to `animal_models` with a `modeled_mechanisms` link |
| The paper used an animal to study something that is not a model of this disease — a drug's biochemistry, a general cell-biological mechanism | **Leave** it as evidence |
| The grading is itself wrong — a background sentence about human biology, quoted from an animal paper | **Regrade** it, or add `quote_role: BACKGROUND`, and add no model |

Nothing available to a script decides which case a reference is in, so the
report is report-only and exits 0. That is the same stance
`just list-disconnected-phenotypes` takes, for the same reason: a model record
added to clear a report is worse than no model record.

## The census

| | Entries |
|---|---|
| Carry at least one `MODEL_ORGANISM` evidence item | 3,519 |
| …with a reference no model record cites | 2,284 |
| …of which declare no `animal_models` | 1,197 |
| …of which declare neither model section | 1,115 |

Those 1,197 entries carry 5,489 unmodelled animal-evidence items between them:
1,065 disorders, 128 modules, 4 comorbidities.

By how many distinct unmodelled references each carries — a rough measure of
how much reading a promotion pass would be, not of how wrong the entry is:

| Band | Entries |
|---|---|
| 1 | 592 |
| 2–4 | 496 |
| 5–9 | 92 |
| 10+ | 17 |

The largest are Dravet syndrome (24 references), Wilson disease (18) and
pseudoxanthoma elasticum (17). Alzheimer disease was the largest in the issue's
own census and is not here: it has `animal_models` now, and the report only
counts entries that do not.

### 1,197, where the issue counted 1,227

The 30 entries in between have no `animal_models` and still have every animal
reference accounted for — by an `experimental_models` record. That is a lead in
both directions. Some are a cell or yeast model legitimately citing an animal
paper. Others are whole-organism models filed in the wrong section:
`Otoferlin-Deficient Mouse Models` and a morpholino-knockdown zebrafish model,
both under `experimental_model_type: OTHER`, which is the pre-#8199 workaround
CLAUDE.md records as no longer needed now that `AnimalModel` carries
`modeled_mechanisms`. `--all-references` lists them.

## Which organism, and how firmly

An evidence item cannot say which organism produced it
([#13120](https://github.com/monarch-initiative/dismech/issues/13120)), so
species is read from the cited paper's animal MeSH descriptors and mapped to a
clade by `model_taxon_census`, which owns that mapping. Of the 2,640
unmodelled references inside those 1,197 entries:

| Signal | References |
|---|---|
| An organism named and mapped to a clade | 1,867 |
| Not MeSH-indexed (so no signal) | 478 |
| Animal MeSH absent | 192 |
| Only `Animals`-type descriptors, which name no organism | 103 |
| An organism named that no clade covers | 0 |

A reference with no cached record, or one PubMed has not indexed, carries **no
species signal**, which is not the same as naming no animal. The 192 with no
animal MeSH at all are worth a look as case 3, though not always as a wrong
`evidence_source`. PMID:33158944 under COVID-19 is an X-ray crystallography and
enzyme-kinetics paper on the SARS-CoV-2 macrodomain, indexed with `Humans` and
no animal, cited by six evidence items in that entry: three `MODEL_ORGANISM`
and three `IN_VITRO`. The split is right rather than inconsistent, because the
grades follow the quoted sentences — two `IN_VITRO` items quote the structural
folds and binding affinities and the third a general statement of Mac1's
hydrolase activity, while the `MODEL_ORGANISM` items quote
`Mac1 is essential for pathogenesis in multiple animal models of CoV infection`
and the IMPORTANCE section's restatement of it. Both of those sentences stand
before the abstract's own `Here, we report the crystal structure` hinge, so
they restate earlier animal work rather than reporting this paper's: the gap is
a missing `quote_role: BACKGROUND`, not a wrong `evidence_source`. PMID:32303557
is the other shape, a genuine *Slc35a1* mouse study carrying no animal MeSH at
all, because MeSH indexing is not a complete account of what a paper did.

The clades named are overwhelmingly mammalian (866 entries), then fish (114),
invertebrate (44), amphibian (17) and bird (17) — so a sweep would be mostly
rodent work, with a real zebrafish and *Drosophila* tail.

Where the citations sit matters as much as what they cite. `pathophysiology`
carries 2,013 of the unmodelled references and `treatments` 260 — and a
treatments-section citation is the most likely of all to be case 2, because the
paper is usually about how a drug works rather than about the disease.

## The sample

[`animal-evidence-sample-2026-12-23.md`](animal-evidence-sample-2026-12-23.md)
is the 20-entry hand-read worklist, drawn with seed `22095` and reproducible
from it. It is **stratified rather than proportional**: #22095 asks for a
spread across the reference-count bands, so the 17-entry 10+ band and the
4-entry comorbidity pool are over-represented on purpose. The raw ratio of
outcomes across those 20 entries is therefore not a corpus estimate; the
stratum pool sizes are printed with it so it can be reweighted.

The sample is drawn, not read. Assigning each reference to one of the three
cases is the curator's step, and it is what decides whether this is a few
hundred real promotions or mostly correct-as-is.

## Two references, to show what the reading involves

Both are from the sample, and neither is settled here.

**Human papillomavirus infection** cites PMID:11812998, *Small anti-viral
compounds activate immune cells via the TLR7 MyD88-dependent signaling
pathway*, from its `treatments` section, graded `MODEL_ORGANISM`. The paper
explains how imiquimod works. It is not a model of HPV infection, and no mouse
in it has HPV. This is case 2, and it is the shape
[#14255](https://github.com/monarch-initiative/dismech/issues/14255) already
names twice in Bipolar Disorder.

**FG syndrome 1** cites PMID:20630950, *Med12 is essential for early mouse
development and for canonical Wnt and Wnt/PCP signaling*, from a
pathophysiology node, for the sentence about embryos failing beyond E10 with
neural tube, somitogenesis and heart defects. Those embryos are **hypomorphs**
with a drastic reduction in Med12 protein, not nulls — the paper's
no-expression embryos are a separate group that did not complete gastrulation,
and the entry's own `explanation` already says hypomorph. A Med12 mouse is
plainly relevant to a MED12 disorder, but FG syndrome is a recurrent missense
condition and a severe protein reduction is still a different lesion from the
one patients carry. Promoting it means recording that gap as a typed
divergence; leaving it means saying the paper supports the molecular claim
without modelling the disease. Either is defensible, and the report has no
opinion.

## What this does not answer

- **Whether to sweep, and in what batches.** That is the decision #22095
  defers, and it needs the sample read first.
- **Whether an entry with no animal evidence at all should have a model.** This
  report only sees entries that already cite animal work.
- **Case 3 on its own terms.** `just list-background-citations` is the report
  for mis-graded quotes and covers quotes from human papers too, which this one
  structurally cannot see.
