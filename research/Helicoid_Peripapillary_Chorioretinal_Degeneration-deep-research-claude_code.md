---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T22:29:28.655482'
end_time: '2026-12-23T22:36:28.503072'
duration_seconds: 419.85
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Helicoid Peripapillary Chorioretinal Degeneration
  mondo_id: MONDO:0007176
  category: Mendelian
  causal_genes: TEAD1
  omim_id: OMIM:108985
  synonyms: SCRA; Sveinsson chorioretinal atrophy; atrophia areata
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
  web_search_requests: 6
  num_turns: 24
  total_cost_usd: 1.680947105
  session_id: ca90fd6d-088d-4b76-a173-4eaa6f150290
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  - Read
  tool_calls: 70
  retrieval_calls: 66
  assistant_text_blocks: 9
citation_count: 0
reference_validation:
  total_references: 18
  verified: 18
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 18
  on_topic: 15
  validator_version: 0.8.0
term_validation:
  total_terms: 30
  verified: 27
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 22
  labels_matching: 22
  not_configured: 2
  not_configured_terms:
  - DOID:0111228
  - ORPHA:86813
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Helicoid Peripapillary Chorioretinal Degeneration
- **MONDO ID:** MONDO:0007176 (if available)
- **Causal gene(s):** TEAD1
- **OMIM:** OMIM:108985
- **Synonyms:** SCRA; Sveinsson chorioretinal atrophy; atrophia areata
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Helicoid Peripapillary Chorioretinal Degeneration** covering all of the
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

I'll research this rare eye disease systematically. Let me start by loading my search tools and running initial queries.

Let me retrieve the key primary sources in parallel.

The fetches hit bot-check pages and a proxy refusal. Let me check the proxy README for the recommended fix.

Let me try machine-friendly APIs (Europe PMC, NCBI E-utilities) via curl, which avoid the browser bot-checks.

Bash curl needs approval that won't come in non-interactive mode. Let me route through the web-fetch agent against machine-friendly endpoints (Europe PMC REST API returns JSON/XML, usually no bot-check) and alternate mirrors.

Europe PMC is working well. Let me get verbatim abstracts via NCBI E-utilities (returns XML, machine-friendly) and look up ontology terms via EBI OLS. Dispatching in parallel.

I have strong data. Let me get a few remaining ontology terms and epidemiology, then write the report.

Let me fill the remaining gaps (epidemiology, Orphanet code, histopathology detail, animal models) with targeted web searches.

I have gathered sufficient sourced data across primary literature and ontology databases. A few resources (OMIM full text, Orphanet, GARD JSON) were blocked by the fetch proxy, so where epidemiology detail is thin I note it. Here is the report.

---

# Research Report: Helicoid Peripapillary Chorioretinal Degeneration (Sveinsson Chorioretinal Atrophy)

**Scope note / interpretation:** This report concerns the disease indexed as `MONDO:0007176 (helicoid peripapillary chorioretinal degeneration)`, OMIM 108985, caused by the **TEAD1** gene (`HGNC:11714 (TEAD1)`). The causal gene is **TEAD1** (TEA domain transcription factor 1), on chromosome 11p15. This is distinct from, and must not be confused with, other TEAD1-associated conditions such as Aicardi syndrome (a different, *de novo* TEAD1 phenotype; Schrauwen et al. 2015, PMID 26091538). All claims below were retrieved during this session via Europe PMC, NCBI E-utilities, EBI OLS4, and web search; several key full texts (OMIM, Orphanet, EyeWiki, PubMed article pages, PMC full text) were blocked by the session's fetch proxy or bot-checks, so some claims rest on bibliographic metadata, abstracts, and database records rather than full text. These limits are flagged per section.

---

## 1. Disease Information

Helicoid peripapillary chorioretinal degeneration (HPCD), more commonly called **Sveinsson chorioretinal atrophy (SCRA)** and historically **atrophia areata**, is a rare autosomal dominant inherited retinal/choroidal degeneration. It is characterized by bilateral, well-defined, tongue-shaped ("helicoid") strips of atrophic retina and choroid that radiate outward from the optic nerve head into the peripheral fundus; when the lesions reach the macula, central vision is lost (NCBI MedGen C1862382; Disease Ontology DOID:0111228). It was first described by Sveinsson in 1939 as "chorioiditis areata" in Icelandic patients (EyeWiki; multiple secondary sources).

**Key identifiers (retrieved this session):**
- **MONDO:** `MONDO:0007176 (helicoid peripapillary chorioretinal degeneration)` — confirmed via EBI OLS4; the queried synonym "Sveinsson chorioretinal atrophy" is an exact synonym of this term.
- **OMIM:** 108985 (as given; OMIM full page returned HTTP 403 and could not be read this session).
- **Orphanet:** ORPHA:86813 reported by secondary sources (NCBI MedGen C1862382; GARD), **not confirmed against Orphanet directly this session** — Orphanet's own pages returned an anti-bot interstitial.
- **Disease Ontology:** DOID:0111228.
- **MedGen:** C1862382.
- **Causal gene:** TEAD1, `HGNC:11714`, chromosome 11p15.3.

**Synonyms / alternative names:** Sveinsson chorioretinal atrophy (SCRA); atrophia areata; helicoid peripapillary chorioretinal degeneration (HPCD); chorioiditis areata (original 1939 term); "Icelandic type" chorioretinal atrophy.

**Data source type:** Information is primarily **disease-level aggregated** (OMIM, MedGen, Orphanet, Disease Ontology) supplemented by **individual-patient** clinical case reports and small case series from a genetic founder population (Iceland), plus more recent single-family reports from Serbia/Bosnia and Puerto Rico. No large EHR-derived dataset exists for this ultra-rare disease.

---

## 2. Etiology

**Primary cause — genetic.** SCRA is a **monogenic, autosomal dominant** disease caused by a heterozygous missense mutation in **TEAD1**. The landmark gene-discovery study (Fossdal R et al., *Human Molecular Genetics* 2004;13(9):975–981, **PMID 15016762**, DOI 10.1093/hmg/ddh106) mapped the disease by genome-wide linkage in **81 patients** from a large Icelandic founder pedigree to chromosome **11p15** with a parametric LOD score of **18.9**, narrowed the locus by crossover analysis to a **~593 kb** interval, and identified a novel missense mutation, **Y421H (p.Tyr421His; c.1261T>C)** in TEAD1 — the only gene in the interval — present in **all affected patients and in none of 502 controls** (abstract retrieved via NCBI E-utilities; paraphrase with the short verbatim fragment confirmed: a founder pedigree in Iceland).

**Genetic risk factors:**
- **Causal variant:** TEAD1 p.Tyr421His — the founder allele in Iceland (PMID 15016762).
- **Allelic heterogeneity at the same codon:** p.Tyr421Asn (c.1261T>A) in a Serbian/Bosnian family (Grubisa I et al., *Experimental Eye Research* 2021;207:108575, **PMID 33864784**) — the same residue (421) as the Icelandic mutation.
- **Variant of uncertain significance:** p.Ala200Val (c.599C>T), a heterozygous TEAD1 VUS reported in a single patient with an SCRA-like phenotype (Murati Calderon RA et al., *Cureus* 2025;17(8):e90588, **PMID 40984966**).
- Additional "novel TEAD1 mutation" case reports continue to appear (Sharma M, Gautam N, Singh SR, *Ophthalmology Retina* 2026, **PMID 42249862**, ahead of print — abstract not retrieved).

**Environmental risk factors:** None established. The disease is Mendelian; penetrance appears high within affected families. No toxic, infectious, or lifestyle cause is implicated as an initiator. **No data retrieved on sex or age as independent risk modifiers.**

**A pharmacologic/acquired phenocopy exists:** systemic YAP/TEAD inhibition (the drug **VT3989**) produced radially oriented peripapillary retinal pigment epithelium (RPE) atrophy "resembling a mild form of HPCD" in a patient with metastatic mesothelioma (Kozek LK et al., *JAMA Ophthalmology* 2026;144(1):99–103, **PMID 41343191**, PMCID PMC12679425). This is an acquired, drug-induced mimic — strong indirect evidence that loss of YAP/TEAD transcriptional activity drives the phenotype.

**Protective factors / gene–environment interactions:** No genetic protective alleles, modifier genes, or gene–environment interactions have been reported for this disease (no records retrieved).

---

## 3. Phenotypes

Evidence is from case reports and small series (human clinical). Frequencies are generally not quantified except where noted.

| Phenotype | Type | Characteristics | Suggested HPO term |
|---|---|---|---|
| Bilateral peripapillary chorioretinal atrophy, tongue-shaped/helicoid, radiating from optic disc | Clinical sign (imaging/fundoscopic) | Bilateral; slowly **progressive**; extends centrifugally toward periphery and centripetally toward macula | `HP:0007950 (Peripapillary chorioretinal atrophy)`; `HP:0000533 (Chorioretinal atrophy)` |
| Chorioretinal degeneration/dystrophy | Clinical sign | Progressive | `HP:0001135 (Chorioretinal dystrophy)` |
| Central vision loss (when macula involved) | Symptom | Can be rapid once atrophy reaches macula; one LOVD case lost central vision in both eyes within 1 year of macular extension | `HP:0001123 (Visual field defect)` (also central scotoma — term not looked up) |
| Visual field defects / scotomata | Symptom/functional | Correspond to atrophic strips | `HP:0001123 (Visual field defect)` |
| Myopia, often with astigmatism | Clinical sign (refractive) | "Usually there is a combined myopia and astigmatism" (1981 Northern Iceland series) | `HP:0000545 (Myopia)`; `HP:0000483 (Astigmatism)` |
| Congenital anterior polar cataract | Clinical sign | Present in **~25%** of affected individuals (OMIM-derived, citing Jonasson et al.) | `HP:0000518 (Cataract)` |
| Retinal detachment | Clinical sign/complication | Reported association (EyeWiki; secondary sources — full text not retrieved) | `HP:0000541 (Retinal detachment)` |

**Onset, severity, progression:** Sveinsson's original 1939 series described patients aged **4–25 years**, implying childhood recognition in some. A 1981 Northern Iceland study of **38 patients** found the atrophy bilateral, radiating from the disc, and **slowly progressive**. Severity is **variable** — central vision is preserved until the macula is affected, at which point loss can be rapid. **A systematic age-at-onset distribution and a quantitative natural-history/progression-rate study were not retrieved this session.**

**Quality-of-life impact:** Not quantified in retrieved sources (no EQ-5D/SF-36/PROMIS data). Impact is driven by the degree and laterality of visual-field loss and whether the macula is involved (central acuity loss → reading/driving disability). **Data gap.**

---

## 4. Genetic / Molecular Information

**Causal gene:** `TEAD1 (HGNC:11714)` — TEA domain transcription factor 1 (also known historically as TEF-1, TCF-13, NTEF-1), chromosome **11p15.3**. OMIM gene 189967 (not directly verified this session).

**Pathogenic variants:**
- **p.Tyr421His (Y421H; c.1261T>C)** — the Icelandic founder mutation; **missense**; classified pathogenic (co-segregates with disease in a large pedigree, absent from 502 controls; PMID 15016762).
- **p.Tyr421Asn (c.1261T>A)** — missense at the same codon, Serbian/Bosnian family (PMID 33864784).
- **p.Ala200Val (c.599C>T)** — missense, **variant of uncertain significance (VUS)** per the reporting authors (PMID 40984966).
- A T1261 (codon-421 region) mutation was also identified in the US/three-generation family studied by Tosi et al. 2009 (PMID 19410955).

**Variant classification (ACMG/AMP):** Y421H functions as a classic pathogenic founder allele; p.Ala200Val is explicitly a VUS. **ClinVar/VarSome records were not directly queried this session**; classifications above are from the primary reports.

**Allele frequency:** The founder Y421H mutation is specific to the Icelandic pedigree and not seen in 502 controls (PMID 15016762); population-database (gnomAD) frequencies were **not retrieved this session** — expected to be absent/private.

**Somatic vs germline:** **Germline**, heterozygous.

**Functional consequence — the key molecular finding.** Residue Tyr421 lies in a **conserved C-terminal region of TEAD1 that forms the binding interface for the transcriptional coactivators YAP/TAZ** (and was proposed by Fossdal as a "potential binding site for YAP65"). Functional studies show the mutation **disrupts the YAP/TAZ–TEAD1 interaction**:
- Kitagawa M. (*Biochem Biophys Res Commun* 2007;361(4):1022–1026, **PMID 17689488**): the mouse ortholog **Y410H** (equivalent to human Y421H) **loses interaction with YAP and TAZ but not with Vgl-1/-2/-3** (VGLL cofactors).
- Landin Malt A et al. (*PLoS One* 2012;7(9):e45498, **PMID 23029054**): Y421H strongly reduces YAP interaction and transcriptional activation (the paper's broader theme is TEAD1 and apoptotic resistance via Livin).
- Bokhovchuk F et al. (*FEBS Journal* 2019;286(12):2381–2398, **PMID 30903741**, DOI 10.1111/febs.14817): the Tyr421His mutation **destabilizes YAP/TAZ:TEAD binding by ~3 kcal·mol⁻¹**; the crystal structure of YAP bound to mutant TEAD1 shows the substituted histidine adopting **multiple conformations at the interface, disrupting hydrogen bonds and van der Waals contacts** (structures deposited as **PDB 6HIL** [YAP:mutant TEAD1] and **PDB 6HIK** [equivalent TEAD4 mutant]).

The functional consequence is best described as a **loss of YAP/TAZ-dependent transcriptional co-activation** (loss of function for the YAP/TAZ-TEAD axis). Some work (abstracts/grant records) has proposed a possible **dominant-negative** action of the mutant when co-expressed with YAP/TAZ; this is less firmly established than the binding-disruption finding.

**Modifier genes, epigenetics, chromosomal abnormalities:** None reported for this disease (no records retrieved). The disease is a point mutation; no structural/chromosomal rearrangement is involved.

---

## 5. Environmental Information

No environmental, lifestyle, or infectious etiology applies to the inherited disease (it is Mendelian). The single relevant **non-genetic** factor is **iatrogenic/pharmacologic**: the small-molecule **YAP/TEAD palmitoylation-pocket inhibitor VT3989** produced an acquired HPCD-like peripapillary RPE atrophy (Kozek LK et al. 2026, **PMID 41343191**). This establishes that pharmacologic suppression of the same pathway recapitulates the phenotype but is not a cause of the hereditary disease. No toxin, radiation, pollution, occupational, dietary, or infectious trigger is implicated (no records retrieved).

---

## 6. Mechanism / Pathophysiology

### Causal chain (initiating lesion → clinical manifestation)

1. **Germline heterozygous TEAD1 missense mutation (p.Tyr421His)** alters a conserved C-terminal residue at the YAP/TAZ-binding interface of the TEAD1 transcription factor (**demonstrated** — PMID 15016762; PMID 30903741).
2. This **leads to** loss/weakening of the **YAP/TAZ:TEAD1 protein–protein interaction** (destabilization ~3 kcal/mol; histidine disrupts interface contacts) (**demonstrated structurally and biochemically** — PMID 30903741, PMID 17689488, PMID 23029054).
3. Reduced YAP/TAZ:TEAD1 binding **results in** decreased **TEAD1-dependent (Hippo-pathway effector) transcriptional co-activation** of target genes in ocular tissue (**demonstrated in reporter assays**; mechanism of in-vivo target dysregulation **inferred**).
4. **Branch — proposed primary tissue (choroid):** TEAD1 and its cofactors **YAP65 and FOXA2 are expressed in the choroid**; imaging indicates the **choroid is affected before the RPE**, so the authors propose the lesion **originates in the choroid**, with RPE and photoreceptor loss **secondary** to choroidal degeneration (Tosi J et al., *Ophthalmology* 2009;116(5):971–980, **PMID 19410955**, PMCID PMC2717946). (**Proposed**, not settled.)
5. **Branch — reduced cell proliferation/survival:** loss of YAP/TEAD transcriptional output **leads to** impaired proliferation/survival of affected ocular cells (consistent with TEAD1's role in `GO:0008283 (cell population proliferation)` and `GO:0006915 (apoptotic process)` regulation via the Hippo pathway; **inferred** for the eye, supported by the VT3989 phenocopy — PMID 41343191).
6. Progressive atrophy **results in** loss of **choriocapillaris/choroid, RPE, and photoreceptor outer segments**, histologically confirmed in advanced lesions (**demonstrated** — Jonasson F et al. 2007, **PMID 17339054**; earliest changes at the photoreceptor outer-segment/RPE junction, **PMID 17683515**).
7. Centrifugal and centripetal spread of atrophic strips from the optic disc **leads to** the **helicoid fundus lesions, visual-field defects, and—on macular involvement—central vision loss** (clinical manifestation).

### Supporting detail
- **Molecular pathway:** Hippo signaling — `GO:0035329 (hippo signaling)`. TEAD1 is the nuclear DNA-binding transcription factor that partners with the coactivators YAP (YAP1) and TAZ (WWTR1); the mutation severs this partnership. Relevant molecular functions: `GO:0003713 (transcription coactivator activity)` (the YAP/TAZ side) and `GO:0006357 (regulation of transcription by RNA polymerase II)`.
- **Cellular processes:** regulation of `GO:0008283 (cell population proliferation)` and `GO:0006915 (apoptotic process)`.
- **Protein dysfunction:** loss-of-interaction (interface disruption), not misfolding or aggregation; TEAD1 itself still folds and binds DNA but can no longer be co-activated by YAP/TAZ (PMID 30903741).
- **Subcellular compartment:** `GO:0005634 (nucleus)` — the site of the YAP/TAZ–TEAD transcriptional complex.
- **Cell types / tissues (see §7):** choroid, RPE (`CL:0002586 (retinal pigment epithelial cell)`), photoreceptors (`CL:0000210 (photoreceptor cell)`).
- **Molecular profiling (transcriptomics/proteomics/metabolomics/single-cell/spatial):** No disease-specific omics datasets (GEO, PRIDE, etc.) were retrieved; none appear to exist for this ultra-rare disease. **Data gap.**

---

## 7. Anatomical Structures Affected

- **Body system:** Visual/ocular system (sensory organ — eye).
- **Primary structures:** The **choroid** (`UBERON:0001776 (optic choroid)` — the term's exact synonym is "choroid") — proposed as the primary site (PMID 19410955); the **retinal pigment epithelium** (`UBERON:0001782 (pigmented layer of retina)`; cell: `CL:0002586 (retinal pigment epithelial cell)`); and **photoreceptors** (`CL:0000210 (photoreceptor cell)`; rods `CL:0000604 (retinal rod cell)`, cones `CL:0000573 (retinal cone cell)`).
- **Localization:** Lesions originate at and radiate from the **optic disc** (`UBERON:0001783 (optic disc)`) across the posterior and peripheral **ocular fundus** (`UBERON:0003951 (ocular fundus)`); the macula becomes involved late. Histology of advanced lesions shows loss of sensory retina, RPE, choriocapillaris, and choroid; the mildest/earliest changes are at the photoreceptor outer-segment/RPE junction (PMID 17339054; PMID 17683515).
- **Secondary involvement:** Lens — congenital **anterior polar cataract** in ~25% (OMIM-derived, citing Jonasson).
- **Lateralization:** **Bilateral** (and broadly symmetric), a defining feature (MedGen C1862382; PMID 15016762).

---

## 8. Temporal Development

- **Onset:** Congenital/childhood recognition is reported (Sveinsson's original patients were 4–25 years; congenital anterior polar cataract in ~25%). The chorioretinal lesions are thought to be present early and enlarge over life. Onset pattern: **chronic, insidious, slowly progressive**.
- **Progression:** **Slowly progressive**, bilateral, with centrifugal (toward periphery) and centripetal (toward macula) extension of atrophic strips (1981 Northern Iceland series of 38 patients). Central acuity is retained until the macula is reached, after which decline can be **rapid** (an LOVD case lost central vision bilaterally within 1 year of macular extension).
- **Disease course:** Lifelong, chronic, progressive; **no remission** reported. No spontaneous or treatment-induced remission is described.
- **Critical period / window for intervention:** None established (no disease-modifying therapy exists). **Data gap.**

A formal natural-history/staging study with quantified progression rates was **not retrieved** this session.

---

## 9. Inheritance and Population

- **Inheritance:** **Autosomal dominant** (`HP:0000006 (Autosomal dominant inheritance)`); heterozygous TEAD1 mutation (PMID 15016762; Disease Ontology DOID:0111228).
- **Penetrance / expressivity:** High penetrance within the Icelandic founder pedigree (co-segregation supporting LOD 18.9). **Quantitative penetrance and expressivity figures were not retrieved**; expressivity appears variable (severity and macular involvement differ between individuals).
- **Founder effect:** Pronounced — the Icelandic Y421H allele traces to a **large founder pedigree**, with affected individuals sharing a defined ~593 kb segment (PMID 15016762).
- **Epidemiology:** Estimated prevalence ~**100 cases** (Orphanet figure, as mirrored by the Helmholtz PhenoDis database; **not confirmed against Orphanet directly this session**). Essentially an **Icelandic** disease historically, with rare non-Icelandic families subsequently reported (Serbia/Bosnia — PMID 33864784; Puerto Rico — PMID 40984966; India — PMID 42249862).
- **Incidence, sex ratio, age distribution, carrier frequency, consanguinity, anticipation, germline mosaicism:** **No reliable data retrieved.** Anticipation is not expected (point mutation, not a repeat expansion). As an autosomal dominant disease, sex ratio is expected ~1:1 but this was not confirmed in retrieved sources.

---

## 10. Diagnostics

- **Clinical/ophthalmic examination:** Diagnosis is primarily clinical, by **fundoscopy/fundus photography** showing the pathognomonic bilateral tongue-shaped (helicoid) chorioretinal atrophic strips radiating from the optic disc.
- **Imaging:**
  - **Fluorescein angiography** — delineates atrophic/hypofluorescent strips.
  - **Fundus autofluorescence** — used to show choroidal involvement preceding RPE change (PMID 19410955).
  - **Optical coherence tomography (OCT) / enhanced OCT** — mildest changes localize to the photoreceptor outer-segment/RPE junction (PMID 17683515).
- **Functional tests:** **Microperimetry** and **multifocal ERG (mfERG)** demonstrate corresponding functional deficits (PMID 17683515); visual field (perimetry) maps scotomata.
- **Histopathology (reference finding, not routine):** Loss of sensory retina, RPE, choriocapillaris, and choroid in advanced areas; earliest change at photoreceptor outer segments (first histopathology report, Jonasson et al. 2007, PMID 17339054).
- **Genetic testing:** Confirmatory. Approaches: **single-gene (TEAD1) sequencing** or targeted analysis of the known codon-421 variants in appropriate families; **gene-panel** (inherited retinal dystrophy panels including TEAD1) or **whole-exome/whole-genome sequencing** for novel/unexplained cases (several recent diagnoses were made by sequencing — PMID 33864784, 40984966, 42249862). Cascade testing within families is appropriate given autosomal dominant inheritance. (GTR/ClinVar panel specifics were **not directly queried** this session.)
- **Differential diagnosis (to rule out):** Other peripapillary/radial chorioretinal atrophies and dystrophies, including central areolar choroidal dystrophy, paravenous retinochoroidal atrophy (`HP:0007903`), choroideremia, gyrate atrophy, and myopic peripapillary atrophy. Distinguishing feature of SCRA: bilateral, symmetric, tongue-shaped strips emanating specifically from the optic disc, plus family history and TEAD1 genotype. (Full differential detail not retrieved; EyeWiki page blocked.)
- **Screening:** No population newborn/carrier screening program exists; family-based cascade genetic testing is the relevant approach. Omics-based diagnostics are not used.

---

## 11. Outcome / Prognosis

- **Vision prognosis:** Peripheral/paracentral visual-field loss corresponding to atrophic strips; **central visual acuity is preserved until the macula is involved**, after which significant central vision loss occurs (can progress within ~1 year of macular extension in some cases). Prognosis is therefore driven by whether and when the macula is reached.
- **Survival/mortality:** This is an **isolated ocular disease with no effect on life expectancy or mortality** (no systemic involvement reported). No survival statistics apply.
- **Morbidity:** Visual disability (field loss, and central acuity loss when macular); potential complication of **retinal detachment** (reported association). Cataract (~25%, congenital anterior polar) contributes to visual morbidity.
- **Prognostic factors:** Degree of peripapillary atrophy and proximity of atrophy to the fovea; macular involvement is the key adverse prognostic factor. No molecular prognostic biomarkers reported.
- **Quality-of-life / disability instruments:** No disease-specific QoL data retrieved (data gap).

---

## 12. Treatment

**No disease-modifying or curative treatment exists for SCRA** (no therapy was identified in retrieved sources). Management is **supportive/ophthalmologic**:
- Correction of refractive error (myopia/astigmatism); management of **cataract** (surgery where visually significant).
- Monitoring for and surgical repair of **retinal detachment** if it occurs.
- Low-vision rehabilitation for field/acuity loss.
- Genetic counseling (see §13).

**Pharmacotherapy / advanced therapeutics (gene therapy, cell therapy, RNA-based, targeted, immunotherapy):** None established; no approved drugs, no completed/registered interventional trials were retrieved. Because the mechanism is **loss of YAP/TAZ–TEAD1 transcriptional activity**, pharmacologic YAP/TEAD *inhibitors* would be expected to worsen, not help — indeed VT3989 (a YAP/TEAD inhibitor) *caused* an HPCD-like atrophy (PMID 41343191), underscoring that the therapeutic logic would need to *restore*, not suppress, YAP/TEAD function. No such agent is in clinical use.

**Ontology terms (NCIT):** NCIT clinical-intervention terms were **not looked up** this session, so none are assigned here (per instructions, I do not guess ontology IDs). The only concrete chemical entity relevant to mechanism is the investigational inhibitor **VT3989** and the related photosensitizer **verteporfin** (a YAP–TEAD disruptor used experimentally) — CHEBI IDs were **not retrieved**, so none are assigned.

---

## 13. Prevention

- **Primary prevention:** Not possible for this germline Mendelian disease. The one actionable "prevention" is **avoiding iatrogenic phenocopy** — clinicians should be aware that systemic YAP/TEAD inhibitors can induce peripapillary chorioretinal atrophy (PMID 41343191).
- **Secondary prevention / early detection:** Regular ophthalmic surveillance (fundus, OCT, visual fields) in known mutation carriers to detect macular approach and treat complications (cataract, retinal detachment) early.
- **Genetic prevention / reproductive options:** **Genetic counseling** for affected families (50% transmission risk per offspring, autosomal dominant). **Cascade genetic testing**, and—where desired—**preimplantation genetic testing (PGT)** or **prenatal diagnosis** are theoretically available once the familial TEAD1 variant is known. (ACMG/ACOG-specific guidance for this disease was not retrieved.)
- **Immunization / public health / environmental interventions:** Not applicable (non-infectious, non-environmental).

---

## 14. Other Species / Natural Disease

- **Taxonomy:** Human disease — `NCBITaxon:9606 (Homo sapiens)`.
- **Orthologous gene:** Mouse *Tead1* (`NCBITaxon:10090 (Mus musculus)`); the disease-equivalent residue in mouse is **Y410H** (human Y421H) and recapitulates the loss of YAP/TAZ binding in vitro (Kitagawa 2007, PMID 17689488). (NCBI Gene IDs were not separately retrieved.)
- **Naturally occurring disease in animals:** **None retrieved** — no OMIA entry or spontaneous veterinary counterpart of SCRA was found this session; this appears to be a human-only described disease.
- **Comparative biology / conservation:** TEAD1 and the Hippo/YAP–TAZ pathway are **highly evolutionarily conserved** across metazoans; the YAP/TAZ-binding C-terminal region of TEAD is conserved (the basis for modeling the human mutation in mouse). Zoonotic/cross-species transmission is **not applicable** (genetic disease).

---

## 15. Model Organisms

- **Mouse (*Mus musculus*, `NCBITaxon:10090`):**
  - **Global *Tead1* knockout is embryonic lethal** (~E11.5 from myocardial hypoplasia in one report; E9.5–E10.5 in another), reflecting TEAD1's essential role in cardiomyocyte proliferation — this limits its use as an *eye-disease* model and means the null does not model the dominant human missense allele (multiple mouse-development studies retrieved via web search; exact timepoints should be confirmed against full texts, e.g. PMC5735023, PMC6392249). *Tead1;Tead2* double knockout fails heart-tube formation by E8.5.
  - **Conditional/floxed and tissue-specific alleles** exist (cardiomyocyte- and vascular-specific deletions cause cardiomyopathy/vascular hypoplasia), developed to bypass early lethality — again heart-focused, not retina-focused.
  - **Mutation-specific in vitro/cell models:** the human Y421H and mouse Y410H mutants have been characterized in cell/biochemical and structural systems (PMID 17689488; PMID 23029054; PMID 30903741, including crystal structures PDB 6HIL/6HIK).
- **Phenotype recapitulation:** No mouse model is reported to **reproduce the ocular helicoid chorioretinal atrophy phenotype**; existing *Tead1* mouse work models cardiac/developmental roles, and the mutation's ocular consequence has been studied mainly at the **molecular/structural and cell-biological** level, not in a whole-animal retinal model. This is a significant **model gap**.
- **Other systems:** RPE cell-based assays have been used to study the mutation's effect on proliferation/transcription (reported in grant/abstract records). No zebrafish, Drosophila, or organoid/iPSC SCRA model was retrieved.
- **Resources:** MGI (mouse *Tead1*), IMPC/KOMP (a *Tead1* knockout-first allele noted as **not a complete null**) — referenced in retrieved literature but not directly queried this session.

---

## Evidence Summary (key citations, all retrieved this session)

| PMID / ID | Citation | Evidence type | Key contribution |
|---|---|---|---|
| **15016762** | Fossdal R et al. *Hum Mol Genet* 2004;13(9):975–981. DOI 10.1093/hmg/ddh106 | Human genetics | Mapped to 11p15 (LOD 18.9, 593 kb); identified TEAD1 **Y421H** founder mutation |
| **30903741** | Bokhovchuk F et al. *FEBS J* 2019;286(12):2381–2398. DOI 10.1111/febs.14817 | Structural/biochemical | Y421H disrupts YAP/TAZ:TEAD1 binding (~3 kcal/mol); PDB 6HIL/6HIK |
| **17689488** | Kitagawa M. *Biochem Biophys Res Commun* 2007;361(4):1022–1026 | In vitro (mouse ortholog) | Y410H loses YAP/TAZ binding, retains VGLL binding |
| **23029054** | Landin Malt A et al. *PLoS One* 2012;7(9):e45498 | In vitro | Y421H reduces YAP interaction/transcription |
| **19410955** | Tosi J et al. *Ophthalmology* 2009;116(5):971–980. PMC2717946 | Human clinical + molecular | Choroid affected before RPE; TEAD1/YAP65/FOXA2 in choroid |
| **17339054** | Jonasson F et al. *Ophthalmology* 2007;114(8):1541–1546 | Human histopathology | First histopathology; loss of retina/RPE/choriocapillaris/choroid |
| **17683515** | Jonasson F et al. *Acta Ophthalmol Scand* 2007;85(8):862–867 | Human clinical/imaging | Earliest changes at photoreceptor OS/RPE junction (OCT, mfERG) |
| **33864784** | Grubisa I et al. *Exp Eye Res* 2021;207:108575 | Human genetics | p.Tyr421Asn in Serbian/Bosnian family |
| **40984966** | Murati Calderon RA et al. *Cureus* 2025;17(8):e90588 | Human genetics | p.Ala200Val VUS |
| **41343191** | Kozek LK et al. *JAMA Ophthalmol* 2026;144(1):99–103. PMC12679425 | Human clinical | YAP/TEAD inhibitor (VT3989) causes HPCD-like atrophy (phenocopy) |
| **42249862** | Sharma M et al. *Ophthalmol Retina* 2026 (ahead of print) | Human genetics | Novel TEAD1 mutation (abstract not retrieved) |
| **26091538** | Schrauwen I et al. *IOVS* 2015;56(6):3896–3904 | Human genetics | *De novo* TEAD1 → Aicardi syndrome (**different disease** — disambiguation) |

**Ontology terms used (all looked up this session via EBI OLS4):** `MONDO:0007176`, `HGNC:11714`, `HP:0000533`, `HP:0007950`, `HP:0001135`, `HP:0001123`, `HP:0000518`, `HP:0000545`, `HP:0000483`, `HP:0000541`, `HP:0000006`, `UBERON:0001776`, `UBERON:0001782`, `UBERON:0001783`, `UBERON:0003951`, `CL:0002586`, `CL:0000210`, `CL:0000604`, `CL:0000573`, `GO:0035329`, `GO:0003713`, `GO:0006357`, `GO:0006915`, `GO:0008283`, `GO:0005634`, `NCBITaxon:9606`, `NCBITaxon:10090`, `DOID:0111228`.

**Principal data gaps (not retrievable this session):** full OMIM 108985 text (HTTP 403), Orphanet/GARD records (proxy/bot-block — ORPHA:86813 and ~100-case prevalence are secondary-source, unconfirmed), quantitative penetrance/expressivity, formal natural-history/progression rates, sex ratio and age-distribution epidemiology, QoL instruments, ClinVar/gnomAD variant records, disease-specific omics datasets, NCIT/CHEBI term IDs, and any validated animal model of the ocular phenotype. No CHEBI or NCIT identifiers are assigned because they were not looked up.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 18 |
| Resolved | 18 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 18 |
| On topic | 15 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 30 |
| Resolved | 27 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 22 |
| Terms named correctly | 22 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:0111228` (4 mentions)
- `ORPHA:86813` (2 mentions)

27 of 30 terms resolved to a current term; the rest could not be looked up either way.