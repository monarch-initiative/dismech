# Citations for Research Query

**Query:** # Alternative Model Discovery Template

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

**Provider:** openscientist
**Generated:** 2026-12-05T04:30:23.275437

1. PMID:34280433
2. PMID:33756123
3. PMID:30712775
4. PMID:1249448
5. PMID:1100090
6. PMID:1159317
7. PMID:42069598
8. PMID:17452109
9. PMID:2367554
10. PMID:30704937
11. PMID:16127672
12. PMID:37392940
13. PMID:8413301
14. PMID:12950064
15. PMID:1939658
16. PMID:8325637
17. PMID:15677551
18. PMID:10464147
19. PMID:10869291
20. PMID:11320408
21. PMID:7072720
22. PMID:28093505
23. PMID:40540978
24. PMID:11826402
25. PMID:28874591
26. PMID:17003376
27. PMID:38900972
28. PMID:15831703
29. PMID:12735108
30. PMID:3195953
31. PMID:10985389
32. PMID:26839379
33. PMID:31076252
34. PMID:26300302
35. PMID:30391163
36. PMID:21627978
37. PMID:11831847
38. PMID:39824305
39. PMID:17261801
40. PMID:21529097
41. PMID:12003134
42. PMID:21864802
43. PMID:21448718
44. PMID:19802891
45. PMID:22191930
46. PMID:7947087