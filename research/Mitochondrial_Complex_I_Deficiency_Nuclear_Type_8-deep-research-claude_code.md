---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T22:29:25.431060'
end_time: '2026-12-23T22:38:32.574243'
duration_seconds: 547.14
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Mitochondrial Complex I Deficiency, Nuclear Type 8
  mondo_id: MONDO:0032613
  category: Mendelian
  causal_genes: NDUFS3
  omim_id: OMIM:618230
  synonyms: MC1DN8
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
  web_search_requests: 8
  num_turns: 26
  total_cost_usd: 1.8813196899999998
  session_id: 3f1efa4f-ebb0-4623-b9e5-01a975ac9364
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  - Read
  tool_calls: 71
  retrieval_calls: 67
  assistant_text_blocks: 11
citation_count: 24
reference_validation:
  total_references: 14
  verified: 14
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 2
  quotes_valid: 2
  relevance_assessed: 14
  on_topic: 11
  validator_version: 0.8.0
term_validation:
  total_terms: 23
  verified: 19
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  not_configured: 3
  not_configured_terms:
  - OMIM:618230
  - DOID:0112081
  - NC_000011.10:47
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Mitochondrial Complex I Deficiency, Nuclear Type 8
- **MONDO ID:** MONDO:0032613 (if available)
- **Causal gene(s):** NDUFS3
- **OMIM:** OMIM:618230
- **Synonyms:** MC1DN8
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Mitochondrial Complex I Deficiency, Nuclear Type 8** covering all of the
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

I'll research this disease now. Let me start by retrieving sources from the key databases.

I'll research this disease systematically. Let me start with several parallel searches.

Let me retrieve the primary sources and ontology records.

Let me fetch primary sources via Europe PMC and other accessible hosts.

Several hosts are blocked. Let me check the proxy README for the right fetch approach.

Let me use the web-fetch agent for the REST APIs, which return structured data.

NCBI eutils works well. Let me pull the key NDUFS3 abstracts directly.

Let me get full-text details for the key case papers and ontology IDs in parallel.

I have NDUFA3 vs NDUFS3 clarified (PMID 39661167 is NDUFA3, excluded). Let me get a few remaining items: HGNC ID, Johnstone 2020 NDUFS3 variant details, and Leigh epidemiology.

Let me get Leigh syndrome epidemiology and the HGNC ID with two quick searches.

I now have enough retrieved material to write the report. Compiling it now.

---

# Comprehensive Research Report: Mitochondrial Complex I Deficiency, Nuclear Type 8 (MC1DN8)

**Interpretation note:** This report covers the disease identified by **MONDO:0032613 / OMIM:618230**, caused by biallelic variants in **NDUFS3** (NADH:ubiquinone oxidoreductase core subunit S3; `HGNC:7710`). The serial-number name is not gene-specific — many "mitochondrial complex I deficiency, nuclear type N" disorders exist, each tied to a different nuclear gene — so throughout I have anchored to the NDUFS3 gene and the identifiers above. Where a retrieved source actually concerned a *different* subunit (e.g., NDUFA3, NDUFA5, NDUFS8), I have excluded it and say so.

**Retrieval limitations (stated upfront, per instructions):** OMIM (omim.org), the HPO browser and API (jax.org hosts), MGI, PMC article HTML pages, and Springer were all blocked by the fetch proxy (403 / connection-refused / reCAPTCHA) in this session. I therefore could **not** retrieve the OMIM clinical synopsis verbatim, the machine-readable HPO annotation list with frequencies, or MGI mouse-allele tables. I reconstructed clinical and molecular content from **NCBI E-utilities (PubMed abstracts, public domain), Europe PMC REST records, the EBI Ontology Lookup Service (OLS4), NCBI Gene, and web search of GeneReviews/MedlinePlus/Disease Ontology/Alliance of Genome Resources**. Because MC1DN8 is ultra-rare (a literature of roughly a dozen patients), several template subsections have little or no disease-specific data; I flag these rather than fill them from memory. Direct quotes from non–public-domain sources were length-limited by the retrieval tooling and are reproduced within those limits.

---

## 1. Disease Information

**Overview.** Mitochondrial complex I deficiency, nuclear type 8 (MC1DN8) is an autosomal recessive mitochondrial respiratory-chain disorder caused by loss-of-function variants in the nuclear gene **NDUFS3**, which encodes a core subunit of complex I (NADH:ubiquinone oxidoreductase). Deficiency of complex I impairs the first step of oxidative phosphorylation. Clinically, NDUFS3 defects most often present as **Leigh syndrome** (subacute necrotizing encephalomyelopathy), with a described spectrum from severe early-onset to mild adult-surviving disease, frequently accompanied by optic atrophy ([Bénit 2004, PMID 14729820](https://pubmed.ncbi.nlm.nih.gov/14729820/); [Disease Ontology DOID:0112081](https://disease-ontology.org/term/DOID:0112081)).

**Key identifiers (all retrieved this session):**
- **MONDO:** `MONDO:0032613` — exact label "mitochondrial complex I deficiency, nuclear type 8" (confirmed via [EBI OLS4](https://www.ebi.ac.uk/ols4/))
- **OMIM (phenotype):** 618230 ([informatics.jax.org/disease/OMIM:618230](https://www.informatics.jax.org/disease/OMIM:618230))
- **Disease Ontology:** DOID:0112081 ([disease-ontology.org](https://disease-ontology.org/term/DOID:0112081))
- **UMLS CUI:** C4748766 ([drugmap.idrblab.net](https://drugmap.idrblab.net/data/disease/details/DIS4P9LH))
- **Causal gene:** NDUFS3, `HGNC:7710`, NCBI Gene 4722, Ensembl ENSG00000213619, OMIM gene 603846, UniProt O75489 ([bioregistry.io/HGNC:7710](https://bioregistry.io/HGNC:7710); [Alliance of Genome Resources HGNC:7710](https://alliancegenome.org/gene/HGNC:7710); NCBI Gene esummary, id 4722)
- **ICD-10 / ICD-11 / MeSH:** No MC1DN8-specific code was retrievable. It falls under broad categories (ICD-10 roughly E88.4 "mitochondrial metabolism disorders"; MeSH "Mitochondrial Diseases" / "Leigh Disease"). **Not confirmed in-session** — treat as not retrieved.

**Synonyms / alternative names:** MC1DN8; mitochondrial complex I deficiency due to NDUFS3 deficiency; (historical/related) "mutant NDUFS3 Leigh syndrome," late-onset Leigh syndrome with optic atrophy ([metagene.de MC1DN8](https://www.metagene.de/diseases/MITOCHONDRIALCOMPLEXIDEFICIENCYNUCLEARTYPE8(MC1DN8).html); [Bénit 2004, PMID 14729820](https://pubmed.ncbi.nlm.nih.gov/14729820/)).

**Information source type:** The knowledge base here is derived from **aggregated disease-level resources** (OMIM/MONDO/DO) plus **individual-patient case reports and small case series** (the primary literature cited below). There is no registry-scale EHR dataset for this ultra-rare subtype.

---

## 2. Etiology

**Primary cause (genetic).** MC1DN8 is caused by **biallelic (homozygous or compound heterozygous) pathogenic variants in NDUFS3**. Inheritance is autosomal recessive; Genomics England PanelApp classifies the gene's mode of inheritance as "biallelic, autosomal or pseudoautosomal," and the Disease Ontology/metagene entries state homozygous or compound heterozygous NDUFS3 mutation on 11p11.2 ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/534/gene/NDUFS3/); [DOID:0112081](https://disease-ontology.org/term/DOID:0112081)). NDUFS3 was validated as a disease gene by exome sequencing with functional rescue: Haack et al. identified **homozygous NDUFS3 mutations in two of ten unrelated complex I–deficient patients** and confirmed pathogenicity by functional complementation ([Haack 2012, PMID 22499348](https://pubmed.ncbi.nlm.nih.gov/22499348/)).

**Risk factors.**
- *Genetic:* The causal variants themselves (see §4). The only established modifier is **the specific allele combination**, which appears to track with severity (missense double-mutants → classic Leigh; splice-region variants → milder, see §3/§4) ([Johnstone 2020, PMID 33097395](https://pubmed.ncbi.nlm.nih.gov/33097395/); [Lou 2018, PMID 30140060](https://pubmed.ncbi.nlm.nih.gov/30140060/)). No susceptibility loci or GWAS associations exist for this monogenic disorder.
- *Environmental:* **No environmental risk factors are established.** As with other mitochondrial encephalopathies, intercurrent illness/catabolic stress (fever, fasting, infection, surgery/anesthesia) is generally recognized to precipitate metabolic decompensation in Leigh-spectrum disease, but I retrieved no NDUFS3-specific evidence for this.

**Protective factors.** No genetic or environmental protective factors specific to NDUFS3 disease were retrieved. (A general observation in the mouse model is that the complex I defect did not worsen and lactate did not rise under metformin — relevant to treatment, §12, not to prevention — [Peralta 2020, PMID 33148885](https://pubmed.ncbi.nlm.nih.gov/33148885/).)

**Gene–environment interactions.** None documented for MC1DN8. **Not available.**

---

## 3. Phenotypes

The phenotype spans a severity continuum. Because the HPO machine-readable annotation set for OMIM:618230 could not be retrieved (jax.org blocked), per-phenotype frequencies below are **qualitative, drawn from the case literature**, not from HPO frequency fields. HPO term IDs/labels were independently verified via EBI OLS4.

**Core / common manifestations (Leigh-spectrum neurologic disease):**

| Phenotype | Type | HPO term (OLS-verified) | Onset / course | Evidence |
|---|---|---|---|---|
| Leigh syndrome / subacute necrotizing encephalopathy | clinical syndrome | — | infancy–adulthood; typically progressive, episodic decompensations | [PMID 14729820](https://pubmed.ncbi.nlm.nih.gov/14729820/), [30140060](https://pubmed.ncbi.nlm.nih.gov/30140060/) |
| Global developmental delay / regression | sign | `HP:0001263` (Global developmental delay); `HP:0002376` (Developmental regression) | childhood; progressive | [PMID 30140060](https://pubmed.ncbi.nlm.nih.gov/30140060/) |
| Optic atrophy | sign | `HP:0000648` (Optic atrophy) | variable; a hallmark of NDUFS3 Leigh in the index report | [PMID 14729820](https://pubmed.ncbi.nlm.nih.gov/14729820/) |
| Dystonia | sign | `HP:0001332` (Dystonia) | childhood | PanelApp phenotype listing ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/534/gene/NDUFS3/)) |
| Ataxia | sign | `HP:0001251` (Ataxia) | childhood | case tables, [PMC7749052 context](https://pubmed.ncbi.nlm.nih.gov/33097395/) |
| Elevated lactate (serum/CSF) | lab abnormality | `HP:0002151` (Increased circulating lactate concentration) | at/after onset; may be episodic | metagene MC1DN8; Leigh biochemistry |
| Dysphagia | sign | `HP:0002015` (Dysphagia) | with brainstem involvement | metagene MC1DN8 listing |
| Hypotonia + delayed motor/language milestones | sign | — | early-onset (milder end) | NDUFA3 contrast family excluded; NDUFS3 case tables [PMID 30140060](https://pubmed.ncbi.nlm.nih.gov/30140060/) |

**Atypical / expanding phenotype:** A 2026 case report (`PMID 42232357`, Basan et al., *Mol Syndromol*) described a girl homozygous for an NDUFS3 variant of uncertain significance (c.721G>A, p.Ala241Thr) with a **neurosensory-predominant presentation — retinal and hearing phenotypes — and an unremarkable brain MRI, without neuroregression**, which the authors frame cautiously rather than as a new monogenic entity ([PMID 42232357](https://pubmed.ncbi.nlm.nih.gov/42232357/)). Relevant HPO terms: `HP:0000407` (Sensorineural hearing impairment). Nystagmus `HP:0000639` is a common Leigh feature but was not specifically tied to an NDUFS3 case in retrieved text.

**Severity / progression summary:**
- **Severe, early-onset:** rapid regression in infancy/childhood with extensive basal ganglia/brainstem lesions ([Lou 2018, PMID 30140060](https://pubmed.ncbi.nlm.nih.gov/30140060/)).
- **Classic late-onset Leigh with optic atrophy** ([Bénit 2004, PMID 14729820](https://pubmed.ncbi.nlm.nih.gov/14729820/)).
- **Mild, adult-surviving:** the NDUFS3 proband of Johnstone et al. "was mildly affected and lived into adulthood," with only "slightly reduced complex I activity" ([PMID 33097395](https://pubmed.ncbi.nlm.nih.gov/33097395/)).

**Quality-of-life impact:** No EQ-5D/SF-36/PROMIS data exist for this ultra-rare disorder. **Not available.** Qualitatively, severe cases carry profound neurodisability (feeding/swallowing dependence, visual loss, motor impairment).

---

## 4. Genetic / Molecular Information

**Causal gene.** NDUFS3 — "NADH:ubiquinone oxidoreductase core subunit S3" (official name per NCBI Gene esummary, id 4722); previous name "NADH dehydrogenase (ubiquinone) Fe-S protein 3 (30kD)" ([bioregistry.io/HGNC:7710](https://bioregistry.io/HGNC:7710)). Location **11p11.2**; GRCh38 NC_000011.10:47,579,074–47,584,562; transcript **NM_004551.3**, 7 exons; protein **NP_004542.1, 264 aa (~30.2 kDa)** ([NCBI Gene 4722]; [UniProt O75489](https://www.uniprot.org/uniprotkb/O75489)). NCBI Gene summary (verbatim): *"Mutations in this gene are associated with Leigh syndrome resulting from mitochondrial complex I deficiency."*

**Reported pathogenic variants (all missense or splice-region; germline, biallelic):**

| Variant (cDNA / protein) | Zygosity / context | Associated phenotype | Classification basis | Source |
|---|---|---|---|---|
| p.T145I + p.R199W | compound het (T145I maternal, R199W paternal) | late-onset Leigh + optic atrophy; prenatal dx performed | original disease-defining report + functional | [Bénit 2004, PMID 14729820](https://pubmed.ncbi.nlm.nih.gov/14729820/) |
| c.418C>T (p.R140W) + c.595C>T (p.R199W) | compound het | **severe, early-onset** Leigh (Chinese patient); ↓NDUFS3 protein, ↓CI assembly in patient lymphoblasts | novel + recurrent; functional | [Lou 2018, PMID 30140060](https://pubmed.ncbi.nlm.nih.gov/30140060/) (erratum PMID 30266949) |
| NM_004551.2:c.419G>A (p.Arg140Gln) + c.381+6T>C | compound het | **mild** Leigh, survived to adulthood; "aberrant mRNA splicing"; slightly ↓CI activity | splicing-functional | [Johnstone 2020, PMID 33097395](https://pubmed.ncbi.nlm.nih.gov/33097395/) |
| Homozygous NDUFS3 (2 unrelated patients) | homozygous | complex I deficiency; exome diagnosis, functional rescue | ACMG-style functional validation | [Haack 2012, PMID 22499348](https://pubmed.ncbi.nlm.nih.gov/22499348/) |
| c.721G>A (p.Ala241Thr) | homozygous, **VUS** | atypical retinal + hearing phenotype, normal MRI | authors label VUS | [Basan 2026, PMID 42232357](https://pubmed.ncbi.nlm.nih.gov/42232357/) |

Note two independent substitutions at **codon 140** (R140W and R140Q) and the **recurrent p.R199W** allele appearing in two unrelated families — a possible mutational hotspot/shared pathogenic allele (observation from retrieved case list; not formally established).

**Variant type/class:** predominantly **missense**, plus an intronic **splice-region (c.381+6T>C)** variant. No nonsense/frameshift/large structural NDUFS3 variants were retrieved; complete NDUFS3 nulls may be poorly tolerated.

**Allele frequency:** gnomAD-specific frequencies were not retrieved in-session. These are rare/private pathogenic alleles. **Not confirmed.**

**Somatic vs germline:** All disease variants are **germline**. (Separately, NDUFS3 appears in cancer-metabolism and Parkinson-model literature — e.g., tumor contexts and MPTP models — but these are not MC1DN8.)

**Functional consequence:** **Loss of function** — reduced NDUFS3 protein level and impaired complex I assembly/stability ([Lou 2018, PMID 30140060](https://pubmed.ncbi.nlm.nih.gov/30140060/)). A biophysical study of recombinant human NDUFS3 carrying the T145I+R199W changes showed the mutant is **less stable and more aggregation-prone than wild type**, with "altered polarity around tryptophan residues" ([Jaokar 2013, PMID 24028823](https://pubmed.ncbi.nlm.nih.gov/24028823/)).

**Modifier genes / epigenetics / chromosomal abnormalities:** None established for MC1DN8. **Not available.** (Of note mechanistically, not as a disease modifier: increased acetylation of NDUFS3 reduces complex I activity in a Parkinson's model — [Sun 2025, PMID 40597361](https://pubmed.ncbi.nlm.nih.gov/40597361/) — showing NDUFS3 is subject to post-translational regulation, but this is not shown to modify MC1DN8.)

---

## 5. Environmental Information

**Environmental factors / lifestyle factors / infectious agents:** MC1DN8 is a monogenic mitochondrial disorder with **no established environmental, lifestyle, or infectious etiology**. As a general clinical principle for Leigh-spectrum disease, catabolic stressors (infection, fasting, fever) can precipitate decompensation, but I retrieved no NDUFS3-specific data. **Not applicable / not available.**

---

## 6. Mechanism / Pathophysiology

**Ordered causal chain (initiating lesion → clinical manifestation):**

1. **Biallelic loss-of-function variants in NDUFS3** (missense destabilizing substitutions or a splice-region variant) → reduced amount and/or stability of the NDUFS3 core subunit protein. *Demonstrated:* reduced NDUFS3 and increased aggregation ([PMID 30140060](https://pubmed.ncbi.nlm.nih.gov/30140060/); [PMID 24028823](https://pubmed.ncbi.nlm.nih.gov/24028823/)).
2. **Deficient NDUFS3 → impaired assembly of mitochondrial complex I.** NDUFS3 is an early-incorporating core subunit; tagged-NDUFS3 tracing shows it nucleates a stepwise, modular assembly and defines the entry point of mitochondrially encoded subunits ([Vogel 2007, PMID 17209039](https://pubmed.ncbi.nlm.nih.gov/17209039/)). *Leads to* reduced levels of fully assembled, functional complex I ([PMID 30140060](https://pubmed.ncbi.nlm.nih.gov/30140060/)).
3. **Reduced functional complex I → impaired NADH:ubiquinone oxidoreductase activity** (the first ETC step; biochemically measurable complex I deficiency in muscle/fibroblasts/lymphoblasts) — `GO:0006120`-type NADH→ubiquinone electron transfer impaired. *Results in* diminished electron entry into the respiratory chain.
4. **Impaired electron transfer → reduced proton pumping and ATP synthesis** (oxidative phosphorylation, `GO:0006119`), plus a backed-up NADH/NAD⁺ ratio → **lactate accumulation** (`CHEBI` lactic acid; HPO `HP:0002151` increased circulating lactate). *Inferred from* general ETC biochemistry + observed hyperlactatemia.
5. **Cellular energy failure, with branch points:** (a) ATP deficit in high-demand post-mitotic neurons; (b) likely increased reactive oxygen species / oxidative stress from a dysfunctional complex (plausible, not specifically demonstrated in NDUFS3 patients). *Leads to* neuronal dysfunction and death — the mouse model shows ~60% loss of a neuronal marker (TUJ1) in hippocampus as complex I activity fell to ~25% ([Peralta 2020, PMID 33148885](https://pubmed.ncbi.nlm.nih.gov/33148885/)).
6. **Selective neuronal injury → bilateral symmetric necrotizing lesions of basal ganglia and brainstem (Leigh syndrome), optic nerve atrophy, and systemic lactic acidosis** → the clinical phenotype of developmental regression, dystonia, ataxia, visual loss, dysphagia ([PMID 14729820](https://pubmed.ncbi.nlm.nih.gov/14729820/); [PMID 30140060](https://pubmed.ncbi.nlm.nih.gov/30140060/)).

**Where it branches / genotype modulation:** The magnitude of residual complex I activity (set by the particular allele pair) tunes severity — splice-region/hypomorphic alleles → higher residual activity → milder, adult-surviving disease ([PMID 33097395](https://pubmed.ncbi.nlm.nih.gov/33097395/)); destabilizing missense pairs → severe early-onset disease ([PMID 30140060](https://pubmed.ncbi.nlm.nih.gov/30140060/)).

**Checklist coverage:**
- *Molecular pathways:* oxidative phosphorylation / electron transport chain; complex I assembly (`GO:0032981` mitochondrial respiratory chain complex I assembly; `GO:0006119` oxidative phosphorylation, both OLS-verified).
- *Protein dysfunction:* destabilization, misfolding, aggregation, loss of function ([PMID 24028823](https://pubmed.ncbi.nlm.nih.gov/24028823/)).
- *Metabolic changes:* impaired ATP generation, lactic acidosis, altered NADH/NAD⁺.
- *Cellular processes:* neuronal death/gliosis (model: increased GFAP astrogliosis, [PMID 33148885](https://pubmed.ncbi.nlm.nih.gov/33148885/)).
- *Subcellular localization:* mitochondrial matrix / inner membrane (peripheral/matrix arm of complex I); UniProt/GO place NDUFS3 in the mitochondrial matrix and inner membrane ([UniProt O75489](https://www.uniprot.org/uniprotkb/O75489)).
- *Immune involvement:* none established.
- *Molecular profiling (omics):* RNA/splicing analysis demonstrated aberrant splicing for the c.381+6T>C allele ([PMID 33097395](https://pubmed.ncbi.nlm.nih.gov/33097395/)); no proteomic/metabolomic/single-cell/spatial datasets specific to MC1DN8 were retrieved.
- *Functional genomics:* NDUFS3 ablation studies in mammalian cells indicate residual assembly of a small amount of functional complex I is possible in some cell types (per [Affinage summary](https://affinage.wi.mit.edu/gene/NDUFS3) of a 2021 finding — secondary source; original not retrieved).

**Suggested ontology terms:** biological process `GO:0032981` (mitochondrial respiratory chain complex I assembly), `GO:0006119` (oxidative phosphorylation); cell type `CL:0000540` (neuron); subcellular — mitochondrial matrix / inner membrane (GO CC not individually re-verified in-session, so not asserting an ID).

---

## 7. Anatomical Structures Affected

- **Organ level — primary:** Brain, with characteristic **bilateral basal ganglia and brainstem** lesions (Leigh syndrome) ([PMID 30140060](https://pubmed.ncbi.nlm.nih.gov/30140060/)). **Optic nerve** (optic atrophy) ([PMID 14729820](https://pubmed.ncbi.nlm.nih.gov/14729820/)). **Retina and auditory system** in the atypical case ([PMID 42232357](https://pubmed.ncbi.nlm.nih.gov/42232357/)).
- **Body systems:** central nervous system (primary); special senses (visual, auditory); systemic metabolic (lactic acidosis).
- **Tissue/cell level:** neurons (and reactive astrocytes/gliosis in the model). Suggested `CL:0000540` (neuron, OLS-verified).
- **Subcellular level:** mitochondrion — inner membrane / matrix (complex I).
- **Localization (UBERON, OLS-verified):** `UBERON:0002298` (brainstem); basal ganglia — the collection term `UBERON:0010011` ("collection of basal ganglia") or the structure term `UBERON:0002420` ("basal ganglion"). Lesions are **bilateral and symmetric** (typical of Leigh syndrome) — HPO/imaging descriptor.

---

## 8. Temporal Development

- **Onset:** Highly variable — **congenital/infantile to adult**. Severe cases present in infancy/early childhood ([PMID 30140060](https://pubmed.ncbi.nlm.nih.gov/30140060/)); "late-onset Leigh" was emphasized in the original report ([PMID 14729820](https://pubmed.ncbi.nlm.nih.gov/14729820/)); a mild case survived into adulthood ([PMID 33097395](https://pubmed.ncbi.nlm.nih.gov/33097395/)). A retrieved case table for NDUFS3 showed onset roughly 7 months–9 years (web-search summary of a case table; underlying rows not individually re-verified).
- **Onset pattern:** typically **subacute/insidious** neurologic decline, often with **episodic decompensations** superimposed.
- **Progression:** generally **progressive** in classic Leigh; **rate variable** and genotype-linked; milder hypomorphic genotypes can be comparatively stable/slowly progressive.
- **Duration:** chronic, lifelong.
- **Remission / critical periods:** no spontaneous remission documented; no validated intervention window established for MC1DN8 specifically. **Not available.**

---

## 9. Inheritance and Population

- **Inheritance:** **Autosomal recessive** (biallelic NDUFS3) ([DOID:0112081](https://disease-ontology.org/term/DOID:0112081); [PanelApp](https://panelapp.genomicsengland.co.uk/panels/534/gene/NDUFS3/)). Compound heterozygosity and homozygosity both reported.
- **Penetrance / expressivity:** Presumed high penetrance for biallelic LOF, but **markedly variable expressivity** (severe infantile ↔ mild adult), partly explained by residual complex I activity per genotype ([PMID 33097395](https://pubmed.ncbi.nlm.nih.gov/33097395/), [PMID 30140060](https://pubmed.ncbi.nlm.nih.gov/30140060/)). Formal penetrance figures: **not available**.
- **Anticipation:** not applicable (not a repeat-expansion disorder).
- **Germline mosaicism / founder effects / consanguinity:** No MC1DN8-specific data. Homozygous cases ([PMID 22499348](https://pubmed.ncbi.nlm.nih.gov/22499348/); [PMID 42232357](https://pubmed.ncbi.nlm.nih.gov/42232357/)) are consistent with consanguinity/shared ancestry but this was not explicitly confirmed in retrieved abstracts. Carrier frequency: **not retrieved**.
- **Epidemiology — MC1DN8 specifically:** **No prevalence/incidence figure exists** for this subtype; the literature comprises a small number of families (roughly a dozen patients across the cited reports). Context figures:
  - **Mitochondrial complex I deficiency** is the most common respiratory-chain defect in childhood mitochondrial disease, ~**30%** of cases ([MedlinePlus: mitochondrial complex I deficiency](https://medlineplus.gov/genetics/condition/mitochondrial-complex-i-deficiency)); and complex I deficiency is the most common biochemical cause of Leigh syndrome, with isolated complex I deficiency ~**35%** in a meta-analysis (web-search of Leigh reviews).
  - **Leigh syndrome** overall: at least **~1 in 40,000 newborns** ([MedlinePlus: Leigh syndrome](https://medlineplus.gov/genetics/condition/leigh-syndrome)); a Northern European preschool incidence of ~1 in 32,000 and a Faroe Islands founder cluster (carrier ~1 in 33) are reported for *other* genes — not NDUFS3.
- **Sex ratio / geographic distribution / variant geography:** No MC1DN8-specific distribution established; individual cases reported from Europe and China ([PMID 14729820](https://pubmed.ncbi.nlm.nih.gov/14729820/), [PMID 30140060](https://pubmed.ncbi.nlm.nih.gov/30140060/)). Autosomal recessive → expected ~1:1 sex ratio. **Formal data not available.**

---

## 10. Diagnostics

- **Biochemistry / labs:** Elevated **blood and/or CSF lactate** (HPO `HP:0002151`); **reduced complex I (NADH:ubiquinone oxidoreductase) enzyme activity** in muscle, cultured fibroblasts, or lymphoblastoid cells is the biochemical hallmark ([PMID 14729820](https://pubmed.ncbi.nlm.nih.gov/14729820/), [PMID 30140060](https://pubmed.ncbi.nlm.nih.gov/30140060/)). Note the mild phenotype may show only slight CI reduction or even near-normal activity ([PMID 33097395](https://pubmed.ncbi.nlm.nih.gov/33097395/)).
- **Imaging:** Brain **MRI** showing bilateral symmetric T2/FLAIR-hyperintense lesions of **basal ganglia and brainstem** (Leigh pattern); MR spectroscopy may show a lactate peak ([PMID 30140060](https://pubmed.ncbi.nlm.nih.gov/30140060/)). Note MRI can be unremarkable in atypical/mild cases ([PMID 42232357](https://pubmed.ncbi.nlm.nih.gov/42232357/)).
- **Ophthalmology / audiology / electrophysiology:** optic disc pallor and visual-evoked potentials suggesting optic nerve atrophy ([PMID 14729820](https://pubmed.ncbi.nlm.nih.gov/14729820/)); hearing assessment where sensorineural involvement is suspected ([PMID 42232357](https://pubmed.ncbi.nlm.nih.gov/42232357/)).
- **Protein/assembly assays:** reduced NDUFS3 and complex I assembly by Western/blue-native PAGE in patient cells ([PMID 30140060](https://pubmed.ncbi.nlm.nih.gov/30140060/)).
- **Genetic testing:** The practical diagnostic route is **broad sequencing** — **whole-exome (WES)** and **MitoExome/mitochondrial-targeted panels** were how NDUFS3 cases were diagnosed ([Haack 2012 exome, PMID 22499348](https://pubmed.ncbi.nlm.nih.gov/22499348/); [Lou 2018 MitoExome, PMID 30140060](https://pubmed.ncbi.nlm.nih.gov/30140060/)); **WGS** and **RNA/splicing analysis** are useful for splice-region alleles like c.381+6T>C ([PMID 33097395](https://pubmed.ncbi.nlm.nih.gov/33097395/)). NDUFS3 is included in Genomics England "Mitochondrial disorder with complex I deficiency" and "possible mitochondrial disorder – nuclear genes" panels ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/534/gene/NDUFS3/)). Single-gene NDUFS3 testing is appropriate for cascade/known-variant confirmation. **mtDNA testing** is relevant for differential diagnosis (to exclude mtDNA-encoded complex I/Leigh causes), not for NDUFS3 itself.
- **Clinical criteria / differential diagnosis:** Diagnosis uses Leigh-syndrome clinical–radiologic–biochemical criteria plus molecular confirmation. Differential includes the many other nuclear and mtDNA causes of complex I deficiency and Leigh syndrome (e.g., NDUFS1/2/4/7/8, NDUFV1, assembly factors NDUFAF-x, MT-ND genes, SURF1, PDH deficiency) ([GeneReviews: Nuclear Gene-Encoded Leigh Syndrome Spectrum Overview, Rahman et al., PMID 26425749](https://pubmed.ncbi.nlm.nih.gov/26425749/); [UCL Leigh review PDF](https://discovery.ucl.ac.uk/id/eprint/1487423/1/Lake_Leigh%20syndrome%20One%20disorder%20more%20than%2075%20monogenic%20causes.pdf)).
- **Prenatal diagnosis:** demonstrated — biochemical complex I assay plus NDUFS3 genotyping of cultured amniocytes in a subsequent pregnancy ([PMID 14729820](https://pubmed.ncbi.nlm.nih.gov/14729820/)).
- **Omics-based diagnostics:** RNA-seq/splicing is the main adjunct demonstrated ([PMID 33097395](https://pubmed.ncbi.nlm.nih.gov/33097395/)); no validated proteomic/metabolomic/liquid-biopsy diagnostic exists for MC1DN8.

---

## 11. Outcome / Prognosis

- **Severity-dependent spectrum.** Severe early-onset NDUFS3 Leigh carries a poor prognosis typical of Leigh syndrome (progressive neurologic deterioration; early mortality common in Leigh generally), whereas **mild NDUFS3 disease is compatible with survival into adulthood** ([PMID 33097395](https://pubmed.ncbi.nlm.nih.gov/33097395/)).
- **Disease-specific survival/mortality rates:** No cohort-level survival statistics exist for MC1DN8 (too few patients). **Not available.** Leigh syndrome broadly is associated with high childhood morbidity and mortality, often from respiratory/brainstem failure during decompensations ([GeneReviews PMID 26425749](https://pubmed.ncbi.nlm.nih.gov/26425749/)).
- **Morbidity/disability:** developmental regression, dystonia, ataxia, visual loss, swallowing/feeding impairment (dysphagia), hearing loss in atypical cases.
- **Prognostic factors:** genotype/residual complex I activity (hypomorphic/splice alleles → milder course); age at onset; extent of brainstem involvement (inferred from the severity pattern across [PMID 14729820](https://pubmed.ncbi.nlm.nih.gov/14729820/), [30140060](https://pubmed.ncbi.nlm.nih.gov/30140060/), [33097395](https://pubmed.ncbi.nlm.nih.gov/33097395/)).
- **QoL measures / validated prognostic biomarkers:** **Not available.**

---

## 12. Treatment

**No disease-modifying or curative therapy is approved for MC1DN8.** Management is supportive and follows general mitochondrial-disease/Leigh-syndrome practice.

- **Supportive / symptomatic care:** management of dystonia, seizures, feeding/swallowing (nutritional support, gastrostomy where needed), treatment of metabolic decompensation and acidosis, avoidance of metabolic stressors, and multidisciplinary rehabilitation (physical/occupational/speech therapy) — standard for Leigh spectrum ([GeneReviews PMID 26425749](https://pubmed.ncbi.nlm.nih.gov/26425749/)). *Disease-specific evidence is lacking; this reflects Leigh-syndrome standard of care.*
- **"Mitochondrial cocktail" supplements** (e.g., riboflavin, thiamine, coenzyme Q10, L-carnitine) are commonly used empirically in complex I deficiency; I retrieved no NDUFS3-specific efficacy evidence. **Efficacy not established.**
- **Experimental / preclinical:**
  - **Metformin** delayed onset of neurological symptoms (but not neuronal loss) in a **neuron-specific (CaMKIIα-Cre) Ndufs3-knockout mouse**; notably it "did not show worsening a complex I defect nor increases in lactic acid," and serum lactate was not increased ([Peralta 2020, PMID 33148885](https://pubmed.ncbi.nlm.nih.gov/33148885/)). This is a mouse-model finding, not a human therapy.
  - **AAV-based gene therapy** is under active investigation for mitochondrial complex I diseases generally (review retrieved: [Corrà 2026, Mol Psychiatry](https://pubmed.ncbi.nlm.nih.gov/42056225/)); no NDUFS3-specific clinical program was retrieved.
- **ClinicalTrials.gov NCT identifiers for MC1DN8/NDUFS3:** none retrieved.
- **Pharmacogenomics / targeted / cell / RNA therapies / surgery:** no established MC1DN8-specific entries. **Not available / not applicable.**

*(Suggested NCIT terms: I did not retrieve/verify NCIT codes in-session and so am not asserting specific NCIT identifiers — e.g., metformin, coenzyme Q10, supportive care — to avoid guessing IDs.)*

---

## 13. Prevention

- **Primary prevention:** Not applicable to a monogenic disorder beyond **reproductive genetic counseling**. For at-risk couples: carrier testing, **prenatal diagnosis** (demonstrated for NDUFS3 via amniocyte genotyping/biochemistry, [PMID 14729820](https://pubmed.ncbi.nlm.nih.gov/14729820/)), and **preimplantation genetic testing** (standard options for autosomal recessive disease; not NDUFS3-specific in retrieved sources).
- **Secondary/tertiary prevention:** early identification and aggressive management of metabolic decompensations; avoidance of catabolic triggers; proactive management of complications (standard Leigh-spectrum care, [GeneReviews PMID 26425749](https://pubmed.ncbi.nlm.nih.gov/26425749/)).
- **Genetic counseling:** autosomal recessive — 25% recurrence risk for carrier couples; cascade carrier testing of relatives.
- **Immunization / public-health / environmental interventions:** not applicable. **Not available.**

---

## 14. Other Species / Natural Disease

- **Model-species gene (ortholog):** *Mus musculus* **Ndufs3** (used in the knockout model, [PMID 33148885](https://pubmed.ncbi.nlm.nih.gov/33148885/)); taxon `NCBITaxon:10090` (Mus musculus, OLS-verified). NDUFS3 is highly conserved across eukaryotes as a core complex I subunit.
- **Naturally occurring NDUFS3 disease in other species (OMIA / veterinary):** **None retrieved** — OMIA could not be queried in-session and no naturally occurring animal NDUFS3 disorder surfaced. **Not available.**
- **Comparative biology / zoonosis:** complex I and its core subunits are deeply evolutionarily conserved (bacterial NDH-1 to mammalian complex I), so mechanisms are broadly transferable; no zoonotic relevance (non-infectious genetic disease).

---

## 15. Model Organisms

- **Mouse (primary model):** A **conditional, neuron-specific Ndufs3 knockout** (CaMKIIα-Cre, forebrain excitatory neurons) was generated by Peralta et al. ([PMID 33148885](https://pubmed.ncbi.nlm.nih.gov/33148885/)).
  - *Phenotype recapitulation:* progressive neurodegeneration — cortical complex I activity fell from ~67% (2 mo) to ~25% (4 mo) of control; mice developed loss of grooming, kyphosis, ataxia, loss of motor coordination, catatonic/lethargic episodes; ~60% reduction of neuronal marker TUJ1 in hippocampus with astrogliosis (↑GFAP); death at **4.5–5.5 months** (verbatim-level details relayed from Europe PMC full text). This models the **neuronal energy-failure/neurodegeneration** aspect of NDUFS3 disease.
  - *Limitations:* notably, these mice **did not show elevated serum lactate** ("Lactate concentration in sera from 4-month-old Ndufs3 nKO mice were not increased"), unlike the human lactic acidosis; and a tissue-restricted knockout does not reproduce the systemic/multiorgan and developmental features of human Leigh syndrome.
  - *Application:* used to test **metformin**, which delayed symptom onset ([PMID 33148885](https://pubmed.ncbi.nlm.nih.gov/33148885/)).
- **Cell models:** Inducible **NDUFS3-GFP HEK293** system used to map complex I assembly intermediates ([Vogel 2007, PMID 17209039](https://pubmed.ncbi.nlm.nih.gov/17209039/)); **patient lymphoblastoid cells** showing reduced NDUFS3/complex I assembly ([Lou 2018, PMID 30140060](https://pubmed.ncbi.nlm.nih.gov/30140060/)); **recombinant NDUFS3 protein** for biophysical mutant-stability studies ([Jaokar 2013, PMID 24028823](https://pubmed.ncbi.nlm.nih.gov/24028823/)); and **fibroblast functional-rescue/complementation** for variant validation ([Haack 2012, PMID 22499348](https://pubmed.ncbi.nlm.nih.gov/22499348/)).
- **Zebrafish / Drosophila / C. elegans / organoid / iPSC NDUFS3 models:** none retrieved in-session. **Not available.**
- **Databases (for follow-up):** MGI (Ndufs3) could not be reached this session; Alliance of Genome Resources lists the human gene at [HGNC:7710](https://alliancegenome.org/gene/HGNC:7710).

---

## Evidence Source–Type Summary

- **Human clinical (case reports/series):** PMID 14729820 (Bénit 2004), 30140060 (Lou 2018; erratum 30266949), 33097395 (Johnstone 2020), 22499348 (Haack 2012), 42232357 (Basan 2026).
- **In vitro / biochemical:** PMID 17209039 (assembly intermediates), 24028823 (protein stability/aggregation).
- **Model organism (mouse):** PMID 33148885 (metformin, neuronal Ndufs3 KO).
- **Aggregated disease-level / reference:** OMIM 618230, MONDO:0032613, DOID:0112081, GeneReviews PMID 26425749, MedlinePlus (Leigh syndrome; mitochondrial complex I deficiency), NCBI Gene 4722, HGNC:7710.

## Ontology Terms Used (CURIE — label; all verified via EBI OLS4 or source databases this session)
- `MONDO:0032613` — mitochondrial complex I deficiency, nuclear type 8
- `HGNC:7710` — NDUFS3 (gene)
- `HP:0001263` — Global developmental delay; `HP:0002376` — Developmental regression; `HP:0000648` — Optic atrophy; `HP:0001332` — Dystonia; `HP:0001251` — Ataxia; `HP:0000639` — Nystagmus; `HP:0002015` — Dysphagia; `HP:0000407` — Sensorineural hearing impairment; `HP:0002151` — Increased circulating lactate concentration
- `GO:0032981` — mitochondrial respiratory chain complex I assembly; `GO:0006119` — oxidative phosphorylation
- `CL:0000540` — neuron
- `UBERON:0002298` — brainstem; `UBERON:0002420` — basal ganglion / `UBERON:0010011` — collection of basal ganglia
- `NCBITaxon:10090` — Mus musculus
- CHEBI (lactic acid): an OLS lookup returned `CHEBI:749277` ("lactic acid"); because this ID looked atypical and I could not cross-confirm it against ChEBI directly in-session, I flag it as **not fully verified** — the canonical charged/neutral ChEBI lactate/lactic-acid identifiers should be confirmed before annotation.

## Key gaps (could not retrieve this session)
- OMIM 618230 clinical synopsis verbatim; HPO annotation list with official frequencies; MedGen record text; MGI mouse-allele table; gnomAD allele frequencies; full-text of Johnstone 2020 (abstract only); ICD-10/ICD-11/MeSH precise codes for the subtype; NCIT treatment identifiers. These hosts (omim.org, jax.org, PMC HTML, Springer) were proxy-blocked.

**Sources (primary URLs used):**
- https://pubmed.ncbi.nlm.nih.gov/14729820/ · https://pubmed.ncbi.nlm.nih.gov/30140060/ · https://pubmed.ncbi.nlm.nih.gov/33097395/ · https://pubmed.ncbi.nlm.nih.gov/33148885/ · https://pubmed.ncbi.nlm.nih.gov/22499348/ · https://pubmed.ncbi.nlm.nih.gov/24028823/ · https://pubmed.ncbi.nlm.nih.gov/17209039/ · https://pubmed.ncbi.nlm.nih.gov/42232357/ · https://pubmed.ncbi.nlm.nih.gov/26425749/
- https://www.informatics.jax.org/disease/OMIM:618230 · https://disease-ontology.org/term/DOID:0112081 · https://bioregistry.io/HGNC:7710 · https://alliancegenome.org/gene/HGNC:7710 · https://panelapp.genomicsengland.co.uk/panels/534/gene/NDUFS3/ · https://medlineplus.gov/genetics/condition/mitochondrial-complex-i-deficiency · https://medlineplus.gov/genetics/condition/leigh-syndrome · https://drugmap.idrblab.net/data/disease/details/DIS4P9LH · https://www.uniprot.org/uniprotkb/O75489

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 14 |
| Resolved | 14 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 14 |
| On topic | 11 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 23 |
| Resolved | 19 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:618230` (6 mentions)
- `DOID:0112081` (11 mentions)
- `NC_000011.10:47` (1 mention)

19 of 23 terms resolved to a current term; the rest could not be looked up either way.