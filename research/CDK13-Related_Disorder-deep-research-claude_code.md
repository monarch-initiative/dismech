---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-10T04:31:50.935937'
end_time: '2026-12-10T04:37:39.946073'
duration_seconds: 349.01
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: CDK13-Related Disorder
  mondo_id: MONDO:0044302
  category: Mendelian
  causal_genes: CDK13
  omim_id: OMIM:617360
  synonyms: CDK13-related congenital heart defects-intellectual disability-facial
    dysmorphism syndrome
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
  web_search_requests: 6
  num_turns: 20
  total_cost_usd: 1.265509735
  session_id: 18283a33-7932-4670-8278-d2d899fa73df
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 125
  retrieval_calls: 123
  assistant_text_blocks: 2
citation_count: 8
reference_validation:
  total_references: 26
  verified: 26
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 25
  quotes_valid: 23
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:28807008
  - PMID:29021403
  relevance_assessed: 26
  on_topic: 21
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 65
  verified: 61
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 41
  labels_matching: 41
  not_configured: 3
  not_configured_terms:
  - OMIM:617360
  - ORPHA:646278
  - DOID:0112247
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** CDK13-Related Disorder
- **MONDO ID:** MONDO:0044302 (if available)
- **Causal gene(s):** CDK13
- **OMIM:** OMIM:617360
- **Synonyms:** CDK13-related congenital heart defects-intellectual disability-facial dysmorphism syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **CDK13-Related Disorder** covering all of the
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

I'm pulling short exact quotes and key numbers from the CDK13 abstracts. PubMed pages are behind a browser check, so I'm reading them through NCBI E-utilities instead.

# CDK13-related disorder (MONDO:0044302): research report

**Scope and how this was gathered.** This report covers the germline Mendelian disorder caused by heterozygous variants in **CDK13** (HGNC:1733 (CDK13); 7p14.1; OMIM gene 603309). I followed the identifiers given: MONDO:0044302 / OMIM:617360. The somatic role of CDK13 in cancer is kept separate in §4 and §14, and is not treated as part of this disorder.

PubMed and GeneReviews web pages were behind a browser check and could not be opened. Abstracts were read through NCBI E-utilities (efetch) instead. Quotes below are exact but short (under 125 characters), because of the retrieval tool's quote limit. Full abstracts were not reproduced. I could not retrieve OMIM's clinical synopsis, ClinGen, ClinVar, gnomAD, DECIPHER, MGI/IMPC or ZFIN records. Those gaps are flagged where they matter.

---

## 1. Disease information

**Overview.** This is an autosomal dominant neurodevelopmental syndrome, usually caused by a de novo variant. Its core features are:
- developmental delay or intellectual disability
- feeding difficulties
- facial dysmorphism
- variably penetrant structural heart defects

It is caused by variants in the protein kinase domain of **CDK13**.

The GeneReviews summary, *CDK13-Related Disorder* (PMID 30702837; guideline/expert review), was read via its efetch record. That record lists Garavelli L and Contrò G as authors, first posted 2019-01-31 and updated 2026-09-01. Wikipedia, seen only in search results, cites Bostwick 2019 as the original chapter author, so authorship has changed between versions. It states:
- "Fewer than half of affected individuals have congenital heart defects."
- "About two thirds have behavioral issues."

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0044302 (congenital heart defects, dysmorphic facial features, and intellectual developmental disorder) | OLS4 |
| OMIM (phenotype) | 617360 | MONDO xref |
| OMIM (gene) | 603309 | HGNC |
| Orphanet | ORPHA:646278 | MONDO xref |
| DOID | DOID:0112247 | MONDO xref |
| GARD | 0025887 | MONDO xref |
| MedGen / UMLS | 1385307 / C4479246 | MONDO xref |
| ICD-10/ICD-11, MeSH | Not retrieved. No disease-specific code was found. | — |

**Synonyms** (MONDO): "CDK13-related congenital heart defects-intellectual disability-facial dysmorphism syndrome"; "CHDFIDD". The literature also uses "CDK13-related disorder" and "CDK13-RD" (PMID 35063350).

**Data source type.** The data come from aggregated case series: the discovery exome cohort, then series of 9, 15, 16, 18, 27 and 41 individuals, plus single case reports. There are no EHR-derived data.

**Lump/split call to surface.** Two autosomal recessive reports exist:
- a homozygous p.(Asn1097Lys) with a Wolfram-like phenotype (PMID 33879837)
- a hypomorphic kinase-domain variant validated by episignature (PMID 39800774)

Fischer et al. call this "a never before described autosomal recessive form of CHDFIDD". MONDO:0044302 is framed as AD (OMIM 617360). I have not decided whether these belong under this entry or a separate AR entity. The KB should make that call explicitly.

## 2. Etiology

**Causal factor.** Heterozygous, usually de novo, germline CDK13 variants.

- **Discovery.** Sifrim et al. exome-sequenced 1,891 congenital heart defect (CHD) probands. They report: "We identified three genome-wide significant S-CHD disorders caused by DNMs in CHD4, CDK13 and PRKD1." (PMID 27479907; primary, human; S-CHD = syndromic CHD, DNM = de novo mutation)
- **Ascertainment yield.** GeneReviews, as seen only in a search snippet (not read directly; label as a lead), gives about 1.8% (7/398) in syndromic CHD and about 0.3% (11/3158) in undiagnosed developmental delay. These are selected-cohort yields, not risk-factor estimates.
- **Inheritance pattern.** GeneReviews: "CDK13-related disorder is an autosomal dominant disorder typically caused by a de novo pathogenic variant." Inheritance from a "mildly affected or apparently unaffected parent" is rare but reported (PMID 30702837). Contrò et al. 2025 "observed two cases of mother-to-daughter transmission" (PMID 39971730).

**Environmental risk factors, protective factors, gene–environment interactions.** None reported. I found no supporting literature and none is expected for a de novo monogenic disorder.

**Modifier genes.** None reported.

## 3. Phenotypes

Frequencies come from separate cohorts, and the denominators differ. The discovery cohort was selected for CHD, so cardiac frequencies are inflated there.

| Phenotype | HPO | Frequency / evidence |
|---|---|---|
| DD / ID | HP:0001263 (Global developmental delay); HP:0001249 (Intellectual disability) | "Almost all" (GeneReviews, PMID 30702837). Mild–moderate ID in 16/22 (PMID 36599938). |
| Motor impairment / delay | — (no HPO term looked up) | 41/41 (PMID 36599938) |
| Speech delay / childhood apraxia of speech (CAS) | HP:0000750 (Delayed speech and language development) | "CAS was common (14/22)". Augmentative and alternative communication (AAC) used in early childhood by 24/41. Receptive language was stronger than expressive (PMID 36599938). |
| Feeding difficulties (infancy) | HP:0011968 (Feeding difficulties) | "feeding difficulties (15/16)" (PMID 29021403). GeneReviews says a majority, with "a minority requiring gastrostomy tube feeding". |
| Structural heart defects | HP:0001631 (Atrial septal defect); HP:0001629 (Ventricular septal defect); also HP:0001643 (Patent ductus arteriosus), HP:0001642 (Pulmonic stenosis), HP:0001647 (Bicuspid aortic valve) as candidate terms | 9/16 (PMID 29021403); 13/19 (PMID 29222009); "at least 42% of all known individuals" (PMID 29393965); "Fewer than half" (GeneReviews). Bostwick: "33% (3/9) of individuals without structural heart disease" (PMID 28807008). The ASD (10) / VSD (5) counts appear only in a GeneReviews search snippet. Candidate terms other than ASD/VSD were not checked against cohort counts. |
| Facial dysmorphism | HP:0000316 (Hypertelorism); HP:0000582 (Upslanted palpebral fissure); HP:0000286 (Epicanthus); HP:0000369 (Low-set ears); HP:0000358 (Posteriorly rotated ears); HP:0000219 (Thin upper lip vermilion); HP:0000431 (Wide nasal bridge) | "high penetrance of facial dysmorphism" (PMID 28807008, summary). Van den Akker: "The variability in the phenotypes impedes an à vue diagnosis" (PMID 29393965). Nasal features 14/16 (PMID 29222009). **Individual feature frequencies were not retrieved.** These HPO terms are candidates only. |
| Dental: widely spaced, peg-shaped teeth | — | "may represent a previously unappreciated diagnostic clue" (PMID 29222009) |
| Seizures | HP:0001250 (Seizure) | 4/16 (PMID 29021403). Listed as "less common" in GeneReviews. |
| Behavioral problems | HP:0000708 (Atypical behavior) | About two-thirds (GeneReviews) |
| Autism | HP:0000717 (Autism) | 7/41 (PMID 36599938) |
| Anxiety | HP:0000739 (Anxiety) | Newly reported in PMID 35063350. About half of that cohort per a secondary search summary, not verified. |
| Sleep disturbance | HP:0002360 (Sleep disturbance) | "disrupted sleep" (PMID 35063350). About a quarter had sleep problems (PMID 36599938). |
| Cryptorchidism | — (not looked up) | "About 40% of males" (GeneReviews) |
| Structural brain anomalies | HP:0001273 (Abnormal corpus callosum morphology); HP:0001274 (Agenesis of corpus callosum) as candidates | The Hamilton & Suri review mentions structural brain malformations (PMID 30904094, summary). **No frequency retrieved.** |
| Ocular: congenital glaucoma, buphthalmos, posterior embryotoxon, Duane anomaly | HP:0000501 (Glaucoma); HP:0009921 (Duane anomaly) | "bilateral congenital glaucoma, posterior embriotoxon, buphthalmos and Duane anomaly" (PMID 39971730; spelling as in source). Proposed as a possible ocular pattern. |
| Craniosynostosis, skeletal and spinal anomalies | HP:0002650 (Scoliosis) as a candidate | Complex craniosynostosis (PMID 39971730). Craniocervical junction anomalies (GeneReviews). |
| Hearing impairment | HP:0000365 (Hearing impairment) | GeneReviews recommends annual audiology. Hearing loss was a feature of the AR Wolfram-like case (PMID 33879837). |
| Renal / sacral anomalies | — | "less often" (PMID 28807008, summary) |

**Onset and course.** Congenital or neonatal (feeding problems, CHD). Developmental features show in infancy. The course is static, not degenerative. No natural-history study was retrieved.

**Quality of life.** No EQ-5D, SF-36 or PROMIS data were found. The main functional burden comes from communication impairment (most children used AAC in early childhood) and motor impairment (PMID 36599938).

## 4. Genetic and molecular information

**Gene.** CDK13 (HGNC:1733 (CDK13)); cyclin-dependent kinase 13. Previous symbol CDC2L5; aliases CHED, CDC2L, KIAA1791. Entrez 8621, UniProt Q14004, Ensembl ENSG00000065883 (HGNC REST).

**Variant spectrum (germline, human).**
- **Predominantly missense in the kinase domain.** Bostwick: variants show "clustering in the ATP and magnesium binding sites" (PMID 28807008).
- **Recurrent hotspots:**
  - p.Asn842Ser: "the remaining seven unrelated individuals had a recurrent, previously published p.Asn842Ser variant" (PMID 28807008).
  - p.Gly717Arg: "represents a hotspot in addition to p.Asn842Ser" (PMID 29222009).
  - Hamilton 2018: "five identical p.(Asn842Ser) substitutions and two p.(Gly717Arg) substitutions" (PMID 29021403).
- **Other variants named:**
  - novel missense p.Asn842Asp and p.Lys734Glu (PMID 28807008)
  - canonical splice variant c.2898-1G>A (PMID 29021403)
  - 2 nonsense variants, a recurrent frameshift, and a splice variant giving 2 aberrant transcripts (PMID 29393965, summary)
- **Weak genotype–phenotype correlation:**
  - van den Akker: "does not demonstrate an obvious genotype-phenotype correlation" (PMID 29393965). That paper also says "2 individuals harboring a stop codons at the end of the kinase domain might have a milder phenotype".
  - Morison: "No genotype-phenotype correlations were found." (PMID 36599938)
- **Recessive alleles:** homozygous p.(Asn1097Lys) (PMID 33879837); a hypomorphic kinase-domain variant (PMID 39800774). The Fischer abstract does not name that variant.

**Functional consequence (contested).**
- Hamilton 2018 proposes a "likely dominant negative mode of action" (PMID 29021403).
- Hamilton & Suri 2019 describe a "trend toward milder phenotypes in patients with mutations predicted to cause haploinsufficiency". They hypothesise that missense variants act dominant-negatively by sequestering cyclin K. They add: "Functional studies to validate this hypothesis have not yet been carried out, however." (PMID 30904094; review)
- I found no primary human functional study that settles the mechanism.

**Classification and population data.** ClinVar, ClinGen and gnomAD were **not retrieved**.
- A ClinGen gene–disease validity assertion was not found.
- PanelApp Australia lists CDK13 as Green for congenital heart defects (search result only; structured database; not opened).
- Allele frequencies and constraint metrics were not retrieved.

**Somatic (separate from this disorder).** Insco et al.: "patient-mutated CDK13 accelerates zebrafish melanoma" (PMID 37079685; model organism plus human tumour data). This concerns somatic melanoma and is **not** evidence about the germline syndrome.

**Epigenetics.**
- Rouxel 2022: "revealed a global hypomethylated profile in individuals with CDK13-RD" and "We define a CDK13-RD DNA methylation episignature as a diagnostic tool" (PMID 35063350).
- The episignature has been used to validate an AR hypomorph (PMID 39800774).
- A DNAm signature redirected a suspected Kabuki case to a CDK13 diagnosis (PMID 35043535).

**Chromosomal abnormalities.** No CNV-defined CDK13 syndrome was found. DECIPHER was not queried.

## 5. Environmental information

Not applicable. No environmental, lifestyle or infectious contributors are reported.

## 6. Mechanism and pathophysiology

**Causal chain.** Steps marked *[inferred]* are not shown directly in human tissue.

1. **A heterozygous germline CDK13 variant**, usually a de novo kinase-domain missense variant clustering at ATP/Mg²⁺-binding residues (PMID 28807008), **leads to** a CDK13 protein with altered kinase function. *[inferred]* Kinase activity of patient variants was not measured in any retrieved abstract.
2. **Normal CDK13 function.** CDK13 forms a complex with cyclin K: "the crystal structure of the transcription kinase Cdk13 and its Cyclin K subunit at 2.0 Å resolution" (PMID 26748711; in vitro). The complex "phosphorylates both Ser5 and Ser2 of the RNA polymerase II C-terminal domain (CTD)" (PMID 26748711).
   - The complex is GO:0002945 (cyclin K-CDK13 complex).
   - Activities: GO:0008353 (RNA polymerase II CTD heptapeptide repeat kinase activity); GO:0004693 (cyclin-dependent protein serine/threonine kinase activity).
   - CDK13 also "is required for ZC3H14 phosphorylation, which is necessary and sufficient to promote nuclear RNA degradation" (PMID 37079685; cell and model work in a cancer context). Process: GO:0071027 (nuclear RNA surveillance).
3. **The mechanism then branches.** *[hypothesis, unresolved]*
   - **3a. Dominant negative:** missense mutants sequester cyclin K (PMIDs 29021403, 30904094).
   - **3b. Partial loss of function or haploinsufficiency:** suggested by milder phenotypes with predicted truncating variants (PMIDs 30904094, 29393965). It is also suggested by mouse data showing CHD in 17% of heterozygous LoF animals (PMID 39556044).
4. **Either branch results in** dysregulated transcription elongation, RNA processing and/or nuclear RNA surveillance in developing tissues. *[inferred from biochemistry]*
   - Processes: GO:0034243 (regulation of transcription elongation by RNA polymerase II); GO:0048024 (regulation of mRNA splicing, via spliceosome).
   - Cdk13 knockdown changes gene expression (PMID 26748711).
   - A genome-wide hypomethylation signature appears in patient blood (PMID 35063350). That it is downstream of step 3 is *[inferred]*.
5. **Branch: heart.** Loss of Cdk13 **leads to** defective cardiogenesis in mouse (septal and outflow defects), with two heart-development genes differentially expressed (PMID 39556044) → human ASD, VSD and other CHD.
   - Process: GO:0007507 (heart development).
   - Cell types: CL:0000746 (cardiac muscle cell); a possible CL:2000073 (migratory cardiac neural crest cell) contribution is *[inferred, not shown]*.
6. **Branch: craniofacial and neural.** Cdk13 deficiency **results in** facial clefts and "hypoplastic branches of the trigeminal nerve", with changed neurogenesis gene expression (PMID 38511331; mouse) → facial dysmorphism and palatal anomalies.
   - Process: GO:0007399 (nervous system development).
   - Cell types: CL:0011012 (neural crest cell); CL:0011020 (neural progenitor cell).
7. **Branch: brain.** Reduced brain size occurs in hypomorphic embryos (PMID 31440507; mouse) → DD/ID, speech apraxia and behavioural features. The link from step 6/7 neural findings to human cognition is *[inferred]*.

**Subcellular location.** GO:0005634 (nucleus); GO:0016607 (nuclear speck). The nuclear-speck term is suggested from CDK13's RNA-processing role. I did not verify that localisation in a retrieved source.

**Metabolic, immune and other omics.** None reported. There is a single case of HLH (hemophagocytic lymphohistiocytosis) followed by ALL (acute lymphoblastic leukemia) (PMID 35651941). The authors say it "suggests that individuals with CDK13-related disorder also face risk of developing cancers". That is one case report and does not establish a cancer predisposition (see §11). No single-cell, spatial or CRISPR-screen data specific to the disorder were found.

## 7. Anatomical structures affected

- **Heart:** UBERON:0000948 (heart); UBERON:0002085 (interatrial septum); UBERON:0002094 (interventricular septum)
- **Brain:** UBERON:0000955 (brain); UBERON:0002336 (corpus callosum)
- **Face:** UBERON:0001456 (face); UBERON:0001716 (secondary palate), from mouse clefting
- **Eye:** UBERON:0000970 (eye), from the 2025 ocular findings
- **Also involved, no UBERON term looked up:** genitourinary system (cryptorchidism), skeleton and spine, kidney (rare)
- **Lateralization:** not applicable. One case of situs inversus partialis exists (PMID 38910624). Only the title was retrieved.

## 8. Temporal development

- **Onset:** congenital. Prenatal presentations have been reported:
  - isolated polyhydramnios and micrognathia (PMID 41940745, title only)
  - PMID 37351084 (title only)
- **Course:** static and lifelong. No longitudinal natural-history data were retrieved.
- **Critical periods:** infancy, for feeding and gastrostomy decisions. Early childhood, for speech and AAC intervention (PMID 36599938).

## 9. Inheritance and population

- **Inheritance:** AD, mostly de novo. Rare inheritance from mildly affected parents (PMIDs 30702837, 39971730).
- **Recessive forms:** rare, possibly a distinct form (PMIDs 33879837, 39800774). Consanguinity is relevant only for these.
- **Penetrance and expressivity:** expressivity is variable. Incomplete penetrance is implied by "mildly affected or apparently unaffected" carrier parents (GeneReviews).
- **Recurrence risk:** "Each child of an individual with CDK13-related disorder has a 50% chance of inheriting the pathogenic variant." (PMID 30702837)
- **Germline mosaicism:** no specific data retrieved.
- **Anticipation and founder effects:** none.
- **Prevalence:** unknown. MalaCards, citing Orphanet, gives a point prevalence below 1 in 1,000,000. That is secondary aggregation and not confirmed on Orphanet. Published case counts are about 44 by 2019 (PMID 30904094), more than 100 by 2025 when the later series are summed. The sum is my inference.
- **Sex ratio and geography:** no skew reported. The 41-person cohort came from 10 countries, 22 of them male (PMID 36599938).

## 10. Diagnostics

- **Diagnosis:** "established in a proband with a heterozygous pathogenic variant in CDK13 identified by molecular genetic testing" (PMID 30702837).
- **Clinical criteria:** none. There is no recognizable gestalt (PMID 29393965), so genome-wide testing is favoured: exome or genome sequencing, NCIT:C101295 (Whole Exome Sequencing), or a multigene ID/CHD panel.
- **Episignature:** a validated DNAm episignature (PMID 35063350) is used for VUS (variant of uncertain significance) resolution and recessive alleles (PMID 39800774).
- **Work-up:** echocardiography, NCIT:C16525 (Echocardiography Test); EKG/echo "as indicated"; audiology (GeneReviews).
- **Differential diagnosis:** Kabuki syndrome, as the DNAm-redirected case shows (PMID 35043535). Other syndromic CHD+ID genes in the discovery study include CHD4 and PRKD1 (PMID 27479907). Wolfram syndrome applies for the AR phenotype (PMID 33879837). The full GeneReviews differential table was not retrieved.
- **Screening:** no newborn or carrier screening. Prenatal and preimplantation testing are possible once the familial variant is known (GeneReviews; PMID 35034425, title only).

## 11. Outcome and prognosis

- **Survival:** no survival or life-expectancy data were found. Mortality is expected to depend on the severity of any heart defect. That is my inference.
- **Morbidity:** lifelong ID, communication impairment, and motor impairment in 41/41 (PMID 36599938). Feeding dependence in a minority (GeneReviews).
- **Cancer:** a single ALL case (PMID 35651941) is anecdotal. There is no surveillance recommendation, and this should not be curated as a predisposition.
- **Prognostic factors:** possibly milder outcomes with truncating variants (PMIDs 29393965, 30904094). This is weak evidence.

## 12. Treatment

There is no disease-specific therapy. Management is supportive, per GeneReviews (PMID 30702837) and Contrò 2025 recommendations (PMID 39971730; abstract confirms recommendations exist but their content was not retrieved).

| Intervention | NCIT |
|---|---|
| Feeding therapy; gastrostomy for persistent feeding issues | NCIT:C52006 (Gastrostomy) |
| Speech-language therapy and AAC. "The high prevalence of speech and language impairment underscores the importance of tailored speech therapy" (PMID 36599938) | NCIT:C159273 (Speech Language Therapy), not label-verified in OLS; next hit after Speech Therapist (C19177) |
| Physical and occupational therapy | NCIT:C15302 (Physical Therapy); NCIT:C121351 (Occupational Therapy) |
| Cardiac surgery for CHD as indicated | NCIT:C157806 (Cardiac Surgery) |
| Standard antiseizure medications | NCIT:C264 (Anticonvulsant Agent) |
| Genetic counseling | NCIT:C15240 (Genetic Counseling) |

**Clinical trials and research studies.** NCT04382573 is an observational study, "Better Delineation of CDK13 Related Phenotype and Epigenetic Signature" (seen in search results only). No gene, RNA or targeted therapies were found. CDK12/13 inhibitors such as THZ531 (PMID 27571479) are oncology tools and are not relevant to treating this disorder. Pharmacogenomics: not applicable.

## 13. Prevention

- **Primary prevention:** not applicable, because most cases are de novo.
- **Reproductive options:** genetic counseling. Prenatal or preimplantation testing for familial variants (GeneReviews; PMID 35034425).
- **Tertiary prevention:** surveillance of feeding and growth, development, audiology annually, cardiac follow-up, seizures, and ophthalmology. Ophthalmology is suggested by the 2025 ocular findings (PMID 39971730); its inclusion in their formal recommendations was not verified.

## 14. Other species and natural disease

- **Natural disease:** none found. OMIA was not queried.
- **Orthologs:** mouse Cdk13 is used experimentally (NCBITaxon:10090 (Mus musculus)). The ortholog Gene ID was not retrieved.
- **Zebrafish:** CDK13 has been studied only for somatic melanoma (PMID 37079685; NCBITaxon:7955 (Danio rerio)). It is not a model of this syndrome.

## 15. Model organisms (mouse)

| Model | Key findings | PMID |
|---|---|---|
| Cdk13 tm1a/tm1a (gene-trap; the authors call it hypomorphic, with residual protein) | Embryonic lethal by E16.5. Defects in heart (thin ventricular walls), brain (reduced size), kidney, liver and palate (cleft secondary palate in 2/4 at E15.5). Death attributed to heart failure. | 31440507 (Nováková 2019) |
| Hypomorph and knockout (craniofacial) | Cleft lip/palate in hypomorphs; midfacial cleft in knockouts. "Cdk13 deficiency leads to development of hypoplastic branches of the trigeminal nerve". | 38511331 (Hampl 2024) |
| Cdk13 tm1b (EUCOMM; loss of function, exons 3–4 deleted) | Homozygotes mostly lethal by E15.5. CHD in 4/4 homozygotes (AVSD, DORV, VSD). **CHD in 8/47 (17.02%) heterozygotes**: VSDs, DORV, bicuspid aortic valve. | 39556044 (Waheed-Ullah 2024) |

AVSD = atrioventricular septal defect; DORV = double outlet right ventricle.

**How well the models fit.** Cardiac and craniofacial features are recapitulated. The heterozygous tm1b result is the most disease-relevant, because human patients are heterozygous. It also supports a contribution from haploinsufficiency.

**Limitations.** Homozygous lethality prevents study of postnatal neurodevelopment or behaviour. No knock-in of a patient missense variant (e.g. p.Asn842Ser) was found, so the dominant-negative hypothesis remains untested in vivo. MGI and IMPC records were not checked.

---

## Sources (all read via NCBI E-utilities efetch or PMC unless noted)

- Sifrim 2016 Nat Genet, PMID 27479907
- Bostwick 2017 Genome Med, PMID 28807008
- Hamilton 2018 J Med Genet, PMID 29021403
- van den Akker 2018 Clin Genet, PMID 29393965
- Uehara 2018 Eur J Med Genet, PMID 29222009
- Hamilton & Suri 2019 Adv Genet (review), PMID 30904094
- GeneReviews, PMID 30702837
- Rouxel 2022 Genet Med, PMID 35063350
- Morison 2023 EJHG, PMID 36599938
- Contrò 2025 Clin Genet, PMID 39971730
- Fischer 2025 Clin Epigenetics, PMID 39800774
- Acharya 2021 J Hum Genet, PMID 33879837
- Marwaha 2022 AJMG A, PMID 35043535
- Cui 2022 Front Genet, PMID 35651941
- Greifenberg 2016 Cell Rep, PMID 26748711
- Insco 2023 Science, PMID 37079685
- Mouse models, read in PMC full text:
  - Nováková 2019, PMID 31440507: [PMC6694211](https://pmc.ncbi.nlm.nih.gov/articles/PMC6694211/)
  - Waheed-Ullah 2024, PMID 39556044: [PMC11911135](https://pmc.ncbi.nlm.nih.gov/articles/PMC11911135/)
- Mouse model, abstract only: Hampl 2024, PMID 38511331
- Ontology IDs: [EBI OLS4](https://www.ebi.ac.uk/ols4/), [HGNC REST](https://rest.genenames.org/fetch/symbol/CDK13)
- Secondary, search results only (leads, not verified): [MalaCards](https://www.malacards.org/card/congenital_heart_defects_dysmorphic_facial_features_and_intellectual_developmental_disorder), [PanelApp Australia](https://panelapp-aus.org/panels/76/gene/CDK13/), [NCT04382573](https://clinicaltrials.gov/study/NCT04382573), [GeneReviews Bookshelf](https://www.ncbi.nlm.nih.gov/books/NBK536784/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 26 |
| Resolved | 26 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 25 |
| Quoted claims found in source | 23 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 26 |
| On topic | 21 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:28807008` *(abstract only)*: "high penetrance of facial dysmorphism"
  - closest text in source: "There was a high penetrance for a unique constellation of facial dysmorphism and global developmental delay, as well as less frequently seen renal and sacral anomalies"
- `PMID:29021403` *(abstract only)*: "likely dominant negative mode of action"
  - closest text in source: "The location of the missense mutations in a key catalytic domain suggests that they are likely to cause loss of catalytic activity but retention of cyclin K binding, resulting in a dominant negative mode of action"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 65 |
| Resolved | 61 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 41 |
| Terms named correctly | 41 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:617360` (1 mention)
- `ORPHA:646278` (1 mention), reported as "Orphanet"
- `DOID:0112247` (1 mention), reported as "DOID"

61 of 65 terms resolved to a current term; the rest could not be looked up either way.