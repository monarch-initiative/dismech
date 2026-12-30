---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-28T03:47:00.266376'
end_time: '2026-12-28T03:55:12.414838'
duration_seconds: 492.15
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: FASTKD2-Related Combined Oxidative Phosphorylation Deficiency
  mondo_id: MONDO:0030020
  category: Mendelian
  causal_genes: FASTKD2
  omim_id: OMIM:618855
  synonyms: COXPD44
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
  web_search_requests: 12
  num_turns: 25
  total_cost_usd: 1.4902238850000002
  session_id: 1e721969-8819-4205-845f-2257ed2da6d1
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 130
  retrieval_calls: 128
  assistant_text_blocks: 3
citation_count: 7
reference_validation:
  total_references: 16
  verified: 16
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 9
  quotes_valid: 7
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:31944455
  - PMID:29036396
  relevance_assessed: 16
  on_topic: 12
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 64
  verified: 58
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 55
  labels_matching: 55
  not_configured: 5
  not_configured_terms:
  - DOID:0070424
  - OMIM:618855
  - ORDO:166105
  - MGI:1922869
  - MGI:7298954
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** FASTKD2-Related Combined Oxidative Phosphorylation Deficiency
- **MONDO ID:** MONDO:0030020 (if available)
- **Causal gene(s):** FASTKD2
- **OMIM:** OMIM:618855
- **Synonyms:** COXPD44
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **FASTKD2-Related Combined Oxidative Phosphorylation Deficiency** covering all of the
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

I'm collecting the primary FASTKD2 papers, then looking up ontology IDs and the mechanistic studies.

I'm making one more attempt to get the GeneReviews summary text, then I'll write the report.

# FASTKD2-related combined oxidative phosphorylation deficiency (COXPD44): research report

**Scope and limits.** This report covers MONDO:0030020 (combined oxidative phosphorylation deficiency 44), OMIM 618855. The disease is caused by biallelic variants in **FASTKD2**, HGNC:29160, the "FASTK mitochondrial RNA regulator 2" gene at 2q33.3 (NCBI Gene 22868; gene OMIM 612322). Every claim below comes from a source retrieved in this session.

Some sources could not be read:
- **GeneReviews (NBK619576):** the chapter exists but was blocked by a bot check. Only short excerpts quoted on MedGen and in search snippets were seen.
- **Wiley and AJKD:** full texts returned HTTP 403, so only abstracts were read for Kaur 2025 and Gonçalves 2025.
- **Orphanet, PanelApp and ClinVarMiner:** these could not be read.

Where a section has no retrieved data, it says so.

---

## 1. Disease information

**Overview.** OMIM, quoted on MedGen (https://www.ncbi.nlm.nih.gov/medgen/1718899), describes COXPD44 as "an autosomal recessive mitochondrial disorder with multisystemic manifestations". According to the same text:
- Most patients present in infancy or early childhood with global developmental delay, hypotonia and abnormal movements.
- Most develop seizures, often status epilepticus, and some have optic atrophy.
- One patient with hypertrophic cardiomyopathy has been reported.
- Serum lactate may be raised, but not consistently.
- "Detailed biochemical analysis shows variable combined deficiencies of mitochondrial oxidative complexes that appear to be tissue-specific" (summary based on Wei et al. 2020, PMID 31944455).

The GeneReviews excerpt shown on MedGen adds: "FASTKD2-COXPD is a multisystem disorder that can present from infancy to adulthood. It is associated with developmental delay and developmental regression, often triggered by febrile illness and/or seizures". It also mentions renal findings that "may occur with or without neurologic manifestations". The full chapter was not retrieved.

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0030020 (combined oxidative phosphorylation deficiency 44), checked in OLS |
| OMIM | 618855 (disease); 612322 (gene) |
| MedGen / UMLS | 1718899 / C5394293 |
| Disease Ontology | DOID:0070424, via MGI: https://www.informatics.jax.org/disease/OMIM:618855 |
| Orphanet | MGI/DO lists the cross-reference "ORDO:166105". Orphanet itself could not be opened, so this is unverified. |
| GeneReviews | NBK619576 (not read) |
| ClinGen | The gene–disease curation uses the broader term "mitochondrial disease" (MONDO:0044970), not COXPD44 |
| ICD-10/ICD-11/MeSH | No disease-specific codes were found. ICD-10 E88.4x (mitochondrial metabolism disorders) would be the usual parent code, but no retrieved source gives it. |

**Synonyms.** COXPD44; FASTKD2-related combined oxidative phosphorylation deficiency (FASTKD2-COXPD); FASTKD2-related mitochondrial encephalomyopathy. Some earlier papers describe it as an infantile mitochondrial encephalomyopathy with COX deficiency (Ghezzi 2008) or a MELAS-like syndrome (Yoo 2017).

**Where the evidence comes from.** All of it comes from individual case reports and small case series. There are no registries or natural-history cohorts.

---

## 2. Etiology

- **Cause:** biallelic loss-of-function variants in FASTKD2 (autosomal recessive).
  - Ghezzi et al. 2008 (PMID 18771761) first reported "a loss-of-function mutation in a gene segregating with a peculiar mitochondrial encephalomyopathy associated with COX deficiency".
  - ClinGen's Mitochondrial Diseases GCEP classified FASTKD2 → mitochondrial disease (AR) as **Definitive** on 21 July 2022: "Pathogenic variants in FASTKD2 result in a primary mitochondrial disease" (https://search.clinicalgenome.org/kb/genes/HGNC:29160).
  - GenCC entries shown on that page: Definitive ×1, Strong ×2, Moderate ×1, Supportive ×1.
  - A search snippet says Genomics England PanelApp lowered FASTKD2 from green to red for one panel in 2023. The page itself could not be read, so treat this as unverified.
- **Genetic risk factors:** parental consanguinity was present in several families:
  - the Bedouin first-cousin family (PMID 18771761);
  - one Chinese family (PMID 31944455);
  - Tunisian homozygous cases (PMID 38283147).
- **Triggers:** febrile illness acted as a trigger in many cases:
  - Ghezzi P1 had onset after a febrile illness.
  - Ghezzi P2 deteriorated after febrile gastroenteritis (PMID 18771761).
  - In Kaur 2025, episodes were "triggered by acute gastroenteritis" (PMID 39575950).
  - The NORSE case followed 3 days of fever, which met criteria for FIRES (PMID 36712458).
  - These are triggers of decompensation, not causes.
- **Protective factors, gene–environment interactions, modifier genes:** none reported. The variable phenotype with similar null alleles (see §4) points to unidentified modifiers, but this is an inference.

---

## 3. Phenotypes

**Cohort used for frequencies.** The table in Astner-Rohracher 2023 (PMID 36712458; PMC9875587) summarizes 7 molecularly confirmed patients:
- P1–P2: Ghezzi 2008, PMID 18771761;
- P3: Yoo 2017, PMID 28499982;
- P4–P6: Wei 2020, PMID 31944455;
- P7: the index NORSE case.

Later reports add further patients:
- Wu 2022, a Lennox-Gastaut case (PMID 35729327);
- Shah 2021, two siblings with status epilepticus (PMID 36531759);
- Gouiza 2023, a Leigh-like case (PMID 38283147);
- Kaur 2025, two siblings with episodic encephalomyopathy and early death (PMID 39575950);
- Gonçalves 2025, an adult cardiorenal case (PMID 39094958).

Frequencies below are n/7 from the table, unless stated otherwise.

| Phenotype | HPO | Frequency / characteristics | Evidence |
|---|---|---|---|
| Seizures | HP:0001250 (Seizure) | 6/7. P4 had none, P5 occasional convulsions. Includes myoclonic, gelastic and focal seizures. | PMID 36712458 |
| Status epilepticus | HP:0002133 (Status epilepticus) | 3/7 (P2, P3, P7), recurrent and super-refractory in P7. Also both Shah siblings; one "died suddenly from status epilepticus". | PMID 36712458; 36531759 |
| Focal-onset seizures / drug-resistant focal epilepsy | HP:0007359 (Focal-onset seizure) | P7. Lennox-Gastaut syndrome in the Wu case. | PMID 36712458; 35729327 |
| Febrile-triggered onset | HP:0002373 (Febrile seizure (within the age range of 3 months to 6 years)) | P1 (7 months). Febrile triggers in P2, P7 and Kaur. | PMID 18771761 |
| Global developmental delay / regression | HP:0001263 (Global developmental delay) | 5/7. P3 and P7 developed normally. | PMID 36712458 |
| Hypotonia | HP:0001252 (Hypotonia) | P2, P4, P6 (3/7) | PMID 36712458 |
| Dyskinesia / extrapyramidal signs / dystonia | HP:0100660 (Dyskinesia); HP:0001332 (Dystonia) | P2, P4, P5 (3/7). P2 had dystonic posturing. | PMID 18771761; 36712458 |
| Hemiparesis | HP:0001269 (Hemiparesis) | P1 (spastic left hemiparesis). P7 has a spastic-ataxic gait. | PMID 18771761 |
| Optic atrophy | HP:0000648 (Optic atrophy) | 4/7 (P1, P2, P3, P7), bilateral. Wei et al. state that "FASTKD2 mutation is not inherently associated with epileptic seizures, optic atrophy, and loss of visual function". | PMID 36712458; 31944455 |
| Nystagmus | HP:0000639 (Nystagmus) | P6 | PMID 36712458 |
| Stroke-like episode | HP:0002401 (Stroke-like episode) | P3 (right occipital lesion with visual field deficit). P7 had reversible right temporo-occipital diffusion restriction. Shah: reversible left temporal/insular lesions. | PMID 28499982; 36712458; 36531759 |
| Cerebral / hemispheric atrophy | HP:0002059 (Cerebral atrophy) | P1, P2, P6, P7. Often asymmetric, e.g. right hemispheric atrophy at age 5 (P1) and at age 22 (P7). | PMID 18771761; 36712458 |
| Basal ganglia T2 hyperintensity | HP:0012751 (Abnormal basal ganglia MRI signal intensity) | P2, P4, P5, P6 (4/7), mainly globus pallidus. Leigh-like picture in the Tunisian case. | PMID 36712458; 38283147 |
| Increased circulating lactate | HP:0002151 (Increased circulating lactate concentration) | 5/7 mildly to moderately raised (2.2–6.3 mM). P5 and P7 normal or borderline. Described as inconsistent. | PMID 36712458; MedGen |
| Increased CSF lactate | HP:0002490 (Increased CSF lactate) | P2 (3.8 mM) | PMID 18771761 |
| Decreased complex IV activity | HP:0008347 (Decreased activity of mitochondrial complex IV) | P1 muscle COX at 21% of control (14% when normalized to citrate synthase). P2 lymphocyte COX low. Kaur: reduced complex IV in muscle. Normal in P3 and P7 muscle. | PMID 18771761; 39575950; 36712458 |
| Hypertrophic cardiomyopathy | HP:0001639 (Hypertrophic cardiomyopathy) | P5 (1/7) plus the Gonçalves adult. | PMID 31944455; 39094958 |
| Sinus tachycardia | HP:0011703 (Sinus tachycardia) | P5 | PMID 31944455 |
| Myopathy | HP:0003198 (Myopathy) | P7 (mild myopathy on EMG, gastrocnemius atrophy on MRI). Kaur: rhabdomyolysis. | PMID 36712458; 39575950 |
| Hyporeflexia of lower limbs | HP:0002600 (Hyporeflexia of lower limbs) | P6 | PMID 36712458 |
| Pes cavus | HP:0001761 (Pes cavus) | P7 | PMID 36712458 |
| Kidney involvement | No ID looked up. Candidate concepts: focal segmental glomerulosclerosis, proteinuria. | Gonçalves 2025: CKD with subnephrotic proteinuria, FSGS on biopsy, abnormal mitochondria in podocytes, kidney failure needing dialysis. Kaur 2025: AKI secondary to rhabdomyolysis. | PMID 39094958; 39575950 |
| Hypotensive shock, haematological abnormalities | Not looked up | Kaur 2025 (elder sibling) | PMID 39575950 |

**Onset and course**
- Onset ranges from 6 months to 15 years in the table. One adult-onset cardiorenal case is also reported.
- Infantile cases are typically severe and progressive. P2 was bedridden with no communication by age 4.
- Adolescent-onset cases are milder, with relapsing refractory status epilepticus.

**Quality of life.** No formal QoL data (EQ-5D, SF-36 or similar) exist. Reported functional outcomes:
- P1 never walked.
- P2 was gastrostomy-fed and bedridden.
- P7 has about 3 focal seizures a month on four antiseizure medicines, with psychomotor slowing (PMID 36712458).

---

## 4. Genetic and molecular information

**Gene.** FASTKD2, HGNC:29160, at 2q33.3. The MANE transcript is NM_001136193.2. ClinGen shows gnomAD constraint values of pLI 0 and LOEUF 1.21, so the gene is not loss-of-function intolerant in heterozygotes, which fits recessive inheritance. The protein contains a FAST kinase domain and predicted transmembrane segments (aa 403–421 and 482–500), and is imported into mitochondria (PMID 18771761). The FASTK family (FASTK and FASTKD1–5) are "architecturally related RNA-binding proteins" (Jourdain 2017, PMID 29036396).

**Reported variants** (all germline; none somatic)

| Variant | Type | Zygosity / population | Source |
|---|---|---|---|
| c.1246C>T, p.Arg416* (NM_014929; the authors' numbering starts at M17) | Nonsense. Removes the 278 C-terminal residues, including the FAST kinase domain. Absent from 240 control alleles. | Homozygous; Bedouin | PMID 18771761 |
| p.Arg205* (c.613C>T) + p.Leu255Pro (c.764T>C) | Nonsense + missense | Compound heterozygous; Korean. Absent from 302 controls. | PMID 28499982 |
| c.808_809insTTTCAGTTTTG (p.L270fs*11) | Frameshift | Homozygous; Chinese | PMID 31944455 |
| c.868C>T, p.Arg290* | Nonsense. ClinVar lists it as pathogenic for COXPD44. FASTKD2 protein was undetectable in patient lymphocytes (ClinVar RCV001090022 snippet). | Homozygous; and compound heterozygous with c.1859delT (p.S621Lfs*14); Chinese | PMID 31944455 |
| c.911T>C (missense; protein change not in abstract) | Missense, shown to cause loss of function: reduced FASTKD2 and 16S rRNA | Homozygous; Lennox-Gastaut patient | PMID 35729327 |
| c.1072C>T, p.Arg358* | Nonsense. ACMG score 11 (PVS1, PM2, PP5): pathogenic. ClinVar: likely pathogenic (allele ID 1675474). | Homozygous; Austrian, no known consanguinity | PMID 36712458 |
| c.496_497del, p.Leu166GlufsTer2 | Frameshift | Homozygous; Tunisian, Leigh-like | PMID 38283147 |
| c.29G>C, p.(Ser10Thr) (exon 2) | Missense, possibly affecting the mitochondrial targeting region (inferred). FASTKD2 protein reduced in fibroblasts. | Homozygous; adult cardiorenal case | PMID 39094958 |
| Two compound heterozygous missense variants (not specified in abstract) | Missense, likely pathogenic | Indian siblings | PMID 39575950 |
| Novel variants in a Tunisian cohort (details not in abstract) | — | — | Gouiza 2026, PMID 42486174 |

**Mechanism.** Loss of function. Most alleles are truncating, and the missense alleles that were tested lowered protein and 16S rRNA (PMID 35729327; 39094958; 31944455). No gain-of-function or dominant-negative mechanism has been reported.

**Not reported:** population allele frequencies for individual variants (gnomAD was not queried directly), modifier genes, epigenetic changes, chromosomal abnormalities, and founder effects.

---

## 5. Environmental information

There are no known environmental, lifestyle or infectious causes. Intercurrent febrile infection, including gastroenteritis, repeatedly comes before onset or decompensation (PMID 18771761; 39575950; 36712458). It is a trigger, not a pathogen-specific cause.

---

## 6. Mechanism and pathophysiology

**Causal chain**

1. Biallelic FASTKD2 loss-of-function variants (nonsense, frameshift, or destabilizing missense) **lead to** absent or reduced FASTKD2 protein in mitochondria. This is shown in patient lymphocytes (p.Arg290*), fibroblasts (p.Ser10Thr) and the Lennox-Gastaut patient's cells (PMID 31944455; 39094958; 35729327).
2. Loss of FASTKD2, a matrix RNA-binding protein in mitochondrial RNA granules, **results in** loss of binding to its targets, chiefly 16S rRNA (RNR2) and ND6 mRNA. iCLIP in HEK293 cells showed that "FASTKD2 interacts with a defined set of mitochondrial transcripts including 16S ribosomal RNA (RNR2) and NADH dehydrogenase subunit 6 (ND6) messenger RNA" (Popow 2015, PMID 26370583). Antonicka & Shoubridge also found that "DDX28 and FASTKD2 bound the 16S rRNA" (PMID 25683715).
3. This **leads to** aberrant 16S rRNA processing and a "profound and selective reduction" of 16S rRNA, plus abnormal ND6 processing (FASTKD2-null HEK293 cells, PMID 26370583). 16S rRNA was 30% and 54% lower in patient lymphocytes (P4, P5; PMID 31944455), and also lower in the Lennox-Gastaut patient (PMID 35729327).
4. Reduced 16S rRNA **results in** defective assembly of the mitoribosome large subunit. "Both helicases and FASTKD2 are required for mitochondrial ribosome biogenesis" (PMID 25683715).
5. Defective mitoribosomes **lead to** impaired translation of the 13 mtDNA-encoded OXPHOS subunits, measured as reduced de novo mitochondrial protein synthesis (PMID 26370583).
6. This **results in** combined deficiency of the complexes that contain mtDNA-encoded subunits (I, III, IV, V), while complex II is spared:
   - null cells: complex I about 30% of wild type, others 30–60% (PMID 26370583);
   - patient lymphocytes, primary muscle cells and zebrafish knockdown: multi-OXPHOS deficiency with complex II unaffected (PMID 31944455);
   - patient muscle: isolated COX deficiency in some patients (PMID 18771761).
7. OXPHOS deficiency **leads to** lower respiration (basal and maximal OCR), more glycolysis (higher ECAR; 4–8.5-fold higher extracellular lactate in patient lymphocytes) and less ATP (fibroblasts in Kaur 2025) (PMID 26370583; 31944455; 39575950).
8. The energy failure **results in** disease in high-demand tissues. This tissue-level step is inferred; no direct study links it to the clinical findings.
   - 8a. Brain (neurons, basal ganglia, cortex) **leads to** seizures, status epilepticus, stroke-like lesions, Leigh-like basal ganglia lesions, regression and hemispheric atrophy. Atrophy may be partly secondary to prolonged status epilepticus, which is also inferred.
   - 8b. Retinal ganglion cells and optic nerve **lead to** optic atrophy.
   - 8c. Heart (cardiomyocytes) **leads to** hypertrophic cardiomyopathy and sinus tachycardia, partly supported by zebrafish knockdown (PMID 31944455).
   - 8d. Skeletal muscle **leads to** myopathy and rhabdomyolysis, which in turn leads to AKI (PMID 39575950).
   - 8e. Kidney podocytes **lead to** FSGS and CKD, with abnormal podocyte mitochondria (PMID 39094958).
9. Febrile illness **precipitates** decompensation in already energy-limited tissue (clinical observation; the mechanism is inferred).

**Side branch: apoptosis.** This is older, unconfirmed evidence. Mutant fibroblasts showed less nuclear fragmentation after staurosporine, and overexpression caused apoptosis, so Ghezzi 2008 proposed "a role in mitochondrial apoptosis" (PMID 18771761). The authors noted the overexpression effect might be nonspecific. Later work places FASTKD2 mainly in RNA processing.

**Tissue specificity.** OXPHOS defects vary between tissues:
- Fibroblast OXPHOS was normal in P1, P2 and P7.
- Muscle COX was low in P1 but muscle was normal in P3 and P7.
- Lymphocytes were abnormal in P2, P4 and P5 (PMID 36712458).

Normal biochemistry in a single tissue therefore does not rule out the diagnosis.

**Suggested GO terms**
- Biological process:
  - GO:0000963 (mitochondrial RNA processing)
  - GO:1902775 (mitochondrial large ribosomal subunit assembly)
  - GO:0032543 (mitochondrial translation)
  - GO:0006119 (oxidative phosphorylation)
  - GO:0032981 (mitochondrial respiratory chain complex I assembly)
  - GO:0006123 (mitochondrial electron transport, cytochrome c to oxygen)
  - GO:0006915 (apoptotic process), weakly supported
- Molecular function:
  - GO:0019843 (rRNA binding)
  - GO:0003729 (mRNA binding)
- Cellular component:
  - GO:0005759 (mitochondrial matrix)
  - GO:0005743 (mitochondrial inner membrane)
  - GO:0035770 (ribonucleoprotein granule); no specific "mitochondrial RNA granule" term was found

**Cell types (CL)**
- CL:0000540 (neuron)
- CL:0000740 (retinal ganglion cell)
- CL:0000746 (cardiac muscle cell)
- CL:0008002 (skeletal muscle fiber)
- CL:0000057 (fibroblast) and CL:0000542 (lymphocyte), both used for diagnostic and functional testing

Podocytes are relevant (PMID 39094958), but no CL ID was looked up.

**Omics.** No transcriptomic, proteomic, metabolomic, single-cell, spatial or CRISPR-screen data specific to the disease were found, apart from iCLIP and Northern blots in HEK293 (PMID 26370583).

---

## 7. Anatomical structures affected

- **Primary organs:**
  - Brain, UBERON:0000955 (brain): cerebral hemisphere, UBERON:0001869 (cerebral hemisphere); basal ganglia, UBERON:0002420 (basal ganglion); globus pallidus, UBERON:0001875 (globus pallidus).
  - Optic nerve, UBERON:0000941 (cranial nerve II).
- **Secondary involvement:**
  - UBERON:0000948 (heart)
  - UBERON:0001134 (skeletal muscle tissue)
  - kidney: glomerulus/podocytes (no UBERON ID looked up)
- **Subcellular:** mitochondrial matrix and inner membrane (see §6). In Ghezzi 2008, the mature imported protein was protected from proteinase K and import required membrane potential (PMID 18771761).
- **Lateralization:**
  - Brain atrophy and acute lesions are often **asymmetric**: right hemispheric in P1 and P7, left-predominant basal ganglia in P2, right occipital in P3, left temporal in Shah 2021.
  - Globus pallidus lesions are bilateral and symmetric in P5 and P6.
  - Optic atrophy is bilateral (PMID 18771761; 36712458; 36531759).

---

## 8. Temporal development

- **Onset:**
  - infantile, 6–22 months (P1, P2, P4–P6);
  - adolescent, 14–15 years (P3, P7);
  - adult, cardiorenal (PMID 39094958).
  - The pattern is often acute or subacute after a febrile trigger. HP:0003593 (Infantile onset) applies to the majority.
- **Progression:**
  - Infantile cases: progressive neurodevelopmental deterioration.
  - Adolescent cases: episodic and relapsing. P7 had status epilepticus at 14, was seizure-free for 7 years, then had super-refractory SE at 21.
  - Kaur siblings: episodic acute encephalomyopathy with normal neurology between episodes (PMID 39575950).
  - The disease is lifelong. No spontaneous remission is reported, apart from resolution of acute MRI lesions (P7, Shah).
- **Critical periods:** febrile illnesses and episodes of status epilepticus are windows of vulnerability (clinical inference from the case reports).

---

## 9. Inheritance and population

- **Inheritance:** autosomal recessive, HP:0000007 (Autosomal recessive inheritance). Carrier parents were confirmed in Ghezzi 2008, Yoo 2017 and Astner-Rohracher 2023.
- **Prevalence:** unknown; very rare. About 15 molecularly confirmed individuals in about 11 families have been published up to 2025 (count compiled from the papers in §3). The Tunisian cohort adds more families (PMID 42486174). In 2022, Wu et al. noted that 7 patients had been reported before their case (PMID 35729327).
- **Penetrance and expressivity:** heterozygous carriers are unaffected. Expressivity is highly variable, from severe infantile encephalopathy to adolescent epilepsy with normal cognition (PMID 36712458), and to adult cardiorenal disease without neurological involvement (PMID 39094958). Wei et al. stress "a high degree of clinical heterogenicity" (PMID 31944455).
- **Ancestry:** Bedouin (Israel), Korean, Chinese, Austrian, Tunisian, Indian, and a Portuguese centre.
- **Consanguinity:** present in several homozygous families.
- **Not documented:** founder effects, carrier frequency, sex ratio (7-patient table: 4 F, 3 M), anticipation, and germline mosaicism.

---

## 10. Diagnostics

- **Laboratory tests:**
  - Plasma and CSF lactate: often mildly raised but can be normal.
  - Respiratory chain enzyme activities in muscle: may show isolated complex IV deficiency, or may be normal.
  - Fibroblasts: often normal (OXPHOS and OCR).
  - Lymphocytes: COX activity, multi-complex deficiency, 16S rRNA levels.
  - FASTKD2 protein by Western blot.
  - Sources: PMID 18771761; 31944455; 36712458; 39094958.
- **Imaging:**
  - Brain MRI: bilateral globus pallidus or basal ganglia T2 hyperintensity (Leigh-like); reversible stroke-like cortical lesions with diffusion restriction; asymmetric hemispheric atrophy.
  - FDG-PET hypometabolism in atrophic regions (P7).
  - Muscle MRI showed gastrocnemius involvement (P7).
- **Electrophysiology:**
  - EEG: lateralized periodic discharges and NCSE patterns.
  - Delayed visual evoked potentials in P3.
  - Myopathic EMG in P7.
  - ECG: sinus tachycardia (P5); right bundle branch block (P7).
- **Other:** echocardiography for HCM. Kidney biopsy in the cardiorenal case showed FSGS, foot-process effacement and abnormal podocyte mitochondria (PMID 39094958).
- **Genetic testing:**
  - Exome sequencing gave the diagnosis in Astner-Rohracher, Wu, Shah, Gouiza and Kaur. In P7 it was done after negative testing for m.3243A>G, m.8344A>G, POLG and FXN (PMID 36712458).
  - A targeted panel (mtDNA + 73 nuclear genes) worked in Yoo 2017.
  - FASTKD2 appears on mitochondrial nuclear-gene panels (e.g. PanelApp panels 112/537/539).
  - In the Tunisian cohort, exome followed by mtDNA sequencing gave a 70% diagnostic yield across mitochondrial disease (PMID 42486174).
  - Recommended approach: exome or genome sequencing with mtDNA analysis.
  - CMA, karyotype, FISH and repeat-expansion testing are not relevant.
- **Clinical criteria:** there are no disease-specific criteria. Astner-Rohracher advise that young age at onset plus multisystem involvement should prompt genetic testing in NORSE.
- **Differential diagnosis** (from the case reports):
  - MELAS (m.3243A>G);
  - MERRF (m.8344A>G);
  - POLG disease;
  - Leigh syndrome from other genes;
  - autoimmune or viral encephalitis;
  - FIRES/NORSE of other causes;
  - Rasmussen encephalitis. Ghezzi screened 5 Rasmussen patients and found no FASTKD2 variants, but noted the phenotype "phenocopies" it.
- **Screening:** no newborn screening. Cascade carrier testing for known familial variants is possible.

---

## 11. Outcome and prognosis

- **Deaths:**
  - The elder Shah sibling died suddenly from status epilepticus (PMID 36531759).
  - Both Kaur siblings died early, the elder from hypotensive shock with rhabdomyolysis and AKI (PMID 39575950).
  - No deaths are reported in the 7-patient table. Contact with Ghezzi P2 was lost.
  - No survival statistics exist.
- **Morbidity:**
  - severe intellectual and motor disability in infantile cases;
  - refractory epilepsy;
  - visual impairment from optic atrophy;
  - kidney failure needing dialysis (cardiorenal case);
  - complications of treating status epilepticus, such as propofol infusion syndrome and septic multiorgan failure (P7).
- **Prognostic factors:** earlier onset is associated with more severe disease (P1, P2, P4–P6 vs P3, P7). Yoo raised the possibility of inter-allelic heterogeneity. No biomarkers are validated.

---

## 12. Treatment

There is no disease-specific therapy. Management is supportive.

- **Antiseizure medication:**
  - P7: levetiracetam, lacosamide, phenytoin, perampanel; earlier topiramate and phenobarbital. Agents: NCIT:C264 (Anticonvulsant Agent); CHEBI:6437 (levetiracetam).
  - Status epilepticus was treated with benzodiazepines, thiopental, midazolam/ketamine, high-dose magnesium, IVIG and corticosteroids. In P7 it stopped on day 13 (PMID 36712458).
  - Shah 2021 reported resolution of SE with multiple antiseizure drugs.
  - No retrieved source gives FASTKD2-specific advice on valproate, so none is stated here.
- **Coenzyme Q10:** given to P3 and P7. Agents: NCIT:C916 (Coenzyme Q10); CHEBI:46245 (coenzyme Q10). No efficacy data are reported.
- **Ketogenic diet:** NCIT:C173168 (Ketogenic Diet). Tried in P7; stopped because it gave no seizure benefit and was poorly tolerated.
- **Supportive care:**
  - gastrostomy feeding (P2);
  - dialysis (cardiorenal case);
  - rehabilitation, NCIT:C15302 (Physical Therapy), as appropriate.
- **Surgical:** none specific.
- **Gene, cell, RNA or targeted therapies:** none reported.
- **Clinical trials:** none found that are specific to FASTKD2.
- **Pharmacogenomics:** none found.

---

## 13. Prevention

- **Primary prevention:**
  - genetic counseling, NCIT:C15240 (Genetic Counseling), for carrier couples;
  - carrier testing of relatives;
  - prenatal or preimplantation diagnosis once familial variants are known.
  - Recurrence risk for carrier parents is 25%, which follows from autosomal recessive inheritance.
- **Tertiary prevention:**
  - Prompt management of fever and intercurrent illness, given the repeated febrile triggers.
  - Early aggressive treatment of status epilepticus.
  - Cardiac (echocardiography/ECG), ophthalmologic and renal surveillance, given the reported HCM, optic atrophy and FSGS.
  - These recommendations are inferred from the case reports; the GeneReviews management section was not retrieved.
- **Not applicable:** vaccines, public-health or environmental measures.

---

## 14. Other species and natural disease

- **Naturally occurring disease:** none found (OMIA was not searched successfully).
- **Orthologs:** mouse *Fastkd2* (MGI:1922869; synonym 2810421I24Rik) and a zebrafish ortholog, used in knockdown work (PMID 31944455). Database IDs for the zebrafish gene and NCBITaxon IDs were not looked up.
- **Conservation:** the FASTK family "appeared early in the history of multicellular animals (Metazoa)" (Jourdain 2017, PMID 29036396).
- **Zoonotic relevance:** none.

---

## 15. Model organisms

| Model | Findings | Source |
|---|---|---|
| Human HEK293 FASTKD2-null (CRISPR) and RNAi | Loss of 16S rRNA; ND6 processing defect; higher 7S RNA; less mitochondrial translation; lower OCR and higher ECAR; poor growth on galactose; complex I about 30% of wild type, complex II normal; mtDNA not depleted. RNAi had weaker effects. | PMID 26370583 |
| Human cells (granule proteomics) | FASTKD2 is required for mitoribosome biogenesis and binds 16S rRNA | PMID 25683715 |
| Patient lymphocytes, fibroblasts and primary muscle cells (knockdown) | Multi-OXPHOS deficiency with complex II spared; lower 16S rRNA; higher lactate output. Fibroblasts are often normal. | PMID 31944455; 18771761; 36712458 |
| Zebrafish FASTKD2 knockdown | Multi-OXPHOS deficiency. Partly reproduced the cardiac phenotype (sinus tachycardia/HCM). | PMID 31944455 |
| Mouse *Fastkd2* knockout (IMPC; MGI CRISPR allele MGI:7298954; commercial C57BL/6J KO) | IMPC tested 18/24 physiological systems; 5 showed significant effects (vision/eye, mortality/aging, integument, immune, hematopoietic), including abnormal coat appearance. Viability data could not be read. No published neurological, cardiac or OXPHOS characterization was found. | https://www.mousephenotype.org/data/genes/MGI:1922869 |

**Limitations of the models:**
- No mammalian model has been shown to reproduce the encephalopathy, epilepsy or optic atrophy.
- The zebrafish data come from knockdown, not stable mutants.
- Cell models show that tissue specificity matters: fibroblasts are often biochemically normal.

---

## Key references (all retrieved this session)

- Ghezzi D et al. *Am J Hum Genet* 2008;83:415–23. PMID 18771761. https://pmc.ncbi.nlm.nih.gov/articles/PMC2556431/
- Antonicka H, Shoubridge EA. *Cell Rep* 2015;10:920–32. PMID 25683715
- Popow J et al. *RNA* 2015;21:1873–84. PMID 26370583. https://pmc.ncbi.nlm.nih.gov/articles/PMC4604428/
- Yoo DH et al. *Mitochondrion* 2017;35:54–58. PMID 28499982
- Jourdain AA et al. *Nucleic Acids Res* 2017;45:10941–47. PMID 29036396
- Wei X et al. *Hum Mutat* 2020;41:961–72. PMID 31944455
- Shah R, Balasubramaniam S. *J Pediatr Neurosci* 2021;16:319–22. PMID 36531759
- Wu T et al. *J Hum Genet* 2022;67:589–94. PMID 35729327
- Astner-Rohracher A et al. *Front Neurol* 2023;13:1063733. PMID 36712458. https://pmc.ncbi.nlm.nih.gov/articles/PMC9875587/
- Gouiza I et al. *Front Genet* 2023;14:1259826. PMID 38283147
- Gonçalves FP et al. *Am J Kidney Dis* 2025;85:119–23. PMID 39094958
- Kaur N et al. *Ann Hum Genet* 2025;89:77–88. PMID 39575950
- Gouiza I et al. *Mitochondrion* 2026;91:102195. PMID 42486174
- ClinGen FASTKD2: https://search.clinicalgenome.org/kb/genes/HGNC:29160
- MedGen COXPD44: https://www.ncbi.nlm.nih.gov/medgen/1718899
- MGI DO page: https://www.informatics.jax.org/disease/OMIM:618855

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 16 |
| Resolved | 16 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 9 |
| Quoted claims found in source | 7 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 16 |
| On topic | 12 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:31944455` *(abstract only)*: "Detailed biochemical analysis shows variable combined deficiencies of mitochondrial oxidative complexes that appear to be tissue-specific"
  - closest text in source: "Mitochondrial functional analysis revealed that mutations in FASTKD2 impaired the mitochondrial function in patient-derived lymphocytes due to the deficiency in multi-OXPHOS complexes, whereas mitochondrial complex II remained unaffected"
- `PMID:29036396` *(abstract only)*: "appeared early in the history of multicellular animals (Metazoa)"
  - Text part not found as substring: 'appeared early in the history of multicellular animals (Metazoa)' (note: only abstract available for PMID:29036396, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 64 |
| Resolved | 58 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 5 |
| Terms whose name was checked | 55 |
| Terms named correctly | 55 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:0070424` (1 mention)
- `OMIM:618855` (3 mentions)
- `ORDO:166105` (1 mention)
- `MGI:1922869` (3 mentions)
- `MGI:7298954` (1 mention)

58 of 64 terms resolved to a current term; the rest could not be looked up either way.