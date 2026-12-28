---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-28T04:35:11.898587'
end_time: '2026-12-28T04:39:08.050404'
duration_seconds: 236.15
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: De Sanctis-Cacchione Syndrome
  mondo_id: MONDO:0010217
  category: Mendelian
  causal_genes: ERCC6
  omim_id: OMIM:278800
  synonyms: De Sanctis Cacchione Syndrome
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
  num_turns: 17
  total_cost_usd: 0.9517702600000002
  session_id: 1353a456-994a-4b64-b445-e463ac7d275b
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 83
  retrieval_calls: 81
  assistant_text_blocks: 2
citation_count: 13
reference_validation:
  total_references: 21
  verified: 21
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 4
  quotes_valid: 1
  quotes_unsupported: 3
  unsupported_quote_references:
  - PMID:1372469
  - PMID:2168777
  relevance_assessed: 21
  on_topic: 11
  off_topic: 1
  off_topic_references:
  - PMID:2168777
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 59
  verified: 55
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 51
  labels_matching: 51
  not_configured: 3
  not_configured_terms:
  - ORPHA:1569
  - DOID:0112158
  - OMIM:278800
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** De Sanctis-Cacchione Syndrome
- **MONDO ID:** MONDO:0010217 (if available)
- **Causal gene(s):** ERCC6
- **OMIM:** OMIM:278800
- **Synonyms:** De Sanctis Cacchione Syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **De Sanctis-Cacchione Syndrome** covering all of the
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

I've pulled the OMIM record and a PubMed result list. Next I'm getting the key abstracts and looking up ontology IDs.

**Scope note:** The template names MONDO:0010217 (de Sanctis-Cacchione syndrome), OMIM #278800 and the gene **ERCC6**. I followed those identifiers. The MONDO ID and label were confirmed in EBI OLS4. OMIM's own entry says the de Sanctis-Cacchione syndrome (DSC) phenotype "can be displayed by patients with any of several different forms of xeroderma pigmentosum", and is most common in XP complementation group A (XPA). So this report treats **ERCC6 (CSB)-associated DSC** as the target and mentions the other XP genes only for context and differential diagnosis.

**Sources I could not reach:** PubMed article pages (cookie wall), GeneReviews NBK1397 (reCAPTCHA), the Atlas of Genetics and Oncology (HTTP 403) and Orphanet were all blocked or not retrieved. Abstract text came through Europe PMC as paraphrase only, so this report has very few verbatim abstract quotes. Where a quote appears, it comes from OMIM or a search-result snippet, and the source is named.

# De Sanctis-Cacchione Syndrome (ERCC6-associated): Research Report

## 1. Disease Information

**Overview.** De Sanctis and Cacchione (1932) described "xerodermic idiocy". Their patients had xeroderma pigmentosum, mental deficiency, progressive neurologic deterioration, dwarfism and gonadal hypoplasia (OMIM #278800, mirror: https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/omim/278800).

OMIM uses a number sign for the entry because the clinical picture occurs across several XP complementation groups. It adds: "De Sanctis-Cacchione syndrome has also been associated with mutation in the ERCC6 gene (609413); mutations in the same gene have been found to cause Cockayne syndrome type B (CSB; 133540)." The OMIM phenotype–gene table gives the ERCC6 link as provisional ("?De Sanctis-Cacchione syndrome", 10q11.23, mapping key 3, autosomal recessive).

**Identifiers**

| Resource | ID | Status |
|---|---|---|
| MONDO | MONDO:0010217 (de Sanctis-Cacchione syndrome) | Confirmed in OLS4 |
| OMIM | #278800 | Confirmed |
| Orphanet | ORPHA:1569 | From the OMIM cross-reference |
| Disease Ontology | DOID:0112158 | Seen in search-result snippets of the OMIM page |
| ICD-10 / ICD-11 / MeSH | — | Not retrieved; I found no dedicated MeSH heading |
| Gene | ERCC6, HGNC:3438 (ERCC6), MIM 609413 | HGNC ID confirmed in OLS4 |

Related MONDO terms: MONDO:0019600 (xeroderma pigmentosum), MONDO:0019570 (Cockayne syndrome type 2), MONDO:0100506 (Cockayne spectrum with or without cerebrooculofacioskeletal syndrome).

**Synonyms:** De Sanctis Cacchione syndrome; DeSanctis–Cacchione syndrome; xerodermic idiocy ("L'idiozia xerodermica"); xeroderma pigmentosum with neurological complications (PMID 14246158).

**Evidence base:** Everything here is aggregated case reports and small series. There are no EHR cohorts or registries.

## 2. Etiology

- **Causal factor (ERCC6 form).** Colella et al. (2000) found biallelic ERCC6 loss of function in the Greenhaw et al. (1992) sibship (PMID 10767341; PMID 1372469). Both siblings were homozygous for a nonsense mutation (c.2282C>T, p.Arg735Ter), carried in cis with a silent c.2830C>T change. The same mutation was found in a patient with classic Cockayne syndrome (abstract snippets at https://acnpsearch.tweb-dev.unibo.it/singlejournalindex/72179735 and https://iris.cnr.it/handle/20.500.14243/232850).
- **Other causes of the DSC phenotype (heterogeneity).** XPA is the most common cause per OMIM. A novel XPC variant (c.547A>T) was reported in a Colombian boy with DSC (PMID 28255305). Mutations in XPD (ERCC2) are also mentioned in a secondary source (Atlas of Genetics & Oncology, search snippet only).
- **Environmental modifier.** UV exposure drives the skin phenotype, because the cells have defective repair of UV photoproducts (Section 6).
- **Genetic risk factors:** Parental consanguinity was present in the ERCC6 family (Hispanic sibs born to consanguineous parents; PMID 1372469, via OMIM).
- **Protective factors:** No genetic protective factors are known. UV avoidance protects the skin (inferred from XP biology; no DSC-specific trial).
- **Gene–environment interaction:** Biallelic loss of repair combined with solar UV leads to skin lesions. The neurological decline is not UV-driven, because neurons are shielded from UV; it is thought to come from endogenous DNA damage (Robbins et al. 1974, PMID 4811796, via OMIM).
- **Not found:** CTD, GWAS and ClinGen have no DSC-specific data.

## 3. Phenotypes

Sources: the OMIM clinical synopsis (retrieved only as a model summary of the page section), the OMIM text, and case reports.

| Phenotype | HPO | Onset / course | Evidence |
|---|---|---|---|
| Cutaneous photosensitivity | HP:0000992 (Cutaneous photosensitivity) | Infancy/childhood | OMIM; PMID 1372469 |
| Freckling / hyperpigmented macules | HP:0001480 (Freckling) | Childhood, progressive | OMIM synopsis |
| Telangiectasia | HP:0001009 (Telangiectasia) | Childhood | OMIM synopsis |
| Intellectual disability | HP:0001249 (Intellectual disability) | Childhood, progressive | De Sanctis & Cacchione 1932; OMIM |
| Developmental regression | HP:0002376 (Developmental regression) | Progressive | OMIM synopsis |
| Short stature / dwarfism | HP:0004322 (Short stature) | Childhood | OMIM |
| Hypogonadism | HP:0000135 (Hypogonadism) | Puberty | OMIM; Kraemer 1987 |
| Sensorineural hearing impairment | HP:0000407 (Sensorineural hearing impairment) | Progressive | OMIM; PMID 3545087; PMID 38099122 |
| Peripheral neuropathy / areflexia | HP:0009830 (Peripheral neuropathy); HP:0001284 (Areflexia) | Slowly progressive | PMID 2168777; PMID 3545087 |
| Choreoathetosis | HP:0001266 (Choreoathetosis) | Variable | Reed et al. 1965 (PMID 14246158) |
| Ataxia | HP:0001251 (Ataxia) | Variable | PMID 24803908 (title) |
| Spasticity / hypertonic lower limbs | HP:0001257 (Spasticity) | Progressive | OMIM synopsis |
| Cerebral atrophy | HP:0002059 (Cerebral atrophy) | Progressive | OMIM |
| Olivopontocerebellar atrophy | HP:0002542 (Olivopontocerebellar atrophy) | Found at autopsy | Yano 1950 (PMID 14813341); Reed 1969 (PMID 5818379) |
| Leukodystrophy (diffuse, on MRI) | HP:0002415 (Leukodystrophy) | — | OMIM synopsis (ERCC6 family) |
| Ventriculomegaly | HP:0002119 (Ventriculomegaly) | — | OMIM synopsis |
| Optic atrophy | HP:0000648 (Optic atrophy) | — | OMIM synopsis |
| Conjunctival erythema / conjunctivitis | HP:0000509 (Conjunctivitis) | — | OMIM synopsis |
| Seizures | HP:0001250 (Seizure) | Rare (1 patient) | OMIM synopsis |
| Talipes equinovarus | HP:0001762 (Talipes equinovarus) | — | OMIM synopsis |
| Coxa valga | HP:0002673 (Coxa valga) | — | OMIM synopsis |
| Cutaneous SCC / BCC | HP:0006739 (Squamous cell carcinoma of the skin); HP:0002671 (Basal cell carcinoma) | Childhood | PMID 28491977; PMID 38099122; PMID 28255305 (mostly non-ERCC6 DSC) |
| Microcephaly | HP:0000252 (Microcephaly) | — | Typical of the CS/XP-neuro spectrum; no DSC-specific frequency retrieved |
| Photophobia | HP:0000613 (Photophobia) | — | XP ocular feature; no DSC-specific frequency retrieved |

Inheritance: HP:0000007 (Autosomal recessive inheritance).

**Frequencies.** There is no frequency data specific to ERCC6-DSC; only one family has been characterised molecularly. In the broader XP literature, Kraemer et al. reviewed 830 published cases and found neurologic abnormalities in 18%, skin cancer in 45% and ocular abnormalities in 40% (PMID 3545087).

**ERCC6-specific note.** In the ERCC6 family, the CNS changes were "much more striking" than usual and the skin changes "less striking than usual in XP" (OMIM summary of PMID 1372469).

**Quality of life:** No EQ-5D, SF-36 or similar data were found.

## 4. Genetic/Molecular Information

- **Gene:** ERCC6 (HGNC:3438), encoding the CSB protein, at 10q11.23 (MIM 609413).
- **Variant:** OMIM allele 609413.0002, c.2282C>T, p.Arg735Ter (R735X), a nonsense variant. It was homozygous in the affected sibs and sits in cis with silent c.2830C>T. Expected consequence is loss of function (truncation). The identical genotype gave classic Cockayne syndrome in another patient. The authors concluded there is no simple genotype–phenotype relationship (PMID 10767341).
- **Classification, allele frequency, ClinVar/gnomAD:** Not retrieved.
- **Origin:** Germline.
- **Complementation:** By cell fusion, the patients were assigned to CS complementation group B (Itoh et al. 1996, PMID 8566949). Their fibroblasts showed increased UV sensitivity, normal DNA-excision repair, and failure of RNA synthesis to recover, described as "a biochemical profile consistent with Cockayne syndrome (133540) and not consistent with XP" (OMIM, citing PMID 1372469).
- **Modifier genes:** These are implied, because the same allele gave CS in one patient and DSC in others, but none has been identified (PMID 10767341).
- **Epigenetic and chromosomal findings:** None reported.

## 5. Environmental Information

- **UV radiation** is the environmental factor for the skin, eye and cancer phenotypes. A ChEBI or other ontology term for "UV light" was not looked up.
- **Lifestyle factors and infectious agents:** Not applicable or not reported.

## 6. Mechanism / Pathophysiology

**Causal chain (ERCC6 form)**

1. Biallelic germline ERCC6 nonsense mutation (p.Arg735Ter) **leads to** a truncated or absent CSB protein (PMID 10767341). Loss of function is inferred from the variant type.
2. Absence of CSB **results in** failure of transcription-coupled nucleotide-excision repair, GO:0006283 (transcription-coupled nucleotide-excision repair). CSB is "the first protein recruited to RNA polymerase II (RNA pol II) stalled at bulky DNA lesions"; stalled polymerases activate CSA "in a CSB-dependent manner", which leads to ubiquitination and TFIIH recruitment via UVSSA (review sources: https://pmc.ncbi.nlm.nih.gov/articles/PMC7250278/, https://www.nature.com/articles/s41580-019-0169-4).
3. Failed repair of transcription-blocking lesions **leads to** persistent RNA polymerase II stalling and failure to resume RNA synthesis after UV. This was shown in the patients' fibroblasts (PMID 1372469) and in Csb mice (PMID 9150142).
4. The mechanism then branches:
   - **4a. Skin and eye (UV-dependent).** Unrepaired UV photoproducts in keratinocytes and melanocytes **lead to** photosensitivity, pigmentary change and, in XP-type DSC, skin cancer. For ERCC6 the cancer link is inferred from mice: Csb mice show "increased susceptibility to skin cancer" (PMID 9150142).
   - **4b. Nervous system (UV-independent).** Endogenous, possibly oxidative, transcription-blocking damage in post-mitotic neurons **leads to** neuronal death. "CSB is also required for the relief of oxidative stress" (review snippet), and neurons may die faster when DNA repair is defective (Robbins 1974, PMID 4811796). This step is inferred, not demonstrated in DSC tissue.
5. Neuronal loss and dysmyelination **result in** cerebral and olivopontocerebellar atrophy, leukodystrophy, peripheral neuronopathy with loss of unmyelinated axons (PMID 2168777, in XPA-DSC), deafness and cognitive regression.
6. Growth and gonadal failure (dwarfism, hypogonadism) follow by an undetermined mechanism. CSB's role in transcription regulation is proposed but not proven.

**Detail**

- **GO terms:** GO:0006283 (transcription-coupled nucleotide-excision repair); GO:0006289 (nucleotide-excision repair); GO:0009411 (response to UV); GO:0140658 (ATP-dependent chromatin remodeler activity), which fits CSB as a SWI/SNF-family ATPase (inferred annotation).
- **Cell types:** CL:0000540 (neuron); CL:0000121 (Purkinje cell), suggested from the cerebellar atrophy (inferred); CL:0000128 (oligodendrocyte), suggested from the leukodystrophy (inferred); CL:0000312 (keratinocyte); CL:0000148 (melanocyte); CL:0000057 (fibroblast), the diagnostic cell type.
- **Immune, metabolic and omics findings:** None specific to DSC were found. One historical report described heat-labile G6PD in DSC fibroblasts (PMID 7305444, title only); its significance is unclear.

## 7. Anatomical Structures Affected

- **Primary organs:** UBERON:0002097 (skin of body); UBERON:0000955 (brain); UBERON:0002037 (cerebellum); UBERON:0000010 (peripheral nervous system); UBERON:0001844 (cochlea), for the sensorineural deafness; UBERON:0000970 (eye); UBERON:0000991 (gonad).
- **Subcellular:** GO:0005634 (nucleus).
- **Laterality:** Findings are bilateral and symmetric (for example, bilateral equinovarus deformity per the OMIM synopsis). Skin lesions are distributed by sun exposure.

## 8. Temporal Development

- **Onset:** Photosensitivity starts in infancy or childhood. Neurological signs start in early childhood (cases at 4.5, 9 and 12 years; PMIDs 38099122, 28491977, 28255305). One of Reed et al.'s 1969 patients developed acute lymphatic leukemia at age 3 years (PMID 5818379, via OMIM).
- **Course:** Chronic, progressive and lifelong. Kanda et al. found the neuropathology suggested "a slowly progressive process" (PMID 2168777, via OMIM).
- **Remission:** None. No staging system exists.

## 9. Inheritance and Population

- **Inheritance:** Autosomal recessive. Consanguinity was present in the ERCC6 family (PMID 1372469).
- **Prevalence:** No figure exists for DSC itself. XP is about 1 per million in Europe and about 1 in 20,000–22,000 in Japan (NHS Genomics Education, https://www.genomicseducation.hee.nhs.uk/genotes/knowledge-hub/xeroderma-pigmentosum/). Neurological involvement occurs in roughly 18–30% of XP (PMID 3545087; MedlinePlus).
- **ERCC6-DSC:** Only one molecularly confirmed family has been reported (Hispanic sibs, one boy and one girl).
- **Penetrance, anticipation, carrier frequency:** No data. Expressivity is clearly variable, since the same genotype gave either CS or DSC.

## 10. Diagnostics

- **Cellular tests:**
  - UV sensitivity of cultured fibroblasts.
  - Unscheduled DNA synthesis (UDS), which is normal in CSB-DSC and reduced in XP-DSC.
  - Recovery of RNA synthesis (RRS) after UV, which fails in CSB-DSC.
  - Complementation by cell fusion.
  
  These were the tests used in PMIDs 1372469 and 8566949.
- **Genetic testing:** Sequencing of a multigene NER/XP/CS panel or the exome, covering ERCC6, ERCC8, XPA, XPC, ERCC2 and the other XP genes. This approach is inferred from the genetic heterogeneity; I could not retrieve GTR or GeneReviews to confirm it.
- **Imaging:** MRI or CT shows cerebral and olivopontocerebellar atrophy, ventriculomegaly and leukodystrophy (OMIM; PMID 701525, CT study, title only). One case had a subdural effusion (PMID 38099122).
- **Electrophysiology:** Nerve conduction studies and EMG for the neuropathy (PMID 2612104, title only); audiometry.
- **Biopsy:** Skin biopsy of lesions, for example early SCC (PMID 38099122). Sural nerve biopsy shows loss of unmyelinated axons (PMID 2168777; PMID 6280438, title only).
- **Differential diagnosis:**
  - Classic XP without neurological disease.
  - Cockayne syndrome types A and B: photosensitivity without pigmentary or cancer phenotype, with normal UDS.
  - XP-CS complex (PMID 30317357).
  - Trichothiodystrophy.
- **Diagnostic criteria:** No formal criteria were found.
- **Screening:** Carrier or prenatal testing is possible once the familial variants are known (general AR practice).

## 11. Outcome/Prognosis

- **Survival:** There is no DSC-specific data. In the broader XP series there was a 70% probability of survival at age 40 (PMID 3545087); the neurologic subset is expected to fare worse, but that was not quantified in what I retrieved.
- **Morbidity:** Severe intellectual and motor disability, deafness, malnutrition or cachexia (PMID 38099122), and skin cancers (PMID 28491977).
- **Recovery:** None expected.
- **Prognostic factors:** Not established.

## 12. Treatment

There is no disease-modifying therapy, and I found no clinical trials specific to DSC. Supportive care, drawn from the case-report literature and general XP practice:

- Strict UV protection and sunscreen: NCIT:C851 (Sunscreen).
- Dermatologic surveillance and excision of skin cancers (PMID 28491977).
- Hearing aids for the deafness: NCIT:C183182 (Hearing Aid).
- Physical therapy for contractures and spasticity: NCIT:C15302 (Physical Therapy).
- Nutritional support.

Gene, cell and RNA-based therapies, and pharmacogenomic data, are not available.

## 13. Prevention

- **Primary:** Genetic counseling, NCIT:C15240 (Genetic Counseling). Offspring of carrier parents have a 25% recurrence risk. Carrier, prenatal and preimplantation testing are possible once the familial variants are known.
- **Secondary:** Early diagnosis using cellular assays and genetic testing.
- **Tertiary:** Lifelong UV avoidance to reduce skin and eye cancer; hearing and neurological surveillance.

## 14. Other Species

No naturally occurring DSC-like disease was found; I did not query OMIA. The ERCC6 ortholog exists in mouse, NCBITaxon:10090 (Mus musculus); the human gene is in NCBITaxon:9606 (Homo sapiens). NCBI Gene IDs were not retrieved.

## 15. Model Organisms

- **Csb mutant mouse** (van der Horst et al. 1997, Cell; PMID 9150142). The model mimics a patient's CSB truncation. It recapitulates UV sensitivity, loss of transcription-coupled repair with global genome repair intact, and failure to resume RNA synthesis after UV. Unlike in human CS, the mice have **increased skin-cancer susceptibility** to UV and chemical carcinogens.
- **Later studies of the same line** report Csb^m/m retinal degeneration, ionizing-radiation hypersensitivity, and corneal hyperplasia and SCC (search summaries at https://pmc.ncbi.nlm.nih.gov/articles/PMC1800713 and related PMC records; I did not verify the PMIDs).
- **Limitations:** The neurological phenotype is mild compared with human DSC or CS.
- **Patient cell lines:** Fibroblasts from the Greenhaw/Colella family (PMID 1372469; PMID 10767341).
- **Resources:** MGI lists OMIM:278800 (https://www.informatics.jax.org/disease/OMIM:278800). I did not open the page to check its contents.

## Key References

| PMID | Reference |
|---|---|
| 10767341 | Colella S et al. Hum Mol Genet 2000;9:1171–5. Identical mutations in the CSB gene associated with either Cockayne syndrome or the DeSanctis-Cacchione variant of XP. |
| 1372469 | Greenhaw GA et al. Am J Hum Genet 1992;50:677–89. |
| 8566949 | Itoh T et al. Hum Genet 1996;97:176–9. |
| 3545087 | Kraemer KH et al. Arch Dermatol 1987;123:241–50. |
| 2168777 | Kanda T et al. Brain 1990;113:1025–44. |
| 14246158 | Reed WB et al. Arch Dermatol 1965. |
| 5818379 | Reed WB et al. JAMA 1969. |
| 14813341 | Yano K. 1950. |
| 4811796 | Robbins JH et al. Ann Intern Med 1974. |
| 9150142 | van der Horst GT et al. Cell 1997. |
| 28255305 | Uribe-Bojanini E et al. 2017 (XPC-DSC). |
| 28491977 | Rahbar Z & Naraghi M 2015. |
| 38099122 | Kapat A et al. Indian J Dermatol 2023. |
| 30317357 | Metlo A et al. 2018 (XP-CS). |

## Sources

- [OMIM #278800 mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/omim/278800)
- [Wikipedia: DeSanctis–Cacchione syndrome](https://Www.Wikipedia.org/wiki/DeSanctis-Cacchione_syndrome)
- [Atlas of Genetics & Oncology (search snippet only)](https://atlasgeneticsoncology.org/cancer-prone-disease/10109/de-sanctis-cacchione-syndrome)
- [Colella 2000 abstract snippet (UniBo)](https://acnpsearch.tweb-dev.unibo.it/singlejournalindex/72179735)
- [Colella 2000 record (IRIS-CNR)](https://iris.cnr.it/handle/20.500.14243/232850)
- [PubMed 9150142](https://pubmed.ncbi.nlm.nih.gov/9150142/)
- [PMC1800713](https://pmc.ncbi.nlm.nih.gov/articles/PMC1800713)
- [Cockayne syndrome review, PMC7250278](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7250278/)
- [Nature Rev Mol Cell Biol s41580-019-0169-4](https://www.nature.com/articles/s41580-019-0169-4)
- [NHS Genomics Education: XP](https://www.genomicseducation.hee.nhs.uk/genotes/knowledge-hub/xeroderma-pigmentosum/)
- [MedlinePlus: XP](https://medlineplus.gov/genetics/condition/xeroderma-pigmentosum)
- [MGI OMIM:278800](https://www.informatics.jax.org/disease/OMIM:278800)
- Europe PMC REST API (abstract metadata)
- EBI OLS4 (ontology IDs)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 21 |
| Resolved | 21 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 3 |
| References weighed for topical relevance | 21 |
| On topic | 11 |
| Off topic | 1 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:1372469` *(abstract only)*: "less striking than usual in XP"
  - Text part not found as substring: 'less striking than usual in XP' (note: only abstract available for PMID:1372469, full text may contain this excerpt)
- `PMID:1372469` *(abstract only)*: "a biochemical profile consistent with Cockayne syndrome (133540) and not consistent with XP"
  - closest text in source: "Rather, a failure of RNA synthesis to recover to normal levels after UV exposure was observed, a biochemical abnormality seen in Cockayne syndrome (CS), one of the premature-aging syndromes with clinical UV sensitivity"
- `PMID:2168777` *(abstract only)*: "a slowly progressive process"
  - Text part not found as substring: 'a slowly progressive process' (note: only abstract available for PMID:2168777, full text may contain this excerpt)

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:2168777` (4 mentions) - Peripheral neuropathy in xeroderma pigmentosum.
  - shared terms: syndrome

Weighed against this report's own most characteristic terms: `ercc6`, `skin`, `cell`, `syndrome`, `dsc`, `gene`, `found`, `patient`, `phenotype`, `cancer`, `csb`, `neurological`, `genetic`, `cockayne`, `variant`, `loss`, `snippet`, `repair`, `family`, `mutation`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 59 |
| Resolved | 55 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 51 |
| Terms named correctly | 51 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `HGNC:3438` - called "ERCC6", "Gene:** ERCC6"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:1569` (1 mention), reported as "Orphanet"
- `DOID:0112158` (1 mention), reported as "Disease Ontology"
- `OMIM:278800` (5 mentions)

55 of 59 terms resolved to a current term; the rest could not be looked up either way.