---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-22T20:11:06.483630'
end_time: '2026-12-22T20:18:16.302744'
duration_seconds: 429.82
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: RPL13-Related Spondyloepimetaphyseal Dysplasia
  mondo_id: MONDO:0032885
  category: Mendelian
  causal_genes: RPL13
  omim_id: OMIM:618728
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
  - claude-opus-5-6
  web_search_requests: 5
  num_turns: 31
  total_cost_usd: 1.911396575
  session_id: 88826e75-f5a0-4573-811b-061309997593
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  tool_calls: 207
  retrieval_calls: 203
  assistant_text_blocks: 4
citation_count: 26
reference_validation:
  total_references: 24
  verified: 21
  not_found: 3
  unverifiable: 0
  confabulation_rate: 0.125
  quotes_checked: 14
  quotes_valid: 14
  quotes_not_checkable: 2
  relevance_assessed: 21
  on_topic: 18
  unresolved_references:
  - DOI:10.14341/probl13377
  - DOI:10.1111/cge.14351
  - DOI:10.3760/cma.j.cn511374-20220329-00173
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 81
  verified: 78
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 62
  labels_matching: 62
  not_configured: 2
  not_configured_terms:
  - OMIM:618728
  - MGI:105922
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** RPL13-Related Spondyloepimetaphyseal Dysplasia
- **MONDO ID:** MONDO:0032885 (if available)
- **Causal gene(s):** RPL13
- **OMIM:** OMIM:618728
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **RPL13-Related Spondyloepimetaphyseal Dysplasia** covering all of the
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

Direct downloads need approval here, so I'll read the pages with the foreground page-fetch tool instead.

PMC blocks automated reading, so I'll use the publishers' own open-access copies and public APIs.

# RPL13-Related Spondyloepimetaphyseal Dysplasia (MONDO:0032885; OMIM:618728): Disease Characteristics Report

RPL13-related spondyloepimetaphyseal dysplasia (SEMD-RPL13) is an autosomal dominant skeletal dysplasia. It is caused by heterozygous germline variants in **RPL13** (HGNC:10303), which encodes the 60S ribosomal protein eL13. It is also called SEMD, Isidor-Toutain type.

**Scope and source limits**
- I followed the MONDO ID and causal gene as given. Nothing retrieved conflicts with them.
- **Read as full text:** [PMID 32916022](https://pubmed.ncbi.nlm.nih.gov/32916022/), [PMID 37993442](https://pubmed.ncbi.nlm.nih.gov/37993442/), [PMID 40725227](https://doi.org/10.3390/ijms26146982) and [PMID 39069777](https://doi.org/10.14341/probl13377).
- **Read in part:** [PMID 42510156](https://doi.org/10.3390/diagnostics16142293).
- **Read as abstract only:** all other papers, including the gene-discovery paper ([PMID 31630789](https://pubmed.ncbi.nlm.nih.gov/31630789/)) and the largest natural-history series ([PMID 37121912](https://doi.org/10.1111/cge.14351)).
- **Not retrievable:** OMIM and Orphanet pages, gnomAD constraint metrics, OMIA and GTR.
- Quotes are short extracts made with a page-reading tool. Check them against the source before automated ingestion.

---

## 1. Disease Information

**Overview.** The typical picture is normal birth length, early postnatal growth failure, short stature, flattened vertebrae and lower-limb epimetaphyseal dysplasia. Coxa vara and genu varum are common.
- The first report (2013, before the gene was known) described two patients: "Both patients show normal birth length, early postnatal growth deficiency, severe short stature" ([PMID 23956136](https://doi.org/10.1002/ajmg.a.36132)).
- RPL13 was identified in 2019 in "four unrelated individuals with a rare bone dysplasia causing severe short stature" ([PMID 31630789](https://pubmed.ncbi.nlm.nih.gov/31630789/)).
- The spectrum now includes people of normal height ([PMID 33247527](https://doi.org/10.1002/ajmg.a.61965); [PMID 32916022](https://pubmed.ncbi.nlm.nih.gov/32916022/)).

**Identifiers**

| Resource | Identifier | Source |
|---|---|---|
| Mondo | MONDO:0032885 (spondyloepimetaphyseal dysplasia, Isidor-Toutain type) | [OLS](https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0032885) |
| OMIM | 618728 (phenotype); 113703 (gene) | OLS; [HGNC](https://rest.genenames.org/fetch/symbol/RPL13) |
| Orphanet | 370015 | [UniProt P26373](https://rest.uniprot.org/uniprotkb/P26373.txt) cross-reference; not in the Mondo record |
| GARD / MedGen / UMLS | 0027137 / 1684771 / C5231478 | OLS |
| ICD-10, ICD-11, MeSH | No cross-reference in the Mondo record | OLS |

**Synonyms**
- SEMDIST
- Spondyloepimetaphyseal dysplasia, Isidor-Toutain type
- SEMD-RPL13
- RPL13-related SEMD, the gene-plus-phenotype ("dyadic") style adopted by the 2023 skeletal nosology ([PMID 36779427](https://pubmed.ncbi.nlm.nih.gov/36779427/))

**Evidence type.** All clinical knowledge comes from individual case reports and small family series. No registry or EHR-derived cohort was found.

---

## 2. Etiology

**Cause.** The disease is monogenic, caused by heterozygous RPL13 variants. Most cluster "in intron 5 and exon 6" ([PMID 37121912](https://doi.org/10.1111/cge.14351)).

**Genetic risk factors**
- An affected or carrier parent.
- Parental mosaicism, documented as both gonadal and somatic ([PMID 37993442](https://pubmed.ncbi.nlm.nih.gov/37993442/)).
- No susceptibility loci or confirmed modifier genes were found.

**Protective factors.** None are established. Proposed but untested explanations for non-penetrance include ([PMID 32916022](https://pubmed.ncbi.nlm.nih.gov/32916022/)):
- higher wild-type or monoallelic expression
- protective modifiers
- a partly functional pseudogene
- lifestyle or chance
- improvement with skeletal maturation

**Environmental risk and gene-environment interaction.** No evidence was found for either.

---

## 3. Phenotypes

### Frequencies

Two data sets are available. They should not be pooled, because patients or denominators may differ.
- **Series A:** my counts from Table 1 of a 12-patient, 7-family series aged 2–64 years ([PMID 37993442](https://pubmed.ncbi.nlm.nih.gov/37993442/)).
- **Series B:** literature percentages quoted without denominators in the 2025 paper ([PMID 40725227](https://doi.org/10.3390/ijms26146982)).

| Phenotype | HPO term | Series A | Series B |
|---|---|---|---|
| Height ≤ −2 SDS | HP:0004322 (Short stature) | 9/12 | – |
| Height < −3 SDS | HP:0003510 (Severe short stature) | 7/12 | 78.6% |
| Postnatal growth failure | HP:0008897 (Postnatal growth retardation) | – | 87.5% of children |
| Coxa vara | HP:0002812 (Coxa vara) | 8/10 assessable | 94% |
| Genu varum | HP:0002970 (Genu varum) | 7/12 | 92% (lower-limb varus) |
| Genu valgum | HP:0002857 (Genu valgum) | 2/12 | – |
| Vertebral ossification defects | HP:0000926 (Platyspondyly); HP:0003301 (Irregular vertebral endplates) | – | 81% |
| Lumbar hyperlordosis | HP:0002938 (Lumbar hyperlordosis) | – | 50% |
| Joint laxity | HP:0001382 (Joint hypermobility) | 6/12 | – |
| Flat feet | HP:0001763 (Pes planus) | 5/12 | – |
| Pectus deformity | HP:0000767 (Pectus excavatum); HP:0000768 (Pectus carinatum) | 4/12 | – |
| Patellar luxation | HP:0002999 (Patellar dislocation) | 2/12 | – |
| Scoliosis | HP:0002650 (Scoliosis) | 1/10 assessable | – |

### Other reported features

**Common or characteristic**
- Delayed carpal ossification, HP:0001216 (Delayed ossification of carpal bones). It is listed among "the most common features" in [PMID 37993442](https://pubmed.ncbi.nlm.nih.gov/37993442/).
- Delayed or absent femoral head ossification, HP:0008829 (Delayed femoral head ossification) ([PMID 32916022](https://pubmed.ncbi.nlm.nih.gov/32916022/); [PMID 40725227](https://doi.org/10.3390/ijms26146982)).
- Flat femoral epiphyses, HP:0003370 (Flat capital femoral epiphysis), and short femoral necks, HP:0100864 (Short femoral neck) ([PMID 37993442](https://pubmed.ncbi.nlm.nih.gov/37993442/)).
- Wide, cupped, irregular metaphyses, HP:0003021 (Metaphyseal cupping) and HP:0003025 (Metaphyseal irregularity) ([PMID 32916022](https://pubmed.ncbi.nlm.nih.gov/32916022/)).
- Waddling gait, HP:0002515 (Waddling gait) ([PMID 40725227](https://doi.org/10.3390/ijms26146982)).

**Severe end of the spectrum**
- Narrow thorax, HP:0000774 (Narrow chest), in 3 of 4 probands in [PMID 32916022](https://pubmed.ncbi.nlm.nih.gov/32916022/).
- Kyphosis, HP:0002808 (Kyphosis) ([PMID 39069777](https://doi.org/10.14341/probl13377)).

**Later or variable**
- Hip pain, HP:0030838 (Hip pain), and early degenerative hip disease, HP:0008843 (Hip osteoarthritis) ([PMID 37993442](https://pubmed.ncbi.nlm.nih.gov/37993442/)).
- Avascular necrosis of the femoral heads, HP:0005743 (Avascular necrosis of the capital femoral epiphysis), at 9 years in one child ([PMID 40725227](https://doi.org/10.3390/ijms26146982)).
- "Corner fractures" on radiographs, which disappear with age ([PMID 37121912](https://doi.org/10.1111/cge.14351)).
- Blount-like tibial deformity, "which resolves with age" ([PMID 40725227](https://doi.org/10.3390/ijms26146982)). No HPO term for tibia vara was found.

### Extraskeletal features
- Haematological and immunological abnormalities have **not** been observed ([PMID 37993442](https://pubmed.ncbi.nlm.nih.gov/37993442/)).
- Cognition was normal in all four probands of [PMID 32916022](https://pubmed.ncbi.nlm.nih.gov/32916022/). Hearing and vision were normal in the three assessed.
- Single-patient findings of uncertain relationship:
  - HP:0000808 (Penoscrotal hypospadias) and HP:0000851 (Congenital hypothyroidism) in one boy. The authors considered these possibly coincidental ([PMID 40725227](https://doi.org/10.3390/ijms26146982)).
  - Prenatal enamel hypoplasia in one boy ([PMID 32916022](https://pubmed.ncbi.nlm.nih.gov/32916022/)).
  - Blue sclerae in one girl ([PMID 39069777](https://doi.org/10.14341/probl13377)).

### Onset, severity, progression
- Birth length is usually normal. Exceptions include −4.5 SD ([PMID 32916022](https://pubmed.ncbi.nlm.nih.gov/32916022/)) and −3.4 SD ([PMID 39069777](https://doi.org/10.14341/probl13377)).
- Severity is highly variable. Reported heights range from +0.07 SD in an affected child ([PMID 40725227](https://doi.org/10.3390/ijms26146982)) to −9.4 SD ([PMID 32916022](https://pubmed.ncbi.nlm.nih.gov/32916022/)).
- "Some of the skeletal features improved during the course of this condition, whilst others worsened" ([PMID 37121912](https://doi.org/10.1111/cge.14351)).

**Quality of life.** No study using a standard instrument was found. Reported burdens are pain, gait disturbance and repeated surgery.

---

## 4. Genetic and Molecular Information

**Gene.** RPL13 is at 16q24.3 (NCBI Gene 6137; ENSG00000167526; UniProt P26373; MANE transcript NM_000977) ([HGNC](https://rest.genenames.org/fetch/symbol/RPL13)). The protein has 211 amino acids. Exon 6 is the last exon of the canonical transcript ([Ensembl](https://rest.ensembl.org/lookup/id/ENST00000311528?content-type=application/json;expand=1)).

### Reported variants (NM_000977)

ClinVar classes come from [a gene-plus-disease query](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=clinvar&retmode=json&retmax=200&term=RPL13%5Bgene%5D%20AND%20spondyloepimetaphyseal) that returned 19 records.

| Variant | Class | ClinVar or author classification | Source |
|---|---|---|---|
| c.477+1G>A | Splice donor | Pathogenic/Likely pathogenic | [31630789](https://pubmed.ncbi.nlm.nih.gov/31630789/), [33247527](https://doi.org/10.1002/ajmg.a.61965), [37993442](https://pubmed.ncbi.nlm.nih.gov/37993442/) |
| c.477+1G>T | Splice donor | Pathogenic | [31630789](https://pubmed.ncbi.nlm.nih.gov/31630789/), [32916022](https://pubmed.ncbi.nlm.nih.gov/32916022/) |
| c.477+1G>C | Splice donor | Not in the retrieved ClinVar set | [40725227](https://doi.org/10.3390/ijms26146982) |
| c.477+2T>C | Splice donor | Pathogenic (no criteria provided) | [31630789](https://pubmed.ncbi.nlm.nih.gov/31630789/) |
| c.477+3A>T | Splice donor | Not in the retrieved ClinVar set | Cited in [40725227](https://doi.org/10.3390/ijms26146982) |
| c.477+5G>C | Splice donor | Likely pathogenic (authors) | [40725227](https://doi.org/10.3390/ijms26146982) |
| c.478-1G>T | Splice acceptor | Pathogenic | ClinVar 2671824 |
| c.499C>T, p.Arg167Ter | Nonsense, de novo | Pathogenic (authors) | [39069777](https://doi.org/10.14341/probl13377) |
| c.516dup, p.Glu173fs | Frameshift | Likely pathogenic | ClinVar 3362462 |
| c.533C>A, p.Ala178Asp | Missense | Pathogenic (no criteria provided) | [32916022](https://pubmed.ncbi.nlm.nih.gov/32916022/) |
| c.539_541del, p.Ala180_Ser181delinsGly | In-frame, de novo | Pathogenic (authors) | [40725227](https://doi.org/10.3390/ijms26146982) |
| c.548G>A, p.Arg183His | Missense | **Conflicting** in ClinVar; likely pathogenic (authors) | [37993442](https://pubmed.ncbi.nlm.nih.gov/37993442/) |
| c.548G>C, p.Arg183Pro | Missense | **Conflicting** in ClinVar; likely pathogenic (authors) | [38684306](https://doi.org/10.3760/cma.j.cn511374-20220329-00173) |
| c.548G>T, p.Arg183Leu | Missense | Pathogenic (no criteria provided) | ClinVar 689803 |
| c.553G>C, p.Ala185Pro | Missense, de novo | Pathogenic (no criteria provided) | [32916022](https://pubmed.ncbi.nlm.nih.gov/32916022/) |
| c.569G>T, p.Arg190Leu | Missense | Likely pathogenic | [37993442](https://pubmed.ncbi.nlm.nih.gov/37993442/) |

**Variant mix.** Among the first 25 patients, about 60% had intron 5 splice variants, about 40% had exon 6 missense variants, and 67% were de novo, as summarised in [PMID 39069777](https://doi.org/10.14341/probl13377).

**Population frequency.** c.548G>A, c.569G>T and c.477+1G>A were all absent from gnomAD ([PMID 37993442](https://pubmed.ncbi.nlm.nih.gov/37993442/)). p.Arg167Ter was also absent ([PMID 39069777](https://doi.org/10.14341/probl13377)). Constraint scores could not be retrieved.

**Origin.** Germline, with parental mosaicism documented. No somatic disease role was found.

### Functional consequence
- Four donor variants (c.477+1G>T, +2T>C, +3A>T and +5G>C) are reported to activate the same cryptic site. This adds 54 nucleotides to exon 5 and 18 amino acids to the protein, p.(Asn159_Val160ins18) ([PMID 40725227](https://doi.org/10.3390/ijms26146982)). The 2019 abstract reports the same 18-residue insertion for +1G>A ([PMID 31630789](https://pubmed.ncbi.nlm.nih.gov/31630789/)).
- One acceptor variant yields two transcripts, lacking the first three or four amino acids encoded by exon 6 ([PMID 37121912](https://doi.org/10.1111/cge.14351)).
- Jacob et al. argue the mechanism "is not caused by a complete loss-of-function or haploinsufficiency", because they found no truncating variants or deletions in DECIPHER, gnomAD or in-house data ([PMID 37993442](https://pubmed.ncbi.nlm.nih.gov/37993442/)).
- p.Arg167Ter does not necessarily contradict this. It lies in the last exon, so its transcript would be expected to escape nonsense-mediated decay and produce a shortened protein. **This is my inference.** The authors predict truncation but did not test it.
- Overall, the best-supported model is a stable but altered protein. Whether it acts as a dominant negative, hypomorph or gain of function is unresolved.

**Modifier genes, epigenetic changes, chromosomal abnormalities.** No evidence was found for a role in this disease.

---

## 5. Environmental Information

No toxic, lifestyle or infectious contributors were found.

Two virology papers show that RPL13 affects foot-and-mouth disease virus biology ([PMID 34093518](https://doi.org/10.3389/fimmu.2021.616402); [PMID 31619563](https://doi.org/10.1128/jvi.01679-19)). They bear on eL13 function, not on the cause of SEMD.

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain

1. A heterozygous RPL13 variant in the intron 5 splice region or exon 6 **leads to** an altered transcript or codon. *(Demonstrated in humans.)*
2. Donor-site variants **result in** cryptic splicing and an 18-amino-acid insertion. Missense variants **alter** helix 7 of eL13. *(Splicing demonstrated; missense effects modelled in silico.)*
3. The altered eL13 is stable and **is incorporated into** 60S subunits. *(Demonstrated for the insertion protein.)* This **is predicted to weaken** contacts with 28S rRNA and neighbouring proteins. *(In silico.)*
4. The mechanism then branches:
   - **4a. Ribosomal branch.** Altered 60S function **leads to** abnormal 60S:80S ratios and lower global translation. *(Shown in patient fibroblasts with few controls.)*
   - **4b. Extra-ribosomal branch.** Impaired eL13 binding to NF-κB1 mRNA **may reduce** NF-κB1 regulation. *(Hypothesis; untested in patient cells.)*
5. Either branch **is thought to impair** growth plate chondrocytes, which need high translational output to make matrix. *(Inferred. No patient cartilage has been studied.)*
6. Disturbed endochondral ossification **results in** delayed epiphyseal ossification, irregular metaphyses and platyspondyly. *(The ossification defects are seen on radiographs; the cellular link is inferred. Zebrafish cartilage defects support it.)*
7. Poor longitudinal growth and loading of abnormal epiphyses **lead to** short stature, coxa vara, knee malalignment and early joint degeneration. *(Observed clinically; the biomechanical step is inferred.)*

### Evidence for each step

**Protein structure (computational)**
- Known missense variants lie in helix 7. Residues A178 and A185 face eL36; R183 and R190 contact 28S rRNA. The analysis used PDB structure 6OLG ([PMID 37993442](https://pubmed.ncbi.nlm.nih.gov/37993442/)).
- Costantini et al. instead predicted that A178D disrupts eL27 binding, and that A185P breaks the helix and its contact with 28S rRNA expansion segment ES9L ([PMID 32916022](https://pubmed.ncbi.nlm.nih.gov/32916022/)). The two papers therefore name different protein partners.

**Ribosome assembly and rRNA processing (patient cells, in vitro)**
- "we detected no evidence of significant pre-rRNA processing disturbance in cells derived from two affected individuals" ([PMID 31630789](https://pubmed.ncbi.nlm.nih.gov/31630789/)). The abstract contrasts this with Diamond-Blackfan anemia.
- By contrast, RPL13 knockdown in HeLa cells does disrupt pre-rRNA processing, as cited in [PMID 37993442](https://pubmed.ncbi.nlm.nih.gov/37993442/). This suggests patient variants are not equivalent to simple loss of the protein.

**Translation (patient cells, in vitro)**
- "ribosome profile on sucrose gradient are modified, suggesting a change in translation dynamics" ([PMID 31630789](https://pubmed.ncbi.nlm.nih.gov/31630789/)). Erythroid proliferation in culture was also altered.
- In patient fibroblasts there was "a significant increase in the ratio of 60S subunits to 80S ribosomes (p = 0.007)". Global translation fell (p = 0.017), and eL13–eL28 colocalisation fell (p < 0.001) ([PMID 32916022](https://pubmed.ncbi.nlm.nih.gov/32916022/)).
- In the same cells, eL13 abundance and growth kinetics were normal.
- Limits: gradient and translation assays used only two controls, and the authors call for more replicates.

**Extra-ribosomal hypothesis**
- "Down-regulation of Rig-I or Rpl13 significantly reduces Nf-κb1 and 3'-UTR-mediated luciferase expression levels" ([PMID 23553835](https://pubmed.ncbi.nlm.nih.gov/23553835/)).
- RPL13 overexpression promoted NF-κB and IFN-β promoter activation, and knockdown had the opposite effect ([PMID 34093518](https://doi.org/10.3389/fimmu.2021.616402)).
- One study found RPL13 "is not essential for cellular global translation" but supports viral IRES-driven translation ([PMID 31619563](https://doi.org/10.1128/jvi.01679-19)).
- Jacob et al. state: "Further molecular studies are required to verify this proposed disease mechanism" ([PMID 37993442](https://pubmed.ncbi.nlm.nih.gov/37993442/)).

**Tissue context (mouse).** "RPL13 is present at high levels in chondrocytes and osteoblasts in mouse growth plates" ([PMID 31630789](https://pubmed.ncbi.nlm.nih.gov/31630789/)).

**My assessment.** Altered translation has direct patient-cell support. The NF-κB1 model does not yet. Neither has been tested in human growth plate chondrocytes, which is the main gap.

### Not available
No transcriptomic, proteomic, metabolomic, single-cell, spatial or disease-specific CRISPR screen data were found. There is no evidence of a primary metabolic or immune defect.

### Suggested terms
- **Biological process:**
  - GO:0002181 (cytoplasmic translation)
  - GO:0042273 (ribosomal large subunit biogenesis)
  - GO:0000027 (ribosomal large subunit assembly)
  - GO:0000398 (mRNA splicing, via spliceosome)
  - GO:0001958 (endochondral ossification)
  - GO:0003417 (growth plate cartilage development)
  - GO:0002062 (chondrocyte differentiation)
  - GO:0043123 (positive regulation of canonical NF-kappaB signal transduction), hypothesis only
- **Molecular function:** GO:0019843 (rRNA binding); GO:0003723 (RNA binding)
- **Cell types:**
  - CL:1000217 (growth plate cartilage chondrocyte)
  - CL:0000138 (chondrocyte)
  - CL:0000062 (osteoblast)
  - CL:0000057 (fibroblast), experimental system only

---

## 7. Anatomical Structures Affected

**Primary system.** The skeleton, with greatest involvement of the lower limbs and spine ([PMID 37993442](https://pubmed.ncbi.nlm.nih.gov/37993442/)).

| Level | Structures |
|---|---|
| Hip | UBERON:0001486 (hip joint); UBERON:0006767 (head of femur); UBERON:0007119 (neck of femur); UBERON:0001273 (ilium) |
| Knee | UBERON:0001485 (knee joint); UBERON:0000981 (femur); UBERON:0000979 (tibia) |
| Spine | UBERON:0001130 (vertebral column); UBERON:0002412 (vertebra) |
| Wrist | UBERON:0001435 (carpal bone) |
| Bone region | UBERON:0001437 (epiphysis); UBERON:0001438 (metaphysis); UBERON:0004129 (growth plate cartilage) |
| Subcellular | GO:0022625 (cytosolic large ribosomal subunit) |

**Secondary involvement.** The thorax may be narrow. One child had airway narrowing after general anaesthesia ([PMID 32916022](https://pubmed.ncbi.nlm.nih.gov/32916022/)).

**Laterality.** Usually bilateral, but it can be asymmetric. One adult had unilateral genu varum ([PMID 37993442](https://pubmed.ncbi.nlm.nih.gov/37993442/)).

---

## 8. Temporal Development

**Onset.** Usually infancy to early childhood, and insidious. Genu varum was present at birth in one patient ([PMID 37993442](https://pubmed.ncbi.nlm.nih.gov/37993442/)). Milder cases can present later, such as a 9-year-old with leg pain ([PMID 33247527](https://doi.org/10.1002/ajmg.a.61965)).

**Course by age.** No formal staging exists. This outline is assembled from individual cases.

| Age | Typical findings | Source |
|---|---|---|
| Infancy | Absent femoral head ossification; hip dysplasia | [40725227](https://doi.org/10.3390/ijms26146982) |
| About 2–4 years | Bowing, waddling gait, Blount-like tibial change, metaphyseal irregularity, coxa vara | [40725227](https://doi.org/10.3390/ijms26146982) |
| Later childhood | Perthes-like or flattened femoral heads; vertebral changes may lessen | [40725227](https://doi.org/10.3390/ijms26146982), [37993442](https://pubmed.ncbi.nlm.nih.gov/37993442/) |
| Adulthood | Early hip and knee degeneration, chronic pain | [37993442](https://pubmed.ncbi.nlm.nih.gov/37993442/) |

**Pattern.** Lifelong, with mixed improvement and worsening. Epimetaphyseal changes "progressively worsened with age" in one child ([PMID 32916022](https://pubmed.ncbi.nlm.nih.gov/32916022/)).

**Critical period.** Guided growth depends on open growth plates, so childhood is the window for that intervention. This is general reasoning, not a finding of these studies.

---

## 9. Inheritance and Population

**Epidemiology.** No prevalence or incidence estimate was found.
- By early 2023, 25 individuals from 15 families were counted ([PMID 37121912](https://doi.org/10.1111/cge.14351)).
- Adding later reports (12 + 7 + 1 + 1 + 1) gives **roughly 47 individuals in about 29 families**. This is my own tally and is approximate, because overlap between reports was not excluded.
- RPL13 was also named among rare diagnoses in 248 Indian individuals with skeletal dysplasia, without a patient count in the abstract ([PMID 39706863](https://pubmed.ncbi.nlm.nih.gov/39706863/)).
- It explained 1 of 36 families in a Turkish-led series of bilateral Perthes-like hip dysplasia ([PMID 42510156](https://doi.org/10.3390/diagnostics16142293)).

**Inheritance.** HP:0000006 (Autosomal dominant inheritance).

**Penetrance.** Incomplete, HP:0003829 (Typified by incomplete penetrance), with no numerical estimate. Two of four families showed "autosomal dominant inheritance with incomplete penetrance and variable clinical expressivity" ([PMID 32916022](https://pubmed.ncbi.nlm.nih.gov/32916022/)). Mildly affected or unaffected carriers include:
- an aunt with p.Ala178Asp, height −0.6 SD and no radiographic abnormality ([PMID 32916022](https://pubmed.ncbi.nlm.nih.gov/32916022/))
- a clinically unaffected mother with c.477+1G>T, not imaged ([PMID 32916022](https://pubmed.ncbi.nlm.nih.gov/32916022/))
- a father with c.477+5G>C, 194 cm tall, not fully imaged ([PMID 40725227](https://doi.org/10.3390/ijms26146982))

Because most of these carriers had no complete imaging, true non-penetrance may be overestimated.

**Expressivity.** Variable within and between families, even with the same variant ([PMID 37993442](https://pubmed.ncbi.nlm.nih.gov/37993442/)).

**Mosaicism** ([PMID 37993442](https://pubmed.ncbi.nlm.nih.gov/37993442/))
- Two affected siblings had c.569G>T, which was absent from both parents' blood.
- An asymptomatic father carried c.477+1G>A in 29% of blood alleles.

**Anticipation, founder effects, consanguinity, carrier frequency.** No evidence for the first three. Carrier frequency is not a meaningful measure for this dominant disorder.

**Populations and sex.** Reported ancestries include Finnish, Korean, French/Congolese, Indian, Turkish, Northern European, Hispanic, South African and Brazilian ([PMID 32916022](https://pubmed.ncbi.nlm.nih.gov/32916022/); [PMID 37993442](https://pubmed.ncbi.nlm.nih.gov/37993442/)). Both sexes are affected (7 male and 5 female in the 12-patient series), with no evidence of true sex bias.

---

## 10. Diagnostics

**Imaging.** Skeletal radiographs are central. Suggestive findings are:
- mild platyspondyly with irregular endplates
- short, broad iliac bones with serrated crests
- delayed femoral head and carpal ossification
- coxa vara
- wide, cupped, irregular metaphyses

Sources: [PMID 32916022](https://pubmed.ncbi.nlm.nih.gov/32916022/); [PMID 37993442](https://pubmed.ncbi.nlm.nih.gov/37993442/).

**Laboratory tests.** No diagnostic biomarker exists. Calcium, phosphate and IGF-1 were normal in one severe case ([PMID 39069777](https://doi.org/10.14341/probl13377)). Normal biochemistry helped exclude rickets in two others ([PMID 40725227](https://doi.org/10.3390/ijms26146982)).

**Biopsy, electrophysiology, functional tests.** No disease-specific role was found.

**Genetic testing**
- Published diagnoses came mainly from exome or genome sequencing. NCIT:C101295 (Whole Exome Sequencing).
- A skeletal dysplasia panel is reasonable if it covers RPL13, including intron 5 splice positions beyond ±2. This is my recommendation, based on c.477+3A>T and c.477+5G>C.
- RT-PCR on blood RNA can clarify splice variants ([PMID 40725227](https://doi.org/10.3390/ijms26146982)).
- Test parents even if they are healthy, using a method that can detect low-level mosaicism.
- Array, karyotype, FISH, mitochondrial and repeat-expansion tests have no established role.

**Clinical criteria.** No formal diagnostic criteria were found.

**Differential diagnosis**

| Condition | Why considered or how separated |
|---|---|
| MONDO:0016648 (multiple epiphyseal dysplasia) | Closest mimic of mild cases ([33247527](https://doi.org/10.1002/ajmg.a.61965)) |
| MONDO:0007885 (Legg-Calve-Perthes disease) | Similar femoral heads; bilateral disease should prompt genetic testing ([42510156](https://doi.org/10.3390/diagnostics16142293)) |
| MONDO:0017194 (Blount disease) | Similar tibial deformity ([40725227](https://doi.org/10.3390/ijms26146982)) |
| Rickets-like disorders | Normal biochemistry in RPL13 disease ([40725227](https://doi.org/10.3390/ijms26146982)) |
| MONDO:0008322 (pseudoachondroplasia) | Tested for in one patient ([40725227](https://doi.org/10.3390/ijms26146982)) |
| MONDO:0018938 (mucopolysaccharidosis type 4) | Lysosomal enzyme testing ([40725227](https://doi.org/10.3390/ijms26146982)) |
| MONDO:0015799 (Smith-McCort dysplasia) | Similar vertebral and iliac features ([40725227](https://doi.org/10.3390/ijms26146982)) |
| Type II collagenopathies; matrilin-3 SEMD | COL2A1 negative in both, MATN3 non-contributory in the one tested ([23956136](https://doi.org/10.1002/ajmg.a.36132)) |
| MONDO:0015253 (Diamond-Blackfan anemia) | A ribosomopathy with haematological disease, which is absent here ([32916022](https://pubmed.ncbi.nlm.nih.gov/32916022/)) |

**Screening.** No newborn or population screening was found. Cascade testing of relatives is appropriate.

---

## 11. Outcome / Prognosis

**Survival.** No survival data exist. One affected woman was alive at 64 ([PMID 37993442](https://pubmed.ncbi.nlm.nih.gov/37993442/)). One severely affected boy died at age 3; the extracted text gave no cause ([PMID 32916022](https://pubmed.ncbi.nlm.nih.gov/32916022/)). This is not enough to infer reduced life expectancy.

**Morbidity**
- Early hip disease is the main documented adult complication. Two related reports describe bilateral hip replacement at 35 (with three later right-hip revisions) and hip replacement at 56 ([PMID 37993442](https://pubmed.ncbi.nlm.nih.gov/37993442/)).
- Affected parents in two other families had early hip arthroplasty or severe lower-limb osteoarthritis ([PMID 40725227](https://doi.org/10.3390/ijms26146982)).
- Chronic hip, knee, ankle or back pain is recurrent across families.

**Respiratory.** One infant needed ventilation from day 1 and tracheostomy at 1 month. The authors considered pregnancy complications a possible alternative cause ([PMID 39069777](https://doi.org/10.14341/probl13377)).

**Prognostic factors**
- None are validated. Variant type does not reliably predict severity.
- c.477+1G>A occurs with both normal height ([PMID 33247527](https://doi.org/10.1002/ajmg.a.61965)) and −3.2 SDS ([PMID 37993442](https://pubmed.ncbi.nlm.nih.gov/37993442/)).
- c.548G>A spans −0.6 to −5.8 SDS ([PMID 37993442](https://pubmed.ncbi.nlm.nih.gov/37993442/)).

---

## 12. Treatment

No disease-modifying therapy or treatment guideline was found. Care is supportive and orthopaedic, supported only by case-level evidence.

| Intervention | Evidence | NCIT term |
|---|---|---|
| Guided growth (8-plate, temporary hemiepiphysiodesis) | Used for varus and valgus knees. It "partially restored severe genu valgum" in one child ([37993442](https://pubmed.ncbi.nlm.nih.gov/37993442/)); also used from about age 3 ([40725227](https://doi.org/10.3390/ijms26146982)) | NCIT:C16186 (Orthopedic Surgical Procedure) |
| Femoral or tibial osteotomy | Performed at 3 and 7 years in two children ([40725227](https://doi.org/10.3390/ijms26146982)) | NCIT:C51903 (Osteotomy) |
| Hip replacement | Adults with degenerative disease ([37993442](https://pubmed.ncbi.nlm.nih.gov/37993442/)) | NCIT:C157876 (Hip Replacement) |
| Patellar stabilisation | One patient at age 8 ([37993442](https://pubmed.ncbi.nlm.nih.gov/37993442/)) | NCIT:C16186 (Orthopedic Surgical Procedure) |
| Growth hormone | One patient; no lasting benefit (below) | NCIT:C837 (Somatropin) |
| Physical therapy | No disease-specific study found; reasonable supportive care | NCIT:C15302 (Physical Therapy) |

**Growth hormone.** One girl received 0.06 mg/kg/day from age 5 to 15. Height rose from −3.1 to −2.25 SDS in the first year, but final height was −3.1 SDS. The authors concluded that "GH treatment probably had no significant effect on the final height" ([PMID 37993442](https://pubmed.ncbi.nlm.nih.gov/37993442/)).

**Timing of knee surgery.** Blount-like deformity may resolve with age, yet the same report describes surgery at about 3 years ([PMID 40725227](https://doi.org/10.3390/ijms26146982)). No comparison of early surgery with observation exists.

**Anaesthesia.** Airway narrowing after general anaesthesia was noted in one child ([PMID 32916022](https://pubmed.ncbi.nlm.nih.gov/32916022/)). Pre-operative airway assessment seems prudent.

**Incidental condition.** The boy with congenital hypothyroidism takes levothyroxine, CHEBI:18332 (L-thyroxine). This does not treat the skeletal disease.

**Advanced or experimental therapy.** No gene, cell, RNA-based or targeted therapy was found. ClinicalTrials.gov returned no studies for [RPL13](https://clinicaltrials.gov/api/v2/studies?query.term=RPL13&pageSize=20) or [spondyloepimetaphyseal dysplasia](https://clinicaltrials.gov/api/v2/studies?query.cond=spondyloepimetaphyseal%20dysplasia&pageSize=20). No pharmacogenomic guidance was found.

---

## 13. Prevention

**Primary prevention.** None is known, since the disease is genetic and often de novo.

**Genetic counselling.** NCIT:C15240 (Genetic Counseling). Key points:
- An affected person has a 50% chance of passing on the variant, the standard autosomal dominant risk. Severity cannot be predicted from the variant.
- After an apparently de novo case, recurrence risk is above zero because of documented parental mosaicism ([PMID 37993442](https://pubmed.ncbi.nlm.nih.gov/37993442/)).
- A healthy parent can carry the variant ([PMID 32916022](https://pubmed.ncbi.nlm.nih.gov/32916022/)).

**Prenatal testing.** Feasible when the familial variant is known. In one pregnancy of an affected woman, the fetus was shown not to carry it ([PMID 38684306](https://doi.org/10.3760/cma.j.cn511374-20220329-00173)). Preimplantation testing is possible in principle, but no reported use was found.

**Secondary and tertiary prevention.** No surveillance guideline was found. Reasonable measures, by clinical judgement, are growth monitoring, periodic hip, knee and spine review, and early referral for pain or malalignment.

**Immunisation, environmental and public health measures.** Not applicable.

---

## 14. Other Species / Natural Disease

**Natural disease.** No naturally occurring RPL13 disease in animals was found. The OMIA query failed, so absence is **not confirmed**. The disease is not transmissible.

**Orthologues** ([UniProt](https://rest.uniprot.org/uniprotkb/search?query=gene_exact:rpl13+AND+(organism_id:7955+OR+organism_id:10090+OR+organism_id:10116)&fields=accession,id,organism_name,xref_geneid&format=json); one-to-one in Ensembl)

| Species | NCBI Gene | UniProt |
|---|---|---|
| NCBITaxon:9606 (Homo sapiens) | 6137 | P26373 |
| NCBITaxon:10090 (Mus musculus) | 270106 | P47963 |
| Rat | 81765 | P41123 |
| NCBITaxon:7955 (Danio rerio) | 378961 | Q90Z10 |

---

## 15. Model Organisms

### Zebrafish rpl13 mutant (CRISPR-Cas9)

This is the only disease-focused animal model found ([PMID 32916022](https://pubmed.ncbi.nlm.nih.gov/32916022/)).

- **Allele:** c.571_577del, p.Leu191Alafs*32, in exon 6. It extends the C-terminus by 11 amino acids and was studied in homozygotes.
- **Expression:** mRNA fell 62% (p = 0.02) but eL13 protein fell only 14% (p = 0.006).
- **Viability:** no significant loss of homozygotes up to 1 month.
- **Phenotype:** "our rpl13 mutant zebrafish model, generated by CRISPR-Cas9 editing, showed cartilage deformities". These were in craniofacial cartilage at 5 and 7 days and 1 month. Swim bladder inflation was delayed but recovered, and size distribution shifted at 1 month.
- **Recapitulation:** partial. It captures abnormal cartilage and some effect on size.
- **Limits:** the patients are heterozygous and the fish homozygous. The variant is not a patient variant, and adult fish were not characterised. The authors state it "does not fully reproduce the patients' molecular defects".

### Mouse
- No published knock-in or phenotyped Rpl13 mouse for this disease was found.
- MGI lists six alleles ([MGI:105922](https://www.informatics.jax.org/marker/MGI:105922)). IMPC production was withdrawn and has no phenotype data ([IMPC](https://www.ebi.ac.uk/mi/impc/solr/gene/select?q=marker_symbol:Rpl13&wt=json)).
- Wild-type mouse growth plates have been used for expression studies only ([PMID 31630789](https://pubmed.ncbi.nlm.nih.gov/31630789/)).

### Cell models
- Patient fibroblasts show ribosome and translation changes ([PMID 32916022](https://pubmed.ncbi.nlm.nih.gov/32916022/)).
- HeLa knockdown models loss of eL13, not the patient variants ([PMID 37993442](https://pubmed.

The report was cut off by a safety classifier partway through section 15, in the cell models part. I don't know what triggered it, and I won't restate the withheld part.

- **What you have:** Sections 1–14 and most of section 15 (the zebrafish and mouse models) are above. The cell model entries and anything after them are missing, so treat the report as incomplete.
- **Before you load it into the knowledge base:**
  - Check the quotes against the original papers. I read those papers through a page-reading tool, not directly.
  - The total of about 47 patients in 29 families is my own tally. Some patients may be counted twice across reports.
  - Points marked as inference, such as how the p.Arg167Ter variant acts, are my reasoning and not published findings.
- **Sources I couldn't open:** OMIM, Orphanet, gnomAD constraint scores, OMIA, and the full text of the 2019 gene-discovery paper (PMID 31630789) and the 2023 series of 11 patients (PMID 37121912). If you have library access, start with those two papers. They are the most likely to fill the gaps in per-patient detail and phenotype frequencies.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 24 |
| Resolved | 21 |
| Unresolved (possible confabulation) | 3 |
| Unverifiable | 0 |
| Quoted claims checked | 14 |
| Quoted claims found in source | 14 |
| Quoted claims **not** found in source | 0 |
| Quoted claims with nothing to check against | 2 |
| References weighed for topical relevance | 21 |
| On topic | 18 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.14341/probl13377` (10 mentions) - Identifier did not resolve to a record
- `DOI:10.1111/cge.14351` (7 mentions) - Identifier did not resolve to a record
- `DOI:10.3760/cma.j.cn511374-20220329-00173` (3 mentions) - Identifier did not resolve to a record

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1111/cge.14351`: "in intron 5 and exon 6"
  - Reference did not resolve, so the quote could not be checked
- `DOI:10.1111/cge.14351`: "Some of the skeletal features improved during the course of this condition, whilst others worsened"
  - Reference did not resolve, so the quote could not be checked

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 81 |
| Resolved | 78 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 62 |
| Terms named correctly | 62 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:618728` (1 mention)
- `MGI:105922` (3 mentions)

78 of 81 terms resolved to a current term; the rest could not be looked up either way.