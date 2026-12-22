---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-22T21:01:19.177521'
end_time: '2026-12-22T21:08:53.350015'
duration_seconds: 454.17
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Oculovertebral Syndrome
  mondo_id: MONDO:0979866
  category: Genetic
  causal_genes: NR6A1
  omim_id: OMIM:621277
  synonyms: not recorded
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
  - claude-opus-5-6
  web_search_requests: 5
  num_turns: 19
  total_cost_usd: 1.5036776600000004
  session_id: 31aebc54-6b89-40cd-a1c5-e169b89605ab
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 200
  retrieval_calls: 198
  assistant_text_blocks: 1
citation_count: 31
reference_validation:
  total_references: 25
  verified: 24
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.04
  quotes_checked: 16
  quotes_valid: 16
  quotes_not_checkable: 1
  relevance_assessed: 24
  on_topic: 5
  off_topic: 3
  off_topic_references:
  - PMID:11702949
  - PMID:11134352
  - PMID:12912906
  unresolved_references:
  - PMID:33746210
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 71
  verified: 70
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 58
  labels_matching: 58
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Oculovertebral Syndrome
- **MONDO ID:** MONDO:0979866 (if available)
- **Causal gene(s):** NR6A1
- **OMIM:** OMIM:621277
- **Synonyms:** not recorded
- **Category:** Genetic

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Oculovertebral Syndrome** covering all of the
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

Sources are gathered and checked, so I'm writing up the report now.

# Oculovertebral Syndrome (NR6A1-related): Disease Characteristics Report

**Scope.** This report covers the autosomal dominant disorder MONDO:0979866 (oculovertebral syndrome), OMIM 621277, caused by heterozygous variants in **NR6A1** (HGNC:7985, NR6A1; formerly GCNF, germ cell nuclear factor). It is not the older "Weyers-Thier" oculovertebral syndrome (see Section 1).

**How sources were read**
- **Neelathi 2025 (PMID 40610405):** main text read; supplementary files and figure panels were not.
- **Jacquinet 2026 (PMID 41733738):** abstract only (paywalled).
- **Rasouly 2025 (PMID 40774958):** the main NR6A1 results were read directly. The patient table and discussion were read through a machine summary and are marked †.
- **Chang 2022 (PMID 36522318):** partly read through a machine summary, also marked †.
- **OMIM:** direct access was refused, so OMIM content comes from search summaries of its pages.

**Main caveat.** Evidence rests on a few families reported in 2025–2026. Prevalence, survival, quality of life and treatment outcomes have not been studied for this disease.

---

## 1. Disease Information

**Overview.** The syndrome is a congenital malformation disorder of the eye, spine and often the kidney.
- Neelathi et al. "describe an autosomal dominant oculo-vertebral-renal (OVR) syndrome in six independent families" ([PMID 40610405](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12226721/), Jul 2025).
- OMIM describes uveal coloboma, often with other eye abnormalities, plus missing thoracic and/or lumbar vertebrae. It gives incomplete penetrance and variable expressivity ([OMIM 621277](https://omim.org/entry/621277)).
- A 2026 report adds renal, costovertebral and uterine anomalies ([PMID 41733738](https://pubmed.ncbi.nlm.nih.gov/41733738/)).

| Resource | Identifier |
|---|---|
| Mondo | MONDO:0979866 (oculovertebral syndrome) ([OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0979866)) |
| OMIM phenotype / gene | 621277 / 602778 |
| MedGen / UMLS | 1896125 / C6065896 (Mondo cross-references) |
| Disease Ontology | 0070822 ([OLS search](https://www.ebi.ac.uk/ols4/api/search?q=oculovertebral)) |
| Orphanet, ICD-10/11, MeSH | None retrieved. Mondo lists only MedGen, OMIM and UMLS cross-references |

**Synonyms.** Mondo records none. The literature uses "oculo-vertebral-renal (OVR) syndrome", and OMIM abbreviates the disease "OVS".

**Name collision.** "Oculo-vertebral syndrome" was used by Weyers and Thier in 1958 ([PMID 13611222](https://pubmed.ncbi.nlm.nih.gov/13611222/)).
- Later reports include [PMID 5078356](https://pubmed.ncbi.nlm.nih.gov/5078356/) (1972) and [PMID 821036](https://pubmed.ncbi.nlm.nih.gov/821036/) (1976).
- They predate gene discovery, and I found no source linking them to NR6A1. Their features should not be merged into this entry.

**Source type.** Information comes from individually phenotyped families and research cohorts, not from EHR-derived data.

---

## 2. Etiology

**Cause.** Heterozygous germline NR6A1 variants. Partial or complete loss of function is the best-supported mechanism (Section 4).

**Genetic risk factors**
- A pathogenic NR6A1 variant is the only established risk factor. An affected or carrier parent is the main family-history risk.
- NR6A1 also influences normal spinal variation. In UK Biobank, the splice-region variant rs752867091 (c.1351+3A>G) was studied in 12 imaged heterozygotes ([PMID 41261143](https://pubmed.ncbi.nlm.nih.gov/41261143/), 2025):
  - Four lumbar vertebrae: OR 14.11 (p = 0.01).
  - Complete L5 sacralisation: OR 14.50 (p = 6.42×10⁻⁴).
  - Eleven rib pairs: OR 15.5 (p = 5.1×10⁻⁴).
  - The authors note a lack of independent replication.
- No modifier genes have been identified.

**Environmental risk factors, protective factors and gene-environment interactions.** None have been reported. NR6A1 orthologs interact with retinoic acid signalling in *Xenopus* ([PMID 12676320](https://pubmed.ncbi.nlm.nih.gov/12676320/)). An effect of retinoid exposure in human carriers is therefore only a hypothesis.

---

## 3. Phenotypes

### Frequencies in the three NEI families
These are **my tallies** from the individual descriptions in [Neelathi 2025](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12226721/), covering 12 people. One of them (COL005.17) is known only "per report", and OMIM counts 11. Kidneys were not imaged in everyone, and families were ascertained through coloboma, so the figures are biased.

| Phenotype | HPO term | Count | Notes |
|---|---|---|---|
| Coloboma, including forme fruste | HP:0000589 (Coloboma) | 7/12 | Unilateral, bilateral or asymmetric |
| Chorioretinal involvement | HP:0000567 (Chorioretinal coloboma) | Common among those with coloboma | Can be subclinical |
| Iris involvement | HP:0000612 (Iris coloboma) | 4/12 | Counting one forme fruste side |
| Optic nerve involvement | HP:0000588 (Optic disc coloboma) | 3/12 definite | Others had anomalous discs |
| Missing vertebra(e) | HP:0030305 (Decreased number of vertebrae) | 9/12 | Usually 11 thoracic; one had 10; one had 11 thoracic and 4 lumbar |
| Scoliosis | HP:0002650 (Scoliosis) | 4/12 | Described as minimal in two |
| Spina bifida occulta | HP:0003298 (Spina bifida occulta) | 2/12 | S1; L4–S1 |
| Unilateral renal agenesis | HP:0000122 (Unilateral renal agenesis) | 2/12 | One confirmed, one by report |
| Cataract | HP:0000518 (Cataract) | 5/12 | Some mild or possibly age-related |
| Microcornea | HP:0000482 (Microcornea) | 2/12 | Also in one 100,000 Genomes case |
| Nystagmus | HP:0000639 (Nystagmus) | 2/12 | Both had bilateral coloboma |

### Findings from other cohorts
- **100,000 Genomes Project** ([PMID 40610405](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12226721/)): three carriers.
  - One had bilateral chorioretinal coloboma.
  - One had bilateral microcornea with extensive coloboma.
  - One had severe bilateral HP:0000568 (Microphthalmia) with vestigial eyes.
- **Kidney cohorts** ([PMID 40774958](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12332173/fullTextXML)): 13 people had predicted deleterious variants. Kidney findings† were:
  - HP:0000003 (Multicystic kidney dysplasia)
  - HP:0000122 (Unilateral renal agenesis)
  - HP:0010958 (Bilateral renal agenesis)
  - HP:0000076 (Vesicoureteral reflux)
  - Crossed renal ectopia, HP:0000086 (Ectopic kidney)
- **Renal-uterine families** ([PMID 41733738](https://pubmed.ncbi.nlm.nih.gov/41733738/)): five affected people in three families.
  - They had renal agenesis or HP:0000089 (Renal hypoplasia), with costovertebral defects.
  - Uterine anomalies occurred in 3 of 4 females, and no eye malformations were reported, per the [PanelApp review](https://panelapp.genomicsengland.co.uk/panels/479/gene/NR6A1/) (Apr 2026).
  - Uterine agenesis, HP:0000151 (Aplasia of the uterus), was also seen in one CAKUT (congenital anomalies of the kidney and urinary tract) case†.

### Findings of uncertain relevance
- Single or few cases ([PMID 40610405](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12226721/)):
  - HP:0000407 (Sensorineural hearing impairment)
  - HP:0000028 (Cryptorchidism)
  - Growth hormone deficiency
  - Hypothyroidism
  - Mitral valve prolapse
- One carrier had intellectual disability, which the authors say "may be spurious".
- The authors exclude heart defects from the syndrome.

### Characteristics
- **Onset:** HP:0003577 (Congenital onset), although recognition may be delayed into adulthood.
- **Severity:** ranges from asymptomatic to perinatal-lethal bilateral renal agenesis.
- **Progression:** the malformations are structural and presumably static (inference). Cataract, raised eye pressure and retinal tears can develop later.
- **Laboratory:** no characteristic abnormality. Urinalysis was normal in the two people for whom I have results.

**Quality of life.** Not studied. The likely drivers are visual impairment and renal disease. One mother was "visually asymptomatic and unaware of a forme fruste of coloboma or a missing thoracic vertebra" ([PMID 40610405](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12226721/)).

---

## 4. Genetic/Molecular Information

**Gene.** NR6A1, 9q33.3; Entrez 2649; Ensembl ENSG00000148200; UniProt Q15406; MANE Select NM_033334.4 ([HGNC](https://rest.genenames.org/fetch/symbol/NR6A1)).

**Protein.** An orphan nuclear receptor. It has a zinc-finger DNA-binding domain (aa 60–172 by AlphaFold) and a ligand-binding-type domain (aa 246–480). Residues Thr68–Lys119 are missense-constrained, with an observed/expected ratio of 0.19 in gnomAD v2.1.1 ([PMID 40610405](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12226721/)).

### Variants in published families

| Variant | Type | Classification | Source |
|---|---|---|---|
| ~107-kb deletion, introns 2–6, p.Ile48Asnfs*3 | Structural/frameshift | Pathogenic; segregates with missing vertebrae (LOD 3.6) | PMID 40610405 |
| c.274C>T, p.(Arg92Trp) | Missense, DNA-binding domain | Likely pathogenic | PMID 40610405 |
| c.1306C>T, p.(Arg436Cys) | Missense, ligand-binding domain | Likely pathogenic | PMID 40610405 |
| c.227_229del, p.(Ser76del) | In-frame deletion | Likely pathogenic | PMID 40610405 |
| c.902G>A, p.(Trp301Ter) | Nonsense | Likely pathogenic | PMID 40610405 |
| c.965_980del, p.(Ser322Ter) | Truncating | Likely pathogenic | PMID 40610405 |
| c.1175T>G, p.(Met392Arg) | Missense, inherited | Partial loss of function in vitro | PMID 41733738 |
| c.196C>T, p.(Arg66Cys) | Missense, inherited | Partial loss of function in vitro | PMID 41733738 |

- The Neelathi paper writes the codon-301 variant as both Trp301Ter and Ser301Ter. The former matches ClinVar-style nomenclature in its results section.
- An additional de novo loss-of-function variant was found in a perinatal-lethal case with bilateral renal agenesis (PMID 41733738).
- **R92W is recurrent:** "the R92W variant was identified in three unrelated probands with CAKUT and eye abnormalities" ([PMID 40774958](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12332173/fullTextXML)).
- Rasouly et al. found no NR6A1 loss-of-function variants in 22,258 controls. Their patient table† lists further truncating variants, including p.Gln113Ter, p.Ser185Ter, p.Glu211Ter and p.Trp418Ter (de novo).

### ClinVar
Queried December 2026: 11 records matched NR6A1 plus the disease name ([ClinVar esummary](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar&id=4888432,4881551,4854681,4759265,4759264,4759263,4759262,4532114,4073542,4073541,4073540)).
- **Pathogenic (3):** c.637C>T (p.Gln213Ter); p.Arg436Cys; the 107-kb deletion.
- **Likely pathogenic (5):** c.80_96dup; c.1355-2A>G; c.844_851dup; c.220A>T (p.Ile74Phe); p.Arg92Trp.
- **Uncertain significance (3):** c.824+1G>A; c.152C>G (p.Ser51Ter); c.254A>G (p.Lys85Arg).
- R436C and the deletion have no assertion criteria. R92W has multiple concordant submitters.

**Population frequency.** Per-variant gnomAD frequencies were not stated in the text I read.

**Origin.** Germline, inherited or de novo. No somatic role in this syndrome is reported.

**Functional consequence**
- Truncations are "generally associated with a haploinsufficiency mechanism such as nonsense-mediated decay" (PMID 40610405).
- In HEK293 cells, R436C "localized exclusively in the cytoplasm", while R92W stayed nuclear but formed abnormal puncta.
- The authors say the missense data hint at more than one mechanism. A dominant-negative effect has not been shown.

**Curation status.** GenCC had [no submissions](https://thegencc.org/genes/HGNC:7985). Genomics England rates NR6A1 Green for [fetal anomalies and structural eye disease](https://nhsgms-panelapp.genomicsengland.co.uk/entities/NR6A1).

**Epigenetic and chromosomal data.** No patient epigenetic study was found. Apart from the intragenic deletion, no recurrent chromosomal abnormality is described.

---

## 5. Environmental Information

No toxin, lifestyle factor or infectious agent has been linked to this syndrome in the sources retrieved. Infectious causation is not applicable.

---

## 6. Mechanism / Pathophysiology

### Causal chain
1. A heterozygous NR6A1 variant **leads to** reduced or mislocalized NR6A1 protein. *Demonstrated in vitro for some missense variants; inferred for truncations.*
2. Reduced nuclear NR6A1 **results in** altered control of embryonic target genes, including posterior Hox genes and Oct4. *Demonstrated in mouse and zebrafish loss-of-function models; not tested in patient tissue.*
3. The pathway then branches by tissue:
   - **3a. Spine.** Loss in axial progenitors **causes** premature progression of the Hox programme and abnormal trunk segmentation. This **results in** fewer thoracolumbar vertebrae and rib defects. *Demonstrated in mouse.*
   - **3b. Eye.** Loss in the early optic cup, or indirectly via the lens, **leads to** abnormal optic cup morphogenesis. This **results in** coloboma or microphthalmia. *Phenotype shown in zebrafish; the intermediate step is inferred.*
   - **3c. Kidney.** Loss during early kidney formation **disrupts** pronephric patterning. This **results in** agenesis or hypoplasia. *Demonstrated in zebrafish; inferred in humans.*
   - **3d. Uterus.** Loss **may disrupt** formation of the uterus from adjacent embryonic ducts. *Inferred from human association and zebrafish cloacal defects.*
4. Variable residual function and unknown modifiers **may produce** incomplete penetrance and organ-to-organ variability. *Inferred.*

### Supporting detail

**Trunk patterning (mouse)**
- Nr6a1 is "a master regulator of trunk development" and "essential for the timely progression of Hox signatures" ([PMID 36522318](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9755267/fullTextXML)).
- It acts "in a dose-dependent manner to control the number of thoraco-lumbar elements in a meristic not homeotic manner". This matches the human picture of missing vertebrae with one lost allele.
- Expression is reinforced by Wnt signalling and "sharply terminated by the combined actions of Gdf11 and miR-196".
- Processes: GO:0001756 (somitogenesis); GO:0009952 (anterior/posterior pattern specification); GO:0003401 (axis elongation).

**Axial progenitor fate.** Nr6a1 also influences "neural versus mesodermal cell fate choice, within axial progenitors" (PMID 36522318). Relevant term: GO:0001710 (mesodermal cell fate commitment).

**Transcriptional repression**
- "GCNF acts as a transcriptional repressor in the regulation of OCT4 gene expression" (human NCCIT cells, [PMID 29057499](https://pubmed.ncbi.nlm.nih.gov/29057499/)).
- In Gcnf-deficient mouse embryos, "Oct4 expression is no longer restricted to the germ cell lineage after gastrulation" ([PMID 11702949](https://pubmed.ncbi.nlm.nih.gov/11702949/)).
- Process: GO:0000122 (negative regulation of transcription by RNA polymerase II).

**Neural crest (mouse)**
- "NR6A1 loss-of-function perturbs anterior cranial NCC formation and survival" ([PMID 41611698](https://pubmed.ncbi.nlm.nih.gov/41611698/), Jan 2026).
- Any contribution to the human eye phenotype is untested. Process: GO:0014032 (neural crest cell development).

**Eye**
- NR6A1 is expressed in human fetal retina/RPE before and during optic fissure closure. In mouse, expression falls by E11.5, when the fissure closes.
- The authors therefore favour a defect in early optic cup morphogenesis over a primary closure failure. They cannot exclude a "non-cell autonomous effect" via the lens (PMID 40610405).
- Processes: GO:0061386 (closure of optic fissure); GO:0048596 (embryonic camera-type eye morphogenesis).

**Kidney**
- Zebrafish morphants had reduced or misplaced nephrin and podocin expression (PMID 40610405).
- Crispr mutants had pronephros segmentation defects and disrupted posterior *hox* expression (PMID 41733738).
- Process: GO:0001822 (kidney development).

**Retinoic acid.** *Xenopus* GCNF "is required for the effect of RA on primary neurogenesis" ([PMID 12676320](https://pubmed.ncbi.nlm.nih.gov/12676320/)). Whether GO:0048384 (retinoic acid receptor signaling pathway) is disrupted in this disease is under investigation, per PMID 40610405.

**Not reported.** I found no metabolic, immune, proteomic, metabolomic, lipidomic, single-cell or spatial data from patients. Patient-cell expression profiling is proposed as future work (PMID 40610405).

**Cell types.** CL:0011007 (paraxial cell); CL:0002672 (retinal progenitor cell); CL:0011012 (neural crest cell). These are inferred from model biology. No neuromesodermal progenitor term was found in the Cell Ontology.

---

## 7. Anatomical Structures Affected

| Level | Structures | Basis |
|---|---|---|
| Primary organs | UBERON:0001768 (uvea); UBERON:0002347 (thoracic vertebra); UBERON:0002414 (lumbar vertebra); UBERON:0002113 (kidney) | Human |
| Additional organ | UBERON:0000995 (uterus) | Human, few cases |
| Embryonic sites | UBERON:0003072 (optic cup); UBERON:0005412 (optic fissure); UBERON:0002329 (somite); UBERON:0003059 (presomitic mesoderm) | Mostly models |
| Subcellular | GO:0005634 (nucleus), the normal site; GO:0005737 (cytoplasm), the site of mislocalized R436C | In vitro |

**Body systems.** Visual, musculoskeletal, urinary and female reproductive.

**Lateralization.** Eye disease may be unilateral, bilateral or asymmetric. Renal agenesis may be unilateral or bilateral.

---

## 8. Temporal Development

- **Onset:** embryonic. One absent kidney was already suspected on an 18-week ultrasound (PMID 40610405).
- **Critical period:**
  - In mouse, Nr6a1 is widespread at E8.5 and "barely detectable throughout the embryo" by E12.5 (PMID 36522318).
  - For neural crest it is needed in mid-late gastrulation (PMID 41611698).
  - The equivalent human window has not been defined.
- **Course:** lifelong. There are no formal stages, remissions or natural-history studies.
- **Later events:** retinal tear, cataract and raised eye pressure occurred in some carriers (PMID 40610405).

---

## 9. Inheritance and Population

**Prevalence and incidence.** Unknown. Available figures are yields in selected cohorts:

| Cohort | Yield | Source |
|---|---|---|
| NEI coloboma probands | 3/224 (1.3%) | PMID 40610405 |
| 100,000 Genomes microphthalmia/anophthalmia/coloboma probands | 3/215 (1.4%) | PMID 40610405 |
| Columbia kidney-malformation cases | 10 cases; denominator not clearly stated for all 10 | PMID 40774958 |

**Inheritance**
- HP:0000006 (Autosomal dominant inheritance), with HP:0003829 (Typified by incomplete penetrance) and HP:0003828 (Variable expressivity).
- Unaffected carriers include a grandfather in the R92W family and the father of the Ser322Ter case (PMID 40610405).
- No numerical penetrance estimate exists. It depends on how carefully carriers are examined, because some have silent eye or spine findings.
- De novo variants occur (PMID 41733738).

**Not reported.** Anticipation, germline mosaicism, founder effects, a role for consanguinity, ethnic enrichment, geographic clustering and sex ratio. Both sexes are affected; uterine anomalies are necessarily limited to females.

---

## 10. Diagnostics

**Formal criteria.** None exist. Suspicion is reasonable when coloboma or microphthalmia occurs with missing vertebrae, or when renal agenesis occurs with vertebral or uterine anomalies (my synthesis).

**Clinical evaluation**
- The NEI research protocol used kidney ultrasound, spine X-ray, urinalysis, blood tests and audiology. Echocardiography was added if a murmur was present, and first-degree relatives had dilated eye examinations (PMID 40610405).
- For coloboma generally, a clinical review cites a protocol of "physical examination, baseline audiology assessment, kidney ultrasound and spine X-ray" ([PMID 33746210](https://pubmed.ncbi.nlm.nih.gov/33746210/), 2021).
- Pelvic imaging was not generally performed in the NEI families. Given the later uterine findings, it is reasonable to consider in female carriers (my inference).
- Vertebrae should be explicitly counted, because an absent segment can be asymptomatic.

| Test | NCIT term |
|---|---|
| Eye examination | NCIT:C38060 (Eye Examination) |
| Kidney ultrasound | NCIT:C159885 (Renal Ultrasound) |
| Spine radiograph | NCIT:C38101 (X-Ray Imaging) |
| Genetic test | NCIT:C15709 (Genetic Testing) |
| Exome | NCIT:C101295 (Whole Exome Sequencing) |

**Genetic testing**
- Exome or genome sequencing, or an eye, renal or fetal panel that includes NR6A1, is appropriate. NR6A1 is recent, so older panels may omit it and earlier negative data may merit reanalysis (inference).
- Copy-number analysis matters because one large family carried a ~107-kb deletion that small-variant calling could miss.
- Microarray may detect such a deletion, depending on probe coverage.
- Karyotype, FISH, mitochondrial and repeat-expansion tests have no specific role.

**Biomarkers, biopsy, electrophysiology and omics diagnostics.** None established.

**Differential diagnosis**
- Neelathi et al. note overlap with genes causing eye and renal anomalies: PAX2, SALL1 (Townes-Brocks), SALL4 (Duane-radial ray) and ACTG1 (Baraitser-Winter 2).
- Relevant entities:
  - MONDO:0007352 (renal coloboma syndrome)
  - MONDO:0013812 (Baraitser-winter syndrome 2)
  - MONDO:0008965 (CHARGE syndrome), which one review says accounts for 15–30% of colobomas (PMID 33746210)
- When kidney, uterine and spinal anomalies dominate, consider MONDO:0010989 (Mayer-Rokitansky-Küster-Hauser syndrome type 2). This comparison is my inference.
- MONDO:0000359 (spondylocostal dysostosis) is another spinal consideration (inference).
- A reduced vertebral count with coloboma is the most suggestive combination for NR6A1.

---

## 11. Outcome/Prognosis

- **Survival:** no survival, life-expectancy or mortality data. Most reported carriers with eye or spine findings were alive at assessment, including adults.
- **Lethal end of the spectrum:** a de novo loss-of-function variant was linked to "a perinatal lethal phenotype characterized by bilateral renal agenesis" (PMID 41733738). A second kidney-cohort case with bilateral agenesis died at birth†.
- **Visual outcome:** likely depends on macular and optic nerve involvement, microphthalmia, amblyopia and retinal detachment (inference from general coloboma care).
- **Renal outcome:** long-term function in carriers has not been reported.
- **Prognostic markers:** none validated. Truncating variants occur in both mild and severe cases, so variant class does not reliably predict severity (my reading).

---

## 12. Treatment

No disease-specific, gene, cell or RNA therapy was found. ClinicalTrials.gov returned [no studies for "NR6A1"](https://clinicaltrials.gov/api/v2/studies?query.term=NR6A1). Management is supportive and extrapolated from the component malformations.

| Problem | Approach | Evidence | NCIT term |
|---|---|---|---|
| Retinal detachment risk | Laser around the coloboma in selected eyes | Paediatric series of 198 patients (335 eyes): detachment in 2.9% of lasered vs 24.1% of untreated eyes ([PMID 24675580](https://pubmed.ncbi.nlm.nih.gov/24675580/)). Observational, not NR6A1-specific | NCIT:C217424 (Laser Photocoagulation) |
| Amblyopia, refractive error, strabismus | Patching, lenses, surgery | One carrier had patching and strabismus surgery (PMID 40610405) | NCIT:C87148 (Glasses) |
| Raised eye pressure | Pressure-lowering drops | One carrier had used latanoprost (PMID 40610405) | None retrieved |
| Kidney failure, if it develops | Standard renal replacement | Inference; not reported in carriers | NCIT:C15221 (Dialysis); NCIT:C15265 (Kidney Transplantation) |
| Scoliosis | Monitoring; physiotherapy or orthopaedic referral if needed | Inference; reported curves were mostly minimal | NCIT:C15302 (Physical Therapy) |
| Family planning | Counselling | Based on dominant inheritance | NCIT:C15240 (Genetic Counseling) |

Pharmacogenomics, response rates, combination therapy and genotype-guided treatment have no data for this disease.

---

## 13. Prevention

- **Primary:** no means of preventing the malformations is known. Immunization and public-health measures are not applicable.
- **Reproductive options:** each child of a carrier has a 50% chance of inheriting the variant. The clinical outcome cannot be predicted because penetrance is incomplete. Prenatal or preimplantation testing is technically possible once the family variant is known (general genetic principle).
- **Prenatal imaging:** ultrasound can detect absent kidneys, as in one 18-week scan (PMID 40610405).
- **Secondary:** cascade testing of relatives, with eye, kidney and spine assessment of carriers, is reasonable because some are silently affected. No guideline addresses this.
- **Tertiary:** retinal surveillance, amblyopia treatment and protection of a solitary kidney follow general practice.
- **Population screening:** no newborn or carrier screening programme was identified.

---

## 14. Other Species / Natural Disease

No naturally occurring equivalent of the full syndrome was identified; OMIA was not searched. NR6A1 is instead known for vertebral-number variation in livestock.

| Species | NCBI Gene ID | Finding |
|---|---|---|
| NCBITaxon:9823 (Sus scrofa) | 100038028 | "NR6A1 is a strong candidate for one of the QTL that influence number of vertebrae in pigs"; Pro192Leu alters corepressor binding ([PMID 17416745](https://pubmed.ncbi.nlm.nih.gov/17416745/)) |
| NCBITaxon:9940 (Ovis aries) | 100302637 | Exon 8 SNP associated with lumbar number ([PMID 31302865](https://pubmed.ncbi.nlm.nih.gov/31302865/)) |
| Donkey | Not retrieved | Seven variants associated with thoracolumbar number and body traits ([PMID 35681814](https://pubmed.ncbi.nlm.nih.gov/35681814/)) |

- **Comparative insight:** the pig allele is described as activating and increases trunk vertebral number (PMID 36522318). Human loss-of-function variants reduce it. The opposite directions support a conserved dose effect.
- **Transmission:** not applicable.

---

## 15. Model Organisms

| Model | Findings | Fit to human disease |
|---|---|---|
| **Mouse**, NCBITaxon:10090 (Mus musculus), germline null (Gene ID 14536) | Ectopic tail bud; "maximum number of somites in GCNF(-/-) embryos is 13 instead of 25" ([PMID 11134352](https://pubmed.ncbi.nlm.nih.gov/11134352/)). Lethal around E10.5 | Shows an essential role, but dies before kidney development can be assessed |
| **Mouse**, conditional (deletion from E7.5) | One allele lost: two fewer thoracic elements and total vertebral number down by 1. Both lost: four fewer thoracic elements and total down by 3, with rib fusions (PMID 36522318) | Strong match for the spine; no eye or kidney findings in the text read |
| **Mouse**, neural crest study | Loss of cranial neural crest formation and survival (PMID 41611698) | Relevance to humans unclear |
| **Mouse**, oocyte-specific knockout | Hypofertility with prolonged diestrus ([PMID 12912906](https://pubmed.ncbi.nlm.nih.gov/12912906/)) | No human counterpart reported |
| **Zebrafish**, NCBITaxon:7955 (Danio rerio), morpholino of *nr6a1a* (30506) / *nr6a1b* (497167) | "Abnormal eye, kidney, and somite development"; double knockdown gave 49% moderate and 16% severe phenotypes; about 4.5 fewer somites with the translation-blocking morpholino (PMID 40610405) | Covers all three core systems |
| **Zebrafish**, CRISPR mutants | Pronephros defects, adult kidney hypoplasia, axial skeletal and cloacal anomalies (PMID 41733738) | Good renal and spinal match |
| ***Xenopus***, NCBITaxon:8355 (Xenopus laevis) | GCNF dose is essential for anteroposterior differentiation ([PMID 10349627](https://pubmed.ncbi.nlm.nih.gov/10349627/)) | Mechanistic only |
| **HEK293 cells** | Mislocalization of R92W and R436C (PMID 40610405) | Variant testing |

**Rescue evidence.** Wild-type human mRNA rescued coloboma in about 55% of zebrafish morphants. The authors report no significant rescue with R92W or R436C. However, the R92W comparison had p = 0.0266, so residual activity is possible (my reading).

**Limitations**
- Morpholinos can have off-target effects, although p53 co-injection did not change the result.
- Zebrafish have two paralogs and lack a uterus.
- Overexpression also caused eye defects, so dosage in either direction matters.
- No patient-variant knock-in mouse or patient iPSC model was found.

---

## Conflicts and Gaps for Curators

1. **Scope.** OMIM and Mondo use an eye-spine name, while the primary papers support a renal component. I recommend recording renal anomalies as part of the spectrum and uterine anomalies as emerging.
2. **Ascertainment bias.** Coloboma cohorts show mainly eye disease and kidney cohorts mainly kidney disease. Neither gives true frequencies.
3. **Heart.** One carrier had mitral valve prolapse, although the authors state that no patients had heart defects.
4. **Rasouly variant counts.** The text and patient table appear inconsistent on variant types. The paper has an [author correction](https://pubmed.ncbi.nlm.nih.gov/41068109/) whose content I could not read. Check both before curating individual variants.
5. **Jacquinet 2026.** The full text should be read for per-patient data. An erratum exists ([PMID 41973132](https://pubmed.ncbi.nlm.nih.gov/41973132/)) whose record does not describe the change.
6. **ClinVar.** R436C is Pathogenic there without assertion criteria, but likely pathogenic by the authors' own ACMG assessment.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 25 |
| Resolved | 24 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 16 |
| Quoted claims found in source | 16 |
| Quoted claims **not** found in source | 0 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 24 |
| On topic | 5 |
| Off topic | 3 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:33746210` (4 mentions) - Identifier did not resolve to a record

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:11702949` (3 mentions) - Mouse germline restriction of Oct4 expression by germ cell nuclear factor.
  - shared terms: gene
- `PMID:11134352` (3 mentions) - Loss of orphan receptor germ cell nuclear factor function results in ectopic development of the tail bud and a novel posterior truncation.
  - shared terms: gene, defect
- `PMID:12912906` (3 mentions) - GCNF-dependent repression of BMP-15 and GDF-9 mediates gamete regulation of female fertility.
  - shared terms: gene, defect

Weighed against this report's own most characteristic terms: `eye`, `kidney`, `nr6a1`, `variant`, `coloboma`, `renal`, `carrier`, `disease`, `gene`, `agenesis`, `patient`, `vertebrae`, `syndrome`, `human`, `anomalie`, `spine`, `phenotype`, `bilateral`, `defect`, `familie`.

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMID:33746210`: "physical examination, baseline audiology assessment, kidney ultrasound and spine X-ray"
  - Reference did not resolve, so the quote could not be checked

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 71 |
| Resolved | 70 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 58 |
| Terms named correctly | 58 |
| Terms named as a **different** term | 0 |

70 of 71 terms resolved to a current term; the rest could not be looked up either way.