# Hand-read sample of 20 entries (issue #22095, step 2)

- Drawn on: 2026-12-23
- Seed: `22095` -- re-drawing with the same seed and the same corpus gives the same entries
- Drawn from a pool of 1197 entries

**Stratified, not proportional.** #22095 asks for a spread across the reference-count bands, so each kind-and-band stratum is drawn from in turn until the sample is full. That over-represents the small strata on purpose -- 17 entries cite ten or more references and a proportional draw would miss them -- which means the raw ratio of outcomes across these 20 entries is **not** a corpus estimate. Read it per stratum, and reweight with the pool sizes below if a corpus figure is wanted.

Within a stratum the order is a stable hash of the file path, as `just next-stubs` spreads within a priority band: there is no ranking here, and ordering by reference count would read as one.

For each reference below, record one of: **promote** (a model of this disease, with a node it bears on), **leave** (animal work that is not a model of this disease), or **regrade** (the `evidence_source` or `quote_role` is what is wrong). Nothing in the report decides which.

## Strata

| Kind | Band | Pool | Drawn |
|---|---|---|---|
| comorbidities | 1 | 3 | 2 |
| comorbidities | 2-4 | 1 | 1 |
| disorders | 1 | 532 | 3 |
| disorders | 2-4 | 440 | 2 |
| disorders | 5-9 | 78 | 2 |
| disorders | 10+ | 15 | 2 |
| modules | 1 | 57 | 2 |
| modules | 2-4 | 55 | 2 |
| modules | 5-9 | 14 | 2 |
| modules | 10+ | 2 | 2 |

## The sample

| Entry | Kind | Band | Refs | Clades | File |
|---|---|---|---|---|---|
| com_Alzheimer_Disease__Cancer | comorbidities | 1 | 1 | mammal | `kb/comorbidities/com_Alzheimer_Disease__Cancer.yaml` |
| com_Major_Depressive_Disorder__Vitiligo | comorbidities | 1 | 1 | mammal | `kb/comorbidities/com_Major_Depressive_Disorder__Vitiligo.yaml` |
| com_Malignant_Melanoma__Disseminated_Intravascular_Coagulation | comorbidities | 2-4 | 2 | -- | `kb/comorbidities/com_Malignant_Melanoma__Disseminated_Intravascular_Coagulation.yaml` |
| Bladder Urothelial Carcinoma | disorders | 1 | 1 | mammal | `kb/disorders/Bladder_Urothelial_Carcinoma.yaml` |
| FG Syndrome 1 | disorders | 1 | 1 | mammal | `kb/disorders/FG_Syndrome_1.yaml` |
| Human Papillomavirus Infection | disorders | 1 | 1 | mammal | `kb/disorders/Human_Papillomavirus_Infection.yaml` |
| Hemophagocytic Lymphohistiocytosis | disorders | 10+ | 10 | mammal | `kb/disorders/Hemophagocytic_Lymphohistiocytosis.yaml` |
| Rett Syndrome | disorders | 10+ | 11 | mammal | `kb/disorders/Rett_Syndrome.yaml` |
| Brunner Syndrome | disorders | 2-4 | 3 | mammal | `kb/disorders/Brunner_Syndrome.yaml` |
| Congenital Adrenal Hyperplasia | disorders | 2-4 | 2 | fish, mammal | `kb/disorders/Congenital_Adrenal_Hyperplasia.yaml` |
| Leptospirosis | disorders | 5-9 | 8 | mammal | `kb/disorders/Leptospirosis.yaml` |
| RARB-related syndromic microphthalmia | disorders | 5-9 | 6 | fish, mammal | `kb/disorders/RARB-related_syndromic_microphthalmia.yaml` |
| Activating Invasion and Metastasis Module | modules | 1 | 1 | mammal | `kb/modules/invasion_and_metastasis.yaml` |
| Pancreatic Lipid Maldigestion Module | modules | 1 | 1 | mammal | `kb/modules/pancreatic_lipid_maldigestion.yaml` |
| Blood-Brain Barrier Breakdown Module | modules | 10+ | 12 | mammal | `kb/modules/blood_brain_barrier_breakdown.yaml` |
| Sarcolemmal Fragility and Myofiber Necrosis Module | modules | 10+ | 15 | mammal | `kb/modules/sarcolemmal_fragility_myofiber_necrosis.yaml` |
| Ciliopathy Cilium Dysfunction Module | modules | 2-4 | 2 | mammal | `kb/modules/ciliopathy_dysfunction.yaml` |
| Thrombospondin Type-1 Repeat O-Glycosylation Quality Control | modules | 2-4 | 3 | mammal | `kb/modules/tsr_o_glycosylation_quality_control.yaml` |
| CMP-Sialic Acid Supply Deficiency Module | modules | 5-9 | 8 | fish, mammal | `kb/modules/cmp_sialic_acid_supply_deficiency.yaml` |
| Mu-Opioid Receptor Agonism Module | modules | 5-9 | 5 | mammal | `kb/modules/mu_opioid_receptor_agonism.yaml` |

## References to read

### com_Alzheimer_Disease__Cancer

`kb/comorbidities/com_Alzheimer_Disease__Cancer.yaml`

| Reference | Items | Sections | MeSH animal descriptors |
|---|---|---|---|
| PMID:20739545 | 1 | hypotheses | Cricetinae; Mice; Mice, Transgenic; Animals; Disease Models, Animal |

### com_Major_Depressive_Disorder__Vitiligo

`kb/comorbidities/com_Major_Depressive_Disorder__Vitiligo.yaml`

| Reference | Items | Sections | MeSH animal descriptors |
|---|---|---|---|
| PMID:21835346 | 1 | hypotheses | Mice; Mice, Inbred C57BL; Mice, Knockout; Animals; Disease Models, Animal |

### com_Malignant_Melanoma__Disseminated_Intravascular_Coagulation

`kb/comorbidities/com_Malignant_Melanoma__Disseminated_Intravascular_Coagulation.yaml`

| Reference | Items | Sections | MeSH animal descriptors |
|---|---|---|---|
| PMID:21800005 | 1 | hypotheses | (not_mesh_indexed) |
| PMID:9518049 | 1 | hypotheses | (not_mesh_indexed) |

### Bladder Urothelial Carcinoma

`kb/disorders/Bladder_Urothelial_Carcinoma.yaml`

| Reference | Items | Sections | MeSH animal descriptors |
|---|---|---|---|
| PMID:21388952 | 5 | genetic, histopathology, pathophysiology | Mice; Mice, Transgenic; Animals |

### FG Syndrome 1

`kb/disorders/FG_Syndrome_1.yaml`

| Reference | Items | Sections | MeSH animal descriptors |
|---|---|---|---|
| PMID:20630950 | 1 | pathophysiology | Mice; Animals |

### Human Papillomavirus Infection

`kb/disorders/Human_Papillomavirus_Infection.yaml`

| Reference | Items | Sections | MeSH animal descriptors |
|---|---|---|---|
| PMID:11812998 | 1 | treatments | Mice; Mice, Mutant Strains; Animals |

### Hemophagocytic Lymphohistiocytosis

`kb/disorders/Hemophagocytic_Lymphohistiocytosis.yaml`

| Reference | Items | Sections | MeSH animal descriptors |
|---|---|---|---|
| PMID:15069016 | 9 | pathophysiology | Mice; Mice, Inbred C57BL; Mice, Knockout; Animals; Disease Models, Animal |
| PMID:21624938 | 3 | pathophysiology, phenotypes | Cricetinae; Mice; Mice, Inbred C57BL; Mice, Transgenic; Animals |
| PMID:23660960 | 4 | pathophysiology | Mice; Mice, Inbred C57BL; Animals |
| PMID:24259502 | 2 | treatments | Mice; Mice, Knockout; Animals; Disease Models, Animal |
| PMID:25523759 | 2 | treatments | Mice; Mice, Transgenic; Animals; Disease Models, Animal |
| PMID:26825707 | 7 | pathophysiology, treatments | Mice; Mice, Inbred C57BL; Mice, Knockout; Animals; Disease Models, Animal |
| PMID:27559680 | 1 | biochemical | Mice, Inbred C57BL; Animals; Disease Models, Animal |
| PMID:29296930 | 2 | treatments | (not_mesh_indexed) |
| PMID:31400073 | 2 | discussions | Mice; Mice, Inbred C57BL; Animals; Disease Models, Animal |
| PMID:32530039 | 2 | pathophysiology, treatments | Mice; Mice, Inbred C57BL; Animals; Disease Models, Animal |

### Rett Syndrome

`kb/disorders/Rett_Syndrome.yaml`

| Reference | Items | Sections | MeSH animal descriptors |
|---|---|---|---|
| PMID:18511691 | 2 | pathophysiology | Mice; Mice, Inbred C57BL; Animals; Disease Models, Animal |
| PMID:20188665 | 2 | mechanistic_hypotheses, pathophysiology | Mice; Mice, Inbred C57BL; Mice, Knockout; Animals |
| PMID:22174313 | 1 | pathophysiology | Mice; Mice, Inbred C57BL; Mice, Knockout; Mice, Mutant Strains; Animals; Disease Models, Animal |
| PMID:23816600 | 1 | pathophysiology | Mice; Animals; Disease Models, Animal |
| PMID:24009314 | 1 | mechanistic_hypotheses | Mice; Mice, Transgenic; Animals; Disease Models, Animal |
| PMID:24285883 | 1 | pathophysiology | Mice; Animals |
| PMID:25870282 | 1 | mechanistic_hypotheses | Mice; Mice, Transgenic; Animals; Disease Models, Animal |
| PMID:26507912 | 2 | pathophysiology | Mice; Animals |
| PMID:27288453 | 1 | discussions | Mice; Animals; Disease Models, Animal |
| PMID:41296873 | 1 | pathophysiology | Mice; Animals |
| PMID:42431354 | 2 | treatments | Mice; Mice, Inbred C57BL; Mice, Knockout; Animals; Disease Models, Animal |

### Brunner Syndrome

`kb/disorders/Brunner_Syndrome.yaml`

| Reference | Items | Sections | MeSH animal descriptors |
|---|---|---|---|
| PMID:18418249 | 1 | discussions | Mice; Mice, Knockout; Animals; Disease Models, Animal |
| PMID:21832987 | 2 | discussions, pathophysiology | Mice; Mice, 129 Strain; Mice, Knockout; Mice, Neurologic Mutants; Animals; Disease Models, Animal |
| PMID:7792602 | 4 | discussions, pathophysiology | Mice; Mice, Inbred C3H; Mice, Transgenic; Animals; Disease Models, Animal |

### Congenital Adrenal Hyperplasia

`kb/disorders/Congenital_Adrenal_Hyperplasia.yaml`

| Reference | Items | Sections | MeSH animal descriptors |
|---|---|---|---|
| PMID:28938470 | 1 | biochemical | Zebrafish; Animals |
| PMID:38791102 | 2 | biochemical, pathophysiology | Mice; Animals; Disease Models, Animal |

### Leptospirosis

`kb/disorders/Leptospirosis.yaml`

| Reference | Items | Sections | MeSH animal descriptors |
|---|---|---|---|
| DOI:10.1128/mbio.01906-24 | 1 | treatments | (not_mesh_indexed) |
| DOI:10.3389/fmicb.2023.1199660 | 1 | infectious_agent | (not_mesh_indexed) |
| GEO:GSE53818 | 1 | datasets | (not_mesh_indexed) |
| PMID:17044471 | 1 | pathophysiology | (not_mesh_indexed) |
| PMID:24277745 | 1 | pathophysiology | (not_mesh_indexed) |
| PMID:34495971 | 4 | agent_life_cycle | Rats; Animals |
| PMID:41499635 | 1 | pathophysiology | Mice; Mice, Inbred C57BL; Mice, Knockout; Animals |
| PMID:41634022 | 3 | pathophysiology | Mice; Animals |

### RARB-related syndromic microphthalmia

`kb/disorders/RARB-related_syndromic_microphthalmia.yaml`

| Reference | Items | Sections | MeSH animal descriptors |
|---|---|---|---|
| PMID:18539269 | 2 | pathophysiology | Mice; Mice, Inbred C57BL; Animals |
| PMID:31816153 | 1 | pathophysiology | Zebrafish; Animals |
| PMID:7607068 | 2 | mechanistic_hypotheses, pathophysiology | Mice; Mice, Mutant Strains; Animals |
| PMID:7923367 | 1 | pathophysiology | Mice; Mice, Knockout; Animals |
| PMID:9272952 | 1 | pathophysiology | Rats; Rats, Mutant Strains; Rats, Sprague-Dawley; Animals |
| PMID:9541199 | 1 | pathophysiology | Mice; Mice, Mutant Strains; Animals |

### Activating Invasion and Metastasis Module

`kb/modules/invasion_and_metastasis.yaml`

| Reference | Items | Sections | MeSH animal descriptors |
|---|---|---|---|
| PMID:22094253 | 1 | pathophysiology | Mice; Mice, Inbred C57BL; Animals |

### Pancreatic Lipid Maldigestion Module

`kb/modules/pancreatic_lipid_maldigestion.yaml`

| Reference | Items | Sections | MeSH animal descriptors |
|---|---|---|---|
| PMID:12915407 | 1 | pathophysiology | Mice; Mice, Inbred C57BL; Mice, Transgenic; Animals |

### Blood-Brain Barrier Breakdown Module

`kb/modules/blood_brain_barrier_breakdown.yaml`

| Reference | Items | Sections | MeSH animal descriptors |
|---|---|---|---|
| PMID:11567062 | 2 | pathophysiology | Mice; Mice, Knockout; Animals; Disease Models, Animal |
| PMID:12743111 | 1 | pathophysiology | Mice; Mice, Knockout; Animals |
| PMID:15208268 | 1 | pathophysiology | Mice; Mice, Knockout; Animals; Disease Models, Animal |
| PMID:16850029 | 3 | pathophysiology | Rats; Rats, Inbred SHR; Animals |
| PMID:17121744 | 1 | pathophysiology | Rats; Rats, Wistar; Animals; Disease Models, Animal |
| PMID:17124188 | 1 | pathophysiology | Rats; Rats, Sprague-Dawley; Animals |
| PMID:18987969 | 1 | pathophysiology | Mice; Mice, Inbred ICR; Animals |
| PMID:20944627 | 2 | pathophysiology | Mice; Mice, Inbred C57BL; Mice, Knockout; Animals |
| PMID:23187627 | 2 | pathophysiology | Mice; Mice, Inbred C57BL; Animals |
| PMID:24746419 | 2 | pathophysiology | Mice; Mice, Inbred C57BL; Mice, Transgenic; Animals |
| PMID:24771110 | 1 | pathophysiology | Mice; Mice, Inbred C57BL; Mice, Knockout; Animals |
| PMID:32919030 | 1 | pathophysiology | Rats; Rats, Sprague-Dawley; Animals |

### Sarcolemmal Fragility and Myofiber Necrosis Module

`kb/modules/sarcolemmal_fragility_myofiber_necrosis.yaml`

| Reference | Items | Sections | MeSH animal descriptors |
|---|---|---|---|
| DOI:10.1126/sciadv.adi2767 | 1 | pathophysiology | (not_mesh_indexed) |
| PMID:11875496 | 1 | treatments | Mice; Mice, Inbred mdx; Mice, Transgenic; Animals |
| PMID:12354790 | 1 | pathophysiology | Mice; Mice, Inbred mdx; Mice, Transgenic; Animals |
| PMID:12736685 | 2 | pathophysiology | Mice; Mice, Knockout; Animals |
| PMID:18345011 | 2 | pathophysiology | Mice; Mice, Inbred C57BL; Mice, Inbred mdx; Mice, Knockout; Animals |
| PMID:19864620 | 2 | pathophysiology | Mice; Mice, Knockout; Animals |
| PMID:20081842 | 1 | pathophysiology | Mice; Mice, Inbred BALB C; Animals |
| PMID:20637615 | 1 | treatments | Mice; Mice, Inbred mdx; Animals |
| PMID:21118895 | 1 | pathophysiology | Mice; Mice, Inbred C57BL; Mice, Inbred mdx; Animals |
| PMID:21145579 | 1 | pathophysiology | Mice; Mice, Inbred mdx; Animals; Disease Models, Animal |
| PMID:22045730 | 1 | pathophysiology | Mice; Mice, Inbred C57BL; Mice, Inbred mdx; Animals; Disease Models, Animal |
| PMID:26088163 | 1 | pathophysiology | Animals; Disease Models, Animal |
| PMID:35939054 | 1 | pathophysiology | Mice; Mice, Inbred mdx; Animals; Disease Models, Animal |
| PMID:8475120 | 2 | pathophysiology | Mice; Mice, Inbred C57BL; Mice, Mutant Strains; Animals |
| PMID:9334342 | 1 | pathophysiology | Mice; Mice, Inbred mdx; Mice, Mutant Strains; Mice, Transgenic; Animals |

### Ciliopathy Cilium Dysfunction Module

`kb/modules/ciliopathy_dysfunction.yaml`

| Reference | Items | Sections | MeSH animal descriptors |
|---|---|---|---|
| PMID:21071598 | 2 | pathophysiology | Mice; Mice, Knockout; Rats; Rats, Sprague-Dawley; Animals |
| PMID:26966880 | 1 | pathophysiology | Mice; Animals; Disease Models, Animal |

### Thrombospondin Type-1 Repeat O-Glycosylation Quality Control

`kb/modules/tsr_o_glycosylation_quality_control.yaml`

| Reference | Items | Sections | MeSH animal descriptors |
|---|---|---|---|
| PMID:31600785 | 1 | pathophysiology | Mice; Mice, Inbred C57BL; Mice, Knockout; Animals; Disease Models, Animal |
| PMID:35167946 | 2 | discussions, pathophysiology | Mice; Animals |
| PMID:36721988 | 1 | discussions | Mice; Animals |

### CMP-Sialic Acid Supply Deficiency Module

`kb/modules/cmp_sialic_acid_supply_deficiency.yaml`

| Reference | Items | Sections | MeSH animal descriptors |
|---|---|---|---|
| PMID:11929971 | 1 | pathophysiology | Mice; Animals |
| PMID:17549255 | 4 | discussions, pathophysiology, treatments | Mice; Mice, Inbred C57BL; Mice, Mutant Strains; Mice, Transgenic; Animals; Disease Models, Animal |
| PMID:22745475 | 4 | discussions, pathophysiology | Mice; Mice, Inbred C57BL; Animals |
| PMID:23122659 | 1 | treatments | Mice; Mice, Transgenic; Animals |
| PMID:27213289 | 3 | pathophysiology, treatments | Zebrafish; Animals |
| PMID:32303557 | 3 | discussions, pathophysiology | (no_animal_mesh) |
| PMID:38000033 | 1 | pathophysiology | Mice; Animals |
| PMID:41417753 | 1 | pathophysiology | Mice; Mice, Transgenic; Animals; Disease Models, Animal |

### Mu-Opioid Receptor Agonism Module

`kb/modules/mu_opioid_receptor_agonism.yaml`

| Reference | Items | Sections | MeSH animal descriptors |
|---|---|---|---|
| PMID:21273414 | 2 | pathophysiology | Rats; Rats, Sprague-Dawley; Animals |
| PMID:32052419 | 1 | mechanistic_hypotheses | Mice; Animals |
| PMID:32854452 | 1 | mechanistic_hypotheses | Mice; Mice, Knockout; Animals |
| PMID:35471232 | 1 | pathophysiology | Rats; Animals |
| PMID:37364996 | 1 | pathophysiology | Mice; Mice, Knockout; Animals |
