# Module review 2026-11-28: findings

Run of the review described in [`../README.md`](../README.md), at commit
`247139d3a`. The numbers below come from [`tally.md`](tally.md), which
`aggregate.py` generates from the findings files; per-batch text is in
[`reports/`](reports/) and one row per finding is in
[`findings.tsv`](findings.tsv). Rerun `aggregate.py` rather than editing any of
those.

## Coverage

**235 of 242 modules reviewed**, in 25 of 26 batches. Every committed findings
file passes `validate_findings.py` without `--partial`.

**B08 was not reviewed.** Its seven modules (toxicology: xenobiotic injury and
cytoprotective response) have no findings file. The reviewer session for the
batch could not be launched, and the run was merged without it by decision of
the requester. `tally.md` lists the batch as "not started". Nothing here should
be read as a judgement on those modules.

## What the run found

457 per-module findings (22 HIGH, 213 MEDIUM, 222 LOW) and 69 cross-module
findings (1 HIGH, 39 MEDIUM, 29 LOW).

| Verdict | Modules |
|---|---|
| RESTRUCTURE | 1 |
| MAJOR_ISSUES | 21 |
| MINOR_ISSUES | 134 |
| SOUND | 79 |

Most findings are about logic (236 of 457), led by evidence that does not reach
the claim it sits on (45) and bound terms that do not denote the node's claim
(42). See `tally.md` for the full breakdown by dimension and category.

Modules with a RESTRUCTURE or MAJOR_ISSUES verdict:

| Batch | Module | Verdict |
|---|---|---|
| B01 | `evading_growth_suppressors` | MAJOR_ISSUES |
| B01 | `enabling_replicative_immortality` | MAJOR_ISSUES |
| B01 | `viral_oncogenesis` | MAJOR_ISSUES |
| B02 | `cdk46_inhibitor_resistance` | MAJOR_ISSUES |
| B02 | `rtk_grb2_signaling_adaptation` | MAJOR_ISSUES |
| B02 | `corticotroph_egfr_pomc_acth_activation` | MAJOR_ISSUES |
| B04 | `il11_erk_ampk_mtor_aging` | RESTRUCTURE |
| B04 | `deregulated_nutrient_sensing` | MAJOR_ISSUES |
| B05 | `mitochondrial_dysfunction` | MAJOR_ISSUES |
| B05 | `gut_dysbiosis` | MAJOR_ISSUES |
| B06 | `peroxisomal_metabolic_failure` | MAJOR_ISSUES |
| B07 | `tsr_o_glycosylation_quality_control` | MAJOR_ISSUES |
| B07 | `lysosome_related_organelle_biogenesis` | MAJOR_ISSUES |
| B11 | `spinal_hsp90_opioid_enhancement` | MAJOR_ISSUES |
| B11 | `d2_receptor_antagonism` | MAJOR_ISSUES |
| B11 | `antisense_oligonucleotide_therapy` | MAJOR_ISSUES |
| B13 | `bacterial_dna_topoisomerase_inhibition` | MAJOR_ISSUES |
| B13 | `bacterial_folate_synthesis_inhibition` | MAJOR_ISSUES |
| B13 | `bacterial_protein_synthesis_inhibition` | MAJOR_ISSUES |
| B13 | `bacterial_rna_polymerase_inhibition` | MAJOR_ISSUES |
| B13 | `filarial_wolbachia_endosymbiosis` | MAJOR_ISSUES |
| B25 | `cholelithiasis_biliary_supersaturation` | MAJOR_ISSUES |

## Limits of the measurement

- **One reviewer per batch, one reading.** Each batch was read by a single
  session; no finding was checked by a second reviewer. Each findings file's
  `limitations` field says what that reviewer did and did not verify.
- **Severity may not be comparable across batches.** Batches B01–B13 hold 21
  of the 22 HIGH findings; B14–B26 hold one (in B25), and MEDIUM counts fall
  from roughly 10–23 per batch to 1–6. The later batches may hold more mature
  modules, or later reviewers may have applied the rubric more leniently. The
  run did not test which. Read the ranked table in `tally.md` within a batch,
  or with that caveat across batches.
- **Run in two sittings.** B01–B07 were reviewed on 2026-11-28/29; the rest on
  2026-12-03, several after a reviewer session was interrupted and resumed. A
  resumed reviewer may have held less of its batch in context at once.
- **Quotes are checked against the working tree.** `validate_findings.py`
  reads `kb/modules/` from the current checkout, not from `247139d3a`, so a
  later edit to a module can make a correct quote fail on rerun.
