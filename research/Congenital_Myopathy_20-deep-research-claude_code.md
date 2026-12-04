---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T06:37:34.584348'
end_time: '2026-12-04T06:42:03.124821'
duration_seconds: 268.54
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Congenital Myopathy 20
  mondo_id: MONDO:0957215
  category: Mendelian
  causal_genes: RYR3
  omim_id: OMIM:620310
  synonyms: CMYO20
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
  num_turns: 16
  total_cost_usd: 0.8484411250000001
  session_id: beb69002-e89b-4989-930f-6ce8f20b1c19
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 32
  retrieval_calls: 30
  assistant_text_blocks: 2
citation_count: 15
reference_validation:
  total_references: 10
  verified: 10
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 10
  on_topic: 4
  validator_version: 0.8.0
term_validation:
  total_terms: 62
  verified: 58
  not_found: 0
  obsolete: 0
  unverifiable: 4
  confabulation_rate: 0.0
  labels_checked: 19
  labels_matching: 5
  labels_mismatched: 2
  mislabelled_terms:
  - term_id: HP:0011890
    reported_labels:
    - approximate
    ontology_label: Prolonged bleeding following procedure
  - term_id: HP:0003798
    reported_labels:
    - Muscle pathology:** nemaline bodies (perinuclear, subsarcolemmal and cytoplasmic)
    ontology_label: Nemaline bodies
  labels_variant: 12
  unresolvable_prefixes:
  - ORPHA
  - MGI
  - OMIM
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Congenital Myopathy 20
- **MONDO ID:** MONDO:0957215 (if available)
- **Causal gene(s):** RYR3
- **OMIM:** OMIM:620310
- **Synonyms:** CMYO20
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Congenital Myopathy 20** covering all of the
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

I'm still collecting sources. Next I'm checking the papers on arthrogryposis and the RYR3 mouse model.

I have enough sources and am writing the report now.

# Congenital Myopathy 20 (CMYO20; OMIM #620310; MONDO:0957215): research report

**How this report was built:** I took the disease from the identifiers given: MONDO:0957215, OMIM #620310 and causal gene **RYR3**. RYR3 encodes ryanodine receptor 3, at 15q13.3–14. OMIM gene ID is *180903, HGNC is 10485 and NCBI Gene is 6263. It is a different disease from the RYR1-related congenital myopathies (CMYO1A/1B).

The search tools I could use were limited. PubMed pages were blocked by a browser check and OMIM returned HTTP 403. Sources I did retrieve:
- the MedGen record, which carries the OMIM text;
- the GenCC/ClinGen record;
- Europe PMC abstracts;
- the PMC full text of Pehlivan et al. 2019;
- search-engine extracts.

Where something could not be retrieved, the section says so.

**The most important point:** the link between RYR3 and recessive congenital myopathy is **contested**. The ClinGen Congenital Myopathies Expert Panel classified it as **"Disputed Evidence."** It first did so on 2023-08-28 and confirmed it on 2025-10-27 (GenCC submission SGC-106636.2; https://thegencc.org/submissions/GENCC_000102-HGNC_10485-MONDO_0019952-HP_0000007-GENCC_100005). ClinGen's summary: *"In summary, no convincing evidence of a causal role for RYR3 in autosomal recessive congenital myopathy has been reported."* Every statement below should be read with that in mind.

---

## 1. Disease information

**Overview (OMIM text, via MedGen C5830393, https://www.ncbi.nlm.nih.gov/medgen/C5830393):**
- *"Congenital myopathy-20 (CMYO20) is an autosomal recessive neuromuscular disorder that shows wide phenotypic variability."*
- Some patients *"present in early childhood with proximal muscle weakness affecting the lower and upper limbs."* Others *"present soon after birth with congenital limb or distal contractures."*
- Dysmorphic facial features and global developmental delay can occur, and muscle biopsy *"may show nemaline rods"*.
- OMIM cites two papers: Nilipour et al. 2018 and Pehlivan et al. 2019.

**Identifiers:**

| Resource | ID |
|---|---|
| OMIM (phenotype) | #620310 |
| OMIM (gene) | *180903 (RYR3) |
| MONDO | MONDO:0957215 (CMYO20, per MedGen). ClinGen curated against the broader MONDO:0019952 "congenital myopathy". |
| Disease Ontology | DOID:0081352 (https://disease-ontology.org/term/DOID:0081352) |
| MedGen | C5830393 |
| Orphanet / ICD-10 / ICD-11 / MeSH | No CMYO20-specific code found. The parent terms are congenital myopathy (ICD-10 G71.2) and nemaline myopathy (Orphanet ORPHA:607). Neither was verified in this session. |

**Synonyms:** CMYO20; CMYP20 (gene alias list at https://www.ncbi.nlm.nih.gov/gene/6263); "RYR3-related congenital myopathy"; "myopathy with nemaline bodies, RYR3-related".

**Data source:** Everything here comes from disease-level summaries (OMIM, MedGen, ClinGen) built on a few published case reports, about 4 probands in total. No EHR or registry data exist.

## 2. Etiology

**Proposed cause:** homozygous or compound heterozygous (biallelic) germline variants in RYR3 (MedGen/OMIM).

**Genetic risk factors (all human evidence):**
- **Nilipour et al. 2018** (Eur J Neurol 25:841–847; PMID 29498452; doi:10.1111/ene.13607):
  - One 22-year-old woman with compound heterozygous **missense** RYR3 variants.
  - Known nemaline myopathy (NEM) genes were negative, and copy-number variation in NEM genes was excluded.
  - The exact c./p. nomenclature could not be retrieved.
  - The authors' conclusion: *"variants in RYR3 may cause a recessive muscle disease with pathological features including nemaline bodies."*
- **Pehlivan et al. 2019** (Am J Hum Genet 105:132–150; PMID 31230720; PMC6612529):
  - An arthrogryposis exome cohort of 89 families, mostly Turkish, with consanguinity reported in 50.5%.
  - The abstract says *"RYR3, MYOM2, ERGIC1, SPTBN4, and ABCA7 represent genes, identified in two or more families, for which mutations are probably causative for arthrogryposis."*
  - Its RYR3 families are listed in §4.
- **Pergande et al. 2020** (Genet Med 22:511–523; PMID 31680123, with correction PMID 32451403): a fetal akinesia cohort that supports RYR3 as a *candidate* fetal akinesia gene (https://www.nature.com/articles/s41436-019-0680-1.pdf).

**Modifier and oligogenic effects:** one Pehlivan proband also carried compound heterozygous **MYO18B** variants. Biallelic MYO18B variants cause a nemaline/Klippel-Feil myopathy on their own, so this case is confounded. Pehlivan et al. report an oligogenic burden in 19% of solved families.

**Environmental risk factors, protective factors and gene–environment interactions:** none reported. CTD and GWAS sources hold nothing specific to CMYO20.

## 3. Phenotypes

The phenotype list below is OMIM/HPO-derived from MedGen. Frequencies cannot be calculated from about 4 published probands. "Nilipour" refers to the single 2018 patient. Pehlivan probands are listed in §4.

| Phenotype | Suggested HPO | Source / notes |
|---|---|---|
| Proximal limb weakness | HP:0003701 | Nilipour (all four limbs) |
| Facial muscle weakness (bilateral) | HP:0030319 | Nilipour |
| Long, narrow face | HP:0000276 / HP:0000275 | Nilipour |
| High arched palate | HP:0000218 | Nilipour |
| Scapular winging (mild) | HP:0003691 | Nilipour |
| Gowers sign; difficulty climbing stairs; difficulty running; frequent falls | HP:0003391; HP:0003551; HP:0009046; HP:0002359 | OMIM/HPO list |
| Delayed walking | HP:0031936 | OMIM/HPO list |
| Muscle atrophy | HP:0003202 | OMIM/HPO list |
| Congenital contractures, including finger/toe and elbow; ulnar deviation of the hand | HP:0002803; HP:0005781 (toe); HP:0002987 (elbow); HP:0009465 | Pehlivan probands |
| Talipes equinovarus | HP:0001762 | OMIM/HPO list |
| Hip dislocation | HP:0002827 | OMIM/HPO list |
| Scoliosis / kyphoscoliosis | HP:0002650 / HP:0002751 | Pehlivan (kyphoscoliosis in the R829H proband) |
| Micrognathia | HP:0000347 | OMIM/HPO list |
| Short fingers | HP:0009381 | OMIM/HPO list |
| Dysmorphic features: epicanthus, depressed nasal bridge, prominent or broad forehead, blue sclerae | HP:0000286; HP:0005280; HP:0011220; HP:0000337; HP:0000592 | OMIM/HPO list |
| Global developmental delay; speech/language delay | HP:0001263; HP:0000750 | OMIM/HPO list |
| Seizures | HP:0001250 | OMIM/HPO list. RYR3 is separately linked to epilepsy/DEE (see §4). |
| Failure to thrive; chronic diarrhea | HP:0001508; HP:0002028 | OMIM/HPO list |
| Echogenic intracardiac focus | HP:0011890 (approximate) | OMIM/HPO list (prenatal finding) |
| **Muscle pathology:** nemaline bodies (perinuclear, subsarcolemmal and cytoplasmic) | HP:0003798 | Nilipour |
| **Muscle pathology:** fiber-size variation | HP:0003557 | Nilipour |
| **Muscle pathology:** type 1 fiber predominance | HP:0003803 | Nilipour |
| **Muscle pathology:** centrally nucleated fibers | HP:0003687 | OMIM/HPO list |

**Characteristics:**
- Onset ranges from congenital (contractures at birth) to early childhood (weakness).
- Severity varies.
- The course appears slowly progressive or static, but no natural-history data exist.
- No quality-of-life data were found.

## 4. Genetic and molecular information

**Gene:**
- RYR3, ryanodine receptor 3 (HGNC:10485; NCBI Gene 6263; OMIM *180903), at 15q13.3–14.
- It encodes a large tetrameric Ca²⁺-release channel of the sarco/endoplasmic reticulum, expressed in brain and in skeletal muscle (where expression is mostly developmental).

**Reported variants.** Classifications are not ACMG-verified, and ClinVar was not retrieved.

| Report | Variant(s) (NM_ transcript not retrieved) | Zygosity | Context |
|---|---|---|---|
| Nilipour 2018 (PMID 29498452) | Two missense variants; nomenclature not retrieved | Compound heterozygous | 22-year-old female; nemaline bodies on biopsy |
| Pehlivan 2019, HOU2817 / BAB7845 | c.2486G>A, p.(Arg829His) | Homozygous | First-cousin parents. 6-month-old girl with finger/toe contractures and kyphoscoliosis. Also carried MYO18B p.(Ala960Val)/p.(Arg1133Trp). |
| Pehlivan 2019, PAED187 (found via GeneMatcher) | c.2000A>G, p.(Asp667Gly) + c.11164+1G>A (canonical splice site) | Compound heterozygous | Clinical details not retrieved |
| Pehlivan 2019, HOU3274 / BAB8988 | c.8939G>T, p.(Arg2980Leu) | Homozygous | First-cousin parents; girl with finger contractures. OMIM notes that functional studies "were not performed." |

The Pehlivan variant details come from a model summary of the PMC full text and were not checked verbatim. Check them against the paper (PMC6612529) before entering them into the knowledge base.

**Other variant properties:**
- **Variant types:** mostly missense, plus one canonical splice-donor variant.
- **Origin:** germline.
- **Population frequencies:** not retrieved (gnomAD was not accessed).
- **Functional consequence:** unknown. No functional assay has been done on any variant. Under recessive inheritance, loss of function is presumed, but this is inferred.

**Curation status:**
- ClinGen: Disputed (2023, re-affirmed in 2025). ClinGen excluded the Pehlivan probands as evidence and called the two Nilipour missense variants of *"unclear"* functional effect.
- Genomics England PanelApp: Green, with a proposal to demote it to Red (https://panelapp.genomicsengland.co.uk/panels/225/gene/RYR3).
- PanelApp Australia: Red for myopathy (https://panelapp-aus.org/panels/137/gene/RYR3/).

**Other RYR3 associations (phenotypic pleiotropy):**
- Developmental and epileptic encephalopathy, with both de novo heterozygous and biallelic reports (PanelApp Australia Genetic Epilepsy panel, https://panelapp-aus.org/panels/202/gene/RYR3/; Front Neurol 2024, doi:10.3389/fneur.2024.1365314).
- A monoallelic congenital heart disease listing on PanelApp Australia.

**Modifier genes:** possibly MYO18B (one confounded case), as noted in §2.

**Epigenetics and chromosomal abnormalities:** no data. CMYO20 is not a chromosomal disorder.

## 5. Environmental information

No environmental, lifestyle or infectious factors have been described. The disease is not applicable to infectious etiology.

## 6. Mechanism and pathophysiology

**Causal chain.** Most steps are inferred from animal and physiology studies, not shown in patients.

1. Biallelic RYR3 variants (germline) are **proposed to lead to** loss or reduction of RyR3 channel function. *This is inferred; no functional data exist for any patient variant.*
2. Loss of RyR3 at triad and parajunctional sarcoplasmic reticulum (SR) sites **results in** less amplification of Ca²⁺-induced Ca²⁺ release in developing skeletal muscle.
   - Shown in mice: newborn RyR3⁻/⁻ muscle had a strongly depressed twitch and caffeine contracture, but adult muscle did not (Bertocchini 1997, EMBO J, PMID 9384575).
   - Calcium-spark properties were altered in adult RyR3-knockout fibers (Weisleder 2007, Cell Calcium, PMID 17412417).
   - In zebrafish, RyR3 knockdown reduced parajunctional "feet" and Ca²⁺ spark frequency (Perni 2015, J Gen Physiol, PMID 25667412).
3. Weaker excitation–contraction coupling in **fetal and neonatal** muscle, the period when RyR3 is mostly expressed, **may lead to** reduced fetal movement.
   - **Branch A:** reduced fetal movement leads to congenital contractures, clubfoot and hip dislocation (an arthrogryposis / fetal akinesia sequence). *Inferred.*
   - **Branch B:** abnormal sarcomere and Z-disc maintenance leads to nemaline body formation, fiber-size variation and type 1 predominance. These in turn cause proximal and facial weakness. *The mechanism linking Ca²⁺ handling to nemaline rods is unknown.*
4. RyR3 is also expressed in the brain (shown by Nilipour, including the cauda equina). Its loss **may contribute to** developmental delay and seizures. *This is speculative and overlaps with the separate RYR3 epilepsy association.*

**Detail for the knowledge base:**
- **Protein dysfunction:**
  - RyR3 forms a Ca²⁺-release channel (InterPro: ryanodine receptor family).
  - In human muscle, Nilipour et al. used immunofluorescence to place RYR3 *"in a single row between the double rows of RYR1 at each A-I junction"* (Institut de Myologie summary, https://www.institut-myologie.org/en/2018/03/17/ryr3-novel-gene-associated-myopathy-nemaline-bodies/).
- **Suggested GO terms:**
  - GO:0006874 intracellular calcium ion homeostasis
  - GO:0014808 release of sequestered calcium ion into cytosol by sarcoplasmic reticulum
  - GO:0006941 striated muscle contraction
  - GO:0005219 ryanodine-sensitive calcium-release channel activity
  - GO:0033017 sarcoplasmic reticulum membrane
  - GO:0030315 T-tubule
- **Suggested CL terms:** CL:0008002 skeletal muscle fiber; CL:0002372 myotube; CL:0000540 neuron (if the brain phenotype is included).
- **Immune, metabolic, epigenetic and omics data:** none reported. CHEBI:29108 calcium(2+) is the key chemical entity.

## 7. Anatomical structures affected

- **Primary organ/tissue:** skeletal muscle (UBERON:0001134), especially proximal limb muscles and facial muscles (UBERON:0001577).
- **Secondary involvement:**
  - joints, from congenital contractures (UBERON:0000982 skeletal joint);
  - the spine, from scoliosis;
  - the brain (UBERON:0000955), from developmental delay and seizures.
- **Cells:** skeletal muscle fibers (CL:0008002), mainly type 1 predominance.
- **Subcellular level:** sarcoplasmic reticulum (GO:0016529), the triad junction (GO:0030314), the Z-disc / sarcomere (GO:0030018) where nemaline bodies form, and the perinuclear and subsarcolemmal regions.
- **Lateralization:** bilateral and symmetric (Nilipour: "bilateral facial weakness").

## 8. Temporal development

- **Onset:** congenital (contractures, prenatal findings) or early childhood (weakness, delayed walking).
- **Pattern:** insidious and chronic.
- **Course:** lifelong. The adult patient (aged 22) had weakness that continued without severe scoliosis. No staging system, progression rates or remission data exist.
- **Critical period:** the fetal and neonatal period, when RyR3 expression is highest in muscle. This rests on mouse data (PMID 9384575).

## 9. Inheritance and population

- **Inheritance:** autosomal recessive (OMIM/ClinGen; HP:0000007).
- **Penetrance and expressivity:** unknown. Expressivity appears variable.
- **Anticipation:** none (not a repeat-expansion disorder).
- **Germline mosaicism:** not reported.
- **Consanguinity:** first-cousin parents in two Pehlivan families, within a Turkish cohort that was 50.5% consanguineous.
- **Prevalence:** unknown; ultra-rare, with about 4 probands published.
- **Founder effects and carrier frequency:** not reported.
- **Sex ratio:** all reported probands are female, which is uninformative at this sample size.
- **Geography:** the Nilipour authors are Iran-affiliated (patient ancestry not confirmed); Pehlivan probands are presumed Turkish.

## 10. Diagnostics

- **Muscle biopsy (key finding):** nemaline bodies on modified Gomori trichrome or electron microscopy, fiber-size variation, type 1 predominance and central nuclei.
- **CK, EMG and muscle MRI:** values not retrieved. EMG and MRI are standard parts of a myopathy workup but have not been documented specifically for CMYO20.
- **Genetic testing:**
  - Use exome or genome sequencing, or a congenital myopathy / arthrogryposis panel. RYR3 is on the Genomics England congenital myopathy panel.
  - Because ClinGen classifies the link as disputed, RYR3 variants should be reported cautiously, usually as VUS.
  - Known NEM genes should be excluded first, including copy-number analysis (Nilipour used a targeted NEM array).
  - Labs should look for oligogenic or other explanations, for example MYO18B.
  - Exome/genome sequencing with absence-of-heterozygosity analysis is useful in consanguineous families.
  - Chromosomal microarray, karyotype, FISH, mtDNA testing and repeat-expansion testing are not indicated except for differential diagnosis.
- **Differential diagnosis:**
  - nemaline myopathies (NEB, ACTA1, TPM2/3, KLHL40, KLHL41, LMOD3, MYO18B and others);
  - RYR1-related myopathies;
  - distal arthrogryposis (TNNT3, TNNI2, MYH3);
  - other fetal akinesia genes.
- **Screening:** none established.

## 11. Outcome and prognosis

No survival, mortality or quality-of-life data exist. The Nilipour patient was ambulant at 22 years with proximal weakness. Risks expected in a congenital myopathy (respiratory, orthopedic, feeding) are plausible but have not been documented for CMYO20.

## 12. Treatment

No disease-specific therapy exists, and no clinical trials were found. Care is supportive, following general congenital myopathy practice:
- physiotherapy and stretching (NCIT: Physical Therapy, C17635 – ID not verified);
- orthopedic management of contractures, clubfoot, hip dislocation and scoliosis, including casting and surgery;
- respiratory and nutritional surveillance;
- antiseizure medication when seizures occur.

There is no pharmacogenomic guidance, gene therapy or RNA therapy. Unlike RYR1, RYR3 has no established malignant hyperthermia link; none was reported.

## 13. Prevention

- No primary prevention exists.
- Once biallelic variants are confirmed in a family, genetic counseling (25% recurrence risk for carrier couples), carrier testing and prenatal or preimplantation testing are options. Given the disputed classification, these must be used cautiously.
- Tertiary prevention consists of orthopedic and respiratory surveillance.

## 14. Other species

- No naturally occurring RYR3 myopathy was found in animals; OMIA was not checked in depth.
- Orthologs: mouse *Ryr3* (MGI allele page MGI:2181794, https://www.informatics.jax.org/allele/MGI:2181794) and zebrafish *ryr3*.
- The RyR3 isoform is conserved across vertebrates.
- Not zoonotic.

## 15. Model organisms

**Ryr3 knockout mouse (Bertocchini 1997, PMID 9384575; Takeshima 1996):**
- Mice are viable.
- RyR3 is expressed in most muscles after birth but not in adults, except the diaphragm and soleus.
- Neonatal muscle shows *"strongly depressed"* twitch and caffeine contracture, while adult muscle is normal.

**Adult Ryr3 knockout fibers (Weisleder 2007, PMID 17412417):** Ca²⁺ spark signaling is altered and myosin heavy chain expression changes.

**Zebrafish morpholino knockdown (Perni 2015, PMID 25667412):**
- Parajunctional feet and Ca²⁺ sparks are reduced.
- Larvae are structurally normal and swim normally.

**How well the models match the human disease:**
- Neither model reproduces nemaline bodies, overt myopathy or contractures.
- That gap is a main reason ClinGen judged the functional evidence insufficient.
- No knock-in models of patient variants and no iPSC models were found.

---

**Gaps to fill before the knowledge base entry is final:**
- the exact Nilipour variants and HGVS transcript;
- ClinVar classifications and gnomAD frequencies;
- verbatim checking of the Pehlivan RYR3 family data;
- Orphanet, ICD and MeSH codes;
- the CK and EMG values and the OMIM animal-model text.

### Sources
- MedGen C5830393 (OMIM-derived text and HPO list): https://www.ncbi.nlm.nih.gov/medgen/C5830393
- OMIM #620310 (blocked; content via MedGen and search snippets): https://omim.org/entry/620310
- ClinGen/GenCC RYR3 Disputed record: https://thegencc.org/submissions/GENCC_000102-HGNC_10485-MONDO_0019952-HP_0000007-GENCC_100005 and https://search.thegencc.org/genes/HGNC:10485
- Nilipour 2018, PMID 29498452: https://www.pubmed.gov/29498452/ and https://www.institut-myologie.org/en/2018/03/17/ryr3-novel-gene-associated-myopathy-nemaline-bodies/
- Pehlivan 2019, PMID 31230720: https://pmc.ncbi.nlm.nih.gov/articles/PMC6612529
- Pergande 2020, PMID 31680123 / 32451403: https://www.nature.com/articles/s41436-019-0680-1.pdf
- Bertocchini 1997, PMID 9384575; Weisleder 2007, PMID 17412417; Perni 2015, PMID 25667412 (Europe PMC records)
- PanelApp: https://panelapp.genomicsengland.co.uk/panels/225/gene/RYR3 ; https://panelapp-aus.org/panels/137/gene/RYR3/ ; https://panelapp-aus.org/panels/202/gene/RYR3/
- NCBI Gene 6263: https://www.ncbi.nlm.nih.gov/gene/6263 ; DOID:0081352: https://disease-ontology.org/term/DOID:0081352 ; MGI: https://www.informatics.jax.org/disease/OMIM:620310

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 10 |
| Resolved | 10 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 10 |
| On topic | 4 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 62 |
| Resolved | 58 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 4 |
| Terms whose name was checked | 19 |
| Terms named correctly | 5 |
| Terms named as a **different** term | 2 |
| Terms whose name is worth a second look | 12 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0011890` (1 mention) - the report calls it "approximate"; HP calls it **Prolonged bleeding following procedure**
- `HP:0003798` (1 mention) - the report calls it "Muscle pathology:** nemaline bodies (perinuclear, subsarcolemmal and cytoplasmic)"; HP calls it **Nemaline bodies**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0003701` (1 mention) - the report calls it "Proximal limb weakness"; HP calls it **Proximal muscle weakness**, and lists "Proximal limb weakness" among its other names
- `HP:0030319` (1 mention) - the report calls it "Facial muscle weakness (bilateral)"; HP calls it **Weakness of facial musculature**, and lists "Facial muscle weakness" among its other names
- `HP:0000218` (1 mention) - the report calls it "High arched palate"; HP calls it **High palate**, and lists "High arched palate" among its other names
- `HP:0003691` (1 mention) - the report calls it "Scapular winging (mild)"; HP calls it **Scapular winging**
- `HP:0031936` (1 mention) - the report calls it "Delayed walking"; HP calls it **Delayed ability to walk**, and lists "Delayed walking" among its other names
- `HP:0003202` (1 mention) - the report calls it "Muscle atrophy"; HP calls it **Skeletal muscle atrophy**, and lists "Muscle atrophy" among its other names
- `HP:0003557` (1 mention) - the report calls it "Muscle pathology:** fiber-size variation"; HP calls it **Increased variability in muscle fiber diameter**, and lists "Increased fiber size variation" among its other names
- `HP:0003803` (1 mention) - the report calls it "Muscle pathology:** type 1 fiber predominance"; HP calls it **Type 1 muscle fiber predominance**
- `HP:0003687` (1 mention) - the report calls it "Muscle pathology:** centrally nucleated fibers"; HP calls it **Centrally nucleated skeletal muscle fibers**
- `CL:0008002` (2 mentions) - the report calls it "Cells:** skeletal muscle fibers"; CL calls it **skeletal muscle fiber**
- `UBERON:0001134` (1 mention) - the report calls it "Primary organ/tissue:** skeletal muscle"; UBERON calls it **skeletal muscle tissue**
- `GO:0016529` (1 mention) - the report calls it "Subcellular level:** sarcoplasmic reticulum"; GO calls it **sarcoplasmic reticulum**

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`, `MGI`, `OMIM`.