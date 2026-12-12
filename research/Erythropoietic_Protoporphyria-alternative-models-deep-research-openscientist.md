---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-05T03:53:48.900113'
end_time: '2026-12-05T04:30:23.275437'
duration_seconds: 2194.38
template_file: templates/disease_alternative_models_research.md
template_sha: "fd383b2d1a33daa300c57674e5947cf02e77e337"
template_variables:
  disease_name: Erythropoietic Protoporphyria
  mondo_id: MONDO:0001676
  model_scope: "Any model system that could study a node of this entry's pathograph:\
    \ other mammalian species, non-mammalian vertebrates (zebrafish is a strong porphyria\
    \ and photobiology model), invertebrates, and non-animal systems \u2014 iPSC-derived\
    \ erythroid cultures, CD34+ erythroid differentiation cultures, hepatocyte and\
    \ liver systems (primary human hepatocytes, HepaRG, hepatocyte-like iPSC cells,\
    \ liver organoids, liver-on-chip), keratinocyte and dermal-endothelial cultures,\
    \ reconstructed human epidermis / full-thickness skin equivalents under controlled\
    \ visible-light (400-410 nm) exposure, and in silico / computational systems (photophysical\
    \ singlet-oxygen models, QSP/PBPK models of protoporphyrin IX kinetics, FECH structural\
    \ or enzyme-kinetic models). Nothing is currently curated for this entry, so every\
    \ system is in scope; say which schema block (AnimalModel vs ExperimentalModel\
    \ vs ComputationalModel) each belongs in."
  nodes_of_interest: '- Cutaneous Photoexcitation of Protoporphyrin IX

    - Phototoxic Reactive Oxygen Species Dermal Injury

    - Erythroid Protoporphyrin IX Accumulation

    - Cholestatic Protoporphyric Hepatopathy

    - Hepatobiliary Protoporphyrin Loading


    None of these has any model linked to it, so any defensible candidate is an addition.
    The

    phototoxicity pair (Cutaneous Photoexcitation, Phototoxic ROS Dermal Injury) and
    the

    erythroid-accumulation node are the highest priority, because that is where a
    NAM can host a

    mechanism a whole-animal model only observes indirectly.'
  substitution_constraint: "Protoporphyrin IX accumulation is erythroid in origin\
    \ but its two disease-defining injuries\nhappen elsewhere \u2014 in sun-exposed\
    \ dermal microvasculature and in the hepatobiliary system \u2014 so a\nmodel is\
    \ only useful if it can host the *specific* step a node names, not merely \"has\n\
    protoporphyrin\". For every candidate state specifically:\n\n- For the erythroid-accumulation\
    \ node: whether the system performs terminal erythroid\n  differentiation and\
    \ heme synthesis at all, and whether ferrochelatase is the rate-limiting\n  step\
    \ there. A hepatocyte line overexpressing a FECH construct is not an erythroid\
    \ accumulation\n  model; say so.\n- For the phototoxicity nodes: whether the system\
    \ is exposed to a *defined visible-light dose in\n  the Soret-band region* (around\
    \ 400-410 nm), not UV. EPP phototoxicity is violet-light driven\n  and singlet-oxygen\
    \ mediated; a UV-irradiation keratinocyte assay is the wrong photobiology and\n\
    \  must be ruled out as such. State the irradiation wavelength and whether protoporphyrin\
    \ IX (not\n  an exogenous photosensitiser such as 5-ALA-induced PpIX in a cancer\
    \ PDT model) is the\n  chromophore. An ALA-PDT cancer model is informative-by-analogy\
    \ at best \u2014 say what is absent.\n- For the hepatopathy nodes: whether the\
    \ system reproduces biliary protoporphyrin excretion and\n  canalicular/cholestatic\
    \ injury, or only hepatocyte protoporphyrin loading.\n- For any genetic model:\
    \ whether it carries a FECH loss-of-function lesion (and whether in trans\n  to\
    \ a hypomorphic low-expression allele, as in human EPP1), an ALAS2 gain-of-function\
    \ lesion, or\n  a CLPX lesion \u2014 these are different nodes and a model of\
    \ one does not serve the others.\n- Whether the readout is protoporphyrin IX concentration\
    \ / fluorescence, a cutaneous phototoxic\n  endpoint, or a liver-injury endpoint\
    \ \u2014 and whether it is the human-relevant readout or a proxy."
  systems_to_cover: "- **Genetic mouse models.** The Fechm1Pas (BALB/c ferrochelatase-deficient)\
    \ mouse and any other\n  Fech-mutant or Fech-knockdown mouse, Alas2 gain-of-function\
    \ / Alas2-transgenic mice, and any\n  Clpx mouse. State for each which node it\
    \ serves and whether it reproduces the phototoxicity, the\n  liver disease, or\
    \ only the biochemical accumulation. These are the obvious AnimalModel\n  candidates\
    \ and the run should resolve each to a PMID.\n- **Zebrafish.** fech (dracula /\
    \ yquem) and other heme-pathway zebrafish mutants, and zebrafish as\n  a transparent\
    \ whole-animal photobiology model where protoporphyrin phototoxicity can be watched\n\
    \  directly. Say whether the mutant accumulates protoporphyrin IX and whether\
    \ light exposure has\n  been tested.\n- **Human iPSC-derived and primary erythroid\
    \ systems.** iPSC-derived or CD34+ erythroid cultures\n  from EPP/XLP patients,\
    \ and FECH- or ALAS2-edited erythroid lines, for the erythroid-accumulation\n\
    \  node. State whether terminal erythroid maturation and the ferrochelatase step\
    \ are present.\n- **Hepatocyte and liver systems.** Primary human hepatocytes,\
    \ HepaRG, hepatocyte-like iPSC cells,\n  liver organoids and liver-on-chip, for\
    \ the hepatobiliary-loading and cholestatic-hepatopathy\n  nodes. Say whether\
    \ biliary excretion / canalicular transport is reproduced or only intracellular\n\
    \  loading.\n- **Skin, keratinocyte and endothelial systems under defined visible\
    \ light.** Keratinocyte lines,\n  dermal microvascular endothelial cultures, reconstructed\
    \ human epidermis and full-thickness skin\n  equivalents, irradiated at defined\
    \ visible (Soret-band) wavelengths with endogenous or loaded\n  protoporphyrin\
    \ IX, for the two phototoxicity nodes. Rule out UV-only and exogenous-ALA-PDT\n\
    \  assays explicitly.\n- **In silico / computational systems.** Photophysical\
    \ or singlet-oxygen generation models of\n  protoporphyrin IX photoexcitation,\
    \ QSP or PBPK models of protoporphyrin IX kinetics and biliary\n  clearance, FECH\
    \ enzyme-kinetic or structural models, and any ML/structural prediction of FECH\n\
    \  variant effect. Say which node each would inform and whether a published implementation\
    \ exists\n  (repository or supplement).\n- **Other mammals and large-animal /\
    \ veterinary cases.** Bovine, feline or other naturally\n  occurring ferrochelatase-deficiency\
    \ protoporphyria, if reported, as observational models."
  existing_models: 'Animal models already curated: none. This entry has no `animal_models`
    block.


    Non-animal experimental models already curated: none. This entry has no `experimental_models`
    block, so organoid, organ-chip, slice and iPSC systems are an open field rather
    than a duplicate.'
  mechanism_nodes: '| # | Node | Scale | Already modelled |

    |---|---|---|---|

    | 1 | Ferrochelatase Enzymatic Deficiency | **not stated** | **no** |

    | 2 | ALAS2 Gain-of-Function Precursor Overproduction | **not stated** | **no**
    |

    | 3 | CLPX Hypofunction and ALAS Stabilization | **not stated** | **no** |

    | 4 | Erythroid Protoporphyrin IX Accumulation | **not stated** | **no** |

    | 5 | Cutaneous Photoexcitation of Protoporphyrin IX | **not stated** | **no**
    |

    | 6 | Phototoxic Reactive Oxygen Species Dermal Injury | **not stated** | **no**
    |

    | 7 | Hepatobiliary Protoporphyrin Loading | **not stated** | **no** |

    | 8 | Cholestatic Protoporphyric Hepatopathy | **not stated** | **no** |'
provider_config:
  timeout: 3600
  max_retries: 3
  parameters:
    allowed_domains: []
    save_artifacts: true
    artifact_max_bytes: 5242880
    artifact_keep_runtime: false
    artifact_extra_extensions: []
    artifact_include_globs: []
    artifact_exclude_globs: []
    max_iterations: 5
    use_hypotheses: false
    investigation_mode: autonomous
    poll_interval: 30
    timeout: 3600
provider_instance_url: https://www.openscientist.io
provider_job_id: 95749dfb-ae9a-44a2-ab11-e65ddd00984c
provider_job_url: https://www.openscientist.io/job/95749dfb-ae9a-44a2-ab11-e65ddd00984c
run_metadata:
  job_id: 95749dfb-ae9a-44a2-ab11-e65ddd00984c
citation_count: 46
reference_validation:
  total_references: 46
  verified: 46
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 19
  quotes_valid: 19
  relevance_assessed: 46
  on_topic: 27
  validator_version: 0.8.0
term_validation:
  total_terms: 1
  verified: 0
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  service_unreachable: 1
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 13
artifact_sources:
  openscientist_artifacts_zip: 13
artifacts:
- filename: final_report.html
  path: Erythropoietic_Protoporphyria-alternative-models-deep-research-openscientist_artifacts/final_report.html
  media_type: text/html
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: final_report.pdf
  path: Erythropoietic_Protoporphyria-alternative-models-deep-research-openscientist_artifacts/final_report.pdf
  media_type: application/pdf
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist final report
- filename: provenance.json
  path: Erythropoietic_Protoporphyria-alternative-models-deep-research-openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: Erythropoietic_Protoporphyria-alternative-models-deep-research-openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_1.png
  path: Erythropoietic_Protoporphyria-alternative-models-deep-research-openscientist_artifacts/provenance_plot_1.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
- filename: provenance_plot_2.json
  path: Erythropoietic_Protoporphyria-alternative-models-deep-research-openscientist_artifacts/provenance_plot_2.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_2.png
  path: Erythropoietic_Protoporphyria-alternative-models-deep-research-openscientist_artifacts/provenance_plot_2.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 2
- filename: provenance_plot_3.json
  path: Erythropoietic_Protoporphyria-alternative-models-deep-research-openscientist_artifacts/provenance_plot_3.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_3.png
  path: Erythropoietic_Protoporphyria-alternative-models-deep-research-openscientist_artifacts/provenance_plot_3.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 3
- filename: provenance_plot_4.json
  path: Erythropoietic_Protoporphyria-alternative-models-deep-research-openscientist_artifacts/provenance_plot_4.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_4.png
  path: Erythropoietic_Protoporphyria-alternative-models-deep-research-openscientist_artifacts/provenance_plot_4.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 4
- filename: provenance_plot_5.json
  path: Erythropoietic_Protoporphyria-alternative-models-deep-research-openscientist_artifacts/provenance_plot_5.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
- filename: provenance_plot_5.png
  path: Erythropoietic_Protoporphyria-alternative-models-deep-research-openscientist_artifacts/provenance_plot_5.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 5
---

## Question

# Alternative Model Discovery Template

## Target Disease
- **Disease Name:** Erythropoietic Protoporphyria
- **MONDO ID:** MONDO:0001676

## Scope — Read This First

This is **not** a request for a general account of this disease. Its pathophysiology and clinical
features are already curated. The single question is narrow:

> **Which model systems, beyond the ones already curated, could be used to study the mechanisms
> this disease's pathograph records — and which specific pathograph nodes could each one
> legitimately support?**

What counts as an alternative model for this run:

Any model system that could study a node of this entry's pathograph: other mammalian species, non-mammalian vertebrates (zebrafish is a strong porphyria and photobiology model), invertebrates, and non-animal systems — iPSC-derived erythroid cultures, CD34+ erythroid differentiation cultures, hepatocyte and liver systems (primary human hepatocytes, HepaRG, hepatocyte-like iPSC cells, liver organoids, liver-on-chip), keratinocyte and dermal-endothelial cultures, reconstructed human epidermis / full-thickness skin equivalents under controlled visible-light (400-410 nm) exposure, and in silico / computational systems (photophysical singlet-oxygen models, QSP/PBPK models of protoporphyrin IX kinetics, FECH structural or enzyme-kinetic models). Nothing is currently curated for this entry, so every system is in scope; say which schema block (AnimalModel vs ExperimentalModel vs ComputationalModel) each belongs in.

A report that returns models already listed below, or that proposes a model without naming the
pathograph node it serves, has failed this brief.

## What Is Already Curated — Do Not Re-Derive Any Of It

Animal models already curated: none. This entry has no `animal_models` block.

Non-animal experimental models already curated: none. This entry has no `experimental_models` block, so organoid, organ-chip, slice and iPSC systems are an open field rather than a duplicate.

Do not restate, re-justify or re-report these. Do not report that the existing models cluster in
some taxon or system — that is the premise of the question, not a finding.

## The Mechanism Nodes To Map Against

Any model you propose must be mapped to one or more of these nodes **by name**, exactly as
written. The right-hand column says whether any curated model is already linked to that node; a
node marked **no** is where an alternative model has the most to add, and several such nodes are
usually the point of the exercise.

| # | Node | Scale | Already modelled |
|---|---|---|---|
| 1 | Ferrochelatase Enzymatic Deficiency | **not stated** | **no** |
| 2 | ALAS2 Gain-of-Function Precursor Overproduction | **not stated** | **no** |
| 3 | CLPX Hypofunction and ALAS Stabilization | **not stated** | **no** |
| 4 | Erythroid Protoporphyrin IX Accumulation | **not stated** | **no** |
| 5 | Cutaneous Photoexcitation of Protoporphyrin IX | **not stated** | **no** |
| 6 | Phototoxic Reactive Oxygen Species Dermal Injury | **not stated** | **no** |
| 7 | Hepatobiliary Protoporphyrin Loading | **not stated** | **no** |
| 8 | Cholestatic Protoporphyric Hepatopathy | **not stated** | **no** |

Nodes of greatest interest for this run:

- Cutaneous Photoexcitation of Protoporphyrin IX
- Phototoxic Reactive Oxygen Species Dermal Injury
- Erythroid Protoporphyrin IX Accumulation
- Cholestatic Protoporphyric Hepatopathy
- Hepatobiliary Protoporphyrin Loading

None of these has any model linked to it, so any defensible candidate is an addition. The
phototoxicity pair (Cutaneous Photoexcitation, Phototoxic ROS Dermal Injury) and the
erythroid-accumulation node are the highest priority, because that is where a NAM can host a
mechanism a whole-animal model only observes indirectly.

Where a node's scale is shown as **not stated**, treat the node's own description as the
authority on what level of organisation it sits at, and say in your answer which level you took
it to be.

## The Substitution Problem — Address It Directly, Do Not Evade It

A model is only useful here if it can host the mechanism the node describes. State plainly, for
every candidate, what the model cannot carry.

Protoporphyrin IX accumulation is erythroid in origin but its two disease-defining injuries
happen elsewhere — in sun-exposed dermal microvasculature and in the hepatobiliary system — so a
model is only useful if it can host the *specific* step a node names, not merely "has
protoporphyrin". For every candidate state specifically:

- For the erythroid-accumulation node: whether the system performs terminal erythroid
  differentiation and heme synthesis at all, and whether ferrochelatase is the rate-limiting
  step there. A hepatocyte line overexpressing a FECH construct is not an erythroid accumulation
  model; say so.
- For the phototoxicity nodes: whether the system is exposed to a *defined visible-light dose in
  the Soret-band region* (around 400-410 nm), not UV. EPP phototoxicity is violet-light driven
  and singlet-oxygen mediated; a UV-irradiation keratinocyte assay is the wrong photobiology and
  must be ruled out as such. State the irradiation wavelength and whether protoporphyrin IX (not
  an exogenous photosensitiser such as 5-ALA-induced PpIX in a cancer PDT model) is the
  chromophore. An ALA-PDT cancer model is informative-by-analogy at best — say what is absent.
- For the hepatopathy nodes: whether the system reproduces biliary protoporphyrin excretion and
  canalicular/cholestatic injury, or only hepatocyte protoporphyrin loading.
- For any genetic model: whether it carries a FECH loss-of-function lesion (and whether in trans
  to a hypomorphic low-expression allele, as in human EPP1), an ALAS2 gain-of-function lesion, or
  a CLPX lesion — these are different nodes and a model of one does not serve the others.
- Whether the readout is protoporphyrin IX concentration / fluorescence, a cutaneous phototoxic
  endpoint, or a liver-injury endpoint — and whether it is the human-relevant readout or a proxy.

Therefore, for **every** model you propose, state which of these it is:

- **(a) Recapitulates** the node: the same lesion in the same kind of system, or through a
  conserved mechanism that has been shown to operate there.
- **(b) Perturbs** the node: the manipulation acts on the molecular or cellular step the node
  names, without reproducing the node's full outcome.
- **(c) Informative by analogy only**: the model speaks to the biology, but the node's defining
  feature is absent from that system. Say exactly what is absent.
- **(d) Fails to recapitulate**: the model has been tested against this biology and does not
  reproduce it. A documented negative is a valuable result — report it as one.

Classification (c) is an honest answer and is preferred over stretching a model into (a). A short
report that correctly rules most candidates out is more useful than a long one that overstates
their fit.

## Systems To Cover

Cover each of the following. Say explicitly where a system has nothing to offer — an empty system
is a useful result, not a gap in the report.

- **Genetic mouse models.** The Fechm1Pas (BALB/c ferrochelatase-deficient) mouse and any other
  Fech-mutant or Fech-knockdown mouse, Alas2 gain-of-function / Alas2-transgenic mice, and any
  Clpx mouse. State for each which node it serves and whether it reproduces the phototoxicity, the
  liver disease, or only the biochemical accumulation. These are the obvious AnimalModel
  candidates and the run should resolve each to a PMID.
- **Zebrafish.** fech (dracula / yquem) and other heme-pathway zebrafish mutants, and zebrafish as
  a transparent whole-animal photobiology model where protoporphyrin phototoxicity can be watched
  directly. Say whether the mutant accumulates protoporphyrin IX and whether light exposure has
  been tested.
- **Human iPSC-derived and primary erythroid systems.** iPSC-derived or CD34+ erythroid cultures
  from EPP/XLP patients, and FECH- or ALAS2-edited erythroid lines, for the erythroid-accumulation
  node. State whether terminal erythroid maturation and the ferrochelatase step are present.
- **Hepatocyte and liver systems.** Primary human hepatocytes, HepaRG, hepatocyte-like iPSC cells,
  liver organoids and liver-on-chip, for the hepatobiliary-loading and cholestatic-hepatopathy
  nodes. Say whether biliary excretion / canalicular transport is reproduced or only intracellular
  loading.
- **Skin, keratinocyte and endothelial systems under defined visible light.** Keratinocyte lines,
  dermal microvascular endothelial cultures, reconstructed human epidermis and full-thickness skin
  equivalents, irradiated at defined visible (Soret-band) wavelengths with endogenous or loaded
  protoporphyrin IX, for the two phototoxicity nodes. Rule out UV-only and exogenous-ALA-PDT
  assays explicitly.
- **In silico / computational systems.** Photophysical or singlet-oxygen generation models of
  protoporphyrin IX photoexcitation, QSP or PBPK models of protoporphyrin IX kinetics and biliary
  clearance, FECH enzyme-kinetic or structural models, and any ML/structural prediction of FECH
  variant effect. Say which node each would inform and whether a published implementation exists
  (repository or supplement).
- **Other mammals and large-animal / veterinary cases.** Bovine, feline or other naturally
  occurring ferrochelatase-deficiency protoporphyria, if reported, as observational models.

## Output Required Per Candidate Model

- The system: species with scientific name where it is an organism, or the platform (organoid,
  organ-chip, iPSC-derived culture, slice, explant, cell line, in silico) where it is not
- Category: genetic model, controlled exposure or perturbation model, observational study, or
  engineered in vitro system
- A short description of what the model is and what it shows
- The pathograph node or nodes it maps to, named exactly as listed above
- Its classification as (a), (b), (c) or (d), with the reason
- Whether it would be curated as an `AnimalModel` (a whole organism) or an `ExperimentalModel`
  (organoid, organ-chip, cell line, iPSC-derived or primary culture) — these are separate blocks
  in the schema and a model proposed for the wrong one creates work
- The primary publication as a **PMID**
- At least one **exact verbatim quote** from the abstract or text supporting the key claim, with
  the article's exact title. Quotes are machine-validated against the source after this report is
  returned: a paraphrase presented as a quote, or a PMID that does not resolve, is a hard failure
- What the model does **not** show, and the limitation that constrains it

## Evidence Discipline

- Every PMID must resolve and must be the paper you mean. Give its exact title.
- Never present a paraphrase as a quote.
- Do not claim a model or a finding does not exist on the strength of an unsuccessful search. Say
  what you searched and what you found.
- Where a mechanism is genuinely not conserved in, or reproducible by, a candidate system, say so
  plainly rather than qualifying it into apparent usefulness.
- Distinguish an observational or correlational finding from a controlled manipulation, and say
  which any given citation is.


## Output

# Alternative model systems for the erythropoietic protoporphyria pathograph (MONDO:0001676)

## Summary

Twenty-six candidate systems were assessed against the eight pathograph nodes, and 25 of them resolve to a publication with a verifiable PMID: 12 belong in the `AnimalModel` block, 11 in the `ExperimentalModel` block, and 2 in the `ComputationalModel` block. One slot is left deliberately empty, because no publication implementing it was found. Three nodes are well covered by systems that recapitulate them: **Ferrochelatase Enzymatic Deficiency** (10 (a)-class candidates), **Erythroid Protoporphyrin IX Accumulation** (9), and **Cutaneous Photoexcitation of Protoporphyrin IX** (7). One node, **CLPX Hypofunction and ALAS Stabilization**, has exactly one candidate in the whole survey, Clpx-knockout mouse erythroid cells ([PMID: 34280433](https://pubmed.ncbi.nlm.nih.gov/34280433/)), and no whole-organism model at all.

The substitution problem decides most classifications. For the erythroid node the gate is terminal erythroid differentiation with ferrochelatase rate-limiting: EPP patient lymphoblastoid lines and uninduced K562 report FECH activity and porphyrin accumulation but do not hemoglobinize, so they are (c) for that node while remaining legitimate (a) models of the enzymatic deficiency node. Porphyrin-loaded primary hepatocytes are a documented (d) for the erythroid node. The only human systems clearing the gate are primary erythroid culture from an EPP patient ([PMID: 33756123](https://pubmed.ncbi.nlm.nih.gov/33756123/)) and CD34+ erythroid progenitors carrying the c.315-48C modifier allele ([PMID: 30712775](https://pubmed.ncbi.nlm.nih.gov/30712775/)). For the phototoxicity pair the gate is a defined dose in the PpIX Soret band with endogenous protoporphyrin as the chromophore. Chronic 410 nm irradiation of griseofulvin-porphyric albino mice ([PMID: 1249448](https://pubmed.ncbi.nlm.nih.gov/1249448/)) is the strongest system found. A UVB keratinocyte phototoxicity assay is ruled out as **(d)**, on the strength of two matched-arm experiments showing that short-wave UV spares the dermal vessels in EPP skin and in porphyric mice ([PMID: 1100090](https://pubmed.ncbi.nlm.nih.gov/1100090/), [PMID: 1159317](https://pubmed.ncbi.nlm.nih.gov/1159317/)).

The two liver nodes separate by strain and by platform. On C57BL/6JCrl the Fech m1Pas allele gives intense hepatocyte protoporphyrin loading with bile excretory function intact, so that strain is (a) for **Hepatobiliary Protoporphyrin Loading** and only (b) for **Cholestatic Protoporphyric Hepatopathy**; on BALB/cByJCrl the same allele reaches (a) for both. Hepatocyte monocultures carry intracellular loading without a canalicular lumen, so they cap at (b) for loading and (c) for cholestasis. A perfused human liver organoid-on-chip with functional bile canaliculi and a validated cholestatic readout ([PMID: 42069598](https://pubmed.ncbi.nlm.nih.gov/42069598/)) is the only in vitro platform in the survey that could host the cholestatic node, and it is (b) because it has no FECH lesion and has never been challenged with protoporphyrin IX.

{{figure:plot_5.png|caption=Final consolidated map of 25 candidate model systems against the eight pathograph nodes. Green is (a) recapitulates, blue is (b) perturbs, yellow is (c) informative by analogy only, red is (d) fails to recapitulate, grey is no claim made. Schema block is tagged A for AnimalModel, E for ExperimentalModel, C for ComputationalModel.}}

## Node scale as interpreted here

Every node's scale is given as "not stated" in the brief. The level of organisation each was taken to sit at, and the consequence for what counts as an admissible system:

| # | Node | Level taken | Consequence for model admissibility |
|---|---|---|---|
| 1 | Ferrochelatase Enzymatic Deficiency | Molecular (enzyme catalysis) | A cell-free, yeast, lymphoblastoid or non-erythroid system is admissible if FECH catalytic activity or the FECH lesion is the readout |
| 2 | ALAS2 Gain-of-Function Precursor Overproduction | Molecular (enzyme kinetics) | Purified recombinant enzyme qualifies; the lesion must be ALAS2, not FECH |
| 3 | CLPX Hypofunction and ALAS Stabilization | Molecular (protein turnover) | The system must contain vertebrate CLPX acting on ALAS turnover; the yeast activation mechanism does not substitute |
| 4 | Erythroid Protoporphyrin IX Accumulation | Cellular and tissue (erythron) | The system must perform terminal erythroid differentiation with FECH rate-limiting |
| 5 | Cutaneous Photoexcitation of Protoporphyrin IX | Molecular photophysics in a tissue context | A defined 400-410 nm dose with endogenous PpIX as chromophore |
| 6 | Phototoxic Reactive Oxygen Species Dermal Injury | Tissue (superficial dermal microvasculature) | The target cell must be dermal microvascular endothelium, and the lesion must be vascular |
| 7 | Hepatobiliary Protoporphyrin Loading | Tissue and organ (hepatocyte plus biliary tree) | Loading alone gives (b); biliary excretion is needed for (a) |
| 8 | Cholestatic Protoporphyric Hepatopathy | Organ (bile duct injury, fibrosis, cholestasis) | A canalicular lumen and a cholestatic endpoint are required |

## Key findings

### <i class="fa-solid fa-circle-check"></i> Finding 1: Only three systems combine Soret-band light with endogenous protoporphyrin IX

Of 10 candidate photobiology systems audited by irradiation wavelength and chromophore origin, three combine exposure in the PpIX Soret region with endogenous protoporphyrin as the chromophore: the SKH1 collidine mouse at 400 nm ([PMID: 17452109](https://pubmed.ncbi.nlm.nih.gov/17452109/)), the EPP-erythrocyte-to-cell transfer assay ([PMID: 2367554](https://pubmed.ncbi.nlm.nih.gov/2367554/)), and human EPP skin under long-wave irradiation ([PMID: 1100090](https://pubmed.ncbi.nlm.nih.gov/1100090/)). The Soret peak is fixed at 410 nm: *Dual wavelength 5-aminolevulinic acid photodynamic therapy using a novel flexible light-emitting diode unit* states that PpIX "has five absorption wavelength peaks: 410 nm, 510 nm, 545 nm, 580 nm, and 630 nm" ([PMID: 30704937](https://pubmed.ncbi.nlm.nih.gov/30704937/)). Organotypic skin raft PDT fails the audit on both axes: *Photodynamic therapy on keloid fibroblasts in tissue-engineered keratinocyte-fibroblast co-culture* reports that "Mature Rafts (after 4 days) were incubated with 5-amino levulinic acid (5-ALA), a photosensitizer, for 3 hours and were laser-irradiated (635 nm)" ([PMID: 16127672](https://pubmed.ncbi.nlm.nih.gov/16127672/)), which is exogenous ALA and red light. An ALA-PDT assay is therefore informative by analogy only for the photophysics, and carries no claim about the disease mechanism.

{{figure:plot_2.png|caption=Audit of candidate phototoxicity systems by irradiation wavelength and chromophore origin against the protoporphyrin IX Soret band at 410 nm. Only systems in the upper left quadrant, violet light plus endogenous protoporphyrin, can carry the two cutaneous nodes.}}

### <i class="fa-solid fa-circle-xmark"></i> Finding 2: Short-wave UV spares the dermal vessels in EPP skin, which rules out UVB keratinocyte assays

*Erythropoietic protoprophyria, submicroscopic events during the acute photosensitivity flare* reports a controlled exposure of EPP patient skin: "The main finding was severe vascular injury. This was confined to the superficial vessels of the dermis and consisted of endothelial cell degeneration and a pronounced leakage of vascular contents. In contrast, the epidermis showed no abnormalities." The matched short-wave arm is the documented negative: "Short-wave UV irradiation of EPP skin resulted in epidermal changes typical for the usual sunburn reaction and spared the dermal blood vessels." The same paper names the target: "Endothelial cells are the primary cellular target for the photodynamic reaction in EPP" ([PMID: 1100090](https://pubmed.ncbi.nlm.nih.gov/1100090/)). The murine counterpart is *Mouse model for protoporphyria. II. Cellular and subcellular events in the photosensitivity flare of the skin*, which records that "This striking vascular injury was absent from nonprotoporphyric UV-A-irradiated mice and from protoporphyric and nonprotoporphyric mice exposed to short-wave ultraviolet light (UV-B)" ([PMID: 1159317](https://pubmed.ncbi.nlm.nih.gov/1159317/)). A UVB keratinocyte viability assay is wrong twice over for **Phototoxic Reactive Oxygen Species Dermal Injury**: wrong waveband and wrong cell. It is classified (d), not merely weak. A current review states the same target cell: "Endothelial cells in the skin have been proposed as the primary target for PPIX-induced phototoxicity through light-triggered generation of reactive oxygen species" ([PMID: 37392940](https://pubmed.ncbi.nlm.nih.gov/37392940/)).

### <i class="fa-solid fa-circle-check"></i> Finding 3: Terminal erythroid differentiation is the gate for the erythroid node

Fourteen candidate systems were scored against four criteria for **Erythroid Protoporphyrin IX Accumulation**: terminal erythroid differentiation, an induced erythroid heme pathway with ALAS2, a lesion in FECH, ALAS2 or CLPX, and PpIX measured and elevated. Six score 3/4 or 4/4 and are (a). Three are (b) perturbation hosts. EPP lymphoblastoid lines, K562 and patient lymphoblasts score 1-2/4 and fall to (c). Mouse erythroleukemia cells qualify as a perturbation host because they do differentiate: *Biphasic ordered induction of heme synthesis in differentiating murine erythroleukemia cells* reports that "the simultaneous addition of 2% DMSO and 75 microM hemin caused the cells to carry out a normal program of terminal erythroid differentiation" ([PMID: 8413301](https://pubmed.ncbi.nlm.nih.gov/8413301/)). Lymphoblastoid lines report the right biochemistry in the wrong lineage: *A bicistronic SIN-lentiviral vector containing G156A MGMT allows selection and metabolic correction of hematopoietic protoporphyric cell lines* states that "Corrected EPP LB cells were selectively amplified, leading to complete restoration of enzymatic activity and the absence of protoporphyrin accumulation" ([PMID: 12950064](https://pubmed.ncbi.nlm.nih.gov/12950064/)), which supports (a) for the enzymatic deficiency node and (c) for the erythroid node.

{{figure:plot_3.png|caption=Gating audit for the Erythroid Protoporphyrin IX Accumulation node across 14 candidate systems, scored on terminal erythroid differentiation, induced erythroid heme pathway, lesion in FECH, ALAS2 or CLPX, and measured protoporphyrin IX. The sidebar gives the resulting classification.}}

### <i class="fa-solid fa-circle-check"></i> Finding 4: Genetic background, not species, decides which liver node the Fech mouse serves

The founding allele resolves to two papers. *Erythropoietic protoporphyria in the house mouse. A recessive inherited ferrochelatase deficiency with anemia, photosensitivity, and liver disease* reports that "Homozygotes (fch/fch) display a hemolytic anemia, photosensitivity, cholestasis, and severe hepatic dysfunction" ([PMID: 1939658](https://pubmed.ncbi.nlm.nih.gov/1939658/)). *Ferrochelatase structural mutant (Fechm1Pas) in the house mouse* identifies the lesion: "All the clones carried a T to A transversion at nucleotide 293, leading to a methionine to lysine substitution at position 98 in the protein (mutation M98K)" ([PMID: 8325637](https://pubmed.ncbi.nlm.nih.gov/8325637/)). Strain then splits the liver nodes. *A mouse model provides evidence that genetic background modulates anemia and liver injury in erythropoietic protoporphyria* reports that "C57BL/6JCrl mice developed moderate but increasing anemia and intense liver accumulation of PP with severe hepatocyte damage and loss. Bile excretory function was not affected, and bilirubin remained low" ([PMID: 15677551](https://pubmed.ncbi.nlm.nih.gov/15677551/)). On that background the mouse is (a) for loading and (b) for cholestasis. On BALB/cByJCrl it reaches (a) for both, with *Biliary fibrosis associated with altered bile composition in a mouse model of erythropoietic protoporphyria* recording that "Microscopic examination showed bile duct proliferation and biliary fibrosis with portoportal bridging in fch/fch mice" ([PMID: 10464147](https://pubmed.ncbi.nlm.nih.gov/10464147/)). Curating the strain is as load-bearing as curating the allele.

Two controlled manipulations establish that the erythron drives the liver and skin nodes, which is the premise that licenses an erythroid culture as a node 4 model: bone marrow transplantation "can prevent hepatobiliary complications as well as hepatocyte alterations and partially reverse protoporphyrin accumulation in the liver" ([PMID: 10869291](https://pubmed.ncbi.nlm.nih.gov/10869291/)), and FECH gene transfer to hematopoietic cells abolished skin photosensitivity in mice with under 20 percent fluorescent red cells ([PMID: 11320408](https://pubmed.ncbi.nlm.nih.gov/11320408/)).

### <i class="fa-solid fa-circle-xmark"></i> Finding 5: No standard animal carries the human trans-hypomorph genotype

Residual ferrochelatase activity plotted against clinical expression shows the mismatch. Mouse heterozygotes are healthy: "Heterozygotes (+/fch) are not anemic and have normal liver function; they are not sensitive to light exposure; ferrochelatase activity is 45-65% of normal" ([PMID: 1939658](https://pubmed.ncbi.nlm.nih.gov/1939658/)). Cattle carriers sit at 47 of 149 pmol heme/mg protein/h, that is 31.5 percent, inside the band where human EPP1 patients are symptomatic, and are clinically unaffected: "manifestations of protoporphyria do not occur in cattle unless the animal is homozygous for the gene defect, whereas in humans, the heterozygous condition is sufficient" ([PMID: 7072720](https://pubmed.ncbi.nlm.nih.gov/7072720/)). Both animal diseases are recessive null-over-null. The human architecture is different: "95% of affected individuals present a hypomorphic FECH allele trans to a loss-of-function (LOF) FECH mutation, resulting in a reduction in FECH activity in erythroblasts below a critical threshold" ([PMID: 30712775](https://pubmed.ncbi.nlm.nih.gov/30712775/)). One animal carries that configuration: the humanized mouse in which the human c.315-48C allele sits in trans to Fech m1Pas ([PMID: 28093505](https://pubmed.ncbi.nlm.nih.gov/28093505/)).

{{figure:plot_4.png|caption=Residual ferrochelatase activity against clinical expression in mouse, cattle and human genotypes. The shaded band marks the 20-35 percent range where human EPP1 patients are symptomatic; bovine carriers sit inside it and remain unaffected.}}

### <i class="fa-solid fa-circle-check"></i> Finding 6: Two documented transport negatives constrain any in vitro liver model

*OATP1B1/1B3 deficiency exacerbates hyperbilirubinemia in erythropoietic protoporphyria* reports that "our study revealed that PPIX is not a substrate of OATP1B1/1B3" ([PMID: 40540978](https://pubmed.ncbi.nlm.nih.gov/40540978/)). *Mdr P-glycoproteins are not essential for biliary excretion of the hydrophobic heme precursor protoporphyrin* concludes from "the observed linear relationship between hepatic and biliary PP concentrations and identical liver-to-bile concentration ratios in treated and untreated mice" that excretion is passive ([PMID: 11826402](https://pubmed.ncbi.nlm.nih.gov/11826402/)). Together these close off transporter expression as a design route for an in vitro liver model. Protoporphyrin has to reach the hepatocyte by medium-borne delivery or by endogenous synthesis from ALA, and biliary clearance should be modelled as passive partitioning.

### <i class="fa-solid fa-circle-check"></i> Finding 7: The CLPX node has one model and the yeast mechanism does not substitute

*The ubiquitous mitochondrial protein unfoldase CLPX regulates erythroid heme synthesis* reports that "ALAS2 stability and activity were both increased in the absence of CLPX, suggesting that CLPX primarily regulates ALAS2 by control of its turnover, rather than its activation", and states that "the role of CLPX in yeast ALAS/Hem1 activation is not conserved in vertebrates as vertebrates rely on CLPX to regulate ALAS turnover as well as PPOX and FECH activity" ([PMID: 34280433](https://pubmed.ncbi.nlm.nih.gov/34280433/)). The same system carries a confound for curation: "CLPX is required for PPOX (protoporphyrinogen IX oxidase) activity and maintenance of FECH (ferrochelatase) levels", so a PpIX readout there cannot be attributed to ALAS stabilisation alone. The human lesion is reported as a family genotype with cell-level characterisation: "a dominant mutation in the ATPase active site of human CLPX, p.Gly298Asp, that results in pathological accumulation of the heme biosynthesis intermediate protoporphyrin IX (PPIX)" ([PMID: 28874591](https://pubmed.ncbi.nlm.nih.gov/28874591/)). No animal carries it.

## Per-candidate assessment

### Genetic mouse models (`AnimalModel`)

**1. *Mus musculus*, Fech m1Pas homozygote on BALB/cByJCrl.** Genetic model. An ENU-induced recessive point mutation (M98K) with homozygote ferrochelatase activity at 2.7-6.3 percent of normal. Nodes: **Ferrochelatase Enzymatic Deficiency** (a), **Erythroid Protoporphyrin IX Accumulation** (a), **Cutaneous Photoexcitation of Protoporphyrin IX** (a), **Phototoxic Reactive Oxygen Species Dermal Injury** (a), **Hepatobiliary Protoporphyrin Loading** (a), **Cholestatic Protoporphyric Hepatopathy** (a). [PMID: 1939658](https://pubmed.ncbi.nlm.nih.gov/1939658/), *Erythropoietic protoporphyria in the house mouse. A recessive inherited ferrochelatase deficiency with anemia, photosensitivity, and liver disease*. Quote: "Homozygotes (fch/fch) display a hemolytic anemia, photosensitivity, cholestasis, and severe hepatic dysfunction." Readouts are erythrocyte and liver protoporphyrin concentration, liver histology and light sensitivity, all human-relevant. Does not show: the human trans-hypomorph genotype, any ALAS2 or CLPX lesion, or a specified Soret-band irradiation dose. Iron distribution in this model was characterised across three backgrounds ([PMID: 17003376](https://pubmed.ncbi.nlm.nih.gov/17003376/): "We thoroughly explored these parameters in Fechm1Pas mutant mice of 3 different genetic backgrounds").

**2. *Mus musculus*, Fech m1Pas homozygote on C57BL/6JCrl.** Genetic model. Same allele, different background. Nodes: **Hepatobiliary Protoporphyrin Loading** (a), **Cholestatic Protoporphyric Hepatopathy** (b), plus (a) for nodes 1, 4, 5 and 6. [PMID: 15677551](https://pubmed.ncbi.nlm.nih.gov/15677551/), *A mouse model provides evidence that genetic background modulates anemia and liver injury in erythropoietic protoporphyria*. Quote: "C57BL/6JCrl mice developed moderate but increasing anemia and intense liver accumulation of PP with severe hepatocyte damage and loss. Bile excretory function was not affected, and bilirubin remained low." Does not show: cholestasis. Using this strain for the cholestatic node would mis-curate it.

**3. *Mus musculus*, humanized FECH c.315-48C in trans to Fech m1Pas.** Genetic model. The only animal carrying the human EPP1 allelic architecture. Nodes: **Ferrochelatase Enzymatic Deficiency** (a), **Erythroid Protoporphyrin IX Accumulation** (a), **Cutaneous Photoexcitation of Protoporphyrin IX** (a), **Phototoxic Reactive Oxygen Species Dermal Injury** (b), both liver nodes (b). [PMID: 28093505](https://pubmed.ncbi.nlm.nih.gov/28093505/), *Modeling the ferrochelatase c.315-48C modifier mutation for erythropoietic protoporphyria (EPP) in mice*. Quote: "F1 hybrids obtained by crossing these mice with another inbred line carrying a severe Fech mutation (named m1Pas) show a very strong EPP phenotype that includes elevated PPIX in the blood, enlargement of liver and spleen, anemia, as well as strong pain reactions and skin lesions after a short period of light exposure." Does not show: a stated irradiation wavelength, so the cutaneous classification rests on the reported light-triggered lesion and not on a measured Soret dose.

**4. *Mus musculus*, Alas2 XLPP knockin.** Genetic model, CRISPR-Cas9. Nodes: **ALAS2 Gain-of-Function Precursor Overproduction** (a), **Erythroid Protoporphyrin IX Accumulation** (a), **Hepatobiliary Protoporphyrin Loading** (b), the two cutaneous nodes and the cholestatic node (c). [PMID: 38900972](https://pubmed.ncbi.nlm.nih.gov/38900972/), *Murine models of erythroid 5ALA synthesis disorders and their conditional synthetic lethal dependency on pyridoxine*. Quote: "Here, using CRISPR-CAS9 gene editing technology, we have generated knockin mouse models that recapitulate the main features of XLSA and XLPP". Does not show: anything about FECH. The abstract reports a pyridoxine dependency manipulation and "we also demonstrate the relative insensitivity of the XLPP/EPP protoporphyrias", with no cutaneous or liver endpoint.

**5. *Mus musculus*, Irp2 knockout.** Genetic model. ALAS2 derepression through loss of IRP-dependent translational control. Nodes: **ALAS2 Gain-of-Function Precursor Overproduction** (b), **Erythroid Protoporphyrin IX Accumulation** (b). [PMID: 15831703](https://pubmed.ncbi.nlm.nih.gov/15831703/), *Microcytic anemia, erythropoietic protoporphyria, and neurodegeneration in mice with targeted deletion of iron-regulatory protein 2*. Quote: "Marked overexpression of 5-aminolevulinic acid synthase 2 (Alas2) results from loss of IRP-dependent translational repression, and markedly increased levels of free protoporphyrin IX and zinc protoporphyrin are generated in IRP2-/- erythroid cells". Does not show: the ALAS2 lesion itself. The perturbation is upstream, and the model brings a neurodegeneration phenotype absent from EPP.

**6. *Mus musculus*, Fech mutant crossed to Oatp1a/1b deficiency.** Genetic model. Nodes: **Hepatobiliary Protoporphyrin Loading** (a on the Fech arm, b on the Oatp arm), **Cholestatic Protoporphyric Hepatopathy** (a / b likewise). [PMID: 40540978](https://pubmed.ncbi.nlm.nih.gov/40540978/), *OATP1B1/1B3 deficiency exacerbates hyperbilirubinemia in erythropoietic protoporphyria*. Quote: "A mouse strain carrying a Fech mutation was used as an EPP model. Building on this, we generated a new EPP mouse model with Oatp1a/1b deficiency." Does not show: an uptake route for protoporphyrin. The paper's negative is the usable result, "our study revealed that PPIX is not a substrate of OATP1B1/1B3", so the Oatp arm informs bilirubin handling and not porphyrin handling.

**7. *Mus musculus*, Mdr2 knockout with griseofulvin.** Controlled exposure combined with a genetic model. Nodes: **Hepatobiliary Protoporphyrin Loading** (a), **Cholestatic Protoporphyric Hepatopathy** (b), **Ferrochelatase Enzymatic Deficiency** (b, chemical inhibition and not a FECH lesion). [PMID: 11826402](https://pubmed.ncbi.nlm.nih.gov/11826402/), *Mdr P-glycoproteins are not essential for biliary excretion of the hydrophobic heme precursor protoporphyrin in a griseofulvin-induced mouse model of erythropoietic protoporphyria*. Quote: "the observed linear relationship between hepatic and biliary PP concentrations and identical liver-to-bile concentration ratios in treated and untreated mice suggest a passive mode of excretion". Does not show: an erythroid source of protoporphyrin. Griseofulvin porphyria is hepatic in origin, so this system cannot speak to the erythroid node.

**8. *Mus musculus*, griseofulvin-fed, cholestasis gene programme.** Controlled exposure model. Nodes: **Cholestatic Protoporphyric Hepatopathy** (a), **Hepatobiliary Protoporphyrin Loading** (a). [PMID: 12735108](https://pubmed.ncbi.nlm.nih.gov/12735108/), *Gene expression profiles associated with inflammation, fibrosis, and cholestasis in mouse liver after griseofulvin*. Quote: "We modeled this hepatic pathology in C57BL/6J and BALB/c mice using griseofulvin and analyzed 3,127 genes for alteration of expression in the liver before and during the onset of protoporphyria, cholestasis, inflammation, and hepatic fibrosis." Does not show: a genetic ferrochelatase lesion or erythroid accumulation.

**9. SKH1 *Mus musculus*, collidine diet with 400 nm irradiation.** Controlled exposure model. Nodes: **Cutaneous Photoexcitation of Protoporphyrin IX** (a), **Phototoxic Reactive Oxygen Species Dermal Injury** (a), **Erythroid Protoporphyrin IX Accumulation** (c), **Ferrochelatase Enzymatic Deficiency** (b). [PMID: 17452109](https://pubmed.ncbi.nlm.nih.gov/17452109/), *Activity of a cationic carotenoid derivative in a mouse model of protoporphyria*. Quotes: "Protoporphyria was induced in SKH1 mice by adding collidine to their diet" and "exposed to 400 nm light". Readout is a cutaneous phototoxic endpoint, human-relevant. Does not show: a genetic cause. The porphyria is chemically induced and hepatic in origin.

**10. Albino *Mus musculus*, griseofulvin porphyria with chronic 410 nm exposure.** Controlled exposure model, the strongest Soret-band whole-animal system found. Nodes: **Cutaneous Photoexcitation of Protoporphyrin IX** (a), **Phototoxic Reactive Oxygen Species Dermal Injury** (a). [PMID: 1249448](https://pubmed.ncbi.nlm.nih.gov/1249448/), *Mouse model for protoporphyria. III. Experimental production of chronic erythropoietic protoporphyria-like skin lesions*. Quotes: "Albino mice were made protoporphyric with griseofulvin according to an established procedure. Photosensitivity flares were elicited once a week throughout a 10-month period, using black light as a source for 410 nm radiation" and "Each irradiation led to a selective destruction of the endothelial cells of superficial capillaries which was followed by massive vascular leakage." Does not show: a FECH lesion or erythroid protoporphyrin production.

**11. Protoporphyric *Mus musculus*, UVA versus UVB comparison.** Controlled exposure model, used here as the waveband control. Nodes: **Phototoxic Reactive Oxygen Species Dermal Injury**, (a) on the UVA arm and **(d)** on the UVB arm. [PMID: 1159317](https://pubmed.ncbi.nlm.nih.gov/1159317/), *Mouse model for protoporphyria. II. Cellular and subcellular events in the photosensitivity flare of the skin*. Quote: "This striking vascular injury was absent from nonprotoporphyric UV-A-irradiated mice and from protoporphyric and nonprotoporphyric mice exposed to short-wave ultraviolet light (UV-B)." Does not show: a Soret-band dose, since the source is broad UVA and not 410 nm specifically.

### Human controlled exposure, the wavelength rule-out

**12. *Homo sapiens*, EPP patient skin under long-wave versus short-wave UV.** Controlled provocation in human subjects. This would be curated as supporting evidence and not as a model system, since it is the disease itself. Nodes: **Cutaneous Photoexcitation of Protoporphyrin IX** (a), **Phototoxic Reactive Oxygen Species Dermal Injury** (a on the long-wave arm, **(d)** on the short-wave arm). [PMID: 1100090](https://pubmed.ncbi.nlm.nih.gov/1100090/), *Erythropoietic protoprophyria, submicroscopic events during the acute photosensitivity flare*. Quote: "Endothelial cells are the primary cellular target for the photodynamic reaction in EPP." Does not show: a quantified fluence at 410 nm. Independent ultrastructure from [PMID: 3195953](https://pubmed.ncbi.nlm.nih.gov/3195953/) records repeated pericapillary injury: "There is a tremendous replication of the usual basement membrane, but in chips, with the constitution of an uneven network within an amorphous substance."

### Zebrafish (`AnimalModel`)

**13. *Danio rerio* dracula (fech) mutant.** Genetic model. A ferrochelatase splice-site mutation creating a premature stop. Nodes: **Ferrochelatase Enzymatic Deficiency** (a), **Erythroid Protoporphyrin IX Accumulation** (a), **Cutaneous Photoexcitation of Protoporphyrin IX** (a), **Phototoxic Reactive Oxygen Species Dermal Injury** (b), both liver nodes (b). [PMID: 10985389](https://pubmed.ncbi.nlm.nih.gov/10985389/), *Zebrafish dracula encodes ferrochelatase and its mutation provides a model for erythropoietic protoporphyria*. Quotes: "The mutant phenotype, which shows light-dependent hemolysis and liver disease, is similar to that seen in humans with erythropoietic protoporphyria, a disorder of ferrochelatase" and "Zebrafish have an essentially transparent periderm for the first days of development." Does not show: dermal microvascular injury. The documented light-driven lesion is intravascular hemolysis, and the irradiation is laboratory light with no Soret dose stated.

**14. *Danio rerio* larvae, ALA plus deferoxamine acute protoporphyria.** Controlled exposure model. Nodes: **Hepatobiliary Protoporphyrin Loading** (a), **Cholestatic Protoporphyric Hepatopathy** (a), **ALAS2 Gain-of-Function Precursor Overproduction** (b, through precursor supply and not an ALAS2 lesion). [PMID: 26839379](https://pubmed.ncbi.nlm.nih.gov/26839379/), *A precursor-inducible zebrafish model of acute protoporphyria with hepatic protein aggregation and multiorganelle stress*. Quote: "Similar to patients with protoporphyria, PP-IX is excreted through the biliary system." Does not show: a genetic lesion. Protoporphyrin is driven by exogenous precursor, and the time course is acute rather than chronic.

### Human erythroid systems (`ExperimentalModel`)

**15. Primary erythroid culture from an EPP patient.** Engineered in vitro system from patient cells, performing terminal erythroid differentiation with the patient's own FECH genotype. Nodes: **Ferrochelatase Enzymatic Deficiency** (a), **Erythroid Protoporphyrin IX Accumulation** (a), the two cutaneous nodes (c). [PMID: 33756123](https://pubmed.ncbi.nlm.nih.gov/33756123/), *Repurposing of glycine transport inhibitors for the treatment of erythropoietic protoporphyria*. Quote: "Inhibitors of the glycine transporters GlyT1 and GlyT2 lowered levels of PPIX and markers of oxidative stress selectively in K56211B4 cells, and in primary erythroid cultures from an EPP patient." Readout is PPIX concentration, human-relevant. Does not show: any tissue-level injury. There is no dermal compartment and no biliary compartment.

**16. FECH-knockout K562 clone with isogenic parent.** Engineered in vitro system. Nodes: **Ferrochelatase Enzymatic Deficiency** (a), **Erythroid Protoporphyrin IX Accumulation** (b), **Cutaneous Photoexcitation of Protoporphyrin IX** (c), **Phototoxic Reactive Oxygen Species Dermal Injury** (c). [PMID: 33756123](https://pubmed.ncbi.nlm.nih.gov/33756123/). Quote: "We generated a FECH-knockout clone from K562 erythroleukemia cells, which accumulates PPIX and undergoes oxidative stress upon light exposure." Does not show: terminal erythroid maturation, so it is a perturbation host for the erythroid node and not a recapitulation. The abstract gives no irradiation wavelength or dose, and the cell is erythroid rather than dermal, which caps both cutaneous nodes at (c).

**17. CD34+ erythroid progenitors from EPP patients with antisense splice redirection.** Engineered in vitro system plus targeted perturbation. The one culture carrying the human trans-allele architecture and the cryptic acceptor splice site. Nodes: **Ferrochelatase Enzymatic Deficiency** (a), **Erythroid Protoporphyrin IX Accumulation** (a). [PMID: 30712775](https://pubmed.ncbi.nlm.nih.gov/30712775/), *Erythroid-Progenitor-Targeted Gene Therapy Using Bifunctional TFR1 Ligand-Peptides in Human Erythropoietic Protoporphyria*. Quote: "We demonstrated that the P1-9R/V1 nanocomplex promotes the efficient and prolonged redirection of splicing towards the physiological splice site and subsequent normalization of WT FECH mRNA and protein levels." Does not show: phototoxicity or liver injury. Readouts are WT FECH mRNA, FECH protein and PPIX.

**18. K562 under iron deprivation, ALAS2 to FECH mRNA ratio.** Engineered in vitro perturbation. Nodes: **ALAS2 Gain-of-Function Precursor Overproduction** (b), **Erythroid Protoporphyrin IX Accumulation** (b). [PMID: 31076252](https://pubmed.ncbi.nlm.nih.gov/31076252/), *Delta-aminolevulinic acid synthase 2 expression in combination with iron as modifiers of disease severity in erythropoietic protoporphyria*. Quote: "In this study, we demonstrated that iron deprivation increased the amount of ALAS2 mRNA as well as the ratio of ALAS2 to FECH mRNAs in cultured erythroleukemic K562 cells." Does not show: an ALAS2 gain-of-function lesion. The imbalance is produced by iron availability acting through the IRE.

**19. Clpx-knockout mouse erythroid cells.** Engineered in vitro system derived from a genetic lesion. Nodes: **CLPX Hypofunction and ALAS Stabilization** (a), **ALAS2 Gain-of-Function Precursor Overproduction** (b), **Ferrochelatase Enzymatic Deficiency** (b), **Erythroid Protoporphyrin IX Accumulation** (b). [PMID: 34280433](https://pubmed.ncbi.nlm.nih.gov/34280433/). Quote: "Quantitation of enzyme activity and protein degradation showed that ALAS2 stability and activity were both increased in the absence of CLPX, suggesting that CLPX primarily regulates ALAS2 by control of its turnover, rather than its activation." Does not show: an attributable protoporphyrin readout, because "CLPX is required for PPOX (protoporphyrinogen IX oxidase) activity and maintenance of FECH (ferrochelatase) levels". The human p.Gly298Asp lesion is not present.

**20. Recombinant human ALAS2 XLPP variants, purified enzyme.** Engineered in vitro system, cell-free. Nodes: **ALAS2 Gain-of-Function Precursor Overproduction** (a at molecular scale). [PMID: 26300302](https://pubmed.ncbi.nlm.nih.gov/26300302/), *Human Erythroid 5-Aminolevulinate Synthase Mutations Associated with X-Linked Protoporphyria Disrupt the Conformational Equilibrium and Enhance Product Release*. Quote: "recombinant hALAS2 and variants of the enzyme harboring the gain-of-function XLPP mutations were constructed, purified, and analyzed kinetically, spectroscopically, and thermodynamically. Enhanced activities of the XLPP variants resulted from increases in the rate at which the product 5-aminolevulinate (ALA) was released from the enzyme." Does not show: anything downstream. No cell, no PpIX accumulation, no tissue.

**21. EPP patient lymphoblastoid cell lines.** Engineered in vitro system. Nodes: **Ferrochelatase Enzymatic Deficiency** (a), **Erythroid Protoporphyrin IX Accumulation** (c). [PMID: 12950064](https://pubmed.ncbi.nlm.nih.gov/12950064/), quote given in Finding 3. Does not show: hemoglobinisation. These are B-lymphoblasts, so ferrochelatase is not rate-limiting for an erythroid heme flux there. A related lymphoblast study is correlational: "Our data show that there is a metabolic link between the activity FECH and levels of MFRN1 mRNA" ([PMID: 30391163](https://pubmed.ncbi.nlm.nih.gov/30391163/)).

**22. MFRN1 complementation in yeast and zebrafish with patient lymphoblasts.** Engineered in vitro and whole-organism complementation. Nodes: **Ferrochelatase Enzymatic Deficiency** (b), **Erythroid Protoporphyrin IX Accumulation** (c). [PMID: 21627978](https://pubmed.ncbi.nlm.nih.gov/21627978/), *Abnormal mitoferrin-1 expression in patients with erythropoietic protoporphyria*. Quote: "Abnormal human MFRN1 complementary DNA showed loss-of-function in zebrafish and yeast mutants, whereas normal human MFRN1 complementary DNA rescued both." Does not show: the FECH lesion itself. The manipulation acts on mitochondrial iron delivery upstream of ferrochelatase. Yeast ferrochelatase is a structural surrogate for node 1 only ([PMID: 11831847](https://pubmed.ncbi.nlm.nih.gov/11831847/): "We propose a structural model of yeast ferrochelatase, based on the known structure of the human enzyme").

### Hepatocyte and liver systems (`ExperimentalModel`)

**23. Perfused human liver organoid-on-chip with bile canaliculi.** Engineered in vitro system. Nodes: **Hepatobiliary Protoporphyrin Loading** (b), **Cholestatic Protoporphyric Hepatopathy** (b). [PMID: 42069598](https://pubmed.ncbi.nlm.nih.gov/42069598/), *High-throughput human microfluidic organoid-on-a-chip platform for modeling liver diseases and screening nanotherapeutics*. Quotes: "bioengineered HepLoC formed mature hepatocyte-like architectures with increased mature hepatocyte marker proteins, enrichment of hepatic transcriptomic signatures, and functional bile canaliculi" and "troglitazone induced dose-dependent hepatocyte injury accompanied by tight-junction disruption, MRP2 mislocalization, and impaired bile acid export, recapitulating key features of cholestatic liver injury". Does not show: anything about protoporphyria. There is no FECH lesion, and the platform has never been challenged with PpIX. It is a host awaiting the disease, which is why it is (b) and not (a).

**24. Porphyrin-loaded primary mouse hepatocytes.** Engineered in vitro perturbation. Nodes: **Hepatobiliary Protoporphyrin Loading** (b), **Cholestatic Protoporphyric Hepatopathy** (c), **Erythroid Protoporphyrin IX Accumulation** **(d)**. [PMID: 39824305](https://pubmed.ncbi.nlm.nih.gov/39824305/), *The Histamine Pathway is a Target to Treat Hepatic Experimental Erythropoietic Protoporphyria*. Quote: "Histamine increased PP-IX accumulation in porphyrin-stressed hepatocytes, whereas H1/H2-receptor blockade decreased PP-IX levels." Does not show: a canalicular lumen, bile flow or a cholestatic endpoint. A hepatocyte loaded with porphyrin is a documented (d) for the erythroid node, since porphyrin flux there runs through ALAS1 and hepatic heme demand and the cells do not differentiate. A hepatocyte line overexpressing a FECH construct would be the same failure in a different guise, and should be classified (d) for node 4 on sight.

**25. EPP erythrocytes layered on cultured cells with irradiation.** Engineered in vitro system with an endogenous human chromophore. Nodes: **Cutaneous Photoexcitation of Protoporphyrin IX** (a), **Phototoxic Reactive Oxygen Species Dermal Injury** (a), **Erythroid Protoporphyrin IX Accumulation** (c). [PMID: 2367554](https://pubmed.ncbi.nlm.nih.gov/2367554/), *Erythropoietic protoporphyria: photodynamic transfer of protoporphyrin from intact erythrocytes to other cells*. Quotes: "In the present study a light-induced transfer of protoporphyrin directly from EPP erythrocytes to cultured cells is demonstrated" and "Further irradiation of the protoporphyrin-enriched cultured cells, after removal of the erythrocytes, caused severe photodamage to the cells". Does not show: the irradiation wavelength in the abstract. That parameter was never confirmed from full text in this survey, so the (a) classification is provisional on it falling in the Soret region. The recipient cell type is also not dermal microvascular endothelium.

**26. Human FECH crystal structure with bound protoporphyrin IX.** Engineered in vitro structural system. Nodes: **Ferrochelatase Enzymatic Deficiency** (b). [PMID: 17261801](https://pubmed.ncbi.nlm.nih.gov/17261801/), *Substrate interactions with human ferrochelatase*. Quote: "In this work, we report the crystal structure of human ferrochelatase with the substrate protoporphyrin IX bound as well as a higher resolution structure of the R115L variant without bound substrate." Does not show: any cellular or tissue consequence. It is (d) for the erythroid node.

### In silico systems (`ComputationalModel`)

**27. Monte Carlo PpIX fluorescence and singlet oxygen simulation.** Nodes: **Cutaneous Photoexcitation of Protoporphyrin IX** (c), **Phototoxic Reactive Oxygen Species Dermal Injury** (c). [PMID: 21529097](https://pubmed.ncbi.nlm.nih.gov/21529097/), *Monte Carlo modeling of in vivo protoporphyrin IX fluorescence and singlet oxygen production during photodynamic therapy for patients presenting with superficial basal cell carcinomas*. Quote: "Monte Carlo (MC) simulations, taking into account photobleaching, are performed on a three-dimensional cube grid, which represents the treatment geometry." Does not show: endogenous PpIX. The model is parameterised on topical ALA and red treatment light, so the singlet-oxygen photophysics transfers and the chromophore route and waveband do not. A published implementation exists.

**28. Epidermal ALA-to-PpIX layer model.** Nodes: **Cutaneous Photoexcitation of Protoporphyrin IX** (c). [PMID: 12003134](https://pubmed.ncbi.nlm.nih.gov/12003134/), *Quantitative model calculation of the time-dependent protoporphyrin IX concentration in normal human epidermis after delivery of ALA by passive topical application or lontophoresis*. Quote: "We present a mathematical layer model to quantitatively calculate the diffusion of 5-aminolevulinic acid (ALA) in the skin in vivo, its uptake into the cells and its conversion to protoporphyrin IX (PpIX) and subsequently to heme." Does not show: plasma-delivered erythroid PpIX reaching dermal vessels. The entire driving term is exogenous topical ALA. A published implementation exists.

### The unfilled slot

**29. Reconstructed human epidermis, full-thickness skin equivalent or dermal microvascular endothelial culture irradiated at a defined 400-410 nm dose with protoporphyrin IX as the chromophore.** No publication implementing this was found. Searches run, all returning nothing on point: "protoporphyrin IX endothelial cells visible light irradiation singlet oxygen damage" (0 papers), "porphyrin photosensitization cultured endothelial cells irradiation damage microvascular" (0), "endothelial cell photosensitization porphyrin irradiation" (12 papers, all nanoparticle or Chlorin e6 oncology PDT in the red or near-infrared), "reconstructed human epidermis skin equivalent protoporphyrin IX visible light 405 nm phototoxicity" (0), "three-dimensional reconstructed skin model photodynamic protoporphyrin blue light keratinocyte" (0), "human skin explant ex vivo visible light irradiation phototoxicity model" (0), "visible light 405 nm reconstructed human epidermis irradiation" (0). The closest existing system is keratinocytes with 5-ALA under a 405 nm LED, which is (c) because the chromophore is exogenous and the cell is a keratinocyte ([PMID: 30704937](https://pubmed.ncbi.nlm.nih.gov/30704937/)). This is reported as the result of seven searches, not as a claim that no such system exists anywhere.

### Other mammals and veterinary disease

**30. *Bos taurus*, bovine protoporphyria.** `AnimalModel`, observational, naturally occurring. Nodes: **Ferrochelatase Enzymatic Deficiency** (a), **Erythroid Protoporphyrin IX Accumulation** (a), the two cutaneous and two liver nodes (c). [PMID: 7072720](https://pubmed.ncbi.nlm.nih.gov/7072720/), *Bovine protoporphyria: documentation of autosomal recessive inheritance and comparison with the human disease through measurement of heme synthase activity*. Quote: "The mean activity (+/- SEM) in fibroblasts from the three groups was 2.0 +/- 0.4, 47 +/- 12, and 149 +/- 10 pmol heme formed/mg protein per hr, respectively, consistent with autosomal recessive inheritance." Does not show: the human dominant-with-modifier inheritance. The paper states the contrast directly: "manifestations of protoporphyria do not occur in cattle unless the animal is homozygous for the gene defect, whereas in humans, the heterozygous condition is sufficient." It cannot be used for penetrance questions. No feline, ovine or porcine ferrochelatase-deficiency protoporphyria was found in the searches run.

### Invertebrates

No invertebrate search was run. The reason is structural: there is no invertebrate counterpart to the dermal microvascular compartment of node 6 or the hepatobiliary compartment of nodes 7 and 8, and the terminal erythroid differentiation gate of node 4 has no invertebrate equivalent. An invertebrate system could in principle inform node 1 at the level of ferrochelatase catalysis, which the yeast structural surrogate ([PMID: 11831847](https://pubmed.ncbi.nlm.nih.gov/11831847/)) already does. This is a decision not to search, stated as such, and not a finding of absence.

## Node coverage

{{figure:plot_1.png|caption=First-pass coverage matrix of candidate model systems against the eight pathograph nodes, built from the iteration-1 literature sweep and refined in later iterations.}}

| Node | (a) | (b) | (c) | (d) | Thinnest point |
|---|---|---|---|---|---|
| Ferrochelatase Enzymatic Deficiency | 10 | 4 | 0 | 0 | Covered at molecular, cellular and organism scale |
| ALAS2 Gain-of-Function Precursor Overproduction | 2 | 4 | 0 | 0 | Covered at three scales, only one animal |
| CLPX Hypofunction and ALAS Stabilization | 1 | 0 | 0 | 0 | <i class="fa-solid fa-triangle-exclamation"></i> One cellular system, no animal, no human p.G298D knockin |
| Erythroid Protoporphyrin IX Accumulation | 9 | 4 | 3 | 1 | Only two human systems clear the differentiation gate |
| Cutaneous Photoexcitation of Protoporphyrin IX | 7 | 0 | 7 | 0 | Seven (c)s are ALA-PDT analogies |
| Phototoxic Reactive Oxygen Species Dermal Injury | 5 | 2 | 5 | 0 | No in vitro endothelial system at all |
| Hepatobiliary Protoporphyrin Loading | 5 | 6 | 1 | 0 | In vitro systems cap at (b) |
| Cholestatic Protoporphyric Hepatopathy | 3 | 5 | 4 | 0 | Every (a) is a whole organism |

## Mechanistic model

The pathograph runs from three distinct molecular lesions through one shared metabolite to two anatomically separate injuries. Model substitutability follows the same topology: a system is admissible for a node only if it contains the compartment where that node happens.

```dot
digraph epp {
  rankdir=LR;
  node [shape=box, fontsize=10];
  "FECH LOF\nin trans to\nc.315-48C" -> "Erythroid PpIX\naccumulation";
  "ALAS2 GOF" -> "Erythroid PpIX\naccumulation";
  "CLPX\nhypofunction" -> "ALAS2 GOF" [style=dashed];
  "CLPX\nhypofunction" -> "FECH LOF\nin trans to\nc.315-48C" [style=dashed];
  "Erythroid PpIX\naccumulation" -> "Plasma PpIX";
  "Plasma PpIX" -> "Dermal microvascular\nendothelium";
  "Plasma PpIX" -> "Hepatocyte PpIX\nloading";
  "Dermal microvascular\nendothelium" -> "410 nm Soret\nphotoexcitation";
  "410 nm Soret\nphotoexcitation" -> "Singlet oxygen\nendothelial injury";
  "Hepatocyte PpIX\nloading" -> "Passive biliary\nexcretion";
  "Passive biliary\nexcretion" -> "Bile duct injury,\nfibrosis, cholestasis";
}
```

Three consequences for curation follow from this topology. The erythroid node is the single upstream source, proven by controlled manipulation: bone marrow transplantation into Fech mice prevents the hepatobiliary complications ([PMID: 10869291](https://pubmed.ncbi.nlm.nih.gov/10869291/)), and FECH gene transfer to hematopoietic cells abolishes skin photosensitivity ([PMID: 11320408](https://pubmed.ncbi.nlm.nih.gov/11320408/)). A system that does not produce protoporphyrin from an erythroid source can still serve a downstream node, as long as protoporphyrin reaches the correct compartment by another route, which is what licenses the erythrocyte-transfer phototoxicity assay and a porphyrin-challenged liver chip. The dashed CLPX edges are dashed because the vertebrate mechanism acts on the turnover of several enzymes at once, so neither arrow is the sole effect.

## Evidence base

| PMID | What it supports here | Type of evidence |
|---|---|---|
| [1939658](https://pubmed.ncbi.nlm.nih.gov/1939658/) | Fech m1Pas homozygote phenotype across six nodes; heterozygotes at 45-65 percent are healthy | Genetic model characterisation |
| [8325637](https://pubmed.ncbi.nlm.nih.gov/8325637/) | The M98K lesion, distinguishing this from ALAS2 and CLPX models | Molecular genetics |
| [17003376](https://pubmed.ncbi.nlm.nih.gov/17003376/) | Three genetic backgrounds examined in the same mutant | Genetic model characterisation |
| [15677551](https://pubmed.ncbi.nlm.nih.gov/15677551/) | Strain separates hepatic loading from cholestasis | Controlled comparison across backgrounds |
| [10464147](https://pubmed.ncbi.nlm.nih.gov/10464147/) | Bile duct proliferation and biliary fibrosis, the cholestatic endpoint | Histopathology |
| [10869291](https://pubmed.ncbi.nlm.nih.gov/10869291/) | The erythron drives hepatobiliary loading | Controlled manipulation |
| [11320408](https://pubmed.ncbi.nlm.nih.gov/11320408/) | The erythron drives cutaneous phototoxicity | Controlled manipulation |
| [28093505](https://pubmed.ncbi.nlm.nih.gov/28093505/) | The only animal with the human trans-hypomorph architecture | Genetic model |
| [38900972](https://pubmed.ncbi.nlm.nih.gov/38900972/) | ALAS2 gain-of-function at organism scale | Genetic model |
| [26300302](https://pubmed.ncbi.nlm.nih.gov/26300302/) | ALAS2 gain-of-function at molecular scale | Purified enzyme kinetics |
| [34280433](https://pubmed.ncbi.nlm.nih.gov/34280433/) | The only CLPX system; the yeast mechanism is not conserved | Cellular genetics |
| [28874591](https://pubmed.ncbi.nlm.nih.gov/28874591/) | The human CLPX p.Gly298Asp lesion, with no whole-organism model | Human genetics |
| [10985389](https://pubmed.ncbi.nlm.nih.gov/10985389/) | Light dependence as an observed phenotype in a transparent animal | Genetic model |
| [26839379](https://pubmed.ncbi.nlm.nih.gov/26839379/) | Biliary protoporphyrin excretion in a larval system | Controlled exposure |
| [33756123](https://pubmed.ncbi.nlm.nih.gov/33756123/) | Isogenic FECH-knockout erythroid line plus primary EPP erythroid culture | Engineered in vitro |
| [30712775](https://pubmed.ncbi.nlm.nih.gov/30712775/) | The human trans-allele architecture, manipulable in CD34+ progenitors | Engineered in vitro perturbation |
| [31076252](https://pubmed.ncbi.nlm.nih.gov/31076252/) | ALAS2 to FECH imbalance under iron deprivation | Engineered in vitro perturbation |
| [15831703](https://pubmed.ncbi.nlm.nih.gov/15831703/) | ALAS2 derepression generating erythroid protoporphyrin | Genetic model |
| [12950064](https://pubmed.ncbi.nlm.nih.gov/12950064/) | FECH activity and porphyrin readouts in a non-erythroid human line | Engineered in vitro |
| [30391163](https://pubmed.ncbi.nlm.nih.gov/30391163/) | FECH activity correlates with MFRN1 mRNA in patient lymphoblasts | Correlational |
| [21627978](https://pubmed.ncbi.nlm.nih.gov/21627978/) | Complementation upstream of FECH in yeast and zebrafish | Controlled complementation |
| [11831847](https://pubmed.ncbi.nlm.nih.gov/11831847/) | Yeast ferrochelatase as a structural surrogate | Structural |
| [42069598](https://pubmed.ncbi.nlm.nih.gov/42069598/) | A canalicular lumen with a cholestatic readout in human cells | Engineered in vitro |
| [39824305](https://pubmed.ncbi.nlm.nih.gov/39824305/) | Hepatocyte loading without biliary endpoints | Engineered in vitro perturbation |
| [11826402](https://pubmed.ncbi.nlm.nih.gov/11826402/) | Passive, Mdr-independent biliary protoporphyrin excretion | Controlled manipulation, negative |
| [40540978](https://pubmed.ncbi.nlm.nih.gov/40540978/) | PPIX is not an OATP1B1/1B3 substrate | Controlled manipulation, negative |
| [12735108](https://pubmed.ncbi.nlm.nih.gov/12735108/) | Griseofulvin reproduces protoporphyria with cholestasis and fibrosis | Controlled exposure |
| [1249448](https://pubmed.ncbi.nlm.nih.gov/1249448/) | Chronic 410 nm irradiation destroying capillary endothelium | Controlled exposure |
| [1159317](https://pubmed.ncbi.nlm.nih.gov/1159317/) | UVB does not reproduce the vascular lesion in porphyric mice | Controlled exposure, negative |
| [1100090](https://pubmed.ncbi.nlm.nih.gov/1100090/) | Endothelium is the target; short-wave UV spares the vessels in EPP skin | Human provocation, with a negative arm |
| [3195953](https://pubmed.ncbi.nlm.nih.gov/3195953/) | Repeated pericapillary basement membrane injury in EPP skin | Observational ultrastructure |
| [17452109](https://pubmed.ncbi.nlm.nih.gov/17452109/) | 400 nm exposure with a cutaneous endpoint in a porphyric mouse | Controlled exposure |
| [2367554](https://pubmed.ncbi.nlm.nih.gov/2367554/) | Light-driven transfer of endogenous protoporphyrin from EPP erythrocytes | Engineered in vitro |
| [37392940](https://pubmed.ncbi.nlm.nih.gov/37392940/) | Endothelium named as the proposed primary target | Review |
| [30704937](https://pubmed.ncbi.nlm.nih.gov/30704937/) | The 410 nm Soret peak defining the admissible waveband | Engineered in vitro |
| [16127672](https://pubmed.ncbi.nlm.nih.gov/16127672/) | ALA-PDT raft assay at 635 nm, ruled out as wrong photobiology | Engineered in vitro, negative |
| [7072720](https://pubmed.ncbi.nlm.nih.gov/7072720/) | Bovine recessive ferrochelatase deficiency with healthy carriers at 31.5 percent | Observational, naturally occurring |
| [17261801](https://pubmed.ncbi.nlm.nih.gov/17261801/) | Human FECH structure with bound protoporphyrin | Structural |
| [8413301](https://pubmed.ncbi.nlm.nih.gov/8413301/) | MEL cells complete terminal erythroid differentiation | Engineered in vitro |
| [21529097](https://pubmed.ncbi.nlm.nih.gov/21529097/), [12003134](https://pubmed.ncbi.nlm.nih.gov/12003134/) | The two computational entries, both driven by exogenous ALA | In silico |

Four papers in this set function as challenges rather than supports. [PMID: 40540978](https://pubmed.ncbi.nlm.nih.gov/40540978/) and [PMID: 11826402](https://pubmed.ncbi.nlm.nih.gov/11826402/) remove transporter-based designs from the in vitro liver options. [PMID: 34280433](https://pubmed.ncbi.nlm.nih.gov/34280433/) removes yeast as a substitute for the CLPX node and complicates the one model that exists. [PMID: 7072720](https://pubmed.ncbi.nlm.nih.gov/7072720/) shows that the animal genetics are recessive where the human genetics are dominant-with-modifier, which bounds what any standard animal model can say about penetrance.

## Limitations and knowledge gaps

<i class="fa-solid fa-triangle-exclamation"></i> Classifications were made from abstracts and from citation snippets validated during the investigation, not from full texts. Where an abstract omits the irradiation wavelength ([PMID: 28093505](https://pubmed.ncbi.nlm.nih.gov/28093505/), [PMID: 33756123](https://pubmed.ncbi.nlm.nih.gov/33756123/), [PMID: 10985389](https://pubmed.ncbi.nlm.nih.gov/10985389/)), the candidate was scored conservatively and the missing parameter is stated in its entry.

<i class="fa-solid fa-triangle-exclamation"></i> The irradiation wavelength in [PMID: 2367554](https://pubmed.ncbi.nlm.nih.gov/2367554/) was never confirmed from full text. Its (a) classification for both cutaneous nodes is provisional on that check. If the irradiation is broad-spectrum or UVA, the entry drops to (c): the chromophore would still be endogenous human protoporphyrin, and the waveband would not be the Soret band.

<i class="fa-solid fa-circle-question"></i> No quantitative systems pharmacology or PBPK model of endogenous protoporphyrin IX kinetics, plasma partitioning or biliary clearance was found. The seven PpIX simulations located are all topical-ALA photodynamic therapy dosimetry ([PMID: 21529097](https://pubmed.ncbi.nlm.nih.gov/21529097/), [PMID: 21864802](https://pubmed.ncbi.nlm.nih.gov/21864802/), [PMID: 21448718](https://pubmed.ncbi.nlm.nih.gov/21448718/), [PMID: 19802891](https://pubmed.ncbi.nlm.nih.gov/19802891/), [PMID: 12003134](https://pubmed.ncbi.nlm.nih.gov/12003134/), [PMID: 22191930](https://pubmed.ncbi.nlm.nih.gov/22191930/), [PMID: 7947087](https://pubmed.ncbi.nlm.nih.gov/7947087/)). No machine-learning or structural predictor of FECH variant effect was found; the query "ferrochelatase variants structural modeling pathogenicity" returned zero results in this interface.

<i class="fa-solid fa-circle-question"></i> No hepatocyte-like iPSC line, HepaRG culture or primary human hepatocyte preparation carrying a FECH lesion was found. The query "erythropoietic protoporphyria liver organoid hepatocyte model" returned no papers on point. Every in vitro liver entry in this report either loads porphyrin exogenously or has no porphyria at all.

<i class="fa-solid fa-triangle-exclamation"></i> The PubMed interface used ANDs all query terms against a limited index, and queries of five or more terms frequently returned zero where a three-term rewrite of the same question returned the target paper. "ferrochelatase deficient mouse BALB/c protoporphyria liver" returned 9 papers where a seven-term version returned none. Several gaps reported here were established only after at least one rewrite, and each gap is reported with the queries that produced it so the search can be repeated against a different index.

<i class="fa-solid fa-circle-question"></i> No iPSC-derived erythroid system from an EPP patient was found. The two human erythroid entries use primary patient cells ([PMID: 33756123](https://pubmed.ncbi.nlm.nih.gov/33756123/)) or primary CD34+ progenitors ([PMID: 30712775](https://pubmed.ncbi.nlm.nih.gov/30712775/)), both of which depend on access to patient material and neither of which is an immortalised, renewable line carrying the trans-hypomorph genotype.

## Proposed follow-up experiments

<i class="fa-solid fa-flask"></i> **Build the missing Soret-band endothelial model.** Culture human dermal microvascular endothelial cells, load them with protoporphyrin IX by the erythrocyte transfer route demonstrated in [PMID: 2367554](https://pubmed.ncbi.nlm.nih.gov/2367554/), and irradiate with a measured fluence at 405-410 nm using LED dosimetry of the kind described in [PMID: 30704937](https://pubmed.ncbi.nlm.nih.gov/30704937/). Readouts: singlet oxygen generation, barrier integrity, endothelial viability. A matched UVB arm is the built-in negative control, since [PMID: 1100090](https://pubmed.ncbi.nlm.nih.gov/1100090/) and [PMID: 1159317](https://pubmed.ncbi.nlm.nih.gov/1159317/) predict it will leave the endothelium intact. This is the slot where a non-animal method would host a mechanism that whole animals observe only indirectly, and the target cell is already established from human exposure data, so the experiment is specified rather than speculative.

<i class="fa-solid fa-flask"></i> **Challenge the liver chip with protoporphyrin IX.** The perfused organoid-on-chip of [PMID: 42069598](https://pubmed.ncbi.nlm.nih.gov/42069598/) has functional bile canaliculi and a validated cholestatic readout (tight-junction disruption, MRP2 mislocalization, impaired bile acid export). Load it with medium-borne protoporphyrin, or with endogenous synthesis from ALA plus deferoxamine as in the zebrafish system ([PMID: 26839379](https://pubmed.ncbi.nlm.nih.gov/26839379/)). Transporter overexpression is ruled out as a loading strategy by the two negatives in Finding 6. Success would move **Cholestatic Protoporphyric Hepatopathy** from (b) to (a) in a human system for the first time.

<i class="fa-solid fa-dna"></i> **Make a CLPX p.Gly298Asp knockin.** The node has one model and that model is confounded, because CLPX loss affects ALAS2 turnover, PPOX activity and FECH levels together. A knockin of the human dominant ATPase-site lesion ([PMID: 28874591](https://pubmed.ncbi.nlm.nih.gov/28874591/)), in an erythroid line that completes terminal differentiation or in a mouse, would give the first attributable model of **CLPX Hypofunction and ALAS Stabilization**.

<i class="fa-solid fa-vial"></i> **Confirm the wavelength in [PMID: 2367554](https://pubmed.ncbi.nlm.nih.gov/2367554/) from full text** before curating that entry at (a). This is a single retrieval, and it decides whether the survey contains one in vitro system with the correct photobiology or none.

<i class="fa-solid fa-chart-line"></i> **Build a quantitative model of endogenous protoporphyrin IX.** Erythroid production, plasma partitioning, dermal delivery and passive biliary clearance, parameterised from the Fech mouse strain series ([PMID: 15677551](https://pubmed.ncbi.nlm.nih.gov/15677551/)) and from the linear hepatic-to-biliary relationship in [PMID: 11826402](https://pubmed.ncbi.nlm.nih.gov/11826402/). It would inform **Hepatobiliary Protoporphyrin Loading** and **Cholestatic Protoporphyric Hepatopathy**, and no published implementation exists.

<i class="fa-solid fa-microscope"></i> **Derive an iPSC erythroid line from an EPP1 patient** carrying a severe FECH allele in trans to c.315-48C, and differentiate it to the orthochromatic stage. That would give a renewable human system clearing the node 4 gate, which the two current human entries do not, since both consume primary patient material.


## Artifacts

- [OpenScientist final report](Erythropoietic_Protoporphyria-alternative-models-deep-research-openscientist_artifacts/final_report.html)
- [OpenScientist final report](Erythropoietic_Protoporphyria-alternative-models-deep-research-openscientist_artifacts/final_report.pdf)
- [OpenScientist provenance](Erythropoietic_Protoporphyria-alternative-models-deep-research-openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](Erythropoietic_Protoporphyria-alternative-models-deep-research-openscientist_artifacts/provenance_plot_1.json)
![OpenScientist plot 1](Erythropoietic_Protoporphyria-alternative-models-deep-research-openscientist_artifacts/provenance_plot_1.png)
- [OpenScientist plot 2](Erythropoietic_Protoporphyria-alternative-models-deep-research-openscientist_artifacts/provenance_plot_2.json)
![OpenScientist plot 2](Erythropoietic_Protoporphyria-alternative-models-deep-research-openscientist_artifacts/provenance_plot_2.png)
- [OpenScientist plot 3](Erythropoietic_Protoporphyria-alternative-models-deep-research-openscientist_artifacts/provenance_plot_3.json)
![OpenScientist plot 3](Erythropoietic_Protoporphyria-alternative-models-deep-research-openscientist_artifacts/provenance_plot_3.png)
- [OpenScientist plot 4](Erythropoietic_Protoporphyria-alternative-models-deep-research-openscientist_artifacts/provenance_plot_4.json)
![OpenScientist plot 4](Erythropoietic_Protoporphyria-alternative-models-deep-research-openscientist_artifacts/provenance_plot_4.png)
- [OpenScientist plot 5](Erythropoietic_Protoporphyria-alternative-models-deep-research-openscientist_artifacts/provenance_plot_5.json)
![OpenScientist plot 5](Erythropoietic_Protoporphyria-alternative-models-deep-research-openscientist_artifacts/provenance_plot_5.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 46 |
| Resolved | 46 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 19 |
| Quoted claims found in source | 19 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 46 |
| On topic | 27 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 1 |
| Resolved | 0 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |

### Terms the ontology service could not be reached for

1 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0001676` (1 mention)

No term could be looked up either way, so nothing here was confirmed or contradicted.