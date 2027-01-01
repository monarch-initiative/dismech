---
title: Transcription Factors, Coregulators and Their Regulatory Regions
status: IN_PROGRESS
description: >-
  How dismech curates diseases caused by lesions in transcription factors,
  coactivators, corepressors and chromatin regulators, or in the regulatory DNA
  that controls them, aligned with the function reviews in ai-gene-review.
tags: [MECHANISM, TRANSCRIPTION, GENE_REGULATION, NONCODING, CURATION_STANDARD]
diseases:
  - Saethre-Chotzen_Syndrome
  - Sweeney-Cox_Syndrome
  - Barber-Say_Syndrome
  - Auriculocondylar_Syndrome
  - Aniridia
  - Langer_Mesomelic_Dysplasia
  - Leri-Weill_Dyschondrosteosis
  - Preaxial_Digit_Brachydactyly-Webbed_Fingers
  - ANKRD26-Related_Thrombocytopenia
  - Immunodeficiency_66
  - Hypotonia_Ataxia_Developmental_Delay_And_Tooth_Enamel_Defect_Syndrome
  - Atrichia_With_Papular_Lesions
  - Menke-Hennekam_Syndrome
  - Rubinstein-Taybi_Syndrome
  - Nizon-Isidor_Syndrome
  - MHC_Class_II_Deficiency
  - Spinocerebellar_Ataxia_Type_17
  - Ectodermal_Dysplasia_and_Immunodeficiency_2
  - Shprintzen-Goldberg_Syndrome
modules:
  - epigenetic_machinery_neurodevelopmental_dysregulation
  - cranial_suture_premature_fusion
groupings:
  - Mendelian_Disorders_of_the_Epigenetic_Machinery
---

# Transcription Factors, Coregulators and Their Regulatory Regions

**Where this stands (2027-01-01):** the baseline audit is done and the
conventions below are proposals. No disease entry has been changed.

**What the audit found:** entries seldom give a gene the wrong kind of
regulatory function. They leave the function out.

- Of 338 pairs of a disease and a germline causal transcription factor, 155
  (46%) say that transcription factor activity is what is affected.
- For coactivators and corepressors it is 21 of 92 (23%).
- Once a transcription factor is linked to a mechanism, 86 of 306 (28%) pass
  through any step about transcription before reaching a cell, tissue or organ
  defect.

## "Transcription factor" is several classes

The Gene Ontology separates three kinds of protein that papers often call
"transcription factors" ([Gaudet et al. 2021](https://doi.org/10.1016/j.bbagrm.2021.194752),
PMID:34461313, via PubMed): general factors, DNA-binding transcription factors
and coregulators. ai-gene-review already curates to that split. Disease
curation needs four more rows, because a lesion can also hit chromatin, an
inhibitor, or DNA that is not a gene.

| What the lesion hits | What it does | Activity to state | Example entry |
|---|---|---|---|
| **DNA-binding transcription factor** | Recognises a DNA sequence and controls the gene next to it | `GO:0000981`, or `GO:0001228` (activator) / `GO:0001227` (repressor) | Langer_Mesomelic_Dysplasia (SHOX) |
| **Coactivator or corepressor** | Does not recognise a sequence itself; acts through a transcription factor | `GO:0003713` / `GO:0003714`, or `GO:0003712` if it does both or the direction is unknown | Immunodeficiency_66 (MRTFA, acting through SRF) |
| **Chromatin regulator** | Writes, erases or reads histone or DNA marks, or moves nucleosomes | Its own enzymatic or reader activity | Members of Mendelian_Disorders_of_the_Epigenetic_Machinery |
| **General transcription machinery** | Needed to start or extend transcription at most genes | `GO:0140223` or `GO:0003711`, or a child | Spinocerebellar_Ataxia_Type_17 (TBP) |
| **Inhibitor of a transcription factor** | Holds a transcription factor inactive | `GO:0140416`, or the binding activity measured | Ectodermal_Dysplasia_and_Immunodeficiency_2 (NFKBIA) |
| **Regulatory DNA of a regulator gene** | The protein is intact; where, when or how much of it is made changes | See [Regulatory regions](#regulatory-regions) | Aniridia (PAX6 downstream region) |
| **A factor's binding site at another gene** | The factor and its gene are intact; the target gene is the one misregulated | The target gene's expression | ANKRD26-Related_Thrombocytopenia (RUNX1 and FLI1 sites) |

One gene can sit in several rows. CREBBP and EP300 are coactivators and
acetyltransferases; NOTCH1 is a receptor whose cleaved fragment is a
coactivator. Curate the function this disease breaks. AEBP1 is on the curated
list of human transcription factors, but the Ehlers-Danlos entry correctly
states collagen binding.

## What the entries do today

Counts are for genes typed `CAUSATIVE` with a germline lesion: 506 disease-gene
pairs, 346 genes, 378 entries. A gene with two roles is counted once, in the
first row that fits.

| Gene's role | Pairs | States that activity | Names no activity | Names only another activity | Gene not in the mechanism graph |
|---|---|---|---|---|---|
| Transcription factor | 338 | 155 (46%) | 131 (39%) | 20 (6%) | 32 (9%) |
| Coregulator | 92 | 21 (23%) | 43 (47%) | 20 (22%) | 8 (9%) |
| Chromatin regulator | 70 | 26 (37%) | 24 (34%) | 10 (14%) | 10 (14%) |
| General machinery or inhibitor | 6 | 2 | 1 | 3 | 0 |

How to read it:

- **These are leads, not errors.** "Names only another activity" is often
  right, as with AEBP1. Some coregulator rows rest only on an experimental GO
  annotation (28 of the 92) and may not be real coregulators.
- **A coactivator called a transcription factor is rare on its own node.** The
  only single-gene contradiction is SKI in Shprintzen-Goldberg_Syndrome, and
  there the entry (corepressor) may be right and the reference list wrong.
- **It happens when genes are lumped.** 36 entries have a node that puts
  genes with different roles, or with no regulator role, under one regulator
  activity. In
  MHC_Class_II_Deficiency one node gives CIITA, RFXANK, RFXAP and RFX5 both
  transcription factor and coactivator activity; only RFX5 is the former.
- **The same lesion is described in different ways.** Ten entries link SMARCB1
  loss to a mechanism. Three bind chromatin binding, one DNA binding, one
  remodeler activity, one chromatin binding plus coregulator activity, one
  chromatin binding plus an unrelated term, and three bind nothing.
- **The generic term is common.** 71 of the 155 use `GO:0003700`. For 36 of
  those, ai-gene-review's core function is the RNA polymerase II term or one of
  its children.

Somatic drivers (244 pairs) and untyped gene records (462 pairs) are in the
results files but not in the table. They mix in association signals and
tumour-specific questions.

## Proposed conventions

### The chain

State what the protein can no longer do before what the cell can no longer do:

```text
lesion  ->  regulator activity lost, gained or misplaced
        ->  target genes up or down
        ->  cell or tissue consequence  ->  phenotype
```

Sweeney-Cox_Syndrome and Langer_Mesomelic_Dysplasia already do this. Put the
target genes on the third node in `genes:` with a `modifier`, when a source
names them. If no source shows a target, say so in the node's description; do
not invent one.

Direction matters. Losing a repressor switches its targets **on**. In
Saethre-Chotzen_Syndrome, TWIST1 loss releases RUNX2, and that is the step to
draw.

### Transcription factors

1. Bind `GO:0000981` or a signed child, not `GO:0003700`, for a nuclear
   RNA polymerase II factor. Use a signed child only when the source shows the
   direction.
2. Add the DNA-binding term (for example `GO:0070888` E-box binding) when the
   source measured binding. Binding alone does not replace the activity term.
3. For a dominant-negative variant, give the interference its own node, as
   Sweeney-Cox_Syndrome does. Altered target choice is `DYSREGULATED`, not
   `DECREASED` (Barber-Say_Syndrome).

### Coactivators and corepressors

1. **Never bind `GO:0003700` or its children to a coregulator.**
2. **Name the transcription factor it works through**, in the description and,
   where a source shows it, in `genes:` on the target-gene node. A coactivator
   has no targets of its own. Without its partner the node explains nothing.
3. **If it is also an enzyme, state the activity that is lost.** Give recruitment
   and catalysis separate nodes when the evidence separates them.
   Atrichia_With_Papular_Lesions and Menke-Hennekam_Syndrome are the models.
   Rubinstein-Taybi_Syndrome names loss of acetyltransferase activity in the
   title of its node but binds no activity.
4. **In a complex, bind what the subunit does and record the complex** in
   `protein_complexes`. SMARCB1 is not the motor of SWI/SNF, so the remodeler
   activity belongs on a node about the complex. Nizon-Isidor_Syndrome shows
   the pattern for Mediator.
5. **Use the chromatin module only for chromatin.**
   `epigenetic_machinery_neurodevelopmental_dysregulation` already excludes
   sequence-specific transcription factors. The same applies to a coactivator
   that only bridges, such as MRTFA.

### Regulatory regions

The `noncoding-variant-impact` skill already covers how to record the variant,
region and target gene. What is missing is how the lesion meets the factor:

1. **Lesion node:** the altered DNA, with `affected_regions`. Do not attach the
   transcription factor as if its sequence were broken.
2. **Expression node:** the factor's gene with its `regulatory_category`
   (`LOE`, `mLOE` or `GOE`) and the tissue.
3. **Then one of two joins:**
    - Coding and regulatory lesions cause the **same disease**: both lead to one
      shared activity node. Aniridia is the model.
    - Only the regulatory lesion causes this disease: state the activity on the
      expression node. PAX3 in Preaxial_Digit_Brachydactyly-Webbed_Fingers is
      the model.

17 entries record such a lesion for a regulator gene in structured fields; 9 of
them state the factor's activity.

### Two special cases

- **Fusions:** the activity belongs to the fusion protein. Say which partner
  brings the DNA-binding domain and which brings the activating one. EWSR1 is
  not a transcription factor because EWSR1::FLI1 is.
- **Binding sites:** do not add the factor to `genetic:`. Name it in the
  description of the lesion node, as ANKRD26-Related_Thrombocytopenia does.

## Worked case: TWIST1

TWIST1 shows why lesion class has to be explicit. One gene gives different
diseases depending on whether its activity is reduced, blocked or increased.

| Entry | Lesion | Effect on the factor | What needs work |
|---|---|---|---|
| Saethre-Chotzen_Syndrome | Coding loss of function, or deletion of the gene | Less TWIST1 activity | Uses `GO:0003700`; has no transcription step; RUNX2 release is only in prose; **regulatory lesions are missing** |
| Sweeney-Cox_Syndrome | Substitution of Glu117 in the DNA-contacting region | Interferes with TWIST1 complexes | Model for the chain; only the generic `GO:0003700` needs refining |
| Auriculocondylar_Syndrome (ARCND4) | 430-kb duplication of regulatory DNA inside HDAC9 | TWIST1 and HDAC9 RNA increased in patient-derived cells | No `affected_regions`, `regulatory_target_gene` or node class; the TWIST1 expression node leads nowhere; typed `CAUSATIVE` although its own note says mediation is unproven |
| Barber-Say_Syndrome | TWIST2, the close relative | Altered choice of binding sites | Same small term change |
| Not yet an entry: TCF12-related craniosynostosis | The partner TWIST1 pairs with | Fewer TWIST1 partner complexes expected | Claimed in dismech#18740; bind TCF12 as a transcription factor, not a coactivator |

The missing piece in Saethre-Chotzen_Syndrome is well supported. TWIST1
enhancers and a CTCF site lie inside the neighbouring gene HDAC9. Structural
variants there are found in patients with craniosynostosis, and deleting the
enhancers or the CTCF site in mice lowers *Twist1* expression and reproduces the
*Twist1*<sup>+/-</sup> skull and digit changes
([Hirsch et al. 2022](https://doi.org/10.1101/gr.276196.121), PMID:35710300,
via PubMed). The entry should gain that route, joined to its existing TWIST1
node as in Aniridia. HDAC9 itself must not become the causal gene.

## Alignment with ai-gene-review

ai-gene-review says what the normal protein does; dismech says what goes wrong.
The two should use the same activity term for the same protein. The matching
page there is
[TRANSCRIPTION_FACTORS](https://github.com/ai4curation/ai-gene-review/blob/main/projects/TRANSCRIPTION_FACTORS.md).

**How a curator uses it.** Look up the gene's `core_functions` (on the dismech
gene page, or in the review), use that activity term unless your evidence
supports a narrower one, and give it a `modifier`. ai-gene-review content is
AI-generated: it helps choose a term and is never cited as evidence here.

Across the 506 germline pairs:

| Comparison | Pairs |
|---|---|
| Same term | 70 |
| dismech broader (mostly `GO:0003700`) | 64 |
| dismech narrower | 8 |
| Different terms | 19 |
| ai-gene-review has a core function, dismech states none | 123 |
| No core function in ai-gene-review | 172 |
| Gene not in the dismech mechanism graph, so not compared | 50 |

| Topic | ai-gene-review | dismech today | Proposal |
|---|---|---|---|
| Role of the protein | Core function activity, following the GO classes | Free choice per entry | Same term |
| Subunit of a complex | `contributes_to_molecular_function` plus `in_complex` | `protein_complexes`, no "contributes to" | Separate node for the complex; no schema change yet |
| Partner factor | Binding term, or the description | Usually prose | Named in `genes:` on the target-gene node |
| Direction | Positive or negative regulation process terms | `modifier` | Signed term for the normal role, `modifier` for the disease |

**Leads for ai-gene-review** (149 regulator genes, in 189 pairs, cause a germline
disease here and have no core function there; full list in `aigr_leads.tsv`):

- Transcription factors in three or more entries: HOXD13, NR5A1, PAX3, SOX3,
  THAP11, ZIC3. Coregulators and chromatin genes named on this page or in
  several entries: CITED2, KMT2D, MECP2, MYOCD, NIPBL, NR0B1, NSD1, SETD2,
  ZFPM2. Also TCF12, TWIST1's partner, which already causes
  Hypogonadotropic_Hypogonadism_26_With_Or_Without_Anosmia here.
- SKI: the curated human list calls it a transcription factor. Our
  Shprintzen-Goldberg_Syndrome entry treats it as a SMAD corepressor. It has no
  human review there.
- TP53: the review accepts many `GO:0000981` annotations, but its core function
  names only binding to regulatory DNA (`GO:0000976`).

## Decisions needed

| # | Question | Recommendation |
|---|---|---|
| A | Make `GO:0000981` the normal floor instead of `GO:0003700`? | Yes. It matches ai-gene-review and is true of nearly every human factor here. |
| B | Add a node class for transcription regulator activity? | Yes, as a minor version. Nodes that bind transcription factor activity carry 26 different classes today; the most common is binding and complex assembly (61 of 231). |
| C | Add a "contributes to" relation for complex subunits? | Not yet. Try the separate complex node on SWI/SNF and Mediator first. |
| D | Create a Mediator module? | Yes, after the SWI/SNF and Mediator entries use one pattern. The chromatin module does not fit subunits that only bridge. |
| E | Create one grouping for all transcription factor diseases? | No. They share a molecular role, not a disease mechanism. Group by pathway or tissue instead. |

B changes the schema, so it goes through `extend-schema`.

## Plan

- [x] Role table for causal regulator genes, and baseline audit
- [x] Proposed conventions and worked case
- [ ] Settle decisions A to E; move the agreed rules into the curation skills
- [ ] **Pilot 1, TWIST1:** Saethre-Chotzen_Syndrome and Auriculocondylar_Syndrome
- [ ] **Pilot 2, coactivators:** Rubinstein-Taybi_Syndrome and the split of
      MHC_Class_II_Deficiency by gene role
- [ ] **Pilot 3, one complex:** the ten SMARCB1 entries, to one pattern
- [ ] Regulatory lesions recorded only in prose (table below)
- [ ] Coregulator entries with no activity (43 pairs), then transcription
      factor entries with no activity (131 pairs)
- [ ] Genes missing from the mechanism graph (50 pairs)
- [ ] Re-run the audit after each batch

### Regulatory lesions to move out of prose

Found by a text search of entries whose causal gene is a transcription factor,
then read by hand. The search is not exhaustive.

| Entry | Factor | Regulatory lesion mentioned |
|---|---|---|
| Saethre-Chotzen_Syndrome | TWIST1 | None; missing from the entry |
| Auriculocondylar_Syndrome | TWIST1 | Duplication inside HDAC9 |
| Alveolar_Capillary_Dysplasia_with_Misalignment_of_Pulmonary_Veins | FOXF1 | Upstream lung enhancer deletions |
| 46_XY_complete_gonadal_dysgenesis | SOX9 | Testis enhancer deletions |
| 46_XX_Testicular_DSD | SOX9 | Enhancer duplications; has a node but no variant or region |
| Pancreatic_Agenesis | PTF1A | Distal enhancer variants |
| Coxopodopatellar_Syndrome | TBX4 | Lung enhancer variant in trans |
| Congenital_Hypomyelinating_Neuropathy | EGR2 | Homozygous myelin enhancer deletion |
| Langer_Mesomelic_Dysplasia | SHOX | Deletions of the flanking enhancers |
| Nail-patella_Syndrome | LMX1B | LARM enhancer variants |
| Posterior_Polymorphous_Corneal_Dystrophy | OVOL2, GRHL2 | Promoter and intronic variants causing ectopic expression |
| North_Carolina_Macular_Dystrophy | PRDM13, IRX1 | Regulatory variants and tandem duplications |
| Immunodeficiency_49 | BCL11B | Translocations separating the gene from its enhancers |
| RARB-related_syndromic_microphthalmia | RARB | Intronic regulatory variant |
| Hand-Foot-Genital_Syndrome | HOXA13 | Inversion breakpoint; suspected, expression not measured |
| ZIC1-Related_Craniosynostosis | ZIC1 | Inversion breakpoint downstream |
| Klippel-Feil_Syndrome | MEOX1 | Inversion breakpoint downstream |
| Potocki-Shaffer_Syndrome | ALX4 | Possible position effect |

## Files and how to re-run

In `projects/TRANSCRIPTIONAL_REGULATORS/`:

| File | Contents |
|---|---|
| `data/regulator_roles.tsv` | Role of each causal regulator gene and the source of that call |
| `data/go_terms.tsv` | GO terms used, with their role family |
| `data/MANIFEST.yaml` | Releases and commit the tables were built from |
| `results/pairs.tsv` | One row per disease-gene pair; the worklist |
| `results/cis_regulatory.tsv` | Regulatory lesions of regulator genes in structured fields |
| `results/aigr_leads.tsv` | Genes needing a review in ai-gene-review |
| `results/summary.yaml` | Every count quoted above |

```bash
# the whole knowledge base, about ten seconds, offline
uv run python projects/TRANSCRIPTIONAL_REGULATORS/audit.py
# one entry, printed only
uv run python projects/TRANSCRIPTIONAL_REGULATORS/audit.py kb/disorders/Aniridia.yaml
# rebuild the role table (network, plus an ai-gene-review checkout)
uv run python projects/TRANSCRIPTIONAL_REGULATORS/build_roles.py \
    --aigr ../ai-gene-review --obo go-basic.obo
```

A role comes from the gene's ai-gene-review core function, plus the curated list
of human DNA-binding transcription factors
([Lovering et al. 2021](https://doi.org/10.1016/j.bbagrm.2021.194765),
PMID:34673265, via PubMed). GO coregulator annotations are used only for a gene
with no review. For 41 causal genes, ai-gene-review finds no regulator role
although GO annotates one; most of those annotations are coregulator terms on
kinases, adhesion proteins and the like.

The transcription-step count looks two steps past the gene's node for a
transcription process term or the transcript-level node class. A step described
only in prose is not counted.
