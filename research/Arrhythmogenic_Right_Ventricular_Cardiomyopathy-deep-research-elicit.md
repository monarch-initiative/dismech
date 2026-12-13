---
provider: elicit
model: Elicit Research Report
cached: false
start_time: '2026-12-12T19:02:41.586535'
end_time: '2026-12-12T19:07:17.584230'
duration_seconds: 276.0
template_file: templates/disease_pathophysiology_research_elicit.md
template_sha: "bee10c0c4ca1a09cafc1fa7e9b94cd1af45dd93e"
template_variables:
  disease_name: arrhythmogenic right ventricular cardiomyopathy
  mondo_id: MONDO:0016587
  category: Mendelian
  causal_genes: PKP2, DSG2
  omim_id: not recorded
  synonyms: ARVD; arrhythmogenic RVD; arrhythmogenic right ventricular dysplasia;
    right ventricular dysplasia
provider_config:
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    max_search_papers: 50
    max_extract_papers: 10
    poll_interval: 30
    max_results: 20
    corpus: elicit
    search_mode: semantic
    type_tags: []
provider_instance_url: https://elicit.com/api/v2
provider_job_id: 5aab395e-db73-47a6-8f95-8185eeaa83d2
provider_job_url: https://elicit.com/review/5aab395e-db73-47a6-8f95-8185eeaa83d2
run_metadata:
  session_id: 5aab395e-db73-47a6-8f95-8185eeaa83d2
  title: Arrhythmogenic cardiomyopathy mechanisms
  max_search_papers: 50
  max_extract_papers: 10
citation_count: 10
reference_validation:
  total_references: 10
  verified: 10
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 10
  on_topic: 1
  validator_version: 0.8.0
---

## Question

What are the pathophysiological mechanisms of arrhythmogenic right ventricular cardiomyopathy (MONDO:0016587)? Cover the causal genes or triggers (recorded causal genes: PKP2, DSG2), the molecular and cellular pathways, the cell types and tissues involved, how these mechanisms produce the major clinical phenotypes and complications, and which mechanisms current or experimental treatments target.


## Output

# Arrhythmogenic cardiomyopathy mechanisms

Arrhythmogenic right ventricular cardiomyopathy (ARVC) is predominantly caused by mutations in genes encoding cardiac desmosomal proteins, with PKP2 (19–46% of cases) and DSG2 (2.5–10%) among the most frequently implicated[Karyn M. Austin et al., 2019]. Desmosomal mutations are identifiable in approximately half of affected individuals[M. Awad et al., 2008; Karyn M. Austin et al., 2019], and oligogenic inheritance — including compound and digenic heterozygosity — contributes to the variable penetrance characteristic of the disease[Tianhong Xu et al., 2010]. At the molecular level, desmosomal dysfunction disrupts multiple interconnected pathways: suppression of canonical Wnt/β-catenin signalling via GSK3β mislocalization promotes adipogenesis[M. Awad et al., 2008; Karyn M. Austin et al., 2019]; loss of PKP2 reduces transcription of calcium-cycling genes (Ryr2, Ank2, Cacna1c, Trdn) and calsequestrin-2 protein levels, producing intracellular calcium dysregulation[M. Cerrone et al., 2017]; and Cx43-dependent increases in membrane permeability further amplify calcium overload preferentially in right ventricular myocytes[Joon-Chul Kim et al., 2019]. Notably, ARVC-linked mutations impair mechanotransduction at intercalated discs rather than baseline cell–cell adhesion strength, with mechanical stress amplifying apoptosis[V. Hariharan et al., 2014], which may explain exercise-induced disease exacerbation. Myocyte necrosis has been identified as the initiating injury in a DSG2 mouse model, triggering inflammation, calcification, and fibrous replacement[K. Pilichou et al., 2009], while apoptotic and adipogenic markers are upregulated in human ARVC myocardium[D. Akdis et al., 2016].

These mechanisms converge to produce the cardinal clinical phenotypes: calcium dysregulation and arrhythmia susceptibility precede overt structural disease[M. Cerrone et al., 2017; Joon-Chul Kim et al., 2019], followed by progressive fibrofatty replacement, ventricular dysfunction, and risk of sudden death[K. Pilichou et al., 2009]. The right ventricular predominance appears to arise from post-transcriptional or biomechanical chamber-specific factors rather than differential gene expression[Joon-Chul Kim et al., 2019]. Preclinical therapeutic strategies target these pathways at multiple levels: GSK3β inhibition (SB216763) restores WNT signalling and normalizes mechanotransduction[V. Hariharan et al., 2014; Karyn M. Austin et al., 2019], Cx43 hemichannel blockade and PKC inhibition correct calcium dysregulation[Joon-Chul Kim et al., 2019], and flecainide suppresses catecholamine-induced arrhythmias[M. Cerrone et al., 2017]. However, all therapeutic evidence derives from animal or cell-culture models, and no clinical trial results are yet available[Karyn M. Austin et al., 2019; Maithili V N Dokuparti et al., 2005].

# Results

## Characteristics of Included Studies

| Study | Full text retrieved? | Study Design | Focus |
|----|----|----|----|
| M. Awad et al., 2008 | Yes | Narrative review | Genetic mutations, proposed pathogenic mechanisms, and clinical genetic testing in ARVD/C |
| Karyn M. Austin et al., 2019 | Yes | Narrative review | Molecular mechanisms of ACM including signalling pathways and preclinical therapeutic targets |
| Maithili V N Dokuparti et al., 2005 | Yes | Narrative literature review with proposed hypothesis | Etiopathogenesis of ARVC including desmosomal proteins, growth factors, and Ca2+ receptors |
| Tianhong Xu et al., 2010 | No | Observational genetic study of probands and family members | Compound and digenic heterozygosity in desmosomal genes as a basis for ARVC and reduced penetrance |
| V. Hariharan et al., 2014 | Yes | Controlled in-vitro experimental study using cultured neonatal rat ventricular myocytes | Mechanical stress responses and cell-cell adhesion in myocytes expressing ARVC-linked mutant desmosomal proteins |
| A. Christensen et al., 2010 | Yes | Observational cohort study at a single tertiary center | Desmosomal mutation spectrum and genotype-phenotype correlations in a Danish ARVC cohort |
| K. Pilichou et al., 2009 | Yes | Experimental controlled transgenic-mouse study plus single-proband pathological study | DSG2 mutation-driven myocyte necrosis as the initiating injury in ARVC |
| Joon-Chul Kim et al., 2019 | Yes | Controlled preclinical animal study using tamoxifen-activated PKP2 knockout mice | Early, RV-predominant calcium dysregulation preceding structural disease after PKP2 loss |
| D. Akdis et al., 2016 | No | Controlled observational study with mRNA/protein expression analysis | Myocardial expression profiles of junctional, ion-channel, apoptotic, and adipogenic molecules in ARVC/D |
| M. Cerrone et al., 2017 | Yes | Controlled experimental animal study using inducible PKP2 knockout mice; not randomized or blinded | PKP2 as a transcriptional regulator of calcium-cycling genes and a cause of arrhythmias preceding structural disease |

Three sources are narrative or hypothesis-driven reviews synthesizing existing evidence[M. Awad et al., 2008; Karyn M. Austin et al., 2019; Maithili V N Dokuparti et al., 2005], while seven are primary studies. Among the primary studies, four used animal or cell-based experimental models[V. Hariharan et al., 2014; K. Pilichou et al., 2009; Joon-Chul Kim et al., 2019; M. Cerrone et al., 2017], two were observational human genetic/clinical studies[Tianhong Xu et al., 2010; A. Christensen et al., 2010], and one was a controlled tissue-expression study comparing ARVC/D, dilated cardiomyopathy, and healthy control myocardium[D. Akdis et al., 2016]. Full texts were available for eight of the ten sources; for Xu et al. (2010) and Akdis et al. (2016), only the abstracts were available.

## Causal Genes and Genetic Architecture

Mutations in genes encoding the five major cardiac desmosomal proteins — plakophilin-2 (PKP2), desmoglein-2 (DSG2), desmoplakin (DSP), desmocollin-2 (DSC2), and junctional plakoglobin (JUP) — account for approximately 50% of clinically affected individuals[M. Awad et al., 2008; Karyn M. Austin et al., 2019]. PKP2 is the most commonly mutated gene in adult cohorts, with estimated frequencies of 19–46%, while DSG2 mutations are found in approximately 2.5–10% of cases[Karyn M. Austin et al., 2019]. In the Danish cohort studied by Christensen et al., desmosomal mutations were identified in 33% of patients across a wide spectrum of genes, with notable representation of JUP and DSC2 variants[A. Christensen et al., 2010]. Xu et al. identified PKP2 variants in 38 of 198 probands (19%)[Tianhong Xu et al., 2010]. Beyond the core desmosomal genes, earlier work also implicated the cardiac ryanodine receptor (RYR2) and TGFβ3, though TGFβ3 mutations were not detected in the Danish cohort[Maithili V N Dokuparti et al., 2005; A. Christensen et al., 2010].

A key feature of ARVC genetics is reduced penetrance and variable expressivity within families. Xu et al. demonstrated that compound heterozygosity (two variants in trans within PKP2) occurred in 9 of 38 PKP2-positive probands, and digenic heterozygosity (a second variant in another desmosomal gene) was present in 16 of 38 (42%)[Tianhong Xu et al., 2010]. Seven families in the Danish cohort carried more than one mutation, and double-mutation carrier phenotypes were clinically variable[A. Christensen et al., 2010]. These findings indicate that the genetic basis of ARVC frequently involves oligogenic inheritance, which may partly explain the low penetrance characteristic of the disease[Tianhong Xu et al., 2010].

## Molecular and Cellular Pathways

### Desmosomal Dysfunction and Mechanical Integrity

Desmosomal mutations are expected to compromise cell–cell adhesion at the intercalated disc, and this mechanical-weakness hypothesis has been a longstanding explanation for myocyte detachment and death[M. Awad et al., 2008; Karyn M. Austin et al., 2019]. However, Hariharan et al. showed that expression of ARVC-linked mutant plakoglobin or plakophilin in neonatal rat ventricular myocytes did not measurably reduce cell–cell adhesion strength, whereas siRNA knockdown of these proteins did weaken adhesion[V. Hariharan et al., 2014]. Instead, the mutant-expressing cells failed to increase junctional plakoglobin and N-cadherin signals in response to oscillatory shear stress, indicating that the defect may lie in mechanotransduction rather than baseline adhesive strength[V. Hariharan et al., 2014]. Mutant plakoglobin-expressing myocytes also showed increased apoptosis that was greatly amplified by shear stress[V. Hariharan et al., 2014]. These observations may help explain why strenuous exercise exacerbates disease progression in ARVC patients[M. Awad et al., 2008; V. Hariharan et al., 2014].

### WNT and Hippo–YAP Signalling

Plakoglobin-mediated suppression of canonical Wnt/β-catenin signalling has been proposed as a key adipogenic mechanism: nuclear translocation of plakoglobin displaces β-catenin, reducing canonical WNT target-gene transcription and potentially promoting differentiation toward an adipocyte lineage[M. Awad et al., 2008; Karyn M. Austin et al., 2019]. Additional pathways implicated in the adipogenic phenotype include the Hippo–Yes-associated protein (YAP), PPARγ, and microRNA signalling networks[Karyn M. Austin et al., 2019]. Reduced canonical WNT signalling and mislocalized GSK3β appear to be central to disease pathogenesis[Karyn M. Austin et al., 2019; V. Hariharan et al., 2014].

### Calcium Handling and Ion-Channel Disruption

Multiple studies converge on disrupted intracellular calcium homeostasis as a critical arrhythmogenic mechanism. Cerrone et al. demonstrated that loss of PKP2 in adult cardiomyocytes reduced transcription of calcium-cycling genes including Ryr2, Ank2, Cacna1c, and Trdn, as well as protein levels of calsequestrin-2 (Casq2)[M. Cerrone et al., 2017]. Kim et al. extended this finding by showing that PKP2 loss produced early, right-ventricle-predominant calcium dysregulation — including increased Ca2+ transient amplitude and duration, elevated cytoplasmic and sarcoplasmic reticulum Ca2+ concentrations, increased spontaneous Ca2+ release (sparks), and mitochondrial Ca2+ accumulation — all preceding overt structural cardiomyopathy[Joon-Chul Kim et al., 2019]. Altered RyR2 Ca2+ sensitivity and preferential phosphorylation in a domain known to modulate Ca2+ gating were also observed in PKP2-knockout RV myocytes[Joon-Chul Kim et al., 2019]. The earlier review by Dokuparti et al. had posited that RYR2 mutations disrupt coupled gating and cause after-depolarizations, leading first to arrhythmias and then to structural changes via altered intracellular Ca2+ levels[Maithili V N Dokuparti et al., 2005].

Connexin-43 (Cx43) also plays an important role. Kim et al. found an RV-predominant increase in membrane permeability that was at least partly Cx43-dependent; Cx43 ablation or hemichannel blockade with GAP19 mitigated the increased membrane permeability, cytoplasmic Ca2+ accumulation, and spark frequency[Joon-Chul Kim et al., 2019]. Reduced PKP2 expression may also alter Cx43 gap-junction function, contributing independently to arrhythmogenesis[M. Awad et al., 2008].

Akdis et al. provided complementary human tissue evidence: ARVC/D myocardial samples showed significantly increased phospholamban mRNA and protein expression relative to both DCM and healthy controls, suggesting upregulation of sarcolemmal calcium-channel regulation pathways[D. Akdis et al., 2016]. PKP2 mRNA and protein were specifically decreased in patients carrying PKP2 mutations[D. Akdis et al., 2016].

### Cell Death: Apoptosis and Necrosis

The mode of cardiomyocyte death in ARVC has been debated. Apoptosis has been observed in autopsy samples, and Dokuparti et al. highlighted it as a possible common final pathway across ARVC subtypes[Maithili V N Dokuparti et al., 2005]. The earlier review by Awad et al. noted that apoptosis is documented but its causal contribution remains uncertain[M. Awad et al., 2008]. In contrast, Pilichou et al. provided direct evidence from a DSG2 transgenic mouse model (N271S-dsg2) that myocyte necrosis — not apoptosis — is the key initiating injury, triggering an inflammatory response, massive calcification, fibrous repair, and myocardial atrophy in a dose-dependent dominant-negative manner[K. Pilichou et al., 2009]. Hariharan et al. separately demonstrated increased apoptosis under mechanical stress in cells expressing mutant plakoglobin[V. Hariharan et al., 2014], and Akdis et al. found upregulated tumor protein 53 apoptosis effector expression in ARVC/D myocardium[D. Akdis et al., 2016]. These data suggest that both necrotic and apoptotic cell death may contribute, potentially at different stages or under different triggers.

### Adipogenesis and Fibrosis

Fibrofatty replacement of myocardium is the histopathological hallmark of ARVC. Adipogenesis has been linked to suppressed canonical WNT signalling and activation of PPARγ[M. Awad et al., 2008; Karyn M. Austin et al., 2019]. Akdis et al. found increased expression of carnitine palmitoyltransferase 1β (CPT1β), a mitochondrial fatty acid oxidation enzyme, in ARVC/D myocardium, supporting a role for altered lipid metabolism in adipogenic transformation[D. Akdis et al., 2016]. Dokuparti et al. proposed that cardiac-resident Sca-1+ PDGFRα+ mesenchymal progenitors may be the cellular source of the fibroblasts and adipocytes in fibrofatty lesions, though their contribution in ARVC models remained unproven at the time of that review[Maithili V N Dokuparti et al., 2005]. Pilichou et al. documented the progression from necrosis through inflammation and calcification to fibrous tissue replacement and myocardial atrophy in the DSG2 mouse model[K. Pilichou et al., 2009].

## Right Ventricular Predominance

A distinctive feature of ARVC is its preferential involvement of the right ventricle. Kim et al. provided a mechanistic basis for this observation: at 14 days after PKP2 knockout — a time point preceding overt electrical or structural phenotypes — calcium dysregulation and increased membrane permeability were markedly more pronounced in RV myocytes than in LV myocytes, despite no relevant differences in transcript abundance between the two chambers[Joon-Chul Kim et al., 2019]. RNAseq showed comparable transcriptomic profiles, suggesting that the RV-predominant phenotype arises from post-transcriptional or functional differences rather than differential gene expression[Joon-Chul Kim et al., 2019]. Cerrone et al. similarly observed that catecholamine-inducible arrhythmias and structural changes appeared first in the RV before progressing to biventricular involvement[M. Cerrone et al., 2017].

## Clinical Phenotype Production

The molecular mechanisms described above converge to produce the cardinal clinical features of ARVC: ventricular arrhythmias, structural remodelling, and sudden cardiac death. The arrhythmogenic substrate appears to develop before overt structural disease. Both Cerrone et al. and Kim et al. demonstrated that calcium dysregulation and arrhythmia susceptibility precede cardiomyopathic changes in PKP2-deficient mice[M. Cerrone et al., 2017; Joon-Chul Kim et al., 2019]. In the DSG2 mouse model, sudden death occurred at young ages alongside spontaneous ventricular arrhythmias, cardiac dysfunction, and biventricular dilation and aneurysms[K. Pilichou et al., 2009]. The temporal sequence of disease expression — electrical instability followed by progressive structural deterioration — aligns with clinical observations that ARVC patients may experience life-threatening arrhythmias before detectable structural disease becomes apparent.

Environmental modifiers, including strenuous exercise and viral myocarditis, may worsen disease progression by increasing mechanical stress on already-compromised intercalated discs[M. Awad et al., 2008; V. Hariharan et al., 2014].

## Therapeutic Targets

| Target or Intervention | Mechanism of Action | Model System | Key Findings |
|----|----|----|----|
| SB216763 (GSK3β inhibitor) | Restores canonical WNT signalling | Cultured neonatal rat ventricular myocytes expressing mutant plakoglobin or plakophilin | Reversed abnormal shear-stress responses in mutant-expressing cells |
| Flecainide | Sodium channel blocker; anti-arrhythmic | PKP2-cKO mice challenged with isoproterenol (40 mg/kg bolus, ISO 15 min later) | Prevented isoproterenol-induced arrhythmia burden during 20-minute recording |
| GAP19 (Cx43 hemichannel blocker) | Blocks Cx43-dependent membrane permeability and Ca2+ entry | PKP2-cKO mouse myocytes | Normalized intracellular Ca2+ homeostasis |
| PKC inhibitors (GF 109203X, Calphostin C) | Represses Ca2+ spark frequency at comparable SR load | PKP2-cKO mouse myocytes | Normalized spark frequency |
| Ramipril (ACE inhibitor) | Targets myocardial remodelling | Planned clinical trial (BRAVE study) | No results reported; planned initiation January 2019 |

Preclinical data point to GSK3β inhibition as a promising strategy to restore WNT signalling and normalize mechanotransduction at the intercalated disc[Karyn M. Austin et al., 2019; V. Hariharan et al., 2014]. Separately, the finding that calcium dysregulation precedes structural disease has opened two additional therapeutic avenues: flecainide to suppress arrhythmias arising from disrupted calcium cycling[M. Cerrone et al., 2017], and Cx43 hemichannel or PKC inhibition to normalize Ca2+ handling at an earlier, pre-structural stage[Joon-Chul Kim et al., 2019]. All therapeutic evidence to date derives from animal or cell-culture models; no clinical trial results were reported in the included sources. Dokuparti et al. suggested that targeting the mechanisms underlying fibrofatty infiltration could be therapeutically beneficial but noted the absence of current treatments for ARVC[Maithili V N Dokuparti et al., 2005].

## Synthesis

The included studies are broadly consistent in identifying desmosomal gene mutations — particularly in PKP2 and DSG2 — as the predominant genetic cause of ARVC, with diagnostic yields near 50% in symptomatic cohorts[M. Awad et al., 2008; Karyn M. Austin et al., 2019; A. Christensen et al., 2010]. The apparent variation in mutation detection rates (19% for PKP2 alone in Xu et al.[Tianhong Xu et al., 2010] versus 33% across all desmosomal genes in Christensen et al.[A. Christensen et al., 2010]) reflects differences in the number of genes screened, cohort composition, and ascertainment criteria rather than genuine disagreement about the importance of desmosomal mutations.

The most substantive area of divergence concerns the relative contributions of different pathogenic mechanisms — specifically, mechanical adhesion failure versus signalling disruption versus calcium dysregulation as the primary driver of disease. The in-vitro work by Hariharan et al. challenges the mechanical-weakness hypothesis by showing preserved cell–cell adhesion strength in mutant-expressing cells, redirecting attention toward impaired mechanotransduction and GSK3β-mediated signalling[V. Hariharan et al., 2014]. Meanwhile, the PKP2-knockout mouse studies by Cerrone et al. and Kim et al. emphasize a transcriptional mechanism whereby PKP2 loss downregulates calcium-cycling genes, producing an arrhythmogenic substrate that precedes structural disease[M. Cerrone et al., 2017; Joon-Chul Kim et al., 2019]. These findings are not mutually exclusive: PKP2 loss may simultaneously impair intercalated-disc signalling and reduce transcription of calcium-handling genes, with the relative importance of each mechanism varying by disease stage — calcium dysregulation dominating the early, pre-structural arrhythmogenic phase and mechanical/signalling defects contributing to later progressive myocardial destruction.

The debate over the mode of cell death — apoptosis versus necrosis — also appears stage- and model-dependent. Pilichou et al. provided strong evidence that necrosis is the initiating injury in the DSG2 transgenic mouse[K. Pilichou et al., 2009], while Hariharan et al. and Akdis et al. documented apoptotic markers in cell culture and human tissue, respectively[V. Hariharan et al., 2014; D. Akdis et al., 2016]. These observations can be reconciled by recognizing that necrosis may predominate as the initial trigger of myocardial injury (consistent with the inflammatory response and calcification observed by Pilichou et al.[K. Pilichou et al., 2009]), while apoptosis may represent a secondary or concurrent process amplified by mechanical stress[V. Hariharan et al., 2014] or activated independently through p53-related pathways[D. Akdis et al., 2016].

The RV predominance of disease is mechanistically supported by Kim et al.'s demonstration that calcium dysregulation is asymmetrically distributed to RV myocytes despite equivalent transcriptomic profiles in both ventricles[Joon-Chul Kim et al., 2019], suggesting post-transcriptional or biomechanical factors — possibly including differences in wall stress or hemodynamic loading — underlie the chamber-specific vulnerability.

Overall, the evidence supports a multi-hit pathogenesis in which desmosomal gene mutations create a substrate of impaired intercalated-disc integrity, disrupted WNT and calcium-cycling signalling, and predisposition to cardiomyocyte death, with disease expression modulated by oligogenic inheritance[Tianhong Xu et al., 2010], environmental stressors such as exercise[M. Awad et al., 2008; V. Hariharan et al., 2014], and chamber-specific biomechanical factors[Joon-Chul Kim et al., 2019]. Therapeutic interventions that restore WNT signalling (GSK3β inhibition)[Karyn M. Austin et al., 2019; V. Hariharan et al., 2014], normalize calcium homeostasis (Cx43 blockade, PKC inhibition)[Joon-Chul Kim et al., 2019], or suppress the resulting arrhythmias (flecainide)[M. Cerrone et al., 2017] have shown preclinical efficacy, but translational clinical data remain absent from the current literature.

## References

1. M. Awad, H. Calkins, & D. Judge. (2008). Mechanisms of Disease: molecular genetics of arrhythmogenic right ventricular dysplasia/cardiomyopathy. Nature Clinical Practice Cardiovascular Medicine. https://doi.org/10.1038/ncpcardio1182
2. Karyn M. Austin, M. Trembley, Stephanie F. Chandler, S. Sanders, J. Saffitz, D. Abrams, & William T. Pu. (2019). Molecular mechanisms of arrhythmogenic cardiomyopathy. Nature Reviews Cardiology. https://doi.org/10.1038/s41569-019-0200-7
3. Maithili V N Dokuparti, P. R. Pamuru, B. Thakkar, Reena R. Tanjore, & P. Nallari. (2005). Etiopathogenesis of arrhythmogenic right ventricular cardiomyopathy. Journal of Human Genetics. https://doi.org/10.1007/s10038-005-0273-5
4. Tianhong Xu, Zhao Yang, M. Vatta, A. Rampazzo, G. Beffagna, K. Pillichou, S. Scherer, J. Saffitz, J. Kravitz, W. Zaręba, G. Danieli, Alessandra Lorenzon, A. Nava, B. Bauce, G. Thiene, C. Basso, H. Calkins, Kathleen Gear, F. Marcus, & J. Towbin. (2010). Compound and Digenic Heterozygosity Contributes to Arrhythmogenic Right Ventricular Cardiomyopathy. Journal of the American College of Cardiology. https://doi.org/10.1016/j.jacc.2009.11.020
5. V. Hariharan, A. Asimaki, Jarett E. Michaelson, Eva R. Plovie, C. Macrae, J. Saffitz, & Hayden Huang. (2014). Arrhythmogenic right ventricular cardiomyopathy mutations alter shear response without changes in cell-cell adhesion.. Cardiovascular Research. https://doi.org/10.1093/cvr/cvu212
6. A. Christensen, M. Benn, H. Bundgaard, A. Tybjærg-Hansen, S. Haunsø, & J. Svendsen. (2010). Wide spectrum of desmosomal mutations in Danish patients with arrhythmogenic right ventricular cardiomyopathy. Journal of Medical Genetics. https://doi.org/10.1136/jmg.2010.077891
7. K. Pilichou, C. Remme, C. Basso, M. E. Campian, S. Rizzo, P. Barnett, B. Scicluna, B. Bauce, M. V. D. van den Hoff, J. de Bakker, Hanno L. Tan, M. Valente, A. Nava, A. Wilde, A. Moorman, G. Thiene, & C. Bezzina. (2009). Myocyte necrosis underlies progressive myocardial dystrophy in mouse dsg2-related arrhythmogenic right ventricular cardiomyopathy. Journal of Experimental Medicine. https://doi.org/10.1084/jem.20090641
8. Joon-Chul Kim, M. Pérez-Hernández, Francisco J. Alvarado, S. Maurya, J. Montnach, Yan-Dong Yin, Ming-Liang Zhang, Xian-Ming Lin, C. Vasquez, A. Heguy, Feng-Xia Liang, S. Woo, Gregory E Morely, E. Rothenberg, A. Lundby, H. Valdivia, M. Cerrone, & M. Delmar. (2019). Disruption of Ca2+i homeostasis and Cx43 hemichannel function in the right ventricle precedes overt arrhythmogenic cardiomyopathy in PKP2-deficient mice. Circulation. https://doi.org/10.1161/CIRCULATIONAHA.119.039710
9. D. Akdis, A. Medeiros-Domingo, A. Gaertner-Rommel, Jeannette I. Kast, F. Enseleit, P. Bode, K. Klingel, R. Kandolf, F. Renois, L. Andréoletti, C. Akdiş, H. Milting, T. Lüscher, C. Brunckhorst, A. Saguner, & F. Duru. (2016). Myocardial expression profiles of candidate molecules in patients with arrhythmogenic right ventricular cardiomyopathy/dysplasia compared to those with dilated cardiomyopathy and healthy controls.. Heart Rhythm. https://doi.org/10.1016/j.hrthm.2015.11.010
10. M. Cerrone, J. Montnach, Xian-Ming Lin, Yan-Ting Zhao, Ming-Liang Zhang, E. Agulló-Pascual, Alejandra Leo-Macias, Francisco J. Alvarado, Igor Dolgalev, Thomas V. Karathanos, K. Malkani, C. V. van Opbergen, J. V. van Bavel, Hua-Qian Yang, C. Vasquez, D. Tester, S. Fowler, F. Liang, E. Rothenberg, A. Heguy, G. Morley, W. Coetzee, N. Trayanova, M. Ackerman, T. V. van Veen, H. Valdivia, & M. Delmar. (2017). Plakophilin-2 is required for transcription of genes that control calcium cycling and cardiac rhythm. Nature Communications. https://doi.org/10.1038/s41467-017-00127-0


## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 10 |
| Resolved | 10 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 10 |
| On topic | 1 |
| Off topic | 0 |

All extracted references resolved successfully.
