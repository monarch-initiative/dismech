---
provider: claude_code
model: claude_code default (not recorded)
cached: false
start_time: '2026-11-30T01:44:41.042208'
end_time: '2026-11-30T01:48:11.794467'
duration_seconds: 210.75
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Streptococcus Pneumoniae Discitis
  mondo_id: MONDO:8000003
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Pneumococcal discitis; Pneumococcal spondylodiscitis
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
  models_used: []
  web_search_requests: 13
  num_turns: 19
  total_cost_usd: 0.810025385
  session_id: 075a3981-127f-46c7-95cf-c50ac2d4b537
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 31
  retrieval_calls: 29
  assistant_text_blocks: 2
citation_count: 13
reference_validation:
  total_references: 15
  verified: 15
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 13
  quotes_valid: 11
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:24481748
  - PMID:24209735
  relevance_assessed: 15
  on_topic: 9
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 2
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  unresolvable_prefixes:
  - GARD
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Streptococcus Pneumoniae Discitis
- **MONDO ID:** MONDO:8000003 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Pneumococcal discitis; Pneumococcal spondylodiscitis
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Streptococcus Pneumoniae Discitis** covering all of the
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

I'm collecting sources (PubMed IDs, guidelines, case series) for the pneumococcal discitis report, then I'll write it.

# Streptococcus pneumoniae discitis (MONDO:8000003): research report

**How I scoped this.** MONDO:8000003 is an infectious disease with **no causal human gene**. The template leaves the causal gene blank, and none exists. The cause is the bacterium *Streptococcus pneumoniae* (the pneumococcus). Almost nothing is published about pneumococcal infection of the disc alone. The literature describes it as part of pneumococcal vertebral osteomyelitis (PVO), spondylodiscitis, and spinal or paraspinal infection, so this report draws on those sources. The genetics and model-organism sections are mostly not applicable, and I say so in each.

**What I could and could not check.** PubMed's own search pages were blocked by a cookie wall. I checked PMIDs through the Europe PMC API and read full text on PMC. Ontology IDs that I did not look up in this session (HPO, GO, CL, UBERON, NCIT, ICD) are given as **term labels only**. They need to be mapped before they go into the knowledge base.

---

## 1. Disease information

**Overview.** This is infection of the intervertebral disc space, usually together with the neighbouring vertebral bodies (spondylodiscitis), caused by *S. pneumoniae*. It is uncommon.
- A 2014 review says: "spinal and paraspinal infections due to *Streptococcus pneumoniae* are uncommonly reported" (Siddiq, Musher & Darouiche, Eur J Clin Microbiol Infect Dis 2014;33:517–527, **PMID 24481748**, https://hcahealthcare.elsevierpure.com/en/publications/spinal-and-paraspinal-pneumococcal-infectionsa-review/).
- The same review cites a large vertebral osteomyelitis series in which pneumococci caused **1.3%** of cases (https://springerlink.bibliotecabuap.elogim.com/doi/10.1007/s10096-013-1997-3).

**Identifiers**

| Identifier | Value | Status |
|---|---|---|
| Mondo | MONDO:8000003, "Streptococcus pneumoniae discitis" | Retrieved (https://conceptlibrary.saildatabank.com/api/v1/ontology/node/MONDO:8000003/) |
| Mondo parents | bacterial arthritis; pneumococcal infection; infectious discitis | Retrieved, same source |
| GARD | GARD:0028191 | Retrieved, same source |
| MeSH | Discitis, D015299 (tree: Infections → Bone Diseases, Infectious → Spondylitis → Discitis); no pneumococcus-specific heading | Retrieved (https://cdek.wustl.edu/mesh/D015299/) |
| OMIM | None (not a Mendelian disease) | — |
| Orphanet | None found | — |
| ICD-10 / ICD-11 | Not retrieved | In practice coded as pyogenic disc infection plus an organism code; verify before use |

**Synonyms:** pneumococcal discitis; pneumococcal spondylodiscitis; pneumococcal vertebral osteomyelitis (overlapping term); *S. pneumoniae* spinal infection.

**Evidence base.** All of it is aggregated from case reports, small retrospective case series and literature reviews. There are no registries specific to this disease.

## 2. Etiology

**Cause.** Infection with *S. pneumoniae*, which in most cases reaches the spine through the blood.
- In a Japanese series, "all patients except one had a positive blood culture for *Streptococcus pneumoniae*" (Suzuki et al., BMC Infect Dis 2013;13:525, **PMID 24209735**, https://pmc.ncbi.nlm.nih.gov/articles/PMC3833677/).

**Risk factors** (all from human clinical series):
- **Age.** Median age 69 years (range 35–88) (PMID 24209735). Siddiq et al. describe a bimodal age distribution with "a much more pronounced second peak with 31 cases between 50 to 79 years of age" (PMID 24481748).
- **Sex.** Mostly male: 34 male and 16 female in the 50 reviewed cases (PMID 24481748); 5 of 14 (36%) were women in the Suzuki series (PMID 24209735).
- **Diabetes.** "Five patients (36%) had diabetes mellitus" (PMID 24209735).
- **Alcohol.** "Four (29%) had heavy alcohol intake." This was significantly more common than in other invasive pneumococcal disease (29% vs 6%, P = 0.02) (PMID 24209735).
- **Other conditions.** Malignancy in 14%, immunosuppressive drugs or chemotherapy in 14%, and smoking in 6 of 12 patients (PMID 24209735).
- **HIV.** A case report describes HIV infection presenting as pneumococcal spondylodiscitis (PMID 9026596, title only).

**Genetic risk factors.** No studies specific to this disease were found. General host susceptibility to invasive pneumococcal disease (for example asplenia or antibody deficiency) is plausible, but I did not retrieve evidence for it in this search.

**Protective factors.** Pneumococcal vaccination is the only plausible one (see Section 13). No genetic protective variants are known.

**Gene–environment interactions.** No data.

## 3. Phenotypes

Frequencies come from Suzuki et al. (n=14, PMID 24209735) unless another source is named. HPO IDs were not retrieved.

| Phenotype (suggested HPO label) | Type | Frequency / notes |
|---|---|---|
| Fever | Sign | 93% (13/14). Turner et al. noted "a lack of febrile response" in some patients (PMID 10825053) |
| Back pain / neck pain | Symptom | 86% (12/14). Two patients were picked up only on CT |
| Lumbar spine involvement | Location | 64% |
| Cervical spine involvement | Location | 29% |
| Spinal epidural abscess | Sign / imaging | 50% on MRI |
| Psoas (iliopsoas) abscess | Sign / imaging | 8/14 in total, including 5 combined with epidural abscess |
| Bacteremia | Laboratory | 13/14. Turner et al. found it in 5/8 (PMID 10825053) |
| Elevated ESR / CRP | Laboratory | Reported as "common features" (Gandrapu et al., Case Rep Infect Dis 2018, **PMID 30402305**, https://pmc.ncbi.nlm.nih.gov/articles/PMC6196796/) |
| Endocarditis, meningitis, arthritis, pneumonia | Concurrent infections | Single cases each in Suzuki. Earlier literature: endocarditis 4/28 (14%), meningitis 5/28 (18%) |
| Neurological deficit | Sign | Non-viridans streptococcal VO caused more neurological symptoms (Murillo et al., Clin Microbiol Infect 2014, **PMID 23889700**) |

- **Onset and course.** Adult onset, mostly late adulthood. Usually acute to subacute, but symptoms can be prolonged: Turner et al. describe "prolonged symptoms" (PMID 10825053), and one case report describes four months of progressive back pain without fever (PMID 30402305).
- **Quality of life.** 23% of survivors had functional impairment at discharge (PMID 24209735). No EQ-5D or SF-36 data exist.

## 4. Genetic / molecular information

- **Not applicable for the host.** There are no causal genes, pathogenic variants, ClinVar entries or chromosomal abnormalities.
- **Pathogen side.** Capsular serotype matters for vaccine coverage, but the main series did not record it: "The serotypes of *S. pneumoniae* were not evaluated" (PMID 24209735).
- **Epigenetics.** No data.

## 5. Environmental information

- **Infectious agent:** *Streptococcus pneumoniae*, a Gram-positive, lancet-shaped diplococcus (NCBI Taxonomy 1313, a standard ID not retrieved in this session).
- **Lifestyle factors:** heavy alcohol use (29%) and smoking (50%) (PMID 24209735). One case report links the disease to alcoholism.
- **Toxic or occupational exposures:** none reported.

## 6. Mechanism / pathophysiology

**Causal chain** (inferred from clinical series and general pneumococcal biology; there are no experimental studies of this disease):

1. *S. pneumoniae* colonizes the nasopharynx. This leads, in a susceptible host, to invasion and bacteremia. Weiser et al. describe invasive disease as a dead end for the organism, so the factors that drive it must also help colonization or transmission (Weiser, Ferreira & Paton, Nat Rev Microbiol 2018, https://pmc.ncbi.nlm.nih.gov/articles/PMC5949087; PMID not retrieved).
2. The capsule's resistance to phagocytosis results in sustained bacteremia. The capsule is "essential" for invasive disease but is not the only determinant (https://pmc.ncbi.nlm.nih.gov/articles/PMC6422050).
3. Blood-borne seeding of the vertebral end-plates and disc leads to spondylodiscitis. The 93% bacteremia rate supports a blood-borne route (PMID 24209735). The anatomical route itself (through end-plate blood vessels) is inferred.
   - **Branch:** seeding can also happen at the same time as other sites, such as endocarditis or meningitis. In streptococcal VO, "concomitant infection was specifically related to *S. pneumoniae* (p<0.05)" (PMID 23889700).
4. Pneumolysin (a cytotoxin) and surface proteins (PspA, PspC, LytA), together with host neutrophil-driven inflammation, result in disc and bone destruction. These proteins are listed as major pneumococcal virulence factors (https://www.nature.com/articles/nrmicro1871.pdf). Their role at the spine is inferred.
5. Spread into contiguous soft tissue leads to epidural, paravertebral and psoas abscesses (seen in up to 50% of cases; PMID 24209735).
6. Inflammation, abscess formation and bone collapse result in pain, fever, and sometimes spinal cord or nerve-root compression.

**Suggested GO process labels:** inflammatory response; neutrophil chemotaxis; defense response to Gram-positive bacterium; bone resorption.
**Suggested CL labels:** neutrophil; macrophage; osteoclast; nucleus pulposus cell.
**Omics, single-cell and CRISPR data:** none exist for this disease.

## 7. Anatomical structures affected

- **Primary:** intervertebral disc, adjacent vertebral bodies and end-plates, mostly lumbar (64%), then cervical (29%) (PMID 24209735). Thoracic involvement occurs, for example T8–T9 with a paravertebral abscess (PMID 30402305).
- **Secondary:** epidural space, psoas muscle, paravertebral soft tissue, heart valves, meninges, joints.
- **Body systems:** musculoskeletal; nervous system (when complications occur); cardiovascular (endocarditis).
- **Suggested UBERON labels:** intervertebral disk; vertebral body; lumbar vertebra; epidural space; psoas major muscle.
- **Subcellular level:** not applicable.
- **Lateralization:** midline structure, so not applicable.

## 8. Temporal development

- **Onset:** adult or older adult. Onset is acute to subacute, sometimes indolent (PMIDs 10825053, 30402305).
- **Course:** the infection is self-limited once treated. Treatment is long: median antibiotic duration was 52 days (range 20–330), compared with 15 days for other invasive pneumococcal disease (PMID 24209735).
- **Time window for intervention:** in 79% of patients, IV beta-lactam therapy began within one week of symptom onset (PMID 24209735).

## 9. Inheritance and population

- **Inheritance:** not applicable (infection). Penetrance, anticipation, founder effects and carrier frequency do not apply.
- **Frequency among invasive pneumococcal disease:** "Among 208 patients with IPD, we identified 14 with PVO (6.4%; 95% CI, 3.5–10%)" (PMID 24209735).
- **Share of vertebral osteomyelitis:** about 1.3% (cited in PMID 24481748).
- **Context for all spondylodiscitis:** in Germany, incidence rose from 5.4 to 11.0 per 100,000 between 2005 and 2021, and "inpatient mortality also surged significantly by 347%" (**PMID 37980371**, https://pmc.ncbi.nlm.nih.gov/articles/PMC10657388/). France rose from 6.1 to 11.3 per 100,000 between 2010 and 2019 (cited there).
- **Pneumococcus-specific incidence:** not available.
- **Sex ratio:** about 2:1 male to female (PMID 24481748).
- **Reporting:** case series come from Japan, the UK, the US and Spain. The Nottingham authors argue it is "not a rare event" (PMID 10825053).

## 10. Diagnostics

**Recommended work-up**
- **Blood cultures.** Positive in about 60–93% of cases (PMIDs 10825053, 24209735).
- **Biopsy or abscess aspiration** when blood cultures are negative. In the review, "Pneumococcus was most frequently isolated from material obtained at the site of the infection" (PMID 24481748). One case had negative blood cultures and was diagnosed from biopsy and aspirate (PMID 30402305).
- **Imaging.** MRI is the localizing study of choice: "Magnetic resonance imaging was used to localize the spinal infection in five patients" (PMID 10825053). CT is used for bone changes and to guide biopsy.
- **Inflammatory markers:** ESR and CRP.
- **Echocardiography** to look for endocarditis, which occurs in about 14% of cases (earlier literature, cited in PMID 24209735).
- **Antibiotic susceptibility testing.** In the Suzuki series all strains were susceptible to penicillin G and levofloxacin (MIC ≤2 μg/mL).

**Guideline.** The 2015 IDSA native vertebral osteomyelitis guideline (Berbari et al., Clin Infect Dis 2015;61:e26–46, **PMID 26229122**) says NVO is usually diagnosed in patients with recalcitrant back pain and raised inflammatory markers, with or without fever. It recommends image-guided biopsy and holding back empiric antibiotics until the organism is known, unless the patient is septic or neurologically compromised (https://academic.oup.com/cid/article/61/6/859/452950).

**Differential diagnosis:** *S. aureus* vertebral osteomyelitis, which non-viridans streptococcal VO "mimicked" (PMID 23889700); tuberculous spondylitis; other streptococci (viridans streptococci, which point to endocarditis); Modic degenerative changes; spinal metastasis.

**Genetic testing, omics diagnostics and screening:** not applicable.

## 11. Outcome / prognosis

- **Suzuki series:** 30-day mortality 0/14, compared with 20.3% for other invasive pneumococcal disease. One late death occurred from aspiration pneumonia on day 37, and 23% had functional impairment at discharge (PMID 24209735).
- **Earlier literature:** mortality 7/28 (25%) (cited in PMID 24209735).
- **Complications:** epidural or psoas abscess, cord compression, endocarditis, meningitis, septic arthritis.
- **Poor prognostic markers:** concomitant endocarditis or meningitis is a likely poor prognostic marker, inferred from the higher mortality in older series. No validated prognostic model exists.

## 12. Treatment

**Antibiotics.** These are beta-lactams; suggested NCIT labels are Penicillin G, Ceftriaxone, Antibiotic therapy.
- All 14 Suzuki patients received a beta-lactam (PMID 24209735).
- In the review, "Most patients were treated with 6 weeks of parenteral antimicrobials" (PMID 24481748).
- An example regimen: ceftriaxone 2 g IV every 12 hours for 6 weeks, then oral cephalexin for 4 weeks (PMID 30402305).

**Duration.** In pyogenic VO generally, "6 weeks of antibiotic treatment is not inferior to 12 weeks" (Bernard et al., Lancet 2015, **PMID 25468170**, NCT00764114). Cure rates were 90.9% in both arms (https://pubmed.ncbi.nlm.nih.gov/25468170/). The IDSA guideline also supports about 6 weeks for most patients (PMID 26229122).

**Surgery or intervention** (NCIT labels: Drainage; Spinal decompression): percutaneous drainage of abscesses, and surgical decompression for neurological compromise or instability.

**Supportive care:** pain control, bracing and rehabilitation.

**Pharmacogenomics, gene therapy, cell therapy and other targeted therapies:** not applicable. No disease-specific clinical trials were found.

## 13. Prevention

**Primary prevention: pneumococcal conjugate vaccines (PCV15, PCV20, PCV21).**
- In October 2024, ACIP recommended one PCV dose for all adults ≥50 years who have not had one. It already covered adults aged 19–64 years with risk conditions (CDC MMWR 2025;74(1), https://cdc.gov/mmwr/volumes/74/wr/mm7401a1.htm).
- In adults aged 50–64, PCV20 and PCV21 would have covered an estimated 56% and 83% of invasive pneumococcal disease cases, respectively (same source).
- Benefit specifically against spinal infection has not been studied.

**Risk-factor modification:** alcohol reduction, diabetes control, and stopping smoking.

**Tertiary prevention:** echocardiography and neurological monitoring, completing the full course of antibiotics, and imaging follow-up.

**Genetic counseling:** not applicable.

## 14. Other species

No naturally occurring pneumococcal discitis in animals was found. Canine discospondylitis exists but is usually caused by other organisms, and I did not retrieve sources on it in this session. Zoonotic potential is not established, and OMIA does not apply.

## 15. Model organisms

No animal model of pneumococcal discitis was found. Mouse models of pneumococcal bacteremia and of *S. aureus* disc or vertebral infection exist in the general literature, but I did not retrieve them in this session. The usual model-organism resources (MGI, IMPC and similar) do not apply because there is no causal host gene.

---

## Key references (PMIDs checked through Europe PMC)

1. Siddiq DM, Musher DM, Darouiche RO. Spinal and paraspinal pneumococcal infections – a review. *Eur J Clin Microbiol Infect Dis* 2014;33:517–27. **PMID 24481748**
2. Suzuki H et al. Pneumococcal vertebral osteomyelitis at three teaching hospitals in Japan, 2003–2011. *BMC Infect Dis* 2013;13:525. **PMID 24209735** (https://pmc.ncbi.nlm.nih.gov/articles/PMC3833677/)
3. Turner DP, Weston VC, Ispahani P. *S. pneumoniae* spinal infection in Nottingham, UK: not a rare event. *Clin Infect Dis* 1999;28:873–81. **PMID 10825053**
4. Murillo O et al. Streptococcal vertebral osteomyelitis: multiple faces of the same disease. *Clin Microbiol Infect* 2014;20:O33–8. **PMID 23889700**
5. Gandrapu B et al. Vertebral osteomyelitis secondary to pneumococcal infection. *Case Rep Infect Dis* 2018. **PMID 30402305** (https://pmc.ncbi.nlm.nih.gov/articles/PMC6196796/)
6. Berbari EF et al. 2015 IDSA Native Vertebral Osteomyelitis Guidelines. *Clin Infect Dis* 2015;61:e26–46. **PMID 26229122**
7. Bernard L et al. 6 vs 12 weeks antibiotic treatment for pyogenic VO. *Lancet* 2015;385:875–82. **PMID 25468170**
8. Epidemiological trends of pyogenic spondylodiscitis in Germany. *Sci Rep* 2023. **PMID 37980371**
9. Pneumococcal spondylodiscitis case reports (titles only): PMIDs 9078449 (penicillin-intermediate-resistant strain), 9643086, 17373866 (with pleural effusion), 9026596 (in HIV), 23960149 (invasive pneumococcal disease with cerebral vasculitis and spondylodiscitis)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 15 |
| Resolved | 15 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 13 |
| Quoted claims found in source | 11 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 15 |
| On topic | 9 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:24481748` *(abstract only)*: "a much more pronounced second peak with 31 cases between 50 to 79 years of age"
  - closest text in source: "We present two cases from our institution, discuss the pathophysiology, and present a literature review of an additional 50 cases of spinal pneumococcal infections"
- `PMID:24209735` *(abstract only)*: "The serotypes of *S. pneumoniae* were not evaluated"
  - closest text in source: "All patients except one had a positive blood culture for Streptococcus pneumoniae, and there were no distant infected sites in most patients (n = 10; 71%)"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 2 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `GARD`.

1 of 2 terms resolved to a current term; the rest could not be looked up either way.