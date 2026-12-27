---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-22T22:27:52.592210'
end_time: '2026-12-22T22:40:55.890905'
duration_seconds: 783.3
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Spermatogenic Failure 11
  mondo_id: MONDO:0014037
  category: Mendelian
  causal_genes: KLHL10
  omim_id: OMIM:615081
  synonyms: spermatogenic failure type 11; KLHL10 azoospermia; azoospermia caused
    by mutation in KLHL10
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
  web_search_requests: 19
  num_turns: 41
  total_cost_usd: 2.582602040000001
  session_id: b22fb457-8e31-4829-84eb-a7d004703b49
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 214
  retrieval_calls: 212
  assistant_text_blocks: 5
citation_count: 45
reference_validation:
  total_references: 29
  verified: 24
  not_found: 0
  unverifiable: 5
  confabulation_rate: 0.0
  quotes_checked: 3
  quotes_valid: 3
  relevance_assessed: 24
  on_topic: 15
  validator_version: 0.8.0
term_validation:
  total_terms: 47
  verified: 40
  not_found: 0
  obsolete: 0
  unverifiable: 4
  confabulation_rate: 0.0
  labels_checked: 26
  labels_matching: 26
  not_configured: 3
  not_configured_terms:
  - OMIM:615081
  - DOID:0070180
  - ORPHA:399805
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Spermatogenic Failure 11
- **MONDO ID:** MONDO:0014037 (if available)
- **Causal gene(s):** KLHL10
- **OMIM:** OMIM:615081
- **Synonyms:** spermatogenic failure type 11; KLHL10 azoospermia; azoospermia caused by mutation in KLHL10
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Spermatogenic Failure 11** covering all of the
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

`curl` needs an approval nobody can give in this run, so I'll read pages through the foreground page-fetch tool instead.

NCBI E-utilities and OLS4 are both reachable, so I'll use those for abstracts, open-access full text and ontology IDs.

The row-verification fetch is still running. In the meantime I'll check trials and the clinical-management abstracts.

All five documents were read. Each item below marks what is verbatim and what came only from the tool's model summary. Quotes are capped at 125 characters because these are non-preapproved sources, so longer sentences appear as partial quotes. Table cell values are given as data.

## 1. PMC10403130 (PLOS ONE, Casari et al.; pone.0288336)

**Coverage:** Verbatim text was read for offsets 40000, 80000, 120000 and 180000. The 40000 and 80000 chunks contained only table rows with no KLHL10 mention. The 120000 chunk held all KLHL10 text and the Table 2 rows. The 180000 chunk held two reference titles. Not read verbatim: 0 to 39999, 159916 to 179999 (summary only, which reported references only), and 219916 to 244128 (summary only, no KLHL10).

**Variants, patients, phenotype, ACMG, TESE (verbatim):**
- Table 2, row 1 (gene KLHL10, "Spermatogenic failure 11 (SPGF11)", AD): patients "OSR42 OSR85", phenotype "NOA OAT", HGVSc "NM_152467.5:c.242A>T", HGVSp "p.N81I", dbSNP rs36065902, domain "BTB/POZ domain", ACMG "LP". The TESE cell reads "0" then "N/A". The text says OSR42 was negative, so I read the two values as OSR42 = 0 and OSR85 = N/A. That mapping is my inference.
- Table 2, row 2: OSR79, phenotype "AT", "NM_152467.3:c.1038dupG", "p.F347Vfs*2", ACMG "P", TESE "N/A".
- Text: "NOA patient OSR42 and OAT patient OSR85 carry a Likely Pathogenic missense variant in KLHL10."
- Text: "The AT patient OSR79 has instead a novel Pathogenic frameshift in KLHL10, F347Vfs*2"
- Text: "In humans, KLHL10 is responsible for the autosomal dominant spermatogenic failure-11 (SPGF11; MIM number: 615081)" and "that is characterized by oligozoospermia, and in some patients also by asthenozoospermia and teratozoospermia."
- Text: "As a matter of the fact, N81I has been previously reported in 3 patients, one NOA and two oligoasthenozoospermic"
- Text: "Patients OSR42, OSR19 and OSR9 carrying KLHL10, DMRT1 and PROKR2 mutations had negative sperm retrieval at TESE."

**Summary-only items:** The 40000 and 80000 model summaries listed KLHL10 sentences. Their content was confirmed verbatim in the 120000 chunk, so I did not separately verify those summary lines.

## 2. PMC8730311 (Houston et al., Hum Reprod Update 2021)

**Table II row (verbatim cell values, "Isolated infertility" section; caption: "...classified as moderate evidence or higher."):**
- Gene: KLHL10
- Location: 17q21.2
- Disorder: "Oligozoospermia; OMIM:615081"
- Inheritance pattern: AD
- Score: 10.5
- Conclusion: Moderate

**Other mentions:** None in the verbatim text read (0 to 119834). The rest of the article, 119834 to 179544, was summarized only, and the summary described reference-list content with no KLHL10.

## 3. PMC7831827 (Cannarella et al., Asian J Androl 2021)

Fully verbatim. All three chunks were read in full.
- Abstract: "The genes most frequently mutated were MEIOB, followed by USP9Y, KLHL10, NR5A1, and SOHLH1."
- Table 1, KLHL10 row: AD, OMIM 608778, "SF11", OAT, "1.3% (7/556)", "Maturation arrest at spermatid stage".
- Table 3 (oligozoospermia), Patient 5: KLHL10/NM_152467 (AD), c.*5C>G (het), rs188968821, gnomAD 0.5, MutationTaster "Disease causing", CADD 19.92, functional "No", interpretation "Uncertain".
- Table 4 (NOA), Patient 2: same variant and values.
- Results: "Similarly, the same KLHL10 rare variation (c.* 5C>G) was identified in one patient with oligozoospermia and one with NOA."
- Discussion: "KLHL10, with an autosomal dominant inheritance, is the hallmark of SPGF10 (OMIM 608778)."
- Discussion: "It encodes an evolutionarily conserved protein specifically expressed in spermatids."
- Discussion: the c.674A>C p. Gln21Pro and c.937G>A p. Ala313Thr variants are described as "affecting protein homodimerization" and reported "in patients with oligozoospermia."
- Discussion: "We also found a novel variant in the 3’ UTR region" and "the c.* 5C>G variant, in one patient with oligozoospermia and one with NOA." Also: "The functional role of this rare nucleotide alteration should be investigated."
- Table 3 and Table 4 footnotes: "KLHL10: kelch-like 10".
- Reference 34 title: "Non-invasive genetic diagnosis of male infertility using spermatozoal RNA:" followed by "KLHL10 mutations in oligozoospermic patients impair homodimerization".

## 4. PMC6505449 (Oud et al., Hum Reprod 2019; "A systematic review and standardized clinical validity assessment of male infertility genes")

Verbatim sentence, in the section on the genetics of male infertility. The full sentence is "At the moment, only three autosomal dominant genes are moderately linked to isolated male infertility: doublesex and mab-3 related transcription factor 1 (DMRT1), kelch like family member 10 (KLHL10) and synaptonemal complex protein 3 (SYCP3)." Quoted in parts:
- "only three autosomal dominant genes are moderately linked to isolated male infertility"
- "kelch like family member 10 (KLHL10) and synaptonemal complex protein 3 (SYCP3)"

No other KLHL10 mention appears in the verbatim text. The reference list has none.

## 5. PMC8568611, offset 39900 (verbatim Discussion)

The text from offset 39900 to the end was returned verbatim with no truncation. The article title and abstract were not read, since I started at 39900 as requested. Verbatim KLHL10 Discussion passages:
- "identified a heterogeneous KLHL10 gene at nucleotide 1528 (A→G) (located in exon 5)" (the source wording, which the authors likely meant as heterozygous)
- "As a testis-specific gene, KLHL10 is expressed in elongating and elongated sperm"
- "a high frequency of mutations in KLHL10 was also identified in infertile men with azoospermia or oligozoospermia"
- "Therefore, KLHL10 plays a critical role in spermatogenesis and male fertility."
- "It has been well evidenced that KLHL10 and CUL3 form a complex"
- "acts to recognize substrate proteins for ubiquitination-dependent degradation during sperm maturation"
- "the mutant mice harboring such an amino acid transversion failed to replicate the infertile phenotypes in the patient"
- "Previously, an A313T mutation located in Kelch 1 of KLHL10 identified in an oligozoospermic man"
- "Nevertheless, our report does not deny the importance of KLHL10 in male fertility"

Paraphrase (not verbatim): the authors screened 75 candidate genes in one patient with oligoasthenoteratozoospermia and found the I510V missense change in KLHL10 exon 5. Knock-in mice carrying the change showed no testis, spermatogenesis or motility defect at 10 weeks. The authors argue the discrepancy may reflect species differences or compensation by the other kelch repeats.

## Gaps and inconsistencies

- Item 1 TESE values for OSR85 and the OSR42 mapping are inferred from cell order.
- Item 1 gives SPGF11 with MIM 615081 in the text, while the Table 2 gene-level MIM is 608778. Item 3 calls the same gene "SPGF10 (OMIM 608778)". The naming differs across sources.
- For items 2 and 4, I did not read the full remainder of each page verbatim. The unread parts are reference lists, and the summaries reported no further KLHL10 mentions.

## URLs read

- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10403130 (offsets 40000, 80000, 120000, 180000)
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8730311 (offsets 0, 39917, 79917)
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7831827 (offsets 0, 39917, 79917)
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6505449 (offsets 0, 39917, 79917)
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8568611 (offset 39900)

# Spermatogenic Failure 11 (KLHL10): Disease Characteristics Report

**Scope and evidence notes**
- This report covers MONDO:0014037 (spermatogenic failure 11), OMIM 615081, caused by heterozygous variants in **KLHL10** (HGNC:18829). One paper mislabels KLHL10 as "SPGF10" ([PMID 32655042](https://pubmed.ncbi.nlm.nih.gov/32655042/)). SPGF10 is a separate entry, MONDO:0013901 (spermatogenic failure 10).
- I could not open OMIM, Orphanet, GenCC, gnomAD, MGI, ClinicalTrials.gov or the AUA guideline directly. Statements from them rest on search excerpts and are marked **[excerpt]**.
- The two foundational papers (Yan 2004, Yatsenko 2006) were read as abstracts only.

**Main points**
- KLHL10 encodes a spermatid-specific adaptor for a CUL3 ubiquitin ligase. Losing one copy makes male mice sterile.
- The human evidence is weaker than the disease label suggests. ClinVar now rates one of the three founding variants as benign, one as benign/likely benign and one as uncertain.
- The strongest single human allele found is a frameshift, p.F347Vfs*2, in one man.
- No KLHL10-specific treatment or ICSI outcome data were found.

---

## 1. Disease Information

**Overview.** SPGF11 is an isolated, autosomal dominant form of male infertility caused by defective late sperm development. The UniProt record (via NCBI) calls it "An infertility disorder caused by spermatogenesis defects." It describes reduced sperm concentration and motility with multiple structural defects. Oligozoospermia is usual, and teratozoospermia and moderate asthenozoospermia occur in some cases ([Q6JEL2](https://www.ncbi.nlm.nih.gov/protein/Q6JEL2)).

**Naming caveat.** MONDO defines the disease as "Any azoospermia in which the cause of the disease is a mutation in the KLHL10 gene" ([OLS4](https://www.ebi.ac.uk/ols4/api/search?q=MONDO:0014037&ontology=mondo&rows=3)). The founding patients were oligozoospermic, not azoospermic ([PMID 17047026](https://pubmed.ncbi.nlm.nih.gov/17047026/)). "KLHL10 azoospermia" is therefore a narrow label.

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0014037 (spermatogenic failure 11) |
| OMIM | 615081 (phenotype); 608778 (gene) |
| Other MONDO cross-references | DOID:0070180; MedGen 767367; UMLS C3554453; GARD 0015904 |
| Orphanet (group entry) | ORPHA:399805, male infertility with azoospermia or oligozoospermia due to single gene mutation **[excerpt]** ([Orphanet](https://www.orpha.net/consor/cgi-bin/OC_Exp.php?Lng=GB&Expert=399805)) |
| ICD-10 / ICD-11 | N46 / GB04.0, for the Orphanet group **[excerpt]** |
| MeSH | No disease-specific term found |

**Synonyms:** SPGF11; spermatogenic failure type 11; KLHL10 azoospermia; azoospermia caused by mutation in KLHL10.

**Source of information.** The data are aggregated from small case series, sequencing cohorts, variant databases and animal models. No registry or health-record cohort was found.

---

## 2. Etiology

**Primary cause.** Germline heterozygous KLHL10 variants. The proposed mechanism is reduced KLHL10 dosage or impaired self-association.

**Strength of the gene–disease link**

| Evidence | Direction | Source |
|---|---|---|
| 7 oligozoospermic men with missense or splicing changes; 3/270 (1.1%) severely oligozoospermic men vs 0/394 controls (P=0.02) | Supports | [PMID 17047026](https://pubmed.ncbi.nlm.nih.gov/17047026/) |
| Heterozygous and high-percentage chimeric male mice completely infertile | Supports | [PMID 15136734](https://pubmed.ncbi.nlm.nih.gov/15136734/) |
| Systematic review 2019: one of "only three autosomal dominant genes" moderately linked to isolated male infertility | Moderate | [PMID 30865283](https://pubmed.ncbi.nlm.nih.gov/30865283/) |
| Systematic review 2021: score 10.5, "Moderate" | Moderate | [PMID 34498060](https://pubmed.ncbi.nlm.nih.gov/34498060/) |
| GenCC-listed submission, evaluated January 2025: "Limited" **[excerpt]** | Weaker | [GenCC](https://search.thegencc.org/genes/HGNC:18829) |
| 325 Chinese infertile men and 100 fertile controls: synonymous changes only | Against a major role | [PMID 20218307](https://pubmed.ncbi.nlm.nih.gov/20218307/) |
| p.I510V knock-in mice normal | Against that variant | [PMID 34433733](https://pubmed.ncbi.nlm.nih.gov/34433733/) |

**Risk factors**
- *Genetic:* a heterozygous KLHL10 variant. No modifier genes or GWAS loci specific to SPGF11 were found.
- *Environmental:* none established. Male sex is required for the known phenotype.

**Protective factors and gene–environment interactions.** None documented for SPGF11.

---

## 3. Phenotypes

No study gives reliable penetrance-adjusted frequencies. The frequencies below are qualitative.

| Phenotype | Type | HPO term | Frequency and evidence |
|---|---|---|---|
| Male infertility | Clinical | HP:0003251 (Male infertility) | Defining feature |
| Low sperm count | Laboratory | HP:0000798 (Oligozoospermia) | Usual; all 7 founding patients ([PMID 17047026](https://pubmed.ncbi.nlm.nih.gov/17047026/)) |
| Count <10⁶/ml | Laboratory | HP:0034818 (Severe oligozoospermia) | A subset; the man with the intron 3 deletion had 1.7 × 10⁶/ml, described as severe ([VCV000040010](https://www.ncbi.nlm.nih.gov/clinvar/variation/40010/)) |
| Reduced motility | Laboratory | HP:0012207 (Reduced sperm motility) | Some cases ([PMID 37540677](https://pubmed.ncbi.nlm.nih.gov/37540677/)) |
| Abnormal morphology | Laboratory | HP:0012864 (Abnormal sperm morphology) | Some cases ([PMID 37540677](https://pubmed.ncbi.nlm.nih.gov/37540677/)) |
| Azoospermia | Laboratory | HP:0000027 (Azoospermia) | Rare; one p.R329C carrier ([VCV000996145](https://www.ncbi.nlm.nih.gov/clinvar/variation/996145/)) |
| Non-obstructive azoospermia | Laboratory | HP:0011961 (Non-obstructive azoospermia) | Rare; one p.N81I carrier in the Italian cohort ([PMID 37540677](https://pubmed.ncbi.nlm.nih.gov/37540677/)) |
| Sertoli cell-only histology | Biopsy | HP:0034299 (Sertoli cell-only phenotype) | Same p.N81I carrier; causal link uncertain |

**Characteristics**
- *Onset:* recognised in adulthood, when conception fails. The defect presumably begins with spermatogenesis at puberty (inferred).
- *Severity:* variable, from asthenoteratozoospermia to azoospermia.
- *Progression:* no longitudinal data.
- *Other organs:* no extra-testicular features were found in the sources reviewed.

**Quality of life.** There are no SPGF11-specific data. In 40 men with non-obstructive azoospermia, depression scores were mild in 27.5% and moderate in 10%. Quality-of-life domain scores ranged from 58.75% to 72.92% ([PMID 31879204](https://pubmed.ncbi.nlm.nih.gov/31879204/)).

---

## 4. Genetic and Molecular Information

**Gene.** KLHL10 (HGNC:18829), 17q21.2, GRCh38 chr17:41,835,684–41,848,383, seven exons ([NCBI Gene 317719](https://www.ncbi.nlm.nih.gov/gene/317719)). The protein has 608 residues, with a BTB domain (39–106) and six kelch repeats (292–574) ([Q6JEL2](https://www.ncbi.nlm.nih.gov/protein/Q6JEL2)).

**Reported variants** (NM_152467.5 unless stated; all heterozygous where zygosity was given)

| Variant | Type / domain | Clinical context | ClinVar status | Population frequency |
|---|---|---|---|---|
| c.1038dupG, p.F347Vfs*2 (NM_152467.3) | Frameshift, kelch region | 1 man labelled "AT" | Not checked; rated pathogenic by the authors ([PMID 37540677](https://pubmed.ncbi.nlm.nih.gov/37540677/)) | Described as novel |
| c.985C>T, p.R329C | Missense, kelch 1 | 1 azoospermic man | Pathogenic, **no assertion criteria** ([VCV000996145](https://www.ncbi.nlm.nih.gov/clinvar/variation/996145/)) | ~0.00001–0.00003 |
| c.937G>A, p.A313T | Missense, kelch 1 | Founding series | Uncertain significance ([VCV000040009](https://www.ncbi.nlm.nih.gov/clinvar/variation/40009/)) | ~0.0002–0.0004 |
| c.647A>C, p.Q216P | Missense, BACK domain **[excerpt]** | Founding series, 4 men **[excerpt]** | Benign/likely benign ([VCV000040008](https://www.ncbi.nlm.nih.gov/clinvar/variation/40008/)) | ~0.0004–0.0048 |
| c.1302+123_1302+126del | Intron 3 deletion, proposed cryptic splice site | Founding series, 1 man | Benign ([VCV000040010](https://www.ncbi.nlm.nih.gov/clinvar/variation/40010/)) | None listed in ClinVar |
| c.242A>T, p.N81I | Missense, BTB | 1 NOA and 1 OAT patient in an Italian cohort; also NOA in Brazil | Uncertain significance ([VCV000684736](https://www.ncbi.nlm.nih.gov/clinvar/variation/684736/)); authors rated likely pathogenic | ~0.0002–0.0009 |
| c.887T>C, p.I296T | Missense, kelch 1 | NOA, Brazil | Conflicting ([VCV000684737](https://www.ncbi.nlm.nih.gov/clinvar/variation/684737/)) | ~0.001–0.008 |
| c.1528A>G, p.I510V | Missense, kelch 5 | 1 man with OAT | Not checked | 0.015% of East Asians |
| c.*5C>G | 3′ UTR | 1 oligozoospermic, 1 NOA | Not checked; authors: "Uncertain" ([PMID 32655042](https://pubmed.ncbi.nlm.nih.gov/32655042/)) | 0.5% |

NOA = non-obstructive azoospermia; OAT = oligoasthenoteratozoospermia. I read "AT" as asthenoteratozoospermia. The Brazilian source is [PMID 31479588](https://pubmed.ncbi.nlm.nih.gov/31479588/), with variant details taken from a later review ([PMID 40847540](https://pubmed.ncbi.nlm.nih.gov/40847540/)).

**Interpretation**
- **The founding alleles have eroded.** One laboratory reclassified the intron 3 deletion as benign, citing frequency-type criteria (BS1, BS2). It still credited supporting functional evidence (PS3).
- **Q216P is too common for a highly penetrant dominant cause.** At a frequency near 0.0035, roughly 0.7% of people would carry it (my calculation).
- **The control data are inconsistent.** The 2006 abstract says alterations were absent in 394 controls. OMIM notes that one control carried Q216P, "suggestive of partial penetrance" **[excerpt]** ([OMIM 608778](https://omim.org/entry/608778)).
- **Only one KLHL10 single-gene record came back as pathogenic in ClinVar.** The likely-pathogenic part of my query failed, so such records may exist. Many missense records are of uncertain significance.

**Functional consequences.** "Two KLHL10 missense mutations (A313T and Q216P) resulted in impaired homodimerization" in yeast assays ([PMID 17047026](https://pubmed.ncbi.nlm.nih.gov/17047026/)). Haploinsufficiency is demonstrated in mice. A dominant-negative effect in humans is possible but unproven.

**Origin.** Germline; no somatic role found.

**Modifier genes, epigenetic changes, chromosomal abnormalities.** None established for SPGF11.

---

## 5. Environmental Information

No toxin, lifestyle factor or infectious agent is known to cause or modify SPGF11. General male-fertility risks may add to a genetic defect, but this has not been studied in KLHL10 carriers.

---

## 6. Mechanism / Pathophysiology

### Causal chain

1. **A heterozygous KLHL10 variant** reduces the amount of functional protein or impairs its self-association. *(Dosage effect shown in mice; impaired homodimerization shown in yeast.)*
2. This **leads to** too little functional KLHL10 in elongating and elongated spermatids. *(Inferred in humans.)*
3. This **results in** reduced activity of the CUL3–KLHL10 ubiquitin ligase. *(Inferred; the KLHL10–CUL3 interaction itself is demonstrated.)*
4. The mechanism then **branches**:
   - **4a. Caspase branch.** Loss of the complex **reduces** the controlled caspase activation needed for sperm individualization. *(Demonstrated in Drosophila only.)*
   - **4b. Substrate branch.** Loss of the complex **causes** failed turnover of spermatid proteins such as SPATA3. *(Candidate substrate; consequence inferred.)*
5. These defects **lead to** asynchronous spermatid maturation, degeneration of late spermatids and sloughing of germ cells. *(Demonstrated in mice.)*
6. This **results in** a marked loss of late spermatids and few, abnormal or poorly motile sperm. *(Spermatid loss shown in mice; semen findings seen in patients.)*
7. This **causes** male infertility.

### Supporting detail

**Expression.** "KLHL10 is exclusively expressed in the cytoplasm of elongating and elongated spermatids (steps 9-16)" ([PMID 15136734](https://pubmed.ncbi.nlm.nih.gov/15136734/); mouse).

**Ubiquitin ligase complex.** "CUL3 bound the BTB/POZ domain of KLHL10," and the two proteins co-immunoprecipitated from testis lysates. CUL3 protein appears in spermatid steps 10–16, overlapping KLHL10 ([PMID 16162871](https://pubmed.ncbi.nlm.nih.gov/16162871/)).

**Caspase control (Drosophila)**
- Mutations in testis-specific Cullin-3, Roc1b or Klhl10 reduce or abolish effector caspase activation in spermatids ([PMID 17880263](https://pubmed.ncbi.nlm.nih.gov/17880263/)).
- "Soti competes with dBruce for binding to Klhl10, the E3 substrate recruitment subunit." This creates graded caspase activity ([PMID 20643358](https://pubmed.ncbi.nlm.nih.gov/20643358/)).
- Whether this pathway operates the same way in human spermatids is not established.

**Candidate mammalian substrates.** SPATA3 (HGNC:17884) and SPATA6 (HGNC:18309) bind KLHL10. A thesis reports that KLHL10 overexpression increased ubiquitination of SPATA3 but not SPATA6 **[excerpt]** ([UNR thesis](https://scholarwolf.unr.edu/entities/dissertation/205579ff-c78d-4c11-92a5-c4c2c49a41ec)).

**Dosage sensitivity.** A mouse transgenic-rescue abstract concluded that both reduced (50% or less) and increased KLHL10 disrupt spermiogenesis **[excerpt]** ([Biol Reprod 2008;78 Suppl 1:196](https://academic.oup.com/biolreprod/article-abstract/78/Suppl_1/196/2954309)). This matters for any future gene-replacement approach.

**Structure.** I found no solved KLHL10 structure. Structures of related adaptors with CUL3, such as KLHL22, show homodimeric assemblies **[excerpt]** ([Nat Commun 2024](https://www.nature.com/articles/s41467-024-48045-2.pdf)). This makes a homodimerization defect plausible but does not prove it.

**Metabolic, immune and omics data.** No SPGF11 patient transcriptomic, proteomic, metabolomic, single-cell or spatial data were found, and no immune mechanism is described.

### Ontology terms

| Aspect | Terms |
|---|---|
| Biological process | GO:0007283 (spermatogenesis); GO:0007286 (spermatid development); GO:0007291 (sperm individualization); GO:0016567 (protein ubiquitination); GO:0043161 (proteasome-mediated ubiquitin-dependent protein catabolic process) |
| Molecular function | GO:1990756 (ubiquitin-like ligase-substrate adaptor activity); GO:0042803 (protein homodimerization activity) |
| Cellular component | GO:0031463 (Cul3-RING ubiquitin ligase complex); GO:0005737 (cytoplasm) |
| Cell types | CL:0000018 (spermatid); CL:4030037 (late spermatid); CL:0000019 (sperm) |
| Partner gene | HGNC:2553 (CUL3) |

---

## 7. Anatomical Structures Affected

| Level | Structure |
|---|---|
| Body system | UBERON:0000079 (male reproductive system) |
| Primary organ | UBERON:0000473 (testis) |
| Tissue | UBERON:0001343 (seminiferous tubule of testis); UBERON:0004813 (seminiferous tubule epithelium) |
| Cells | CL:4030037 (late spermatid), primary; CL:0000019 (sperm), downstream |
| Subcellular | GO:0005737 (cytoplasm) |
| Clinical sample | UBERON:0001968 (semen) |

- **Secondary organs:** none reported.
- **Lateralization:** bilateral involvement is expected for a germline defect but is not specifically documented.

---

## 8. Temporal Development

- **Onset:** detected in adult life. The reported p.I510V patient was 34, with four years of infertility ([PMID 34433733](https://pubmed.ncbi.nlm.nih.gov/34433733/)). The man with the intron 3 deletion was 53 ([VCV000040010](https://www.ncbi.nlm.nih.gov/clinvar/variation/40010/)).
- **Pattern:** insidious; found during infertility evaluation.
- **Course:** presumed chronic and lifelong. No natural-history study exists, and no staging system or remission is described.
- **Critical period:** unknown. Whether sperm output falls with age in carriers, which would affect sperm-banking advice, has not been studied.

---

## 9. Inheritance and Population

**Inheritance.** HP:0000006 (Autosomal dominant inheritance).
- *Penetrance:* unknown, and probably incomplete if the commoner missense alleles contribute at all.
- *Expressivity:* variable.
- *Segregation:* weak. A 2019 review excerpt noted that parental samples were not studied for the moderately linked dominant genes; I could not confirm that wording verbatim ([PMID 30865283](https://pubmed.ncbi.nlm.nih.gov/30865283/)). Inheritance could not be traced for p.I510V.
- *Transmission:* a dominant male-infertility allele could persist through carrier females. Heterozygous female mice are fertile **[excerpt]** ([Biol Reprod 2008](https://academic.oup.com/biolreprod/article-abstract/78/Suppl_1/196/2954309)).
- *Anticipation, founder effects, germline mosaicism, consanguinity:* not reported.

**Epidemiology.** No prevalence or incidence estimate exists for SPGF11. Cohort detection rates are below; they count reported variants, not confirmed diagnoses.

| Cohort | KLHL10 finding |
|---|---|
| 556 oligozoospermic men **[excerpt for denominator]** | 7 (1.3%) ([PMID 17047026](https://pubmed.ncbi.nlm.nih.gov/17047026/)) |
| 270 severely oligozoospermic men (US-led study) | 3 (1.1%) (same study) |
| 99 idiopathic Italian patients | 3 (3.0%; my calculation) ([PMID 37540677](https://pubmed.ncbi.nlm.nih.gov/37540677/)) |
| 25 Italian patients | 2, same uncertain 3′ UTR variant ([PMID 32655042](https://pubmed.ncbi.nlm.nih.gov/32655042/)) |
| 16 NOA patients, Brazil | 2 men with uncertain variants ([PMID 40847540](https://pubmed.ncbi.nlm.nih.gov/40847540/)) |
| 325 Chinese infertile men | 0 missense variants ([PMID 20218307](https://pubmed.ncbi.nlm.nih.gov/20218307/)) |

**Context.** Infertility affects about 7% of men ([PMID 17047026](https://pubmed.ncbi.nlm.nih.gov/17047026/)). A genetic cause was found in about 4% of all infertile men in a 2021 review ([PMID 34498060](https://pubmed.ncbi.nlm.nih.gov/34498060/)).

**Demographics.** Only males are affected. Reports come from the US, Italy, France, Brazil and China, which reflects where testing was done rather than true distribution.

---

## 10. Diagnostics

**Clinical tests**
- **Semen analysis** is the key test: count, motility and morphology.
- **Hormones, examination and scrotal assessment** help separate obstructive from non-obstructive causes. No SPGF11-specific hormone profile exists.
- **Testis biopsy:** late spermatid loss is expected from mouse data. One review table lists "Maturation arrest at spermatid stage" for KLHL10 ([PMID 32655042](https://pubmed.ncbi.nlm.nih.gov/32655042/)). One human p.N81I carrier instead had Sertoli cell-only histology ([PMID 37540677](https://pubmed.ncbi.nlm.nih.gov/37540677/)).
- **Sperm RNA testing** was proposed as a non-invasive alternative to biopsy. RT-PCR efficiency was 91–99% ([PMID 17047026](https://pubmed.ncbi.nlm.nih.gov/17047026/)). I found no evidence of routine use.

**Genetic testing sequence**
1. **Karyotype.** The 2024 AUA/ASRM amendment keeps the threshold at <5 million/ml, with raised FSH, testicular atrophy or impaired sperm production **[excerpt]**.
2. **Y-chromosome microdeletion testing.** The threshold was lowered to azoospermia or ≤1 million/ml **[excerpt]** ([AUA 2024](https://www.auanet.org/documents/Guidelines/PDF/2024%20Guidelines/Male%20Infertility%20Amendment%20Summary%202024.pdf); [PMID 39145501](https://pubmed.ncbi.nlm.nih.gov/39145501/)).
3. **Exome or panel testing including KLHL10.** NCIT:C101295 (Whole Exome Sequencing); NCIT:C15709 (Genetic Testing).

**Yield of exome testing for male infertility overall**

| Study | Yield |
|---|---|
| 292 clinical exomes, 2025 | 22.9% with a relevant finding; 10.2% to 19.8% excluding CF carriers ([PMID 39180390](https://pubmed.ncbi.nlm.nih.gov/39180390/)) |
| 571 men with NOA, 2025 | 6.1% ([PMID 40896145](https://pubmed.ncbi.nlm.nih.gov/40896145/)) |
| 167 men with primary infertility, 2024 | 23 men (13.8%, my calculation) with variants in known genes ([PMID 39267058](https://pubmed.ncbi.nlm.nih.gov/39267058/)) |
| 99 Italian men, 2023 | 12.1%, including the KLHL10 cases ([PMID 37540677](https://pubmed.ncbi.nlm.nih.gov/37540677/)) |

**Other tests.** Whole-genome sequencing could find non-coding or structural KLHL10 variants, but no such SPGF11 case was found. Mitochondrial, repeat-expansion, FISH, liquid-biopsy and metabolomic tests have no specific role.

**Reporting advice (my judgement)**
- Check population frequency before calling any KLHL10 missense variant causal.
- Truncating variants deserve more weight, because the mouse mechanism is haploinsufficiency.
- Test parents and brothers where possible.

**Diagnostic criteria.** No formal criteria exist.

**Differential diagnosis**

| Condition | Distinguishing feature |
|---|---|
| Klinefelter syndrome or other karyotype anomaly | Karyotype |
| Y-chromosome (AZF) microdeletion | AZF testing |
| CFTR-related obstruction | Obstructive picture; CFTR variants |
| Other monogenic spermatogenic failure (e.g. TEX11, NR5A1, DMRT1, SYCP3) | Panel or exome |
| Acquired causes | History, examination, hormones |

**Screening.** No newborn or population screening applies. Cascade testing of relatives is reasonable only for a clearly pathogenic variant.

---

## 11. Outcome and Prognosis

- **Survival:** no evidence of reduced life expectancy, though this has not been studied. Mortality measures do not apply.
- **Main morbidity:** infertility and its psychological impact (section 3).
- **Natural fertility:** reduced, but not necessarily zero where some sperm are produced. Carriers of missense variants may be fertile, since one control reportedly carried Q216P.
- **Recovery:** no spontaneous or treated recovery reported.
- **Sperm retrieval:** one p.N81I carrier with NOA had a negative testicular sperm extraction ([PMID 37540677](https://pubmed.ncbi.nlm.nih.gov/37540677/)). A single case cannot guide prognosis, especially as the variant's role is uncertain.
- **Prognostic markers:** none validated.

---

## 12. Treatment

**No treatment corrects the KLHL10 defect, and no KLHL10-specific outcome data were found.** Options follow general male-infertility care.

| Option | NCIT term | Evidence in SPGF11 |
|---|---|---|
| Intracytoplasmic sperm injection (ICSI) | NCIT:C185482 (Intracytoplasmic Sperm Injection) | Logical where sperm are present; no KLHL10 outcomes |
| In vitro fertilization | NCIT:C16580 (In Vitro Fertilization) | Used as the platform for ICSI |
| Surgical sperm retrieval | NCIT:C94427 (Sperm Retrieval) | One negative attempt reported |
| Insemination, including donor sperm | NCIT:C16739 (Artificial Insemination) | General option |
| Genetic counselling | NCIT:C15240 (Genetic Counseling) | Recommended before assisted reproduction |

**Indirect ICSI evidence.** In men with a *different* genetic cause (AZFc deletion) and counts below 1 million/ml, live birth was lower than in controls: "49% vs. 72%, p = 0.01" ([PMID 38983692](https://pubmed.ncbi.nlm.nih.gov/38983692/)). This should not be extrapolated directly to KLHL10.

**Pharmacotherapy and pharmacogenomics.** No drug has SPGF11-specific evidence.

**Advanced therapies.** I found no gene, cell or RNA therapy for KLHL10. Gene replacement would need tight dose control, because overexpression also harms mouse spermiogenesis. I could not query ClinicalTrials.gov, so the absence of trials is unconfirmed.

**Suggested pathway (my synthesis)**
1. Complete the standard infertility evaluation.
2. Add exome or panel testing if it is unexplained.
3. If ejaculated sperm are present, consider ICSI.
4. If azoospermic, discuss sperm retrieval with an honest statement of uncertainty.
5. Discuss donor sperm or adoption as alternatives.

---

## 13. Prevention

- **Primary prevention:** not possible for the genetic defect itself. Preimplantation testing is technically conceivable for a clearly pathogenic familial variant. It would be hard to justify for uncertain variants.
- **Secondary prevention:** early semen analysis in adult male relatives who carry a pathogenic variant. Sperm banking is a reasonable discussion point but has no supporting data here.
- **Tertiary prevention:** psychological support and avoiding ineffective treatment.
- **Genetic counselling:** each child of a carrier has a 50% chance of inheriting an autosomal dominant variant. Daughters would be expected to be unaffected carriers and sons at risk of infertility. The authors of the 2006 study noted that transmission through assisted reproduction is a growing concern ([PMID 17047026](https://pubmed.ncbi.nlm.nih.gov/17047026/)).
- **Caveat on female carriers:** a 2026 mouse study found that female offspring lacked most Klhl10 frameshift mutations. This suggests a possible role in oogenesis or early embryos ([PMID 42272131](https://pubmed.ncbi.nlm.nih.gov/42272131/)). The human relevance is unknown.
- **Immunization, public health and prophylactic measures:** not applicable.

---

## 14. Other Species and Natural Disease

**Naturally occurring disease.** No KLHL10-related infertility was found in livestock or companion animals. OMIA could not be checked directly.

| Species | Gene | Relevance |
|---|---|---|
| NCBITaxon:10090 (Mus musculus) | Klhl10, Gene ID 66720 | 98.7% amino acid identity with human ([PMID 15136734](https://pubmed.ncbi.nlm.nih.gov/15136734/)) |
| NCBITaxon:7227 (Drosophila melanogaster) | Klhl10, Gene ID 3354863 | Conserved Cullin-3 partner in spermatids ([PMID 17880263](https://pubmed.ncbi.nlm.nih.gov/17880263/)) |
| NCBITaxon:8090 (Oryzias latipes) | klhl10 | Testis-specific; RNA in water tracks mating attempts ([PMID 41198842](https://pubmed.ncbi.nlm.nih.gov/41198842/)) |
| NCBITaxon:7955 (Danio rerio) | klhl10 | Downregulated in triploid fish with altered male development ([PMID 41611118](https://pubmed.ncbi.nlm.nih.gov/41611118/)) |
| NCBITaxon:6239 (Caenorhabditis elegans) | spe-26 | Described as functionally overlapping ([PMID 39982357](https://pubmed.ncbi.nlm.nih.gov/39982357/)) |

**Boar.** KLHL10 protein was enriched in highly osmotically resistant boar sperm and described as a spermatogenesis quality marker ([PMID 43057117](https://pubmed.ncbi.nlm.nih.gov/43057117/)).

**Transmission.** Not infectious; no zoonotic potential.

---

## 15. Model Organisms

| Model | Findings | Match to human disease |
|---|---|---|
| **Mouse null allele** (heterozygous and chimeric) | 47 chimeras from six ES cell lines. "High-percentage chimeric and heterozygous males were completely infertile because of disrupted spermiogenesis" ([PMID 15136734](https://pubmed.ncbi.nlm.nih.gov/15136734/)) | Good for dominant inheritance and late spermatid failure; more severe than most human cases |
| **Mouse transgenic rescue** | Infertility tied to dosage; overexpression also harmful **[excerpt]** ([Biol Reprod 2008](https://academic.oup.com/biolreprod/article-abstract/78/Suppl_1/196/2954309)) | Supports haploinsufficiency |
| **Mouse knockout** | Spermatid differentiation arrested at step 9 **[excerpt]** ([UNR thesis](https://scholarwolf.unr.edu/entities/dissertation/205579ff-c78d-4c11-92a5-c4c2c49a41ec)) | No human biallelic case found |
| **Mouse p.I510V knock-in** | "did not exhibit any defects in testis development, spermatogenesis, or sperm motility at ten-weeks-of-age"; homozygotes had normal litter size ([PMID 34433733](https://pubmed.ncbi.nlm.nih.gov/34433733/)) | Argues against this variant being causal |
| **Drosophila mutants** | Reduced or absent spermatid caspase activation ([PMID 17880263](https://pubmed.ncbi.nlm.nih.gov/17880263/)) | Informative for mechanism |
| **Yeast interaction assays** | A313T and Q216P impair homodimerization ([PMID 17047026](https://pubmed.ncbi.nlm.nih.gov/17047026/)) | Biochemical effect only |

**Limitations**
- Heterozygous male mice are fully sterile, while human carriers vary and may be fertile.
- The caspase mechanism has not been confirmed in mammals.
- No mouse carrying A313T, Q216P, N81I, R329C or F347Vfs*2 was found.
- No human organoid or iPSC model was found.

**Applications.** Studying spermiogenesis, testing variant effects and gene-drive design. A 2026 study used Klhl10's haploinsufficiency to select against frameshift-carrying mouse sperm ([PMID 42272131](https://pubmed.ncbi.nlm.nih.gov/42272131/)).

---

## Key Knowledge Gaps

1. No published family segregation was found for any KLHL10 variant.
2. Penetrance is unknown, and population frequencies undermine several cited alleles.
3. Human substrates of the CUL3–KLHL10 ligase are not established.
4. No genotype-specific ICSI or sperm-retrieval outcomes exist.
5. Validity ratings differ: "Moderate" in two systematic reviews and "Limited" in GenCC **[excerpt]**.

**Recommendation for the knowledge base entry:** record inheritance as autosomal dominant and mechanism as haploinsufficiency (mouse-demonstrated). Mark the human gene–disease validity as *limited to moderate*. Do not list Q216P or the intron 3 deletion as established pathogenic variants without noting their current ClinVar status.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 29 |
| Resolved | 24 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 5 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 24 |
| On topic | 15 |
| Off topic | 0 |

24 of 29 references resolved; the rest could not be looked up either way.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 47 |
| Resolved | 40 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 4 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 26 |
| Terms named correctly | 26 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:615081` (1 mention)
- `DOID:0070180` (1 mention)
- `ORPHA:399805` (1 mention)

40 of 47 terms resolved to a current term; the rest could not be looked up either way.