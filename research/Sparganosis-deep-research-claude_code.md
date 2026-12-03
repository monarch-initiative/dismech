---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-11-29T16:46:02.324561'
end_time: '2026-11-29T16:49:55.917585'
duration_seconds: 233.59
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Sparganosis
  mondo_id: MONDO:0005963
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Spirometra disease or disorder; Spirometra infectious disease; Spirometra
    caused disease or disorder; infection by sparganum; sparganosis [larval diphyllobothriasis]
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
  num_turns: 23
  total_cost_usd: 1.0921244550000004
  session_id: 83a4c03c-3b57-4259-9fd0-4a8a3de5e04b
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 29
  retrieval_calls: 27
  assistant_text_blocks: 2
citation_count: 26
reference_validation:
  total_references: 27
  verified: 27
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 10
  quotes_valid: 5
  quotes_unsupported: 5
  unsupported_quote_references:
  - PMID:37659580
  - PMID:28468685
  - PMID:25372227
  - PMID:34059788
  - PMC:PMC8166898
  quotes_not_checkable: 1
  relevance_assessed: 27
  on_topic: 12
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 37
  verified: 27
  not_found: 0
  obsolete: 2
  unverifiable: 8
  confabulation_rate: 0.0
  labels_checked: 3
  labels_matching: 2
  labels_variant: 1
  obsolete_terms:
  - term_id: GO:0020012
    ontology_label: GO_0020012
    replaced_by: GO:0042783
  - term_id: CHEBI:8345
    ontology_label: CHEBI_8345
    replaced_by: CHEBI:29103
  service_unreachable: 8
  obsolescence_unchecked: 6
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Sparganosis
- **MONDO ID:** MONDO:0005963 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Spirometra disease or disorder; Spirometra infectious disease; Spirometra caused disease or disorder; infection by sparganum; sparganosis [larval diphyllobothriasis]
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Sparganosis** covering all of the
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

I'm gathering primary sources on sparganosis: so far epidemiology, the genome, serology and treatment. Next I'll look up clinical case series, the immunology and animal models.

# Sparganosis (MONDO:0005963): Disease Characteristics Report

**How I scoped this report:** Sparganosis is a zoonotic parasitic infection, not a genetic disease. There is no causal human gene ("not recorded" in the template is correct) and no OMIM entry. The cause is infection with the migrating larva (plerocercoid, or "sparganum") of tapeworms of the genus *Spirometra* (Diphyllobothriidae). The proliferating form *Sparganum proliferum* is also included. The genetics sections are therefore marked not applicable, and the parasite's genome takes their place where that is useful.

**Limits of what I could retrieve:** I only had web search and a page-fetch agent. PubMed E-utilities were not available to me, and several full-text pages on PMC returned a CAPTCHA. Most quotes below come from search snippets of abstracts, not from full texts I read myself. Where I could not retrieve a PMID, I give the PMC ID or DOI instead. Claims I could not support are marked as such.

---

## 1. Disease Information

**Overview.** Sparganosis is a foodborne and contact-borne zoonosis. Humans become accidental second intermediate or paratenic hosts of *Spirometra* larvae. The 2015 Lancet Infectious Diseases review describes how people get infected: mainly through "raw or undercooked snake or frog meat, untreated water, or raw flesh used as poultices". It also reports that "more than 1600 cases of sparganosis have been documented worldwide, mostly in east and southeast Asia" (Liu Q et al., *Lancet Infect Dis* 2015;15:1226–35, PMID 26364132, DOI 10.1016/S1473-3099(15)00133-4). A 2022 review gives a higher count: "over 2000 cases have been reported" (Liu W et al., *Animals* 2022;12:1578, PMID 35739914, PMC9219546).

**Identifiers**

| System | ID | Source |
|---|---|---|
| MONDO | MONDO:0005963 | as supplied |
| ICD-10 | B70.1 Sparganosis, under B70 "Diphyllobothriasis and sparganosis". It includes infection due to *Sparganum (mansoni)(proliferum)* | [NHS ICD-10 browser](https://classbrowser.nhs.uk/ICD-10-5TH-Edition/vol1/block-b65-b83.htm); [AAPC](https://www.aapc.com/codes/icd-10-codes/B70.1) |
| ICD-9-CM | 123.5 | [Disease Ontology DOID:10080](https://disease-ontology.org/term/DOID:10080/owl) |
| MeSH | D013031 (Sparganosis); D013032 (Sparganum, the organism) | [MeSH D013031](https://meshb.nlm.nih.gov/record/ui?ui=D013031) |
| DOID | DOID:10080 | [MGI/DO](https://www.informatics.jax.org/disease/DOID:10080) |
| NCIt | C35030 | DO cross-reference |
| UMLS | C0037753 | DO cross-reference |
| Orphanet | not found | No ORPHA number came up in my searches |
| ICD-11 | not retrieved | — |
| OMIM | not applicable | non-genetic |

**Synonyms:** Spirometra infection or infectious disease; infection by sparganum; larval diphyllobothriasis (classified separately in ICD-10); spirometrosis (a term used in the newer taxonomic literature); proliferative sparganosis (the *S. proliferum* form).

**Evidence base:** Almost everything is aggregated from case reports, case series and literature-based epidemiological compilations. There are no registry-based or EHR-derived cohorts, apart from hospital retrospective series.

---

## 2. Etiology

**Causal factors (infectious).**
- **The parasite.** Plerocercoid larvae of *Spirometra* spp. The taxonomy has been substantially revised in the molecular era:
  - True *S. erinaceieuropaei* is restricted to Europe (Kuchta R et al., *Clin Infect Dis* 2021;72:882–890, PMID 32702118).
  - In Asia the human agents are *S. mansoni* and the newly described *S. asiana*. The 2023 paper describing *S. asiana* argues that these two species, "not *S. erinaceieuropaei*, cause human sparganosis or spirometrosis in Asia" (PMID 37659580).
  - A 2026 *Parasitology* review questions whether *Sparganum proliferum* is a valid species ([Cambridge](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0031182026101644)).
- **Life cycle.** Copepods (*Cyclops*) are the first intermediate host. Frogs, snakes, fish, birds and other animals are second intermediate or paratenic hosts. Cats and dogs are the definitive hosts (PMID 35739914).

**Environmental risk factors (human evidence)**
- **Eating raw or undercooked frog or snake meat; drinking untreated water.** In Korea, "consumption of frog/snake and drinking unfiltered water were found in 63.4% and 16.9% of patients, respectively" (Kim JG et al., *J Korean Med Sci* 2018;33(44):e273, PMID 30369856).
- **Frog-flesh poultices (contact route).** In southern and eastern China, "the main mode of transmission was through contact, especially the application of frog meat as a poultice". In northeastern, northern and central China, foodborne transmission predominated (41.6%, 66.7% and 62.4% respectively) (Lu G et al., *Epidemiol Infect* 2014, PMID 25372227).
- **Eating live tadpoles as folk self-medication for skin disease.** In one village in Henan, 56.71% of inhabitants reported this practice. Anti-sparganum IgG was found in 9.47% of tadpole eaters versus 0.78% of non-eaters (P<0.01). The authors conclude: "eating live tadpoles is a high risk behavior for sparganum infection" (Cui J et al., *Infect Dis Poverty* 2017;6:58, PMID 28468685).
- **Rural residence.** 74.7% of the Chinese cases with occupational data were rural (PMID 25372227).
- **Wild frogs sold in markets.** In Guangzhou, 51.9% of wild *Rana tigrina rugulosa* carried spargana and 0% of farmed frogs did. Eggs were found in the feces of 27.5% of dogs and 40.5% of cats (PMID 27777093).
- **Immunocompromise.** This is reported as a risk factor for severe proliferative disease (PMID 35739914, review-level statement).

**Genetic risk and protective factors:** None reported. No GWAS, ClinVar or susceptibility loci were found.

**Environmental protective factors:**
- Thorough cooking of frogs and snakes.
- Filtering or boiling drinking water.
- Avoiding poultices made from raw flesh.
- Farmed rather than wild frogs. This is inferred from the 0% infection rate in farmed frogs (PMID 27777093).

**Gene–environment interactions:** None documented.

---

## 3. Phenotypes

The clinical picture depends on where the larva migrates. In mainland China (1,061 valid cases), the sites were "subcutaneous/muscles (43·1%), followed by eyes (31·0%), CNS (17·9%)" (PMID 25372227). In Korea (438 cases), the sites were subcutaneous tissue in 49.9% and CNS in 36.2% (PMID 30369856).

| Phenotype | Type | Frequency / notes | Suggested HPO |
|---|---|---|---|
| Migratory subcutaneous nodule or mass | sign | Most common form: 43–50% | HP:0001482 Subcutaneous nodule; HP:0100749 (not verified) |
| Breast mass | sign | 34.2% of female Korean cases; often painless and mistaken for a tumor (PMID 30369856) | HP:0010313 Breast mass (not verified) |
| Ocular or orbital involvement (eyelid swelling, proptosis) | sign | 31.0% in China | HP:0000520 Proptosis; HP:0100540 Palpebral edema |
| Seizures | symptom | A common presentation of cerebral disease (PMC8134205) | HP:0001250 Seizure |
| Headache | symptom | Common in cerebral disease | HP:0002315 Headache |
| Hemiparesis | sign | Common in cerebral disease | HP:0001269 Hemiparesis |
| Sensory disturbance | symptom | Common in cerebral disease | HP:0003474 Somatic sensory dysfunction (not verified) |
| Fever, abdominal pain, peritonitis-like illness (visceral) | symptom | Case-level, e.g. after eating tadpoles (PMID 28468685) | HP:0001945 Fever; HP:0002027 Abdominal pain |
| Peripheral eosinophilia | lab | Variable and **not reliable**. Several Korean breast and subcutaneous cases had no eosinophilia. In one case it was 12.95% (PMID 28468685) | HP:0032061 Eosinophilia (not verified) |
| Elevated anti-sparganum IgG | lab | Present in most tested patients (see §10) | — |
| Proliferating larvae in many organs (*S. proliferum*) | sign | Rare; described as "always fatal" in available reports (PMID 34059788 context) | — |

- **Age of onset:** any age, from newborn to 80; mean 29; 86.3% are under 50 (PMID 25372227).
- **Severity:** mild for subcutaneous disease; potentially severe for cerebral, ocular and proliferative disease.
- **Progression:** chronic and migratory. Lesions can persist for years.
- **Quality of life:** No EQ-5D, SF-36 or other validated QoL studies were found. Neurological deficits and epilepsy are the main drivers of disability (inferred).

(HPO IDs come from my ontology knowledge and were not retrieved in this session. Verify them before loading.)

---

## 4. Genetic / Molecular Information

**Human causal genes, pathogenic variants, modifier genes, epigenetics, chromosomal abnormalities:** not applicable. None are reported.

**Parasite genomics, the relevant substitute:**
- **First *Spirometra* genome.** Sequenced from a formalin-fixed brain biopsy in a UK patient. It is a 1.26 Gb draft assembly, "the largest reported for any flatworm". Analysis of β-tubulin genes predicted that the larvae are insensitive to albendazole. Many putative tapeworm drug targets are conserved (Bennett HM et al., *Genome Biol* 2014;15:510, PMID 25413302, DOI 10.1186/s13059-014-0510-3). The data are available in WormBase ParaSite, PRJEB1202.
- ***S. proliferum* genome.** A 653.4 Mb assembly in 7,388 scaffolds, with N50 of 1.2 Mb. About 55% of the genome is repeats. The preprint proposes that "nonordinal extracellular matrix coordination allows for asexual reproduction in the host and loss of sexual maturity in S. proliferum is related to its fatal pathogenicity" (Kikuchi T et al., *Commun Biol* 2021, PMID 34059788, PMC8166898).
- **Parasite proteins:**
  - SeCP, a 36 kDa cysteine protease specific to the plerocercoid stage, located in the tegument and parenchyma, that degrades host proteins (PMC4457932).
  - A 27 kDa cathepsin L-like protease involved in tissue penetration and immune modulation (review statement).
  - A cathepsin S-like excretory–secretory protease that cleaves IgG into Fab and Fc fragments (*Parasitology* 1994, [Cambridge](https://www.cambridge.org/core/journals/parasitology/article/cleavage-of-immunoglobulin-g-by-excretorysecretory-cathepsin-slike-protease-of-spirometra-mansoni-plerocercoid/3508C62DB94A92D880637FA29BD99FE9); PMID not retrieved).

---

## 5. Environmental Information

- **Infectious agents:** *Spirometra mansoni*, *S. asiana*, *S. erinaceieuropaei* (Europe only), *S. decipiens*/*S. mansonoides* (Americas; not specifically retrieved here), and *Sparganum proliferum*. NCBI Taxon IDs were not retrieved in this session.
- **Lifestyle factors:** eating raw frog, snake or tadpole; frog-flesh poultices; untreated water (see §2).
- **Toxins and occupational exposures:** none, apart from rural or agricultural residence.

---

## 6. Mechanism / Pathophysiology

**Causal chain**

1. A person ingests procercoid-infected copepods in untreated water, **or** eats plerocercoid-containing frog, snake or tadpole flesh, **or** applies raw frog flesh to a wound or eye. This **leads to** larvae entering the body (human epidemiology: PMIDs 25372227, 30369856, 28468685).
2. Larvae penetrate the gut wall or the skin or conjunctiva. Secreted cysteine proteases that degrade host proteins **enable** this tissue penetration (in vitro: PMC4457932; the role in vivo is inferred).
3. Larvae migrate through connective tissue. This **results in** migratory nodules, and in CNS disease in shifting brain lesions. Lesions moving on serial MRI ("tunnel sign") is human imaging evidence (PMC8134205; AJNR 2013, 34:327).
4. Branch:
   - **4a.** In subcutaneous, muscle or breast tissue, larvae **cause** a nodule or mass.
   - **4b.** In the orbit or eye, they **cause** eyelid edema and proptosis.
   - **4c.** In the brain, they **cause** tracts of granulomatous inflammation in white matter. This **leads to** seizures, headache and hemiparesis.
   - **4d.** In *S. proliferum* infection, aberrant asexual budding of the larvae (genomically linked to dysregulated ECM-related genes; inferred from PMID 34059788) **leads to** dissemination into many organs and death.
5. The host mounts an eosinophil-, neutrophil-, lymphocyte- and plasma-cell-rich inflammatory response around the worm.
   - In mice, these cells infiltrate focally by week 2 and form an encircling layer by week 4. By month 6 there is a thin fibrin capsule, with abscesses at some sites (Korean experimental study 1989, [KoreaScience](https://koreascience.kr/article/JAKO198911919410090.page)).
   - This **results in** granulomas, abscess or necrosis, and later fibrosis or calcification. In humans, degenerated lesions show white matter degeneration and cortical atrophy (AJNR series).
6. The parasite evades the immune response, which **allows** chronic persistence:
   - IgG cleavage by a cathepsin S-like protease (in vitro).
   - Suppression of TNF-α in LPS-stimulated mouse peritoneal macrophages by excretory–secretory products (in vitro).
   - Suppression of T-cell proliferation and expansion of Treg cells (murine; Immunology 2012, PMC3533701).
   - The link from these mechanisms to human chronicity is **inferred**.
7. A Th2 or mixed antibody response generates parasite-specific IgG. This is the basis of serodiagnosis (§10).

**Checklist items**
- **Suggested GO terms:**
  - GO:0006954 inflammatory response
  - GO:0002544 chronic inflammatory response
  - GO:0072676 lymphocyte migration
  - GO:0070371/GO:0002523 leukocyte migration involved in inflammatory response
  - GO:0042092 type 2 immune response
  - GO:0006508 proteolysis (parasite)
  - GO:0020012 evasion of host immune response
- **Suggested CL terms:**
  - CL:0000771 eosinophil
  - CL:0000775 neutrophil
  - CL:0000235 macrophage
  - CL:0000786 plasma cell
  - CL:0000815 regulatory T cell
  - CL:0000057 fibroblast
- **Molecular pathways, metabolic changes, epigenetics, transcriptomics, proteomics, metabolomics, single-cell, spatial, CRISPR:** no human data found. Parasite excretory–secretory proteomic work exists (Parasite 2026), but I did not retrieve its details.

---

## 7. Anatomical Structures Affected

- **Primary sites:**
  - Subcutaneous tissue (UBERON:0002072 hypodermis)
  - Skeletal muscle (UBERON:0001134)
  - Breast (UBERON:0000310)
  - Eye and orbit (UBERON:0000970, UBERON:0001697)
  - Brain, especially cerebral white matter (UBERON:0000955, UBERON:0002437)
  - Spinal cord (UBERON:0002240)
- **Secondary or rare sites:** viscera such as the peritoneum and abdominal organs (PMID 28468685). In proliferative disease, many organs can be involved.
- **Trend:** In China, CNS involvement rose from no reported cases before 1979 to 47.8% of cases after 2000 (PMID 25372227).
- **Tissues:** connective tissue and neural tissue (white matter).
- **Subcellular:** not applicable.
- **Laterality:** usually a single unilateral lesion. Lesions can cross the midline; a tunnel sign extending into the contralateral hemisphere has been reported as unusual (BMC Infect Dis 2019, DOI 10.1186/s12879-019-4396-2). In a small orbital series, the left orbit was involved in 4 of 5 patients.

---

## 8. Temporal Development

- **Onset:** any age. Usually subacute or insidious, with a migratory nodule. Fever and abdominal pain can start acutely about 3 days after eating tadpoles (PMID 28468685).
- **Course:** chronic, persisting months to years. Lesions are active and migrating, then degenerate or calcify. MRI shows active lesions (tunnel sign, multiloculated rim enhancement) that progress to degenerated lesions with white matter degeneration and atrophy (AJNR 34:327, PMC7965101).
- **Remission:** Treatment-induced remission follows surgical extraction of a live worm or praziquantel (§12). Spontaneous death of larvae is suggested by calcified or degenerated lesions.
- **Critical period:** the active migratory phase, before irreversible white matter damage. This is inferred.

---

## 9. Inheritance and Population

- **Inheritance, penetrance, founder effects, carrier frequency:** not applicable (infectious).
- **Incidence and prevalence:** There are no population-based rates. The figures available are case counts:
  - More than 1,600–2,000 cases worldwide (PMIDs 26364132, 35739914).
  - More than 1,000 cases from 27 provinces in China between 1927 and 2009 (Cui J et al., *Emerg Infect Dis* 2011;17:146–7, PMID 21192885).
  - At least 438 cases in Korea between 1924 and 2015, with incidence falling over the last 20 years (PMID 30369856).
  - In Europe, 17 autochthonous and 8 imported cases confirmed, with *Spirometra* in wildlife in 17 countries (PMID 32702118).
- **Seroprevalence:** In Jiangsu, 1.22% of 900 residents were IgG-positive (Chinese J Schistosomiasis Control 2021). In tadpole eaters in Henan, 9.47% were positive.
- **Geography:** mainly East and Southeast Asia (China, Korea, Japan, Thailand, Vietnam), plus sporadic cases in Europe and the Americas.
- **Sex ratio:**
  - China: 424 males to 465 females, no clear difference (PMID 25372227).
  - Korea: 75.9% male (PMID 30369856).
  - Breast sparganosis in Korea: all cases were female.
- **Age:** mean 29 years in China; most patients under 50.

---

## 10. Diagnostics

- **Serology (main laboratory test):**
  - ELISA for anti-sparganum IgG using excretory–secretory antigen had 100% sensitivity (20/20). Specificity was 96.72% with ES antigen versus 72.13% with crude antigen (Cui J et al., *Parasitol Res* 2011, DOI 10.1007/s00436-010-2206-2).
  - Recombinant SeCP-ELISA had 100% sensitivity and 98.22% specificity (166/169), compared with 87.57% specificity for ES-ELISA (Liu LN et al., *PLoS NTD* 2015, PMC4457932).
  - Cross-reactivity with other helminthiases (cysticercosis, echinococcosis) remains a limitation, and human validation samples are small.
- **Imaging:**
  - MRI is preferred over CT, except that CT shows punctate calcification better.
  - In a 25-patient retrospective series, the tunnel sign appeared on post-contrast MRI in 10. Bead-shaped enhancement was the most common pattern (PMC8134205).
  - Ultrasound of breast or subcutaneous lesions shows "elongated, folded, band- or tunnel-like hypoechoic tubular structures".
- **Histopathology:** Excision of the worm is definitive. The sparganum shows a solid parenchymal body without a scolex. The surrounding tissue shows eosinophil-rich granulomatous inflammation, with or without necrosis.
- **Molecular identification:** cox1 PCR and sequencing of tissue, including formalin-fixed biopsies (PMID 25413302). This is recommended for species-level identification (PMID 35739914).
- **Genetic testing of the human host, WES, WGS, CMA, newborn screening:** not applicable.
- **Differential diagnosis:**
  - Neurocysticercosis
  - Brain tumor (glioma, metastasis)
  - Tuberculoma
  - Cerebral paragonimiasis
  - Echinococcosis
  - Gnathostomiasis (also migratory)
  - Breast carcinoma or other soft-tissue tumors
  - Orbital cellulitis or pseudotumor
- **Standardized diagnostic criteria:** none.

---

## 11. Outcome / Prognosis

- **Subcutaneous and ocular disease:** usually cured by surgical extraction. No systematic outcome data were found.
- **Cerebral disease:** Survival is generally good, but residual epilepsy or deficits can follow white matter damage. Of 10 inoperable patients given high-dose praziquantel, 8 had symptom relief, 1 had symptoms eliminated and 1 was unchanged. Peripheral eosinophil counts "cannot be used as an effective prognostic indicator" (PLoS NTD 2019, PMID 30640909).
- **Proliferative sparganosis (*S. proliferum*):** reported as uniformly fatal. A fatality figure quoted in the 2022 Asia review (30% for internal proliferative cases) appeared alongside an inconsistent figure in the snippets, so I do not treat either as reliable.
- **Validated QoL or disability measures and population mortality statistics:** none available.

---

## 12. Treatment

- **Surgery (first-line where feasible):**
  - Complete removal of the live worm is curative.
  - This applies to subcutaneous, breast and ocular disease, and to accessible cerebral lesions.
  - NCIT: Surgical Procedure C15329; Excision C15232. These codes are not verified.
- **Praziquantel (NCIT C1356, not verified; CHEBI:8345, not verified):**
  - **Multicenter retrospective cohort (Hong D et al., *PLoS NTD* 2018;12:e0006918, PMC6211769; PMID not retrieved):** 96 patients with cerebral disease; 42 had surgery and 54 had praziquantel at 50 mg/kg/day for 10 days, repeated monthly. "The efficacy of praziquantel treatment was similar to that of surgical lesion removal". There were "no significant clinical complications or laboratory side effects… with the exception of a relatively benign allergic reaction". The authors describe it as "small-sample, nonrandomized retrospective".
  - **Follow-up study in 10 inoperable patients (PMID 30640909):** praziquantel 75 mg/kg/day in 3 divided doses for 10 days, repeated every 3 months. Lesions became stable chronic lesions in 8 patients and disappeared in 2.
  - **Case report:** a patient with visceral infection after eating tadpoles was cured after two courses (PMID 28468685).
- **Albendazole:** Genome analysis predicts the larvae are insensitive to it, through β-tubulin (PMID 25413302). Clinical outcomes are anecdotal.
- **Pharmacogenomics, gene or cell therapy, RNA therapies, immunotherapies:** not applicable or none.
- **Supportive care:** antiseizure medication for cerebral disease (standard practice; no specific trial data retrieved), and corticosteroids as needed (not retrieved).
- **Trials:** No NCT-registered trials were found.
- **Standard regimen:** none exists for inoperable cases.

---

## 13. Prevention

- **Primary prevention:**
  - Do not eat raw or undercooked frogs, snakes or tadpoles.
  - Boil or filter drinking water from ponds and streams.
  - Do not apply frog or snake flesh as poultices.
  - Educate the public against tadpole folk remedies (PMIDs 26364132, 28468685, 35739914).
- **Veterinary and One Health measures:**
  - Deworm cats and dogs, which shed eggs in 27.5–40.5% of animals in Guangzhou.
  - Inspect frogs sold in markets and prefer farmed frogs (PMID 27777093).
- **Vaccine:** none. Recombinant SeCP produced a Th2 response and antibody-dependent cell-mediated cytotoxicity (ADCC) killing of larvae in mice; this is experimental only (PMC4457932).
- **Secondary prevention:** serological screening of high-risk groups, such as tadpole eaters, has been used in surveys. No formal screening program exists.
- **Genetic counseling:** not applicable.

---

## 14. Other Species / Natural Disease

- **Definitive hosts (adult intestinal tapeworm):**
  - In Guangxi, prevalence was 33.3% in feral cats and 10.0% in feral dogs. The higher rate in cats is attributed to hunting amphibians and reptiles.
  - Wild boar in Japan carry *S. asiana* plerocercoids (PMID 37659580).
- **Intermediate and paratenic hosts:**
  - Copepods.
  - Frogs: 16.23% of frogs and 11.93% of tadpoles infected in Henan (PMID 28468685); 51.9% of wild frogs in Guangzhou.
  - Snakes, birds and mammals.
  - Wildlife in 17 European countries (PMID 32702118).
- **Zoonotic potential:** high. This is a classic foodborne zoonosis. There is no person-to-person transmission.
- **Breeds (VBO), orthologous genes, OMIA entries:** not applicable or none found.
- **NCBI Taxonomy IDs:** not retrieved in this session.

---

## 15. Model Organisms

- **Mouse (experimental infection, an induced model):**
  - BALB/c mice infected subcutaneously or orally with 1–3 spargana. This "murine sparganosis" serves as "a model for the study of host–parasite interaction during a chronic parasite infection" with a focus on Treg cells (Immunology 2012, PMC3533701).
  - Kunming mice orally infected with 3 larvae, tracking blood counts and IgG.
  - Mouse sera have been used to validate ELISAs. In mice, rSeCP-ELISA had 96.67% sensitivity (Zhang X et al., *Parasitol Res* 2015, DOI 10.1007/s00436-014-4270-5).
  - The model reproduces eosinophilic granulomatous inflammation and encapsulation, and chronic persistence.
  - It does not reproduce CNS migration, ocular disease, or proliferative disease in a reliable way. These limitations are inferred, as no data were retrieved.
- **Genetic models (knockout, knock-in), cell lines, organoids:** none specific to sparganosis.
- **Life-cycle maintenance:** cats or dogs as definitive hosts and frogs as intermediate hosts are used in laboratory studies (reviewed in PMID 35739914).
- **Databases:** WormBase ParaSite has the *S. erinaceieuropaei* genome (PRJEB1202) and the *S. proliferum* genome.

---

### Key PMIDs used
- 26364132: Lancet Infectious Diseases review, 2015
- 35739914: Asia review, 2022
- 25372227: mainland China 1959–2012 analysis
- 30369856: Korea, 438 cases
- 32702118: Europe
- 37659580: *S. asiana* description
- 25413302: *S. erinaceieuropaei* genome
- 34059788: *S. proliferum* genome
- 28468685: tadpoles
- 21192885: Henan
- 27777093: Guangzhou hosts
- 30640909: high-dose praziquantel follow-up

PMC-only items, PMID not retrieved: PMC6211769 (praziquantel vs surgery cohort), PMC4457932 (SeCP), PMC8134205 (MRI series), PMC3533701 (mouse Treg model).

### Sources
- [Lancet ID review, PMID 26364132](https://www.pubmed.gov/26364132/)
- [Asia review, PMC9219546](https://pmc.ncbi.nlm.nih.gov/articles/PMC9219546)
- [China 1959–2012, Cambridge](https://cambridge.org/core/journals/epidemiology-and-infection/article/retrospective-epidemiological-analysis-of-sparganosis-in-mainland-china-from-1959-to-2012/A3E57FD550CB95A1A07BED2F3D9E4547)
- [Korea, PMID 30369856](https://www.pubmed.gov/30369856/)
- [Europe, PMID 32702118](https://pubmed.ncbi.nlm.nih.gov/32702118/)
- [*S. asiana*, PMID 37659580](https://www.pubmed.gov/37659580/)
- [Parasitology review 2026](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/S0031182026101644)
- [Genome, PMID 25413302](https://pubmed.ncbi.nlm.nih.gov/25413302/)
- [*S. proliferum* genome, PMC8166898](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8166898/)
- [Tadpoles, PMC5415782](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5415782/)
- [Henan EID, PMC3204646](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3204646/)
- [Guangzhou, PMID 27777093](https://www.pubmed.gov/27777093/)
- [Praziquantel vs surgery, PMC6211769](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6211769/)
- [High-dose praziquantel follow-up, PMC6331082](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6331082/)
- [SeCP serodiagnosis, PMC4457932](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4457932/)
- [IgG cleavage, Parasitology](https://www.cambridge.org/core/journals/parasitology/article/cleavage-of-immunoglobulin-g-by-excretorysecretory-cathepsin-slike-protease-of-spirometra-mansoni-plerocercoid/3508C62DB94A92D880637FA29BD99FE9)
- [MRI series, PMC8134205](https://pmc.ncbi.nlm.nih.gov/articles/PMC8134205)
- [AJNR migration series](https://www.ajnr.org/content/ajnr/34/2/327.full.pdf)
- [Contralateral tunnel sign, BMC Infect Dis](https://link.springer.com/10.1186/s12879-019-4396-2)
- [Mouse Treg model, PMC3533701](https://pmc.ncbi.nlm.nih.gov/articles/PMC3533701)
- [Mouse histopathology 1989](https://koreascience.kr/article/JAKO198911919410090.page)
- [ICD-10 B70.1, NHS](https://classbrowser.nhs.uk/ICD-10-5TH-Edition/vol1/block-b65-b83.htm)
- [MeSH D013031](https://meshb.nlm.nih.gov/record/ui?ui=D013031)
- [DOID:10080](https://disease-ontology.org/term/DOID:10080/owl)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 27 |
| Resolved | 27 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 10 |
| Quoted claims found in source | 5 |
| Quoted claims **not** found in source | 5 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 27 |
| On topic | 12 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

3 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:37659580` *(abstract only)*: "not *S. erinaceieuropaei*, cause human sparganosis or spirometrosis in Asia"
  - closest text in source: "erinaceieuropaei, are etiological agents that cause human sparganosis and/or spirometrosis in Asia."
- `PMID:28468685` *(abstract only)*: "eating live tadpoles is a high risk behavior for sparganum infection"
  - closest text in source: "Eating live tadpoles is a high risk for sparganum infection"
- `PMID:25372227` *(abstract only)*: "subcutaneous/muscles (43·1%), followed by eyes (31·0%), CNS (17·9%)"
  - closest text in source: "The tissue/organs involved were subcutaneous/muscle (43·1%), eyes (31·0%), central nervous system (CNS) (17·9%), urogenital system (3·9%) and visceral organs (3·2%)"
- `PMID:34059788`: "nonordinal extracellular matrix coordination allows for asexual reproduction in the host and loss of sexual maturity in S. proliferum is related to its fatal pathogenicity"
  - closest text in source: "Moreover, we found that nonordinal extracellular matrix coordination allows asexual reproduction in the host, and loss of sexual maturity in S"
- `PMC:PMC8166898`: "nonordinal extracellular matrix coordination allows for asexual reproduction in the host and loss of sexual maturity in S. proliferum is related to its fatal pathogenicity"
  - closest text in source: "Moreover, we found that nonordinal extracellular matrix coordination allows asexual reproduction in the host, and loss of sexual maturity in S"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1016/S1473-3099(15)00133-4`: "more than 1600 cases of sparganosis have been documented worldwide, mostly in east and southeast Asia"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 37 |
| Resolved | 27 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 2 |
| Unverifiable | 8 |
| Terms whose name was checked | 3 |
| Terms named correctly | 2 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `GO:0020012` (GO_0020012) (1 mention) - replaced by `GO:0042783`
- `CHEBI:8345` (CHEBI_8345) (1 mention) - replaced by `CHEBI:29103`

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `UBERON:0001134` (1 mention) - the report calls it "Skeletal muscle"; UBERON calls it **skeletal muscle tissue**, and lists "skeletal muscle" among its other names

### Terms the ontology service could not be reached for

8 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0005963` (2 mentions)
- `DOID:10080` (8 mentions)
- `HP:0000520` (1 mention)
- `HP:0003474` (1 mention)
- `CL:0000235` (1 mention)
- `UBERON:0002072` (1 mention)
- `UBERON:0000970` (1 mention)
- `UBERON:0002437` (1 mention)

### Terms whose obsolescence could not be checked

6 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0001945` (1 mention)
- `HP:0002027` (1 mention)
- `GO:0002523` (1 mention)
- `GO:0042092` (1 mention)
- `CL:0000786` (1 mention)
- `UBERON:0000310` (1 mention)

27 of 37 terms resolved to a current term; the rest could not be looked up either way.