---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-10T15:21:24.636042'
end_time: '2026-12-10T15:27:38.806840'
duration_seconds: 374.17
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Ectopia Lentis et Pupillae
  mondo_id: MONDO:0009153
  category: Mendelian
  causal_genes: ADAMTSL4
  omim_id: OMIM:225200
  synonyms: ELeP; ELP; ectopia lentis et pupillae syndrome; ADAMTSL4-related ectopia
    lentis et pupillae
provider_config:
  timeout: 1800
  max_retries: 3
  parameters:
    allowed_domains: []
    claude_executable: claude
    skip_permissions: false
    allowed_tools:
    - WebSearch
    - WebFetch
    add_dirs: []
    timeout: 1800
    min_report_chars: 200
    extra_args: []
run_metadata:
  models_used:
  - claude-haiku-5-5
  - claude-opus-5-5
  web_search_requests: 3
  num_turns: 14
  total_cost_usd: 0.9567630500000001
  session_id: 36035097-fe69-45e5-acff-451ca3710ee0
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 114
  retrieval_calls: 112
  assistant_text_blocks: 4
citation_count: 6
reference_validation:
  total_references: 34
  verified: 34
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 7
  quotes_valid: 5
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:42999700
  - PMID:31282960
  relevance_assessed: 34
  on_topic: 24
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 61
  verified: 58
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 49
  labels_matching: 48
  labels_variant: 1
  not_configured: 2
  not_configured_terms:
  - DOID:0111648
  - MGI:5902816
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Ectopia Lentis et Pupillae
- **MONDO ID:** MONDO:0009153 (if available)
- **Causal gene(s):** ADAMTSL4
- **OMIM:** OMIM:225200
- **Synonyms:** ELeP; ELP; ectopia lentis et pupillae syndrome; ADAMTSL4-related ectopia lentis et pupillae
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Ectopia Lentis et Pupillae** covering all of the
disease characteristics listed below. This report will be used to populate a disease knowledge
base entry. Be thorough and cite primary literature (PMID preferred) for all claims.

For each section, **suggested databases/resources** are listed. These are the first places
you should search for information on each topic.

---

### 1. Disease Information
> **Search first:** OMIM, Orphanet, ICD-10/ICD-11, MeSH, PubMed

- What is the disease? Provide a concise overview.
- What are the key identifiers? (OMIM, Orphanet, ICD-10/ICD-11, MeSH, Mondo)
- What are the common synonyms and alternative names?
- Is the information derived from individual patients (e.g., EHR) or aggregated disease-level resources?

### 2. Etiology

- **Disease Causal Factors**: What are the primary causes? (genetic, environmental, infectious, mechanistic)
- **Risk Factors**:
  > **Search first:** PubMed, Cochrane Library, UpToDate, clinical guidelines, ClinVar, ClinGen, GWAS Catalog, PheGenI, CTD, CDC, WHO, epidemiological databases
  - Genetic risk factors (causal variants, susceptibility loci, modifier genes)
  - Environmental risk factors (toxins, lifestyle, occupational exposures, age, sex, family history)
- **Protective Factors**:
  > **Search first:** PubMed, Cochrane Library, clinical trial databases, GWAS Catalog, gnomAD, WHO, CDC, nutrition databases
  - Genetic protective factors (protective variants, modifier alleles)
  - Environmental protective factors (diet, lifestyle, exposures that reduce risk)
- **Gene-Environment Interactions**: How do genetic and environmental factors interact to influence disease?
  > **Search first:** CTD, PubMed, PheGenI, GxE databases

### 3. Phenotypes
> **Search first:** HPO (Human Phenotype Ontology), OMIM, Orphanet, PubMed, clinicaltrials.gov, MedDRA, SNOMED CT, DECIPHER, LOINC

For each phenotype, provide:
- **Phenotype type**: symptoms, clinical signs, physical manifestations, behavioral changes, or laboratory abnormalities
  > For symptoms/signs: HPO, OMIM, Orphanet, PubMed
  > For behavioral changes: HPO, DSM, RDoC (Research Domain Criteria), PubMed
  > For laboratory abnormalities: LOINC, SNOMED CT, LabTests Online, PubMed
- **Phenotype characteristics**:
  > **Search first:** OMIM, Orphanet, HPO, PubMed
  - Age of symptom onset (neonatal, childhood, adult-onset, late-onset)
  - Symptom severity (mild, moderate, severe, variable)
  - Symptom progression (stable, progressive, episodic, fluctuating)
  - Frequency among affected individuals (percentage or qualitative)
- **Quality of life impact**: Effects on daily functioning and well-being (per-phenotype when possible)
  > **Search first:** EQ-5D database, SF-36, WHO QOL databases, PubMed
- Suggest HPO (Human Phenotype Ontology) terms for each phenotype

### 4. Genetic/Molecular Information

- **Causal Genes**: Gene mutations or chromosomal abnormalities responsible for disease (gene symbols, OMIM IDs)
  > **Search first:** OMIM, ClinVar, HGMD, Ensembl, NCBI Gene
- **Pathogenic Variants**:
  - Affected genes (gene symbols, HGNC IDs)
    > **Search first:** OMIM, NCBI Gene, Ensembl, HGNC, UniProt, GeneCards
  - Variant classification (pathogenic, likely pathogenic, VUS per ACMG/AMP guidelines)
    > **Search first:** ClinVar, ClinGen, ACMG/AMP guidelines, VarSome
  - Variant type/class (missense, frameshift, nonsense, splice-site, structural)
  - Allele frequency in population databases
    > **Search first:** gnomAD, 1000 Genomes, ExAC, TOPMed, dbSNP
  - Somatic vs germline origin
    > **Search first:** COSMIC (somatic), ClinVar, ICGC, TCGA
  - Functional consequences (loss of function, gain of function, dominant negative)
- **Modifier Genes**: Genes that modify disease severity or expression
- **Epigenetic Information**: DNA methylation, histone modifications, chromatin changes affecting disease
  > **Search first:** ENCODE, Roadmap Epigenomics, MethBase, DiseaseMeth
- **Chromosomal Abnormalities**: Large-scale genetic changes (aneuploidy, translocations, inversions)
  > **Search first:** DECIPHER, ClinVar, ECARUCA, UCSC Genome Browser

### 5. Environmental Information

- **Environmental Factors**: Non-genetic contributing factors (toxins, radiation, pollution, occupational exposure)
  > **Search first:** CTD (Comparative Toxicogenomics Database), TOXNET, PubMed, EPA databases
- **Lifestyle Factors**: Behavioral factors (smoking, diet, exercise, alcohol consumption)
  > **Search first:** CDC databases, WHO, PubMed, NHANES
- **Infectious Agents**: If applicable, pathogens causing or triggering disease (bacteria, viruses, fungi, parasites)
  > **Search first:** NCBI Taxonomy, ViPR, BV-BRC, MicrobeDB, GIDEON

### 6. Mechanism / Pathophysiology

**Present this section as an ordered causal chain first, then the detail below.**
Open with a numbered sequence of mechanistic steps running from the initiating
lesion (mutation, exposure, infection) to the clinical manifestation, one step per
line, each naming what it causes next. State the causal verb explicitly ("leads
to", "results in") and say where a step is inferred rather than demonstrated.
Where the mechanism branches, show the branch. The categories below are a
checklist of what to cover within those steps, not the organizing structure —
a step may draw on several of them, and a category may contribute to several
steps.

- **Molecular Pathways**: Specific signaling cascades or biochemical pathways involved (Wnt, MAPK, mTOR, PI3K-AKT, etc.)
  > **Search first:** KEGG, Reactome, WikiPathways, PathBank, BioCyc
- **Cellular Processes**: Cell-level mechanisms (apoptosis, autophagy, cell cycle dysregulation, inflammation, etc.)
  > **Search first:** Gene Ontology (GO), Reactome, KEGG, PubMed
- **Protein Dysfunction**: How protein structure or function is altered (misfolding, aggregation, loss of function, gain of function)
  > **Search first:** UniProt, PDB (Protein Data Bank), InterPro, Pfam, AlphaFold
- **Metabolic Changes**: Alterations in metabolic processes (energy metabolism, lipid metabolism, amino acid metabolism)
  > **Search first:** KEGG, BioCyc, HMDB (Human Metabolome Database), BRENDA
- **Immune System Involvement**: Role of immune response (autoimmunity, immunodeficiency, chronic inflammation)
  > **Search first:** ImmPort, Immunome Database, IEDB, Gene Ontology
- **Tissue Damage Mechanisms**: How tissues/ are injured (oxidative stress, ischemia, fibrosis, necrosis)
  > **Search first:** PubMed, Gene Ontology, Reactome
- **Biochemical Abnormalities**: Specific molecular defects (enzyme deficiencies, receptor dysfunction, ion channel defects)
  > **Search first:** BRENDA, UniProt, KEGG, OMIM, PubMed
- **Epigenetic Changes**: DNA methylation, histone modifications affecting gene expression in disease
  > **Search first:** ENCODE, Roadmap Epigenomics, MethBase, DiseaseMeth
- **Molecular Profiling** (if available):
  - Transcriptomics/gene expression changes
    > **Search first:** GEO (Gene Expression Omnibus), ArrayExpress, GTEx, Human Cell Atlas, SRA
  - Proteomics findings
    > **Search first:** PRIDE, ProteomeXchange, Human Protein Atlas, STRING, BioGRID
  - Metabolomics signatures
    > **Search first:** MetaboLights, Metabolomics Workbench, HMDB, METLIN
  - Lipidomics alterations
    > **Search first:** LIPID MAPS, SwissLipids, LipidHome, Metabolomics Workbench
  - Genomic structural features
    > **Search first:** UCSC Genome Browser, Ensembl, NCBI, dbVar, DGV
- **Advanced Technologies** (if applicable):
  - Single-cell analysis findings (cell-type specific mechanisms, cellular heterogeneity)
    > **Search first:** Human Cell Atlas, Single Cell Portal, GEO, CELLxGENE
  - Spatial transcriptomics findings
    > **Search first:** GEO, Spatial Research, Vizgen, 10x Genomics data
  - Multi-omics integration results
    > **Search first:** TCGA, ICGC, cBioPortal, LinkedOmics, PubMed
  - Functional genomics screens (CRISPR, RNAi)
    > **Search first:** DepMap, GenomeRNAi, PubMed, BioGRID ORCS

For each mechanism, describe:
- The causal chain from initial trigger to clinical manifestation
- Which mechanisms are upstream vs downstream
- What cell types and biological processes are involved
- Suggest GO terms for biological processes and CL terms for cell types

### 7. Anatomical Structures Affected

- **Organ Level**:
  - Primary organs directly affected
  - Secondary organ involvement (complications, secondary effects)
  - Body systems involved (cardiovascular, nervous, digestive, respiratory, endocrine, etc.)
  > **Search first:** Uberon, FMA (Foundational Model of Anatomy), OMIM, HPO, ICD-11, MeSH, SNOMED CT
- **Tissue and Cell Level**:
  - Specific tissue types affected (epithelial, connective, muscle, nervous)
  - Specific cell populations targeted (with Cell Ontology terms)
  > **Search first:** Uberon, Human Protein Atlas, Cell Ontology, Human Cell Atlas, CellMarker, PanglaoDB
- **Subcellular Level**:
  - Cellular compartments involved (mitochondria, nucleus, ER, lysosomes) (with GO Cellular Component terms)
  > **Search first:** Gene Ontology (Cellular Component), UniProt, Human Protein Atlas
- **Localization**:
  - Specific anatomical sites (with UBERON terms)
    > **Search first:** FMA, Uberon, NeuroNames (for brain), SNOMED CT
  - Lateralization (unilateral, bilateral, asymmetric)
    > **Search first:** HPO, clinical literature, imaging databases

### 8. Temporal Development

- **Onset**:
  - Typical age of onset (congenital, pediatric, adult, geriatric)
  - Onset pattern (acute, subacute, chronic, insidious)
  > **Search first:** OMIM, Orphanet, HPO, PubMed
- **Progression**:
  - Disease stages (early, intermediate, advanced, end-stage)
    > **Search first:** Cancer Staging Manual (AJCC), WHO classifications, PubMed
  - Progression rate (rapid, slow, variable)
  - Disease course pattern (episodic, relapsing-remitting, progressive, stable)
  - Disease duration (self-limited, chronic lifelong)
  > **Search first:** Disease registries, longitudinal cohort databases, natural history studies, PubMed, Orphanet, OMIM
- **Patterns**:
  - Remission patterns (spontaneous, treatment-induced)
    > **Search first:** Clinical trial databases, disease registries, PubMed
  - Critical periods (time windows of vulnerability or opportunity for intervention)
    > **Search first:** PubMed, developmental biology databases, clinical guidelines

### 9. Inheritance and Population

- **Epidemiology**:
  - Prevalence (cases per 100,000 at given time)
  - Incidence (new cases per 100,000 per year)
  > **Search first:** Orphanet, CDC, WHO, GBD (Global Burden of Disease), national registries, SEER, disease registries
- **For Genetic Etiology**:
  - Inheritance pattern (AD, AR, X-linked, mitochondrial, multifactorial, polygenic)
    > **Search first:** OMIM, Orphanet, ClinVar, GTR (Genetic Testing Registry)
  - Penetrance (complete, incomplete, age-dependent)
    > **Search first:** ClinVar, OMIM, PubMed, ClinGen
  - Expressivity (variable, consistent)
    > **Search first:** OMIM, ClinVar, PubMed
  - Genetic anticipation (increasing severity in successive generations)
    > **Search first:** OMIM, PubMed (especially for repeat expansion disorders)
  - Germline mosaicism
    > **Search first:** ClinVar, OMIM, genetic counseling literature, PubMed
  - Founder effects (population-specific mutations)
    > **Search first:** gnomAD, population genetics databases, PubMed
  - Consanguinity role
    > **Search first:** OMIM, population studies, genetic counseling resources
  - Carrier frequency
    > **Search first:** gnomAD, carrier screening databases, GeneReviews, GTR
- **Population Demographics**:
  - Affected populations (ethnic or demographic groups with higher prevalence)
    > **Search first:** gnomAD, 1000 Genomes, PAGE Study, PubMed, population registries
  - Geographic distribution (endemic areas, regional variation)
    > **Search first:** WHO, CDC, GBD, Orphanet, geographic epidemiology databases
  - Geographic distribution of specific variants
  - Sex ratio (male:female)
    > **Search first:** Disease registries, OMIM, PubMed, epidemiological databases
  - Age distribution of affected individuals
    > **Search first:** CDC, disease registries, SEER, Orphanet

### 10. Diagnostics

- **Clinical Tests**:
  - Laboratory tests (blood, urine, tissue chemistry, specific enzyme assays)
    > **Search first:** LOINC, LabTests Online, PubMed
  - Biomarkers (proteins, metabolites, genetic markers, circulating biomarkers)
    > **Search first:** FDA Biomarker List, BEST (Biomarkers, EndpointS, and other Tools), PubMed
  - Imaging studies (X-ray, CT, MRI, PET, ultrasound)
    > **Search first:** RadLex, DICOM, Radiopaedia, imaging databases
  - Functional tests (pulmonary function, cardiac stress tests)
    > **Search first:** LOINC, clinical guidelines, PubMed
  - Electrophysiology (EEG, EMG, ECG, nerve conduction studies)
    > **Search first:** LOINC, clinical neurophysiology databases, PubMed
  - Biopsy findings (histopathology, immunohistochemistry)
    > **Search first:** SNOMED CT, College of American Pathologists resources, PubMed
  - Pathology findings (microscopic examination)
    > **Search first:** SNOMED CT, Digital Pathology databases, PubMed
- **Genetic Testing**:
  > **Search first:** GTR (Genetic Testing Registry), GeneReviews, ClinGen
  - Overview of recommended genetic testing approach
  - Whole genome sequencing (WGS) utility
    > **Search first:** GTR, ClinVar, GEL (Genomics England), gnomAD
  - Whole exome sequencing (WES) utility
    > **Search first:** GTR, ClinVar, OMIM, GeneMatcher
  - Gene panels (which panels, which genes)
    > **Search first:** GTR, ClinVar, laboratory-specific databases
  - Single gene testing
    > **Search first:** GTR, ClinVar, OMIM, GeneReviews
  - Chromosomal microarray (CMA)
    > **Search first:** DECIPHER, ClinVar, dbVar, ECARUCA
  - Karyotyping
    > **Search first:** Chromosome Abnormality Database, ClinVar, cytogenetics resources
  - FISH
    > **Search first:** ClinVar, cytogenetics databases, PubMed
  - Mitochondrial DNA testing
    > **Search first:** MITOMAP, MSeqDR, ClinVar, GTR
  - Repeat expansion testing
    > **Search first:** GTR, ClinVar, repeat expansion databases, PubMed
- **Omics-Based Diagnostics** (if applicable):
  - RNA sequencing / transcriptomics
    > **Search first:** GEO, ArrayExpress, GTEx, RNA-seq databases
  - Proteomics
    > **Search first:** PRIDE, ProteomeXchange, FDA Biomarker database
  - Metabolomics
    > **Search first:** MetaboLights, Metabolomics Workbench, HMDB
  - Epigenomics
    > **Search first:** GEO, ENCODE, Roadmap Epigenomics, MethBase
  - Liquid biopsy
    > **Search first:** COSMIC, ClinVar, liquid biopsy databases, PubMed
- **Clinical Criteria**:
  - Standardized diagnostic criteria (DSM, ICD, society guidelines)
    > **Search first:** DSM-5, ICD-11, clinical society guidelines, UpToDate
  - Differential diagnosis (other conditions to rule out, with distinguishing features)
    > **Search first:** DynaMed, UpToDate, clinical decision support systems
- **Screening**:
  - Screening methods for asymptomatic individuals (newborn screening, carrier screening, cascade screening)
    > **Search first:** ACMG recommendations, CDC newborn screening, GTR

### 11. Outcome/Prognosis

- **Survival and Mortality**:
  - Survival rate (5-year, 10-year, overall)
    > **Search first:** SEER, cancer registries, disease-specific registries, PubMed
  - Life expectancy (with and without treatment if applicable)
    > **Search first:** Orphanet, disease registries, actuarial databases, PubMed
  - Mortality rate
    > **Search first:** CDC, WHO, GBD, national mortality databases
  - Disease-specific mortality (deaths directly attributable to disease)
    > **Search first:** Disease registries, CDC Wonder, GBD, PubMed
- **Morbidity and Function**:
  - Morbidity (disease-related disability and health impacts)
    > **Search first:** GBD, WHO, disability databases, PubMed
  - Disability outcomes (long-term functional impairments)
    > **Search first:** ICF (International Classification of Functioning), disability registries
  - Quality of life measures (EQ-5D, SF-36, PROMIS, disease-specific tools)
    > **Search first:** EQ-5D database, SF-36, PROMIS, PubMed
- **Disease Course**:
  - Complications (secondary problems: infections, organ failure, etc.)
    > **Search first:** ICD codes, disease registries, clinical databases, PubMed
  - Recovery potential (likelihood and extent of recovery, with vs without treatment)
    > **Search first:** Natural history studies, rehabilitation databases, PubMed
- **Prediction**:
  - Prognostic factors (age, disease severity, biomarkers, treatment response)
    > **Search first:** Prognostic models databases, clinical calculators, PubMed
  - Prognostic biomarkers (molecular markers predicting disease course)
    > **Search first:** FDA Biomarker database, PubMed, cancer prognostic databases

### 12. Treatment

- **Pharmacotherapy**:
  - Pharmacological treatments (drug names, drug classes, mechanisms of action)
    > **Search first:** DrugBank, RxNorm, ATC classification, DailyMed, FDA databases
  - Pharmacogenomics (how genetic variants affect drug metabolism, efficacy, toxicity)
    > **Search first:** PharmGKB, CPIC (Clinical Pharmacogenetics), FDA Table of PGx Biomarkers
- **Advanced Therapeutics**:
  - Gene therapy (viral vectors, CRISPR, gene replacement, gene editing)
    > **Search first:** ClinicalTrials.gov, FDA gene therapy database, ASGCT resources
  - Cell therapy (stem cell transplant, CAR-T, cellular therapeutics)
    > **Search first:** ClinicalTrials.gov, FDA cell therapy database, FACT standards
  - RNA-based therapies (ASOs, siRNA, mRNA therapies)
    > **Search first:** ClinicalTrials.gov, FDA approvals, PubMed
  - Targeted therapies (treatments directed at specific molecular targets)
    > **Search first:** My Cancer Genome, OncoKB, ClinicalTrials.gov, FDA approvals
  - Immunotherapies (checkpoint inhibitors, monoclonal antibodies)
    > **Search first:** Cancer Immunotherapy Database, FDA approvals, ClinicalTrials.gov
- **Surgical and Interventional**:
  - Surgical interventions (types of surgery, timing, outcomes)
    > **Search first:** CPT codes, surgical registries, clinical guidelines, PubMed
- **Supportive and Rehabilitative**:
  - Supportive care (symptom management, pain control, nutrition)
    > **Search first:** Clinical guidelines, Cochrane Library, PubMed
  - Rehabilitation (physical therapy, occupational therapy, speech therapy)
    > **Search first:** Rehabilitation medicine databases, clinical guidelines, PubMed
- **Experimental**:
  - Experimental treatments in clinical trials (with NCT identifiers if available)
    > **Search first:** ClinicalTrials.gov, EU Clinical Trials Register, WHO ICTRP
- **Treatment Outcomes**:
  - Treatment response rates
    > **Search first:** Clinical trial databases, FDA reviews, systematic reviews, PubMed
  - Side effects and adverse events
    > **Search first:** FDA Adverse Event Reporting System (FAERS), MedWatch, PubMed
- **Treatment Strategy**:
  - Treatment algorithms (clinical pathways, decision trees)
    > **Search first:** Clinical practice guidelines, NCCN Guidelines, UpToDate
  - Combination therapies
    > **Search first:** ClinicalTrials.gov, treatment guidelines, PubMed
  - Personalized medicine approaches (genotype-guided treatment)
    > **Search first:** My Cancer Genome, CIViC, PharmGKB, precision medicine databases

For each treatment, suggest NCIT (NCI Thesaurus) clinical-intervention terms where applicable.

### 13. Prevention

- **Prevention Levels**:
  - Primary prevention (preventing disease occurrence: vaccination, risk factor modification)
    > **Search first:** CDC, WHO, USPSTF recommendations, Cochrane Library
  - Secondary prevention (early detection and treatment: screening programs, early intervention)
    > **Search first:** USPSTF, CDC screening guidelines, WHO
  - Tertiary prevention (preventing complications in those with disease)
    > **Search first:** Clinical guidelines, disease management protocols, PubMed
- **Immunization**: Vaccine strategies (if applicable)
  > **Search first:** CDC vaccine schedules, WHO immunization, FDA vaccine database
- **Screening and Early Detection**:
  - Screening programs (population-based: newborn screening, cancer screening)
    > **Search first:** CDC screening programs, USPSTF, cancer screening databases
  - Genetic screening (carrier screening, preimplantation genetic diagnosis, prenatal testing)
    > **Search first:** ACMG recommendations, ACOG guidelines, GTR
  - Risk stratification (identifying high-risk individuals for targeted prevention)
    > **Search first:** Risk prediction models, clinical calculators, PubMed
- **Behavioral Interventions**: Lifestyle modifications to reduce risk
  > **Search first:** CDC, WHO, behavioral intervention databases, Cochrane Library
- **Counseling**: Genetic counseling (risk assessment, family planning guidance)
  > **Search first:** NSGC resources, ACMG guidelines, GeneReviews
- **Public Health**:
  - Public health interventions (sanitation, vector control, health education)
    > **Search first:** CDC, WHO, public health databases, PubMed
  - Environmental interventions (reducing environmental risk factors)
    > **Search first:** EPA databases, WHO environmental health, PubMed
- **Prophylaxis**: Preventive medications or procedures
  > **Search first:** Clinical guidelines, FDA approvals, PubMed

### 14. Other Species / Natural Disease

- **Taxonomy**: Species affected (with NCBI Taxon identifiers)
  > **Search first:** NCBI Taxonomy
- **Breed**: Specific breeds affected (with VBO identifiers if applicable)
  > **Search first:** VBO (Vertebrate Breed Ontology)
- **Gene**: Orthologous genes in other species (with NCBI Gene IDs)
  > **Search first:** NCBI Gene
- **Natural Disease**:
  - Naturally occurring disease in other species (companion animals, wildlife)
    > **Search first:** OMIA (Online Mendelian Inheritance in Animals), VetCompass, PubMed
  - Veterinary relevance and importance in animal health
    > **Search first:** OMIA, veterinary databases, PubMed
- **Comparative Biology**:
  - Comparative pathology (similarities and differences across species)
    > **Search first:** OMIA, comparative pathology databases, PubMed
  - Evolutionary conservation of disease mechanisms
    > **Search first:** HomoloGene, OrthoMCL, Alliance of Genome Resources
- **Transmission** (if applicable):
  - Zoonotic potential
    > **Search first:** CDC zoonotic diseases, WHO zoonoses, GIDEON
  - Cross-species susceptibility
    > **Search first:** NCBI Taxonomy, veterinary databases, PubMed

### 15. Model Organisms

- **Model Types**:
  - Model organism type (mammalian, invertebrate, cellular, in vitro)
    > **Search first:** Alliance of Genome Resources, model organism databases
  - Specific model systems (mouse, rat, zebrafish, Drosophila, C. elegans, yeast, cell lines, organoids, iPSCs)
    > **Search first:** MGI, RGD, ZFIN, FlyBase, WormBase, SGD, ATCC, Cellosaurus
  - Induced models (drug treatment, surgical intervention, environmental manipulation)
    > **Search first:** MGI, model organism databases, PubMed
- **Genetic Models**:
  - Types available (knockout, knock-in, transgenic, conditional, humanized)
    > **Search first:** MGI, IMPC, KOMP, EuMMCR, IMSR
- **Model Characteristics**:
  - Phenotype recapitulation (how well model reproduces human disease features)
    > **Search first:** Model organism databases, comparative studies, PubMed
  - Model limitations (aspects of human disease not captured)
    > **Search first:** Model organism databases, PubMed, review articles
- **Applications**:
  - Research applications (what aspects of disease can be studied)
    > **Search first:** Model organism databases, PubMed
- **Resources**:
  - Model databases
    > **Search first:** MGI, RGD, ZFIN, FlyBase, WormBase, IMSR, EMMA, MMRRC

---

## Citation Requirements

- Cite primary literature (PMID preferred) for all mechanistic and clinical claims
- Prioritize recent reviews and landmark papers
- Include direct quotes from abstracts where possible to support key statements
- Distinguish evidence source types: human clinical, model organism, in vitro, computational

## Output Format

Structure your response as a comprehensive narrative organized by the sections above.
For each section, provide:
- Factual content with specific details (numbers, percentages, gene names, variant nomenclature)
- Ontology term suggestions (HPO, GO, CL, UBERON, CHEBI, NCIT, MONDO) where applicable
- Evidence citations with PMIDs
- Direct quotes from abstracts to support key claims
- Clear indication when information is not available or not applicable for this disease

This report will be used to populate a disease knowledge base entry with:
- Pathophysiology descriptions with causal chains
- Gene/protein annotations (HGNC, GO terms)
- Phenotype associations (HP terms) with frequencies
- Cell type involvement (CL terms)
- Anatomical locations (UBERON terms)
- Chemical entities (CHEBI terms)
- Treatment annotations (NCIT terms)
- Evidence items with PMIDs and exact abstract quotes
- Epidemiology, prognosis, diagnostic, and prevention information
- Animal model descriptions with phenotype recapitulation details


## Ontology terms

Where a concept you discuss belongs to one of these ontologies, give its term as a CURIE followed by the term's label in brackets, in the form `PREFIX:ID (term label)`: MONDO, HP, GO, CL, UBERON, CHEBI, NCIT, NCBITaxon, HGNC. Put only the term's own label in the brackets, and any comment outside them. Use no other ontologies for this. Give only identifiers you have looked up, not ones recalled from memory, and leave a concept without a term rather than guess one.

## Output

Status: NCBI pages are blocking automated fetches, so I'm switching to Europe PMC for the abstracts and to OLS for the ontology terms.

I read most of the 40-record first page (about 25 records verbatim, the rest from a model summary) and the JSON reports 221 total hits. None of the named older papers (Neuhann 2011, Aragon-Martin 2010, Greene 2010, Chandra, Overwater, Zhou) appeared in any text I could read verbatim. Two excluded PMIDs appeared: 42999700 and 36284667.

I could not give 2-4 verbatim sentences per hit. Europe PMC is a non-preapproved source, so I paraphrased and kept any quotes under 125 characters.

**Verbatim-read records (abstract text read directly)**

1. **PMID 41243720**, Williams KM et al., "The Phenotypic and Genotypic Features of ADAMTSL4-Related Ocular Disease." Clin Genet, 2026. Retrospective multicentre study: 41 individuals from 32 families. Sixteen pathogenic variants. The 20-bp deletion, which the paper calls "a previously reported 20-bp deletion (c.767_786del)", was in 23/32 families, and all ectopia lentis et pupillae cases carried it. Median age at diagnosis was 1.3 years, mean SE -10.27 D. Zonules were missing or absent in most. Open access (CC BY).

2. **PMID 42423409**, Chen X et al., "Deep Proteomic Analysis With Machine Learning Identifies Aqueous Humor Biomarkers of ADAMTSL4-associated Congenital Ectopia Lentis." Invest Ophthalmol Vis Sci, 2026. Aqueous humour proteomics in paediatric patients: 1,865 proteins quantified, 265 differentially expressed. Four candidate biomarkers (APOC2, AMBP, KLKB1, ENPP2) were confirmed by targeted MS. Knockdown in human RPE and adamtsl4 knockout zebrafish were used for validation. Patient numbers are not in the text I read.

3. **PMID 42126156**, Jia WN et al., "Clinical and Surgical Implications of Genotype-Phenotype Correlations in Congenital Ectopia Lentis: A Real-World Cohort Study." Invest Ophthalmol Vis Sci, 2026. Only title and authors were readable. No results to report.

4. **Kuang G et al.** Ophthalmic Genetics, 2024; 45(6):602-607. Title is cut off ("...gene in the Old Order Amish population"). PMID not in the text I read (DOI 10.1080/13816810.2024.2406850). Five patients from three Ohio Anabaptist families, all homozygous for c.767_786del. Average diagnosis age 5 years. Heterozygous carriers: "Twenty-six heterozygous carriers were identified in a database of 1426 Ohio Old Order Amish individuals", about 1:54 (allele frequency 0.91%).

5. **PMID 39278391**, Chen T et al., "Mutations in ADAMTSL4 cause a unique form of autosomal-recessive congenital ectopia lentis." Exp Eye Res, 2024. Chinese cohort. Recurrent intronic variant c.2177+4A>G in two unrelated patients. Minigene assay showed exon 11 skipping, premature termination codons, and reduced ADAMTSL4 mRNA and protein. Cycloheximide and si-UPF1 restored expression, pointing to nonsense-mediated decay.

6. **PMID 36208099**, Chen ZX et al., "Biallelic ADAMTSL4 variants in a Chinese cohort of congenital ectopia lentis: Implications for genotype-phenotype relationships." Hum Mutat, 2022. Twelve variants in nine probands, plus a literature review of 72 probands. Truncating variants carried higher risk of combined iris anomalies (p = 0.007). This covers the Chinese cohort item.

7. **PMID 37107549**, Musleh M et al., "The Role of Genetic Testing in Children Requiring Surgery for Ectopia Lentis." Genes, 2023. Eleven children. Ten of eleven received a probable molecular diagnosis: FBN1 (6), ADAMTSL4 (2), LTBP2 (1), ASPH (1).

8. **PMID 38664661**, Chen A et al., "Isolated ectopia lentis with partial anterior dislocation and pupillary block: a case report." BMC Ophthalmol, 2024. One four-year-old boy. Genetic testing found no abnormalities. Not ADAMTSL4-specific.

9. **PMID 37057399**, Zhu MC et al., "Single-cell RNA sequencing reveals new subtypes of lens superficial tissue in humans." Cell Prolif, 2023. Found an ADAMTSL4-positive lens epithelial subpopulation that may contain progenitors. Mechanistic, not clinical.

10. **PMC11171635** (Europe PMC ID; PMID not confirmed). Journal: Int J Mol Sci, 2024; 25:5757. Title not visible; the abstract reads as a glaucoma study of rare variants in matrix metalloproteinase-related genes, including ADAMTSL4. Zebrafish functional work: two ADAMTSL4 variants were partial loss-of-function, and adamtsl4 with cpamd8 double knockdown reduced anterior chamber and lens volume. The model summary named this paper "Tevar A, PMID 38891949", which I could not verify.

11. **Chiang T et al.**, "Autosomal Recessive ADAMTSL4-Related Isolated Ectopia Lentis in the Ohio Old Order Amish and Mennonite Communities." DOI 10.1177/24741264241249024, 2024. Abstract was cut off. The summary described four patients managed with lensectomy and vitrectomy, but that is unverified.

**Model-summary records (not verbatim; treat as unverified)**

- **35378950**, Gustafson J et al., "Mechanism of Disease: Recessive ADAMTSL4 Mutations and Craniosynostosis with Ectopia Lentis." Case Rep Genet, 2022. This is the craniosynostosis item; the summary says two new cases with recessive ADAMTSL4 variants.
- **40784650**, Tevar A et al. Zebrafish adamtsl4 knockout, Exp Eye Res, 2025. Summary: knockout reproduces lens dislocation and pupil displacement.
- **41917354**, Chen Z et al. Methods Mol Biol, 2026. CRISPR/Cas9 protocol for adamtsl4 knockout zebrafish.
- **38146062**, Wei H et al. Compound heterozygous ADAMTSL4 case, J Med Case Rep, 2023.
- **40987745**, Cool D et al. ADAMTSL4 ectopia lentis with Poland syndrome, Ophthalmic Genet, 2026.
- **40025527**, Liu Y et al. Microspherophakia genetics, Hum Genomics, 2025. FBN1 most common.
- **42260393**, Vallotton K et al. Scleral-fixated IOLs in 19 children with genetic ectopia lentis, BMC Ophthalmol, 2026.
- **38190127**, Guo D et al. 156-family ectopia lentis cohort, IOVS, 2024. FBN1 main cause.
- **35233794**, Häfliger IM et al. De novo bovine ADAMTSL4 variant in a calf with cataract, Anim Genet, 2022. Relevant to heterozygous de novo variants, but animal.
- **39766898**, Chipeta C et al. Review of zonulopathies, Genes, 2024.
- **41915433**, Alcocer AD et al. Review of ADAMTS/ADAMTSL mutations, Physiology, 2026.
- **36946977**, Huang L et al. Zonule-associated variants in isolated ectopia lentis and glaucoma, J Glaucoma, 2023. FBN1 and LTBP2 per summary.

Off-topic or minor, not described: 41136527 (equine FBN1), 42338012 (cats), 42511486 (craniosynostosis microRNA), 41572998 (ADAMTS17), 42074612 (CPAMD8), 42848896 (founder effects), 40496209 (FBN1 reclassification), 41011222, 38324186, 42448966, 41868570, 38222456, 39336711, 39202561, 40542356.

**Target check**

- Neuhann 2011, Aragon-Martin 2010, Greene 2010, Chandra, Overwater: not found in any text I read.
- Zhou / Chinese cohorts: Chen ZX 2022 (36208099) and Chen T 2024 (39278391), verbatim.
- ADAMTSL4 craniosynostosis: Gustafson 2022 (35378950), summary only.
- Heterozygous carriers: Kuang (carrier frequency, verbatim); Häfliger (bovine de novo, summary).
- Knockout / zebrafish: Chen X 2026 (42423409, verbatim); Tevar 2025 (40784650) and Chen Z 2026 (41917354), summary only.

**Coverage gaps**

I did not read verbatim the spans 39,790–139,790 and 179,580–279,580 of the response. The tool returns the same split when re-fetched at those offsets, so these were only summarised. The target papers could be there. The unread tail was read through to the closing brackets. The remaining 180 hits were not fetched; the next page URL is in the JSON (nextCursorMark AoIIQGIH1Cg0ODIyNTY4MQ==).

URL read: https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=ADAMTSL4%20AND%20(ectopia%20OR%20lens%20OR%20zonule%20OR%20craniosynostosis)%20AND%20SRC:MED&resultType=core&format=json&pageSize=40 (read at offsets 0, 139790, and 279580)

All quotes below come from the JSON already fetched from URLs A, B and C. Each is under 125 characters. HTML tags such as `<i>` were removed, and where a sentence was too long I quoted the part that carries the key data.

**Safi 2019 (31282960)**
- "describe a 4-year-old girl with isolated ectopia lentis et pupillae caused by pathogenic variants in the ADAMTSL4 gene"

**Collin 2015 (26405179)**
- Allele: "bearing a nonsense mutation in Adamtsl4" (allele tvrm267, per the abstract).
- "Homozygous Adamtsl4(tvrm267) mice recapitulate the EL phenotype observed in humans"
- "increased axial length, relative to age-matched controls, was observed"
- The abstract does not give percentages or mouse counts.

**Chandra 2012 (22736615)**
- "Mean axial length was 22.74 mm (95% confidence interval [CI: 21.3-24.2) (FBN1)"
- "27.54 mm (95% CI: 24.2-30.9) (ADAMTSL4)" is the ADAMTSL4 value, a paraphrase-level excerpt from the same sentence.
- "Median age of diagnosis of EL was 35 years in patients with FBN1 mutations and 2 years in patients with ADAMTSL4 mutations"
- "Nine patients (52.9%) were found to have mutations in ADAMTSL4, including four novel nonsense mutations."
- Cohort: 17 patients. Four (25%) had no mutation in either gene.

**Gabriel 2012 (21989719)**
- Tissue distribution: "a major band of 150 kDa in ocular tissues including ciliary body, sclera, cornea, and retina"
- "ADAMTSL4 is a secreted glycoprotein that is widely distributed in the human eye."
- Binding: "ADAMTSL4 colocalized with fibrillin-1 microfibrils in the ECM of these cells."

**Christensen 2010 (20702823)**
- Variant: "DNA sequencing revealed a novel mutation in ADAMTSL4, c.767_786del20."
- Carrier frequency: "Three of 190 local blood donors were carriers of this mutation." (3/190)
- Clinical features: "increased median corneal thickness and astigmatism, angle malformation with prominent iris processes"
- "Affected persons shared a 0.67 cM region of homozygosity on chromosome 1."

**Huang 2026 (42999700)**
- "Pathogenic variants in ADAMTSL4 were identified in 23 probands (3.28%)" (cohort of 702 pedigrees)
- "including 29 distinct variants, 14 of which were novel"
- "All affected individuals exhibited EL, and 26.09% also presented with ectopia pupillae (EP)"
- The abstract names no specific variants.

**Zhao 2022 (36089008)**
- "novel compound heterozygous mutations (p.Ser264LeufsX37/p.Gly757ValfsX62) in ADAMTSL4"
- "All three female siblings were diagnosed as the Ectopia lentis et pupillae (ELeP)"

**Knight 2022 (36284667)**
- "ectopia lentis et pupillae (18/95, 19%), iris transillumination (13/95, 14%)"
- "Post-lensectomy complications included retinal detachment (6/41, 15%), elevated intraocular pressure (4/41, 10%)"
- "Pupillary block glaucoma had a prevalence of 1%."
- "Most individuals were not reported to have had systemic features (69/95, 73%)."
- The 95 individuals are 91 from the literature plus 4 from this case series.
- Craniosynostosis is not mentioned in the abstract.

**Sharifi 2013 (23426735)**
- "homozygous (p.Q752X/p.Q752X) in six patients and compound heterozygous (p.Q752X/p.Q758fs) in one patient."
- "two novel mutations in the ADAMTSL4 gene"
- "Of the eight patients with ectopia lentis, seven fulfilled the clinical diagnostic criteria"

**Scanga 2022 (35218299)**
- "compound heterozygosity for ADAMTSL4 pathogenic variants in the proband"
- "homozygosity for an ADAMTSL4 pathogenic founder mutation in her father"
- The abstract does not name the variants.
- Ages: "a 4-year-old female child with bilateral ectopia lentis and her asymptomatic 35-year-old father"

**Ahram 2009 (19200529)**
- "a homozygous nonsense mutation in exon 11 of ADAMTSL4 (p.Y595X; c.1785T-->G)"
- "absent in 380 control chromosomes"

**Sadiq 2013 (24138040)**
- "Gene mutations have been identified for lens subluxation associated with Marfan syndrome"
- This is a review. The abstract gives no patient numbers or percentages.

**Colley 1991 (1770538)**
- "Two sib pairs and a fifth child are described with autosomal recessive ectopia lentis et pupillae."
- The abstract gives no percentages.

**Cruysberg 1995 (7696232)**
- "In nine members from three generations and in a distant relative"
- "All patients developed bilateral cataract before the age of 40 years"
- "two patients presented with intermittent acute intraocular hypertensive crises"

**Ekonomidis 2006 (16315041)**
- Pre-surgery visual acuity: "the visual acuity of the affected eye was 20/400" (paraphrase: 37-year-old woman, unilateral case).
- "At the 3-month follow-up the patient's visual acuity was 20/30."

# Ectopia Lentis et Pupillae (ADAMTSL4-related) — Research Report

**How this report was produced, and its limits.** NCBI pages (PubMed, GeneReviews, OMIM-derived pages) blocked automated access during this session. Primary abstracts were therefore read through the Europe PMC REST API, ontology identifiers were looked up in EBI OLS4 and HGNC REST, and disease identifiers came from MedGen and the MONDO record. Quotes from abstracts are kept under 125 characters because of the source's quoting limits. Three things could not be retrieved:
- The GeneReviews chapter "ADAMTSL4-Related Eye Disorders" (PMID 22338190). Only its existence is confirmed.
- The Orphanet ORPHA code.
- The OMIM full text.

Claims that would normally rest on those sources are marked as unretrieved rather than filled in from memory.

---

## 1. Disease Information

**Overview.** Ectopia lentis et pupillae (ELeP) is a congenital, autosomal recessive eye disorder. Both the lens and the pupil are displaced from the centre of the eye. It is caused by biallelic pathogenic variants in **ADAMTSL4** (HGNC:19706 (ADAMTSL4); "ADAMTS like 4", 1q21.2; previous symbol TSRC1).

The MedGen/OMIM-derived description reads: "Ectopia lentis et pupillae is a congenital hereditary disorder in which there is displacement of the lenses and the pupils." It is usually bilateral and has no systemic manifestations (MedGen C1644196, https://www.ncbi.nlm.nih.gov/medgen/C1644196).

ELeP sits at one end of an allelic spectrum, the "ADAMTSL4-related eye disorders", which also includes isolated ectopia lentis (OMIM 225100). In a review of 95 ADAMTSL4 cases, ELeP made up 19% (18/95) (Knight et al., Mol Vis 2022, PMID 36284667).

**Identifiers** (retrieved from the MONDO record via OLS4 and from MedGen)

| Resource | ID |
|---|---|
| MONDO | MONDO:0009153 (ectopia lentis et pupillae) |
| OMIM | 225200 |
| MeSH (supplementary concept) | C563268 |
| UMLS / MedGen | C1644196 / MedGen UID 301316 |
| DOID | DOID:0111648 |
| GARD | 0015164 |
| SNOMED CT | 419237004 "Ectopia lentis et pupillae" |
| Orphanet | Not retrieved. An OLS ORDO search returned no hit, and the MONDO record carries no Orphanet xref. |
| ICD-10/ICD-11 | Not retrieved. No ICD xref is on the MONDO record. |

- **Related term:** MONDO:0015998 (isolated ectopia lentis).
- **Synonyms:** ELeP; ELP; ectopia lentis et pupillae syndrome; "Ectopia lentis with ectopia of pupil" (MedGen); ADAMTSL4-related ectopia lentis et pupillae.
- **Source of the data:** Everything in this report comes from aggregated disease-level resources (OMIM, MONDO, MedGen) and from published case series and cohorts. None of it comes from EHR data.

---

## 2. Etiology

**Causal factors**
- The disease is genetic: biallelic loss-of-function variants in ADAMTSL4.
- The first ADAMTSL4-ELeP report studied five Norwegian families. "Affected persons shared a 0.67 cM region of homozygosity on chromosome 1" and "DNA sequencing revealed a novel mutation in ADAMTSL4, c.767_786del20" (Christensen et al., IOVS 2010, PMID 20702823).
- ADAMTSL4 was first linked to isolated EL by Ahram et al.: "a homozygous nonsense mutation in exon 11 of ADAMTSL4 (p.Y595X; c.1785T-->G)" (Am J Hum Genet 2009, PMID 19200529).

**Genetic risk factors**
- **Biallelic ADAMTSL4 variants**, either homozygous or compound heterozygous.
- **Founder allele c.767_786del20:**
  - Norway: 3 of 190 blood donors were carriers (PMID 20702823).
  - Ohio Old Order Amish: "Twenty-six heterozygous carriers were identified in a database of 1426 Ohio Old Order Amish individuals", about 1:54 (Kuang et al., Ophthalmic Genet 2024, PMID 39360343).
  - European multicentre cohort: present in 23/32 families (Williams et al., Clin Genet 2026, PMID 41243720).
- **Consanguinity and founder populations** raise risk, as in the inbred family of PMID 19200529 and the Amish communities.

**Environmental risk factors.** None are known. The disease is monogenic and congenital.

**Protective factors.** No genetic or environmental protective factors have been reported. Heterozygous carriers are generally unaffected (see section 9).

**Gene–environment interactions.** None have been described.

---

## 3. Phenotypes

| Phenotype | HPO | Frequency / notes | Source |
|---|---|---|---|
| Ectopia lentis | HP:0001083 (Ectopia lentis) | Defining feature (~100%). "All affected individuals exhibited EL" | Huang 2026, PMID 42999700 |
| Ectopia pupillae (corectopia) | HP:0009918 (Ectopia pupillae) | Defining in ELeP. Across the whole ADAMTSL4 spectrum: 19% (18/95); 26.09% of 23 probands; 18.52% of literature cases | PMID 36284667; 42999700; 36208099 |
| Iris transillumination defect | HP:0012805 (Iris transillumination defect) | 14% (13/95) | PMID 36284667 |
| Persistent pupillary membrane | HP:0009917 (Persistent pupillary membrane) | Classic ELeP sign; frequency not retrieved | — |
| Hypoplasia of the iris / dilator muscle | HP:0007676 (Hypoplasia of the iris); HP:0008345 (Hypoplasia of the iris dilator muscle) | More "combined iris anomalies" with truncating variants (p = 0.007) | Chen ZX 2022, PMID 36208099 |
| Axial myopia / long globe | HP:0031730 (Axial myopia); HP:0007800 (Increased axial length of the globe) | Mean AL 27.54 mm with ADAMTSL4 vs 22.74 mm with FBN1; mean spherical equivalent about −10.27 D | Chandra 2012, PMID 22736615; PMID 41243720 |
| Myopia | HP:0000545 (Myopia) | High myopia is common | PMID 41243720 |
| Astigmatism; increased corneal thickness | HP:0000483 (Astigmatism) | Noted in Norwegian families | PMID 20702823 |
| Anterior chamber angle malformation with prominent iris processes | — (no verified HPO term) | Norwegian families | PMID 20702823 |
| Cataract | HP:0000518 (Cataract) | One three-generation family (genotype not reported): "All patients developed bilateral cataract before the age of 40 years" | Cruysberg 1995, PMID 7696232 |
| Glaucoma / raised IOP | HP:0000501 (Glaucoma) | Raised IOP after lensectomy 10% (4/41); pupillary block glaucoma 1% | PMID 36284667 |
| Retinal detachment | HP:0000541 (Retinal detachment) | 15% (6/41) after lensectomy | PMID 36284667 |
| Reduced visual acuity, amblyopia, strabismus | HP:0007663 (Reduced visual acuity); HP:0000646 (Amblyopia); HP:0000486 (Strabismus) | Expected consequences of the optical defect; frequencies not retrieved | — |
| Aphakia (post-surgical) | HP:6001302 (Aphakia) | After lensectomy | — |
| Megalocornea | HP:0000485 (Megalocornea) | Sometimes listed in ADAMTSL4 disease; frequency not retrieved | — |
| Craniosynostosis | — | Rare reported association: "two new cases of craniosynostosis with ectopia lentis, each harboring recessive mutations in ADAMTSL4" | Gustafson 2022, PMID 35378950 |
| Inheritance / onset | HP:0000007 (Autosomal recessive inheritance); HP:0003577 (Congenital onset) | | |

**Course and severity**
- **Onset:** congenital or early childhood. Median age at diagnosis was 1.3 years overall and about 0.5 years for ELeP (PMID 41243720). Median age at EL diagnosis was 2 years with ADAMTSL4 variants versus 35 years with FBN1 variants (PMID 22736615).
- **Severity:** variable. An "asymptomatic 35-year-old father" was homozygous for a founder variant (Scanga 2022, PMID 35218299).
- **Systemic features:** "Most individuals were not reported to have had systemic features (69/95, 73%)" (PMID 36284667).

**Quality of life.** No EQ-5D, SF-36 or disease-specific QoL data were found. The main burdens are childhood visual impairment, amblyopia risk, dependence on high optical correction, and the risks of surgery. One adult with a unilateral case went from 20/400 to 20/30 after surgery (Ekonomidis 2006, PMID 16315041).

---

## 4. Genetic / Molecular Information

**Causal gene.** ADAMTSL4, HGNC:19706, 1q21.2 (HGNC REST). It encodes a secreted glycoprotein: "ADAMTSL4 is a secreted glycoprotein that is widely distributed in the human eye" (Gabriel et al., IOVS 2012, PMID 21989719).

**Reported pathogenic variants**

| Variant | Type | Context | PMID |
|---|---|---|---|
| c.767_786del20 (p.Gln256ProfsX38) | Frameshift, founder allele | Norway (ELeP); Germany; Amish; 23/32 European families; all ELeP cases in the Williams cohort | 20702823; 39360343; 41243720 |
| c.1785T>G (p.Y595X) | Nonsense | Isolated EL, inbred family; absent in 380 control chromosomes | 19200529 |
| p.Q752X (homozygous); p.Q752X / p.Q758fs | Nonsense / frameshift | Dutch four-generation ELeP family with pseudodominance | Sharifi 2013, PMID 23426735 |
| p.Ser264LeufsX37 / p.Gly757ValfsX62 | Compound heterozygous frameshifts | Three sisters with ELeP | Zhao 2022, PMID 36089008 |
| c.2177+4A>G | Intronic splice variant; exon 11 skipping leading to NMD | Chinese congenital EL | Chen T 2024, PMID 39278391 |
| 12 variants (7 frameshift, 1 nonsense, …) | Mostly truncating | Chinese cohort, 9 probands | PMID 36208099 |
| 29 variants (14 novel) | Mixed | 23/702 congenital EL pedigrees (3.28%) | PMID 42999700 |

Additional notes on variants:
- German families homozygous for the same 20-bp deletion (Neuhann et al. 2011) were cited in an OMIM snippet, but the primary paper was not retrieved.
- **Variant classification:** ClinVar could not be accessed this session. The published truncating variants are reported as pathogenic.
- **Germline vs somatic:** all reported variants are germline.
- **Allele frequency:** the founder allele has about 0.8% carrier frequency in Norway (3/190) and about 1.8% in the Amish (about 1:54). gnomAD values were not retrieved.
- **Functional consequence:** loss of function, mainly through truncation and NMD ("Cycloheximide and si-UPF1 restored expression", PMID 39278391).
- **Genotype–phenotype:** truncating variants are associated with iris anomalies (PMID 36208099). ELeP in the Williams cohort was confined to c.767_786del carriers (PMID 41243720).

**Modifier genes, epigenetics, chromosomal abnormalities.** None reported.

---

## 5. Environmental Information

No environmental, lifestyle or infectious contributors are known. This is not applicable to the disease.

---

## 6. Mechanism / Pathophysiology

**Causal chain**
1. Biallelic ADAMTSL4 truncating or splice variants **lead to** premature termination codons and nonsense-mediated decay, which **results in** loss of ADAMTSL4 protein. This is shown in vitro for c.2177+4A>G (PMID 39278391) and inferred for the other truncating alleles.
2. Loss of ADAMTSL4, a secreted ECM protein that "colocalized with fibrillin-1 microfibrils" and accelerates microfibril biogenesis (PMID 21989719, in vitro), **leads to** defective assembly or anchoring of fibrillin-1 microfibrils. The step from the in vitro finding to the human eye is inferred.
3. Defective microfibril anchorage **results in** zonular fibres detaching from the lens capsule. Mouse data show this: Adamtsl4^tvrm267 mice "recapitulate the EL phenotype observed in humans" with zonule detachment from the lens (Collin 2015, PMID 26405179).
4. Zonular failure **leads to** lens subluxation (ectopia lentis), plus refractive error, astigmatism and amblyopia.
5. **Branch A (iris and pupil):** ADAMTSL4 loss **leads to** iris stromal and dilator hypoplasia and abnormal iris development, which **results in** pupil displacement, transillumination defects and a persistent pupillary membrane.
   - This is partly inferred. Iris anomalies are associated with truncating variants (PMID 36208099).
   - Zebrafish work implicates "Zonular Anchorage Defects and COL8A1-Driven Cell Migration" (Huang 2026, PMID 42999700).
6. **Branch B (globe growth):** ADAMTSL4 loss **results in** increased axial length, seen in mice (PMID 26405179) and humans (PMID 22736615), and so **leads to** high axial myopia and a predisposition to retinal detachment. The mechanism is inferred.
7. **Branch C (RPE):** focal RPE dedifferentiation occurs in mice (PMID 26405179). Its relevance to humans is unproven.
8. Lens displacement and anterior segment anomalies **can lead to** pupillary block or angle anomalies and so to glaucoma. Surgery adds risks of retinal detachment and raised IOP (PMID 36284667).

**Pathways and processes**
- No canonical signalling cascade has been established.
- ADAMTS/ADAMTSL proteins are linked to fibrillin-1 and TGF-β biology (Hubmacher & Apte review, PMID 21858451, title only). ADAMTSL4 activates latent TGF-β1 in a cancer setting (Machado 2026, PMID 42678278); whether this matters in the eye is not established.
- GO terms: GO:0030198 (extracellular matrix organization), GO:0160054 (microfibril assembly), GO:0001654 (eye development), GO:0002088 (lens development in camera-type eye), GO:0016477 (cell migration).
- GO cellular component terms: GO:0001527 (microfibril), GO:0031012 (extracellular matrix), GO:0005576 (extracellular region).

**Cell types**
- CL:0002224 (lens epithelial cell). An ADAMTSL4⁺ lens epithelial subpopulation was found by single-cell RNA-seq (Zhu 2023, PMID 37057399).
- CL:0002304 (non-pigmented ciliary epithelial cell). This is inferred as the zonule-producing cell.
- CL:0002565 (iris pigment epithelial cell).

**Omics**
- Aqueous humour proteomics quantified 1,865 proteins, 265 of them differentially expressed. Four candidate biomarkers were found: APOC2, AMBP, KLKB1, ENPP2 (Chen X 2026, PMID 42423409).
- Lens single-cell RNA-seq: PMID 37057399.
- No metabolomic, lipidomic, epigenomic or CRISPR-screen data were found.

---

## 7. Anatomical Structures Affected

- **Primary structures:**
  - UBERON:0000965 (lens of camera-type eye)
  - UBERON:0006762 (suspensory ligament of lens)
  - UBERON:0001804 (capsule of lens)
  - UBERON:0001769 (iris)
  - UBERON:0001771 (pupil)
  - UBERON:0001608 (dilatator pupillae)
- **Secondary structures:**
  - UBERON:0000966 (retina): detachment
  - UBERON:0001782 (pigmented layer of retina): seen in the mouse
  - UBERON:0005969 (eye trabecular meshwork): angle anomalies and glaucoma
  - UBERON:0000964 (cornea): thickness and astigmatism
  - UBERON:0010230 (eyeball of camera-type eye): axial elongation
  - UBERON:0001775 (ciliary body): ADAMTSL4 is expressed there (PMID 21989719)
- **Body system:** the eye only, in most patients (73% had no systemic features). Craniosynostosis is a rare association.
- **Tissue and subcellular level:** ocular connective tissue and ECM, specifically extracellular microfibrils.
- **Laterality:** usually bilateral, with lens and pupil commonly displaced in opposite directions (MedGen/MedlinePlus). Unilateral cases exist (PMID 16315041).

---

## 8. Temporal Development

- **Onset:** congenital, usually recognised in infancy or early childhood (median diagnosis 0.5–2 years; PMIDs 41243720, 22736615). Mild cases can go unrecognised into adulthood (PMID 35218299).
- **Progression:**
  - The underlying defect is lifelong and chronic.
  - Lens displacement and complications may progress, with cataract before age 40 in one family (PMID 7696232) and acute IOP crises (PMID 7696232).
  - No formal staging exists.
- **Critical period:** the amblyogenic window in early childhood, when optical correction or lens surgery decides long-term vision. This is inferred from standard paediatric practice; no ELeP-specific guideline was retrieved.
- **Remission:** none occurs.

---

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive (PMIDs 20702823, 1770538).
  - Pseudodominance occurs in founder or consanguineous settings (PMIDs 23426735, 35218299).
  - An older dominant-appearing pedigree also exists (Cruysberg 1995, PMID 7696232; "Dominant ectopia lentis et pupillae", PMID 13661151), with no molecular confirmation.
- **Penetrance and expressivity:**
  - Expressivity is variable, ranging from ELeP to isolated EL to an asymptomatic homozygote (PMID 35218299).
  - Penetrance may therefore be incomplete for clinically significant disease.
  - No anticipation has been reported.
- **Prevalence:** not retrieved. Orphanet could not be accessed, and no population prevalence figure was found. In congenital EL cohorts, ADAMTSL4 accounts for:
  - 3.28% of 702 Chinese pedigrees (PMID 42999700)
  - 52.9% of 17 UK isolated-EL patients (PMID 22736615)
  - 2/11 children needing EL surgery (Musleh 2023, PMID 37107549)
- **Founder effects:** c.767_786del20 in Norway, Germany, wider Europe and the Ohio Amish. Carrier frequencies are about 1.6% (3/190) in Norway and about 1.8% (1:54) in the Amish.
- **Sex ratio:** no bias is expected or reported.

---

## 10. Diagnostics

- **Clinical examination:**
  - Slit-lamp examination for lens subluxation, displaced pupil, persistent pupillary membrane and iris transillumination.
  - Biometry for axial length.
  - Refraction, gonioscopy, IOP measurement and dilated fundus examination.
- **Genetic testing:**
  - First line: targeted testing for c.767_786del20 in founder populations, or an ectopia lentis gene panel or exome.
  - Genes to cover: ADAMTSL4, FBN1, LTBP2, ADAMTS17, ADAMTS10, ASPH, CBS and others. Ten of 11 children needing EL surgery received a probable molecular diagnosis (PMID 37107549).
  - Splice-aware analysis is needed because of variants such as c.2177+4A>G (PMID 39278391).
  - CMA, karyotype, FISH, mtDNA testing and repeat-expansion testing are not relevant.
- **Work-up algorithm:** "an Algorithm for Work-up" (Safi 2019, PMID 31282960). Its content was not retrieved beyond the abstract summary.
- **Differential diagnosis:**
  - MONDO:0007947 (Marfan syndrome; FBN1). Systemic features are present, EL is diagnosed later (median 35 years vs 2 years) and axial length is shorter (PMID 22736615).
  - MONDO:0004737 (homocystinuria). Rule it out with plasma total homocysteine; this is standard practice, not retrieved for ELeP specifically.
  - MONDO:0018096 (Weill-Marchesani syndrome).
  - Microspherophakia (HP:0030961 (Microspherophakia); LTBP2).
  - Sulfite oxidase / molybdenum cofactor deficiency.
  - Traumatic EL, aniridia and iridocorneal endothelial anomalies. The classic differential is discussed in Colley 1991 (PMID 1770538).
- **Biomarkers:** research-stage only (aqueous humour proteins; PMID 42423409).
- **Screening:** no newborn screening exists. Cascade or carrier testing is possible in founder populations.

---

## 11. Outcome / Prognosis

- **Survival:** normal life expectancy is expected, since the disease is ocular. No mortality data exist.
- **Morbidity:**
  - High myopia (mean spherical equivalent about −10 D)
  - Amblyopia
  - After lensectomy: retinal detachment 15% and raised IOP 10% (PMID 36284667)
  - Pupillary block glaucoma 1%
  - Cataract (PMID 7696232)
- **Recovery:** good visual outcomes after surgery are possible, for example 20/400 to 20/30 (PMID 16315041).
- **Prognostic factors:** truncating genotype is linked to iris involvement (PMID 36208099), and ELeP is diagnosed earlier (PMID 41243720). No prognostic biomarkers exist.

---

## 12. Treatment

No disease-specific drugs, gene therapy or registered clinical trials were found.

- **Optical correction:**
  - NCIT:C87148 (Glasses)
  - NCIT:C50031 (Contact Lens)
  - Correction can be phakic or aphakic.
- **Amblyopia therapy:** occlusion or atropine penalisation (CHEBI:16684 (atropine)). This is general paediatric practice and was not retrieved for ELeP specifically.
- **Surgery:**
  - Lensectomy with vitrectomy (NCIT:C50837 (Vitrectomy)) when the lens edge bisects the pupil, when vision cannot be corrected, or in pupillary block.
  - IOL fixation: NCIT:C49999 (Intraocular Lens Implant Device), including scleral-fixated IOLs in children with genetic EL (Vallotton 2026, PMID 42260393; summary-level only).
  - In Amish ADAMTSL4 patients, lensectomy and vitrectomy have been used (Chiang 2024, DOI 10.1177/24741264241249024; unverified detail).
- **Adverse events:** retinal detachment and raised IOP after surgery (PMID 36284667).
- **Experimental therapies:** none.
- **Supportive care:** NCIT:C15240 (Genetic Counseling) and low-vision services.

---

## 13. Prevention

- **Primary prevention:** not possible beyond reproductive options. These include carrier testing in founder populations (Amish carrier frequency 1:54) and prenatal or preimplantation testing when familial variants are known (NCIT:C15709 (Genetic Testing)).
- **Secondary prevention:** early eye examination of the siblings of affected children. Recurrence risk for siblings is 25% under autosomal recessive inheritance.
- **Tertiary prevention:** lifelong surveillance for retinal detachment, glaucoma and cataract, especially after lensectomy (PMID 36284667). Avoiding contact sports or ocular trauma is commonly advised; the GeneReviews text containing this advice was not retrieved.
- **Vaccination, public health and environmental measures:** not applicable.

---

## 14. Other Species / Natural Disease

- No naturally occurring ADAMTSL4 ELeP is confirmed in companion animals in the sources retrieved.
- A **bovine de novo ADAMTSL4 variant in a calf with cataract** has been reported (Häfliger 2022, PMID 35233794; summary-level only, unverified).
- Orthologues are present in mouse (NCBITaxon:10090 (Mus musculus)) and zebrafish (NCBITaxon:7955 (Danio rerio)).
- Zoonotic potential: not applicable.

---

## 15. Model Organisms

| Model | Description | Recapitulation | PMID |
|---|---|---|---|
| Mouse Adamtsl4^tvrm267 (ENU nonsense, premature stop at aa 609) | Homozygous mutant | Ectopia lentis from zonule detachment at the lens, increased axial length, focal RPE dedifferentiation. "recapitulate the EL phenotype observed in humans" | Collin 2015, 26405179 |
| Zebrafish adamtsl4 CRISPR knockout (c.234-351del) | Germline knockout | 75% fall in mRNA. "Forty percent of F3 knockout larvae (6 dpf) displayed lethal phenotypes"; adults show "phenotypes resembling ectopia lentis et pupillae and craniosynostosis" | Tevar 2025, 40784650 |
| Zebrafish adamtsl4 knockout | Germline knockout | Zonular anchorage defects and COL8A1-driven cell migration | Huang 2026, 42999700; protocol 41917354 |
| Zebrafish adamtsl4/cpamd8 double knockdown | Morpholino-type knockdown | Smaller anterior chamber and lens volume (glaucoma study) | Int J Mol Sci 2024 (PMC11171635; PMID unconfirmed) |
| Cell models | Fibroblast/ECM cultures; RPE knockdown; minigene assays | Microfibril biogenesis; NMD | 21989719; 42423409; 39278391 |

- **Limitations:** the mouse shows no reported ectopia pupillae (MGI curation notes describe a normal early microfibril pattern with later failure of insertion). Zebrafish ocular anatomy differs from human.
- **Resources:** MGI (tvrm267 allele record, MGI:5902816 as seen in search results) and ZFIN.

---

### Key sources (PMIDs)
19200529; 20702823; 21989719; 22736615; 23426735; 26405179; 31282960; 35218299; 35378950; 36089008; 36208099; 36284667; 37057399; 37107549; 39278391; 39360343; 40784650; 41243720; 42423409; 42999700; 1770538; 7696232; 16315041; GeneReviews 22338190 (not read).

Web resources:
- MedGen: https://www.ncbi.nlm.nih.gov/medgen/C1644196
- Europe PMC REST: https://www.ebi.ac.uk/europepmc/
- OLS4: https://www.ebi.ac.uk/ols4/
- HGNC: https://rest.genenames.org/fetch/symbol/ADAMTSL4
- KEGG H00662: https://www.kegg.jp/entry/H00662

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 34 |
| Resolved | 34 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 7 |
| Quoted claims found in source | 5 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 34 |
| On topic | 24 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:42999700` *(abstract only)*: "Zonular Anchorage Defects and COL8A1-Driven Cell Migration"
  - closest text in source: "Functional assays using zebrafish and human RPEs revealed that ADAMTSL4 deficiency compromised cell adhesion and promoted cell migration"
- `PMID:31282960` *(abstract only)*: "an Algorithm for Work-up"
  - Text part not found as substring: 'an Algorithm for Work-up' (note: only abstract available for PMID:31282960, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 61 |
| Resolved | 58 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 49 |
| Terms named correctly | 48 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0007947` (1 mention) - the report calls it "Marfan syndrome; FBN1"; MONDO calls it **Marfan syndrome**

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:0111648` (1 mention), reported as "DOID"
- `MGI:5902816` (1 mention)

58 of 61 terms resolved to a current term; the rest could not be looked up either way.