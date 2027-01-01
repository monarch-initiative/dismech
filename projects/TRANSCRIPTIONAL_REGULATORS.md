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

**Where this stands (2027-01-01):** the rules are agreed and live in the
`transcriptional-regulators` skill. Five pilot entries follow them:
Saethre-Chotzen_Syndrome, Sweeney-Cox_Syndrome, Auriculocondylar_Syndrome,
MHC_Class_II_Deficiency and Rubinstein-Taybi_Syndrome. The other entries have not
been changed.

**What the audit found:** entries seldom give a gene the wrong kind of
regulatory function. They leave it out, or fold it into another claim.

- Of 338 pairs of a disease and a germline causal transcription factor, 155
  (46%) say that transcription factor activity is what is affected.
- For coactivators and corepressors it was 21 of 92 (23%).
- When the activity is stated, about half of the nodes (99 of 204) also carry
  another claim: the lesion itself, or a cell or tissue process.
- A partner protein has its own function recorded in at most 15 of 456 linked
  pairs.

These are the figures before the pilots. The tables below are current.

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

Counts are for genes typed `CAUSATIVE` with a germline lesion: 505 disease-gene
pairs, 346 genes, 377 entries. A gene with two roles is counted once, in the
first row that fits.

| Gene's role | Pairs | States that activity | Names no activity | Names only another activity | Gene not in the mechanism graph |
|---|---|---|---|---|---|
| Transcription factor | 337 | 155 (46%) | 130 (39%) | 20 (6%) | 32 (9%) |
| Coregulator | 92 | 23 (25%) | 41 (45%) | 20 (22%) | 8 (9%) |
| Chromatin regulator | 70 | 26 (37%) | 24 (34%) | 10 (14%) | 10 (14%) |
| General machinery or inhibitor | 6 | 2 | 1 | 3 | 0 |

How to read it:

- **These are leads, not errors.** "Names only another activity" is often
  right, as with AEBP1. Some coregulator rows rest only on an experimental GO
  annotation (28 of the 92) and may not be real coregulators.
- **A coactivator called a transcription factor is rare on its own node.** The
  only single-gene contradiction is SKI in Shprintzen-Goldberg_Syndrome, and
  there the entry (corepressor) may be right and the reference list wrong.
- **It happens when genes are lumped.** 35 entries have a node that puts
  genes with different roles, or with no regulator role, under one regulator
  activity. MHC_Class_II_Deficiency did this for CIITA, RFXANK, RFXAP and RFX5
  until the pilot split them; only RFX5 is a transcription factor.
- **Activity nodes are often bundled.** In 98 of the 206 pairs that state the
  activity, its node also carries something else: 50 are classed as the lesion and 52
  bind a process such as differentiation or morphogenesis.
- **Partners are usually prose.** At most 18 of 455 linked pairs have a nearby
  node for another regulator's function, and some of those are a second causal
  gene and not a partner.
- **The same lesion is described in different ways.** Ten entries link SMARCB1
  loss to a mechanism. Three bind chromatin binding, one DNA binding, one
  remodeler activity, one chromatin binding plus coregulator activity, one
  chromatin binding plus an unrelated term, and three bind nothing.
- **The generic term is common.** 70 of the 155 use `GO:0003700`. For 35 of
  those, ai-gene-review's core function is more specific, usually `GO:0000981`
  or one of its children.

Somatic drivers (244 pairs) and untyped gene records (462 pairs) are in the
results files but not in the table. They mix in association signals and
tumour-specific questions.

## Conventions

The skill `.claude/skills/transcriptional-regulators/SKILL.md` is the working
version. This section gives the reasons.

### One claim per node

State what the protein can no longer do before what the cell can no longer do,
and give each step its own node:

```text
lesion  ->  contact with DNA or partner lost   (when measured)
        ->  regulator activity lost, gained or misplaced
        ->  partner's function changed
        ->  target genes up or down
        ->  cell or tissue consequence  ->  phenotype
```

A joined node hides which step a phenotype or a drug attaches to. It also cannot
be given one node class. Leave out a step that no source supports and say so in
the description; do not invent one.

### Partners get their own node

A coactivator has no targets of its own, and a transcription factor that pairs
with or inhibits others changes what they do. So the partner's function is a
separate node: the partner in `genes:`, the partner's activity in
`molecular_functions:`, and a `modifier` for its direction.

- **The direction is often reversed.** Less TWIST1 means more RUNX2 activity.
- **Inhibiting a protein is not repressing its gene.** TWIST1 binds RUNX2 and
  holds the protein inactive ([Bialek et al. 2004](https://doi.org/10.1016/s1534-5807%2804%2900058-9),
  PMID:15030764, via PubMed), so the node is about RUNX2 activity and not RUNX2
  RNA.
- **The partner is usually normal.** In Rubinstein-Taybi_Syndrome CREB1 is
  intact and underpowered. The node says that, so nobody reads CREB1 as causal.

### Transcription factors

1. Bind `GO:0000981` or a signed child, not `GO:0003700`, for a nuclear
   RNA polymerase II factor. Use a signed child only when the source shows the
   direction.
2. Add the DNA-binding term (for example `GO:0070888` E-box binding) when the
   source measured binding. Binding alone does not replace the activity term.
3. For a dominant-negative variant, give the interference its own node, and the
   lost activity of the trapped partners another, as Sweeney-Cox_Syndrome does.
   Altered target choice is `DYSREGULATED`, not `DECREASED`
   (Barber-Say_Syndrome).

### Coactivators and corepressors

1. **Never bind `GO:0003700` or its children to a coregulator.**
2. **Give the transcription factor it works through its own node**, as above.
   When no source names one, say that in the description.
3. **If it is also an enzyme, state the activity that is lost.** Give recruitment
   and catalysis separate nodes when the evidence separates them.
   Rubinstein-Taybi_Syndrome, Atrichia_With_Papular_Lesions and
   Menke-Hennekam_Syndrome are the models.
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
      shared activity node. Aniridia and Saethre-Chotzen_Syndrome are the models.
    - Only the regulatory lesion causes this disease: state the activity on the
      expression node. PAX3 in Preaxial_Digit_Brachydactyly-Webbed_Fingers is
      the model.

If nobody measured the protein's activity, stop at the expression node, as
Auriculocondylar_Syndrome does.

19 entries record such a lesion for a regulator gene in structured fields; 10 of
them state the factor's activity.

### Two special cases

- **Fusions:** the activity belongs to the fusion protein. Say which partner
  brings the DNA-binding domain and which brings the activating one. EWSR1 is
  not a transcription factor because EWSR1::FLI1 is.
- **Binding sites:** do not add the factor to `genetic:`. Name it in the
  description of the lesion node, as ANKRD26-Related_Thrombocytopenia does.

## The pilots

| Entry | Mechanism nodes | What was joined before | Partner now recorded |
|---|---|---|---|
| Saethre-Chotzen_Syndrome | 7 to 17 | Lost copy, TWIST1 activity and osteoblast control in one node | TCF12 and TCF3; RUNX2; HAND2 |
| Sweeney-Cox_Syndrome | 5 to 9 | Lost DNA contact, trapping and its effect in one node | TCF3, TCF4, TCF12; ALX1, ALX4, MSX1, PRRX1 |
| Auriculocondylar_Syndrome | 18 | TWIST1 attached to a lesion that leaves it intact | None; TWIST1 protein activity was never measured |
| MHC_Class_II_Deficiency | 6 to 10 | Four genes with three roles in one node | CIITA, which cannot dock without RFX |
| Rubinstein-Taybi_Syndrome | 6 to 12 | Lost copy and lost enzyme activity in one node; coactivation only in prose | CREB1 and HSF2 |
| Rhabdoid_Tumor | 6 to 8 | Lost copy, SMARCB1 and the complex's remodelling in one node | SMARCA4, the motor whose activity it is |
| Atypical_Teratoid_Rhabdoid_Tumor | 4 to 6 | Nothing said about what SMARCB1 itself does | AP-1 (c-JUN), TEAD1 and ZIC2 |

### TWIST1: one gene, three diseases

| Entry | Lesion | Effect on the factor | How it is modelled |
|---|---|---|---|
| Saethre-Chotzen_Syndrome | One copy lost, or its enhancers deleted | Less TWIST1 activity | Both lesions meet at one activity node. TWIST1 then shifts from E-protein pairs to homodimers, frees RUNX2 and stops opposing HAND2 |
| Sweeney-Cox_Syndrome | Glu117 in the DNA-contacting region replaced | Altered TWIST1 traps its partners | Normal TWIST1 and its E-proteins both lose activity. Homeodomain factors then lose their shared sites in the face |
| Auriculocondylar_Syndrome (ARCND4) | 430-kb duplication of regulatory DNA inside HDAC9 | TWIST1 and HDAC9 RNA increased in patient-derived cells | Stops at the RNA; no source links the extra TWIST1 to the cell defects |

**Sweeney-Cox is the informative contrast.** Saethre-Chotzen mainly affects the
coronal suture, with milder changes to the eyelids and digits. Sweeney-Cox
severely affects the eyelids, nose and forehead. Work in human neural crest
cells suggests why: TWIST1 holds open the DNA sites that face-specific
homeodomain factors share with it, and ALX4 leaves those sites within an hour of
TWIST1 removal
([Kim et al. 2024](https://doi.org/10.1016/j.cell.2023.12.032), PMID:38262408,
via PubMed). Two steps are still inferred and are marked provisional in the
entry: nobody has tested DNA binding by a human Glu117 protein, or measured
E-protein activity in cells carrying one.

**Saethre-Chotzen gained its regulatory route.** TWIST1 enhancers and a CTCF
site lie inside the neighbouring gene HDAC9. Structural variants there are found
in patients with craniosynostosis, and deleting the elements in mice lowers
*Twist1* expression and reproduces the skull and digit changes
([Hirsch et al. 2022](https://doi.org/10.1101/gr.276196.121), PMID:35710300,
via PubMed). HDAC9 itself is not recorded as causal.

**Related entries.** Barber-Say_Syndrome (TWIST2) still uses `GO:0003700`.
TCF12-related craniosynostosis is claimed in dismech#18740; TCF12 is a
transcription factor and not a coactivator, and the TCF12 partner node in
Saethre-Chotzen_Syndrome shows where it joins.

### A subunit is not its complex: the ten SMARCB1 entries

SMARCB1 causes ten entries, and before this pass they described it in six different ways: the
complex's ATP-dependent remodelling activity (`GO:0140658`), chromatin binding, DNA binding,
coregulator activity, combinations of those, and in four entries nothing at all. The reason the
first of those is wrong is in ai-gene-review: SMARCB1 is a **noncatalytic** subunit, so the
review records `GO:0140658` for it as `contributes_to_molecular_function` and its own activity as
`GO:0031491` nucleosome binding. Its C-terminal basic helix grips the nucleosome acidic patch, and
that grip is what brings the complex up to full strength
([Valencia et al. 2019](https://doi.org/10.1016/j.cell.2019.10.044), PMID:31759698, via PubMed;
[Phelan et al. 1999](https://doi.org/10.1016/s1097-2765%2800%2980315-9), PMID:10078207).

So every SMARCB1 node now states nucleosome binding, and only a node about the **complex** states
remodelling, with SMARCA4 named there as the motor. Two entries, Rhabdoid_Tumor and
Atypical_Teratoid_Rhabdoid_Tumor, were split into the full chain; the other six gained the binding
and the reason, without re-parenting edges that the uncited-edge baseline grandfathers.

**The entries also disagreed with each other.** Rhabdoid_Tumor said the lesion "disables the core
BAF/SWI-SNF ATP-dependent chromatin-remodeling complex", while Rhabdoid_Tumor_Predisposition_Syndrome_1
said, correctly and with a citation, that the complex still assembles without SMARCB1 and that what
suffers is where it goes. One lesion, two entries, opposite claims. The complex node now carries the
second reading in both.

**The partner rule applies to a chromatin regulator too.** In AT/RT, AP-1 (c-JUN), TEAD1 and ZIC2
have intact genes and cannot hold their enhancers without SMARCB1-containing SWI/SNF
([Nesvick et al. 2025](https://doi.org/10.1093/neuonc/noaf081), PMID:40121526, via PubMed).
That fact was already quoted twice in the entry, on the lesion node and on a chromatin node; it now
has a node about the partners, which is where a reader looks for it.

Coffin_Siris_Syndrome still lumps ten BAF genes of four different roles under one node. It is a
BAFopathy and the lump is arguable, so it was left alone; Chordoma, Schwannoma, Neurofibromatosis and
Ossifying_Fibromyxoid_Tumor carry SMARCB1 as a minor or composite gene and were also left.

### Coactivators: what the partner nodes show

- **MHC_Class_II_Deficiency:** the four genes end in the same silent promoters by
  different routes. CIITA loss removes the activator. RFX loss leaves CIITA
  normal but with nowhere to dock, because its recruitment depends on several
  bound factors at once
  ([Masternak et al. 2000](https://pmc.ncbi.nlm.nih.gov/articles/PMC316580/), PMID:10809673,
  via PubMed).
- **Rubinstein-Taybi_Syndrome:** enzyme and coactivator roles have separate
  nodes because they have been separated experimentally. In *Cbp*<sup>+/-</sup>
  mice, raising either CREB-dependent expression or histone acetylation improves
  memory-related plasticity
  ([Alarcón et al. 2004](https://doi.org/10.1016/j.neuron.2004.05.021),
  PMID:15207239, via PubMed). The malformations stay on the dosage node, since
  no source says which role they depend on.

## Alignment with ai-gene-review

ai-gene-review says what the normal protein does; dismech says what goes wrong.
The two should use the same activity term for the same protein. The matching
page there is
[TRANSCRIPTION_FACTORS](https://github.com/ai4curation/ai-gene-review/blob/main/projects/TRANSCRIPTION_FACTORS.md).

**How a curator uses it.** Look up the gene's `core_functions` (on the dismech
gene page, or in the review), use that activity term unless your evidence
supports a narrower one, and give it a `modifier`. ai-gene-review content is
AI-generated: it helps choose a term and is never cited as evidence here.

Across the 505 germline pairs:

| Comparison | Pairs |
|---|---|
| Same term | 73 |
| dismech broader (mostly `GO:0003700`) | 63 |
| dismech narrower | 8 |
| Different terms | 19 |
| ai-gene-review has a core function, dismech states none | 120 |
| No core function in ai-gene-review | 172 |
| Gene not in the dismech mechanism graph, so not compared | 50 |

| Topic | Gene review | Module there | dismech |
|---|---|---|---|
| Role of the protein | `core_functions` activity | `function.term` of the annoton | The same term on the regulator's node |
| **Partner factor** | `substrates` of the coregulator, as UniProtKB | `function.targets` | Its own node, with the partner's activity |
| Target genes of a transcription factor | Not recorded | `function.targets` | `genes:` on the RNA node |
| Subunit of a complex | `contributes_to_molecular_function` and `in_complex` | Complex-level annoton | Separate node for the complex; no schema change yet |
| Direction | Positive or negative regulation process terms | Edge type | Signed term for the normal role, `modifier` for the disease |

**Partners were missing there too.** None of the 152 human core functions for a
coactivator or corepressor listed the transcription factor it works through.
Six now do: CIITA, RFXANK and RFXAP (RFX5), CREBBP (CREB1, ALX1), EP300 (STAT3,
HIF1A) and MRTFA (SRF). In modules, 7 of 71 coregulator activities name a target.
No module covers the RFX and CIITA step or TWIST1, so those dismech chains have no
counterpart to compare with yet.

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

## Decisions

| # | Question | Outcome |
|---|---|---|
| A | Make `GO:0000981` the normal floor instead of `GO:0003700`? | **Agreed.** It matches ai-gene-review and is true of nearly every human factor here. |
| B | Add a node class for transcription regulator activity? | **Agreed and added** in node-class tree v1.2. Nodes that bind a transcription factor activity carried 26 different classes; the most common was binding and complex assembly (61 of 231). |
| C | Add a "contributes to" relation for complex subunits? | Open; suggest not yet. The separate complex node was tried on SWI/SNF and works: the subunit node states `GO:0031491` and the complex node states `GO:0140658` with its motor, which is what `contributes_to_molecular_function` says in ai-gene-review without a new relation. Mediator is still untried. |
| D | Create a Mediator module? | Open; suggest yes, after the SWI/SNF and Mediator entries use one pattern. The chromatin module does not fit subunits that only bridge. |
| E | Create one grouping for all transcription factor diseases? | Open; suggest no. They share a molecular role, not a disease mechanism. Group by pathway or tissue instead. |

## Plan

- [x] Role table for causal regulator genes, and baseline audit
- [x] Proposed conventions and worked case
- [x] Decisions A and B settled; agreed rules moved into a skill
- [x] **Pilot 1, TWIST1:** Saethre-Chotzen_Syndrome, Sweeney-Cox_Syndrome and
      Auriculocondylar_Syndrome
- [x] **Pilot 2, coactivators:** Rubinstein-Taybi_Syndrome and
      MHC_Class_II_Deficiency
- [x] Partner recorded in ai-gene-review for the pilot coactivators
- [ ] Settle decisions C to E (C now has the SWI/SNF result behind it)
- [x] **Pilot 3, one complex:** the ten SMARCB1 entries, to one pattern (six changed, four left with reasons)
- [ ] Split the remaining bundled activity nodes (98 pairs;
      `activity_node_also_states` in `pairs.tsv`)
- [ ] Partner nodes for the remaining coactivator and corepressor entries
- [ ] Regulatory lesions recorded only in prose (table below)
- [ ] Coregulator entries with no activity (41 pairs), then transcription
      factor entries with no activity (130 pairs)
- [ ] Genes missing from the mechanism graph (50 pairs)
- [ ] Re-run the audit after each batch

### Regulatory lesions to move out of prose

Found by a text search of entries whose causal gene is a transcription factor,
then read by hand. The search is not exhaustive.

| Entry | Factor | Regulatory lesion mentioned |
|---|---|---|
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

Three limits of the counts:

- A regulator, partner or transcription step counts only if it is bound in
  structured fields within three steps of the gene's node. Prose is not counted.
- "Partner function" means a nearby node states a regulator activity or its DNA
  contact for a different gene. That gene can be a second cause of the disease,
  so the figure is an upper bound.
- "Bundled" looks at node class and process terms. It misses a node that joins
  two claims only in its name.
- A **binding** term does not count as stating the role's activity, which is right
  for a transcription factor and wrong for a noncatalytic subunit. So correcting
  the ten SMARCB1 entries moved most of them from "states that activity" or "names
  only another activity" to the latter: SMARCB1's own function is nucleosome
  binding, and the remodelling activity now sits on a node about the complex,
  which carries SMARCA4 rather than SMARCB1. Read those rows against the entries,
  not as a regression.
