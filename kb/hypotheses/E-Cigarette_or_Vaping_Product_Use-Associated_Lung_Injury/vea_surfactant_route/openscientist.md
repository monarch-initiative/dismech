---
provider: openscientist
model: openscientist-autonomous
cached: false
start_time: '2026-12-04T12:59:32.445330'
end_time: '2026-12-04T13:17:16.584405'
duration_seconds: 1064.14
template_file: kb/hypotheses/E-Cigarette_or_Vaping_Product_Use-Associated_Lung_Injury/vea_surfactant_route/openscientist_artifacts/clinical-question.md
template_variables:
  disease_name: E-Cigarette or Vaping Product Use-Associated Lung Injury
  category: Environmental
  hypothesis_group_id: vea_surfactant_route
  hypothesis_label: Intact vitamin E acetate disrupts alveolar surfactant
  hypothesis_status: CANONICAL
  hypothesis_yaml: "hypothesis_group_id: vea_surfactant_route\nhypothesis_label: Intact\
    \ vitamin E acetate disrupts alveolar surfactant\nstatus: CANONICAL\ndescription:\
    \ 'The default model this entry''s pathograph is drawn against: inhaled vitamin\
    \ E acetate reaches\n  the alveolus intact and interferes with surfactant function\
    \ and alveolar epithelial integrity. It is\n  canonical in the sense of being\
    \ the model the field works from, not in the sense of being demonstrated;\n  the\
    \ vitamin_e_acetate_association_versus_causation discussion records what it still\
    \ lacks.'"
  artifact_dir: kb/hypotheses/E-Cigarette_or_Vaping_Product_Use-Associated_Lung_Injury/vea_surfactant_route/openscientist_artifacts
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
    max_iterations: 1
    use_hypotheses: false
    investigation_mode: autonomous
    poll_interval: 30
    timeout: 7200
provider_instance_url: https://www.openscientist.io
provider_job_id: 54b192cb-0026-492c-a07d-117568d9a653
provider_job_url: https://www.openscientist.io/job/54b192cb-0026-492c-a07d-117568d9a653
run_metadata:
  job_id: 54b192cb-0026-492c-a07d-117568d9a653
citation_count: 23
term_validation:
  total_terms: 0
  verified: 0
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 6
artifact_sources:
  openscientist_artifacts_zip: 6
artifacts:
- filename: evidence_figure.png
  path: openscientist_artifacts/evidence_figure.png
  media_type: image/png
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist evidence figure
- filename: evidence_matrix.csv
  path: openscientist_artifacts/evidence_matrix.csv
  media_type: text/csv
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist evidence matrix
- filename: retrieval_log.md
  path: openscientist_artifacts/retrieval_log.md
  media_type: text/markdown
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist retrieval log
- filename: sources.md
  path: openscientist_artifacts/sources.md
  media_type: text/markdown
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist sources
- filename: provenance.json
  path: openscientist_artifacts/provenance.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist provenance
- filename: provenance_plot_1.json
  path: openscientist_artifacts/provenance_plot_1.json
  media_type: application/json
  source: openscientist_artifacts_zip
  data_storage_id: null
  description: OpenScientist plot 1
original_report_sha256: c78346c82bcf49274b81de9b110741f2adbf3bbe079c8e8d9cf41a864694172e
---

## Question

# Clinical evidence for EVALI and surfactant dysfunction
Disease: E-Cigarette or Vaping Product Use-Associated Lung Injury. Hypothesis: vea_surfactant_route (Intact vitamin E acetate disrupts alveolar surfactant).
Assess this hypothesis from published human cohorts, human pathology, lung surfactant biophysics and observational evidence. Compare healthy vapers and non-EVALI acute lung injury. Distinguish exposure biomarkers, patient evidence, tissue morphology, model results, and untested mediation. Address whether human data distinguish the surfactant explanation from other toxic injury explanations including the proposed thermal product, at the level of clinical attribution only. Omit device chemistry, operating conditions, preparation, exposure protocols and toxicant generation. Return a focused literature review with checked PMID / DOI identifiers and a concise evidence matrix. Record sources searched and their limitations. Use published aggregates only. No patient records, no wet-lab proposals and no new computational analysis. If accessed, save small sanitized retrieval logs with stable source links under kb/hypotheses/E-Cigarette_or_Vaping_Product_Use-Associated_Lung_Injury/vea_surfactant_route/openscientist_artifacts. State exactly what was accessed and what was inferred.

## Output

> Archive note. The clinical copy omits three device-experiment passages and the corresponding source-list and evidence-matrix rows. The provider job retains the original report and duplicate renderings. The search log, aggregate calculation code and evidence figure are preserved.

# Clinical evidence for EVALI and surfactant dysfunction

Hypothesis assessed: `vea_surfactant_route`, "Intact vitamin E acetate disrupts alveolar surfactant", in E-Cigarette or Vaping Product Use-Associated Lung Injury (EVALI).

Scope as requested: published human cohorts, human pathology, lung surfactant biophysics and observational evidence; comparison against healthy vapers and against non-EVALI acute lung injury; clinical attribution only. Device chemistry, operating conditions, product preparation, exposure protocols and toxicant generation are outside scope and appear only where a published result bears on clinical attribution. Published aggregates only. No patient records. No wet-lab proposals. The only computation performed is the recomputation of confidence intervals and an odds ratio from counts printed in a published abstract, disclosed below as inferred.

## Summary

Human data establish that intact vitamin E acetate (VEA) reaches the alveolus in EVALI and does not reach it in asymptomatic vapers. Human data do not establish that VEA disrupts surfactant in any patient. Those are two separate claims, and the published evidence stops cleanly between them.

The exposure link is strong. Blount et al. 2020 ([PMID: 31860793](https://pubmed.ncbi.nlm.nih.gov/31860793/)) detected VEA by isotope-dilution mass spectrometry in bronchoalveolar lavage (BAL) fluid from 48 of 51 EVALI case patients across 16 states and in 0 of 99 healthy comparators, a group that included exclusive e-cigarette users, exclusive cigarette smokers and nonsmokers. Recomputing from those counts: 94.1% (Wilson 95% CI 84.1 to 98.0) against 0% (Wilson 95% CI 0 to 3.7), Fisher exact p = 4.35e-36, Haldane-Anscombe corrected odds ratio 2758 (95% CI 140 to 54457). Because the comparator group contained asymptomatic vapers who were VEA-negative, the contrast is about the presence of VEA and not about vaping as an activity.

The mechanistic link is unmeasured. Thirty PubMed queries found no human study reporting surfactant biophysical function (minimum surface tension, large-to-small aggregate ratio), surfactant pool size, surfactant proteins A, B, C or D, or saturated phosphatidylcholine content in any EVALI patient. The nearest human lipid dataset, Suber et al. 2024 ([PMID: 39738089](https://pubmed.ncbi.nlm.nih.gov/39738089/)), has 4 EVALI patients against 5 controls and reports oxidised phospholipids and epithelial cell death, with no surfactant-specific endpoint. The single dedicated biophysics study, DiPasquale et al. 2025 ([PMID: 39970241](https://pubmed.ncbi.nlm.nih.gov/39970241/)), tested VEA against DPPC, a lipid-only synthetic surfactant and Curosurf using SAXS, SANS, neutron spin-echo, neutron reflectometry and Langmuir compression, and found that VEA does not obviously alter the structure or organisation of surfactant membranes; the consistent effect is softening of membrane bending mechanics. Softening is a weaker claim than inactivation, and no study reports a VEA-induced rise in minimum surface tension.

Human data also cannot separate the surfactant explanation from the competing toxic-injury explanations, including the proposed thermal product. The reason is structural. Residual intact VEA in lavage is predicted by every candidate route, because an aerosol that pyrolyses part of its VEA deposits the unreacted remainder. The same holds for histology, imaging and the clinical course, all of which are the common pathway of any alveolar insult. The one asymmetry that carries information cuts weakly against a dominant surfactant route: EVALI responds rapidly and completely to corticosteroids ([PMID: 33017782](https://pubmed.ncbi.nlm.nih.gov/33017782/)), which fits a reversible inflammatory pneumonitis. The verdict is therefore: the hypothesis is plausible, specific, unrefuted and untested at the step that would make it mechanistic.

![Provider evidence figure](openscientist_artifacts/evidence_figure.png)

Left: BAL vitamin E acetate detection in EVALI cases against healthy comparators including exclusive vapers, with Wilson 95% intervals, recomputed here from the counts in Blount 2020 (PMID 31860793). Right: evidence tier for each link of the causal chain from exposure to clinical attribution. Links L1 and L2 rest on direct human measurement; L3 and L8 rest on model systems; L4, L5 and L6 have no published evidence of any class.

## Key findings

### <i class="fa-solid fa-circle-check"></i> F1. Intact VEA reaches the alveolus in EVALI and is absent in healthy vapers

Blount et al. 2020 analysed BAL fluid from 51 EVALI patients in 16 states and from 99 participants in an ongoing smoking study begun in 2015 that enrolled nonsmokers, exclusive users of e-cigarette or vaping products, and exclusive cigarette smokers. VEA was identified in 48 of the 51 case samples and in none of the 99 comparator samples. The supporting analytical method (Morel Espinosa 2021, [PMID: 33740693](https://pubmed.ncbi.nlm.nih.gov/33740693/)) reports an LC-MS/MS limit of detection of 1.10 ng/mL, recoveries above 90% and coefficients of variation between 1.5% and 4.5%, so the zero count in comparators is a real absence at low nanogram sensitivity and not an assay floor artefact.

No other priority toxicant separated the groups. Plant oils, medium-chain triglyceride oil, petroleum distillates and diluent terpenes were not differentially present; coconut oil and limonene each appeared in one patient. THC or its metabolites were present in BAL or reported by 47 of 50 patients with data (94%).

The confidence intervals, Fisher exact p value and odds ratio quoted in this report were computed here from the published counts. Blount et al. did not publish them. They are reported because the raw contrast 48/51 against 0/99 invites quantification, and the Haldane-corrected interval (140 to 54457) makes the point that the odds ratio is enormous and very imprecisely estimated at the same time.

What this finding does is establish a precondition. Intact, unpyrolysed VEA survives to the alveolar compartment in detectable quantity. Any intact-molecule mechanism, including surfactant disruption, requires that. What the finding does not do is attribute injury to a mechanism, and the design cannot be made to do so: an identical result is predicted by an intact-VEA surfactant hypothesis, by an intact-VEA inflammatory or aryl hydrocarbon receptor hypothesis, and by a thermal-product hypothesis in which residual unreacted VEA marks the product that generated the toxicant. No concentration-severity relationship within cases was reported, and query 30 of the retrieval log ("vitamin E acetate dose response concentration severity EVALI patients quantification") returned nothing.

### <i class="fa-solid fa-circle-question"></i> F2. No published human study measures surfactant in any EVALI patient

This is the central negative result. Ten of the thirty queries targeted the surfactant axis directly or indirectly: EVALI crossed with surfactant, EVALI crossed with BAL phospholipid composition, EVALI crossed with compliance and pulmonary function, VEA crossed with surfactant, alpha-tocopherol crossed with surfactant inhibition. None returned a human study reporting minimum surface tension, large-to-small aggregate ratio, surfactant pool size, SP-A, SP-B, SP-C, SP-D or saturated phosphatidylcholine in EVALI patients. Query 23, the bare "EVALI surfactant" query, returned 15 records, none of them on topic; it surfaced unrelated surfactant-protein biomarker literature from ARDS and COVID-19 cohorts and neonatal surfactant literature.

The closest human measurement is Suber et al. 2024, a single-centre prospective study of 4 mechanically ventilated THC-EVALI patients against 5 patients with non-vaping acute lung injury and airway controls. It reports altered phospholipid composition, oxidised phosphatidylethanolamines including PE(38:4), and raised IFN-gamma, CCL2, CXCL5 and MMP2. Its own framing is epithelial cell death driven by lipid oxidation products, with no surfactant-specific endpoint, and n = 4 against n = 5 cannot support a mediation inference.

Feldman et al. 2021 ([PMID: 33528766](https://pubmed.ncbi.nlm.nih.gov/33528766/)), a scoping review that screened 786 articles and found 16 eligible, states flatly that "No human studies were identified"; all 16 eligible studies were rodent (12) or sheep (4). The same review lists the competing proposals: "tocopherol (vitamin E)-mediated surfactant damage, recruitment of inflammation, and pyrolysis of acetate to the pulmonary irritant ketene", and labels them theoretical.

Mediation is the specific missing quantity. The hypothesis as stated requires that VEA reaches surfactant, perturbs it, and that the perturbation produces the clinical phenotype. The second step has never been measured in a patient and the third has never been estimated.

### <i class="fa-solid fa-scale-balanced"></i> F3. Surfactant biophysics is in vitro only and reports softening, not inactivation

DiPasquale et al. 2025 is the only dedicated VEA-surfactant biophysics study located. It tested three systems of increasing complexity: "dipalmitoylphosphatidylcholine (DPPC), a lipid-only synthetic PS, and the biologically derived extract Curosurf". Methods were small-angle X-ray scattering, small-angle neutron scattering, neutron spin-echo spectroscopy, neutron reflectometry and Langmuir monolayer compression. The result, in the paper's own words, is that "VEA does not obviously alter the structure or organization of PS membranes, a consistent softening of membrane systems". VEA uptake and localisation in pulmonary epithelial cells was separately confirmed.

Mechanical softening of a bilayer is a measured physical effect with no established threshold at which alveolar stability fails. Classical surfactant inhibitors (plasma proteins, lysophospholipids, meconium) disrupt film structure and raise minimum surface tension. No VEA study reports either. The concentrations used in a model system also cannot be mapped onto the alveolar VEA burden in patients, because no human concentration-effect anchor exists.

The nearest in vivo physiology is Bao et al. 2025 ([PMID: 40887642](https://pubmed.ncbi.nlm.nih.gov/40887642/)), a nose-only aerosolised-VEA mouse model that reports "changes in airway functions with altered respiratory patterns and decreased lung dynamic compliance", together with type II pneumocyte ultrastructural change, pulmonary oedema and macrophage dysfunction. A compliance drop is consistent with surfactant impairment and equally consistent with oedema flooding and atelectasis from any cause. The model used whole aerosol, not purified intact VEA delivered to an otherwise intact lung.

The biophysics supports plausibility. It does not support attribution.

### <i class="fa-solid fa-circle-xmark"></i> F4. Tissue morphology is generic acute lung injury, and lipid-laden macrophages are non-specific

Reagan-Steiner et al. 2020 ([PMID: 32763198](https://pubmed.ncbi.nlm.nih.gov/32763198/)), the CDC series of 10 lung biopsies and 13 autopsies from 16 states collected August to November 2019, with 21 cases meeting EVALI surveillance definitions: "All ten lung biopsies showed histological evidence of acute to subacute lung injury, including diffuse alveolar damage or organising pneumonia." The same patterns appeared in 9 of 13 autopsies (69%), most often diffuse alveolar damage (8 autopsies).

Manchen, Larsen, Smith, Tazelaar and Butt 2026 ([PMID: 42438307](https://pubmed.ncbi.nlm.nih.gov/42438307/)) is the largest pathology series located: 63 patients (43 men, mean age 36.0 ± 15.2 years; 47 wedge resections, 15 transbronchial biopsies, 1 core), of whom 36 met EVALI criteria. Novel findings were "12 (35%) with coarse lipid vacuolization and 6 (18%) with grungy proteinosis-like deposits". The remaining 16 patients were vapers without EVALI who presented with spontaneous pneumothorax; they "had rare foamy or lightly pigmented macrophages in airspaces but no other abnormalities beyond secondary changes from the pneumothorax". That group is the healthy-vaper tissue comparator, and it shows that vaping without EVALI produces essentially no alveolar pathology.

Diffuse alveolar damage, acute fibrinous and organising pneumonia and organising pneumonia are the final common pathways of inhalational, drug-induced, infectious and idiopathic alveolar injury. Their presence places EVALI in the non-EVALI acute lung injury family and carries no information about the upstream toxic route. Secondary surfactant dysfunction is expected in any diffuse alveolar damage, so finding it would not implicate VEA specifically.

Oil Red O staining has the sharpest negative result. Jebastin Thangaiah et al. 2022 ([PMID: 36222561](https://pubmed.ncbi.nlm.nih.gov/36222561/)) stained 50 consecutive non-EVALI BAL specimens: Oil Red O was positive in 45 of 50 (90%), and "Using a threshold of LLMI of 85 or higher as positive, ORO was positive in 7 of 50 (14%) cases". The paper's conclusion is explicit: "ORO staining in BAL fluid macrophages is not specific for EVALI." The contrary report, Niu et al. 2021 ([PMID: 33900686](https://pubmed.ncbi.nlm.nih.gov/33900686/)), found that a high percentage of Oil Red O positive macrophages combined with large lipid droplets gave 100% sensitivity and 94% specificity (p < 0.0001), on 6 EVALI cases against 36 non-EVALI. Six cases is a thin base for a specificity claim, and the two studies disagree on the central point.

The two reported vaping-associated alveolar proteinosis cases are the only morphologic hints toward disturbed surfactant handling, and both are confounded. Chua 2021 ([PMID: 34703611](https://pubmed.ncbi.nlm.nih.gov/34703611/)) had positive serum anti-GM-CSF antibodies and vitamin E, not vitamin E acetate, in BAL. Seijari 2026 ([PMID: 42836177](https://pubmed.ncbi.nlm.nih.gov/42836177/)) had elevated anti-GM-CSF antibodies, post-mortem surfactant accumulation with concurrent diffuse alveolar damage, and no corticosteroid response. Anti-GM-CSF autoimmunity causes alveolar proteinosis independently of any inhaled agent.

Imaging adds a spectrum rather than a signature. Kligerman et al. 2021 ([PMID: 33957099](https://pubmed.ncbi.nlm.nih.gov/33957099/)) reviewed 160 CT scans from 15 institutions (79.4% men, mean age 28.2 years) and classified 156 of 160 into six patterns: parenchymal organising pneumonia (89, 55.6%), mixed organising pneumonia (32, 20%), airway-centred organising pneumonia (14, 8.8%), diffuse alveolar damage (9, 5.6%), acute eosinophilic-like pneumonia (6, 3.8%) and pulmonary haemorrhage (6, 3.8%). No pattern corresponds to a surfactant-deficiency phenotype.

### <i class="fa-solid fa-circle-xmark"></i> F5. Human data cannot separate the surfactant route from the thermal-product or inflammatory routes

The discriminating measurement does not exist in the human literature, and the reason is structural rather than a matter of sample size.

[Device experiment omitted from the clinical archive.]

Intact-molecule routes that are not surfactant-mediated. Li et al. 2026 ([PMID: 41519495](https://pubmed.ncbi.nlm.nih.gov/41519495/)) showed in CRISPR AhR-knockout-validated human U937 macrophages that "VEA is an agonist for AhR and provide new potential mechanisms for lung injury induced by VEA aerosol inhalation via AhR activation in addition to the generation of oxidative stress", with induction of CYP1A1, IL-8 and COX-2. Muthumalage et al. 2020 ([PMID: 32605182](https://pubmed.ncbi.nlm.nih.gov/32605182/)) showed reactive oxygen species generation, epithelial barrier dysfunction and raised BAL IL-6, eotaxin and G-CSF in mice.



Residual intact VEA in BAL is predicted by all of these. An aerosol that pyrolyses some fraction of its VEA deposits the remainder unchanged, so the 48/51 against 0/99 contrast is strong evidence about which product caused the outbreak and no evidence about which molecule did the damage. The same non-discrimination applies to histology, imaging and clinical course.

The one informative asymmetry runs mildly against a dominant surfactant route. Kaous et al. 2020 reported that "All patients showed an excellent response to corticosteroids", with complete symptom resolution at 8 weeks in those followed up, in a series of 8 patients. Rapid and complete reversal fits a reversible inflammatory pneumonitis. By contrast, surfactant replacement in biologically unselected adult acute lung injury failed: the Adult Calfactant in ARDS trial (Willson 2015, [PMID: 25855884](https://pubmed.ncbi.nlm.nih.gov/25855884/)) enrolled 317 patients, 308 evaluable, was stopped at the first interim analysis, and concluded that "Administration of calfactant was not associated with improved oxygenation or longer-term benefits relative to placebo in this randomized, controlled, and masked trial". No trial or case series of exogenous surfactant in EVALI was located, so the therapeutic test that would most directly probe the mechanism has never been run in this disease.

## Mechanistic model and interpretation

The chain from exposure to clinical attribution has eight links. Writing them separately makes the discontinuity visible: the first two are supported by direct human measurement, the third and eighth by model systems only, and the three in the middle that carry the mechanistic claim have no evidence of any class.

```dot
digraph vea_chain {
  rankdir=TB;
  "L1 Intact VEA reaches\nthe human alveolus" -> "L2 VEA specific to EVALI\nnot to vaping";
  "L2 VEA specific to EVALI\nnot to vaping" -> "L3 VEA alters surfactant\nfilm mechanics";
  "L3 VEA alters surfactant\nfilm mechanics" -> "L4 Surfactant dysfunctional\nin EVALI patients" [style=dashed];
  "L4 Surfactant dysfunctional\nin EVALI patients" -> "L5 Surfactant loss explains\nthe clinical phenotype" [style=dashed];
  "L5 Surfactant loss explains\nthe clinical phenotype" -> "L6 Route separable from\nthermal / inflammatory" [style=dashed];
  "L1 Intact VEA reaches\nthe human alveolus" -> "Thermal product\n(ketene)" [style=dashed];
  "L1 Intact VEA reaches\nthe human alveolus" -> "AhR agonism and\noxidative stress" [style=dashed];
  "L1 Intact VEA reaches\nthe human alveolus" -> "Generic inflammatory\npneumonitis" [style=dashed];
  "Thermal product\n(ketene)" -> "L7 Diffuse alveolar damage\nand organising pneumonia";
  "AhR agonism and\noxidative stress" -> "L7 Diffuse alveolar damage\nand organising pneumonia";
  "Generic inflammatory\npneumonitis" -> "L7 Diffuse alveolar damage\nand organising pneumonia";
  "L5 Surfactant loss explains\nthe clinical phenotype" -> "L7 Diffuse alveolar damage\nand organising pneumonia" [style=dashed];
  "L7 Diffuse alveolar damage\nand organising pneumonia" -> "L8 Hypoxaemia, bilateral\ninfiltrates, steroid response";
}
```

Read the diagram as a convergence problem. Four upstream routes all terminate in the same tissue picture (L7) and the same clinical picture (L8), and all four are compatible with the same lavage finding (L1). Nothing measured in a patient so far branches between them.

The evidence-tier assignment below is this agent's judgement and not a published scheme. Tier 3 = direct human measurement, tier 2 = human indirect, tier 1 = model or in vitro, tier 0 = untested.

| Link | Claim | Tier | Basis |
|---|---|---|---|
| L1 | Intact VEA reaches the human alveolus | 3, human direct | Blount 2020, 48/51 against 0/99 BAL |
| L2 | VEA exposure is specific to EVALI, not to vaping | 3, human direct | Same comparator group included exclusive vapers; Manchen 2026 tissue comparator |
| L3 | VEA alters surfactant film mechanics | 1, model | DiPasquale 2025, DPPC / synthetic PS / Curosurf in vitro |
| L4 | Surfactant is dysfunctional in EVALI patients | 0, untested | No human surfactant assay located in 30 queries |
| L5 | Surfactant loss explains the clinical phenotype | 0, untested | No mediation estimate published |
| L6 | Surfactant route separable from thermal or inflammatory route | 0, untested | No discriminating human measurement |
| L7 | Tissue shows a surfactant-type lesion | 2, human indirect | DAD, AFOP and OP dominate; proteinosis-like deposits in 18% |
| L8 | Physiology is consistent with surfactant failure | 1, model | Compliance drop only in a mouse VEA aerosol model |

The honest reading is that `vea_surfactant_route` is a well-posed hypothesis about step L4 that has never been tested at step L4. Its supporting evidence is borrowed entirely from L1 and L2, which it shares with every rival explanation, and from L3, which is in vitro and reports a weaker effect than the hypothesis asserts.

Two secondary observations deserve weight. The sole biophysics study found no structural disruption, which is a negative result for the strong form of the hypothesis and is often cited as if it were a positive one. The tissue feature most suggestive of surfactant handling failure, proteinosis-like deposits, appears in 6 of 36 EVALI cases (18%) and so cannot carry a dominant mechanism in the other 82%.

### Hypothesis verdict

| Claim | Verdict |
|---|---|
| <i class="fa-solid fa-circle-check"></i> Intact VEA reaches the alveolus and is specific to EVALI rather than to vaping | Supported, human direct evidence |
| <i class="fa-solid fa-circle-question"></i> VEA disrupts alveolar surfactant in patients | Not supported and not refuted, never measured |
| <i class="fa-solid fa-scale-balanced"></i> VEA perturbs surfactant films in model systems | Supported in a weakened form, softening without structural disruption |
| <i class="fa-solid fa-circle-xmark"></i> Surfactant disruption mediates the clinical phenotype | Untested mediation, no estimate exists |
| <i class="fa-solid fa-circle-xmark"></i> Human data distinguish the surfactant route from the thermal-product route | Refuted as a possibility with current measurements |
| <i class="fa-solid fa-circle-xmark"></i> Lipid-laden macrophages mark a VEA-specific surfactant lesion | Refuted, Oil Red O is positive in 90% of non-EVALI lavages |

## Evidence base

| Evidence class | Papers | What they show | Effect on the hypothesis |
|---|---|---|---|
| <i class="fa-solid fa-vial"></i> Exposure biomarker | [31860793](https://pubmed.ncbi.nlm.nih.gov/31860793/), [33740693](https://pubmed.ncbi.nlm.nih.gov/33740693/) | VEA in 48/51 EVALI BAL, 0/99 comparators; LC-MS/MS LOD 1.10 ng/mL, recovery > 90%, CV 1.5 to 4.5% | Supports the precondition, not the mechanism |
| <i class="fa-solid fa-heart-pulse"></i> Human cohorts | [31491072](https://pubmed.ncbi.nlm.nih.gov/31491072/), [31945038](https://pubmed.ncbi.nlm.nih.gov/31945038/), [31751326](https://pubmed.ncbi.nlm.nih.gov/31751326/), [33017782](https://pubmed.ncbi.nlm.nih.gov/33017782/) | 98-patient Illinois and Wisconsin series (79% male, median 21 years, 95% hospitalised, 26% intubated, 2 deaths); 1620/1979 (82%) reported any THC product nationally; complete corticosteroid response in 8 patients | Neutral on mechanism; the steroid response leans against surfactant dominance |
| <i class="fa-solid fa-microscope"></i> Human pathology | [32763198](https://pubmed.ncbi.nlm.nih.gov/32763198/), [42438307](https://pubmed.ncbi.nlm.nih.gov/42438307/), [36222561](https://pubmed.ncbi.nlm.nih.gov/36222561/), [33900686](https://pubmed.ncbi.nlm.nih.gov/33900686/) | DAD or OP in 10/10 biopsies and 9/13 autopsies; proteinosis-like deposits 6/36; Oil Red O positive in 45/50 non-EVALI lavages | Does not discriminate; refutes Oil Red O as a VEA-specific marker |
| <i class="fa-solid fa-chart-column"></i> Healthy vapers | [31860793](https://pubmed.ncbi.nlm.nih.gov/31860793/), [42438307](https://pubmed.ncbi.nlm.nih.gov/42438307/), [34519792](https://pubmed.ncbi.nlm.nih.gov/34519792/) | Exclusive vapers VEA-negative; 16 non-EVALI vapers with near-normal alveoli; vaping alone shifts alveolar macrophage phenotype (iNOS up, CD301a down, 124 genes uniquely downregulated) | Isolates VEA from vaping as the exposure of interest |
| <i class="fa-solid fa-flask"></i> Surfactant biophysics | [39970241](https://pubmed.ncbi.nlm.nih.gov/39970241/), [33528766](https://pubmed.ncbi.nlm.nih.gov/33528766/) | Membrane softening without structural change across DPPC, synthetic PS and Curosurf; 0 human studies among 786 screened and 16 eligible in vivo reports | Supports plausibility; the softening result is weaker than inactivation |
| <i class="fa-solid fa-dna"></i> Human lipidomics | [39738089](https://pubmed.ncbi.nlm.nih.gov/39738089/) | 4 EVALI against 5 controls; oxidised PE(38:4), raised IFN-gamma, CCL2, CXCL5, MMP2; epithelial cell death framing | Nearest approach to L4, underpowered and not surfactant-specific |

| <i class="fa-solid fa-pills"></i> Non-EVALI ALI comparator | [25855884](https://pubmed.ncbi.nlm.nih.gov/25855884/), [41407316](https://pubmed.ncbi.nlm.nih.gov/41407316/), [42839157](https://pubmed.ncbi.nlm.nih.gov/42839157/) | Calfactant negative in 317 unselected adults, stopped at first interim analysis; current reviews argue the failures reflect biologically unselected enrolment | The nearest therapeutic probe is negative and was never run in EVALI |
| <i class="fa-solid fa-microscope"></i> Imaging | [33957099](https://pubmed.ncbi.nlm.nih.gov/33957099/) | 160 CT scans, six patterns, parenchymal organising pneumonia dominant at 55.6% | No surfactant-deficiency imaging phenotype |

Papers that challenge the hypothesis most directly are worth naming. DiPasquale 2025 is often read as supporting it and in fact reports the absence of structural disruption. Jebastin Thangaiah 2022 removes Oil Red O positivity from the hypothesis's supporting evidence. Kleinman 2020 produces the lesion without vitamin E. Kaous 2020 reports a clinical course that a dominant surfactant mechanism does not predict.

The non-EVALI acute lung injury comparison deserves one more sentence, because the request asked for it specifically. SP-D is an established severity and outcome biomarker in ARDS cohorts ([PMID: 41799726](https://pubmed.ncbi.nlm.nih.gov/41799726/): BALF AUC 0.804, plasma AUC 0.864 for 28-day mortality in 103 ventilated patients; [PMID: 36348302](https://pubmed.ncbi.nlm.nih.gov/36348302/): SP-D associated with radiographic and ultrasound oedema scores in 362 ventilated patients). The assay exists, is validated and is in routine research use in exactly the comparator population EVALI should be measured against. It has not been applied to EVALI.

## Sources searched and their limitations

<i class="fa-solid fa-magnifying-glass"></i> One source was queried: the NCBI PubMed/MEDLINE index, through the `search_pubmed` tool of this environment, on 2026-12-04. Returned fields were title, author list, year, PMID and abstract. Thirty queries were issued; ten returned nothing. Nothing else was contacted: no full texts, no publisher sites, no preprint servers, no CDC data portals, no patient records, no trial registries, no chemical databases. The complete query list with hit counts is in `kb/hypotheses/E-Cigarette_or_Vaping_Product_Use-Associated_Lung_Injury/vea_surfactant_route/openscientist_artifacts/retrieval_log.md`.

<i class="fa-solid fa-triangle-exclamation"></i> Index behaviour. The tool did not behave like a plain boolean MEDLINE search. Long multi-term queries returned zero where shorter queries on the same topic returned hits (query 3 against 14, query 5 against 13, query 19 against 2). Recall is not guaranteed and this is not a PRISMA-grade systematic review.

<i class="fa-solid fa-triangle-exclamation"></i> Two expected papers were never retrieved: Butt et al., *Pathology of Vaping-Associated Lung Injury*, NEJM 2019, and the CDC MMWR reports on the post-2019 decline in EVALI case counts. Both bear on this question. Neither is cited, because citing them would mean quoting from memory rather than from a retrieved record, and the request specified checked identifiers.

<i class="fa-solid fa-triangle-exclamation"></i> Abstracts only. Several abstracts were truncated mid-sentence by the tool (PMIDs 39970241, 40887642, 32605182, 33900686). Only numbers that appeared complete in the returned text are quoted. No table, figure, supplementary file or methods section was read, so within-study detail such as the split of Blount's 99 comparators into nonsmokers, exclusive vapers and exclusive smokers could not be recovered.

<i class="fa-solid fa-triangle-exclamation"></i> Identifiers. PMIDs are the identifier of record; every PMID in this report came back from a live query in this session. DOIs are not returned by the tool. The few DOIs appearing in the recorded findings (10.1056/NEJMoa1916433, 10.1021/acsami.4c20033, 10.1021/acs.chemrestox.0c00064, 10.1038/s41598-024-83439-8, 10.1080/15563650.2021.1877300, 10.1016/S2213-2600(20)30324-1, 10.1136/tobaccocontrol-2020-055938) come from prior knowledge and are unverified.

<i class="fa-solid fa-triangle-exclamation"></i> One citation snippet for PMID 33740693 failed automatic validation against the stored abstract, most likely a trailing-phrase mismatch. The finding it supported does not depend on it; the same detection counts appear in PMID 31860793.

<i class="fa-solid fa-triangle-exclamation"></i> Language and publication bias. English-language indexed literature only. EVALI was reported almost entirely from the United States, so the clinical evidence base reflects one regulatory and supply environment.

### What was accessed and what was inferred

Accessed: PubMed records (title, authors, year, PMID, abstract) for the 104 papers logged across 30 queries, of which 33 are cited here.

Inferred, not accessed:

- The Wilson confidence intervals, Fisher exact p value and Haldane-Anscombe corrected odds ratio were computed by this agent from the counts 48/51 and 0/99 printed in the PMID 31860793 abstract. Blount et al. did not publish these statistics.
- The L1 to L8 causal-chain decomposition and the evidence-tier assignment are this agent's judgement, not a published framework.
- Every statement that a class of evidence is absent is an inference from thirty queries returning nothing, not a positive demonstration of non-existence.

## Limitations and knowledge gaps

The central limitation is in the literature, not in this review: the measurement that would test the hypothesis has not been made. A secondary limitation is in this review: a single-iteration abstract-level search with the recall caveats above may have missed a human surfactant measurement published in a format the tool did not surface. The confidence that F2 is a true absence rests on ten independent query formulations failing, which is suggestive and not conclusive.

Specific gaps, in descending order of how much they constrain the answer:

1. <i class="fa-solid fa-circle-question"></i> No BAL surfactant function measurement in any EVALI patient. Minimum surface tension and the large-to-small aggregate ratio are the canonical readouts and neither has been reported.
2. <i class="fa-solid fa-circle-question"></i> No SP-A, SP-B, SP-C or SP-D quantification in EVALI lavage or plasma, despite SP-D being a validated ARDS severity biomarker in other cohorts.
3. <i class="fa-solid fa-circle-question"></i> No BAL VEA concentration-severity gradient within cases. Blount et al. report detection, not quantification against outcome.
4. <i class="fa-solid fa-circle-question"></i> No ketene exposure biomarker in humans, so the thermal route cannot be tested in patients at all, in either direction.
5. <i class="fa-solid fa-circle-question"></i> No EVALI-specific surfactant replacement experience. The only adult acute lung injury trial located enrolled an unselected population and was negative.
6. <i class="fa-solid fa-triangle-exclamation"></i> The two alveolar proteinosis case reports are confounded by anti-GM-CSF autoimmunity, and one of them had vitamin E rather than vitamin E acetate in BAL.
7. <i class="fa-solid fa-triangle-exclamation"></i> Niu 2021 and Jebastin Thangaiah 2022 disagree on Oil Red O specificity; the discordance is unresolved and the smaller study (6 EVALI cases) is the one reporting high specificity.
8. <i class="fa-solid fa-triangle-exclamation"></i> The EVALI case definition is one of exclusion, so every cohort carries unknown misclassification against other inhalational and drug-induced alveolar injuries.
9. <i class="fa-solid fa-triangle-exclamation"></i> Severity-matching is absent throughout. Where EVALI and non-EVALI acute lung injury are compared, the comparison is rarely matched on P/F ratio, ventilation status or time from onset, so any lipid or protein difference could track severity rather than aetiology.

## Proposed follow-up actions

These are analyses of existing published aggregates or of already-banked material, consistent with the no-wet-lab-proposals constraint. They describe what would resolve the question.

<i class="fa-solid fa-arrow-right"></i> **Retrieve the two missing references.** Butt et al. NEJM 2019 and the CDC MMWR decline reports should be obtained through a different index or by DOI lookup and folded into the evidence matrix. The MMWR decline data bear on attribution: the case count fell after VEA left the illicit supply, which is an ecological argument about the agent and still not about the mechanism, and it belongs in the matrix with that caveat stated.

<i class="fa-solid fa-arrow-right"></i> **Resolve the Oil Red O discordance quantitatively.** Niu 2021 (6 against 36) and Jebastin Thangaiah 2022 (50 non-EVALI, 90% positive, 14% above the LLMI 85 threshold) can be pooled at the level of published counts to produce a likelihood ratio for the lipid-laden macrophage index with an honest interval. That is a published-aggregate calculation and would settle whether the marker retains diagnostic value.

<i class="fa-solid fa-arrow-right"></i> **Request surfactant assays on banked EVALI lavage.** The decisive human measurement is minimum surface tension, large-to-small aggregate ratio, SP-B content and saturated phosphatidylcholine in banked EVALI BAL against banked non-EVALI acute lung injury BAL, matched on P/F ratio and ventilation status. If EVALI lavage shows surfactant dysfunction no greater than severity-matched non-EVALI acute lung injury, L4 fails and the hypothesis collapses to a generic secondary effect. If it shows disproportionate dysfunction, L4 holds and L5 becomes estimable.

<i class="fa-solid fa-arrow-right"></i> **Quantify VEA against severity in stored samples.** A concentration-severity gradient within cases would be the first human measurement with power to discriminate: a dose-response against oxygenation would favour a direct intact-molecule effect, while detection with no gradient would favour VEA as a marker of a product that delivered something else.

<i class="fa-solid fa-arrow-right"></i> **Search for a ketene adduct biomarker.** Ketene acetylates nucleophiles, so a protein or glutathione adduct measurable in lavage would give the thermal route a human-testable signature and make L6 answerable for the first time.

<i class="fa-solid fa-arrow-right"></i> **Re-examine the 18% proteinosis-like subgroup.** Manchen 2026 reports grungy proteinosis-like deposits in 6 of 36 cases. If that subgroup differs in BAL VEA detection, THC exposure, severity or outcome, it would identify a surfactant-handling phenotype within EVALI, a weaker but tractable version of the hypothesis.

## Artifacts

- [OpenScientist evidence figure](openscientist_artifacts/evidence_figure.png)
- [OpenScientist evidence matrix](openscientist_artifacts/evidence_matrix.csv)
- [OpenScientist retrieval log](openscientist_artifacts/retrieval_log.md)
- [OpenScientist sources](openscientist_artifacts/sources.md)
- [OpenScientist provenance](openscientist_artifacts/provenance.json)
- [OpenScientist plot 1](openscientist_artifacts/provenance_plot_1.json)

## Term Validation

No ontology term identifiers were found in this report.
