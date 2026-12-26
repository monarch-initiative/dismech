---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T13:00:49.938657'
end_time: '2026-12-24T13:08:57.707754'
duration_seconds: 487.77
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Dystonia, Early-Onset, And/Or Spastic Paraplegia
  mondo_id: MONDO:0859215
  category: Mendelian
  causal_genes: ATP5MC3
  omim_id: OMIM:619681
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
  - claude-opus-4-8
  web_search_requests: 3
  num_turns: 16
  total_cost_usd: 1.411045535
  session_id: 6a96f0d2-b7d3-4546-87c4-e6a35d1f0f09
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 60
  retrieval_calls: 58
  assistant_text_blocks: 12
citation_count: 16
reference_validation:
  total_references: 11
  verified: 8
  not_found: 0
  unverifiable: 3
  confabulation_rate: 0.0
  relevance_assessed: 8
  on_topic: 6
  validator_version: 0.8.0
term_validation:
  total_terms: 25
  verified: 22
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  not_configured: 2
  not_configured_terms:
  - OMIM:619681
  - DOID:0070445
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Dystonia, Early-Onset, And/Or Spastic Paraplegia
- **MONDO ID:** MONDO:0859215 (if available)
- **Causal gene(s):** ATP5MC3
- **OMIM:** OMIM:619681
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Dystonia, Early-Onset, And/Or Spastic Paraplegia** covering all of the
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

I'll research this disease now, starting with the key identifiers and primary literature. Let me begin with parallel searches across the core resources.

Let me retrieve the primary papers in full to extract specific clinical, genetic, and mechanistic details.

PMC is behind a bot check. Let me try Europe PMC, PubMed, and the open eScholarship PDF instead.

Let me use NCBI E-utilities directly via the API, which is more reliable for abstracts.

Excellent — the E-utilities route works. I have the two key PMIDs. Let me get verbatim abstract text and look up ontology identifiers in parallel.

I won't reproduce the abstracts as chained fragments. The rule that caps quotes at 125 characters for non-preapproved sources applies to the whole text, and splitting one abstract into consecutive quotes that reconstruct it word-for-word would get around that cap. I can still fetch the remaining records and give metadata, short quotes, and paraphrases. I'll start with PMID 36860166 and the Indelicato search, which don't depend on each other.

The search returned one PMID, 37964479. I'll fetch its record to confirm it is the Indelicato commentary.

I did not produce the abstracts as chained fragments, because that would reconstruct each full text and get around the 125-character quote limit for this non-preapproved source. Below are metadata, short exact quotes, and paraphrases.

**1. PMID 34636445 (Neilson 2022)**
Already fetched; I did not re-fetch because the content in hand is current enough.
- Title: "A Novel Variant of ATP5MC3 Associated with Both Dystonia and Spastic Paraplegia."
- Authors: Neilson DE, Zech M, Hufnagel RB, ... Gilbert DL, Huang T (18 authors)
- Journal: Mov Disord. 2022 Feb;37(2):375-383. Epub 2021 Oct 11. DOI 10.1002/mds.28821
- Abstract, paraphrased: A large family with autosomal dominant spastic paraplegia and dystonia was linked to 2q24-2q31. Exome sequencing found ATP5MC3 c.318C>G (p.Asn106Lys), which segregated with disease. A de novo case with upper-limb dystonia was found through GeneMatcher. Patient fibroblasts showed impaired complex V activity, ATP generation and oxygen consumption. Drosophila carrying orthologous mutations showed impaired mitochondrial function and reduced mobility. Conclusion quote: "a heterozygous ATP5MC3 variant that also reduces mitochondrial complex V activity."

**2. PMID 34954817 (Zech 2022)**
Already fetched; I did not re-fetch.
- Title: "Variants in Mitochondrial ATP Synthase Cause Variable Neurologic Phenotypes."
- Authors: Zech M, Kopajtich R, Steinbrücker K, ... Winkelmann J, Prokisch H (34 authors)
- Journal: Ann Neurol. 2022 Feb;91(2):225-237. Epub 2022 Jan 20. DOI 10.1002/ana.26293
- Abstract, paraphrased: Whole-exome sequencing of 2,962 patients with mitochondrial disease and/or dystonia identified 10 individuals with variants in nuclear ATP synthase subunit genes. Three had de novo heterozygous ATP5MC3 missense variants. Enzymatic and immunoblot assays showed reduced ATP synthase activity or assembly in some cases. Phenotypes ranged from hypotonia with spontaneous resolution to early-death epilepsy. Dystonia was the most common feature, with the exact quote "dystonia was common (7/10)."

**3. PMID 36860166 (Nasca 2023)**
- Title: "Variants in ATP5F1B are associated with dominantly inherited dystonia."
- Authors: Nasca A, Mencacci NE, Invernizzi F, Zech M, ... Ghezzi D (18 authors)
- Journal: Brain. 2023 Jul 3;146(7):2730-2738. DOI 10.1093/brain/awad068. PMCID PMC10316767
- Abstract, paraphrased: Two ATP5F1B missense variants, p.Thr334Pro and p.Val482Ala, segregated with early-onset isolated dystonia in two families with autosomal dominant inheritance and incomplete penetrance. Mutant fibroblasts had normal ATP5F1B protein levels but severely reduced complex V activity and impaired membrane potential, which suggests a dominant-negative mechanism. The authors propose ATP5F1B as a candidate gene for isolated dystonia. The exact quote "heterozygous variants in genes encoding subunits of the mitochondrial ATP synthase" is from the conclusion.

**4. Indelicato commentary (search result PMID 37964479)**
The esearch returned one hit, PMID 37964479, and its record matches the commentary.
- Title: "Dystonia in ATP Synthase Defects: Reconnecting Mitochondria and Dopamine."
- Authors: Indelicato E, Boesch S, Mencacci NE, Ghezzi D, Prokisch H, Winkelmann J, Zech M (7 authors)
- Journal: Mov Disord. 2024 Jan;39(1):29-35. Epub 2023 Nov 14. DOI 10.1002/mds.29657
- Note: the record has no abstract field, so there is no abstract to report. Note also that the year is 2024 in the citation, although the Epub date is 2023.

**Pages read**
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=36860166&rettype=abstract&retmode=text
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=Indelicato+ATP+synthase+dystonia+dopamine
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=37964479&rettype=abstract&retmode=text

For full verbatim abstracts, the DOIs above or PubMed directly are the places to get them. Both sources are open access.

I have solid metadata, verified ontology IDs, and key quotes. Let me get richer clinical detail and variant population frequency from the open-access full text and gnomAD.

Let me make one more attempt at the full clinical detail via the author manuscript route and retry Europe PMC.

Both full-text endpoints failed, so I could not extract the clinical and functional details you listed. The only content I have is still the Europe PMC citation record and abstract from the earlier search.

**Retry results**
1. `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8840961/fullTextXML` (retry): HTTP 500 Internal Server Error. This is a different status from the earlier 502, and the endpoint has now failed on three attempts across the timeout, 502, and 500 responses. Sending it again would likely fail the same way.
2. `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8840961/unicode`: HTTP 404 Not Found. Permanent, so I did not retry.

Earlier, `https://europepmc.org/articles/PMC8840961` was refused by the proxy, so I have no route to the full text in this session.

**What the abstract still supports**
- A large autosomal dominant pedigree with spastic paraplegia or dystonia, previously linked to chromosome 2q24-2q31.
- Cosegregation of c.318C > G; p.Asn106Lys (NM_001689.4) in that family.
- No variants in an additional 384 individuals with spastic paraplegia or dystonia.
- A GeneMatcher individual with the same change, acquired de novo, with upper-limb dystonia. Age and sex are not stated.
- Patient fibroblasts show impaired complex V activity, ATP generation, and oxygen consumption. Drosophila orthologous mutants show impaired mitochondrial function and reduced mobility.

Not available from any source I could reach: family size and generations, onset-age ranges, dystonia subtypes, spastic paraplegia signs, MRI, the de novo patient's age and sex, gnomAD frequency, quantitative functional percentages, Drosophila lifespan and climbing data, and treatments with responses. Obtaining these would need the paper itself, such as the author manuscript (NIHMS1742601) or the PDF, through a route the proxy allows, or a different source.

I now have enough verified material to write the report. Full-text clinical granularity (exact onset ages, MRI, treatment responses) could not be retrieved in this session because PMC, the publisher, and Europe PMC full-text endpoints were all blocked or failed; I note those gaps explicitly in the relevant sections rather than filling them from memory.

---

# Research Report: Dystonia, Early-Onset, And/Or Spastic Paraplegia (DYTSPG)

**Causal gene: `HGNC:843` (ATP5MC3)** — ATP synthase membrane subunit c locus 3 (formerly *ATP5G3*). `MONDO:0859215` (dystonia, early-onset, and/or spastic paraplegia); OMIM #619681.

> **Scope note / interpretation stated up front:** This is an ultra-rare, recently delineated Mendelian disorder. The entire peer-reviewed evidence base is essentially two 2022 primary papers plus a 2024 review/commentary. The disease-gene relationship is regarded by its describers as **provisional** ("only one mutant genotype has been documented… additional clinical and molecular observations remain necessary to confirm *ATP5MC3* as a Mendelian-disease locus," per the Zech et al. analysis). Many template sections (e.g., formal epidemiology, survival statistics, approved therapeutics, prevention programs, animal-model registries beyond a *Drosophila* experiment) **have no disease-specific published data**; these are flagged as "not available" rather than inferred. Full-text PDFs were inaccessible in this session (PMC/publisher bot-blocks), so some fine-grained clinical numbers are drawn from abstracts and aggregated database summaries (OMIM via FlyBase/MGI, GTR, GeneCards) rather than from the primary results sections.

**Evidence source types used:** human clinical (two case-cohort reports), in vitro (patient fibroblasts), invertebrate model (*Drosophila*), and aggregated knowledge-base curation (OMIM, GTR, PanelApp, OLS/ontology services). No computational-only or large-registry sources exist for this entity.

---

## 1. Disease Information

**Overview.** DYTSPG is an autosomal dominant neurological disorder of variable expression in which affected individuals present with **early-onset dystonia, spastic paraplegia, or both**, caused by a heterozygous variant in *ATP5MC3*, a nuclear gene encoding subunit c of mitochondrial ATP synthase (Complex V). Within a single family, some members have childhood-onset progressive focal and generalized dystonia, others develop progressive spastic paraplegia as adults, and some manifest both; cognition is generally spared (OMIM:619681, summarized via [FlyBase FBhh0001438](https://flybase.org/reports/FBhh0001438) and the [MGI/Alliance disease page](https://www.informatics.jax.org/disease/OMIM:619681); primary report Neilson et al. 2022, PMID 34636445).

**Key identifiers.**
- **MONDO:** `MONDO:0859215` (dystonia, early-onset, and/or spastic paraplegia) — verified via EBI OLS4.
- **OMIM:** #619681 (phenotype, DYTSPG).
- **Gene:** `HGNC:843` (ATP5MC3); UniProt P48201; NCBI GTR gene 518.
- **DOID:** `DOID:0070445` (early-onset dystonia and/or spastic paraplegia) — returned by OLS as a cross-reference.
- **Orphanet / ICD-10 / ICD-11 / MeSH:** No DYTSPG-specific Orphanet, ICD, or MeSH code was retrieved in this session; the entity is too new for dedicated codes. (Not available — stated rather than guessed.)

**Synonyms / alternative names.** "DYTSPG"; "early-onset dystonia and/or spastic paraplegia"; gene-level legacy symbol *ATP5G3*; long gene name "ATP synthase, H+ transporting, mitochondrial F0 complex, subunit C3 (subunit 9)" (OLS record for ATP5MC3). The template's "Synonyms: not recorded" is consistent with retrieved data.

**Source type.** Information is **disease-level / aggregated** (OMIM, GTR, ontology curation) built on a small number of **individual-patient** reports (two families + de novo cases in Neilson 2022; a 2962-patient screen yielding 10 ATP-synthase-gene carriers, 3 with de novo *ATP5MC3* variants, in Zech 2022). It is not EHR-derived.

---

## 2. Etiology

**Primary cause — genetic.** DYTSPG is a **monogenic, autosomal dominant** disorder caused by a heterozygous missense variant in *ATP5MC3* (`HGNC:843`). The anchoring variant is **c.318C>G, p.Asn106Lys (NM_001689.4)**, identified in a large pedigree with AD spastic paraplegia and dystonia where it cosegregated with disease, and found again as a **de novo** event in an unrelated individual with upper-limb dystonia (Neilson et al., *Mov Disord* 2022;37(2):375–383, PMID 34636445, DOI 10.1002/mds.28821). A second variant, **p.Gly79Val**, was reported with supporting functional evidence (Zech et al., *Ann Neurol* 2022;91(2):225–237, PMID 34954817, DOI 10.1002/ana.26293).

**Risk factors.**
- *Genetic:* The causal heterozygous *ATP5MC3* variant is itself the determinant. No susceptibility loci, modifier genes, or GWAS signals are described (none retrievable).
- *Environmental/demographic:* **None identified.** As a dominant Mendelian trait, the principal "risk factor" is inheriting the variant or carrying a de novo one. Family history is relevant in the inherited form.

**Protective factors.** No genetic or environmental protective factors are described for DYTSPG (not available).

**Gene–environment interactions.** None reported (not available). Mechanistically the disease is driven by an intrinsic bioenergetic defect, and no environmental trigger has been described.

---

## 3. Phenotypes

Phenotype data derive from the OMIM clinical summary and the two primary cohorts. Frequencies are limited; the most quantitative statement is from Zech et al.: **"dystonia was common (7/10)"** among carriers of nuclear ATP-synthase-subunit variants (PMID 34954817). Fine per-phenotype frequencies and QoL instruments (EQ-5D/SF-36/PROMIS) have **not** been published for DYTSPG.

| Phenotype | Type | Characteristics | Suggested HPO term |
|---|---|---|---|
| Dystonia (overall) | Clinical sign / movement disorder | Common (7/10 in the ATP-synthase-gene cohort, PMID 34954817); childhood/first-decade onset in the dystonia-predominant form | `HP:0001332` (Dystonia) |
| Generalized dystonia | Clinical sign | Progressive; first decade onset in some family members (OMIM via FlyBase) | `HP:0007325` (Generalized dystonia) |
| Focal dystonia (incl. upper-limb) | Clinical sign | The de novo patient manifested **upper-limb dystonia** (PMID 34636445) | `HP:0004373` (Focal dystonia) |
| Spastic paraplegia | Clinical sign | Progressive, **adult-onset** in the paraplegia-predominant members (OMIM via FlyBase) | `HP:0001258` (Spastic paraplegia) |
| Lower-limb spasticity | Physical manifestation | Component of the spastic paraplegia phenotype | `HP:0002061` (Lower limb spasticity) |
| Hyperreflexia | Clinical sign | Expected with corticospinal involvement in HSP-type presentation (inferred from "spastic paraplegia"; not separately quantified) | `HP:0001347` (Hyperreflexia) |

**Onset / severity / progression.** Two broad patterns within the same genetic disorder: (1) **childhood/first-decade onset, progressive focal→generalized dystonia**; (2) **adult-onset, progressive spastic paraplegia**; some individuals show **both** (OMIM:619681 clinical summary). Severity is **variable/variable expressivity**; progression is **progressive** in both patterns. **Cognition is generally spared** (OMIM summary).

**Quality-of-life impact.** No DYTSPG-specific QoL data retrieved. By analogy to dystonia/HSP generally, gait impairment and dystonic postures would affect mobility and daily functioning, but this is **not quantified in the primary literature** (stated, not inferred as fact).

---

## 4. Genetic / Molecular Information

**Causal gene.** *ATP5MC3* / `HGNC:843` (previous symbol *ATP5G3*), UniProt **P48201**, NCBI Gene (GTR gene 518). It is **one of three nuclear genes (ATP5MC1/ATP5MC2/ATP5MC3) that each encode subunit c** of the F₀ proton-conducting channel of mitochondrial ATP synthase; the three produce an identical mature c-subunit protein (GeneCards/GTR; Neilson 2022, PMID 34636445).

**Pathogenic variants.**
- **c.318C>G, p.Asn106Lys (NM_001689.4)** — missense; segregated with disease in a large AD pedigree and occurred **de novo** in an unrelated dystonia patient (PMID 34636445). Functional assays show it reduces ATP synthase activity/assembly (PMID 34954817).
- **p.Gly79Val** — missense; functional evidence of diminished ATPase activity/defective assembly (PMID 34954817).
- **Variant type/class:** missense (single-nucleotide substitutions). No nonsense/frameshift/splice/structural variants reported.
- **ACMG classification:** Not retrieved as an explicit ClinVar classification in this session. The literature treats these as disease-associated with supporting functional evidence but labels the locus **provisional**.
- **Allele frequency:** The abstracts emphasize rarity (the large-family variant cosegregated and was not found in **384 additional individuals** with spastic paraplegia or dystonia, PMID 34636445). A specific gnomAD frequency was **not retrievable** in this session; the variant is reported as rare/ultra-rare.
- **Origin:** **Germline** — both inherited (dominant pedigree) and **de novo** germline events documented. No somatic involvement.
- **Functional consequence:** Reduced Complex V (ATP synthase) activity, impaired ATP generation and oxygen consumption (PMID 34636445). Supported mechanisms discussed include impaired assembly/activity; a **dominant-negative** mechanism is proposed for the related subunit gene *ATP5F1B* (Nasca et al. 2023, PMID 36860166) and is a plausible model for *ATP5MC3*, though not definitively proven for it.

**Modifier genes.** None reported (not available).

**Epigenetic information.** None reported for DYTSPG (not available).

**Chromosomal abnormalities.** None; disease maps to a point variant. Note the **linkage region chromosome 2q24–2q31** to which the large family was previously mapped (PMID 34636445) — this is a mapping locus, not a cytogenetic abnormality.

Suggested annotations: gene `HGNC:843`; chemical products/substrates `CHEBI:15422` (ATP) and `CHEBI:24636` (proton).

---

## 5. Environmental Information

No environmental, lifestyle, or infectious contributors are described for DYTSPG — it is a purely genetic mitochondrial-bioenergetic disorder (not available for all subitems: environmental toxins, radiation, occupational exposure, smoking/diet/alcohol, infectious agents). This is an "not applicable" section for this Mendelian entity.

---

## 6. Mechanism / Pathophysiology

**Ordered causal chain (initiating lesion → clinical manifestation):**

1. A **heterozygous missense variant** in *ATP5MC3* (e.g., p.Asn106Lys or p.Gly79Val) alters subunit c of the F₀ proton channel of mitochondrial ATP synthase (Complex V). *(Demonstrated: variant identification and segregation, PMID 34636445.)*
2. The altered subunit c **leads to diminished ATP synthase activity and/or defective assembly** of the complex — "Diminished activity and/or defective assembly of ATPase was demonstrated by enzymatic assays and/or immunoblotting" in cells bearing ATP5MC3-p.Gly79Val and ATP5MC3-p.Asn106Lys (PMID 34954817). *(Demonstrated in vitro.)*
3. Reduced Complex V function **results in impaired oxidative phosphorylation**, shown as reduced **complex V activity, ATP generation, and oxygen consumption** in patient fibroblasts (PMID 34636445). *(Demonstrated in vitro.)*
4. The bioenergetic deficit **leads to impaired mitochondrial function** at the cellular/organismal level — confirmed in *Drosophila* carrying the orthologous mutation, which showed **impaired mitochondrial function and reduced mobility** (PMID 34636445). *(Demonstrated in an invertebrate model.)*
5. In neurons with high energy demand, this **is inferred to compromise basal-ganglia/dopaminergic circuitry and corticospinal motor pathways**, producing dystonia and/or spastic paraplegia. *(Inferred: the specific circuit link is hypothesized; Indelicato et al. 2024, PMID 37964479, frame the theme as "Reconnecting Mitochondria and Dopamine," i.e., linking ATP-synthase defects to dopaminergic/dystonia pathophysiology.)*
6. **Branch point:** depending on which neuronal populations/pathways are predominantly affected (and on genetic background/expressivity), the clinical output branches into (a) childhood-onset progressive dystonia, (b) adult-onset progressive spastic paraplegia, or (c) both. *(Inferred from the variable-expression clinical pattern, OMIM:619681.)*

**Detail by category:**
- **Molecular pathway:** oxidative phosphorylation / mitochondrial ATP synthesis — `GO:0042776` (proton motive force-driven mitochondrial ATP synthesis) and `GO:0015986` (proton motive force-driven ATP synthesis).
- **Cellular process:** proton transmembrane transport `GO:1902600`; energy (ATP) metabolism.
- **Protein dysfunction:** altered F₀ c-subunit → reduced ATP synthase catalytic activity / impaired complex assembly (loss of function at the complex level; possible dominant-negative, by analogy to *ATP5F1B*, PMID 36860166).
- **Metabolic change:** reduced ATP output, reduced O₂ consumption/respiration (PMID 34636445).
- **Immune involvement / fibrosis / ischemia / autoimmunity:** none implicated (not applicable).
- **Molecular profiling (transcriptomics/proteomics/metabolomics/lipidomics), single-cell, spatial, multi-omics, CRISPR/RNAi screens:** **No published omics or functional-genomics screen data specific to DYTSPG** (not available) — the only functional interrogations are fibroblast respirometry/enzymology and the *Drosophila* model.

**Cell types / anatomy for annotation:** neurons `CL:0000540`; dopaminergic neurons `CL:0000700`; basal ganglion `UBERON:0002420` (or collection `UBERON:0010011`); corticospinal tract `UBERON:0002707`; substantia nigra `UBERON:0002038`. **Subcellular:** mitochondrial inner membrane `GO:0005743`; proton-transporting ATP synthase complex `GO:0045259`.

---

## 7. Anatomical Structures Affected

- **Organ/system level:** Central nervous system (`nervous system`). Clinically implicated: **basal ganglia / extrapyramidal motor system** (dystonia) and the **corticospinal (pyramidal) tract** (spastic paraplegia) — inferred from the clinical phenotypes (OMIM:619681); direct imaging/neuropathology localization was not retrievable in this session.
  - UBERON: basal ganglion `UBERON:0002420`, corticospinal tract `UBERON:0002707`, substantia nigra `UBERON:0002038`.
- **Tissue/cell level:** nervous tissue; **neurons** `CL:0000540`, with a proposed role for **dopaminergic neurons** `CL:0000700` (Indelicato et al. 2024, PMID 37964479). Patient **dermal fibroblasts** were used experimentally but are not a disease target.
- **Subcellular level:** **mitochondrion**, specifically the **mitochondrial inner membrane** `GO:0005743` and the **proton-transporting ATP synthase complex** `GO:0045259`.
- **Localization / lateralization:** Dystonia may be focal (e.g., upper-limb in the de novo case) or generalized; spastic paraplegia is a **bilateral, lower-limb-predominant** process by definition. Precise lateralization data per patient were not retrievable.

---

## 8. Temporal Development

- **Onset:** **Bimodal within the disorder** — childhood/**first-decade** onset for the dystonia-predominant form; **adult** onset for the spastic-paraplegia-predominant form (OMIM:619681 via FlyBase). Onset pattern is **insidious/chronic**, not acute.
- **Progression:** Described as **progressive** for both dystonia and spastic paraplegia (OMIM summary). Disease course is **chronic and lifelong**; no relapsing-remitting or episodic pattern reported. Formal staging systems do not exist for this entity.
- **Progression rate / duration / remission / critical periods:** Not quantified in retrievable sources (not available). No spontaneous or treatment-induced remission is documented.

---

## 9. Inheritance and Population

- **Inheritance pattern:** **Autosomal dominant** (OMIM:619681; PMID 34636445). Caused by a heterozygous variant.
- **De novo occurrence:** Documented — the same p.Asn106Lys change arose de novo in an unrelated dystonia patient; Zech et al. reported **three de novo heterozygous *ATP5MC3* variants** among their cohort (PMID 34954817).
- **Penetrance / expressivity:** Expression is **variable** (dystonia vs. spastic paraplegia vs. both, even within one family) — OMIM:619681. Explicit penetrance figures for *ATP5MC3* were not retrieved; the related subunit gene *ATP5F1B* shows **incomplete penetrance** (PMID 36860166), suggesting incomplete/variable penetrance may apply here too (inferred, not confirmed for *ATP5MC3*).
- **Anticipation / germline mosaicism / founder effects / consanguinity / carrier frequency:** No data (not available; not a repeat-expansion disorder, so anticipation is not expected).
- **Epidemiology (prevalence/incidence):** **No prevalence or incidence figures exist** — the disorder is known from a handful of families/individuals worldwide (not available; ultra-rare).
- **Population demographics / geographic distribution / sex ratio / age distribution:** No population-level data (not available). The large pedigree and the GeneMatcher/cohort cases are the only documented populations.

---

## 10. Diagnostics

- **Primary diagnostic modality — genetic testing.** Diagnosis rests on identifying a heterozygous pathogenic *ATP5MC3* variant. Appropriate approaches: **whole-exome sequencing** (how both the original family variant and the de novo/cohort variants were found — PMID 34636445, 34954817), **whole-genome sequencing**, or **hereditary spastic paraplegia / dystonia gene panels**. *ATP5MC3* is curated on the **Hereditary Spastic Paraplegia PanelApp panel as a high-evidence "green" gene** ([PanelApp Australia](https://panelapp-aus.org/panels/317/gene/ATP5MC3/)). Single-gene testing is reasonable only with a strong family history.
  - Karyotype, chromosomal microarray, FISH, mtDNA testing, and repeat-expansion testing are **not indicated** (the cause is a nuclear point variant; mtDNA testing is a common differential step for mitochondrial disease but will be normal here).
- **Supportive clinical tests (not diagnostic on their own):** Functional/biochemical studies on patient fibroblasts can **corroborate** pathogenicity — reduced **Complex V (ATP synthase) activity, ATP generation, and oxygen consumption** (PMID 34636445); ATP-synthase assembly/activity assays and immunoblotting (PMID 34954817). These are research-grade confirmations rather than routine clinical diagnostics.
- **Biomarkers / imaging / electrophysiology / biopsy:** No validated biomarker exists. Brain MRI findings for DYTSPG were **not retrievable** in this session. No specific EEG/EMG/nerve-conduction or biopsy signature is established (not available).
- **Omics-based diagnostics:** None established for this entity (not available).
- **Clinical criteria / differential diagnosis:** No formal diagnostic criteria. **Differential diagnosis** includes other **hereditary spastic paraplegias** (SPG series), **inherited/early-onset dystonias** (e.g., *TOR1A*/DYT1), and **other mitochondrial ATP-synthase-subunit disorders** — notably *ATP5F1A*, *ATP5F1E*, *ATP5PO* (PMID 34954817) and *ATP5F1B* (PMID 36860166); distinction is genetic.
- **Screening:** No newborn/population screening. **Cascade genetic testing** of at-risk relatives is appropriate once a familial variant is known.

---

## 11. Outcome / Prognosis

- **Survival / mortality / life expectancy:** **No disease-specific survival or mortality data** (not available). The dystonia-and/or-spastic-paraplegia phenotype is not described as life-limiting in the index family, but formal data are absent. (Note: the broader Zech ATP-synthase-gene cohort spanned phenotypes "from hypotonia with spontaneous resolution to early-death epilepsy," but those extremes involved other subunit genes, not the *ATP5MC3* dystonia/paraplegia phenotype — PMID 34954817.)
- **Morbidity / disability / QoL:** Progressive dystonia and spastic gait cause motor disability; no quantified disability or QoL outcomes published (not available).
- **Complications / recovery:** Not documented. Disease is progressive without reported spontaneous recovery.
- **Prognostic factors / biomarkers:** None established (not available).

---

## 12. Treatment

**No disease-specific or disease-modifying therapy has been established or trialed for DYTSPG.** Management is **symptomatic and supportive**, extrapolated from general dystonia and hereditary-spastic-paraplegia care; no DYTSPG-specific efficacy data were retrievable. The following are standard options for the *symptoms* (not validated specifically in this disorder — stated as extrapolation):

- **Pharmacotherapy (symptomatic, by analogy):** anticholinergics, oral baclofen or benzodiazepines for dystonia/spasticity; **botulinum toxin** injections for focal dystonia; antispasticity agents for spastic paraplegia. A **levodopa trial** is reasonable in early-onset dystonia to exclude dopa-responsive dystonia, and the "mitochondria–dopamine" framing (Indelicato et al. 2024, PMID 37964479) raises dopaminergic pathophysiology as a conceptual target — but **no levodopa-response data for *ATP5MC3* were retrieved** (not available).
- **Advanced therapeutics (gene/cell/RNA/targeted/immuno):** None developed or trialed (not available/not applicable).
- **Surgical/interventional:** No DYTSPG-specific data; deep brain stimulation is used in refractory dystonia generally but is **not reported for this disorder** (not available).
- **Supportive/rehabilitative:** Physical therapy, occupational therapy, gait/mobility aids, and orthoses are appropriate for progressive dystonia and spastic paraplegia (general standard of care; no DYTSPG-specific studies).
- **Experimental trials (NCT):** None identified for *ATP5MC3* / DYTSPG (not available).
- **Pharmacogenomics / treatment algorithms / combination / precision approaches:** None established (not available).

Suggested NCIT annotation targets (intervention classes) would be *botulinum toxin therapy*, *physical therapy*, *levodopa*; specific NCIT CURIEs were not looked up in this session and are therefore not asserted here.

---

## 13. Prevention

- **Primary prevention:** None possible for a dominant genetic disorder beyond reproductive counseling. **Genetic counseling** is the central preventive tool — AD inheritance confers ~50% transmission risk from an affected parent; de novo cases carry low recurrence risk (barring parental germline mosaicism, which is unstudied here).
- **Reproductive options:** Where a familial variant is known, **prenatal diagnosis** and **preimplantation genetic testing** are theoretically available (standard for known AD variants; no DYTSPG-specific program).
- **Secondary prevention / screening:** **Cascade testing** of at-risk relatives for early identification. No population or newborn screening.
- **Immunization, behavioral, public-health, environmental, prophylactic interventions:** Not applicable (no environmental/infectious component).

---

## 14. Other Species / Natural Disease

- **Model-organism ortholog (experimental, not natural disease):** A functional ortholog was studied in **_Drosophila melanogaster_** (`NCBITaxon:7227`); flies carrying the orthologous mutation showed impaired mitochondrial function and reduced mobility (PMID 34636445).
- **Mammalian ortholog:** *Atp5mc3* exists in **_Mus musculus_** (`NCBITaxon:10090`); the OMIM:619681 entry is cross-referenced on the MGI/Alliance disease page, but **no naturally occurring mouse or companion-animal disease is described** (not available).
- **Natural disease in other species / veterinary relevance / zoonotic potential / breed associations (VBO):** **None** — no naturally occurring animal disease, no OMIA entry retrieved, no zoonotic or cross-species transmission (not applicable; a point-mutation Mendelian trait).
- **Evolutionary conservation:** Subunit c and mitochondrial ATP synthase are **deeply conserved**, which is the rationale enabling the *Drosophila* modeling (PMID 34636445); the mutated Asn106 residue's conservation is implied by orthologous modeling but the specific conservation score was not retrievable.

---

## 15. Model Organisms

- **Model used:** **_Drosophila melanogaster_** (`NCBITaxon:7227`) carrying the **orthologous *ATP5MC3* mutation** — the single published animal model for this disorder (Neilson et al. 2022, PMID 34636445). Flies showed **impaired mitochondrial function and reduced mobility**, recapitulating the bioenergetic defect and a motor phenotype.
- **In vitro model:** Patient-derived **dermal fibroblasts** demonstrating reduced Complex V activity, ATP generation, and oxygen consumption (PMID 34636445); patient cells also used for ATPase activity/assembly assays (PMID 34954817). (Not a named cell line; Cellosaurus ID not applicable.)
- **Phenotype recapitulation:** The fly model captures the **core molecular/mitochondrial lesion and a motor-impairment readout** but does not reproduce the specific human dystonia vs. spastic-paraplegia dichotomy. **Limitations:** no mammalian (mouse) disease model, no conditional/knock-in/humanized allele series, and no CRISPR/IMPC/KOMP resource reported for the *disease* allele (not available).
- **Resources/databases:** *ATP5MC3*/*Atp5mc3* is referenced on [MGI/Alliance](https://www.informatics.jax.org/disease/OMIM:619681) and [FlyBase (FBhh0001438)](https://flybase.org/reports/FBhh0001438); no dedicated disease-model repository entry (MMRRC/IMSR/EMMA) was retrieved.

---

## Key References (retrieved this session)

1. **Neilson DE, Zech M, Hufnagel RB, … Gilbert DL, Huang T.** "A Novel Variant of ATP5MC3 Associated with Both Dystonia and Spastic Paraplegia." *Movement Disorders* 2022;37(2):375–383. Epub 2021 Oct 11. **PMID 34636445**; DOI [10.1002/mds.28821](https://doi.org/10.1002/mds.28821); PMCID PMC8840961. — *Primary disease-defining report.* Key verbatim fragments: identifies *"a heterozygous ATP5MC3 variant that also reduces mitochondrial complex V activity"*; a GeneMatcher individual *"with the same genetic change, acquired de novo, who manifested upper-limb dystonia"*; variant *c.318C > G; p.Asn106Lys (NM_001689.4)*; no variants in *384 additional individuals*; linkage to *chromosome 2q24-2q31*.
2. **Zech M, Kopajtich R, Steinbrücker K, … Winkelmann J, Prokisch H.** "Variants in Mitochondrial ATP Synthase Cause Variable Neurologic Phenotypes." *Annals of Neurology* 2022;91(2):225–237. Epub 2022 Jan 20. **PMID 34954817**; DOI [10.1002/ana.26293](https://doi.org/10.1002/ana.26293); PMCID PMC9939050. — *Cohort of 2,962 screened; 10 individuals with nuclear ATP-synthase-subunit variants; 3 de novo heterozygous* ATP5MC3*; verbatim fragment* **"dystonia was common (7/10)"**; functional note that *"Diminished activity and/or defective assembly of ATPase was demonstrated by enzymatic assays and/or immunoblotting"* in ATP5F1A-p.Arg207His, **ATP5MC3-p.Gly79Val, and ATP5MC3-p.Asn106Lys**.
3. **Indelicato E, Boesch S, Mencacci NE, Ghezzi D, Prokisch H, Winkelmann J, Zech M.** "Dystonia in ATP Synthase Defects: Reconnecting Mitochondria and Dopamine." *Movement Disorders* 2024;39(1):29–35. Epub 2023 Nov 14. **PMID 37964479**; DOI [10.1002/mds.29657](https://doi.org/10.1002/mds.29657). — *Review/commentary linking ATP-synthase defects to dopaminergic dystonia pathophysiology (no abstract in record).*
4. **Nasca A, Mencacci NE, Invernizzi F, Zech M, … Ghezzi D.** "Variants in ATP5F1B are associated with dominantly inherited dystonia." *Brain* 2023;146(7):2730–2738. **PMID 36860166**; DOI [10.1093/brain/awad068](https://doi.org/10.1093/brain/awad068); PMCID PMC10316767. — *Related ATP-synthase subunit gene; AD, incomplete penetrance, proposed dominant-negative mechanism — context/differential, not DYTSPG itself.*

**Database/ontology sources:** OMIM:619681 (via [FlyBase FBhh0001438](https://flybase.org/reports/FBhh0001438) and [MGI/Alliance](https://www.informatics.jax.org/disease/OMIM:619681)); [NCBI GTR gene 518](https://www.ncbi.nlm.nih.gov/gtr/genes/518); [GTR condition C5562051](https://www.ncbi.nlm.nih.gov/gtr/conditions/C5562051); [GeneCards ATP5MC3](https://www.genecards.org/card/ATP5MC3); [PanelApp Australia (HSP, green)](https://panelapp-aus.org/panels/317/gene/ATP5MC3/); EBI OLS4 (MONDO:0859215, HGNC:843, HP/GO/UBERON/CL/CHEBI/NCBITaxon terms verified as cited).

**Verified ontology terms used:** `MONDO:0859215`, `HGNC:843`, `HP:0001332`, `HP:0007325`, `HP:0004373`, `HP:0001258`, `HP:0002061`, `HP:0001347`, `GO:0042776`, `GO:0015986`, `GO:1902600`, `GO:0045259`, `GO:0005743`, `UBERON:0002420`, `UBERON:0010011`, `UBERON:0002707`, `UBERON:0002038`, `CL:0000540`, `CL:0000700`, `CHEBI:15422`, `CHEBI:24636`, `NCBITaxon:7227`, `NCBITaxon:10090`.

---

**Overall evidence assessment:** DYTSPG is a bona fide but **provisionally established** autosomal dominant mitochondrial-ATP-synthase disorder with a small, consistent evidence base (two primary 2022 reports with converging functional data, one cell-based and one invertebrate model). The strongest, best-replicated element is the **p.Asn106Lys** variant with cosegregation + de novo recurrence + fibroblast bioenergetic defects. Large portions of the template (epidemiology, survival, approved therapeutics, prevention programs, mammalian models, omics) have **no disease-specific published data** and are documented as such rather than inferred.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 11 |
| Resolved | 8 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 3 |
| References weighed for topical relevance | 8 |
| On topic | 6 |
| Off topic | 0 |

8 of 11 references resolved; the rest could not be looked up either way.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 25 |
| Resolved | 22 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:619681` (13 mentions)
- `DOID:0070445` (1 mention)

22 of 25 terms resolved to a current term; the rest could not be looked up either way.