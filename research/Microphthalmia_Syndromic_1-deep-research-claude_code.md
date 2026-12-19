---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-05T04:44:17.594131'
end_time: '2026-12-05T04:47:38.311675'
duration_seconds: 200.72
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Microphthalmia, Syndromic 1
  mondo_id: MONDO:0010671
  category: Mendelian
  causal_genes: NAA10
  omim_id: OMIM:309800
  synonyms: ANOP1, formerly; microphthalmia, syndromic 4, formerly; microphthalmia,
    syndromic type 1; Lenz dysplasia; Lenz microphthalmia syndrome; MAA, formerly;
    MCOPS1; MCOPS4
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
  web_search_requests: 18
  num_turns: 25
  total_cost_usd: 1.1806215000000002
  session_id: 92ce81fc-47e4-406c-9f98-edc7ec273663
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  - Write
  tool_calls: 24
  retrieval_calls: 19
  assistant_text_blocks: 2
citation_count: 29
reference_validation:
  total_references: 22
  verified: 12
  not_found: 0
  unverifiable: 10
  confabulation_rate: 0.0
  quotes_checked: 3
  quotes_valid: 2
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:38713657
  quotes_not_checkable: 3
  relevance_assessed: 12
  on_topic: 7
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 3
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 2
  confabulation_rate: 0.0
  unresolvable_prefixes:
  - OMIM
  service_unreachable: 1
  obsolescence_unchecked: 1
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Microphthalmia, Syndromic 1
- **MONDO ID:** MONDO:0010671 (if available)
- **Causal gene(s):** NAA10
- **OMIM:** OMIM:309800
- **Synonyms:** ANOP1, formerly; microphthalmia, syndromic 4, formerly; microphthalmia, syndromic type 1; Lenz dysplasia; Lenz microphthalmia syndrome; MAA, formerly; MCOPS1; MCOPS4
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Microphthalmia, Syndromic 1** covering all of the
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

I'm gathering sources on NAA10 and Lenz microphthalmia through web search, since shell access is restricted. Next I'll look at the mouse models, the other variants and OMIM.

# Microphthalmia, Syndromic 1 (MCOPS1; Lenz microphthalmia syndrome): research report

**Scope and limits.** This report covers MONDO:0010671 / OMIM #309800. The causal gene is **NAA10** (N-alpha-acetyltransferase 10, the catalytic subunit of the NatA complex; OMIM *300013) on Xq28.

- **What is excluded.** The BCOR form of Lenz syndrome (MCOPS2, OMIM 300166) is not covered except as a differential diagnosis. Ogden syndrome and the wider NAA10-related neurodevelopmental syndrome are caused by the same gene. They are cited only where they explain mechanism or show the range of NAA10 phenotypes.
- **How the research was done.** Direct PubMed/E-utilities and shell access were blocked in this run. All evidence came from web search result summaries and abstract snippets. I could not open OMIM, Orphanet, HPO or ClinVar records directly.
- **Ontology IDs.** I give HPO, GO, CL, UBERON and NCIT terms as **labels only**. I did not retrieve their identifiers in this session, so each one needs to be looked up before it goes into the knowledge base.
- **Missing PMIDs.** Wherever I could not confirm a PMID, the report says so.

---

## 1. Disease information

**Overview.**
- OMIM describes MCOPS1 as an X-linked disorder caused by NAA10 at Xq28. Its defining feature is "unilateral or bilateral microphthalmia or anophthalmia." Skeletal, genitourinary, digital, ear and tooth anomalies are common. Intellectual disability and seizures occur in about 60% of affected males (OMIM #309800 mirror: https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/omim/309800; GeneReviews NBK1521: https://ncbi.nlm.nih.gov/books/NBK1521).
- A form previously called MCOPS4 turned out to be the same entity as MCOPS1 (OMIM mirror, above).

**Identifiers**

| Resource | ID | Note |
|---|---|---|
| MONDO | MONDO:0010671 | Provided in the request |
| OMIM | #309800 (phenotype); *300013 (NAA10 gene) | OMIM mirror |
| Orphanet | ORPHA:568, "Lenz microphthalmia syndrome" | Taken from an NIH GARD record (https://rarediseases.info.nih.gov/assets/singles/87.json). This Orphanet entity maps to both OMIM 309800 and 300166 (BCOR), so it is broader than MCOPS1. |
| MedGen | C0796016 (Lenz microphthalmia) | Seen in search results; not verified against the record |
| ICD-10 / ICD-11 / MeSH | **Not retrieved** | Look these up directly |
| GeneReviews | NBK1521, "Lenz Microphthalmia Syndrome" (Ng et al., 2002, updated 2014) | Now retired and kept as a historical chapter |

**Synonyms.** Lenz dysplasia; Lenz microphthalmia syndrome (LMS); MCOPS1; microphthalmia, syndromic type 1; and the former names MAA, ANOP1 and MCOPS4.
- The MAA/ANOP1 names come from the period when both isolated anophthalmia and Lenz syndrome had been linked to Xq27–q28 (https://zenodo.org/records/1229099/files/article.pdf; https://disorders.eyes.arizona.edu/category/genes/xq27-xq28-locus).

**Type of evidence.** All of the knowledge comes from case reports and family studies, mostly single pedigrees, summarised in disease-level resources (OMIM, GeneReviews, Orphanet). No EHR-based cohorts exist.

---

## 2. Etiology

**Primary cause.** Germline hypomorphic variants in NAA10 that lower the amount of full-length NAA10 transcript or protein. The inheritance is X-linked, mainly affecting hemizygous males.
- **Splice-donor variant (Esmailpour et al., 2014; PMID 24431331).** In one family, NAA10 c.471+2T>A in intron 7 segregated with the disease. "Patient fibroblasts lacked expression of full length NAA10 protein and displayed cell proliferation defects" (J Med Genet 51:185–196; https://pmc.ncbi.nlm.nih.gov/articles/PMC4278941).
- **Polyadenylation-signal (PAS) variants (Johnston et al., 2019; PMID 30842225).** Three families carried c.*43A>G, c.*39A>G and c.*40A>G. The authors concluded: "Quantitative PCR and RNAseq showed reduced NAA10 mRNA levels and abnormal 3′ UTRs in affected individuals… these data suggest reduced RNA is the molecular mechanism," and that PAS variants are "the most common variant type in NAA10-associated syndromic microphthalmia" (https://pmc.ncbi.nlm.nih.gov/articles/PMC7032957).

**Genetic risk factors.**
- Being male and hemizygous for a hypomorphic NAA10 allele.
- Having a carrier mother, which gives each son a 50% risk (standard X-linked recessive transmission; Forrester et al., 2001, PMID 11426460).
- No susceptibility loci or GWAS signals have been reported, which is expected for a monogenic disorder.

**Environmental risk factors.** None are reported for MCOPS1. The proposed role of retinoic acid (vitamin A) signalling, described in Section 6, suggests vitamin A status could in theory modify the phenotype, but this has not been studied.

**Protective factors.**
- **Genetic.** None have been reported for MCOPS1. Related NAA10 evidence suggests two possible influences:
  - Skewed X-inactivation in carrier females. Ogden-syndrome carriers show skewing toward the wild-type allele (Rope et al., 2011, PMID 21700266; https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3439021/).
  - Paralog compensation. In mice, Naa12 compensates for Naa10 loss (Kweon et al., 2021, PMID 34355692). Whether the human paralog NAA11 does the same has not been shown.
- **Environmental.** None are reported.

**Gene–environment interaction.**
- No human data exist.
- In Naa10-knockout mice, the phenotypes are "modulat[ed] by genetic background and environmental effects" (Lyon et al., 2024, PLoS One, PMID 38713657).

---

## 3. Phenotypes

The frequency data are qualitative because only a handful of families have been reported. NORD counts at least 15 males with full expression (https://rarediseases.org/rare-diseases/lenz-microphthalmia-syndrome/). An Estonian resource citing Orphanet counts 12 males.

| Phenotype | Type | Onset | Severity / course | Frequency | Suggested HPO label | Source |
|---|---|---|---|---|---|---|
| Microphthalmia, unilateral or bilateral, often asymmetric | Physical malformation | Congenital | Ranges from mild with vision kept to severe; stable | Defining feature (~100%) | Microphthalmia | OMIM 309800; GeneReviews NBK1521 |
| Anophthalmia (clinical) | Malformation | Congenital | Severe; blindness; stable | Frequent | Anophthalmia | OMIM 309800 |
| High hyperopia (+7 to +11 D) in mild cases | Clinical sign | Found at the first eye exam | Mild to moderate | Some cases | High hypermetropia | GeneReviews NBK1521 (as summarised in search) |
| Blindness / visual impairment | Symptom | Congenital | Severe in clinical anophthalmia | Common | Blindness; Visual impairment | OMIM |
| Intellectual disability | Neurodevelopmental | Childhood | Variable | ~60% of males (shared with seizures) | Intellectual disability | OMIM / GeneReviews |
| Seizures | Neurological | Childhood | Variable | Part of the ~60% | Seizure | OMIM / GeneReviews |
| Skeletal anomalies | Malformation | Congenital | Variable | Common | Abnormality of the skeletal system | OMIM |
| Digital anomalies (e.g., syndactyly, clinodactyly, camptodactyly; specific terms not retrieved) | Malformation | Congenital | Mild to moderate | Common | Abnormality of the digits | OMIM |
| Genitourinary malformations | Malformation | Congenital | Variable | Common | Abnormality of the genitourinary system | OMIM |
| Ear anomalies | Malformation | Congenital | Mild | Common | Abnormality of the outer ear | OMIM |
| Dental anomalies | Malformation | Congenital or childhood | Mild | Common | Abnormality of the dentition | OMIM |
| Cell proliferation defect in fibroblasts | Laboratory (research) | — | — | Shown in one family | — | PMID 24431331 |

**Wider NAA10 context.** Across all NAA10-related syndromes, a systematic review found eye abnormalities in more than half of patients. These included astigmatism, hyperopia, cortical visual impairment, microphthalmia/anophthalmia and hypertelorism (Gupta et al., 2019, PMID 31093388).

**Quality of life.** No formal QoL studies (EQ-5D, SF-36) exist. The likely main burdens are:
- congenital blindness or low vision;
- intellectual disability and epilepsy, in about 60% of males;
- surgery for urogenital and skeletal anomalies.

For NAA10 more broadly, Lyon et al. (2023) used structured functional assessment and found that "the overall level of functioning for the probands with NAA10 variants is significantly lower than the probands with NAA15 variants" (https://pmc.ncbi.nlm.nih.gov/articles/PMC10325952; PMID not confirmed in this session).

---

## 4. Genetic and molecular information

**Causal gene.** NAA10 at Xq28; OMIM *300013. The HGNC ID was not retrieved; verify it.
- NAA10 encodes the catalytic subunit of NatA, "the major human N-terminal acetyltransferase" (Rope et al., 2011, PMID 21700266).

**Pathogenic variants linked to MCOPS1 / LMS**

| Variant (NM_003491-based; transcript not confirmed) | Class | Families | gnomAD | Functional effect | Ref |
|---|---|---|---|---|---|
| c.471+2T>A | Canonical splice donor, intron 7 | 1 (3 affected brothers) | Not reported | Aberrant transcripts; loss of full-length NAA10 protein | PMID 24431331 |
| c.*43A>G (chrX:153,195,397T>C, hg19) | 3′UTR PAS | 1 | Absent | Reduced mRNA; abnormal 3′UTR | PMID 30842225 |
| c.*39A>G (chrX:g.153,195,401T>C) | PAS | 1 | Absent | As above | PMID 30842225 |
| c.*40A>G (chrX:g.153,195,400T>C) | PAS | 1 | Absent | As above | PMID 30842225 |

**Other points.**
- **ACMG/ClinVar classifications** were not retrieved.
- **Yield of NAA10 screening.** Targeted NAA10 sequencing in 376 more individuals with microphthalmia found no further PAS variants (PMID 30842225). NAA10 therefore explains only a small share of syndromic microphthalmia.
- **PAS variants are unusual.** Johnston et al. noted that only 23 other PAS variants had been tied to Mendelian disease. NAA10 therefore accounts for more than 10% of known PAS variants (PMID 30842225).
- **Origin.** All variants are germline, inherited through carrier mothers. No somatic contribution has been reported.
- **Functional consequence.** Partial loss of function (hypomorphic, reduced dosage). Complete loss is presumably lethal: Naa10 is essential in zebrafish and flies (Ree et al., 2015, PMID 26251455).
- **Allelic disorders.** The same gene causes:
  - Ogden syndrome, p.Ser37Pro, which is lethal in male infants (PMID 21700266);
  - NAA10-related neurodevelopmental syndrome, mostly de novo missense variants in both sexes (Wu & Lyon, 2018, PMID 30054457; Cheng et al., 2019, PMID 31127942).
- **Genotype–phenotype pattern.** "N-terminal acetyltransferase deficiency is clinically heterogeneous with the overall catalytic activity determining the phenotypic severity" (summarised from the NAA10 literature). Lyon et al. (2023) found that C-terminal frameshifts have milder effects, while females with p.Arg83Cys are substantially impaired. One p.Arg83Cys female had microphthalmia (PMC10325952).
- **Modifier genes.** None proven in humans. Two candidates have support:
  - NAA11/NAA12 paralog compensation: mouse Naa12 compensates for Naa10 (PMID 34355692).
  - X-inactivation pattern in females.
- **Epigenetics.** In mice, Naa10p "facilitates binding of DNA methyltransferase 1 (Dnmt1) to DNA substrates, including the ICRs of the imprinted allele." Naa10 knockout causes global loss of DNA methylation in ES cells and loss of imprinting (Lee et al., 2017, Mol Cell, PMID 28943313). This has not been studied in MCOPS1 patients.
- **Chromosomal abnormalities.** None are specific to MCOPS1. Xq27–q28 linkage: a 17.65-cM interval (Forrester et al., 2001, PMID 11426460).

---

## 5. Environmental information

- No environmental, lifestyle or infectious causes are reported.
- Disease is not caused by infection.
- Toxicogenomic (CTD) data specific to MCOPS1 were not found.

---

## 6. Mechanism and pathophysiology

**Causal chain** (steps marked "inferred" have not been directly shown in patient tissue):

1. A germline NAA10 hypomorphic variant (splice-donor c.471+2T>A or a 3′UTR PAS variant) **leads to** abnormal mRNA processing. The splice variant produces aberrant splicing; PAS variants cause faulty cleavage and polyadenylation with abnormal 3′UTRs (PMIDs 24431331, 30842225; shown in patient cells).
2. Abnormal processing **results in** less NAA10 mRNA and less full-length NAA10 protein (shown in patient fibroblasts and blood).
3. Lower NAA10 **leads to** reduced NatA (NAA10–NAA15 ± HYPK) N-terminal acetyltransferase capacity. *This step is inferred for the LMS variants.* For the Ogden S37P variant it was shown: "a reduced NatA complex formation and a reduced Naa10/NatA catalytic activity" with "decreased acetylation of a subset of NatA and NatE substrates" (Myklebust et al., 2015, PMID 25489052).
4. **Branch A, retinoic acid pathway (proposed main eye mechanism).** Reduced NAA10 is associated with dysregulation of STRA6, BMP4, BCOR targets and canonical WNT targets in patient fibroblasts. This **results in** reduced cellular retinol uptake ("retinol uptake was decreased in patient cells"). That is proposed to **lead to** impaired retinoic acid signalling during eye morphogenesis (PMID 24431331). The step from fibroblasts to the developing eye is inferred.
   **Branch B, cell proliferation.** NAA10 deficiency **leads to** fibroblast proliferation defects (PMID 24431331). This is proposed to contribute to undergrowth of the optic vesicle and other tissues (inferred).
   **Branch C, epigenetic (mouse only).** Loss of Naa10 **leads to** impaired DNMT1 recruitment, DNA hypomethylation and loss of imprinting. In mice this produces growth retardation and brain defects (PMID 28943313). Its relevance to human LMS is unknown.
5. Disrupted optic cup and lens development **results in** congenital micro- or anophthalmia. Effects on other developing tissues **result in** skeletal, digital, urogenital, ear and dental anomalies. Effects on brain development **result in** intellectual disability and seizures (inferred link).

**Pathway and process notes.**
- **Pathways.**
  - Retinol/RA uptake via STRA6; the RA signalling and vitamin A metabolism pathways (Reactome/KEGG IDs not retrieved).
  - BMP4 signalling.
  - Canonical WNT signalling.
  - The BCOR transcriptional network (BCOR mutations cause the phenocopy MCOPS2).
- **Protein dysfunction.**
  - Reduced dosage of an enzyme with essentially normal structure (splice and PAS variants).
  - By contrast, Ogden S37P impairs catalysis and NatA complex assembly (PMID 25489052).
  - NatA is the main enzyme for proteins beginning with Ser, Ala, Thr, Cys or Val after Met removal. The human NatA–HYPK crystal structure has been solved (Gottlieb & Marmorstein; https://pmc.ncbi.nlm.nih.gov/articles/PMC6031454 and related).
- **Immune or metabolic involvement.** None reported beyond the retinol uptake finding.
- **Molecular profiling.** Expression profiling of patient fibroblasts and RNA-seq of PAS-variant carriers (PMIDs 24431331, 30842225). No single-cell, spatial or proteomic data exist for MCOPS1. GEO accessions were not retrieved.

**Suggested GO process labels** (IDs to verify):
- N-terminal protein amino acid acetylation
- N-terminal peptidyl-serine acetylation
- retinol transport
- retinoic acid receptor signaling pathway
- camera-type eye development
- eye morphogenesis
- canonical Wnt signaling pathway
- BMP signaling pathway
- cell population proliferation
- genomic imprinting / maintenance of DNA methylation (mouse evidence)

**Suggested CL labels.** Fibroblast (patient evidence); retinal progenitor cell; lens cell; neural crest cell (inferred).

---

## 7. Anatomical structures affected

- **Primary organ.** Eye: globe, optic cup, lens. Suggested UBERON labels: eyeball of camera-type eye; camera-type eye.
- **Secondary organs.**
  - Skeleton and digits (UBERON: skeletal system; digit).
  - Kidney and urinary tract; external genitalia.
  - External ear.
  - Teeth.
  - Brain.
  These come from OMIM. Mouse Naa10 nulls also show hydronephrosis, cardiac defects and hydrocephaly (Kweon et al., 2021, PMID 34355692).
- **Body systems.** Visual, nervous, musculoskeletal, genitourinary and craniofacial/dental.
- **Cell level.** Fibroblasts are the only patient cell type studied (CL: fibroblast).
- **Subcellular.** NatA acts co-translationally at the ribosome in the cytosol. GO cellular component labels: NatA complex; cytosol; ribosome; nucleus (mouse Naa10p/DNMT1 work, PMID 28943313). Not verified with UniProt in this session.
- **Laterality.** Unilateral or bilateral, often asymmetric (OMIM / GeneReviews).

---

## 8. Temporal development

- **Onset.** Congenital; eye malformations are present at birth. Mild microphthalmia with high hyperopia may only be found at the first eye examination (GeneReviews NBK1521).
- **Course.** A static developmental malformation syndrome. No progression of the eye malformation is described. Neurodevelopmental problems and seizures appear in infancy or childhood.
- **Stages and remission.** Not applicable.
- **Critical period.** Embryonic eye morphogenesis (optic vesicle and optic cup formation, first trimester). This is inferred from the developmental nature of the defects and the RA hypothesis.

---

## 9. Inheritance and population

- **Inheritance.** X-linked recessive. Affected males are hemizygous; carrier mothers are unaffected (Forrester et al., 2001, PMID 11426460: four males and an obligate carrier; PMIDs 24431331, 30842225).
- **Penetrance and expressivity.**
  - Penetrance in hemizygous males appears complete within reported families.
  - Expressivity varies within and between families, from mild microphthalmia to anophthalmia.
  - Carrier females are generally unaffected. This contrasts with de novo heterozygous NAA10 missense variants, which affect females in the neurodevelopmental syndrome (PMID 31127942).
- **Anticipation.** None.
- **Germline mosaicism.** Not reported.
- **Founder effects.** Not reported.
- **Consanguinity.** Not relevant for X-linked inheritance.
- **Carrier frequency.** Unknown. The PAS variants are absent from gnomAD (PMID 30842225).
- **Prevalence.** Unknown. Orphanet-derived data show "no data available" (https://iegext02.helmholtz-munich.de/phenodis/disease/show/5874). MedlinePlus says the condition is known from "only a few families worldwide" (https://medlineplus.gov/download/genetics/condition/lenz-microphthalmia-syndrome.pdf).
- **Sex ratio.** Nearly all affected individuals are male.
- **Geography and ethnicity.** No clustering reported.

---

## 10. Diagnostics

- **Clinical work-up.**
  - Ophthalmologic exam, with ocular ultrasound and axial length measurement.
  - Brain and orbit MRI.
  - Renal and urinary tract ultrasound.
  - Skeletal and hand survey.
  - Dental and audiologic evaluation.
  - EEG if seizures occur.
  These are standard practice for syndromic microphthalmia. No MCOPS1-specific guideline was retrieved.
- **Biomarkers.** None in clinical use.
  - Reduced NAA10 mRNA and abnormal 3′UTR on qPCR or RNA-seq support pathogenicity of PAS variants (PMID 30842225).
  - Loss of full-length protein in fibroblasts supports the splice variant (PMID 24431331).
  - Reduced retinol uptake is a research-only assay.
- **Genetic testing.**
  - Use exome or genome sequencing, or a microphthalmia/anophthalmia/coloboma panel.
  - **Important:** most PAS variants are in the 3′UTR (c.*39 to c.*43). Exome capture or panels limited to coding exons may miss them. WGS, or panels that include the NAA10 3′UTR, are preferred (inferred from PMID 30842225, where the variants were found by exome sequencing, which can capture flanking UTR, and by targeted sequencing).
  - RNA analysis can resolve splice and PAS variants.
  - CMA and karyotype help rule out alternative diagnoses. Mito DNA and repeat-expansion testing are not applicable.
- **Differential diagnosis.**
  - **MCOPS2 / oculofaciocardiodental syndrome (BCOR).** X-linked; the BCOR form of Lenz syndrome (GeneReviews NBK1521).
  - **Ogden syndrome and NAA10-related neurodevelopmental syndrome.** Allelic; dominated by neurodevelopmental and cardiac features with variable eye findings (PMID 31093388).
  - Other syndromic micro/anophthalmia genes: SOX2, OTX2, STRA6 (Matthew-Wood), RAX, BMP4, among others (general knowledge, not retrieved this session).
- **Screening.** No newborn screening. Cascade testing of at-risk female relatives once the familial variant is known.

---

## 11. Outcome and prognosis

- **Survival.** No data. Unlike Ogden syndrome (male infant lethality, PMID 21700266), LMS males have survived into adulthood in reported families (Forrester et al., 2001, which includes a maternal uncle). Life expectancy figures were not retrieved.
- **Morbidity.**
  - Permanent visual impairment or blindness in anophthalmic eyes.
  - Intellectual disability and epilepsy in about 60% of males.
  - Urogenital and skeletal morbidity.
- **Prognostic factors.**
  - Severity of eye involvement, which determines vision.
  - Whether ID or seizures are present.
  - Variant type: hypomorphic LMS alleles seem milder overall than Ogden S37P (an inference across allelic disorders).
- **QoL instruments.** None used.

---

## 12. Treatment

There is no disease-modifying therapy. Management is supportive and multidisciplinary (practice for syndromic microphthalmia; no MCOPS1-specific guideline was retrieved).

- **Ophthalmic care.** Correct refractive error (high hyperopia), with suggested NCIT labels "Eyeglasses" / "Contact Lens". Occlusion therapy for amblyopia in the better eye. Low-vision rehabilitation.
- **Orbital and socket expansion.** Serial conformers, expanders and ocular prostheses in micro/anophthalmia to support orbital and facial growth. NCIT label: "Ocular Prosthesis". Timing in early infancy.
- **Neurology.** Antiseizure medication chosen by seizure type; no pharmacogenomic data.
- **Urology and orthopaedics.** Surgical correction of genitourinary and skeletal anomalies as needed.
- **Development and therapy services.** Early intervention, special education, and physical, occupational and speech therapy.
- **Experimental.**
  - No clinical trials (no NCT IDs found).
  - Retinoid supplementation is a theoretical idea based on the RA hypothesis. It is untested and potentially teratogenic, so it is not recommended.
  - No gene, RNA or cell therapy programmes were identified.

---

## 13. Prevention

- **Primary prevention.** Not applicable beyond reproductive options.
- **Genetic counselling.** For X-linked recessive inheritance, a carrier mother has a 50% chance of passing the variant to each child. Sons who inherit it are affected; daughters who inherit it are carriers.
- **Reproductive options.** Once the familial NAA10 variant is known: carrier testing of female relatives, prenatal diagnosis (CVS or amniocentesis), and preimplantation genetic testing. Fetal ultrasound can detect severe micro/anophthalmia.
- **Tertiary prevention.** Early orbital expansion; protecting and correcting refraction in the better eye; renal surveillance; seizure management.
- **Vaccination, public health or environmental measures.** Not applicable.

---

## 14. Other species and natural disease

- **Naturally occurring disease.** No naturally occurring NAA10-related microphthalmia was found in animals. OMIA was not searched successfully.
- **Conservation.** NAA10 is conserved from yeast to human.
  - Yeast ARD1 / Naa10: a yeast model of the Ogden S37P variant exists (https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5248646/).
  - Loss of Naa10 is lethal in *Drosophila* and essential in zebrafish (PMID 26251455).
- **Orthologue Gene IDs and taxon IDs.** Not retrieved.
- **Zoonotic potential.** Not applicable.

---

## 15. Model organisms

| Model | Genetics | Key phenotypes | Recapitulation | Ref |
|---|---|---|---|---|
| Mouse Naa10 knockout | Null (X-linked) | Neonatal lethality; undersized survivors with "hydrocephaly, cardiac defects, homeotic anterior transformation, piebaldism, and urogenital anomalies"; hydronephrosis in 14/29 −/Y males and 7/19 −/− females | Partial: urogenital and brain features; **no microphthalmia reported** | Kweon et al. 2021, eLife, PMID 34355692 |
| Mouse Naa10/Naa12 double knockout | Double null | Embryonic lethal; Naa12 alone has no phenotype | Shows paralog compensation (a limitation for modelling hypomorphs) | PMID 34355692 |
| Mouse Naa10 knockout (independent alleles) | Null | Replicated phenotypes; modulated by genetic background and environment; earlier maternal-effect lethality report not reproduced | — | Lyon et al. 2024, PLoS One, PMID 38713657 |
| Mouse Naa10 knockout (Lee lab) | Null | Partial embryonic lethality, growth retardation, brain disorders, loss of imprinting / DNA hypomethylation | Epigenetic mechanism (mouse-specific evidence) | Lee et al. 2017, Mol Cell, PMID 28943313 |
| Zebrafish naa10 morpholino knockdown | Knockdown | Higher lethality, growth delay, malformations **including eye abnormalities**; strong expression in brain and eye | Best evidence for an eye phenotype; morpholino caveats apply | Ree et al. 2015, Biosci Rep, PMID 26251455 |
| Yeast (S. cerevisiae) | Humanised NAA10 S37P | Proteomic and acetylation defects | Mechanistic (Ogden allele) | PMC5248646 |
| Patient fibroblasts | Endogenous c.471+2T>A | Loss of full-length NAA10, reduced proliferation, reduced retinol uptake, STRA6/BMP4/WNT dysregulation | Cellular model of LMS | PMID 24431331 |

**Limitations of current models.**
- No model carries the LMS splice or PAS alleles.
- Mouse null alleles do not reproduce microphthalmia, possibly because Naa12 compensates.
- No iPSC-derived optic cup or retinal organoid models have been reported.

**Resources.** MGI lists OMIM:309800 (https://www.informatics.jax.org/disease/OMIM:309800); ZFIN record ZDB-PUB-150808-2 (https://zfin.org/ZDB-PUB-150808-2).

---

## Evidence summary

| PMID | Type | Key point |
|---|---|---|
| 11426460 | Human clinical / linkage | Four males and an obligate carrier; linkage to Xq27–q28 |
| 24431331 | Human clinical, in vitro | NAA10 c.471+2T>A causes LMS; retinol uptake and RA pathway defect |
| 30842225 | Human clinical, RNA | NAA10 PAS variants; reduced mRNA mechanism |
| 21700266 | Human clinical | NAA10 S37P Ogden syndrome (allelic) |
| 25489052 | In vitro | S37P reduces NatA assembly and activity |
| 30054457 | Review | NAA10-related syndrome spectrum |
| 31127942 | Human cohort | 30 individuals with NAA10/NAA15 missense variants |
| 31093388 | Systematic review | Eye findings in NAA10-related syndrome |
| PMC10325952 (PMID not confirmed) | Human cohort | 106 NAA10 / 66 NAA15 cases; functional outcomes |
| 34355692 | Mouse | Naa10 KO phenotypes; Naa12 compensation |
| 38713657 | Mouse | Background and environment modulate the phenotype |
| 28943313 | Mouse, ES cells | Naa10p–DNMT1, imprinting |
| 26251455 | Zebrafish | naa10 needed for development; eye abnormalities |

**Sources (web):**
- [PMC4278941 (Esmailpour 2014)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4278941)
- [PubMed 24431331](https://www.pubmed.gov/24431331/)
- [PMC7032957 (Johnston 2019)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7032957)
- [PubMed 30842225](https://pubmed.ncbi.nlm.nih.gov/30842225/)
- [OMIM 309800 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/omim/309800)
- [GeneReviews NBK1521](https://ncbi.nlm.nih.gov/books/NBK1521)
- [MedlinePlus LMS](https://medlineplus.gov/download/genetics/condition/lenz-microphthalmia-syndrome.pdf)
- [NORD](https://rarediseases.org/rare-diseases/lenz-microphthalmia-syndrome/)
- [GARD/Orphanet record](https://rarediseases.info.nih.gov/assets/singles/87.json)
- [PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/5874)
- [Arizona Hereditary Ocular Diseases](https://disorders.eyes.arizona.edu/category/genes/xq27-xq28-locus)
- [Zenodo Lenz/ANOP1 paper](https://zenodo.org/records/1229099/files/article.pdf)
- [Rope 2011, PMC3439021](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3439021/)
- [PubMed 21700266](https://pubmed.ncbi.nlm.nih.gov/21700266/)
- [PubMed 25489052](https://pubmed.ncbi.nlm.nih.gov/25489052/)
- [Wu & Lyon 2018, PMC6063861](https://pmc.ncbi.nlm.nih.gov/articles/PMC6063861)
- [Cheng 2019, PubMed 31127942](https://pubmed.ncbi.nlm.nih.gov/31127942/)
- [Gupta 2019, PubMed 31093388](https://pubmed.ncbi.nlm.nih.gov/31093388/)
- [Lyon 2023, PMC10325952](https://pmc.ncbi.nlm.nih.gov/articles/PMC10325952)
- [Kweon 2021, PMC8376253](https://pmc.ncbi.nlm.nih.gov/articles/PMC8376253)
- [Lyon 2024, PubMed 38713657](https://pubmed.ncbi.nlm.nih.gov/38713657/)
- [Lee 2017, PMC6322414](https://pmc.ncbi.nlm.nih.gov/articles/PMC6322414)
- [PubMed 28943313](https://www.pubmed.gov/28943313/)
- [Ree 2015, PMC4613686](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4613686/)
- [PubMed 26251455](https://www.pubmed.gov/26251455/)
- [Yeast Ogden model, PMC5248646](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5248646/)
- [NatA/HYPK structure, PMC6031454](https://pmc.ncbi.nlm.nih.gov/articles/PMC6031454)
- [MGI OMIM:309800](https://www.informatics.jax.org/disease/OMIM:309800)
- [ZFIN](https://zfin.org/ZDB-PUB-150808-2)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 22 |
| Resolved | 12 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 10 |
| Quoted claims checked | 3 |
| Quoted claims found in source | 2 |
| Quoted claims **not** found in source | 1 |
| Quoted claims with nothing to check against | 3 |
| References weighed for topical relevance | 12 |
| On topic | 7 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:38713657` *(abstract only)*: "modulat[ed] by genetic background and environmental effects"
  - closest text in source: "Here we replicate these phenotypes with new genetic alleles in mice, but we demonstrate their modulation by genetic background and environmental effects"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `PMC:PMC4278941`: "Patient fibroblasts lacked expression of full length NAA10 protein and displayed cell proliferation defects"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC7032957`: "the most common variant type in NAA10-associated syndromic microphthalmia"
  - The PMC ID service was unreachable, so the quote was not checked
- `PMC:PMC10325952`: "the overall level of functioning for the probands with NAA10 variants is significantly lower than the probands with NAA15 variants"
  - The PMC ID service was unreachable, so the quote was not checked

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 3 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 2 |

### Terms the ontology service could not be reached for

1 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `ORPHA:568` (1 mention)

### Terms whose obsolescence could not be checked

1 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `MONDO:0010671` (2 mentions)

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`.

1 of 3 terms resolved to a current term; the rest could not be looked up either way.