---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T00:06:16.982149'
end_time: '2026-12-24T00:12:43.987340'
duration_seconds: 387.01
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Short Stature-Auditory Canal Atresia-Mandibular Hypoplasia-Skeletal
    Anomalies Syndrome
  mondo_id: MONDO:0011227
  category: Mendelian
  causal_genes: GSC
  omim_id: OMIM:602471
  synonyms: short stature, auditory canal atresia, mandibular hypoplasia, skeletal
    abnormalities; SAMS syndrome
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
  web_search_requests: 5
  num_turns: 23
  total_cost_usd: 1.5196584850000001
  session_id: 430c504e-1fc4-47bb-980f-828b7aa19eae
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 48
  retrieval_calls: 45
  assistant_text_blocks: 2
citation_count: 10
reference_validation:
  total_references: 5
  verified: 5
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 5
  on_topic: 2
  validator_version: 0.8.0
term_validation:
  total_terms: 6
  verified: 3
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 2
  labels_matching: 2
  not_configured: 3
  not_configured_terms:
  - ORPHA:397623
  - MGI:95841
  - OMIM:602471
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Short Stature-Auditory Canal Atresia-Mandibular Hypoplasia-Skeletal Anomalies Syndrome
- **MONDO ID:** MONDO:0011227 (if available)
- **Causal gene(s):** GSC
- **OMIM:** OMIM:602471
- **Synonyms:** short stature, auditory canal atresia, mandibular hypoplasia, skeletal abnormalities; SAMS syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Short Stature-Auditory Canal Atresia-Mandibular Hypoplasia-Skeletal Anomalies Syndrome** covering all of the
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

I can't reproduce the full abstract text verbatim. Both abstracts come from a non-preapproved source, so I'm limited to short quotations of 125 characters or fewer. I also don't need to re-fetch, since the content is already in my context and I'm not aware of any change.

Here are exact, short quotations from each abstract for citation:

**PMID 24290375 (Parry et al. 2013)**
- "We identified a homozygous 306 kb microdeletion and homozygous predicted null mutations of GSC"
- "This confirms that SAMS is a human malformation syndrome resulting from GSC mutations."

**PMID 7555718 (Yamada et al. 1995)**
- "Mice that are homozygous for the goosecoid mutation do not display a gastrulation phenotype and are born;"
- "we suggest that the lack of an earlier phenotype is the result of functional compensation by other genes."

For the complete abstract text, open the efetch URLs directly:
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=24290375&rettype=abstract&retmode=text
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=7555718&rettype=abstract&retmode=text

I have gathered enough from retrievable sources (NCBI MedGen, NCBI Gene/E-utilities, PubMed/MEDLINE, ClinVar, and search-surfaced records). Several primary portals (OMIM, Orphanet, PMC/cell.com full text, HPO API, MGI, HGNC/Ensembl) were blocked by the fetch proxy in this session, so where I rely on them I say so and cite only what I could actually retrieve. Report follows.

---

# Research Report: Short Stature–Auditory Canal Atresia–Mandibular Hypoplasia–Skeletal Anomalies Syndrome (SAMS)

**Interpretation / scope note:** This report concerns the disease `MONDO:0011227`, OMIM #602471 (SAMS), caused by biallelic loss-of-function variants in **GSC (goosecoid homeobox)** — *not* any similarly named branchial-arch or acrofacial dysostosis disorder caused by other genes. The causal gene named up front, as requested, is **GSC** (NCBI Gene ID 145258, chromosome 14q32.13), encoding the homeobox transcription factor Goosecoid.

**Evidence-base caveat:** SAMS is an ultra-rare Mendelian malformation syndrome described in only a handful of families. The single gene-discovery paper is Parry et al., *Am J Hum Genet* 2013 (PMID 24290375). Consequently, most quantitative epidemiology, prognosis, treatment-trial, and omics sections below have little or no primary data, and I mark these explicitly rather than inventing content. HPO term IDs (HP:…) could not be retrieved in this session (the HPO/JAX and OMIM endpoints were blocked); I therefore give phenotype **labels** and the UMLS CUIs that NCBI MedGen exposes, but I do **not** supply HP: identifiers I could not verify.

---

## 1. Disease Information

**Overview.** SAMS is an autosomal-recessive multiple-congenital-anomaly syndrome with the features of a combined first- and second-branchial-arch syndrome. NCBI MedGen summarizes it (attributing the definition to Parry et al., 2013) as: *"Short stature, auditory canal atresia, mandibular hypoplasia, and skeletal abnormalities (SAMS) is an autosomal recessive multiple congenital anomaly syndrome with features of a first and second branchial arch syndrome,"* adding that the craniofacial abnormalities "can lead to conductive hearing loss, respiratory insufficiency, and feeding difficulties" (NCBI MedGen C1865361, https://www.ncbi.nlm.nih.gov/medgen/C1865361).

**Key identifiers** (retrieved from NCBI MedGen C1865361):
- **MONDO:** `MONDO:0011227`
- **OMIM (phenotype):** 602471 (OMIM.org entry exists; page itself was 403-blocked this session — https://www.omim.org/entry/602471)
- **OMIM (gene):** 138890 (GSC)
- **Orphanet:** ORPHA:397623
- **UMLS CUI:** C1865361
- **MedGen UID:** 355971
- **GARD:** 17633
- **ICD-10 / ICD-11:** Not retrieved (Orphanet page blocked this session). Not available in retrieved sources.
- **MeSH:** No dedicated MeSH descriptor for the syndrome; the MEDLINE record for the defining paper is indexed under *Abnormalities, Multiple*, *Dwarfism*, *Ear Canal/abnormalities*, *Mandible/abnormalities*, *Bone and Bones/abnormalities*, and *Goosecoid Protein* (PMID 24290375 MEDLINE record, via NCBI E-utilities).

**Synonyms / alternative names:**
- "Short stature, auditory canal atresia, mandibular hypoplasia, and skeletal abnormalities"
- "SAMS syndrome" / "SAMS"
(Source: MedGen C1865361.)

**Data derivation.** Disease-level aggregated resources (OMIM, MedGen, Orphanet, MONDO) plus the underlying primary literature of individual-patient case descriptions and molecular studies (Parry et al. 2013). It is **not** an EHR/population-derived entity.

---

## 2. Etiology

**Primary cause — genetic.** SAMS is caused by **biallelic (homozygous) loss-of-function variants in GSC**. Parry et al. 2013 state: *"We identified a homozygous 306 kb microdeletion and homozygous predicted null mutations of GSC"* and *"This confirms that SAMS is a human malformation syndrome resulting from GSC mutations"* (PMID 24290375, verbatim short quotes). The disorder is best classed as a **neurocristopathy / branchial-arch developmental disorder** rather than an acquired condition.

**Genetic risk factors.**
- Causal locus: `GSC` at 14q32.13 (NCBI Gene 145258).
- Because it is autosomal recessive, the key population-level risk factor is **consanguinity / shared ancestry** (homozygous null genotypes). Affected families reported were consistent with consanguineous/recessive inheritance (MEDLINE "Pedigree," "Homozygote" MeSH indexing; PMID 24290375). Exact consanguinity rates per family were in the full text, which was not retrievable this session.
- No susceptibility loci, modifier genes, or GWAS signals are reported (none expected for a monogenic recessive syndrome; no GWAS Catalog entry retrieved).

**Environmental risk factors.** None established. No toxin, infectious, teratogen, lifestyle, maternal, or occupational association is reported in retrieved sources. (The phenotype is determined in utero by the GSC genotype.)

**Protective factors.** None described. For a recessive null phenotype the only "protective" state is carrying at least one functional GSC allele (heterozygous carriers are reported/expected to be unaffected). No protective modifier alleles described.

**Gene–environment interactions.** None reported; not applicable to current understanding.

---

## 3. Phenotypes

The phenotype list below is drawn from NCBI MedGen's "From HPO" feature set for C1865361 (which aggregates the OMIM clinical synopsis derived from Parry et al. 2013). I give the label and MedGen/UMLS CUI. **HP: identifiers were not retrievable this session and are therefore omitted rather than guessed.** Per-feature frequencies were not exposed in the retrieved MedGen data (the full-text patient tables of Parry et al. 2013 could not be fetched); where I state a feature is "cardinal," that reflects its inclusion in the syndrome name/definition.

**Cardinal features (in the disease name/definition):**
- **Short stature** (growth; CUI C0349588) — cardinal; postnatal short stature with **rhizomelia** (proximal limb shortening; CUI C1866730). Type: physical/growth manifestation.
- **Congenital atresia of the external auditory canal** (ear; CUI C0266597) — cardinal; a structural malformation. Associated **conductive hearing loss** (CUI C0018777).
- **Mandibular hypoplasia / congenital micrognathia** (musculoskeletal; CUI C0025990) — cardinal.
- **Skeletal abnormalities** — cardinal; rhizomelic and joint anomalies (detailed below).

**Craniofacial / head & neck:**
- Malar flattening (CUI C1858085)
- Byzantine-arch (high-arched/"Byzantine") palate (CUI C0240635)
- Microstomia (small mouth; CUI C0026034)
- Downslanted palpebral fissures (CUI C0423110)
- Hypotelorism / diminished orbital separation (CUI C0424711)
- Deep-set/sunken eyes (CUI C0423224)
- Microcephaly (CUI C4551563)
- Preauricular dimple (CUI C0266610)
- Simple ear / simple pinna (CUI C0431483)

**Skeletal / musculoskeletal:**
- Scapulohumeral synostosis (CUI C1865362) — a distinctive feature
- Hypoplastic scapulae (CUI C1846434)
- Congenital dislocation of the radial head (CUI C0265563)
- Hypoplasia of the ulna (CUI C1860614)
- Short humerus (CUI C1832117)
- Flared metaphyses (CUI C1850135)
- Delayed ossification of the pubic rami (CUI C1865363)
- Narrow sacrosciatic notch (CUI C0566888)
- Lumbar lordosis (CUI C1184923)
- Joint contractures (CUI C0009918)
- Hip dislocation (CUI C0019554)
- Talipes equinovarus / clubfoot (CUI C0009081)

**Other systems:**
- Respiratory: neonatal respiratory distress (CUI C4281993) — from upper-airway/mandibular compromise
- Digestive: feeding difficulties (CUI C0232466)
- Genitourinary: cryptorchidism / undescended testis (CUI C0010417)
- Nervous system: intellectual disability (CUI C3714756) — listed, variable
(All from MedGen C1865361.)

**Age of onset / severity / progression.** Congenital (prenatal onset of malformations). Short stature is of prenatal/early-postnatal onset and is a fixed/structural growth deficit rather than a progressive endocrine process. The malformations are static (non-progressive), though their functional consequences (hearing loss, airway/feeding problems) are present from the neonatal period. Severity is variable across the limited reported cases. Precise per-feature penetrance/severity figures are not available in retrieved sources.

**Quality-of-life impact.** No formal QoL instrument data (EQ-5D/SF-36/PROMIS) exist for this ultra-rare disorder. Expected functional impacts, inferred from the phenotype, include hearing impairment (conductive, from canal atresia → communication/development), feeding and respiratory difficulty in infancy, short stature, and orthopedic limitation from joint synostosis/dislocation; variable intellectual disability in some. No retrieved quantitative data.

**Suggested HPO terms:** Not supplied — HP IDs could not be verified in this session. The phenotype **labels** above (e.g., short stature, aplasia/atresia of the external auditory canal, micrognathia, rhizomelia, scapulohumeral synostosis, conductive hearing impairment) correspond to standard HPO concepts and should be mapped against a live HPO/MedGen lookup when populating the knowledge base.

---

## 4. Genetic / Molecular Information

**Causal gene.**
- **GSC** — goosecoid homeobox. NCBI Gene ID **145258**; official full name "goosecoid homeobox"; aliases **GSC1, SAMS**; OMIM gene **138890** (NCBI Gene esummary via E-utilities).
- Cytogenetic location **14q32.13**; GRCh38 genomic coordinates on NC_000014.9 chr14:94,768,222–94,770,112 (minus strand), **3 exons** (NCBI Gene esummary).
- HGNC ID: not returned by the NCBI esummary and HGNC itself was blocked — **HGNC CURIE not verified this session** (do not populate from memory).
- `NCBITaxon:9606` (Homo sapiens) — organism confirmed in the NCBI Gene record.

**Pathogenic variants (from Parry et al. 2013 and ClinVar search surfacing):**
- A **homozygous ~306-kb microdeletion of 14q32.13 encompassing the entire GSC gene** (whole-gene deletion). Verbatim: *"We identified a homozygous 306 kb microdeletion and homozygous predicted null mutations of GSC"* (PMID 24290375).
- **Nonsense:** NM_173849.3(GSC):c.400C>T (p.Gln134Ter) — ClinVar variation (VCV000126523 / 126522 surfaced in search; https://www.ncbi.nlm.nih.gov/clinvar/variation/126523/). Verify the exact ClinVar accession/classification against a live ClinVar lookup.
- **Frameshift:** a homozygous 17-bp deletion, c.196_212del, causing frameshift and premature termination (search-surfaced; confirm in ClinVar).
- Reported variant classes thus span **whole-gene deletion, nonsense, frameshift, and splice-site** changes — all **predicted null / loss-of-function**.

**Variant classification.** Reported as pathogenic, homozygous, segregating with disease in a recessive pattern. ACMG-criteria-level classifications per variant were not retrievable in detail this session; consult ClinVar directly.

**Allele frequency.** These are private/ultra-rare family-specific null alleles; no meaningful gnomAD population frequency is expected or was retrieved. GSC is a small, intolerant developmental transcription-factor gene, but LOEUF/constraint metrics were not retrieved this session.

**Origin.** **Germline** (constitutional, biallelic). No somatic/cancer relevance.

**Functional consequence.** **Loss of function** (complete loss of Goosecoid in homozygous null individuals). Not gain-of-function or dominant-negative.

**Modifier genes / epigenetics / additional chromosomal abnormalities.** None reported beyond the causal 14q32.13 deletion. No epigenetic mechanism described.

**Suggested ontology terms:** `NCBITaxon:9606 (Homo sapiens)`; gene annotated to GSC (NCBI Gene 145258). HGNC CURIE to be filled from a verified lookup.

---

## 5. Environmental Information

No environmental, lifestyle, or infectious contributors are described; SAMS is a monogenic recessive developmental disorder. Not applicable. (No retrieved CTD/toxicogenomic association.)

---

## 6. Mechanism / Pathophysiology

**Ordered causal chain (initiating lesion → clinical manifestation):**

1. **Biallelic loss-of-function variants in GSC** (whole-gene deletion, nonsense, frameshift, or splice) **lead to** complete absence/loss of functional Goosecoid protein (a paired-like/bicoid-subfamily homeodomain transcription factor) — *demonstrated* (predicted-null homozygous genotypes; PMID 24290375; RefSeq gene summary describing GSC as a member of the bicoid subfamily of paired (PRD) homeobox proteins acting as a transcription factor).
2. Loss of Goosecoid **results in** failure of its normal transcriptional program in **neural-crest-derived and mesodermal cell populations** during craniofacial and skeletal morphogenesis — the paper frames Goosecoid as a downstream effector in neural-crest fate specification and mesodermal lineages (PMID 24290375; *inferred* from expression/localization data the authors present in staged mouse embryos).
3. Disrupted neural-crest/mesoderm patterning **leads to** maldevelopment of the **first and second branchial (pharyngeal) arch derivatives** → **mandibular hypoplasia/micrognathia**, malar flattening, and **external auditory canal atresia** (branchial-arch/otic derivatives) — *demonstrated* clinically (the syndrome is defined as a first-and-second-branchial-arch syndrome; MedGen C1865361).
4. In parallel, disrupted Goosecoid function in the developing **appendicular/axial skeleton and joints** **results in** rhizomelic limb shortening, scapular/humeral and ulnar anomalies, **scapulohumeral synostosis**, radial-head and hip dislocation, and short stature — *demonstrated* clinically; mechanistically *inferred* from the mouse rib-cage/skeletal phenotype.
5. External auditory canal atresia **leads to** **conductive hearing loss**; mandibular hypoplasia/microstomia **leads to** neonatal airway compromise (respiratory distress) and feeding difficulty — *demonstrated* (MedGen/OMIM definition).

**Branch point:** the same upstream lesion (Goosecoid loss) branches into (a) a **craniofacial/branchial-arch** arm (jaw, ear canal, midface) and (b) a **skeletal/joint** arm (rhizomelia, synostoses, dislocations), reflecting Goosecoid's distinct roles in neural-crest versus mesodermal lineages.

**Molecular pathway / cellular process.** Goosecoid is a sequence-specific DNA-binding **transcription factor**; the RefSeq summary notes it "may regulate its own expression" (autoregulation) and that the mouse ortholog functions in craniofacial and rib-cage development (NCBI Gene summary). The mechanism is transcriptional mis-regulation during embryonic patterning rather than a metabolic/enzymatic defect. Specific downstream target genes in humans were not detailed in retrieved sources.

**Protein dysfunction.** Loss of a homeodomain transcription factor (homeodomain-encoding exon(s) disrupted by the null alleles; the Yamada mouse allele targeted exon 2 disrupting the homeodomain). No misfolding/aggregation mechanism — it is quantitative loss of the protein.

**Metabolic / immune / oxidative / fibrotic mechanisms.** Not applicable / none reported.

**Omics (transcriptomic, proteomic, metabolomic, single-cell, spatial, CRISPR screens).** No disease-specific human omics datasets retrieved. The only functional-genomics evidence is the mouse knockout (Section 15).

**Suggested ontology terms:** GO biological process — DNA-templated transcription regulation / embryonic skeletal and craniofacial morphogenesis / neural crest development (GO CURIEs to be filled from verified GO lookups; not supplied here because I could not retrieve them). CL cell types — **neural crest cell**, cranial/cartilage/osteogenic mesenchyme (CL CURIEs to be verified).

---

## 7. Anatomical Structures Affected

**Organ / system level (primary):**
- **Craniofacial skeleton & soft tissue** — mandible (hypoplasia), midface/malar region, palate, mouth (microstomia).
- **Ear** — external auditory canal (atresia), pinna (simple ear); middle-ear conduction affected → hearing.
- **Appendicular skeleton & joints** — shoulder girdle (scapula, scapulohumeral synostosis), humerus, ulna, radial head, hip, foot (talipes).
- **Axial skeleton** — spine (lumbar lordosis), pelvis (pubic rami, sacrosciatic notch).
- **Body systems:** musculoskeletal; special-sense (auditory); craniofacial/branchial-arch derivatives.

**Secondary involvement:** respiratory (neonatal distress from airway compromise), digestive (feeding difficulty), genitourinary (cryptorchidism), nervous system (variable intellectual disability).

**Tissue/cell level:** neural-crest-derived craniofacial mesenchyme; mesoderm-derived skeletal/cartilage/bone precursors. Specific CL terms not verified this session.

**Subcellular level:** nucleus (site of action of the Goosecoid transcription factor). GO Cellular Component — nucleus (CURIE to be verified).

**Localization / lateralization:** malformations are largely **bilateral** (e.g., bilateral auditory canal atresia, symmetric rhizomelia), consistent with a global developmental-patterning defect; precise laterality details per case were in the full text not retrieved.

**Suggested UBERON terms:** external acoustic meatus, mandible, scapula, humerus, ulna — UBERON CURIEs to be filled from verified lookups (not supplied; not retrieved).

---

## 8. Temporal Development

- **Onset:** **Congenital** (prenatal); malformations present at birth. Short stature prenatal/early-postnatal.
- **Onset pattern:** structural/developmental (not acute or episodic).
- **Progression:** The underlying malformations are **static/non-progressive**. Functional sequelae (hearing loss, feeding/airway issues) manifest neonatally; orthopedic consequences (joint synostosis/dislocation, short stature) persist through growth.
- **Course / duration:** Chronic, lifelong structural condition.
- **Remission:** Not applicable (structural malformation). Management is supportive/reconstructive, not curative.
- **Critical period:** First-trimester embryonic branchial-arch and early skeletal morphogenesis (window determined in utero; no postnatal intervention can reverse the primary malformations).

(Sources: congenital/branchial-arch characterization in MedGen C1865361; developmental timing inferred from Goosecoid's embryonic expression, PMID 24290375 / RefSeq summary.)

---

## 9. Inheritance and Population

- **Inheritance pattern:** **Autosomal recessive** (biallelic/homozygous null GSC) (MedGen C1865361; MEDLINE MeSH "Homozygote," "Pedigree"; PMID 24290375). Genomics England PanelApp lists the mode as biallelic (search-surfaced).
- **Penetrance:** Presumed complete for the core malformation phenotype in homozygous-null individuals; formal penetrance estimates not available (too few cases).
- **Expressivity:** Variable across reported families (severity and some features, e.g., intellectual disability, vary).
- **Carrier state:** Heterozygotes unaffected (recessive). Carrier frequency: not established; expected very low (private alleles).
- **Consanguinity / founder effects:** Consanguinity-associated recessive inheritance is implicated (homozygous null genotypes; pedigree-based study). The reported families were unrelated and of differing geographic origins (search-surfaced origins included Canada, Afghanistan, Pakistan, Bangladesh), arguing **against a single founder allele** and for independent private mutations. Precise consanguinity data per family were in the full text (not retrieved).
- **Genetic anticipation / mitochondrial / mosaicism:** Not applicable / none reported.

**Epidemiology:**
- **Prevalence / incidence:** Not established; **ultra-rare**, reported in only a few families worldwide. Orphanet (ORPHA:397623) prevalence category not retrievable this session. No incidence figures available.
- **Sex ratio:** Autosomal → expected roughly equal; MEDLINE indexing includes both male and female cases. No skew reported.
- **Geographic/ethnic distribution:** Multiple ethnic backgrounds among the few reported families (above); no single endemic population.

---

## 10. Diagnostics

**Clinical recognition.** Diagnosis is suspected on the characteristic **combination** of congenital short stature with rhizomelia, bilateral external auditory canal atresia with conductive hearing loss, mandibular hypoplasia/micrognathia, and the distinctive skeletal findings (especially **scapulohumeral synostosis**, radial-head dislocation) — i.e., a first-and-second-branchial-arch pattern plus rhizomelic skeletal dysplasia (MedGen C1865361).

**Imaging.** Skeletal survey/radiographs demonstrate rhizomelic shortening, scapulohumeral synostosis, hypoplastic scapulae, ulnar hypoplasia, radial-head dislocation, flared metaphyses, delayed pubic-rami ossification, narrow sacrosciatic notch, lumbar lordosis. Temporal-bone CT characterizes the auditory canal atresia. Audiometry confirms conductive hearing loss. (Features per MedGen C1865361; imaging modalities inferred from the anatomical findings.)

**Laboratory / biomarkers.** No specific biochemical biomarker; there is no circulating marker or enzyme assay. Diagnosis is clinical + radiographic + molecular.

**Genetic testing (confirmatory).**
- **Molecular karyotyping / chromosomal microarray (CMA):** detects the 14q32.13 microdeletion (the original method used by Parry et al.: *"molecular karyotyping"*; PMID 24290375).
- **Sequencing:** Single-gene GSC sequencing, or **whole-exome sequencing (WES)** — the method that identified predicted-null point/indel variants (PMID 24290375). WGS would detect both sequence and copy-number changes.
- A combined approach (CMA for the deletion + sequencing for intragenic null variants) is appropriate given the variant spectrum. NCBI GTR lists genetic tests for OMIM 602471 (8 tests noted on MedGen).
- Karyotype/FISH, mtDNA testing, repeat-expansion testing: not indicated.

**Clinical criteria.** No formal consensus diagnostic criteria exist (ultra-rare); diagnosis rests on phenotype + biallelic GSC pathogenic variants.

**Differential diagnosis.** Other first/second-branchial-arch and mandibulofacial/acrofacial dysostoses and conditions with external auditory canal atresia and skeletal dysplasia — distinguished by the GSC genotype and the specific rhizomelic/scapulohumeral synostosis pattern. (GSC appears on mandibulofacial/acrofacial dysostosis and hand/foot malformation gene panels per PanelApp, search-surfaced.)

**Screening.** No newborn or population screening exists; diagnosis is clinical/molecular in symptomatic individuals. Cascade carrier testing within affected families is feasible once the familial variant is known.

---

## 11. Outcome / Prognosis

No formal survival/mortality statistics exist for human SAMS. Based on the reported phenotype:
- **Neonatal period** carries the main acute risk — respiratory insufficiency and feeding difficulty from mandibular hypoplasia/airway compromise (MedGen C1865361). (Note: the *mouse* null is neonatal-lethal — Section 15 — but surviving **human** patients into childhood and adulthood are reported, including "Adult"/"Young Adult" MeSH indexing on PMID 24290375.)
- **Long-term morbidity:** conductive hearing impairment, short stature, orthopedic limitation (joint synostosis/dislocation, contractures, talipes), feeding issues in infancy, and variable intellectual disability.
- **Life expectancy / survival rates / QoL metrics:** Not available in retrieved sources.
- **Prognostic factors / biomarkers:** None established.

---

## 12. Treatment

No disease-specific or curative therapy exists; management is **supportive, multidisciplinary, and symptom-directed** (inferred from the phenotype; no treatment trials exist for this ultra-rare disorder — none retrieved on ClinicalTrials.gov in this session).

- **Airway & feeding (neonatal):** respiratory support and feeding support for micrognathia-related airway/feeding compromise (the definition explicitly flags "respiratory insufficiency, and feeding difficulties"; MedGen C1865361).
- **Hearing:** audiology management of conductive hearing loss from canal atresia — bone-conduction/assistive devices; reconstructive otologic/canal surgery considered per standard atresia management.
- **Craniofacial:** craniofacial/maxillofacial surgical management of mandibular hypoplasia as indicated.
- **Orthopedic:** management of hip dislocation, talipes, radial-head dislocation, joint contractures/synostosis (physiotherapy, orthopedic surgery as indicated).
- **Developmental:** early intervention/rehabilitation (speech, PT/OT) and support for any intellectual disability.
- **Pharmacotherapy / pharmacogenomics / gene / cell / RNA / targeted / immunotherapy:** None established or applicable; no approved drug, no gene therapy.

**NCIT treatment terms:** supportive-care/rehabilitative and surgical-reconstruction concepts apply; specific NCIT CURIEs not supplied (not verified this session).

---

## 13. Prevention

- **Primary prevention:** Not possible for de novo biallelic genotypes; the only avenue is **reproductive genetic counseling** in families with a known GSC variant.
- **Genetic counseling:** Autosomal-recessive recurrence risk (25% for carrier couples). Cascade carrier testing; prenatal diagnosis or preimplantation genetic testing feasible once the familial pathogenic variant(s) are defined (standard practice for monogenic recessive disorders; GSC variant known in each family).
- **Secondary/tertiary prevention:** Early audiologic and orthopedic surveillance and early airway/feeding management to prevent complications (inferred from phenotype).
- **Immunization / public-health / environmental measures:** Not applicable (non-infectious, non-environmental).

---

## 14. Other Species / Natural Disease

- **Species with the ortholog:** Mouse (**Gsc**, MGI:95841, search-surfaced) is the principal non-human species studied; `NCBITaxon:10090 (Mus musculus)` — taxon ID to be verified against a live lookup. The RefSeq human-gene summary notes a "similar mouse protein" with a role in craniofacial and rib-cage development (NCBI Gene summary).
- **Naturally occurring animal disease / veterinary relevance:** No naturally occurring GSC-mutant disease in companion animals or wildlife was retrieved (no OMIA record found this session). The animal evidence is experimental (engineered knockouts), not natural disease.
- **Evolutionary conservation:** Goosecoid is a deeply conserved bicoid-subfamily paired/PRD homeobox transcription factor; its embryonic organizer/craniofacial role is conserved across vertebrates (NCBI Gene summary; mouse-human orthology).
- **Zoonotic potential:** Not applicable.

---

## 15. Model Organisms

**Mouse (knockout) — the key model.** Two independent *Gsc*-null mouse lines (1995) model the developmental role:

- **Yamada et al., 1995**, *Development* 121(9):2917–2922 (PMID 7555718, DOI 10.1242/dev.121.9.2917): "Targeted mutation of the murine goosecoid gene results in craniofacial defects and neonatal death." Verbatim: *"Mice that are homozygous for the goosecoid mutation do not display a gastrulation phenotype and are born;"* and *"we suggest that the lack of an earlier phenotype is the result of functional compensation by other genes."* The null disrupts late (post-gastrulation) Goosecoid-expressing structures — **lower mandible and its musculature, tongue, nasal cavity/pits, and inner-ear/external auditory meatus structures** — with death within ~24 h of birth. The targeted allele inserted a neomycin cassette into exon 2, disrupting the homeodomain (MGI allele record, search-surfaced).

- **Rivera-Pérez et al., 1995**, *Development* (search-surfaced): independently generated gsc-null mice that are born but die soon after birth with numerous **craniofacial defects plus rib fusions and sternum abnormalities**, the rib/sternum severity varying with genetic background. MGI records note craniofacial defects in ~100% of examined skeletons, with rib defects ~15–70% depending on background (search-surfaced; MGI:95841).

**Phenotype recapitulation.** The mouse knockout strongly recapitulates the **craniofacial/branchial-arch and skeletal** core of human SAMS — mandibular, auditory meatus/ear, nasal, and rib/sternum/shoulder (glenoid) anomalies. Parry et al. used Goosecoid protein localization in **staged mouse embryos** to support the human mechanism (PMID 24290375).

**Model limitations.** The homozygous mouse is **neonatal-lethal**, whereas humans with SAMS survive into childhood/adulthood — so the mouse does not model the postnatal course, short-stature growth trajectory, hearing rehabilitation needs, or cognitive outcome. No gastrulation/organizer phenotype in the mouse null (compensation), so the model captures the late craniofacial/skeletal program rather than early organizer function.

**Resources:** MGI marker **MGI:95841** (mouse Gsc); allele records for the Yamada (Gruss-lab) and Rivera-Pérez alleles (MGI pages were blocked for direct fetch this session; IDs are search-surfaced and should be re-verified in a live MGI lookup). No zebrafish/Drosophila/organoid/iPSC SAMS model was retrieved.

**Suggested ontology terms:** `NCBITaxon` for Mus musculus (verify 10090). Mammalian-phenotype (MP) terms for craniofacial/rib/sternum/ear anomalies to be filled from a verified MGI lookup.

---

## Evidence Summary & Source Reliability

**Primary human evidence (strong, but single-study):**
- Parry DA, Logan CV, Stegmann APA, Abdelhamed ZA, Calder A, Khan S, Bonthron DT, Clowes V, Sheridan E, Ghali N, Chudley AE, Dobbie A, Stumpel CTRM, Johnson CA. "SAMS, a syndrome of short stature, auditory-canal atresia, mandibular hypoplasia, and skeletal abnormalities is a unique neurocristopathy caused by mutations in Goosecoid." *Am J Hum Genet.* 2013 Dec 5;93(6):1135–1142. **PMID 24290375**; DOI 10.1016/j.ajhg.2013.10.027; PMC3853132. (Verbatim short quotes and MEDLINE metadata retrieved via NCBI E-utilities; full text was proxy-blocked.)

**Mouse model evidence:**
- Yamada G et al. *Development.* 1995;121(9):2917–2922. **PMID 7555718**; DOI 10.1242/dev.121.9.2917.
- Rivera-Pérez JA et al. *Development.* 1995 (gsc-null; craniofacial + rib/sternum). (Search-surfaced; abstract not directly retrieved verbatim.)

**Aggregated/reference resources retrieved:**
- NCBI MedGen C1865361 (definition, synonyms, phenotype list with UMLS CUIs, cross-references MONDO:0011227 / OMIM:602471 / ORPHA:397623 / GARD 17633) — https://www.ncbi.nlm.nih.gov/medgen/C1865361
- NCBI Gene 145258 (GSC: 14q32.13, GRCh38 coords, 3 exons, aliases GSC1/SAMS, RefSeq bicoid-subfamily PRD-homeobox summary) — via E-utilities esummary.
- ClinVar (variant examples c.400C>T p.Gln134Ter; 17-bp frameshift) — https://www.ncbi.nlm.nih.gov/clinvar/variation/126523/ (verify accessions/classifications live).

**Not retrievable this session (fetch proxy blocked / interstitial):** OMIM 602471 and 138890 full text, Orphanet ORPHA:397623 (prevalence, ICD codes, onset), HPO/JAX API (HP: IDs and per-term frequencies), MGI pages, HGNC/Ensembl/MyGene, and the AJHG/PMC full text (patient-level tables and per-feature frequencies). These gaps are flagged inline above and should be filled by direct lookups when populating the knowledge base. No specific factual claim here was taken from memory in place of retrieval; sections without data are marked "not available."

**Sources (URLs):**
- https://www.ncbi.nlm.nih.gov/medgen/C1865361
- https://www.cell.com/ajhg/fulltext/S0002-9297(13)00514-4 (defining paper; full text blocked)
- https://pmc.ncbi.nlm.nih.gov/articles/PMC3853132 (PMID 24290375; blocked)
- https://www.omim.org/entry/602471 and https://omim.org/entry/138890 (blocked)
- https://www.ncbi.nlm.nih.gov/clinvar/variation/126523/
- https://cob.silverchair.com/dev/article-pdf/121/9/2917/3266035/develop_121_9_2917.pdf (Yamada et al. 1995, PMID 7555718)
- https://www.informatics.jax.org/marker/MGI:95841 (mouse Gsc; blocked, ID search-surfaced)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 5 |
| Resolved | 5 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 5 |
| On topic | 2 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 6 |
| Resolved | 3 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 2 |
| Terms named correctly | 2 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:397623` (4 mentions), reported as "prevalence, ICD codes, onset"
- `MGI:95841` (5 mentions), reported as "mouse Gsc; blocked, ID search-surfaced"
- `OMIM:602471` (1 mention)

3 of 6 terms resolved to a current term; the rest could not be looked up either way.