---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-23T04:19:16.858254'
end_time: '2026-12-23T04:23:39.496595'
duration_seconds: 262.64
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Spinocerebellar Ataxia, Autosomal Recessive 30
  mondo_id: MONDO:0030318
  category: Mendelian
  causal_genes: PITRM1
  omim_id: OMIM:619405
  synonyms: SCAR30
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
  web_search_requests: 9
  num_turns: 18
  total_cost_usd: 1.0160631350000002
  session_id: c50a5e78-251f-4a3b-a28d-16de8566659f
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 93
  retrieval_calls: 91
  assistant_text_blocks: 2
citation_count: 17
reference_validation:
  total_references: 9
  verified: 9
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 7
  quotes_valid: 6
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:29764912
  relevance_assessed: 9
  on_topic: 8
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 56
  verified: 53
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 42
  labels_matching: 42
  not_configured: 2
  not_configured_terms:
  - OMIM:619405
  - DOID:0070411
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Spinocerebellar Ataxia, Autosomal Recessive 30
- **MONDO ID:** MONDO:0030318 (if available)
- **Causal gene(s):** PITRM1
- **OMIM:** OMIM:619405
- **Synonyms:** SCAR30
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Spinocerebellar Ataxia, Autosomal Recessive 30** covering all of the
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

Still searching sources. Next I'm checking for newer patient reports and PMIDs I haven't confirmed yet.

**Interpretation:** This report covers MONDO:0030318 (spinocerebellar ataxia, autosomal recessive 30), OMIM:619405, which is caused by biallelic variants in **PITRM1** (pitrilysin metallopeptidase 1, HGNC:17663 (PITRM1)). It is not about any other numbered SCAR or SCA.

**How the sources were gathered.** Database pages and full texts were read through web search and page fetches. PubMed, ClinVar and gnomAD pages could not be fetched: they returned cookie, CAPTCHA or JavaScript-only pages. The Langer et al. 2018 full text returned HTTP 403, so details from that paper come from search-result abstract snippets. Gaps are marked where they occur.

---

# Spinocerebellar Ataxia, Autosomal Recessive 30 (SCAR30) — PITRM1-related

## 1. Disease information

**Overview.** SCAR30 is caused by homozygous variants in **PITRM1** (chromosome 10p15.2). PITRM1 is a protease in the mitochondrial matrix, also called presequence protease (PreP), and its yeast counterpart is Cym1.

- MedGen and OMIM (summarising Langer et al. 2018) describe SCAR30 as "a progressive neurologic disorder" with:
  - global developmental delay starting in childhood;
  - intellectual impairment of variable degree;
  - motor dysfunction and cerebellar ataxia;
  - in some patients, obsessive behaviour, psychotic episodes or hallucinations;
  - cerebellar atrophy on brain imaging, which may depend on age.
  
  Source: [MedGen C5543620](https://www.ncbi.nlm.nih.gov/medgen/C5543620).
- The Disease Ontology defines it as an autosomal recessive cerebellar ataxia caused by homozygous mutation in PITRM1 on 10p15 ([DOID:0070411](https://disease-ontology.org/term/DOID:0070411)).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0030318 (spinocerebellar ataxia, autosomal recessive 30), confirmed in OLS4 and MedGen |
| OMIM (phenotype) | 619405; OMIM 618211 is the gene entry linked in the MedGen hierarchy |
| MedGen / UMLS | UID 1778853 / C5543620 |
| GARD | 25537, from a MedGen link |
| Disease Ontology | DOID:0070411 |
| KEGG | grouped under H01891, autosomal recessive spinocerebellar ataxias ([KEGG](https://www.kegg.jp/entry/H01891)) |
| Orphanet | No Orphanet ID was listed on MedGen, and none was found |
| ICD-10/ICD-11, MeSH | No disease-specific codes found. The general ICD-10 heading for hereditary ataxia (G11.x) would apply by convention, but this was not checked against a source |

**Synonyms:** SCAR30; "Spinocerebellar ataxia, autosomal recessive 30"; PITRM1-related neurodegeneration; "childhood-onset progressive amyloidotic neurological syndrome" (a descriptive phrase from Hytönen et al. 2021, PMID 33835239).

**Evidence source:** Everything here is aggregated disease-level knowledge from a few published families (case reports with functional studies). No EHR or registry data exist.

## 2. Etiology

- **Cause:** The disease is Mendelian, caused by biallelic PITRM1 variants that reduce function. Both reported human variants are missense variants that **destabilise the protein**:
  - p.Arg183Gln (Brunetti et al. 2016, PMID 26697887);
  - p.Thr931Met, which caused a "95% reduction in PITRM1 protein" (Langer et al. 2018, PMID 29764912).
- **Genetic risk factors:** Homozygosity for a pathogenic PITRM1 allele. Both index families came from small or isolated communities:
  - a Norwegian coastal community of fewer than 200 people (Brunetti 2016);
  - two Palestinian families sharing a haplotype (Langer 2018).
  
  This points to founder alleles or consanguinity.
- **Possible modifier:** In the Langer family, "a chromosome X structural rearrangement also segregated with the disease" (PMID 29764912, abstract snippet). Its contribution is unresolved.
- **Proposed determinant of severity:** Langer et al. suggest that "severity of PITRM1-related disease may be affected by the degree of impairment in cleavage of mitochondrial long peptides" (PMID 29764912).
- **Environmental risk factors, protective factors, gene–environment interactions:** None reported. No protective variants are known.

## 3. Phenotypes

The HPO annotations listed on MedGen for SCAR30 are shown below, with HP IDs confirmed in OLS4. No frequencies have been published. With about 4–6 reported patients, each feature is described qualitatively.

| Phenotype | HPO | Type | Onset / course | Notes and source |
|---|---|---|---|---|
| Ataxia / progressive cerebellar ataxia | HP:0001251 (Ataxia); HP:0002073 (Progressive cerebellar ataxia) | Sign | Childhood onset, slowly progressive | Present in all reported patients. Brunetti: "gradual spinocerebellar ataxia"; patient II-4 had "early onset ataxia" (PMID 26697887) |
| Unsteady gait | HP:0002317 (Unsteady gait) | Sign | Progressive | MedGen/HPO |
| Dysmetria, titubation, tremor | HP:0001310 (Dysmetria); HP:0030187 (Titubation); HP:0001337 (Tremor) | Sign | Progressive | MedGen/HPO |
| Hyperreflexia (brisk reflexes) | HP:0001347 (Hyperreflexia) | Sign | — | MedGen/HPO |
| Global developmental delay | HP:0001263 (Global developmental delay) | Sign | Childhood | MedGen/OMIM |
| Intellectual disability (mild) | HP:0001249 (Intellectual disability); HP:0001256 (Mild intellectual disability) | Sign | From early childhood | Brunetti: "mild mental retardation" in both siblings |
| Cognitive decline | HP:0000726 (Dementia) is the closest term | Sign | Adult, progressive | Brunetti abstract: "cognitive decline" |
| Psychotic episodes | HP:0000725 (Psychotic episodes) | Behavioural | Variable | Both Brunetti siblings; reported in Langer |
| Hallucinations | HP:0000738 (Hallucinations) | Behavioural | — | Brunetti index case |
| Obsessive/compulsive behaviour | HP:0000722 (Compulsive behaviors) | Behavioural | — | Both Brunetti siblings |
| Cerebellar atrophy | HP:0001272 (Cerebellar atrophy) | Imaging | Possibly age-dependent | "marked cerebellar atrophy" (Brunetti); also Langer |
| Cerebral atrophy | HP:0002059 (Cerebral atrophy) | Imaging | — | CT in II-4 showed "some cerebral atrophy" |
| Thalamic signal change | (no HP term looked up) | Imaging | — | "unilateral signal changes in the thalamus" (Brunetti) |
| Elevated CK | HP:0003236 (Elevated circulating creatine kinase activity) | Laboratory | — | MedGen/HPO |
| Raised lactate / pyruvate / LDH | HP:0002151 (Increased circulating lactate concentration); HP:0003542 (Increased circulating pyruvate concentration); HP:0025435 (Increased circulating lactate dehydrogenase concentration) | Laboratory | — | MedGen/HPO |
| Low CSF Aβ1-42 | (no HP term looked up) | Laboratory | — | 363 ng/l vs normal >550, with normal tau and 14-3-3 (Brunetti index case) |
| Scattered COX-negative muscle fibres | (no HP term looked up) | Biopsy | — | Brunetti index case |

- **Severity:** Varies between families. The second Palestinian family "presented with similar, somewhat milder symptoms" (Langer 2018).
- **Inheritance and onset terms:** HP:0000007 (Autosomal recessive inheritance); HP:0011463 (Childhood onset).
- **Quality of life:** No QoL instrument (EQ-5D, SF-36, etc.) has been used in this disease. From the case descriptions, the combination of intellectual disability, progressive ataxia and psychosis implies lifelong dependence. This is an inference.

## 4. Genetic and molecular information

- **Gene:** PITRM1, HGNC:17663 (PITRM1); NCBI Gene 10531; chromosome 10p15.2 ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/C5543620)); UniProt Q5JRX3. It encodes a mitochondrial matrix metalloendopeptidase of the M16 family that breaks down oligopeptides of 10–65 amino acids, including cleaved presequences and the mitochondrial fraction of Aβ (PMID 29764912; PMID 26697887).

**Reported pathogenic variants**

| Variant | Type | Zygosity / families | Functional effect | Source |
|---|---|---|---|---|
| NM_014889.2:c.548G>A, p.(Arg183Gln) | Missense; residue conserved down to yeast (Cym1 R163) | Homozygous; 2 affected Norwegian siblings | Marked loss of PITRM1 protein in fibroblasts and muscle with normal RNA levels (protein instability). The recombinant mutant cleaves substrates normally in vitro. Absent from ExAC and from >300 Norwegian controls | PMID 26697887 |
| c.2795C>T, p.(Thr931Met) | Missense | Homozygous; 2 Palestinian families on a shared haplotype | ~95% reduction in protein; "significant decrease in the degradation capacity specifically of peptides ≥40 amino acids" | PMID 29764912 |

- **ACMG classification / ClinVar:** The ClinVar page could not be retrieved, so variant classifications are not reported here. PanelApp (Genomics England and Australia) rates PITRM1 **Green** (high evidence) for biallelic disease, with the phenotype listed as "Spinocerebellar ataxia-30 (SCAR30), MIM#619405; intellectual disability; cognitive decline; psychosis" ([PanelApp Australia](https://panelapp-aus.org/panels/271/gene/PITRM1/); [Genomics England PanelApp](https://panelapp.genomicsengland.co.uk/panels/112/gene/PITRM1)).
- **Allele frequency:** p.Arg183Gln was absent from ExAC (PMID 26697887). gnomAD could not be retrieved.
- **Origin:** Germline.
- **Mechanism:** Loss of function through instability. Complete absence is likely lethal, since the Pitrm1⁻/⁻ mouse dies as an embryo (PMID 26697887). This suggests that patients keep hypomorphic residual activity.
- **Modifier genes:** Only the candidate X-chromosome rearrangement in the Langer family.
- **Epigenetics:** No data.
- **Chromosomal abnormalities:** None are causal. The X-chromosome rearrangement is described above.

## 5. Environmental information

No environmental, lifestyle or infectious contributors are reported. The condition is purely genetic.

## 6. Mechanism and pathophysiology

**Causal chain**

1. **Biallelic hypomorphic PITRM1 missense variants** (p.R183Q, p.T931M) **lead to** an unstable protein and a large fall in PITRM1 levels in fibroblasts and muscle (~95% for T931M). This is shown in patient cells (PMID 26697887; PMID 29764912).
2. **Loss of PITRM1 peptidase activity in the mitochondrial matrix results in** reduced breakdown of free mitochondrial targeting sequences (presequences) and of mitochondrial Aβ. The T931M mutant loses activity especially against peptides of 40 or more residues. This is shown in vitro and in yeast: cym1Δ fails to clear matrix-targeted Aβ1-42, and the cym1 R163Q equivalent clears it only partly (PMID 26697887).
3. **Branch A — presequence build-up leads to** feedback inhibition of the mitochondrial processing peptidase (MPP), and therefore to accumulation of unprocessed precursor proteins. This was shown in yeast cym1 mutants by Mossmann et al. 2014, *Cell Metab* (doi:10.1016/j.cmet.2014.07.024; PMID not retrieved). It is **inferred**, not shown, for patient neurons.
4. **Branch B — Aβ build-up leads to** amyloid deposits. This is shown in the mouse: Pitrm1⁺/⁻ brains had Congo red- and thioflavin-T-positive, Aβ1-42-immunoreactive deposits at 6 months, about 2.5-fold more APP, and at 12 months gliosis, ubiquitin-positive material and mild neuronal loss (PMID 26697887). Aβ can in turn inhibit PreP, which may reinforce Branch A (Mossmann 2014).
5. **Mitochondrial proteotoxic stress results in** activation of the mitochondrial unfolded protein response (UPRmt) and more mitochondrial clearance. This is shown in PITRM1-KO iPSC neurons: "PITRM1 deficiency strongly induced mitochondrial unfolded protein response (UPRmt)" with "enhanced mitochondrial clearance" (Pérez et al. 2020, PMID 32632204). The authors interpret this as a compensatory, protective response.
6. **Impaired respiratory-chain function** follows. Evidence:
   - patient muscle showed low activity of all complexes and of citrate synthase, and scattered COX-negative fibres;
   - patient fibroblasts grew poorly on galactose and had reduced membrane potential;
   - cym1Δ yeast had oxygen consumption about 25% of wild type at 37 °C (PMID 26697887);
   - affected dog brain showed "a significant deficiency in respiratory chain function" (PMID 33835239).
   
   The raised lactate and pyruvate in patients fit with this.
7. **In 3D brain tissue over time, these changes lead to** protein aggregates, tau pathology, astrocyte inflammatory signatures and neuronal death. This is shown in organoids: "cerebral organoids generated from PITRM1-knockout iPSCs spontaneously developed pathological features of Alzheimer's disease"; single-cell RNA-seq showed "perturbation of mitochondrial function in all cell types" and "immune transcriptional signatures were substantially dysregulated in astrocytes" (PMID 32632204). Notably, "neither cell death nor protein aggregates were observed in 2D" cultures.
8. **Neurodegeneration in cerebellar and cortical/thalamic circuits results in** progressive ataxia, cognitive decline and psychiatric symptoms, with cerebellar atrophy on MRI. The link is **inferred** from human imaging and the mouse phenotype; the cell types lost in humans have not been shown directly.

**Checklist detail**

- **Pathways and processes (GO):**
  - GO:0004222 (metalloendopeptidase activity)
  - GO:0006518 (peptide metabolic process)
  - GO:0097242 (amyloid-beta clearance)
  - GO:0034514 (mitochondrial unfolded protein response)
  - GO:0000423 (mitophagy)
  - Presequence processing during mitochondrial import is involved, but no exact GO label was found for it.
- **Protein dysfunction:** Loss of function through instability, not loss of catalytic activity. Recombinant R183Q is catalytically active (PMID 26697887).
- **Metabolic changes:** Reduced oxidative phosphorylation. Pitrm1⁺/⁻ mice had lower O₂ consumption and heat production (CLAMS; PMID 26697887).
- **Immune and inflammatory involvement:** Astrocyte inflammatory signatures in organoids, including raised TNF-α. This comes from the paper's Results sections and was not checked against the verbatim text (PMID 32632204).
- **Cell types (CL):**
  - CL:0000540 (neuron)
  - CL:0000127 (astrocyte)
  - CL:0000057 (fibroblast), used as the patient-cell model
  - CL:0000121 (Purkinje cell) and CL:0001031 (cerebellar granule cell) are plausible targets given the cerebellar atrophy, but this has **not been shown**.
- **Molecular profiling:** Single-cell RNA-seq of KO organoids at 2 months (about 15,000 cells; GEO GSE147047, from the summary, not checked). No proteomic, metabolomic or epigenomic studies in patients.
- **Experimental modulation (organoids, not checked against verbatim text):**
  - NMN (CHEBI:16171 (NMN zwitterion)) lowered the Aβ42/40 ratio, the p-tau ratio and apoptosis in KO organoids.
  - The ISR inhibitor ISRIB made pathology worse in control organoids.
  
  Both from PMID 32632204.

## 7. Anatomical structures affected

- **Primary organ:** brain, UBERON:0000955 (brain). The main target is UBERON:0002037 (cerebellum) and UBERON:0002129 (cerebellar cortex), shown by atrophy. Also involved:
  - UBERON:0000956 (cerebral cortex), shown by cerebral atrophy;
  - the thalamus, shown by signal change. OLS has no term with the exact label "thalamus"; the nearest is UBERON:0001897 (dorsal plus ventral thalamus).
- **Secondary:** UBERON:0001134 (skeletal muscle tissue), with COX-negative fibres, reduced respiratory-chain activity and raised CK.
- **Body system:** Nervous system, with a minor muscle/metabolic component.
- **Subcellular:** GO:0005739 (mitochondrion) and GO:0005759 (mitochondrial matrix).
- **Laterality:** The atrophy is bilateral and diffuse. The thalamic signal change in one patient was unilateral (PMID 26697887).

## 8. Temporal development

- **Onset:** Childhood. Developmental delay and mild intellectual disability appear in early childhood; ataxia begins in childhood or as early-onset ataxia. Onset is insidious.
- **Progression:** Slowly progressive. Brunetti calls it a "slowly progressive syndrome," and the index patient was still alive at 68. Psychotic episodes come and go on top of the progressive course.
- **Stages, remission, critical periods:** No formal staging, and no remission reported. No intervention window has been defined. The mouse shows hindlimb clasping from 2 months and amyloid by 6 months, which suggests the disease starts well before symptoms. This is an inference from the model.
- **Duration:** Lifelong.

## 9. Inheritance and population

- **Inheritance:** Autosomal recessive, HP:0000007 (Autosomal recessive inheritance).
- **Prevalence and incidence:** Unknown. The disease is ultra-rare: about 3 families and roughly 4–6 affected people in the literature retrieved here (Norwegian, PMID 26697887; two Palestinian, PMID 29764912). A targeted search for later case reports from 2022–2024 found none.
- **Penetrance and expressivity:** Penetrance appeared complete in homozygotes in the reported families. Expressivity varies (the second Palestinian family was milder). In the Norwegian family, an unaffected sibling had peripheral neuropathy and another sibling had psychiatric symptoms but was not tested, so carrier effects are unresolved.
- **Anticipation and mosaicism:** Not applicable / not reported.
- **Founder effects:** p.T931M sits on a shared haplotype in two Palestinian families. p.R183Q comes from an isolated Norwegian coastal community.
- **Consanguinity:** Implied by the homozygosity mapping and isolated communities. It was not stated verbatim in the Brunetti text that was retrieved.
- **Carrier frequency:** No human data. Parson Russell Terriers have a canine carrier frequency of about 5% (see Section 14).
- **Sex ratio:** Both Brunetti patients were male (siblings II-2 and II-4). No sex bias is expected.

## 10. Diagnostics

- **Genetic testing (the definitive test):**
  - Exome sequencing found both variants: NCIT:C101295 (Whole Exome Sequencing), combined with SNP homozygosity mapping in Brunetti and genome sequencing in Langer.
  - PITRM1 is on PanelApp panels for hereditary ataxia, intellectual disability and mitochondrial disorders (Green).
  - Single-gene testing is suitable for confirmation and cascade testing in families.
  - Not indicated: CMA, karyotype, FISH, mtDNA testing and repeat-expansion testing. Repeat-expansion and mtDNA testing are still useful for ruling out the differential diagnoses.
- **Imaging:** NCIT:C16809 (Magnetic Resonance Imaging) shows cerebellar atrophy, with or without cerebral atrophy and thalamic signal changes.
- **Laboratory:**
  - serum CK, lactate, pyruvate and LDH may be raised;
  - CSF Aβ1-42 was low in one patient while tau was normal;
  - muscle biopsy may show scattered COX-negative fibres and low respiratory-chain and citrate synthase activity.
- **Functional assays (research use):** PITRM1 western blot in fibroblasts; fibroblast growth on galactose.
- **Clinical criteria:** No standardised criteria exist.
- **Differential diagnosis:** Other autosomal recessive cerebellar ataxias with intellectual disability, mitochondrial ataxias (POLG and others), and neurodegeneration with psychosis. PITRM1 disease stands out for the combination of childhood ID, slowly progressive ataxia and psychosis/OCD. This is clinical inference.
- **Screening:** No newborn screening. Carrier and cascade testing is possible in families with a known variant.

## 11. Outcome and prognosis

- **Survival:** No mortality data. Survival into late adulthood is documented (the index patient was 68). Life expectancy is not formally known.
- **Morbidity:** Lifelong intellectual disability and progressive motor disability, plus psychiatric illness. No QoL or disability scales have been reported.
- **Complications:** Psychosis; probably falls and disability from the ataxia (an inference).
- **Prognostic factors:** Possibly how much long-peptide cleavage activity remains (Langer 2018). No validated biomarkers.

## 12. Treatment

- **Disease-modifying therapy:** None. No PITRM1-specific drugs, gene therapy or clinical trials were found.
- **Supportive care, by analogy with other recessive ataxias (not studied in SCAR30):**
  - NCIT:C15302 (Physical Therapy)
  - NCIT:C121351 (Occupational Therapy)
  - speech and language therapy (no exact NCIT label confirmed; the nearest is NCIT:C159273 "Speech Language Therapy")
  - psychiatric management of psychosis and OCD symptoms, for example NCIT:C29710 (Antipsychotic Agent). No efficacy data are available for this disease.
  - NCIT:C15240 (Genetic Counseling)
- **Pharmacogenomics:** None.
- **Experimental and preclinical:** NMN improved Aβ, tau and apoptosis readouts in PITRM1-KO organoids (PMID 32632204; summary-level, not checked). The authors' framing suggests strategies that boost NAD⁺, UPRmt or mitochondrial quality control as rationales. These are preclinical only.

## 13. Prevention

- Primary prevention is not applicable beyond reproductive options.
- **Genetic counseling:** Parents of an affected child each carry one variant, so each pregnancy has a 25% recurrence risk.
- Once the familial variants are known, carrier testing of relatives, prenatal diagnosis and preimplantation genetic testing are possible. This is standard practice for recessive conditions, not specific SCAR30 guidance.
- **Tertiary prevention:** Rehabilitation and psychiatric follow-up.
- No vaccines, prophylaxis or public-health measures apply.

## 14. Other species and natural disease

- **Dog:** NCBITaxon:9615 (Canis lupus familiaris), Parson Russell Terrier.
  - The variant is an in-frame 6-bp deletion in PITRM1 that removes two N-terminal residues. OMIA lists it as p.(L59_S60del) ([OMIA 002324-9615](https://omia.org/OMIA002324/9615/)).
  - Disease: "epileptic seizures at 6–12 weeks of age," rapid progression to status epilepticus and death.
  - Pathology: "severe acute neuronal degeneration and necrosis diffusely affecting the grey matter," with "extensive intraneuronal mitochondrial crowding and accumulation of amyloid-β" and a respiratory-chain deficiency (Hytönen et al. 2021, PMID 33835239).
  - Screening of about 30,000 dogs from 374 breeds found the variant only in Parson Russell Terriers, with a carrier frequency of about 5% ([University of Helsinki](https://www.helsinki.fi/en/news/healthier-world/gene-finding-links-severe-canine-juvenile-epilepsy-mitochondrial-dysfunction)). Breeder DNA testing is relevant for this breed.
  - MONDO term: MONDO:1012863 (epilepsy, mitochondrial dysfunction and neurodegeneration, PITRM1-related, dog).
- **Comparison with humans:** The dog disease is far more severe and acute (epilepsy and early death) than slowly progressive human SCAR30. Both share mitochondrial dysfunction and Aβ accumulation.
- **Orthologues:**
  - mouse Pitrm1, NCBITaxon:10090 (Mus musculus)
  - yeast CYM1, NCBITaxon:4932 (Saccharomyces cerevisiae); the human R183 residue corresponds to yeast R163
  - the protein is conserved from yeast to humans (PMID 26697887)
- **Zoonotic potential:** None.

## 15. Model organisms

| Model | Type | Main phenotype | Recapitulation and limits | Source |
|---|---|---|---|---|
| Pitrm1⁻/⁻ mouse (Sanger, C57BL/6N background) | Constitutive knockout | Dies as an embryo | Cannot be used to model the disease | PMID 26697887 |
| Pitrm1⁺/⁻ mouse | Heterozygous knockout (<50% protein in brain) | Hindlimb clasping from 2 months; impaired rotarod, pole and geotaxis tests; reduced metabolic rate; Aβ amyloid at 6 months; gliosis, ubiquitin-positive material and mild neuronal loss at 12 months | Reproduces progressive ataxia and amyloid. Unlike humans, it is a heterozygous model, and the amyloid has not been documented in patient brains | PMID 26697887 |
| Yeast cym1Δ, and cym1 R163Q knock-in | Deletion, patient-equivalent allele | Temperature-sensitive respiratory defect; OCR about 25% of wild type; failure to degrade matrix Aβ; R163Q intermediate | Good for testing variant pathogenicity and peptide clearance | PMID 26697887 |
| Human PITRM1-KO iPSC neurons and cerebral organoids (CRISPR, exons 3–4) | Cellular / 3D | UPRmt, more mitophagy, raised APP and Aβ; organoids develop aggregates, p-tau, astrocyte inflammation and caspase-3-positive death | Human-specific and mechanistic, but a complete knockout rather than hypomorphic alleles, from a single control background; no cerebellar organoids | PMID 32632204 |
| Patient fibroblasts and muscle | Ex vivo | Low PITRM1, galactose growth defect, reduced membrane potential | Directly patient-derived | PMID 26697887 |
| Parson Russell Terrier | Natural large-animal model | See Section 14 | More severe than the human disease | PMID 33835239 |

Resources: MGI ([OMIM:619405 at MGI](https://informatics.jax.org/disease/OMIM:619405)); Alliance of Genome Resources ([DOID:0070411](https://alliancegenome.org/disease/DOID:0070411)); ZFIN ([DOID:0070411](https://zfin.org/DOID:0070411)). No zebrafish, fly or worm disease model is described in the retrieved literature.

---

## Key evidence quotes

- Brunetti et al. 2016, PMID 26697887 (human, mouse, yeast): "We identified two siblings carrying a homozygous PITRM1 missense mutation (c.548G>A, p.Arg183Gln)… characterised by mental retardation, spinocerebellar ataxia, cognitive decline and psychosis." Also: "A Pitrm1+/− heterozygous mouse showed progressive ataxia associated with brain degenerative lesions." Also: "PITRM1 is responsible for significant Aβ degradation and that impairment of its activity results in Aβ accumulation."
- Langer et al. 2018, PMID 29764912 (human, in vitro; abstract snippet): the aim was to find the basis of "a childhood-onset syndrome of variable severity characterised by progressive spinocerebellar ataxia, mental retardation, psychotic episodes and cerebellar atrophy." The c.2795C>T p.T931M variant "resulted in a 95% reduction in PITRM1 protein."
- Pérez et al. 2020, PMID 32632204 (iPSC and organoids): "cerebral organoids generated from PITRM1-knockout iPSCs spontaneously developed pathological features of Alzheimer's disease (AD)."
- Hytönen et al. 2021, PMID 33835239 (dog): "Loss-of-function variants in human PITRM1 result in a childhood-onset progressive amyloidotic neurological syndrome."

## Sources

- [MedGen C5543620](https://www.ncbi.nlm.nih.gov/medgen/C5543620)
- [Disease Ontology DOID:0070411](https://disease-ontology.org/term/DOID:0070411)
- [KEGG H01891](https://www.kegg.jp/entry/H01891)
- [Brunetti et al. 2016, EMBO Mol Med, PMC4772954](https://pmc.ncbi.nlm.nih.gov/articles/PMC4772954/)
- [Langer et al. 2018, J Med Genet, PMID 29764912](https://www.pubmed.gov/29764912/) and [JMG full text](https://jmg.bmj.com/content/55/9/599.full)
- [Pérez et al. 2020, Mol Psychiatry, PMC8758476](https://pmc.ncbi.nlm.nih.gov/articles/PMC8758476/)
- [Hytönen et al. 2021, Hum Genet, PMC8519929](https://pmc.ncbi.nlm.nih.gov/articles/PMC8519929/)
- [OMIA 002324-9615](https://omia.org/OMIA002324/9615/)
- [Mossmann et al. 2014, Cell Metab (Alzforum summary)](https://alzforum.org/node/319661)
- [PanelApp Australia PITRM1](https://panelapp-aus.org/panels/271/gene/PITRM1/)
- [Genomics England PanelApp PITRM1](https://panelapp.genomicsengland.co.uk/panels/112/gene/PITRM1)
- [MGI OMIM:619405](https://informatics.jax.org/disease/OMIM:619405)
- [University of Helsinki news](https://www.helsinki.fi/en/news/healthier-world/gene-finding-links-severe-canine-juvenile-epilepsy-mitochondrial-dysfunction)
- Ontology IDs were confirmed through the [EBI OLS4 API](https://www.ebi.ac.uk/ols4/).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 9 |
| Resolved | 9 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 7 |
| Quoted claims found in source | 6 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 9 |
| On topic | 8 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:29764912` *(abstract only)*: "a chromosome X structural rearrangement also segregated with the disease"
  - closest text in source: "Whole genome sequencing revealed a chromosome X structural rearrangement that also segregated with the disease"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 56 |
| Resolved | 53 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 42 |
| Terms named correctly | 42 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:619405` (6 mentions)
- `DOID:0070411` (12 mentions), reported as "Disease Ontology"

53 of 56 terms resolved to a current term; the rest could not be looked up either way.