---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-18T20:55:40.842486'
end_time: '2026-12-18T21:03:12.906723'
duration_seconds: 452.06
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: SCO2-Related Axonal Charcot-Marie-Tooth Disease
  mondo_id: MONDO:0033850
  category: Mendelian
  causal_genes: SCO2
  omim_id: not recorded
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
  - claude-opus-5-5
  web_search_requests: 3
  num_turns: 15
  total_cost_usd: 1.2141008849999997
  session_id: 2fcb095b-a502-4591-be10-72cc1f5c40f5
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 170
  retrieval_calls: 167
  assistant_text_blocks: 2
citation_count: 8
reference_validation:
  total_references: 26
  verified: 26
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 2
  quotes_valid: 1
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:29351582
  relevance_assessed: 26
  on_topic: 13
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 84
  verified: 78
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 63
  labels_matching: 63
  not_configured: 5
  not_configured_terms:
  - Orphanet:521411
  - GARD:0022143
  - MedGen:1800474
  - UMLS:C5569051
  - ORPHA:521411
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** SCO2-Related Axonal Charcot-Marie-Tooth Disease
- **MONDO ID:** MONDO:0033850 (if available)
- **Causal gene(s):** SCO2
- **OMIM:** not recorded
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **SCO2-Related Axonal Charcot-Marie-Tooth Disease** covering all of the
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

I'm fetching the main SCO2-CMT papers and the database entries to get exact quotes and identifiers.

# SCO2-Related Axonal Charcot-Marie-Tooth Disease: Research Report

**How I scoped this.** The report covers the disease at **MONDO:0033850**, caused by biallelic variants in **SCO2** (HGNC:10604 (SCO2)), which encodes a mitochondrial copper metallochaperone needed to assemble cytochrome c oxidase (complex IV). The current MONDO label is "autosomal recessive axonal charcot-marie-tooth disease due to copper metabolism defect". It cross-references Orphanet:521411, GARD:0022143, MedGen:1800474 and UMLS:C5569051. Its parents are MONDO:0006025 (autosomal recessive disease) and MONDO:0017762 (disorder of copper metabolism), per EBI OLS4 (https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?obo_id=MONDO:0033850). UniProt lists Orphanet 521411 under SCO2, which confirms the gene link (https://rest.uniprot.org/uniprotkb/O43819.txt).

The report covers the isolated, motor-predominant axonal neuropathy form. It also describes the overlapping SCO2 phenotypes that make up its spectrum (ataxia plus neuropathy, and fatal infantile cardioencephalomyopathy) for context.

**Limits on what I could retrieve.** OMIM, the NCBI Gene/PubMed record pages and Orphanet blocked automated access. Some full texts (the Gangfuß 2022 paper and the Jaksch 2001 paper) were available only as abstracts. Where information was not retrieved, I say so. Quotes are short excerpts from abstracts or full texts that I retrieved.

---

## 1. Disease Information

**Overview.** This is a very rare autosomal recessive axonal neuropathy. It is motor-predominant and starts in infancy, childhood or adolescence. It is caused by biallelic missense, or missense plus truncating, variants in *SCO2* (Rebelo et al., *Brain* 2018, PMID 29351582, DOI 10.1093/brain/awx369, https://pmc.ncbi.nlm.nih.gov/articles/PMC5837310).

SCO2 had been known for "fatal infantile cardioencephalomyopathy". This paper first described the CMT presentation in two unrelated patients: *"Different from previously described cases, our patients developed predominantly motor neuropathy, they survived infancy"* (PMID 29351582 abstract). A 2026 case report concludes that *"SCO2-related disease can present as an isolated axonal neuropathy"* (Rebelo et al., *J Peripher Nerv Syst* 2026;31(3):e70150, PMID 42493470, DOI 10.1111/jns.70150, PMC13395627).

**Identifiers**

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0033850 (autosomal recessive axonal charcot-marie-tooth disease due to copper metabolism defect) |
| Orphanet | ORPHA:521411, "Autosomal recessive axonal Charcot-Marie-Tooth disease due to copper metabolism defect" (via UniProt and MONDO xrefs; the Orphanet page itself was blocked) |
| GARD / MedGen / UMLS | GARD:0022143; MedGen 1800474; UMLS C5569051 (MONDO xrefs) |
| OMIM | No distinct phenotype MIM for the CMT form was retrieved. The gene is MIM 604272. Related phenotypes are MIM 604377 (mitochondrial complex IV deficiency, nuclear type 2; MONDO:0011451 (cardioencephalomyopathy, fatal infantile, due to cytochrome c oxidase deficiency 1)) and MIM 608908 (myopia 6, disputed). Source: UniProt O43819. Genomics England PanelApp notes that the axonal phenotype "without cardiac presentation has not yet been recorded" in OMIM or Gene2Phenotype (https://panelapp.genomicsengland.co.uk/panels/846/gene/SCO2/). |
| ICD-10 / ICD-11 / MeSH | Not retrieved (Orphanet page blocked). |

**Classification debate.** The original paper called the disease "CMT type 4", an older label for autosomal recessive CMT. Vallat et al. argued that an axonal process should be called CMT2, not CMT4 (*Brain* 2018, PMID 30084872, DOI 10.1093/brain/awy207), and the authors replied (PMID 30084871). Related grouping terms are MONDO:0018995 (Charcot-Marie-Tooth disease type 4), which PanelApp uses, and MONDO:0018993 (Charcot-Marie-Tooth disease type 2).

**Synonyms seen in the literature and databases:**
- SCO2-related CMT
- CMT4 (axonal) due to SCO2
- Early-onset axonal CMT due to SCO2
- AR axonal CMT due to copper metabolism defect
- SCO2-related motor-predominant axonal neuropathy

**Data source type.** Everything here comes from single-patient and family case reports (about 6 to 9 individuals in total) plus aggregated curation resources (PanelApp, MONDO, UniProt). There are no registry or EHR cohort data.

## 2. Etiology

- **Cause:** germline biallelic loss-of-function or hypomorphic variants in *SCO2*.
- **Genetic risk factors:**
  - The only established risk factor is biallelic pathogenic *SCO2* variants.
  - Consanguinity was present in one ataxia-neuropathy family: West African parents described as "distantly related" (Barcia et al. 2019, PMID 31844624, PMC6895674).
  - The common severe allele E140K (c.418G>A) also occurs in the CMT phenotype when paired with a milder allele (PMID 29351582).
- **Modifiers:** none identified. Rebelo 2018 speculated that the milder phenotype may reflect the specific variant combinations or modifier genes (PMID 29351582).
- **Environmental risk factors:** none documented. Copper deficiency from any cause produces neuropathy and myeloneuropathy. The authors raise this as a mechanistic parallel, not a demonstrated gene-environment interaction (PMID 29351582).
- **Protective factors and gene-environment interactions:** none reported.

## 3. Phenotypes

The table pools data from:
- Rebelo 2018: two patients (P1 female with onset in infancy; P2 male with onset at 12 years), PMID 29351582.
- Gangfuß 2022: two brothers, homozygous p.Gly121Arg, "isolated axonal motor neuropathy", PMID 35112411.
- Rebelo 2026: one 15-year-old female, PMID 42493470.

The ataxia spectrum is shown separately:
- Barcia 2019: two siblings, PMID 31844624.
- Rucheton 2021: one adult, PMID 34746378.

Frequencies are counts over individuals with the core CMT phenotype (n = 5; Gangfuß has abstract-level detail only).

| Phenotype | HPO | Frequency / details | Onset, severity, course |
|---|---|---|---|
| Motor-predominant axonal neuropathy | HP:0007002 (Motor axonal neuropathy) | 5/5 | Infancy to adolescence; progressive, length-dependent |
| Distal weakness | HP:0002460 (Distal muscle weakness) | 3/3 with detailed exams (P1, P2, Rebelo 2026). P1 had MRC 0 in TA and gastrocnemius; P2 had TA/gastrocnemius MRC 2. | Progressive |
| Distal wasting | HP:0003693 (Distal amyotrophy) | 3/3 detailed. "Striking lower leg atrophy" in P2; foot, leg and hand-intrinsic atrophy in the 2026 case. | Progressive |
| Foot dorsiflexor weakness / steppage gait | HP:0009027 (Foot dorsiflexor weakness); HP:0003376 (Steppage gait) | 3/3 detailed; all used AFOs | Progressive |
| Hand weakness | HP:0030237 (Hand muscle weakness) | P1 (FDI/APB 2, ADM 0); 2026 case (asymmetric hand-intrinsic atrophy); P2 mild difficulty with buttons | Later or variable |
| Proximal weakness | HP:0003701 (Proximal muscle weakness) | P1 only (severe infant-onset; wheelchair-dependent by about 5 years) | Severe end |
| Motor delay | HP:0001270 (Motor delay) | P1 (could not lift head at 6 months) | Infantile |
| Toe walking / frequent falls | HP:0030051 (Tip-toe gait); HP:0002359 (Frequent falls) | P1; falls also in 2026 case | Childhood |
| Areflexia / hyporeflexia | HP:0001284 (Areflexia); HP:0001265 (Hyporeflexia) | P1 areflexic. P2 lost only ankle reflexes. The 2026 case had preserved, slightly brisk knee and biceps reflexes. | Variable |
| Reduced distal vibration sense | HP:0006886 (Impaired distal vibration sensation) | 3/3 detailed, all mild | Mild sensory involvement |
| Foot deformity | HP:0001761 (Pes cavus); HP:0001763 (Pes planus) | P2 pes planus/flat feet; 2026 case right pes cavus, left pes planus, hammertoes. P1's carrier parents had pes cavus. | — |
| Cranial or bulbar signs | HP:0000508 (Ptosis); HP:0000577 (Exotropia); HP:0010628 (Facial palsy); HP:0001260 (Dysarthria); HP:0002380 (Fasciculations) | P1 only (exotropia operated twice; bilateral ptosis, facial weakness, facial fasciculations, dysarthria) | Severe infantile case |
| Muscle cramps | HP:0003394 (Muscle spasm) | P2 (hand cramping) | — |
| Mildly raised lactate | HP:0002151 (Increased circulating lactate concentration) | P1 3.5 mmol/L with normal L:P ratio; P2 normal | — |
| Cardiac rhythm findings | HP:0006682 (Premature ventricular contraction) | P2: 30% PVC burden on Holter, normal echo. 2026 case: ectopic low right atrial rhythm. No cardiomyopathy reported in the CMT cases. | Needs surveillance |
| Low CMAPs | HP:0033383 (Decreased compound muscle action potential amplitude) | 3/3 with NCS values | — |
| Chronic denervation on EMG or biopsy | HP:0003444 (EMG: chronic denervation signs) | P1 muscle biopsy showed chronic denervation atrophy; SMA was initially considered. P2 had large polyphasic MUPs. | — |
| Complex IV deficiency | HP:0008347 (Decreased activity of mitochondrial complex IV) | Fibroblasts: P2 and the 2026 case clearly; P1 reduced only relative to citrate synthase | Laboratory |

**Ataxia-neuropathy spectrum (overlapping phenotype)**
- **Barcia 2019:** siblings with cerebellar ataxia (HP:0001251 (Ataxia)), "severe axonal neuropathy", distal atrophy, cerebellar vermis atrophy, strabismus, and raised lactate in plasma (2.7–3.1 mmol/L) and CSF. Hearts were normal. Both carried homozygous p.Arg255Trp (PMID 31844624).
- **Rucheton 2021:** an adult-onset case (age 40–41) with:
  - cerebellar ataxia (SARA 12/40)
  - areflexia and a severe sensory axonal neuropathy
  - hearing loss
  - pigmentary retinopathy and cataract
  - a few COX-negative muscle fibres
  - genotype p.Arg60Gln/p.Gly193Ser (PMID 34746378).

**Quality of life.** No EQ-5D, SF-36 or CMT-specific PROM data were retrieved. Functional impact by case:
- P1 was wheelchair-dependent from early childhood (CMTNS-2 21/36, CMTES-2 17/28).
- P2 was ambulatory with AFOs and working as a mechanic at 26 (CMTES-2 7/28) (PMID 29351582).
- The 2026 case used bilateral AFOs.

## 4. Genetic/Molecular Information

**Gene.** *SCO2* (HGNC:10604 (SCO2); OMIM 604272; protein UniProt O43819).
- Protein: 266 amino acids, with a mitochondrial transit peptide at residues 1–41 and a single transmembrane helix at 61–78.
- Thioredoxin domain at 85–259, with Cu(I)-binding residues C133, C137 and H224 (the CxxxC motif).
- UniProt function: *"Copper metallochaperone essential for the synthesis and maturation of cytochrome c oxidase subunit II (MT-CO2/COX2); together with SCO1, facilitates the incorporation of copper into the Cu(A) site."*

**Variants reported with a neuropathy-predominant phenotype**

| Report | Genotype | Type | Classification / notes |
|---|---|---|---|
| Rebelo 2018, P1 | c.418G>A p.(Glu140Lys) / c.505C>A p.(Pro169Thr) | Missense / missense | E140K is the established pathogenic allele in infantile disease. P169T is novel and absent from ExAC, ESP, 1000 Genomes and dbSNP. |
| Rebelo 2018, P2 | c.404A>G p.(Asp135Gly) / c.512G>A p.(Arg171Gln) | Missense / missense | D135G sits in the CxxxC motif. R171 is the residue of the previously reported R171W. The clinical text and table call the first variant "N135F", which is an internal inconsistency. |
| Gangfuß 2022 (2 brothers) | c.361G>C p.(Gly121Arg), homozygous | Missense | Pathogenic per authors (PMID 35112411) |
| Rebelo 2026 | p.(Arg120Trp) / p.(Asp252ValfsTer24) | Missense / frameshift (stop-loss extension) | Both VUS on initial testing. Functional data (absent protein) supported pathogenicity. Arg120Trp: CADD 27.4, REVEL 0.83. |
| Barcia 2019 (ataxia + neuropathy) | NM_001169109.1 c.763C>T p.(Arg255Trp), homozygous | Missense | rs112793292; ExAC 0.00080%; VUS in ClinVar at the time |
| Rucheton 2021 (adult ataxia + sensory neuropathy) | NM_005138.3 c.[179G>A];[577G>A], p.(Arg60Gln);(Gly193Ser) | Missense / missense | Arg60Gln VUS (PM2, PM3, PP2, BP4); Gly193Ser previously reported as pathogenic |

**Other molecular details**
- **Origin and mechanism:** all variants are germline. Loss of function or hypomorphism is the proposed mechanism. The 2026 abstract states the fibroblast data show *"complete absence of SCO2 protein and reduced mitochondrial complex IV activity, supporting a loss-of-function mechanism"*. Gangfuß 2022 found *increased* levels of the mutant protein, with COX-subunit dysregulation in leukocytes (PMID 35112411).
- **Genotype-phenotype:** Rucheton et al. link milder phenotypes to genotypes with only one thioredoxin-domain missense variant. Severe pediatric disease carries two thioredoxin-domain missense variants, or one plus a truncating variant (PMID 34746378). Rebelo 2018 describes E140K as likely partial loss of function, because E140K homozygotes have later onset; Jaksch 2001 reports E140K homozygotes with delayed infantile cardiomyopathy and "neurogenic muscular atrophy" (PMID 11673586).
- **Gene-level curation:**
  - PanelApp: Green (high evidence) for hereditary neuropathy, mode of inheritance "BIALLELIC, autosomal or pseudoautosomal". The evidence cited is "four unrelated cases identified with CMT type 4 (axonal polyneuropathy)" (PMIDs 29351582, 31844624, 35112411).
  - ClinGen: the 2026 paper reports a "limited" gene–disease classification for SCO2 and CMT.
- **Myopia link:** heterozygous *SCO2* variants were proposed as a cause of autosomal-dominant high myopia (MYP6). Later human and mouse data dispute this (PMID 26427993).
- **Not retrieved:** gnomAD allele frequencies for these variants, and data on modifier genes, epigenetics and chromosomal abnormalities. None have been reported for this disease.

## 5. Environmental Information

- No environmental, lifestyle or infectious causes have been reported.
- One relevant parallel: acquired copper deficiency causes neuropathy and motor neuron disease, as noted in the Rebelo 2018 discussion (PMID 29351582). This suggests copper status could matter, but that is not demonstrated in SCO2 patients.
- Serum copper and ceruloplasmin were normal in the patients (PMID 29351582; PMID 42493470).

## 6. Mechanism / Pathophysiology

**Causal chain**
1. Biallelic *SCO2* variants (missense near the CxxxC Cu-binding loop, or truncating) **lead to** reduced or absent SCO2 protein. This is demonstrated in fibroblasts (PMID 29351582; PMID 42493470). Gangfuß 2022 is an exception: mutant protein was increased, with dysregulated COX subunits (PMID 35112411).
2. Loss of SCO2 copper-chaperone function **results in** failure to deliver Cu(I) to the CuA site of MT-CO2/COXII. This is inferred from protein function (UniProt O43819) and supported by reduced COXII levels in fibroblasts (PMID 29351582).
3. Defective COXII metallation **leads to** impaired complex IV assembly and reduced complex IV activity. This is demonstrated:
   - in fibroblasts (PMID 29351582; 42493470; 34746378, where blue-native PAGE showed "almost complete absence of the CIV band");
   - in muscle (PMID 31844624; 34746378).
4. In parallel, SCO2 dysfunction **results in** reduced cellular copper, about three-fold lower in fibroblasts (P < 0.0001; PMID 29351582). It is unclear how this differs from infantile SCO2 cases, where fibroblasts showed *increased* copper uptake (PMID 11673586). In the mouse model, mitochondrial copper was reduced while total tissue copper was normal (PMID 19837698).
5. The combined bioenergetic and copper defect in long peripheral axons **leads to** length-dependent axonal degeneration. This step is *inferred*: no patient nerve tissue was examined, and Seahorse respiration in fibroblasts was not significantly reduced (PMID 29351582). Branches of this step:
   - Primary neuronal or axonal vulnerability: motor-predominant, with chronic denervation in muscle.
   - Possible glial contribution: knockdown of the fly ortholog *Scox* in glia caused locomotor and synaptic defects (PMID 34707123; model evidence only).
6. Axonal loss **results in** distal weakness, wasting, foot drop, steppage gait, low CMAPs and mild sensory loss. In more severe or different genotypes, additional CNS (cerebellar) or cardiac involvement occurs, reflecting broader COX deficiency (PMID 31844624; 11673586).

**Checklist detail**
- **Pathways and processes:**
  - GO:0033617 (mitochondrial respiratory chain complex IV assembly)
  - GO:0006878 (intracellular copper ion homeostasis)
  - GO:0006825 (copper ion transport)
  - GO:0006123 (mitochondrial electron transport, cytochrome c to oxygen)
- **Molecular function:**
  - GO:0016531 (copper chaperone activity)
  - GO:0005507 (copper ion binding)
  - Downstream impaired activity: GO:0004129 (cytochrome-c oxidase activity)
- **Cell types:**
  - CL:0008039 (lower motor neuron) and CL:0000100 (motor neuron), as the primary target (inferred)
  - CL:0000101 (sensory neuron), lesser involvement
  - CL:0002573 (Schwann cell), possible contribution based on the fly glia data
  - CL:0000057 (fibroblast), the diagnostic tissue
  - CL:0008002 (skeletal muscle fiber), secondary denervation
- **Chemical entities:** CHEBI:49552 (copper(1+)), CHEBI:29036 (copper(2+)), CHEBI:24996 (lactate).
- **Structural modelling:** a homology model on PDB 2GQM predicts the patient missense variants disrupt ion pairs flanking the C133/C137/H224 copper site (PMID 29351582).
- **Comparison with other mitochondrial CMT genes:** Rebelo 2018 compares the disease with *ATP7A* distal hereditary motor neuropathy (another copper disorder) and *SURF1* (a COX-assembly CMT4K) (PMID 29351582).
- **Immune or epigenetic involvement, and omics/single-cell data:** none reported.

## 7. Anatomical Structures Affected

- **Primary:** UBERON:0000010 (peripheral nervous system), with distal predominance in the lower limbs: UBERON:0003823 (hindlimb zeugopod) and UBERON:0002387 (pes). Nerves involved include UBERON:0015488 (sural nerve) (sensory responses absent or low in P2) and peroneal/tibial motor nerves. Sciatic nerve (UBERON:0001322 (sciatic nerve)) histology was examined only in mice.
- **Secondary:** UBERON:0001134 (skeletal muscle tissue) through denervation. UBERON:0000948 (heart) shows arrhythmias in some CMT cases and cardiomyopathy across the SCO2 spectrum. UBERON:0002037 (cerebellum) is involved in the ataxia variant.
- **Anterior horn:** P1's biopsy initially suggested SMA, and UBERON:0002257 (ventral horn of spinal cord) is plausible but not demonstrated.
- **Subcellular:** GO:0005743 (mitochondrial inner membrane), where SCO2 sits and complex IV assembles; GO:0030424 (axon) as the site of degeneration (inferred).
- **Laterality:** bilateral and largely symmetric. The 2026 case had asymmetric hand-intrinsic atrophy, worse on the right.

## 8. Temporal Development

- **Onset:** ranges from infancy (P1: gross motor delay, could not lift her head at 6 months; HP:0003593 (Infantile onset)) through childhood (2026 case: gait concerns at 2, symptoms around 7; HP:0011463 (Childhood onset)) to adolescence (P2 at 12; HP:0003621 (Juvenile onset)). Gangfuß's siblings are described as "early-onset". In the ataxia spectrum, onset is in toddlers (Barcia) or adults at about 40 (Rucheton).
- **Pattern:** insidious, chronic and progressive. P1 went from AFOs at 3 to a wheelchair by about 5. P2 was still ambulatory 14 years after onset.
- **Disease stages:** no formal staging. No remission has been described. No critical treatment window is known.

## 9. Inheritance and Population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance). Variants were confirmed in trans. Heterozygous parents were clinically normal, although P1's parents had pes cavus, which the authors called "subclinical carrier status" (PMID 29351582).
- **Prevalence:** not established. Fewer than 10 individuals with a predominantly neuropathic phenotype are published across five families plus two ataxia families. An Orphanet prevalence class could not be retrieved.
- **Penetrance and expressivity:** penetrance in biallelic individuals appears complete. Expressivity varies widely across the SCO2 spectrum, from fatal infantile cardioencephalomyopathy to isolated CMT and adult-onset ataxia-neuropathy.
- **Anticipation and mosaicism:** none reported.
- **Founder effects and carrier frequency:** no founder effect is described for the CMT form. Carrier frequency was not retrieved from gnomAD.
- **Reported ancestries:** European (Iowa, USA), German (Gangfuß; country inferred from author affiliations), West African (Barcia, in France), France (Rucheton).
- **Sex ratio:** 4 male and 4 female across the reported cases (counting the Gangfuß brothers). There is no evidence of a sex bias.

## 10. Diagnostics

**Electrophysiology**
- NCS (no exact NCIT term found) and NCIT:C38056 (Electromyography) show a length-dependent axonal, motor-predominant neuropathy:
  - low or absent CMAPs, for example ulnar CMAP 0.3 mV (P1) and peroneal 0.32–0.4 mV;
  - near-normal conduction velocity (43–54 m/s);
  - SNAPs reduced or absent in some (P2), normal in others (2026 case: sural 7 µV).
- EMG shows chronic neurogenic, large polyphasic MUPs (PMIDs 29351582, 42493470).

**Laboratory tests**
- Lactate can be mildly raised.
- Serum copper and ceruloplasmin are normal and do *not* exclude the disease.
- CK is normal or mildly raised.
- Neurofilament light chain was mildly elevated in the 2026 case.

**Biopsy and functional tests**
- NCIT:C51895 (Muscle Biopsy) may show chronic denervation with normal COX/SDH histochemistry (P1), or a few COX-negative fibres (Rucheton).
- Fibroblast studies are the key functional tests for interpreting VUS:
  - complex IV/citrate synthase spectrophotometry;
  - SCO2 and COXII Western blot;
  - blue-native PAGE;
  - ICP-MS cellular copper.

**Imaging and cardiac work-up**
- Brain and spine MRI is normal in the pure CMT form. Cerebellar atrophy and white-matter changes suggest the ataxia variant.
- ECG, Holter and echocardiography are recommended, given the PVCs and atrial ectopy seen.

**Genetic testing**
- Diagnosis rests on genetic testing: NCIT:C101295 (Whole Exome Sequencing), or a hereditary neuropathy panel that includes *SCO2*. PanelApp lists it as Green on panel 846.
- All original cases were found by exome sequencing after negative CMT panels, MFN2 testing or SMN1 testing.
- Whole-mitochondrial-genome sequencing is useful to exclude mtDNA causes of COX deficiency (done in Barcia 2019).
- CMA, karyotype, FISH and repeat-expansion testing have no specific role.

**Differential diagnosis**
- Other axonal CMT2 / dHMN genes: *MFN2* (excluded in P2), *ATP7A*-related distal motor neuropathy, *SURF1*, and other mitochondrial neuropathies.
- SMA: *SMN1* was normal in P1.
- Acquired copper deficiency myeloneuropathy.
- SCO1 and COA6 copper-COX disorders (copper disorders compared with SCO2 in Soma et al. 2018, PMID 30038027).

**Screening:** there is no newborn or population screening. Cascade carrier testing in families is possible once the variants are known.

## 11. Outcome/Prognosis

- **Survival:**
  - The neuropathy-predominant patients survived beyond infancy, as reported at ages 9, 15, 22–26, and in the brothers. The 2018 authors note the variants "have not resulted in cardioencephalomyopathy or a fatal outcome as is typical for SCO2 disease".
  - No survival statistics exist.
  - Classic SCO2 disease (MIM 604377) is usually fatal in infancy (UniProt).
- **Morbidity:** ranges from wheelchair dependence in early childhood (P1) to ambulation with AFOs and employment in adulthood (P2).
- **Complications:**
  - Cardiac arrhythmia (30% PVC burden in P2, referred for possible ablation).
  - Foot deformities.
  - Possible later cardiomyopathy. This is a theoretical concern, because P1 and P2 had "not yet" developed cardiomyopathy.
- **Prognostic factors:** the genotype (two thioredoxin-domain missense or truncating variants indicate more severe disease, PMID 34746378) and age at onset appear to matter. There are no validated prognostic biomarkers.

## 12. Treatment

**No disease-specific therapy has been tested in patients with this phenotype.**

- **Supportive and rehabilitative care:**
  - NCIT:C86054 (Brace), as ankle-foot orthoses
  - NCIT:C15302 (Physical Therapy)
  - NCIT:C121351 (Occupational Therapy)
  - Cardiac rhythm management (antiarrhythmics or ablation were considered for P2)
  - Strabismus surgery (P1, twice)
- **Preclinical experimental approaches** (cell and model evidence only):
  - **Copper supplementation** (NCIT:C391 (Copper); CHEBI:757183 (copper histidine)). COX deficiency in *SCO2* patient myoblasts *"is rescued by copper"* (Jaksch et al. 2001, *Hum Mol Genet*, PMID 11751685, DOI 10.1093/hmg/10.26.3025).
  - **Copper plus bezafibrate** (CHEBI:47612 (bezafibrate)) gave near-complete rescue of COX activity in *SCO2* patient cells (Casarin et al. 2012, *Orphanet J Rare Dis*, PMID 22515166).
  - **Elesclomol** (CHEBI:79369 (elesclomol)), a copper ionophore, restored COX function in yeast, zebrafish and human copper-deficient cells, including *SCO2* patient cells (Soma et al. 2018, *PNAS*, PMID 30038027).
  - **Protein transduction of SCO2** has been reviewed as a strategy (PMID 36678915).
- **Clinical trials:** no NCT trials specific to SCO2 were identified.
- **Pharmacogenomics:** none.

## 13. Prevention

- **Primary prevention:** not applicable.
- **Genetic counseling** (NCIT:C15240 (Genetic Counseling)): 25% recurrence risk for siblings. Carrier testing is available for relatives. Prenatal or preimplantation testing is possible once both variants are known; I found no specific guideline.
- **Tertiary prevention:**
  - Cardiac surveillance (ECG, Holter, echo).
  - Orthotics to prevent falls and contractures.
  - Monitoring for bulbar or respiratory involvement in severe infantile-onset cases.
  - These recommendations are inferred from the case reports, not from guidelines.

## 14. Other Species / Natural Disease

- No naturally occurring animal disease due to *SCO2* was found. I did not query OMIA directly.
- **Orthologs:**
  - Mouse *Sco2* (NCBITaxon:10090 (Mus musculus))
  - Drosophila *Scox* (NCBITaxon:7227 (Drosophila melanogaster))
  - Yeast *SCO1/SCO2* (NCBITaxon:4932 (Saccharomyces cerevisiae)); yeast models of COX assembly are reviewed in PMID 38612624
- Ortholog NCBI Gene IDs were not retrieved (NCBI blocked). The SCO-family copper delivery to the COX CuA site is conserved from yeast to human.

## 15. Model Organisms

- **Mouse** (Yang et al. 2010, *Hum Mol Genet*, PMID 19837698, DOI 10.1093/hmg/ddp477):
  - The *Sco2* knockout is embryonic lethal: *"Whereas homozygous KO mice were embryonic lethals"*.
  - The E129K knock-in (equivalent to human E140K) and KI/KO compound heterozygotes are viable. They show muscle weakness, respiratory-chain and complex IV assembly defects, and reduced mitochondrial copper.
  - **Limitation:** Rebelo 2018 examined sciatic nerves from these mice and found no degeneration (data not shown), so the model does not reproduce the neuropathy.
  - The KI mice also showed no high myopia (PMID 26427993).
  - Cells from these mice have been used for mt-sAC (mitochondrial soluble adenylyl cyclase) studies (PMID 20049744).
- **Drosophila** (Kowada et al. 2021, *Sci Rep*, PMID 34707123): glia-specific *Scox* knockdown caused mitochondrial, synaptic and locomotor defects. This supports a glial contribution to motor dysfunction.
- **Yeast and zebrafish:** copper-deficiency models were used to show elesclomol rescue (PMID 30038027).
- **Patient cells:** fibroblasts, myoblasts and leukocytes (PMIDs 29351582, 42493470, 11751685, 35112411). No iPSC-derived motor neuron model was found.
- **Resources:** MGI (mouse) and FlyBase (*Scox*). Specific allele IDs were not retrieved.

---

### Key references
- Rebelo AP et al. *Brain* 2018;141(3):662–672. PMID 29351582. https://pmc.ncbi.nlm.nih.gov/articles/PMC5837310
- Vallat JM et al. *Brain* 2018 (letter). PMID 30084872. Reply: PMID 30084871.
- Barcia G et al. *Mol Genet Metab Rep* 2019;21:100528. PMID 31844624. https://pmc.ncbi.nlm.nih.gov/articles/PMC6895674/
- Rucheton B et al. *Neurol Genet* 2021;7(6):e630. PMID 34746378. https://pmc.ncbi.nlm.nih.gov/articles/PMC8569615/
- Gangfuß A et al. *Hum Mutat* 2022;43(4):477–486. PMID 35112411. https://www.repository.cam.ac.uk/handle/1810/334082
- Rebelo AP et al. *J Peripher Nerv Syst* 2026;31(3):e70150. PMID 42493470. https://pmc.ncbi.nlm.nih.gov/articles/PMC13395627/
- Jaksch M et al. *Neurology* 2001. PMID 11673586.
- Jaksch M et al. *Hum Mol Genet* 2001. PMID 11751685.
- Casarin A et al. *Orphanet J Rare Dis* 2012. PMID 22515166.
- Soma S et al. *PNAS* 2018. PMID 30038027.
- Yang H et al. *Hum Mol Genet* 2010. PMID 19837698.
- Kowada R et al. *Sci Rep* 2021. PMID 34707123.
- Genomics England PanelApp, SCO2: https://panelapp.genomicsengland.co.uk/panels/846/gene/SCO2/
- UniProt O43819: https://rest.uniprot.org/uniprotkb/O43819.txt
- MONDO:0033850 via EBI OLS4.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 26 |
| Resolved | 26 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 26 |
| On topic | 13 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:29351582` *(abstract only)*: "subclinical carrier status"
  - Text part not found as substring: 'subclinical carrier status' (note: only abstract available for PMID:29351582, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 84 |
| Resolved | 78 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 5 |
| Terms whose name was checked | 63 |
| Terms named correctly | 63 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `Orphanet:521411` (1 mention)
- `GARD:0022143` (2 mentions)
- `MedGen:1800474` (1 mention)
- `UMLS:C5569051` (1 mention)
- `ORPHA:521411` (1 mention)

78 of 84 terms resolved to a current term; the rest could not be looked up either way.