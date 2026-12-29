---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-28T03:24:17.375128'
end_time: '2026-12-28T03:28:29.879140'
duration_seconds: 252.5
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Childhood- or Juvenile-Onset Osteoporosis with Developmental Delay
  mondo_id: MONDO:0859253
  category: Mendelian
  causal_genes: COPB2
  omim_id: OMIM:619884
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
  web_search_requests: 4
  num_turns: 11
  total_cost_usd: 0.8005199550000001
  session_id: 1307f51e-4623-466a-bc83-dd42fd9821c7
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Bash
  tool_calls: 81
  retrieval_calls: 80
  assistant_text_blocks: 1
citation_count: 5
reference_validation:
  total_references: 9
  verified: 9
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 1
  quotes_valid: 1
  relevance_assessed: 9
  on_topic: 3
  validator_version: 0.8.0
term_validation:
  total_terms: 55
  verified: 51
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 44
  labels_matching: 43
  labels_variant: 1
  not_configured: 3
  not_configured_terms:
  - OMIM:619884
  - MEDGEN:1802083
  - UMLS:C5676992
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Childhood- or Juvenile-Onset Osteoporosis with Developmental Delay
- **MONDO ID:** MONDO:0859253 (if available)
- **Causal gene(s):** COPB2
- **OMIM:** OMIM:619884
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Childhood- or Juvenile-Onset Osteoporosis with Developmental Delay** covering all of the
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

I have enough sources and am writing the report now.

# Childhood- or Juvenile-Onset Osteoporosis with Developmental Delay (OPDD; COPB2-related): Research Report

**Scope.** This report covers the disease identified as MONDO:0859253 (osteoporosis, childhood- or juvenile-onset, with developmental delay) and OMIM:619884. Its causal gene is **COPB2** (HGNC:2232). COPB2 encodes β′-COP, a subunit of the COPI coatomer. The two related entities are handled separately throughout, because they are allelic but distinct:
- **OPDD (619884)** is caused by heterozygous loss-of-function (LoF) variants.
- **MCPH19 (MIM 617800; MONDO:0054716, "microcephaly 19, primary, autosomal recessive")** is caused by a homozygous hypomorphic missense variant.

**How the evidence was gathered.**
- The disease is very rare. Almost all primary evidence comes from one paper: Marom et al. 2021, *Am J Hum Genet* 108(9):1710–1724, PMID 34450031, PMC8456174, DOI 10.1016/j.ajhg.2021.08.002.
- I read the first part of the PMC full text verbatim. Details marked "(summary-derived)" came from an automated summary of the rest of the article. They should be checked against the paper before curation.
- OMIM, ClinVar, NCBI Gene and PanelApp pages could not be fetched (HTTP 403 or bot-check pages). Their content here comes from search-engine snippets or a MedGen mirror, and is flagged as such.

---

## 1. Disease Information

**Overview.** MedGen carries the OMIM-sourced definition: "Childhood- or juvenile-onset osteoporosis with developmental delay (OPDD) is characterized by evidence of osteopenia or osteoporosis, with recurrent fractures following minor trauma in some patients." The definition goes on to describe developmental delay and microcephaly, citing Marom et al. 2021 (MedGen C5676992, via a mirror at https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/a3492137cada35c1427e5783c176e4344e6cbb56/www.ncbi.nlm.nih.gov/medgen/C5676992/index.html).

Marom et al. call the disorder a "coatopathy," meaning a disease of a vesicle-coat protein. The paper's summary states: "We have identified loss-of-function variants in *COPB2*" in individuals with osteoporosis, fractures, and developmental delay (PMID 34450031).

**Identifiers**

| Resource | ID |
|---|---|
| MONDO | MONDO:0859253 (osteoporosis, childhood- or juvenile-onset, with developmental delay). In OLS4 it has no definition and no synonyms; its xrefs are OMIM:619884, MEDGEN:1802083 and UMLS:C5676992. |
| OMIM | 619884 (phenotype); gene entry *606990 |
| MedGen / UMLS | 1802083 / C5676992 |
| Orphanet | None found in the sources retrieved |
| ICD-10 / ICD-11 / MeSH | No disease-specific code found. The general osteoporosis or rare-skeletal-dysplasia codes would apply. |

**Synonyms.** OPDD; "OSTEOPOROSIS, CHILDHOOD- OR JUVENILE-ONSET, WITH DEVELOPMENTAL DELAY" (MedGen). The literature also uses "COPB2-related coatopathy," and Genomics England PanelApp uses "juvenile-onset osteoporosis with developmental delay" (search snippet).

**Source of the information.** Everything here comes from aggregated, disease-level resources (OMIM, MONDO, MedGen) built on case reports of individual patients. There are no EHR or registry data.

## 2. Etiology

**Causal factors.** The disease is caused by germline heterozygous LoF variants in COPB2: frameshift, splice-site and early-truncating variants, mostly de novo (PMID 34450031). The proposed mechanism is haploinsufficiency. The bioRxiv preprint was titled "COPB2 haploinsufficiency causes a coatopathy with osteoporosis and developmental delay" (https://www.biorxiv.org/content/10.1101/2020.09.14.297234v1). ClinVar, as reported in a search snippet, notes about 50% lower COPB2 expression in cells from the patient with the c.1237_1238del frameshift (https://www.ncbi.nlm.nih.gov/clinvar/RCV002246506/).

**Genetic risk factors.**
- Heterozygous LoF variants in COPB2.
- The biallelic hypomorphic missense variant p.Arg254Cys causes MCPH19 with low bone mass (see §4).
- No susceptibility loci or modifier genes are reported.

**Environmental risk factors.** None are described. General pediatric bone-health factors, such as immobility from spasticity, are plausible aggravating influences, but this is inference and has not been studied.

**Protective factors.** None are documented. Ascorbic acid partially rescued the phenotype in animal and cell models (§6, §12). This is experimental evidence, not an established protective factor.

**Gene–environment interactions.** There are no human data. The only experimental interaction is in models: ascorbic acid, a cofactor for collagen prolyl/lysyl hydroxylases, partially rescued zebrafish and mouse-fibroblast phenotypes. The authors state that "ascorbic acid treatment partially rescued the zebrafish developmental phenotype and the cellular phenotype in *Copb2*+/− mouse fibroblasts" (PMID 34450031).

## 3. Phenotypes

**Cohort.** Marom et al. reported six individuals from five families. Subjects 1–4 carry heterozygous LoF variants. Subjects 5–6 are siblings homozygous for p.Arg254Cys, the MCPH19 family originally described in PMID 29036432 (PMID 34450031). Individual-level detail is summary-derived.

Frequencies below are given as "n/4" for the heterozygous OPDD group, with the homozygous siblings noted separately.

| Phenotype | HPO term | Type | Frequency / notes |
|---|---|---|---|
| Osteoporosis / osteopenia | HP:0000939 (Osteoporosis); HP:0000938 (Osteopenia) | Clinical sign / imaging | Core feature. Lumbar Z −3.2 at age 3 (S1). Total spine Z −1.9 and femoral neck Z −2.4 (S2). Generalized osteopenia (S3). S4 had no skeletal imaging. The homozygous siblings also had osteopenia; Marom et al. state "in whom we also here identified low bone mass". |
| Recurrent fractures after minor trauma | HP:0002757 (Recurrent fractures); OLS notes this term is slated for obsoletion | Sign | 2 of 4. S1 had more than 10 long-bone fractures. S3 had recurrent distal femur fractures. |
| Slender (gracile) long bones | HP:0003100 (Slender long bone) | Imaging | Homozygous sibling (S5) |
| Developmental delay | HP:0001263 (Global developmental delay) | Neurodevelopmental | Variable, from mild learning problems to severe |
| Speech delay | HP:0000750 (Delayed speech and language development) | Neurodevelopmental | S1 |
| Mild intellectual disability | HP:0001256 (Mild intellectual disability) | Neurodevelopmental | S2 |
| ADHD | HP:0007018 (Attention deficit hyperactivity disorder) | Behavioral | S1 |
| Microcephaly | HP:0000252 (Microcephaly) | Physical | S4 (−4 SD). Severe in both homozygous siblings. |
| Spasticity | HP:0001257 (Spasticity) | Neurologic | S2 (progressive; walker or wheelchair later). Both homozygous siblings. |
| Seizures | HP:0001250 (Seizure) | Neurologic | Homozygous siblings only |
| Focal cortical dysplasia | HP:0032046 (Focal cortical dysplasia) | Imaging | S1, on MRI |
| Simplified gyri, thin corpus callosum, delayed myelination | HP:0009879 (Simplified gyral pattern); HP:0033725 (Thin corpus callosum); HP:0002188 (Delayed CNS myelination) | Imaging | Homozygous siblings |
| Joint hypermobility | HP:0001382 (Joint hypermobility) | Sign | S3 (mild) and S4 |
| Short stature | HP:0004322 (Short stature) | Growth | S3 (height Z −2.3) |
| Chronic bone pain | HP:0002653 (Bone pain) | Symptom | S1, persisting despite treatment |
| Grayish sclerae | HP:0000592 (Blue sclerae); "Gray sclerae" is an exact synonym | Sign | S3 had pale gray, not blue, sclerae. Dentition was normal. |

MedGen's HPO list adds Inability to walk, Broad-based gait, Premature birth and Intellectual disability. Only part of that list was read verbatim.

**Onset, severity and course.**
- Onset is in childhood, by definition. Low BMD was documented by age 3 in S1.
- Severity varies: some patients have fractures and some do not.
- Spasticity was progressive in one patient.

**Quality of life.** No formal QoL data exist. Reported burdens are recurrent fractures, chronic pain and mobility limitation from spasticity.

## 4. Genetic / Molecular Information

**Gene.**
- COPB2, HGNC:2232, NCBI Gene 9276, MIM 606990, Ensembl ENSG00000184432, at 3q23.
- It encodes the COPI coat complex subunit β′ (β′-COP, p102; UniProt P35606; about 906 aa).
- The protein contains WD40 β-propeller domains.
- Sources: NCBI Gene and GeneCards via search snippet, https://www.genecards.org/card/COPB2

**Variants reported** (transcript NM_004766.2; summary-derived, check against Table 1 of PMID 34450031)

| Variant | Type | Zygosity / origin | Phenotype |
|---|---|---|---|
| c.1237_1238delAA, p.Lys413Aspfs*3 | Frameshift | Heterozygous, de novo | OPDD (S1). ClinVar lists this as Pathogenic (RCV002246506; snippet only). |
| c.1906dupA, p.Thr636Aspfs*7 (Table 1 gives Asnfs*7) | Frameshift | Heterozygous, not maternal (father untested) | OPDD (S2) |
| c.1206−2A>G | Canonical splice-acceptor | Heterozygous, de novo | OPDD (S3) |
| c.247dupG, p.Val83Glyfs*14 | Frameshift | Heterozygous, de novo | OPDD with microcephaly (S4) |
| c.760C>T, p.Arg254Cys | Missense in a WD40 domain, hypomorphic | Homozygous | MCPH19 with low bone mass (S5, S6; PMID 29036432) |

**Further details.**
- **Allele frequency.** p.Arg254Cys reportedly appears 3 times in gnomAD non-Finnish Europeans, all heterozygous, at an allele frequency of about 1.06×10⁻⁵ (summary-derived). The article reportedly gives COPB2 a gnomAD pLI of 1, meaning it is LoF-intolerant (summary-derived). I did not query gnomAD directly.
- **Origin.** All reported variants are germline. COPB2 is overexpressed in many cancers (e.g., PMID 34101128 review), but that is unrelated to this disorder.
- **Functional consequence.** LoF and haploinsufficiency for the truncating alleles, supported by about 50% lower expression. p.Arg254Cys is a partial-LoF hypomorph.
- **Modifier genes, epigenetics, chromosomal abnormalities.** None are reported. S2 also carried a maternal 662 kb 12p12.1 duplication, which was judged unlikely to be causal.

## 5. Environmental Information

- No environmental, lifestyle or infectious causes are known.
- Dietary ascorbic acid in Copb2+/− mice gave only a non-significant trend toward higher BV/TV (summary-derived; PMID 34450031).

## 6. Mechanism / Pathophysiology

**Causal chain**

1. A heterozygous LoF COPB2 variant (frameshift or splice) **leads to** roughly 50% less β′-COP, i.e., haploinsufficiency. *Demonstrated in patient cells (ClinVar/PMID 34450031). A biallelic hypomorph gives a comparable or stronger partial loss.*
2. Reduced β′-COP **results in** impaired COPI coatomer function in retrograde Golgi→ER and intra-Golgi trafficking. Golgi organization becomes disordered in proportion to knockdown. *Demonstrated in siRNA-treated cells; summary-derived.*
3. Impaired COPI **leads to** selective delay in secretion of large procollagen cargo. The paper reports "delayed collagen secretion with retention of type I collagen in the ER and Golgi". Procollagen I is held at cTAGE5-positive ER exit sites, while control cargoes (GPI-GFP, CSF1-GFP) are unaffected. *Demonstrated in vitro in fibroblasts.*
4. Procollagen retention **results in** ER stress and ER dilatation. Patient fibroblasts show dilated ER with granular material, prominent rough ER and vacuoles, and Copb2+/− mouse fibroblasts show increased BiP (Hspa5). *Demonstrated (EM; immunoblot, summary-derived).*
5. → **Bone branch.** Less mature type I collagen is delivered to the osteoid by osteoblasts, which **leads to** low bone mass. Copb2+/− mice have 15–20% lower spinal BV/TV and thinner trabeculae. *The mouse phenotype is demonstrated. That it acts through osteoblast collagen secretion in vivo is inferred. Collagen post-translational modification was unchanged by mass spectrometry.* This **results in** osteoporosis and fragility fractures in patients.
6. → **Cartilage/notochord branch (zebrafish).** Loss of copb2 **leads to** type II collagen retention in notochord cells, then notochord kinking and early larval death. *Demonstrated: "copb2-null zebrafish embryos showed retention of type II collagen".*
7. → **Neurodevelopmental branch.** COPI deficiency in neural progenitors **leads to** apoptosis and fewer layer-V (CTIP2+) cortical neurons, which results in microcephaly. This is shown in Copb2 R254C/null mice (PMID 29036432). That the same mechanism explains developmental delay in heterozygous LoF patients is *inferred*; it is not shown to be collagen-dependent.
8. **Modulator.** Ascorbic acid partially reverses the cellular phenotype (Golgi distribution, BiP) and the zebrafish phenotype. Partial rescue was reported in about 29% of mutants at 100 mM and about 33% at 200 mM (summary-derived; the paper's wording on "full" vs "partial" should be checked).

**Pathway context.**
- COPI-dependent retrograde trafficking is the central pathway. No Wnt, mTOR or similar signaling defect has been shown.
- Related coatopathies: ARCN1 (δ-COP) causes a rhizomelic short-stature/microcephaly syndrome (PMIDs 39731039, 40620618). COPB1 deficiency was recently linked to osteoporosis through osteoblast ferroptosis (PMID 40206560, 2025). These support a shared COPI–bone axis but are separate genes.

**Molecular profiling.** No transcriptomic, proteomic, single-cell or CRISPR-screen data are specific to this disease.

**Suggested GO terms.**
- GO:0030126 (COPI vesicle coat)
- GO:0030137 (COPI-coated vesicle)
- GO:0006890 (retrograde vesicle-mediated transport, Golgi to endoplasmic reticulum)
- GO:0009306 (protein secretion)
- GO:0030199 (collagen fibril organization)
- GO:0001503 (ossification)

**Suggested CL terms.**
- CL:0000062 (osteoblast)
- CL:0000057 (fibroblast)
- CL:0000138 (chondrocyte)
- CL:0007005 (notochordal cell; zebrafish)
- CL:0000540 (neuron)

## 7. Anatomical Structures Affected

- **Primary.** UBERON:0001434 (skeletal system) and UBERON:0002481 (bone tissue). Sites include UBERON:0001130 (vertebral column), where lumbar BMD is low, and UBERON:0000981 (femur), the site of distal femur fractures.
- **Secondary.** UBERON:0000955 (brain): microcephaly, cortical dysplasia, thin corpus callosum and delayed myelination. Connective tissue is also involved (hypermobility, gray sclerae).
- **Model-specific.** UBERON:0002328 (notochord) in zebrafish.
- **Subcellular.** GO:0005783 (endoplasmic reticulum) and GO:0005794 (Golgi apparatus).
- **Lateralization.** The disorder is systemic and bilateral. Fracture sites are individual.

## 8. Temporal Development

- **Onset.** Onset is in childhood or juvenile years and insidious. Low BMD was documented by about age 3.
- **Course.** The disorder is chronic and lifelong. Spasticity was progressive in one patient.
- **Missing data.** There are no staging systems or natural-history data. Patients were reported only up to ages 3–12.
- **Remission.** Bisphosphonate treatment improved BMD in S1 (Z −3.2 to +0.2) and reduced fractures (summary-derived).
- **Critical periods.** Childhood bone accrual is a plausible window for intervention. This is inferred.

## 9. Inheritance and Population

- **Inheritance.** The four OPDD probands carried heterozygous variants, three of them confirmed de novo. This is consistent with **autosomal dominant** inheritance, HP:0000006 (Autosomal dominant inheritance). I could not retrieve OMIM's stated inheritance.
- **Allelic recessive form.** The allelic MCPH19 phenotype is HP:0000007 (Autosomal recessive inheritance). PanelApp reportedly lists COPB2 as both monoallelic and biallelic (search snippet, January 2023).
- **Prevalence.** Unknown. Only 4 heterozygous OPDD patients have been published, plus 2 homozygous siblings.
- **Penetrance, anticipation, mosaicism, founder effects.** No data. Expressivity is variable: one patient had fractures with mild neurodevelopmental impairment, another had microcephaly without fractures.
- **Carrier frequency.** Not applicable to de novo AD cases.
- **Demographics.** Of the 4 heterozygous patients, 3 are female and 1 male. Of the homozygous siblings, 1 is female and 1 male. No geographic pattern is known.

## 10. Diagnostics

- **Laboratory.** No specific biomarker exists. A standard pediatric bone work-up applies: calcium, phosphate, ALP, PTH and 25-OH vitamin D. This is general practice, not COPB2-specific evidence.
- **Imaging.**
  - DXA, with age- and size-adjusted Z-scores.
  - Skeletal survey for fractures and gracile bones.
  - Brain MRI for cortical dysplasia, gyral simplification, thin corpus callosum and delayed myelination.
- **Research-only tissue findings.** Fibroblast electron microscopy shows dilated ER and vacuoles, and collagen-secretion assays show delay (PMID 34450031). These are not clinical tests.
- **Genetic testing.**
  - Exome or genome sequencing, or osteoporosis/osteogenesis imperfecta (OI) panels that include COPB2, is the diagnostic route. Patients were identified by exome sequencing and GeneMatcher-type collaboration.
  - Chromosomal microarray, karyotype, FISH, mtDNA and repeat-expansion testing have no specific role. CMA may help exclude other CNVs, as with the 12p12.1 duplication in S2.
- **Differential diagnosis.**
  - Osteogenesis imperfecta (COL1A1/COL1A2 and recessive OI genes). COPB2 patients had gray rather than blue sclerae and normal dentition.
  - Idiopathic juvenile osteoporosis.
  - LRP5 and PLS3 osteoporosis. PLS3 is X-linked (cf. PMID 41018172).
  - WNT1-related OI with brain malformation.
  - Other coatopathies: SEC24D (Cole-Carpenter syndrome) and ARCN1.
  - Secondary osteoporosis from immobility in cerebral-palsy-like spasticity.
- **Screening.** None exists. Cascade testing of parents confirms de novo status.

## 11. Outcome / Prognosis

- **Survival.** No survival or mortality data. All reported patients were alive in childhood.
- **Morbidity.** Fractures, chronic bone pain and variable intellectual or motor disability. Mobility loss from spasticity occurred in a minority.
- **Prognostic factors.** Unknown. Biallelic hypomorphic disease appears more neurologically severe (non-verbal, seizures) than heterozygous LoF.

## 12. Treatment

- **Bisphosphonates** — NCIT:C443 (Biphosphonate); chemical CHEBI:77383 (1,1-bis(phosphonic acid)). Only S1 was treated. BMD normalized and fracture frequency fell, but chronic pain persisted (summary-derived; PMID 34450031). Dose and agent were not given in the material retrieved.
- **Vitamin D / calcium optimization** — NCIT:C941 (D Vitamin). Standard supportive care for pediatric bone fragility; there is no COPB2-specific evidence. See the general expert opinion on pediatric bone fragility, PMID 42340621 (2026; title retrieved only).
- **Ascorbic acid (experimental)** — CHEBI:29073 (L-ascorbic acid). Partial rescue in zebrafish and mouse fibroblasts. In mice only a non-significant BV/TV trend was seen. There are no human trials.
- **Rehabilitation** — NCIT:C15302 (Physical Therapy), with orthopedic fracture care, spasticity management and developmental or educational support. Supportive.
- **Gene, cell and RNA therapies.** None exist. No registered trials were identified (ClinicalTrials.gov was not specifically searched).
- **Pharmacogenomics.** Not applicable.

## 13. Prevention

- **Primary prevention.** Not applicable, because most cases are de novo.
- **Genetic counseling** — NCIT:C15240 (Genetic Counseling).
  - For a confirmed de novo variant, recurrence risk is low but includes germline mosaicism. That is a general principle; no COPB2-specific data exist.
  - Prenatal or preimplantation testing is possible once the variant is known.
  - For the biallelic MCPH19 form, recurrence risk is 25%.
- **Tertiary prevention.** Fracture prevention (BMD monitoring, bisphosphonates, safe mobility), plus neurodevelopmental surveillance.
- **Not applicable.** Vaccination, public-health and environmental measures.

## 14. Other Species / Natural Disease

- No naturally occurring COPB2 disease in animals was found. OMIA was not queried successfully.
- COPI coatomer is highly conserved across eukaryotes. The essential role of Copb2 in embryogenesis is shown in mouse and zebrafish (PMIDs 29036432, 34450031).
- Species: NCBITaxon:9606 (Homo sapiens), NCBITaxon:10090 (Mus musculus), NCBITaxon:7955 (Danio rerio).
- Zoonotic potential: not applicable.

## 15. Model Organisms

| Model | Allele | Phenotype | Recapitulation | Source |
|---|---|---|---|---|
| Mouse (C57BL/6J), Copb2+/− | CRISPR exon 6–7 deletion. A KOMP2/IMPC allele, Copb2em1(IMPC)Bay, was also generated. | Homozygotes die as embryos. At 8 weeks, heterozygotes have 15–20% lower spinal BV/TV in both sexes (males p=0.014, females p=0.0006) and thinner trabeculae; females also have lower trabecular number and femoral cortical thickness. Bone strength is decreased. Type I collagen PTMs are unchanged. Fibroblasts show Golgi changes and raised BiP that are rescued by ascorbate. | Good for low bone mass. The neurodevelopmental phenotype was not reported. | PMID 34450031 (abstract: "*Copb2*+/− mice exhibited low bone mass") |
| Mouse, Copb2 R254C/R254C and R254C/null | Patient-equivalent knock-in; ENU/CRISPR null alleles | R254C/R254C mice look grossly normal. R254C/null mice have low neonatal weight, more brain apoptosis, fewer CTIP2+ layer-V neurons, and die in the first week. Nulls die early in embryogenesis. | Models microcephaly (MCPH19) | PMID 29036432 |
| Zebrafish copb2 b1327 | p.Lys10Thrfs*11, null | Kinked notochord, pigmentation defect, hydrocephaly, type II collagen retention, early lethality. Partially rescued by ascorbic acid. | Models collagen trafficking. It is early-lethal, so adult bone cannot be assessed. | PMID 34450031; ZFIN ZDB-PUB-210828-48 |
| Cell models | siRNA in HeLa, BJ-5ta hTERT fibroblasts, ST2 stromal cells; patient fibroblasts | Delayed procollagen I secretion, ER/Golgi retention, dilated ER | Mechanistic | PMID 34450031 |

**Limitations.**
- The heterozygous mouse has not been characterized neurologically.
- The zebrafish null corresponds to complete loss, not human haploinsufficiency.
- There are no iPSC-derived osteoblast or organoid models.

**Resources.** IMPC/KOMP (Copb2em1(IMPC)Bay), MGI and ZFIN.

---

### Key references
- Marom R, Burrage LC, … Lee B. COPB2 loss of function causes a coatopathy with osteoporosis and developmental delay. *Am J Hum Genet* 2021;108(9):1710–1724. PMID 34450031. https://pmc.ncbi.nlm.nih.gov/articles/PMC8456174
- Preprint: https://www.biorxiv.org/content/10.1101/2020.09.14.297234v1
- DiStasio A, … Stottmann RW. Copb2 is essential for embryogenesis and hypomorphic mutations cause human microcephaly. *Hum Mol Genet* 2017;26(24):4836–4848. PMID 29036432 (correction: PMID 35950836)
- ClinVar RCV002246506 (snippet only): https://www.ncbi.nlm.nih.gov/clinvar/RCV002246506/
- MedGen C5676992 (mirror copy, not live NCBI)
- MONDO:0859253 via EBI OLS4
- Related coatopathies: COPB1 (PMID 40206560); ARCN1 (PMIDs 39731039, 40620618)

**Gaps to resolve before curation.**
- OMIM's stated inheritance and clinical synopsis (the page was blocked).
- Exact per-patient values and the zebrafish rescue percentages, which are summary-derived.
- The ClinVar and PanelApp entries, which were not retrieved directly.
- No new COPB2 OPDD patients published after 2021 were found.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 9 |
| Resolved | 9 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 9 |
| On topic | 3 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 55 |
| Resolved | 51 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 44 |
| Terms named correctly | 43 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `CL:0007005` (1 mention) - the report calls it "notochordal cell; zebrafish"; CL calls it **notochordal cell**

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:619884` (2 mentions)
- `MEDGEN:1802083` (1 mention)
- `UMLS:C5676992` (1 mention)

51 of 55 terms resolved to a current term; the rest could not be looked up either way.