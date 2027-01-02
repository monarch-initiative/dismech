---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2027-01-01T18:25:54.051882'
end_time: '2027-01-01T18:32:02.570653'
duration_seconds: 368.52
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Verheij Syndrome
  mondo_id: MONDO:0014263
  category: Mendelian
  causal_genes: PUF60
  omim_id: OMIM:615583
  synonyms: PUF60-related disorder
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
  web_search_requests: 11
  num_turns: 21
  total_cost_usd: 1.2119813099999999
  session_id: a73461a5-9b0d-4e08-9242-c2a1c30f9a3c
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 129
  retrieval_calls: 127
  assistant_text_blocks: 1
citation_count: 6
reference_validation:
  total_references: 11
  verified: 11
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 8
  quotes_valid: 6
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:41113311
  - PMID:28327570
  relevance_assessed: 11
  on_topic: 9
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 83
  verified: 46
  not_found: 0
  obsolete: 0
  unverifiable: 34
  confabulation_rate: 0.0
  labels_checked: 25
  labels_matching: 25
  not_configured: 3
  not_configured_terms:
  - ORPHA:508488
  - MGI:1915209
  - RGD:621674
  service_unreachable: 33
  obsolescence_unchecked: 15
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Verheij Syndrome
- **MONDO ID:** MONDO:0014263 (if available)
- **Causal gene(s):** PUF60
- **OMIM:** OMIM:615583
- **Synonyms:** PUF60-related disorder
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Verheij Syndrome** covering all of the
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

# Verheij syndrome (PUF60-related disorder; 8q24.3 microdeletion syndrome), MONDO:0014263: research report

**Scope.** This report covers the disease with MONDO ID MONDO:0014263 and OMIM 615583. Its causal gene is **PUF60** (HGNC:17042, on 8q24.3). The disease can arise in two ways:
- a heterozygous intragenic PUF60 variant (single-nucleotide change or small indel);
- a 8q24.3 microdeletion that includes PUF60.

**Access limits.** Several primary resources could not be read: GeneReviews NBK623826 showed a browser check page, OMIM returned 403, NCBI Gene showed a CAPTCHA, and I did not query gnomAD. Content from those resources appears only where a secondary source I did read quoted it. The statements that GeneReviews cites "84 individuals" and that the Nature landing page reported a cohort could not be checked.

**Evidence labels used below:**
- **[H]** human clinical
- **[Z]** zebrafish model
- **[M]** mouse model
- **[IV]** in vitro or biochemical
- **[C]** curated database

---

## 1. Disease information

**Overview.** Verheij syndrome (VRJS) is an autosomal dominant condition, usually arising de novo, that affects several body systems. UniProt Q9UHX1 summarises it as follows: "growth retardation, delayed psychomotor development, dysmorphic facial features, and skeletal (mainly vertebral) abnormalities; variable features may include coloboma, renal defects and cardiac defects" [C; https://rest.uniprot.org/uniprotkb/Q9UHX1.txt].

The disorder was first defined through 8q24.3 microdeletions. Dauber et al. 2013 narrowed the shared deleted region to "a commonly deleted 78 kb region that contains three genes: SCRIB, NRBP2, and PUF60" (PMID 24140112). Later de novo intragenic variants showed that PUF60 "is a major driver" of the phenotype (El Chehadeh et al. 2017, PMID 27804958). Low et al. 2017 stated: "Heterozygote loss-of-function variants in PUF60 cause a phenotype comprising growth/developmental delay…" (PMID 28327570).

**Identifiers**

| Resource | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0014263 (8q24.3 microdeletion syndrome); exact synonym "Verheij syndrome", related synonym "VRJS" | EBI OLS4 |
| OMIM | 615583 (phenotype); 604819 (PUF60 gene) | MedGen, UniProt, HGNC |
| Orphanet | ORPHA:508488 ("8q24.3 microdeletion syndrome"); PUF60 gene Orphanet 470934 | MedGen, GARD |
| UMLS / MedGen | C3810023 / UID 816353 | https://www.ncbi.nlm.nih.gov/medgen/C3810023 |
| SNOMED CT | 1229895008 | MedGen |
| MeSH | No specific descriptor found | MedGen page |
| ICD-10/ICD-11 | No disease-specific code found (not retrieved) | — |

**Synonyms.** Verheij syndrome; VRJS; chromosome 8q24.3 deletion syndrome; del(8)(q24.3); deletion 8q24.3; monosomy 8q24.3; PUF60-related disorder(s). Baum et al. 2024 proposed a new label for milder intragenic cases: "PUF60-related neurodevelopmental disorders with multi-system involvement" (PMID 38396730).

**Evidence base.** Knowledge comes from aggregated case reports and small case series, not from EHR-scale data. About 56 patients had been reported by 2023 (Grimes et al.; Hoogenboom et al. 2024, PMID 38273166). A 2025 report gives "about 80 patients with VRJS" (Mio et al., PMID 41113311).

## 2. Etiology

- **Causal factors [H]:**
  - Heterozygous loss-of-function of PUF60 is the main cause. Variants include frameshift, nonsense, essential splice-site and RRM-domain missense changes.
  - The second route is 8q24.3 microdeletions spanning PUF60, often also SCRIB and NRBP2 (PMID 24140112; PMID 28327570).
  - Low et al.: "Nine of the DNV were predicted to cause loss-of function suggesting haploinsufficiency as the likely mutational mechanism" (PMID 28327570).
  - Xu et al. 2018 wrote that a de novo nonsense variant "further supports haploinsufficiency as the underlying mechanism" (PMID 30352594).
- **Genetic risk factors:** Only the causal variants listed above. No GWAS susceptibility loci were found.
- **Modifiers.** Co-deletion of **SCRIB** in contiguous 8q24.3 deletions may add features. In zebrafish, scrib knockdown was associated with coloboma and renal phenotypes, though this attribution was not verified verbatim (PMID 24140112, see Section 6). No other modifier genes were identified.
- **Environmental risk factors:** None known. Environmental and lifestyle factors do not apply.
- **Protective factors:** None reported, genetic or environmental.
- **Gene–environment interactions:** None reported. CTD was not searched.

## 3. Phenotypes

The frequencies below come from several sources:
- **(a)** a literature table of 56 PUF60 patients (Hoogenboom 2024, PMID 38273166);
- **(b)** 24 reported intragenic patients (Xu 2018, PMID 30352594);
- **(c)** 12 new patients (Low 2017, PMID 28327570);
- **(d)** 6 intragenic carriers (El Chehadeh 2017, PMID 27804958);
- **(e)** 10 patients (Grimes 2023, doi:10.1002/ajmg.a.63313).

Onset is congenital or in infancy for structural anomalies and growth, and in early childhood for developmental features. Structural and developmental features are static rather than progressive.

| Phenotype (type) | HPO term | Frequency | Notes / QoL impact |
|---|---|---|---|
| Global developmental delay / ID (neurodevelopmental) | HP:0001263 (Global developmental delay); HP:0001249 (Intellectual disability) | 49/54 (90%) (a); 24/24 (b); 12/12 mild–moderate (c); ID 60% (e); 5/5 NDD (Baum) | Core feature; the main driver of lifelong dependence and need for education support |
| Short stature (growth) | HP:0004322 (Short stature) | 9/12 <5th centile, 5 with Z < −2 (c); 16/23 (b); 5/6 (d); 4/5 (Baum) | Grimes advises endocrine review; GH treatment reported in one patient (PMID 38396730) |
| Fetal growth restriction / low birth weight | HP:0001511 (Fetal growth restriction) | Birthweight Z < −2 in 3/12 (c) | Absent in a 22-week fetus (PMID 41113311) |
| Microcephaly | HP:0000252 (Microcephaly) | 5/12 true microcephaly (c); 0/5 (Baum) | — |
| Feeding difficulties | HP:0011968 (Feeding difficulties) | "Very common"; one gastrostomy (c); 3/6 (d) | Early-infancy burden |
| Congenital heart defects | HP:0001629 (Ventricular septal defect); HP:0001631 (Atrial septal defect); HP:0001680 (Coarctation of aorta); HP:0001647 (Bicuspid aortic valve) | 31/52 (60%) (a); 13/21 (b); 5/12 significant CHD (c); 5/6 (d); 40% (e) | May need surgery; one case with CoA, ASD, multiple VSDs and BAV (PMID 38273166) |
| Ocular anomalies: coloboma, optic nerve hypoplasia, microphthalmia | HP:0000589 (Coloboma); HP:0000567 (Chorioretinal coloboma); HP:0000609 (Optic nerve hypoplasia); HP:0000568 (Microphthalmia) | Ocular 29/48 (60%) (a); coloboma 8/23 (b); 2/12 (c); ONH 2/6 and microphthalmia with iridoretinal coloboma 1/6 (d); ocular 70% (e) | Visual impairment |
| Vertebral anomalies: hemivertebrae, fusion, scoliosis | HP:0000925 (Abnormality of the vertebral column); HP:0002937 (Hemivertebrae); HP:0002948 (Vertebral fusion); HP:0002650 (Scoliosis) | 30/50 (60%) (a); skeletal 15/23 (b); 7/12 (c); 3/6 (d); skeletal 80% (e) | Orthopaedic follow-up |
| Joint hypermobility / dislocation | HP:0001382 (Joint hypermobility); HP:0002827 (Hip dislocation) | 5/6 (d); ≥5/12 (c) | — |
| Hand anomalies: short 5th finger, clinodactyly | HP:0004209 (Clinodactyly of the 5th finger) | 26/49 (53%) (a) | — |
| Renal anomalies: agenesis, horseshoe kidney, hypoplasia | HP:0000104 (Renal agenesis); HP:0000085 (Horseshoe kidney); HP:0000089 (Renal hypoplasia) | 11/47 (23%) (a); 6/22 (b); 2/12 (c); 2/6 (d) | Bilateral renal hypoplasia seen prenatally (PMID 41113311) |
| Seizures | HP:0001250 (Seizure) | 2/12 (c); febrile seizures (PMID 30352594) | — |
| Facial features | HP:0000347 (Micrognathia); HP:0000343 (Long philtrum); HP:0000219 (Thin upper lip vermilion); HP:0045025 (Narrow palpebral fissure); HP:0000664 (Synophrys); HP:0000998 (Hypertrichosis); HP:0000470 (Short neck) | Long philtrum 5/12, micrognathia 4/12, thin upper lip 4/12, facial hypertrichosis 5/12, short neck 5/12 (c) | Grimes: "did not demonstrate a recognizable gestalt" |
| Cleft palate / branchial arch defects | HP:0000175 (Cleft palate); HP:0009796 (Branchial cyst) | Branchial arch defects 2/6 (d); palatal anomalies called a "key feature" in Baum 2024 | — |
| Ear / hearing | HP:0000365 (Hearing impairment); HP:0000403 (Recurrent otitis media) | Narrow external meatus 2/12, severe otitis media 2/12, hearing aids 2/12 (c) | — |
| Macrodontia | HP:0001572 (Macrodontia) | 2/12 (c) | — |
| Cryptorchidism | HP:0000028 (Cryptorchidism) | Case report (PMID 38273166) | — |
| Movement disorders; recurrent infections / atopy (proposed expansion) | — (no HPO ID looked up) | Few patients (Baum 2024, PMID 38396730) | New, unconfirmed associations |
| Pineoblastoma | — | 1 patient, causality unclear (Grimes 2023) | — |

No formal quality-of-life studies (EQ-5D, SF-36) were found.

## 4. Genetic and molecular information

**Gene.** PUF60, "poly(U) binding splicing factor 60":
- HGNC:17042; NCBI Gene 22827; OMIM 604819; Ensembl ENSG00000179950; location 8q24.3.
- Aliases: FIR, SIAHBP1, RoBPI [C; HGNC REST].
- UniProt Q9UHX1 is 559 aa long, with RRM1 (residues 129–207), RRM2 (226–304) and an atypical RRM3/UHM-like "PUMP" domain (462–549).
- There are six isoforms. The MANE Select transcript is NM_078480.3 / NP_510965.1.

**Variant spectrum [H]**

| Variant (NM_078480.x) | Type | Source |
|---|---|---|
| c.505C>T p.(His169Tyr) (rs398123001) | Missense, RRM1; disrupts isoform dosage | PMID 24140112 |
| c.24+1G>C; p.(Ile136Thrfs*31); p.(Arg448*); p.(Lys301*); p.(Val483Ala) | Splice / frameshift / nonsense / missense | PMID 27804958 |
| c.604-2A>C (intron 7 retained, in-frame +39 aa); c.475G>A p.(Asp159Asn); c.541G>A p.(Glu181Lys); c.1472G>A p.(Gly491Glu); 4 frameshifts; 5 essential splice-site variants | Mixed | PMID 28327570 |
| c.1357C>T p.(Gln453*) | Nonsense | PMID 30352594 |
| c.688del p.(Val230Trpfs*58) | Frameshift; ACMG likely pathogenic (PVS2, PM2) | PMID 38273166 |
| c.206del; c.636_640del; c.1123C>T p.(Gln375Ter); c.510+1G>T; c.1658A>G p.(Asp553Gly) | Frameshift / nonsense / splice / missense | PMID 38396730 |
| c.382_383del p.(Met128ValfsTer11) | Frameshift (prenatal case) | PMID 41113311 |

- **Classification.** ClinVar entries were not queried directly. Low 2017 submitted its variants to ClinVar (SUB2319251).
- **Population frequency.** The Low 2017 variants were absent from ExAC, EVS and dbSNP. gnomAD constraint values (pLI/LOEUF) were not retrieved.
- **Origin.** Germline, almost always de novo. Grimes 2023 reported the first variant inherited from an affected parent.
- **Functional consequence.** Mostly loss of function (haploinsufficiency). His169Tyr "perturbs the relative dosage of two PUF60 isoforms" (PMID 24140112).
- **Chromosomal abnormalities.** 8q24.3 microdeletions with a minimal 78 kb region (SCRIB, NRBP2, PUF60) (PMID 24140112). Their population frequency was not stated in the text retrieved.
- **Epigenetics.** One patient had a DNA methylation profile "resembling the Cornelia de Lange syndrome (CdLS) episignature", with a high MVP score for CdLS1–4 (PMID 38273166). This is a single observation, and no PUF60-specific episignature has been established.
- **Modifier genes.** SCRIB for deletion cases (see Section 2); nothing else.

## 5. Environmental information

No environmental, lifestyle or infectious factors are known. This is a monogenic developmental disorder.

## 6. Mechanism and pathophysiology

**Causal chain**
1. A heterozygous LoF variant in PUF60, or a deletion of 8q24.3 that includes PUF60, **leads to** about 50% PUF60 protein (haploinsufficiency) [H, inferred from variant class; PMID 28327570, 30352594]. Some missense variants, such as His169Tyr, instead **result in** an altered ratio of PUF60 isoforms [H/Z; PMID 24140112].
2. Reduced PUF60 **leads to** weaker recognition of weak 3′ splice sites. PUF60 binds the polypyrimidine tract and works with U2AF2 (U2AF65) during early spliceosome assembly. This is demonstrated in vitro (Hastings et al. 2007, PMID 17579712; structural work by Hsiao et al. 2020, PMID 33253191). That it happens in patients is *inferred*, except in patient fibroblasts, which showed aberrant splicing of PUF60 itself (PMID 28327570).
3. Faulty splicing **results in** mis-splicing of downstream PUF60 targets. Dauber et al. showed reduced "splicing efficiency of downstream PUF60 targets" (PMID 24140112). The specific target transcripts in human developmental tissues are **not identified**.
   - **Branch: transcription.** PUF60, also known as FIR, represses MYC transcription together with FUBP1 via TFIIH (UniProt). Whether this contributes to the disease is *speculative*.
4. Target mis-splicing during embryogenesis **leads to** disturbed growth and patterning in the brain, craniofacial structures, heart, eye, axial skeleton and kidney. This is *inferred* from zebrafish: puf60a morphants were 12% shorter (p<0.0001) and had microcephaly and craniofacial defects [Z; PMID 24140112].
   - **Branch: contiguous deletions.** Loss of SCRIB, which controls planar cell polarity, adds to the phenotype. Scrib morphants also showed shorter bodies (−5%) and microcephaly [Z]. Their specific attribution to coloboma and renal defects is not verified verbatim.
5. The developmental defects **result in** the clinical picture: growth restriction and short stature, global developmental delay/ID, CHD, coloboma, vertebral segmentation defects and renal anomalies.

**Checklist**
- **Pathway / GO:**
  - GO:0000398 (mRNA splicing, via spliceosome)
  - GO:0000389 (mRNA 3'-splice site recognition)
  - GO:0006376 (mRNA splice site recognition)
  - GO:0000381 (regulation of alternative mRNA splicing, via spliceosome)
  - GO:0000122 (negative regulation of transcription by RNA polymerase II)
  - GO:0006915 (apoptotic process), per UniProt function text
  - GO:0001736 (establishment of planar polarity), relevant to SCRIB in deletions
- **Protein dysfunction:** Loss of function. The RRM1 and RRM2 domains carry most of the RNA-binding affinity, and the protein forms homodimers (PMID 33253191, PDB 5KVY).
- **Metabolic, immune and tissue-damage mechanisms:** None established. Baum 2024 reported immune findings but did not study mechanism.
- **Omics:** No published patient transcriptomics, proteomics, metabolomics or single-cell studies were found. The only methylation result is the CdLS-like profile above.
- **Cell types (inferred, not demonstrated):**
  - CL:0011012 (neural crest cell)
  - CL:0011020 (neural progenitor cell)
  - CL:0000746 (cardiac muscle cell)
  - CL:0000138 (chondrocyte)
  - CL:0000057 (fibroblast), used to show aberrant splicing in patients

## 7. Anatomical structures affected

- **Organs:**
  - UBERON:0000955 (brain)
  - UBERON:0001456 (face)
  - UBERON:0000948 (heart)
  - UBERON:0000970 (eye)
  - UBERON:0000941 (cranial nerve II), for optic nerve hypoplasia
  - UBERON:0001130 (vertebral column)
  - UBERON:0002113 (kidney)
  - UBERON:0002398 (manus), for hand anomalies
- **Secondary involvement:** Ears and hearing, gastrointestinal tract (feeding problems; oesophageal atresia in a fetus, PMID 41113311), genitalia and endocrine system.
- **Subcellular:** GO:0005634 (nucleus) and GO:0005654 (nucleoplasm) (UniProt). GO:0005681 (spliceosomal complex) and GO:0071004 (U2-type prespliceosome) fit its known function but are inferred.
- **Laterality:** Variable. Reported renal agenesis is unilateral (PMID 28327570), and optic nerve hypoplasia is bilateral (PMID 27804958).

## 8. Temporal development

- **Onset:** Congenital. Anomalies can be seen prenatally: at 20–22 weeks, a right or double aortic arch, VSD, corpus callosum dysplasia and hypoplastic kidneys were detected (PMID 41113311). Growth and developmental delay appear in infancy.
- **Course:** Static and lifelong. There is no staging system or known remission.
- **Critical periods:** Embryogenesis, inferred from the developmental phenotype. Growth and puberty also matter, because Grimes recommended monitoring them given that "hormone therapy may be indicated."

## 9. Inheritance and population

- **Inheritance:** HP:0000006 (Autosomal dominant inheritance). Nearly all cases are de novo (PMID 28327570, 27804958). One inherited case has been reported (Grimes 2023).
- **Penetrance and expressivity:** Expressivity is highly variable, ranging from classic multisystem VRJS to milder neurodevelopmental forms (PMID 38396730). Penetrance for developmental delay is high: all 26 patients known to Low 2017 had DD.
- **Other genetic features:** No anticipation, founder effects or role for consanguinity. Specific reports of germline mosaicism were not found.
- **Epidemiology:** Prevalence is unknown. About 56 patients were reported by 2023 and about 80 by 2025 (PMID 41113311). Patients come from many countries, including the first Chinese Han patient (PMID 30352594). There are no data on sex ratio.

## 10. Diagnostics

- **Genetic testing:**
  - The main tests are exome or genome sequencing (NCIT:C101295 (Whole Exome Sequencing)) and chromosomal microarray to detect 8q24.3 deletions (NCIT:C18477 (Microarray Analysis)).
  - Trio exome sequencing established de novo status (PMID 30352594, 41113311).
  - PUF60 is rated Green on the Genomics England PanelApp panel "Intellectual disability – microarray and sequencing."
  - Karyotype is normal in intragenic cases. FISH, mtDNA and repeat-expansion testing are not relevant.
- **Clinical criteria:** A secondary source quoting GeneReviews says no consensus diagnostic criteria have been published.
- **Supporting tests:**
  - echocardiography, renal ultrasound and DMSA scan (split function 35/65% in one case, PMID 38273166);
  - spine radiographs;
  - ophthalmologic examination;
  - audiology;
  - brain MRI;
  - endocrine tests (GH axis).
- **Omics:** RNA analysis of patient fibroblasts confirmed mis-splicing (PMID 28327570). A DNA methylation episignature is exploratory (PMID 38273166).
- **Differential diagnosis:**
  - MONDO:0016033 (Cornelia de Lange syndrome): overlapping features and the CdLS-like episignature (PMID 38273166).
  - MONDO:0008965 (CHARGE syndrome): coloboma, heart defects, growth and developmental delay. This is a clinical inference and was not specifically sourced.
  - MONDO:0016512 (Kabuki syndrome): a clinical inference, not specifically sourced.
  - VACTERL-type vertebral, cardiac and renal association: a clinical inference, not specifically sourced.
- **Screening:** No newborn or carrier screening exists. Prenatal diagnosis is possible by exome sequencing after abnormal ultrasound findings (PMID 41113311).

## 11. Outcome and prognosis

- **Survival and life expectancy:** No data. No systematic mortality data were found.
- **Morbidity:** Lifelong developmental disability of variable severity, short stature, possible cardiac surgery, visual impairment from coloboma or optic nerve hypoplasia, and hearing loss in some patients (PMID 28327570).
- **Prognostic factors:** Milder phenotypes without coloboma or palatal anomalies occur with some intragenic variants (PMID 38396730). No robust genotype–phenotype correlation has been established.
- **Prognostic biomarkers:** None.

## 12. Treatment

There is no disease-modifying therapy, and care is supportive and multidisciplinary.

| Intervention | NCIT term | Evidence |
|---|---|---|
| Growth hormone for short stature | NCIT:C837 (Somatropin) | One patient treated from age 4 (Baum 2024, PMID 38396730); Grimes recommends endocrine evaluation |
| Surgical correction of CHD | NCIT:C157806 (Cardiac Surgery) | PMID 38273166 |
| Gastrostomy for feeding difficulties | NCIT:C52006 (Gastrostomy) | PMID 28327570 |
| Hearing aids | NCIT:C183182 (Hearing Aid) | 2/12 patients (PMID 28327570) |
| Physical / occupational / speech therapy, special education | NCIT:C15302 (Physical Therapy); NCIT:C121351 (Occupational Therapy) | Standard supportive care; not formally studied |
| Orchidopexy, orthopaedic care for spine and hips | — | Case-level (PMID 38273166) |
| Genetic counselling | NCIT:C15240 (Genetic Counseling) | — |

- **Advanced therapies:** No gene, RNA, cell or targeted therapies. No clinical trials were found.
- **Pharmacogenomics:** Not applicable.
- **Treatment outcomes:** No data on response rates.

## 13. Prevention

- **Primary prevention:** None possible for de novo events.
- **Counselling:** Recurrence risk is low for de novo cases, but affected individuals have a 50% transmission risk, since an inherited case is documented (Grimes 2023). Prenatal diagnosis and preimplantation genetic testing (PGT) are possible once the variant is known (PMID 41113311).
- **Tertiary prevention:** Surveillance of the heart, kidneys, eyes, hearing, spine, growth and puberty (Grimes 2023).
- **Not applicable:** Vaccination, environmental and public-health measures.

## 14. Other species and natural disease

- **Animal disease:** No naturally occurring animal disease was found. OMIA was not specifically searched.
- **Orthologs:** Mouse Puf60 (MGI:1915209; RGD:621674 for rat, from HGNC). Zebrafish has two paralogs, puf60a and puf60b. I did not retrieve their NCBI Gene IDs.
- **Taxa:** NCBITaxon:9606 (Homo sapiens), NCBITaxon:10090 (Mus musculus), NCBITaxon:7955 (Danio rerio).
- **Zoonotic relevance:** None.

## 15. Model organisms

- **Zebrafish [Z]** (Dauber 2013, PMID 24140112):
  - puf60a morpholino knockdown reduced body length by 12% and caused microcephaly (p<0.0001) and craniofacial defects.
  - scrib morpholino knockdown reduced body length by 5% and caused microcephaly.
  - nrbp2 knockdown had no appreciable phenotype.
  - Long-isoform His169Tyr mRNA was reported to rescue body length, unlike the short isoform. This comes from an automated summary and was not verified verbatim.
  - **Limitations:** Transient morpholino knockdown, with no published stable puf60 mutant found.
- **Mouse [M]:**
  - The IMPC knockout allele Puf60<em1(IMPC)Bay> is embryonic lethal before implantation with complete penetrance (MGI:1915209 phenotype page).
  - MGI also lists an impaired glucose tolerance annotation.
  - Conditional Puf60-flox alleles are available commercially.
  - No heterozygous mouse model of the human haploinsufficiency phenotype has been published that I could find.
- **Cellular models:** Patient fibroblasts, used for splicing analysis (PMID 28327570). No iPSC or organoid models were found.
- **Resources:** MGI, IMPC, ZFIN, Alliance of Genome Resources.

---

### Key references
- **PMID 24140112:** Dauber A et al. Am J Hum Genet 2013;93:798–811.
- **PMID 27804958:** El Chehadeh S et al. Eur J Hum Genet 2017;25:43–51.
- **PMID 28327570:** Low KJ et al. Eur J Hum Genet 2017;25:552–559.
- **PMID 30352594:** Xu Q et al. BMC Med Genomics 2018;11:92.
- **Grimes H et al.** Am J Med Genet A 2023;191:2610–2622, doi:10.1002/ajmg.a.63313. PMID 37303278 was taken from a reference list and not checked directly.
- **PMID 38273166:** Hoogenboom A et al. Eur J Hum Genet 2024;32:435–439.
- **PMID 38396730:** Baum E et al. Int J Mol Sci 2024;25:2053.
- **PMID 41113311:** Mio C et al. Clin Case Rep 2025;13:e71230.
- **PMID 17579712:** Hastings ML et al. PLoS ONE 2007;2:e538.
- **PMID 33253191:** Hsiao HT et al. PLoS ONE 2020;15:e0242725.

### Databases and web pages
- UniProt Q9UHX1: https://rest.uniprot.org/uniprotkb/Q9UHX1.txt
- MedGen C3810023: https://www.ncbi.nlm.nih.gov/medgen/C3810023
- GeneReviews NBK623826 (not readable): https://www.ncbi.nlm.nih.gov/books/NBK623826/
- PanelApp PUF60: https://panelapp.genomicsengland.co.uk/panels/285/gene/PUF60/
- MGI phenotypes: https://www.informatics.jax.org/marker/phenotypes/MGI:1915209
- PhenomeGene clinical characteristics: https://phenomegene.org/puf60/professionals/clinical-characteristics/

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 11 |
| Resolved | 11 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 6 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 11 |
| On topic | 9 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:41113311` *(abstract only)*: "about 80 patients with VRJS"
  - closest text in source: "This case illustrates how trio-based exome sequencing can uncover de novo Poly-U-binding splicing factor 60-KD (PUF60) gene variants responsible for Verheij syndrome (VRJS) in utero, even in the absence of classic features such as growth restriction"
- `PMID:28327570` *(abstract only)*: "Nine of the DNV were predicted to cause loss-of function suggesting haploinsufficiency as the likely mutational mechanism"
  - closest text in source: "Heterozygote loss-of-function variants in PUF60 cause a phenotype comprising growth/developmental delay and craniofacial, cardiac, renal, ocular and spinal anomalies, adding to disorders of human development resulting from aberrant RNA processing/spliceosomal function."

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 83 |
| Resolved | 46 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 34 |
| Not in the configured ontologies | 3 |
| Terms whose name was checked | 25 |
| Terms named correctly | 25 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0014263` - called "research report", "8q24.3 microdeletion syndrome"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:508488` (1 mention), reported as "8q24.3 microdeletion syndrome"
- `MGI:1915209` (4 mentions)
- `RGD:621674` (1 mention)

### Terms the ontology service could not be reached for

33 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0001249` (1 mention)
- `HP:0011968` (1 mention)
- `HP:0001631` (1 mention)
- `HP:0001680` (1 mention)
- `HP:0000925` (1 mention)
- `HP:0002650` (1 mention)
- `HP:0001250` (1 mention)
- `HP:0000998` (1 mention)
- `HP:0000470` (1 mention)
- `HP:0000175` (1 mention)
- `HP:0009796` (1 mention)
- `HP:0000403` (1 mention)
- `HP:0001572` (1 mention)
- `GO:0006915` (1 mention)
- `GO:0001736` (1 mention)
- `CL:0000746` (1 mention)
- `CL:0000138` (1 mention)
- `UBERON:0001130` (1 mention)
- `UBERON:0002398` (1 mention)
- `NCIT:C18477` (1 mention)
- `MONDO:0016033` (1 mention)
- `MONDO:0008965` (1 mention)
- `MONDO:0016512` (1 mention)
- `NCIT:C837` (1 mention)
- `NCIT:C157806` (1 mention)
- `NCIT:C52006` (1 mention)
- `NCIT:C183182` (1 mention)
- `NCIT:C15302` (1 mention)
- `NCIT:C121351` (1 mention)
- `NCIT:C15240` (1 mention)
- `NCBITaxon:9606` (1 mention)
- `NCBITaxon:10090` (1 mention)
- `NCBITaxon:7955` (1 mention)

### Terms whose obsolescence could not be checked

15 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `MONDO:0014263` (3 mentions)
- `HP:0000589` (1 mention)
- `HP:0002948` (1 mention)
- `HP:0002827` (1 mention)
- `HP:0000085` (1 mention)
- `HP:0000343` (1 mention)
- `HP:0000219` (1 mention)
- `HP:0045025` (1 mention)
- `GO:0006376` (1 mention)
- `CL:0000057` (1 mention)
- `UBERON:0000955` (1 mention)
- `UBERON:0000941` (1 mention)
- `UBERON:0002113` (1 mention)
- `GO:0005634` (1 mention)
- `NCIT:C101295` (1 mention)

46 of 83 terms resolved to a current term; the rest could not be looked up either way.