---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-05T05:00:20.848916'
end_time: '2026-12-05T05:02:48.690547'
duration_seconds: 147.84
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Microphthalmia-Brain Atrophy Syndrome
  mondo_id: MONDO:0012638
  category: Mendelian
  causal_genes: not recorded
  omim_id: OMIM:611222
  synonyms: MCOPS10; MOBA syndrome; syndromic microphthalmia type 10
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
  web_search_requests: 9
  num_turns: 15
  total_cost_usd: 0.630276585
  session_id: 640c5e1e-ed53-403e-a0e2-3508420c18cd
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 22
  retrieval_calls: 20
  assistant_text_blocks: 2
citation_count: 21
reference_validation:
  total_references: 6
  verified: 4
  not_found: 0
  unverifiable: 2
  confabulation_rate: 0.0
  quotes_checked: 0
  quotes_valid: 0
  quotes_not_checkable: 1
  relevance_assessed: 4
  on_topic: 2
  validator_version: 0.8.0
term_validation:
  total_terms: 34
  verified: 30
  not_found: 0
  obsolete: 2
  unverifiable: 2
  confabulation_rate: 0.0
  labels_checked: 16
  labels_matching: 10
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: DOID:0111812
    reported_labels:
    - DOID
    ontology_label: syndromic microphthalmia 10
  - term_id: HP:0030215
    reported_labels:
    - Excessive or constant crying
    ontology_label: Inappropriate crying
  labels_variant: 4
  obsolete_terms:
  - term_id: HP:0002438
    ontology_label: obsolete Cerebellar malformation
    replaced_by: HP:0001317
  - term_id: GO:0070997
    ontology_label: obsolete neuron death
  unresolvable_prefixes:
  - ORPHA
  - OMIM
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Microphthalmia-Brain Atrophy Syndrome
- **MONDO ID:** MONDO:0012638 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** OMIM:611222
- **Synonyms:** MCOPS10; MOBA syndrome; syndromic microphthalmia type 10
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Microphthalmia-Brain Atrophy Syndrome** covering all of the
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


## Output

Fetching pages through the proxy keeps failing, so I'm trying NCBI E-utilities directly to get the primary abstracts.

# Microphthalmia-Brain Atrophy Syndrome (MOBA; MCOPS10): Research Report

**MONDO:0012638 · OMIM %611222 · ORPHA:77299**

## Scope and method

- **No causal gene has been identified for this disease.** OMIM's syndromic microphthalmia phenotypic series lists MCOPS10 as "Not Mapped", and "MCOPS10" stands in as a placeholder for the gene/locus ([OMIM PS309800](https://omim.org/phenotypicSeries/PS309800); [OMIM 611222](https://www.omim.org/entry/611222)). MalaCards states that "no gene association or specific molecular mechanism is provided" ([MalaCards](https://www.malacards.org/card/microphthalmia_syndromic_10_2)). I followed the identifiers you gave (OMIM:611222 and MONDO:0012638). One search returned a report of WWOX variants, but it concerns a different disorder and is not linked to these families (see §4).
- **How the sources were retrieved.** The fetch proxy blocked PubMed, OMIM, MedGen, Orphanet, MGI, GARD and the University of Arizona eye-disorders site, and NCBI E-utilities needed approval that wasn't available. Everything below comes from web-search result text, which mirrors those databases and abstracts.
  - Quoted passages are as they appeared in search results. They have not been checked against the full abstract or paper.
  - PMIDs: 16566018 (Kanavin et al. 2006) and 17597517 (Strømme et al. 2007) were confirmed through search results.
- **Evidence base.** All human evidence comes from one case series: 3 children in 3 related families (PMID 16566018), plus an incidence study from the same Oslo group (PMID 17597517). No later case reports, mechanistic studies or models turned up.

---

## 1. Disease information

**Overview.** MOBA is an autosomal recessive syndrome described in 3 children from 3 interrelated, consanguineous Pakistani families ([OMIM 611222](https://www.omim.org/entry/611222)). Its features are:
- congenital microphthalmia with blindness;
- microcephaly;
- progressive spasticity;
- seizures;
- progressive brain atrophy;
- profound intellectual disability.

The sources for this are [OMIM](https://www.omim.org/entry/611222) and [MalaCards](https://www.malacards.org/card/microphthalmia_syndromic_10_2).

The authors described it as "a novel autosomal recessive neurodegenerative disorder to be coined MOBA (microphthalmia brain atrophy) disease". Citation: Kanavin OJ, Haakonsen M, Server A, Bajwa TJ, van der Knaap MS, Strømme P. *Ann Neurol* 2006;59(4):719–723. PMID 16566018. doi:10.1002/ana.20827 ([Wiley](https://onlinelibrary.wiley.com/doi/10.1002/ana.20827); [PubMed](https://pubmed.ncbi.nlm.nih.gov/16566018/)).

**Identifiers**

| System | ID | Status |
|---|---|---|
| MONDO | MONDO:0012638 | Confirmed ([OLS/EFO](https://www.ebi.ac.uk/ols4/ontologies/efo/terms?short_form=MONDO_0012638)) |
| OMIM | %611222 (MCOPS10) | Confirmed |
| Orphanet | ORPHA:77299 | Confirmed ([Orphanet](https://orpha.net/consor/cgi-bin/OC_Exp.php?Expert=77299&lng=EN)) |
| MedGen | 370809 | Seen only on a mirror with an unusual hostname; not verified |
| GARD | 9292 | Confirmed ([GARD](https://rarediseases.info.nih.gov/diseases/9292/microphthalmia-brain-atrophy-syndrome)) |
| DOID | DOID:0111812 | Indexed by ZFIN ([zfin.org](https://zfin.org/DOID:0111812)) |
| ICD-10 / ICD-11 / MeSH | Not retrieved | Probably Q11.x / LA12 / microphthalmos parent terms; not verified |

**Synonyms:** MOBA; MOBA disease; MCOPS10; microphthalmia, syndromic 10; microphthalmia and brain atrophy ([MGI](https://www.informatics.jax.org/disease/OMIM:611222)). A related abstract also used the label "autosomal recessive cerebral atrophy (ARCA)" ([ResearchGate](https://www.researchgate.net/publication/7213307_Microphthalmia_and_brain_atrophy_A_novel_neurodegenerative_disease)).

**Data source type:** individual patients (one published case series of 3), summarized by disease-level resources (OMIM, Orphanet, GARD, MalaCards).

## 2. Etiology

- **Cause.** Presumed monogenic autosomal recessive. The gene is unknown. The 2006 paper states: "The underlying genetic defect currently is unknown" and "The gene involved is most likely an important regulator of eye development in fetal life" ([GARD/HealthDay summaries via search](https://rarediseases.info.nih.gov/diseases/9292/microphthalmia-brain-atrophy-syndrome)).
- **Genetic risk factor: parental consanguinity.** All 3 families were interrelated and consanguineous ([OMIM](https://www.omim.org/entry/611222)).
  - In Oslo, progressive childhood encephalopathy was about 7 times more common among children of Pakistani parents than of Norwegian parents.
  - The authors attribute this to consanguinity ([Tidsskriftet](https://tidsskriftet.no/2010/08/i-dette-nummer/m2010/08/Inngifte%20gir%20%C3%B8kt%20risiko%20for%20hjernesykdommer); [AAN abstract](https://www.aan.com/MSA/Public/Events/AbstractDetails/10487)).
- **Environmental risk factors, protective factors, gene–environment interactions:** none reported.

## 3. Phenotypes

All phenotypes come from the 3-patient series. Frequencies are "3/3" unless stated otherwise ([OMIM](https://www.omim.org/entry/611222); [MalaCards](https://www.malacards.org/card/microphthalmia_syndromic_10_2)).

| Phenotype | Suggested HPO term | Onset | Course | Frequency |
|---|---|---|---|---|
| Microphthalmia | HP:0000568 | Congenital | Stable | 3/3 |
| Blindness | HP:0000618 | Congenital | Stable | 3/3 |
| Microcephaly | HP:0000252 | Postnatal/progressive (described as progressive) | Progressive | 3/3 |
| Spasticity | HP:0001257 | Infancy (~9 mo) | Progressive | 3/3 |
| Seizures | HP:0001250 | Infancy | Not specified | 3/3 |
| Profound intellectual disability | HP:0002187 | Infancy | — | 3/3 |
| Developmental regression | HP:0002376 | 6–8 months, after normal early development | Rapid, continuous decline | 3/3 |
| Excessive or constant crying | HP:0030215 | ~9 months | — | Reported |
| Vomiting | HP:0002013 | ~9 months | — | Reported |
| Cerebral atrophy | HP:0002059 | Absent at birth | Progressive | 3/3 |
| Cerebellar atrophy (vermis) | HP:0001272 | By ~15 months | Progressive | 3/3 |
| Brainstem atrophy | HP:0007366 | Childhood | Progressive | 3/3 |
| Corpus callosum atrophy | HP:0007371 | By ~15 months | Progressive | 3/3 |
| Cerebral white matter loss/atrophy | HP:0012762 | First involvement seen at 8 months; eventually complete | Progressive | 3/3 |
| Pontine liquefaction/cavitation | — (consider HP:0002438 cerebellar/brainstem malformation terms) | Age 5 | — | 1/3 |
| Normal brain MRI at birth (natural-history feature) | — | — | — | 1/3 imaged at day 3 |

**MRI course** ([OMIM/MalaCards text via search](https://www.omim.org/entry/611222)):
- Patient 1: MRI normal on day 3. Atrophy of the vermis and corpus callosum by 15 months, extensive by 8 years.
- Patient 3: cerebral white matter involved at 8 months.
- Patient 2 deteriorated earliest. Atrophy was more pronounced at 15 months, and the upper ventral pons had liquefied by age 5.
- "Eventually all cerebral white matter is lost."

**Quality of life:** no formal measures have been published. Inferred: total dependence because of blindness, profound intellectual disability and spastic tetraparesis.

## 4. Genetic and molecular information

- **Causal gene:** none identified, and the locus is not mapped ([OMIM PS309800](https://omim.org/phenotypicSeries/PS309800)).
- **Pathogenic variants, ClinVar classifications, allele frequencies:** not applicable or not available.
- **Origin:** germline (presumed, autosomal recessive).
- **Modifier genes, epigenetics, chromosomal abnormalities:** none reported.
- **Caution about WWOX.** One search linked WWOX null variants to a severe recessive epileptic encephalopathy with brain atrophy and retinal degeneration ([PMC4975905](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4975905/); [OJRD 10.1186/1750-1172-9-12](https://ojrd.biomedcentral.com/track/pdf/10.1186/1750-1172-9-12)).
  - Those reports describe retinal or optic atrophy, not microphthalmia.
  - No source connects them to the MOBA families.
  - Do not annotate WWOX as the MOBA gene.

## 5. Environmental information

No environmental, lifestyle or infectious factors have been reported. Nothing is known to apply.

## 6. Mechanism and pathophysiology

**Causal chain.** Steps 2–7 are hypotheses inferred from the clinical picture. None has been demonstrated.

1. Biallelic loss-of-function variants in an unidentified autosomal recessive gene. This is inferred from consanguinity and recessive segregation ([OMIM](https://www.omim.org/entry/611222)).
2. **Branch A, eye:** loss of the gene product during fetal eye development leads to failure of ocular growth, which results in congenital microphthalmia and blindness. This is inferred; the authors proposed the gene is "an important regulator of eye development in fetal life".
3. **Branch B, brain:** loss of the gene product in the CNS leads to postnatal neurodegeneration of brain tissue that formed normally (MRI normal at day 3). This points to a degenerative rather than a malformative process (inferred).
4. Neurodegeneration leads to progressive loss of white matter (and probably of oligodendrocytes and myelinated axons) and of cortical, cerebellar, brainstem and callosal tissue. This loss is demonstrated on serial MRI; the cell types involved are inferred.
5. Tissue loss leads to secondary microcephaly. This is inferred: head growth fails as brain volume falls.
6. Loss of cortical and corticospinal tissue leads to regression after 6–8 months, progressive spasticity, seizures and profound intellectual disability.
7. Brainstem involvement, including pontine liquefaction, probably contributes to feeding problems, vomiting and bulbar dysfunction (inferred).

**Checklist categories.** Molecular pathways, protein dysfunction, metabolic changes, immune involvement, epigenetics, omics, single-cell data, models and screens are all unknown, with no data for any of them.

**Suggested ontology terms (provisional):**
- GO: GO:0001654 eye development; GO:0070997 neuron death; GO:0042552 myelination.
- CL: CL:0000540 neuron; CL:0000128 oligodendrocyte; CL:0000604 retinal rod cell (eye, speculative).

## 7. Anatomical structures affected

- **Primary organs (UBERON):**
  - eyeball: UBERON:0010230
  - brain: UBERON:0000955
  - cerebral white matter: UBERON:0002437
  - cerebral cortex: UBERON:0000956
  - cerebellum: UBERON:0002037, especially the cerebellar vermis: UBERON:0004720
  - brainstem: UBERON:0002298, including the pons: UBERON:0000988
  - corpus callosum: UBERON:0002336
- **Systems:** visual and nervous.
- **Secondary involvement:** gastrointestinal (vomiting, feeding problems) and musculoskeletal (consequences of spasticity), both inferred.
- **Laterality:** the cited sources do not state laterality for the microphthalmia. Brain atrophy is diffuse and symmetric (inferred from the descriptions).
- **Subcellular level:** unknown.

## 8. Temporal development

- **Onset:** eye findings are congenital. Orphanet gives onset as neonatal ([Orphanet](https://orpha.net/consor/cgi-bin/OC_Exp.php?Expert=77299&lng=EN)). Neurological onset follows a normal interval of 6–8 months.
- **Course:**
  - by about 9 months, rapid decline with constant crying, vomiting and spasticity;
  - progressive atrophy documented over years (15 months to 8 years in patient 1);
  - chronic, lifelong and progressive;
  - no remission reported.
- **Critical period:** the window before 6–8 months, before neurodegeneration starts. It is relevant only to hypothetical future therapy.

## 9. Inheritance and population

- **Inheritance:** autosomal recessive ([Orphanet](https://orpha.net/consor/cgi-bin/OC_Exp.php?Expert=77299&lng=EN); [OMIM](https://www.omim.org/entry/611222)).
- **Penetrance and expressivity:** penetrance is not known. Expressivity varied in severity: patient 2 deteriorated earlier and had more severe atrophy.
- **Consanguinity, founder effect, population:** all 3 families were interrelated and consanguineous, of Pakistani origin, and living in Norway (Oslo). This suggests a founder allele, but that is unproven.
- **Prevalence:**
  - Orphanet: <1/1,000,000 ([Orphanet](https://orpha.net/consor/cgi-bin/OC_Exp.php?Expert=77299&lng=EN)).
  - GARD lists a US estimate of "1,000". This looks like a generic placeholder and is unreliable ([GARD JSON](https://rarediseases.info.nih.gov/assets/singles/9292.json)).
- **Incidence:** in the Oslo population study of progressive childhood encephalopathy, there were 84 cases over 1,305,997 person-years, or 6.43/100,000 person-years overall ([Strømme et al., *BMC Pediatr* 2007;7:25, PMID 17597517, PMC1914055](https://pmc.ncbi.nlm.nih.gov/articles/PMC1914055)).
  - MOBA accounted for 3 of the 27 neurodegenerative cases ([table](https://bmcpediatr.biomedcentral.com/articles/10.1186/1471-2431-7-25/tables/3)).
  - Rates were 30 cases per 79,704 person-years among children of Pakistani origin versus 35 per 658,932 among those of Norwegian origin. These figures cover all progressive encephalopathies, not MOBA alone.
- **Sex ratio and carrier frequency:** not reported.

## 10. Diagnostics

- **Clinical diagnosis** rests on:
  - congenital microphthalmia and blindness;
  - normal early development, then regression from 6–8 months;
  - serial MRI showing progressive atrophy of white matter, cortex, cerebellum, brainstem and corpus callosum after a normal neonatal scan ([OMIM](https://www.omim.org/entry/611222)).
- **Workup in the original series.** The 2007 study placed MOBA in the "neurodegenerative" group, defined as progressive loss of neural tissue where "a metabolic or other aetiology could not be detected" ([PMC1914055](https://pmc.ncbi.nlm.nih.gov/articles/PMC1914055)). This implies a negative metabolic workup.
- **Other tests:**
  - Seizures call for EEG (no specifics were reported).
  - No biomarkers or laboratory tests are known.
  - No standardized diagnostic criteria exist.
- **Genetic testing:** no gene-specific test exists. A reasonable approach, not drawn from a guideline:
  - exome or genome sequencing, ideally as a trio;
  - homozygosity mapping in consanguineous families;
  - an anophthalmia/microphthalmia panel and a leukodystrophy/neurodegeneration panel to exclude known causes.
- **Differential diagnosis:**
  - Warburg Micro syndrome (RAB3GAP1/2, RAB18, TBC1D20). It shows microphthalmia, cataract, microcephaly, cortical malformation and spasticity, and has also been described in Pakistani families ([ResearchGate, Micro syndrome in Pakistani children](https://www.researchgate.net/publication/12093876_Micro_syndrome_in_Muslim_Pakistan_children)). It differs from MOBA by its congenital cataracts and polymicrogyria, and by the absence of a normal neonatal MRI followed by atrophy.
  - Other syndromic microphthalmias in the PS309800 series.
  - WWOX-related epileptic encephalopathy.
  - Metabolic and lysosomal encephalopathies.
- **Screening:** no newborn or carrier screening exists.

## 11. Outcome and prognosis

Formal survival data are not available. The outcome described is severe: profound intellectual disability, spasticity, seizures and blindness ([OMIM](https://www.omim.org/entry/611222)). Patient 1 was still being followed at age 8, so survival into childhood occurs. No quality-of-life, mortality or prognostic-factor data exist.

## 12. Treatment

No disease-specific therapy and no clinical trials were found. Management is supportive (inferred standard care, not specific to MOBA). Suggested NCIT terms are provisional:
- antiepileptic drugs for seizures (NCIT C264 anticonvulsant agent);
- spasticity management, such as physiotherapy (NCIT C15721 physical therapy) and antispasticity drugs;
- nutritional support or gastrostomy for vomiting and feeding problems;
- visual-impairment and developmental services;
- palliative care.

Gene, cell, RNA and targeted therapies, and pharmacogenomics, are not applicable.

## 13. Prevention

- **Primary prevention and counseling:** genetic counseling for consanguineous families, with a 25% recurrence risk under autosomal recessive inheritance.
- **Prenatal and preimplantation testing:** not possible without a known gene. Fetal ultrasound for microphthalmia could in principle be considered, but no evidence on its use in MOBA was found.
- **Population level:** community education about the reproductive risks of consanguinity, relevant to the Oslo findings ([Tidsskriftet](https://tidsskriftet.no/2010/08/i-dette-nummer/m2010/08/Inngifte%20gir%20%C3%B8kt%20risiko%20for%20hjernesykdommer)).
- **Vaccines and prophylaxis:** not applicable.

## 14. Other species

No naturally occurring animal equivalent was found, and no OMIA entry was found. Orthologs can't be assigned because the gene is unknown.

## 15. Model organisms

None. MGI indexes OMIM:611222 ([MGI](https://www.informatics.jax.org/disease/OMIM:611222)), but the page could not be fetched, and no mouse model or associated gene was found in search results. ZFIN indexes DOID:0111812, also without a model shown.

---

## Gaps for the knowledge-base entry

- causal gene
- ICD-10/ICD-11/MeSH codes, which need direct verification
- verbatim full abstract of PMID 16566018
- any reports after 2007
- mortality and survival data

Check OMIM 611222 and PubMed directly before treating the "no gene" status as current.

### Sources
- [OMIM 611222](https://www.omim.org/entry/611222) · [OMIM PS309800](https://omim.org/phenotypicSeries/PS309800)
- [Kanavin et al. 2006, PMID 16566018](https://pubmed.ncbi.nlm.nih.gov/16566018/) · [Wiley](https://onlinelibrary.wiley.com/doi/10.1002/ana.20827) · [ResearchGate](https://www.researchgate.net/publication/7213307_Microphthalmia_and_brain_atrophy_A_novel_neurodegenerative_disease)
- [Strømme et al. 2007, PMC1914055](https://pmc.ncbi.nlm.nih.gov/articles/PMC1914055) · [BMC Pediatrics table](https://bmcpediatr.biomedcentral.com/articles/10.1186/1471-2431-7-25/tables/3)
- [Orphanet 77299](https://orpha.net/consor/cgi-bin/OC_Exp.php?Expert=77299&lng=EN) · [GARD 9292](https://rarediseases.info.nih.gov/diseases/9292/microphthalmia-brain-atrophy-syndrome) · [GARD JSON](https://rarediseases.info.nih.gov/assets/singles/9292.json)
- [MalaCards](https://www.malacards.org/card/microphthalmia_syndromic_10_2) · [MGI](https://www.informatics.jax.org/disease/OMIM:611222) · [ZFIN](https://zfin.org/DOID:0111812) · [OLS MONDO](https://www.ebi.ac.uk/ols4/ontologies/efo/terms?short_form=MONDO_0012638)
- [Univ. Arizona Hereditary Ocular Diseases](https://disorders.eyes.arizona.edu/disorders/microphthalmia-syndromic-10-0) · [HealthDay](https://consumer.healthday.com/neurology-9/eye-and-vision-problem-news-295/novel-disorder-includes-microphthalmia-brain-atrophy-502417.html)
- [Tidsskriftet](https://tidsskriftet.no/2010/08/i-dette-nummer/m2010/08/Inngifte%20gir%20%C3%B8kt%20risiko%20for%20hjernesykdommer) · [AAN abstract](https://www.aan.com/MSA/Public/Events/AbstractDetails/10487)
- [WWOX W44X case, PMC4975905](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4975905/) · [OJRD WWOX](https://ojrd.biomedcentral.com/track/pdf/10.1186/1750-1172-9-12) · [Micro syndrome in Pakistani children](https://www.researchgate.net/publication/12093876_Micro_syndrome_in_Muslim_Pakistan_children)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 6 |
| Resolved | 4 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 2 |
| Quoted claims checked | 0 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 0 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 4 |
| On topic | 2 |
| Off topic | 0 |

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMC:PMC1914055`: "a metabolic or other aetiology could not be detected"
  - The PMC ID service was unreachable, so the quote was not checked

4 of 6 references resolved; the rest could not be looked up either way.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 34 |
| Resolved | 30 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 2 |
| Unverifiable | 2 |
| Terms whose name was checked | 16 |
| Terms named correctly | 10 |
| Terms named as a **different** term | 2 |
| Terms whose name is worth a second look | 4 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `DOID:0111812` (5 mentions) - the report calls it "DOID"; DOID calls it **syndromic microphthalmia 10**
- `HP:0030215` (1 mention) - the report calls it "Excessive or constant crying"; HP calls it **Inappropriate crying**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `HP:0002438` (obsolete Cerebellar malformation) (1 mention) - replaced by `HP:0001317`
- `GO:0070997` (obsolete neuron death) (1 mention)

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0012638` (3 mentions) - the report calls it "MONDO"; MONDO calls it **microphthalmia-brain atrophy syndrome**, and lists "MOBA syndrome" among its other names
- `HP:0001272` (1 mention) - the report calls it "Cerebellar atrophy (vermis)"; HP calls it **Cerebellar atrophy**
- `HP:0007366` (1 mention) - the report calls it "Brainstem atrophy"; HP calls it **Atrophy/Degeneration affecting the brainstem**, and lists "Brainstem atrophy" among its other names
- `HP:0012762` (1 mention) - the report calls it "Cerebral white matter loss/atrophy"; HP calls it **Cerebral white matter atrophy**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`, `OMIM`.