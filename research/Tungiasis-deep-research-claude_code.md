---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-11-30T01:57:07.431094'
end_time: '2026-11-30T02:02:11.318634'
duration_seconds: 303.89
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Tungiasis
  mondo_id: MONDO:0019498
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Tunga penetrans disease or disorder; Tunga penetrans infectious disease;
    Tunga penetrans caused disease or disorder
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
  web_search_requests: 8
  num_turns: 14
  total_cost_usd: 1.09761538
  session_id: 0f3a5e89-29e3-4a74-9835-dc3360027021
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 49
  retrieval_calls: 47
  assistant_text_blocks: 5
citation_count: 24
reference_validation:
  total_references: 61
  verified: 61
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 37
  quotes_valid: 36
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:38776337
  relevance_assessed: 61
  on_topic: 55
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 38
  verified: 36
  not_found: 0
  obsolete: 2
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_variant: 1
  obsolete_terms:
  - term_id: HP:0002355
    ontology_label: obsolete Difficulty walking
    replaced_by: HP:0001288
  - term_id: GO:0005615
    ontology_label: obsolete extracellular space
    replaced_by: GO:0005576
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Tungiasis
- **MONDO ID:** MONDO:0019498 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Tunga penetrans disease or disorder; Tunga penetrans infectious disease; Tunga penetrans caused disease or disorder
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Tungiasis** covering all of the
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

Let me try PubMed E-utilities directly for PMIDs and abstracts.

I'll run the new requests now, starting with the known PMIDs and the E-utilities searches for the topics that need PMIDs.

The first batch of E-utilities results is in. Next I'll fetch abstracts for the candidate PMIDs from the searches (histopathology, Muehlen and the 2005 Heukelbach candidates, rat, imported cases, pregnancy/HIV/genetics, and Elson).

## Follow-up request: E-utilities results and OLS lookups

Items 1-11 and the two OLS lookups are below. Quotes are verbatim from the fetched records and each is under 125 characters. Where a requested item had no matching paper, I say so.

### 1. Buckendahl J, 2010, PLoS Negl Trop Dis
- PMID **21085467**. "Control of tungiasis through intermittent application of a plant-based repellent: an intervention study in a resource-poor community in Brazil."
- "This reduced the number of embedded sandfleas to 0 in 98% of the participants."
- "tungiasis-associated morbidity can be minimized through the intermittent application of a plant-based repellent."

### 2. Nordin P, 2017, Trop Med Health (s41182-017-0046-9)
- PMID **28293130**. Author list is Nordin P, Thielecke M, Ngomi N, Mudanga GM, Krantz I, Feldmeier H. "Treatment of tungiasis with a two-component dimeticone: a comparison between moistening the whole foot and directly targeting the embedded sand fleas."
- "the dimeticone caused more than 95% of embedded sand fleas to lose all signs of viability within 7 days"
- "The targeted application killed embedded sand fleas more rapidly compared to when the whole foot was covered."

### 3. Histopathology
- **Feldmeier H, 2004**, Parasitol Res 94(4):275-282, PMID **15368123**. "Investigations ... IV. Clinical and histopathology." This is the Fortaleza clinical and histology series (86 patients, 109 biopsied lesions).
  - "One hundred and nine lesions were biopsied and examined by histological sectioning."
  - "Tungiasis causes a broad spectrum of clinical histopathological alterations"
- **Marin RE, 2015**, J Vet Diagn Invest, PMID **25525141**. Histopathology of bovine tungiasis in Argentina. "Histologically, the skin showed diffuse papillary epithelial hyperplasia with severe orthokeratotic hyperkeratosis."
- The Fortaleza six-case pathology series, and any Smith or Procop paper, were not found.
- Feldmeier 2007 is a rat natural-history paper with histopathology (PMID 17851690). See item 4.

### 4. Rat tungiasis, Brazil and Nigeria
- **Feldmeier H, 2007**, Parasitol Res, PMID **17851690**. "Investigations ... VI. Natural history of the infestation in laboratory-raised Wistar rats."
  - "The study indicates that the Wistar rat is an appropriate model for the study of clinical and pathological aspects of tungiasis."
- **Buckendahl J, 2012**, Am J Trop Med Hyg, PMID **22764302**. "Topographic distribution of the sand flea Tunga penetrans in Wistar rats and humans in two endemic areas in Brazil."
  - "The Wistar rat model mirrors human tungiasis in topographic distribution."
- **Witt L, 2007**, Am J Trop Med Hyg, PMID **17426167**. "Infestation of Wistar rats with Tunga penetrans in different microenvironments."
  - "transmission of T. penetrans seems to occur mainly outdoors."
- **Feldmeier H, 2004**, Parasitol Res, PMID **15549386**. "Investigations ... V. Cytokine concentrations in experimentally infected Wistar rats."
  - "We conclude that the Wistar rat is an appropriate model to study immune responses in tungiasis."
- **Ugbomoiko US, 2008**, Trop Doct, PMID **18820191**. "Pigs are the most important animal reservoir for Tunga penetrans (jigger flea) in rural Nigeria." This is the closest Nigeria match to item 7. The rat data are in the abstract.
  - "Rattus rattus (29.4%; median = 2)"
  - "pigs are its most important animal reservoir in this endemic community"
- Linardi rat papers and Pilger 2008 were not found.

### 5. Heukelbach 2005 review
- The title in the request does not match. "Revision on tungiasis: treatment options and prevention" is a 2006 paper, not 2005.
  - **Heukelbach J, 2006**, Expert Rev Anti Infect Ther, PMID **16441216**. "Revision on tungiasis: treatment options and prevention."
    - "Probably the best approach to reduce tungiasis-associated morbidity in heavily affected individuals is the application of a repellent"
    - "There are no drugs available with proven effectiveness."
  - **Heukelbach J, 2005**, Rev Inst Med Trop Sao Paulo 47(6):307-13, PMID **16553319**. "Tungiasis." This is the 2005 historical review.
    - "In this review, a historical overview on tungiasis is given."

### 6. Brazilian community prevalence
- **Muehlen M, 2003**, Parasitol Res 90(6):449-55, PMID **12768415**. "Investigations ... II. Prevalence, parasite load and topographic distribution of lesions in the population of a traditional fishing village."
  - "The overall prevalence of infestation was 51.3% (95% CI: 47.0-55.5)."
  - The abstract does not give a periungual percentage. The topographic figure is not in the abstract.
- **Heukelbach J, 2005**, Am J Trop Med Hyg 72(2):145-9, PMID **15741550**. "Seasonal variation of tungiasis in an endemic community."
  - "54.4% in September (peak of the dry season)"
- **Heukelbach J, 2004**, Bull World Health Organ, PMID **15375445**. "Selective mass treatment with ivermectin to control intestinal helminthiases and parasitic skin diseases..."
  - "tungiasis 51.3%, 52.1% and 31.2%" (before, 1 month, and 9 months after treatment)
- **Muehlen M, 2006**, Trans R Soc Trop Med Hyg, PMID **16297946**. "Identifying risk factors for tungiasis and heavy infestation in a resource-poor community in northeast Brazil."
  - "occurrence of tungiasis and heavy infestation were significantly related to poor housing conditions"
- For periungual distribution, the only figure retrieved is from the rat-comparison paper (item 4). It reports "In humans, 76% of all lesions were located periungually." That is a different study.

### 7. Ugbomoike 2007, Nigeria
- The author-name search for "Ugbomoike US" returned zero results.
- The closest paper is **Ugbomoiko US, 2008**, Trop Doct, PMID **18820191** (item 4). Its abstract has no age distribution.
- No 2007 Ugbomoike tungiasis paper was found.

### 8. Imported tungiasis with sex or age patterns
- **Veraldi S, 2007**, Int J Dermatol, PMID **17910715**. "Imported tungiasis: a report of 19 cases and review of the literature." This is the only record with a sex and age breakdown.
  - "Thirteen patients were males (68.4%) and 6 females (31.6%)."
  - "The age ranged from 3 to 71 years (average age: 37.8 years)."
- **Fotas T, 2026**, Trop Med Infect Dis, PMID **42347554**. "Imported Tungiasis in Greece: Secondary Household Transmission and Transient Mixed Liver Enzyme Elevation."
  - "Seven Greek men residing in Attica developed tungiasis following occupational exposure in Tanzania"
- **Feldmeier H, 2023**, Travel Med Infect Dis, PMID **39492439**. "Travel- and migration-associated epidermal parasitic skin diseases. A review." No sex or age figures.
  - "Outbreaks with up to 36 cases occurred in groups of adventure-travelers."
- **Gayoso-Cantero D, 2026**, PMID **42419580**. Spanish +Redivi cutaneous-syndrome study. Tungiasis is not reported with sex or age.
  - "Arthropod bites, animal bites, cutaneous larva migrans, and tungiasis were significantly more frequent in travelers"
- Other imported-case records (PMIDs 42535694, 39991400, 35489409, 39151031, 33969417) have no sex or age data in the abstract.

### 9. Wafula ST, 2016, Pan Afr Med J (PMID 27642416)
- "Prevalence and risk factors associated with tungiasis in Mayuge district, Eastern Uganda." Doi 10.11604/pamj.2016.24.77.8916.
- "The prevalence of tungiasis was 22.5%."
- "Having dirty feet (AOR 3.86, CI (1.76-8.34))"
- "Majority (90.5%)of the participants used a pin, needle, or thorn to remove sand flea"

### 10. Pregnancy, HIV or immunodeficiency, and host genetics
- **Pregnancy**: no tungiasis-pregnancy paper was found.
- **HIV or immunodeficiency**: no study of tungiasis in HIV or immunodeficient people was found. The closest hits are a GeoSentinel travel-illness review (PMID 24585698) and a refugee-camp case series (PMID 31281659), which mention HIV only as a risk of self-extraction.
- **Host genetics**: no tungiasis host-genetic susceptibility study was found. A 2026 podoconiosis paper (PMID 41810117) suggests genetic screening for podoconiosis, not tungiasis.

### 11. Elson L, risk factors (Kenya, caregiver, poverty)
- **Elson L, 2026**, BMC Public Health, PMID **41526872**. Kenya case-control. "Beyond poverty, tungiasis is associated with family characteristics and parenting behavior: a case control study in Kenya."
  - "This study identifies novel risk factors for tungiasis beyond poverty"
  - "Caregiver stress scores were positively associated with infection risk across sexes"
- **Elson L, 2026**, Trop Med Health, PMID **41772637**. Karamoja, Uganda (not Kenya). "Individual and household factors associated with tungiasis in a marginalized population in Karamoja, northeastern Uganda."
  - "a caregiver who did not show affection to their child"
- **Elson L, 2023**, Infect Dis Poverty, PMID **37723532**. National Kenya survey.
  - "For the first time we demonstrate an association with attending public schools rather than private schools"
- **Elson L, 2019**, PLoS Negl Trop Dis, PMID **31095558**. Kilifi County II.
  - "The highest risk of disease was associated with the socio-economic circumstances of the individual student at home."
- **Wiese S, 2017**, PLoS Negl Trop Dis, PMID **28991909**. Kilifi County I.
  - "characteristics of poverty determine the occurrence and the severity of tungiasis"
- **Gitau AK, 2021**, Pan Afr Med J, PMID **34659604**. Kandara, Kenya case-control on domestic animals (not Elson).
  - "there is a very high association between domestic animals and occurrence of tungiasis in Kandara sub-county."

### OLS lookups
- **MONDO**: MONDO:0019498, label "tungiasis." Description: "An disease or disorder caused by infection with Tunga penetrans." The response lists related synonyms including "Tunga penetrans" and "chigger flea." It does not show xrefs, so ICD-10 or MeSH mappings were not returned.
- **DOID**: DOID:0050266, label "tungiasis." Description: "A parasitic ectoparasitic infectious disease that is an inflammatory skin disease caused by the parasitic infestation of the female chigoe flea, Tunga penetrans in animals and humans." It also does not show xrefs.
- ICD-10 B88.1 is not confirmed by either response.

## URLs read
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=21085467,28293130,27642416&rettype=abstract&retmode=text
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=15368123,16297946,12768415,15375445,16553319,16441216,16228267,16107235,15741550&rettype=abstract&retmode=text
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=22764302,18820191,17823833,17851690,17426167,17010927,15824903,15642011,15641998,15549386&rettype=abstract&retmode=text
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=42853255,42535694,42419580,42347554,39991400,39492439,39151031,35489409,34458071,33969417&rettype=abstract&retmode=text
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=41810117,40831688,40567146,34659604,32227343,31281659,30976966,28886013,25525141,24585698&rettype=abstract&retmode=text
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=41781022,41772637,41526872,40480665,39962442,37723532,36941724,31095558,28991909&rettype=abstract&retmode=text
- E-utilities esearch (JSON): histopathology; rat; Heukelbach 2005 and review; Muehlen; Ugbomoike; imported tungiasis; pregnancy, HIV, genetics; Elson
- https://www.ebi.ac.uk/ols4/api/search?q=tungiasis&ontology=mondo
- https://www.ebi.ac.uk/ols4/api/search?q=tungiasis&ontology=doid

I've finished retrieving sources and am now writing the report.

# Tungiasis (MONDO:0019498): disease characteristics report

**How I read the request:** Tungiasis is an ectoparasitic infestation, not a genetic disease. **It has no causal human gene.** The cause is the female sand flea *Tunga penetrans* (and, rarely in humans, *T. trimamillata*). The genetics sections (4, 9 and the genetic parts of 10) are therefore marked "not applicable", and the report says where no host-genetic data could be found. All PMIDs and quotes below were retrieved in this session from PubMed/E-utilities, PMC, WHO or OLS. Anything I could not retrieve is labelled as such.

---

## 1. Disease information

**Overview.** WHO describes tungiasis as "a skin disease caused by adult female sand fleas that burrow into the skin mostly of the feet." The resulting "inflammation and bacterial infections can cause immense pain and itching, difficulty walking, sleeping and concentrating on school or work" ([WHO fact sheet](https://www.who.int/news-room/fact-sheets/detail/tungiasis)). Feldmeier et al. call it a neglected parasitic skin disease. In their account, the inflammatory response around viable, dead or decaying embedded fleas underlies its clinical and pathological manifestations (PMID 25356978; [PMC4214674](https://pmc.ncbi.nlm.nih.gov/articles/PMC4214674)).

**Identifiers**

| Resource | ID | Status |
|---|---|---|
| MONDO | MONDO:0019498, "tungiasis": "An disease or disorder caused by infection with Tunga penetrans" | Retrieved (OLS) |
| Disease Ontology | DOID:0050266: "an inflammatory skin disease caused by the parasitic infestation of the female chigoe flea, Tunga penetrans in animals and humans" | Retrieved (OLS) |
| ICD-10 | B88.1 (Tungiasis) | **Not retrieved this session.** Commonly used, but verify. |
| ICD-11 / MeSH / Orphanet | — | Not retrieved. OLS returned no xrefs. Verify in the source databases. |
| OMIM | Not applicable (not a Mendelian disease) | — |

**Synonyms:** sand flea disease, jigger (East Africa), chigoe/chigger flea infestation, *nigua*/*bicho-de-pé* (Latin America); MONDO synonyms "Tunga penetrans disease or disorder" and "Tunga penetrans infectious disease".

**Source type:** The knowledge comes from aggregated, population-level field studies (cross-sectional surveys, cohorts, small RCTs) and case series. None of it is EHR-derived.

**Policy status:** Tungiasis was added to WHO's NTD portfolio in 2017 and is included in the NTD road map 2021–2030. WHO notes that "over 1 billion people live in areas suitable for transmission, but no country conducts routine surveillance" ([WHO](https://www.who.int/news-room/fact-sheets/detail/tungiasis)).

## 2. Etiology

**Causal factor (infectious):** Penetration of the skin by the gravid female *Tunga penetrans* (Siphonaptera: Tungidae). *T. trimamillata* has been established in Brazil, "parasitizing cattle, goat, sheep, swine, and man" (Linardi 2013, PMID 23797275).

**Environmental and social risk factors (human evidence)**
- **Poverty and housing.** In northeast Brazil, "occurrence of tungiasis and heavy infestation were significantly related to poor housing conditions" (Muehlen 2006, PMID 16297946). In Kenya, "characteristics of poverty determine the occurrence and the severity of tungiasis" (Wiese 2017, PMID 28991909), and "The highest risk of disease was associated with the socio-economic circumstances of the individual student at home" (Elson 2019, PMID 31095558). A national Kenyan survey found an association "with attending public schools rather than private schools" (Elson 2023, PMID 37723532).
- **Animal reservoirs.** In Bugiri, Uganda, "pigs were identified as the most important animal hosts of T. penetrans", and "Animal tungiasis increased the odds of occurrence of human cases in households six fold" (Mutebi 2015, PMID 26473360). In Nigeria, "pigs are its most important animal reservoir", and *Rattus rattus* was infested at 29.4% (Ugbomoiko 2008, PMID 18820191). In Kandara, Kenya, a case-control study reported "a very high association between domestic animals and occurrence of tungiasis" (Gitau 2021, PMID 34659604).
- **Hygiene and footwear.** In Mayuge, Uganda, prevalence was 22.5%, with "Having dirty feet (AOR 3.86, CI (1.76-8.34))" a risk factor (Wafula 2016, PMID 27642416). A study cited in Ugandan work also lists lack of regular shoe use, earthen walls and floors, and sharing living quarters with animals (secondary snippet, [ORA Oxford](https://ora.ox.ac.uk/objects/uuid:52aeafd8-4e66-4d1c-b79f-d7532019674e/files/rkk91fn90v); primary source not verified).
- **Family and psychosocial factors.** "Caregiver stress scores were positively associated with infection risk across sexes" (Elson 2026, BMC Public Health, PMID 41526872). In Karamoja, Uganda, a risk factor was "a caregiver who did not show affection to their child" (Elson 2026, PMID 41772637).
- **Season.** Prevalence peaked at "54.4% in September (peak of the dry season)" in a Brazilian community (Heukelbach 2005, PMID 15741550).
- **Transmission setting.** In rats, "transmission of T. penetrans seems to occur mainly outdoors" (Witt 2007, PMID 17426167).

**Genetic risk and protective factors:** None identified. A targeted PubMed search found no host-genetic susceptibility study, and there are no GWAS Catalog, ClinVar or ClinGen entries.

**Protective factors (environmental):** Regular use of a coconut-oil-based plant repellent (Zanzarin®) (PMID 21085467; see §13), private-school attendance and better household socio-economic status (PMIDs 37723532, 31095558), and caregiver affection (PMID 40920811).

**Gene–environment interactions:** No data available.

## 3. Phenotypes

The Fortaleza cohort studies give the clinical spectrum (PMIDs 12756541, 15368123, 17058108, 12967492). "The degree of acute morbidity is directly related to the number of embedded sand fleas" (Kehr 2007, PMID 17058108).

| Phenotype | Type | Suggested HPO | Frequency / characteristics | Evidence |
|---|---|---|---|---|
| Papule or nodule with a central black dot; white halo (stage 3) | Sign | HP:0200034 Papule; HP:0025474 Erythematous papule | Universal (defining lesion) | PMID 12756541 |
| Periungual localisation on the toes | Sign/site | — (UBERON:0001466 pedal digit; nail fold) | "In humans, 76% of all lesions were located periungually" | PMID 22764302 |
| Pruritus | Symptom | HP:0000989 Pruritus | Common. Itching is a major complaint. | WHO; PMID 25356978 |
| Pain | Symptom | HP:0012531 Pain | Common. "immense pain". | WHO |
| Erythema and oedema (periungual) | Sign | HP:0010783 Erythema; HP:0000969 Edema | Common in acute disease; part of the acute severity score | PMIDs 17058108, 30270889 |
| Desquamation, fissures, ulcers | Sign | HP:0040189 Scaling skin; HP:0200042 Skin ulcer | Chronic sequelae of reinfection | PMID 30270889 |
| Nail deformity and nail loss | Sign | HP:0001597 Abnormality of the nail; HP:0001806 Onycholysis | Chronic | PMID 30270889 |
| Secondary bacterial infection, suppuration | Sign/complication | HP:0200042; HP:0001010 | "signs of superinfection were observed in 29%" of a prospective Brazilian series | Secondary snippet ([CDC EID](https://wwwnc.cdc.gov/eid/article/9/8/03-0041)) |
| Difficulty walking | Functional | HP:0002355 Difficulty walking | Reported in heavy infestation | WHO; PMID 12967492 |
| Sleep disturbance | Symptom | HP:0002360 Sleep abnormality | Reported in the QoL studies | PMID 40920811 |
| Shame, sadness, stigma | Behavioural | HP:0100754 Mania (n/a) → use HP:0000716 Depressivity | Reported | PMID 40920811 |
| Impaired neurocognition | Behavioural | HP:0100543 Cognitive impairment | "tungiasis is associated with poor neurocognitive functioning in children" | PMID 37964353 |
| Low weight-for-age | Lab/anthropometric | HP:0004325 Decreased body weight | Lower WAZ than in uninfected pupils | PMID 38776337 |

*The behavioural HPO row is a weak mapping. Prefer free-text "shame/stigma".*

**Onset, severity and course.** Onset can be at any age. The burden is highest in school-age children and the elderly in endemic communities. Severity ranges from mild to severe and tracks parasite load: "we identified 16 persons infested with an extremely high number of parasites" and "tungiasis may develop into severe disease" (Feldmeier 2003, PMID 12967492). Each lesion is self-limited, but disease becomes chronic with frequent reinfection (PMID 37964353).

**Quality of life.** "The parasitic skin disease tungiasis considerably impairs life quality in children in rural Kenya", and "Four weeks after curative treatment, life quality had improved significantly" (Wiese 2018, PMID 29309411). Among infected children, "62.4% had TLQI scores reflecting a moderate to very high impact" (Elson 2025, PMID 40920811). Tungiasis is also linked to "poor nutrition status, absenteeism, poor school performance" (Elson 2024, PMID 38776337).

## 4. Genetic / molecular information (host)

**Not applicable.** There are no causal human genes, pathogenic variants, modifier genes, epigenetic or chromosomal findings. No tungiasis entries exist in ClinVar or OMIM, and the PubMed search returned no host-genetic studies.

Pathogen molecular data: *T. penetrans* carries *Wolbachia* endobacteria (16S rDNA, *ftsZ*, *wsp*), with "high similarity to the respective sequences of endosymbionts of filarial nematodes" (Fischer 2002, PMID 12856318). A PCR identification method exists (Amugune 2022, PMID 36661934). **No *T. penetrans* genome or transcriptome paper was found.**

## 5. Environmental information

- **Infectious agent:** *Tunga penetrans* (NCBI Taxonomy ID not retrieved this session); *T. trimamillata* occasionally (PMID 23797275). Endosymbiont: *Wolbachia* (PMID 12856318).
- **Environment:** Sandy or earthen floors, dry season, outdoor peridomestic transmission, and animal reservoirs (pigs, dogs, rats, cattle) (PMIDs 15741550, 17426167, 26473360, 18820191).
- **Lifestyle:** Barefoot walking, poor foot hygiene, and self-extraction with "a pin, needle, or thorn" (90.5% of respondents in Mayuge, PMID 27642416). Self-extraction risks superinfection and, where instruments are shared, a theoretical risk of bloodborne transmission (mentioned in PMID 31281659's context; not quantified).
- **Toxins and occupational exposure:** Not relevant, except for travel or occupational exposure in endemic areas (PMID 42347554).

## 6. Mechanism / pathophysiology

**Causal chain**
1. The gravid female *T. penetrans* penetrates the epidermis, usually on the periungual toe skin (stage 1). Most lesions are periungual (PMIDs 12756541, 22764302).
2. The flea anchors in the stratum corneum and granulosum. It feeds on host blood and hypertrophies (neosomy) into a pea-sized structure over about 1–2 weeks (stage 2, "beginning hypertrophy"). This **leads to** mechanical compression of the surrounding epidermis and dermis (PMIDs 12756541, 15368123).
3. Hypertrophy and egg expulsion (white halo stage 3, over about 2–3 weeks) **result in** a local inflammatory infiltrate. Clinically this appears as erythema, oedema, pain and itch (PMIDs 15368123, 17058108).
4. **Branch A, host immune activation:** a systemic mixed Th1/Th2 response. "tungiasis causes a mixed Th1 and Th2 immune response", with "significantly increased concentrations of the pro-inflammatory cytokines IFN-gamma and TNF-alpha" (PMID 14574559, human). The same was shown in rats (PMID 15549386).
5. **Branch B, flea death and *Wolbachia*:** When the flea dies in situ (stage 4, involution), *Wolbachia*-derived molecules are released. It is **proposed (inferred, not directly demonstrated)** that this amplifies inflammation (PMIDs 12856318, 25356978). Humans "with tungiasis are exposed to Wolbachia" (PMID 12856318).
6. **Branch C, barrier breach:** The breach plus scratching or self-extraction **leads to** secondary bacterial infection, suppuration and abscess (29% superinfection in one Brazilian series, [CDC EID](https://wwwnc.cdc.gov/eid/article/9/8/03-0041)). The risk of tetanus is acknowledged by routine prophylaxis: "In all patients tetanus prophylaxis was made" (PMID 17910715).
7. The carcass is sloughed by epidermal repair (stage 5, residues). One cycle takes "4-6 weeks" (PMID 12756541).
8. Repeated reinfection with many fleas **leads to** chronic sequelae: hyperkeratosis, fissures, ulcers, nail deformation and loss (PMID 30270889). These in turn **result in** impaired mobility, poor sleep, stigma and school absence. The links to neurocognitive deficits and poor nutrition are associations; causality is **not established** (PMIDs 37964353, 38776337).

**Histopathology.** "Tungiasis causes a broad spectrum of clinical histopathological alterations" (109 biopsied lesions; Feldmeier 2004, PMID 15368123). Bovine lesions show "diffuse papillary epithelial hyperplasia with severe orthokeratotic hyperkeratosis" (PMID 25525141).

**Ontology suggestions**
- GO: GO:0006954 inflammatory response; GO:0042092 type 2 immune response; GO:0002286 T cell activation involved in immune response; GO:0032640 tumor necrosis factor production; GO:0032609 type II interferon production; GO:0042060 wound healing; GO:0031424 keratinization.
- CL: CL:0000312 keratinocyte; CL:0000775 neutrophil; CL:0000771 eosinophil; CL:0000084 T cell; CL:0000235 macrophage.

**Not found:** omics data (transcriptomic, proteomic, metabolomic), single-cell or spatial studies, and CRISPR screens.

## 7. Anatomical structures affected

- **Primary organ:** skin (UBERON:0002097), especially the foot (UBERON:0002387), toes (UBERON:0001466 pedal digit), nail fold and periungual skin (UBERON:0001705 nail), the sole and heel (UBERON:0008338 plantar part of pes), and the epidermis (UBERON:0001003). Ectopic sites (hands, elbows, buttocks) occur in heavy infestation (PMID 12967492, case-series context).
- **Tissue and cell level:** stratified squamous epidermis (keratinocytes, CL:0000312) and the dermal inflammatory infiltrate.
- **Subcellular:** not applicable. A suggested GO cellular component is the extracellular space (GO:0005615), as the site of the inflammatory milieu.
- **Lateralisation:** Usually bilateral and multifocal in endemic disease, matching the periungual distribution reported (PMID 22764302).
- **Secondary involvement:** soft-tissue infection, and rarely systemic infection. Generalised inflammation was seen in 2% in a Brazilian series (secondary snippet, CDC EID; not verified against the primary abstract).

## 8. Temporal development

- **Onset:** Acute, within days of exposure. Any age.
- **Stages:** The Fortaleza classification has five stages: penetration, beginning hypertrophy, white halo (3a–b), involution (4a–b) and residues. "The proposed Fortaleza classification can be used for clinical and epidemiological purposes"; the whole cycle takes "4-6 weeks" (Eisele 2003, PMID 12756541).
- **Course:** Each lesion is self-limited. Community disease is chronic and relapsing because of reinfection (PMID 37964353). Seasonal peaks occur in the dry season (PMID 15741550).
- **Remission:** Lesions resolve spontaneously after the flea dies; QoL improves after curative treatment (PMID 29309411).
- **Critical window:** Treating stages 1–3 prevents egg dispersal and inflammation-driven sequelae (inferred from PMIDs 12756541 and 25079375).

## 9. Inheritance and population

- **Inheritance, penetrance, founder effects, carrier frequency:** Not applicable. This is an infectious disease.
- **Prevalence:**
  - Sub-Saharan Africa: "The pooled prevalence of tungiasis in SSA was 33.4% (95% CI: 27.6-39.8)" (Obebe 2020, PMID 32909926). Africa overall: "36.23% (95% CI: 30.4-42.1)" (Girma 2025, PMID 41214550). Among school-age children, "a third ... were affected" (Berihun 2025, PMID 40338917).
  - Brazilian fishing village: "51.3% (95% CI: 47.0-55.5)" (PMID 12768415).
  - Mayuge, Uganda: 22.5% (PMID 27642416).
- **Incidence:** No per-100,000 figures exist, and there is no routine surveillance (WHO).
- **Geography:** Latin America and the Caribbean, and sub-Saharan Africa (WHO; PMID 25356978). Imported cases occur in travellers (PMIDs 17910715, 42347554).
- **Sex and age:** In imported cases, "Thirteen patients were males (68.4%)", with ages "3 to 71 years" (PMID 17910715). Endemic sex ratios vary by study; the retrieved abstracts gave no pooled figure.

## 10. Diagnostics

- **Clinical diagnosis:** Visual inspection of the feet for the characteristic lesion, staged by the Fortaleza classification (PMID 12756541). A dermoscopic image of the black dot surrounded by a white halo is typical (source not retrieved).
- **Severity scoring:** "two severity scores were developed: one for acute disease and one for chronic sequels" (Kehr 2007, PMID 17058108). The tungiasis-specific Life Quality Index (TLQI) measures QoL impact (PMIDs 29309411, 40920811).
- **Histopathology:** Used when the diagnosis is uncertain, mainly in travellers (PMID 15368123).
- **Laboratory:** No routine diagnostic biomarkers. IFN-γ and TNF-α are raised, but this is a research finding only (PMID 14574559). PCR can identify the flea species (PMID 36661934).
- **Genetic testing (WES/WGS/CMA, etc.):** Not applicable.
- **Differential diagnosis (from general knowledge, not retrieved):** myiasis, plantar wart, pyogenic granuloma, paronychia, foreign body, cutaneous larva migrans (CLM appears as a co-category in PMID 19274368), scabies, and melanoma in travellers.
- **Screening:** School and community foot examinations are used in surveys (PMIDs 37723532, 38776337). There is no newborn or carrier screening.

## 11. Outcome and prognosis

- **Mortality:** No disease-specific mortality data retrieved. Deaths occur rarely through complications (tetanus, sepsis), but no primary source was retrieved this session.
- **Morbidity:** Pain, impaired mobility, nail loss and deformity, ulcers, and impaired QoL (PMIDs 30270889, 12967492, 29309411). Tungiasis is associated with absenteeism, poor school performance, lower weight-for-age (PMID 38776337) and poor neurocognition (PMID 37964353).
- **Prognostic factors:** Parasite load ("directly related", PMID 17058108), poverty, reinfection intensity, and caregiver depression ("higher impact ... for children whose caregivers were depressed", PMID 40920811).
- **Recovery:** Good after removal of the flea or treatment. QoL improves within 4 weeks (PMID 29309411). Chronic sequelae of nail and foot deformity may persist (PMID 30270889).

## 12. Treatment

| Intervention | Evidence | NCIT suggestion |
|---|---|---|
| **Two-component dimeticone (NYDA®)**, a topical physical-mode agent that occludes the flea's respiratory/abdominal openings | Kenya RCT: "78% (95% CI 67-86%) of the parasites had lost all signs of viability" at day 7, versus 39% with KMnO₄ (Thielecke 2014, PMID 25079375). Targeted versus whole-foot application: ">95% ... within 7 days", with targeted application faster (Nordin 2017, PMID 28293130). Versus 5% sodium carbonate: 87% vs 64% dead fleas at day 7, P=0.01 (Suzuki 2024, PMID 39042700). WHO: "the only product shown to have high efficacy and safety" | Dimethicone (NCIT term; verify the code) |
| Surgical or mechanical extraction with a sterile needle, plus antisepsis | Standard practice. Unsterile self-extraction is common (90.5%, PMID 27642416) and risks superinfection. | NCIT: Extraction / Surgical Procedure |
| Oral ivermectin | Ineffective: "without any clinically significant efficacy against embedded sand fleas at the dose given" (Heukelbach 2004 RCT, PMID 15761605) | Ivermectin |
| Antibiotics for superinfection; tetanus prophylaxis | Supportive care. "In all patients tetanus prophylaxis was made" (PMID 17910715) | Antibiotic; Tetanus Toxoid |
| Potassium permanganate (KMnO₄) soaks | Inferior comparator (PMID 25079375) | Potassium permanganate |

- **Systematic review:** "The coconut oil-based lotion for prevention and dimeticones for treatment of tungiasis have displayed the most promise" (Abrha 2021, Lancet Infect Dis, PMID 34237261). An earlier view held that "There are no drugs available with proven effectiveness" (PMID 16441216).
- **Not applicable:** pharmacogenomics, gene, cell or RNA therapies, targeted therapies, and immunotherapies.
- **Experimental:** A larger non-inferiority RCT of NYDA versus sodium carbonate in Homa Bay, Kenya, has a published protocol ([PMC9960607](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9960607/)). No results were found, and no NCT number was retrieved.

## 13. Prevention

- **Primary prevention:**
  - Repellent: twice-daily Zanzarin® (coconut oil, jojoba, aloe vera) "reduced the number of embedded sandfleas to 0 in 98% of the participants" (Buckendahl 2010, PMID 21085467).
  - Closed footwear, foot hygiene, and sealing earthen floors (PMIDs 16297946, 27642416).
- **One Health:** Treat and control animal reservoirs such as pigs and dogs (PMIDs 26473360, 18820191). "tungiasis can be controlled through a multi-disciplinary, One Health approach" (PMID 30270889).
- **Mass drug administration:** Ivermectin MDA gave only transient reductions. Prevalence went from 51.3% to 52.1% to 31.2% (before, 1 month and 9 months after; PMID 15375445). WHO advocates integration with other NTD and epidermal parasitic skin disease programmes (PMID 19274368).
- **Secondary prevention:** School-based screening and treatment (PMIDs 37723532, 38776337).
- **Tertiary prevention:** Prompt treatment, wound care and tetanus immunisation to prevent sequelae.
- **Vaccines:** None. **Genetic counselling:** not applicable.

## 14. Other species / natural disease

- **Hosts:** pigs (most important reservoir in Africa; PMIDs 26473360, 18820191), dogs and cats (PMID 26817587), rats (*Rattus rattus* 29.4% in Nigeria, PMID 18820191), and cattle (histopathology study, PMID 25525141). *T. trimamillata* infects cattle, goats, sheep, swine and man (PMID 23797275), and recently dogs (PMID 39994776).
- **Zoonotic potential:** It is a zoonosis. Animals and humans share the off-host flea population, so there is no direct animal-to-human transmission. Animal infection raises human household odds about sixfold (PMID 26473360). Pig and dog pathology is "very similar to those reported from affected humans and rats" (PMID 26817587).
- **Orthologous genes, breeds, OMIA:** Not applicable.

## 15. Model organisms

- **Wistar rat (natural or experimental exposure to infested sand):** "the Wistar rat is an appropriate model for the study of clinical and pathological aspects of tungiasis" (PMID 17851690). It is suitable "to study immune responses" (cytokines; PMID 15549386). It "mirrors human tungiasis in topographic distribution" (PMID 22764302). It has also been used to study transmission microenvironments (PMID 17426167).
- **Limitations:** Human chronic sequelae from repeated reinfection, the social determinants, and the neurocognitive outcomes are not captured. There are no genetic models (knockout, etc.), and none are relevant.
- **Model databases (MGI, RGD, etc.):** Not applicable.

---

### Gaps
- ICD-10, ICD-11, MeSH and Orphanet codes and the NCBI Taxonomy ID were not verified.
- There are no omics, host-genetic or mortality data.
- The figures for superinfection (29%) and generalised inflammation (2%) come from secondary snippets of the CDC EID page, not from verified abstracts.

### Sources
- [WHO tungiasis fact sheet](https://www.who.int/news-room/fact-sheets/detail/tungiasis)
- [PMC4214674](https://pmc.ncbi.nlm.nih.gov/articles/PMC4214674)
- [PMC6082108](https://pmc.ncbi.nlm.nih.gov/articles/PMC6082108)
- [CDC EID 9(8) 03-0041](https://wwwnc.cdc.gov/eid/article/9/8/03-0041)
- [PMC4117482](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4117482/)
- [PMC11296639](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11296639/)
- [PMC9960607](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9960607/)
- [PMC5757912](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5757912/)
- [PubMed 40920811](https://pubmed.ncbi.nlm.nih.gov/40920811/)
- [PubMed 37964353](https://pubmed.ncbi.nlm.nih.gov/37964353/)
- [PMC11149845](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11149845/)
- [PMC4608570](https://pmc.ncbi.nlm.nih.gov/articles/PMC4608570)
- [ORA Oxford](https://ora.ox.ac.uk/objects/uuid:52aeafd8-4e66-4d1c-b79f-d7532019674e/files/rkk91fn90v)
- [Parasitol Res 10.1007/s00436-002-0817-y](https://dx.doi.org/10.1007/s00436-002-0817-y)
- [PubMed 16230105](https://pubmed.ncbi.nlm.nih.gov/16230105/)
- [OLS MONDO search](https://www.ebi.ac.uk/ols4/api/search?q=tungiasis&ontology=mondo)
- [PubMed E-utilities](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi), for all other PMIDs cited

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 61 |
| Resolved | 61 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 37 |
| Quoted claims found in source | 36 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 61 |
| On topic | 55 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:38776337` *(abstract only)*: "poor nutrition status, absenteeism, poor school performance"
  - closest text in source: "For 81 cases and 578 randomly selected controls, anthropometric measurements were made, and school attendance and exam scores were collected from school records"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 38 |
| Resolved | 36 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 2 |
| Unverifiable | 0 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `HP:0002355` (obsolete Difficulty walking) (1 mention) - replaced by `HP:0001288`
- `GO:0005615` (obsolete extracellular space) (1 mention) - replaced by `GO:0005576`

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `UBERON:0002097` (1 mention) - the report calls it "Primary organ:** skin"; UBERON calls it **skin of body**, and lists "skin organ" among its other names

36 of 38 terms resolved to a current term; the rest could not be looked up either way.