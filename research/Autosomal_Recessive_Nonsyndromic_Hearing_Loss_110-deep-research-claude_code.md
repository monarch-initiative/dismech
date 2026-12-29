---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-28T17:44:02.628924'
end_time: '2026-12-28T17:50:47.014205'
duration_seconds: 404.39
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Autosomal Recessive Nonsyndromic Hearing Loss 110
  mondo_id: MONDO:0054860
  category: Mendelian
  causal_genes: COCH
  omim_id: OMIM:618094
  synonyms: DFNB110; deafness, autosomal recessive 110; COCH-related autosomal recessive
    hearing loss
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
  num_turns: 11
  total_cost_usd: 1.025561175
  session_id: 1f4db440-ae28-4507-a24b-52e98ae0e24e
  stop_reason: end_turn
  tool_calls: 89
  retrieval_calls: 89
  assistant_text_blocks: 2
citation_count: 7
reference_validation:
  total_references: 15
  verified: 15
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 15
  on_topic: 14
  validator_version: 0.8.0
term_validation:
  total_terms: 44
  verified: 24
  not_found: 0
  obsolete: 0
  unverifiable: 18
  confabulation_rate: 0.0
  labels_checked: 22
  labels_matching: 21
  labels_variant: 1
  not_configured: 2
  not_configured_terms:
  - OMIM:618094
  - DOID:0111644
  service_unreachable: 17
  obsolescence_unchecked: 7
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Autosomal Recessive Nonsyndromic Hearing Loss 110
- **MONDO ID:** MONDO:0054860 (if available)
- **Causal gene(s):** COCH
- **OMIM:** OMIM:618094
- **Synonyms:** DFNB110; deafness, autosomal recessive 110; COCH-related autosomal recessive hearing loss
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Autosomal Recessive Nonsyndromic Hearing Loss 110** covering all of the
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

Still researching: I have the core DFNB110 papers and am now looking up PMIDs for the mouse-model studies before writing the report.

# Autosomal Recessive Nonsyndromic Hearing Loss 110 (DFNB110): Research Report

**How I scoped this:** The report covers MONDO:0054860 (hearing loss, autosomal recessive 110) / OMIM:618094. It is caused by **biallelic loss-of-function variants in *COCH*** (HGNC:2180 (COCH); cochlin; 14q12; NCBI Gene 1690). The same gene causes the much more common autosomal dominant, late-onset DFNA9 (OMIM 601369). I include DFNA9 data only for contrast or for mechanism, and say so each time.

**Sources and limits:**
- Very little has been published on DFNB110. About 7 families appear in 4 primary reports: PMID 29449721, 31126177, 32562050 and 32939038.
- I read two of them in full text (PMC5891501 and PMC7572817), a third in near-full text (PMC7868373), and only the abstract of Mehregan 2019 (PMID 31126177).
- I could not open the full OMIM entry, Orphanet, LOVD or NCBI Gene (access blocked).
- A 2022 B-ENT review is cited only through a search snippet.
- Quotes are short verbatim fragments from the abstracts or full texts I retrieved.

---

## 1. Disease Information

**Overview.** DFNB110 is a nonsyndromic sensorineural hearing loss.
- **Onset:** congenital or prelingual.
- **Laterality and shape:** bilateral, typically down-sloping (worse at high frequencies).
- **Severity:** moderate overall, ranging from mild to severe or profound.
- **Vestibular involvement:** some patients have vestibular dysfunction.
- **Cause:** homozygous or compound heterozygous *COCH* variants.

The Disease Ontology definition (shown on MGI) is: *"An autosomal recessive nonsyndromic deafness characterized by prelingual, bilateral hearing loss that has_material_basis_in homozygous or compound heterozygous mutation in the COCH gene on chromosome 14q12."* (https://www.informatics.jax.org/disease/OMIM:618094)

The first report described *"two brothers with congenital prelingual deafness and a homozygous nonsense c.292C>T(p.Arg98*) COCH variant"*. The authors called it *"the first report of autosomal recessive inheritance of cochlea-vestibular dysfunction"* for *COCH* (Janssens de Varebeke et al., Eur J Hum Genet 2018, PMID 29449721).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0054860 (hearing loss, autosomal recessive 110) | OLS4; MedGen |
| OMIM | 618094 (phenotype); gene 603196 | MedGen; UniProt O43405 |
| MedGen | UID 1648377; CUI C4748162 | https://ncbi.nlm.nih.gov/medgen/1648377 |
| Disease Ontology | DOID:0111644 | MGI |
| Orphanet | No DFNB110-specific ID found. UniProt cross-references *COCH* to ORPHA 90635, "Autosomal dominant non-syndromic genetic deafness", which is the DFNA9 grouping. The general recessive grouping probably applies, but I did not verify it. | UniProt |
| ICD-10/ICD-11, MeSH | Not retrieved. Generic sensorineural hearing loss codes would apply; no disease-specific code exists. | — |

**Gene-disease status.** In OMIM's gene–phenotype table the entry appears as "?Deafness, autosomal recessive 110". The "?" marks a provisional gene–phenotype relationship. I saw this only in a search snippet and could not confirm it on the OMIM page. Since then, four further families from three groups have been published, which strengthens the association (PMID 31126177, 32562050, 32939038).

**Synonyms:** DFNB110; deafness, autosomal recessive 110; hearing loss, autosomal recessive 110; autosomal recessive nonsyndromic deafness 110; COCH-related autosomal recessive hearing loss.

**Type of evidence:** case-level human genetic reports (individual families) plus aggregated database records (OMIM, MedGen, MONDO, DO). There is no EHR, registry or cohort data.

---

## 2. Etiology

**Cause.** The disease is purely genetic: biallelic *COCH* variants that remove cochlin function. The variants are nonsense, frameshift, splice-disrupting in-frame changes and exon-skipping changes. Booth et al. 2020 identified *"four novel pathogenic variants (two nonsense variants, one missense and one inframe deletion)"*. They showed that DFNB110 arises from loss of function, unlike the *"gain-of-function/dominant-negative mechanism"* of DFNA9 (Hum Genet 2020, PMID 32562050; PMC7572817).

**Genetic risk factors**
- The causal genotypes are listed in Section 4.
- Consanguinity or endogamy was present in most families: the Moroccan-Belgian, Pakistani, Middle Eastern, unknown-ancestry and Christian Arab (Israel) families (PMID 29449721, 32562050, 32939038).
- **Local carrier enrichment.** For c.984_985dup in a northern Israeli Christian Arab village: *"No carriers were detected among 110 hearing Christian Arab adults living outside the family's village; five carriers were detected among 100 hearing Christian Arab controls living in the same village"* (PMID 32939038).

**Environmental risk factors:** none described. No environmental cause or trigger is known.

**Protective factors:** none described, genetic or environmental.

**Gene–environment interactions:** none documented in humans.
- A possible link comes from the mouse: *Coch*⁻/⁻ mice show *"reduced survival linked to defects in local cytokine production"* during bacterial lung infection (Py et al., Immunity 2013, PMID 23684986).
- This suggests cochlin has a role in innate immunity. Whether DFNB110 patients are more prone to infections, including middle- or inner-ear infections, has not been studied. This is speculative.

---

## 3. Phenotypes

The table pools data from the ~7 reported families, about 12 or more affected individuals.

| Phenotype | HPO term | Type | Onset | Severity | Progression | Frequency | Evidence |
|---|---|---|---|---|---|---|---|
| Sensorineural hearing loss | HP:0000407 (Sensorineural hearing impairment) | Sign/symptom | Congenital/prelingual | Mild to profound, mostly moderate | Stable to slowly progressive | 100% (defining) | All reports |
| Bilateral hearing loss | HP:0008619 (Bilateral sensorineural hearing impairment) | Sign | Congenital | — | — | All described cases | PMID 29449721, 32939038 |
| Congenital / prelingual onset | HP:0008527 (Congenital sensorineural hearing impairment); HP:0000399 (Prelingual sensorineural hearing impairment) | Onset | Birth (failed newborn screening) | — | — | All | PMID 29449721, 32562050, 32939038 |
| Down-sloping audiogram (worse at high frequencies) | HP:0005101 (High-frequency hearing impairment) | Sign | Congenital | Mild–moderate at low frequencies, severe at high | — | Most cases with audiograms | PMID 32939038, 32562050 |
| Moderate hearing loss | HP:0012713 (Moderate hearing impairment) | Severity | — | PTA ~47–68 dB HL | — | Most | PMID 29449721, 32939038 |
| Severe–profound loss (some) | HP:0012714 (Severe hearing impairment) | Severity | — | — | — | Pakistani family PKMR266 ("moderate-to-profound") | PMID 32562050 |
| Progressive loss (some) | HP:0000408 (Progressive sensorineural hearing impairment) | Course | Childhood | — | Mild progression | 2 of 3 Christian Arab siblings; 1 Belgian proband (PTA 47→63 dB HL from age 1 to 4, then stable to age 9) | PMID 32939038, 29449721 |
| Absent otoacoustic emissions | HP:6000182 (Absent otoacoustic emissions) | Lab/functional | Neonatal | — | — | All who were tested | PMID 29449721, 32939038 |
| Abnormal ABR | HP:0006958 (Abnormal auditory evoked potentials) | Electrophysiology | Neonatal | ~50 dB nHL thresholds | — | All tested | PMID 29449721 |
| Vestibular dysfunction / bilateral caloric hyporeflexia | HP:0001751 (Abnormal vestibular function); HP:0001756 (Vestibular hyporeflexia) | Sign | First decade | Marked bilateral caloric hyporeflexia; abnormal head impulse test (HIT) | Possibly age-dependent | 1 of 2 Belgian brothers (the older, age 9). 0 of 3 Christian Arab siblings (ages 4–7). Not reported in Booth's probands. | PMID 29449721, 32939038 |

**Supporting quotes**
- Pakistani family: *"Hearing loss in family PKMR266 is prelingual moderate-to-profound."* Proband B (Middle Eastern): *"a 3-year-old male with congenital down-sloping mild-to-severe hearing loss"* (PMID 32562050).
- Christian Arab family: *"mild-moderate in low frequencies to severe in high frequencies"* (PMID 32939038).
- Belgian family: *"Vestibular dysfunction starting in the first decade was observed in the older patient"*. The authors also note *"An earlier onset of hearing impairment and vestibular dysfunction compared to the dominant hearing loss"* (PMID 29449721).

**Imaging.** CT and MRI were normal in the Belgian probands. There was no semicircular-canal sclerosis of the kind seen with the DFNA9 founder variant p.Pro51Ser (PMID 29449721).

**Quality of life.** No disease-specific QoL data exist. The impact follows from congenital bilateral moderate-to-severe hearing loss: risk to speech and language development, and educational and social effects. Vestibular hypofunction may add imbalance or delayed motor milestones. Not studied for DFNB110 specifically.

---

## 4. Genetic / Molecular Information

**Gene.**
- **Identifiers:** *COCH*, HGNC:2180 (COCH); OMIM 603196; NCBI Gene 1690; 14q12; aliases COCH-5B2, DFNA9, DFNA31 (OLS/HGNC).
- **Protein:** UniProt O43405 (Cochlin), 550 aa, a secreted extracellular matrix (ECM) protein. Domains: LCCL (aa 28–121), vWFA1 (165–346) and vWFA2 (367–537).
- **Processing:** N-glycosylated at Asn100 and Asn221. A 50 kDa proteolytic form exists.
- **Location and expression:** "Secreted, extracellular space, extracellular matrix"; "Expressed in inner ear structures; the cochlea and the vestibule" (UniProt O43405).
- **Interactions:** type II collagen, SLC44A2 and ANXA2 (UniProt).

**Reported DFNB110 variants** (NM_004086.2; data from PMID 32562050 Table 1, 29449721, 31126177, 32939038)

| Variant | Type | Domain/exon | Zygosity | Population | gnomAD | Functional effect | PMID |
|---|---|---|---|---|---|---|---|
| c.116T>A p.(Leu39*) | Nonsense | LCCL, exon 2 | Homozygous | Iranian | Absent | Predicted null | 31126177 |
| c.292C>T p.(Arg98*) | Nonsense | LCCL, exon 5 per Janssens (Booth's table lists exon 3) | Homozygous | Moroccan (living in Belgium), consanguineous | 0.008% | NMD: mutant allele reduced >90% at RNA level in carriers; almost no expression in probands | 29449721 |
| c.271C>G p.(Arg91Gly) | Missense | LCCL, exon 5 | Homozygous | Middle Eastern, consanguineous | Absent | Minigene showed no splicing change. Booth et al. classed it as a "variant of uncertain significance". | 32562050 |
| c.439A>T p.(Lys147*) + c.571_572delinsAG p.(Val191Arg) | Nonsense + delins | Exons 7 / 8 | Compound heterozygous (in trans) | European | Absent | The delins causes partial exon 8 skipping, giving p.Asp161Valfs*4 | 32562050 |
| c.631G>T p.(Glu211*) | Nonsense | vWFA1, exon 9 | Homozygous | Pakistani, consanguineous (PKMR266) | 0.003% | Predicted null | 32562050 |
| c.1093_1101del p.(Ser365_Asn367del) | In-frame deletion | exon 11 | Homozygous | Unknown ancestry, consanguineous | Absent | Complete exon 11 skipping (loss of an exonic splicing enhancer), giving p.Ala321Glufs*17 | 32562050 |
| c.984_985dup p.(Phe329fs*16) | Frameshift | vWFA1 region | Homozygous | Christian Arab, northern Israel | Absent; ClinVar VCV000870100 | No NMD (mutant mRNA level equal to wild type). No detectable protein in COS7 cells (no GFP signal, no western blot band). | 32939038 |

**Notes on these variants**
- **Classification.** ClinVar lists SCV000588227 for p.Arg98* and VCV000870100 for c.984_985dup. I did not retrieve the per-variant ACMG classes. Booth et al. argue that *COCH* null alleles should be treated as pathogenic for DFNB110 only, not for DFNA9 (PMID 32562050).
- **Origin:** all germline. There is no somatic relevance.
- **Functional consequence: loss of function.**
  - Danial-Farran et al.: *"Our results indicate a LOF effect of the variant and a major decrease in cochlin translation."*
  - Booth et al.: *"haploinsufficiency is not a pathogenic mechanism for COCH-related hearing loss"*, because heterozygous parents hear normally. Example: *"The unaffected mother (IV:4) is heterozygous for the p.(Glu211Ter) variant and has normal hearing at the age of 35."*
  - Janssens et al. cite a heterozygous frameshift, c.146dupT (p.Cys50Leufs*8), found in a person with normal hearing (Masuda 2015).
- **Interpretation pitfall.** Some *COCH* missense variants act dominantly (DFNA9). A heterozygous missense variant must therefore not be assumed to be a recessive carrier allele, and a heterozygous null allele must not be reported as causing DFNA9.

**Modifier genes, epigenetics, chromosomal abnormalities:** none reported. No CNVs or structural variants are reported for DFNB110.

---

## 5. Environmental Information

- No environmental, lifestyle or infectious causes are known. The disease is entirely genetic.
- General hearing-health measures apply but have not been studied in DFNB110: avoid noise exposure and ototoxic drugs.
- The mouse data on cochlin in antibacterial defence (PMID 23684986) are noted in Section 2. They are not a known human trigger.

---

## 6. Mechanism / Pathophysiology

### Causal chain
1. **Biallelic *COCH* loss-of-function variants** (nonsense, frameshift, or exon-skipping splice variants) are inherited from two heterozygous parents, often in consanguineous families (shown: PMID 29449721, 32562050, 32939038).
2. This **leads to** loss of cochlin through one of two branches:
   - **2a. mRNA degradation:** nonsense-mediated decay (NMD) of the transcript (shown for p.Arg98*, PMID 29449721).
   - **2b. No protein despite normal mRNA:** the transcript escapes NMD but little or no protein is translated or stable (shown in COS7 cells for c.984_985dup, PMID 32939038). For exon-skipping variants, a truncated frameshifted protein is *predicted* to be nonfunctional (PMID 32562050; inferred).
3. Loss of cochlin **results in** a lack of this major structural protein in the ECM of the non-sensory inner ear: the spiral ligament, spiral limbus, osseous spiral lamina and vestibular stroma.
   - Expression pattern from mouse work: *"Coch mRNA expression in nonsensory epithelial and stromal regions of the cochlea and vestibular labyrinth"* (Makishima 2005, PMID 16078052).
   - That these ECM regions become deficient in patients is *inferred*; it has not been shown in human tissue.
4. The ECM defect **is thought to lead to** impaired cochlear homeostasis or mechanics, and through that to failure of hair-cell or cochlear-amplifier function. Absent otoacoustic emissions (OAEs) in patients point to outer hair cell / cochlear amplifier dysfunction (*inferred*; no human histopathology exists).
5. This **results in** congenital bilateral sensorineural hearing loss, most severe at high frequencies.
6. **Branch:** loss of cochlin in the vestibular labyrinth **leads to** progressive vestibular hypofunction. This has been seen clinically in one child (PMID 29449721). In mice, *Coch*⁻/⁻ animals show raised vestibular evoked potential (VsEP) thresholds by 13 months, before hearing loss (PMID 21073934).

### Contrast with DFNA9 (dominant)
- In DFNA9, missense changes in the LCCL domain cause misfolding and defective multimerization.
- Changes in the vWFA domains *"typically result in secretion failure and aggregate formation"* (cited in PMID 32562050).
- This gain-of-function / dominant-negative toxicity explains why DFNA9 starts in adulthood and progresses, with vestibular involvement.
- In DFNB110, complete absence of cochlin causes earlier, congenital hearing loss in humans.

### Species discrepancy
*Coch*⁻/⁻ mice hear normally when young and develop only late high-frequency loss (21 months). Humans with biallelic null alleles have congenital loss (PMID 16078052, 21073934, 29449721). Why the two differ is unexplained.

### Checklist categories
- **Pathways and processes:** GO:0007605 (sensory perception of sound); GO:0030198 (extracellular matrix organization); GO:0005518 (collagen binding; cochlin binds type II collagen); GO:0000184 (nuclear-transcribed mRNA catabolic process, nonsense-mediated decay; applies to p.Arg98*); GO:0042742 (defense response to bacterium; cochlin's immune role in mouse); GO:0048839 (inner ear development; relevance not established).
- **Cellular component:** GO:0031012 (extracellular matrix).
- **Cell types:** CL:0002666 (type II spiral ligament fibrocyte) as a representative cochlin-producing fibrocyte; spiral ligament fibrocytes generally produce cochlin, though I did not retrieve sources assigning it to specific subtypes. CL:0000855 (sensory hair cell) as the downstream functional target (inferred). CL:0000442 (follicular dendritic cell) for the immune role in mouse.
- **Immune involvement:** in mice, cochlin is cleaved during inflammation and helps with bacterial clearance (PMID 23684986; review PMID 32635986). Not shown in DFNB110.
- **Metabolic, epigenetic, omics, single-cell and CRISPR data:** none published for DFNB110.

---

## 7. Anatomical Structures Affected

- **Organ:** UBERON:0001846 (internal ear), specifically UBERON:0001844 (cochlea) and UBERON:0001862 (vestibular labyrinth) / UBERON:0004681 (vestibular system).
- **Tissues where cochlin is located:** UBERON:0006725 (spiral ligament); UBERON:0002276 (lamina of spiral limbus); UBERON:0006724 (osseus spiral lamina); UBERON:0001849 (membranous labyrinth); UBERON:0004721 (crista ampullaris); UBERON:0001840 (semicircular canal). These are inferred from expression data (PMID 16078052); no human DFNB110 histology exists.
- **Body system:** sensory / auditory and vestibular only. The disease is nonsyndromic, with no other organ involvement.
- **Subcellular:** extracellular matrix, GO:0031012 (extracellular matrix). In COS7 cells, wild-type COCH-GFP was cytoplasmic and in the Golgi, i.e. on the secretory pathway (PMID 32939038).
- **Laterality:** bilateral and roughly symmetric. There is slight interaural asymmetry in some cases, e.g. R 51 / L 62 dB HL (PMID 32939038).
- **Imaging:** no structural inner-ear abnormality on CT or MRI (PMID 29449721).

---

## 8. Temporal Development

- **Onset:** congenital. Affected babies failed universal newborn screening (automated ABR) in the Belgian family. In the Israeli family, two children were diagnosed before age 1 and one at age 2, and the authors suggest this case *"may have been congenital but diagnosed later"* (PMID 29449721, 32939038).
- **Progression:** stable or mildly progressive in childhood. Example: PTA went from 47/50 dB HL at age 1 to about 63/67 dB HL at age 4, then stayed stable to age 9 (PMID 29449721). Two of three Israeli siblings were marked as progressive (PMID 32939038).
- **Vestibular course:** probably age-dependent. One child showed vestibular loss in the first decade; younger children had normal vestibular tests. Booth et al. say longer follow-up is needed (PMID 32562050).
- **Duration:** lifelong. There is no remission.
- **Critical period:** the first months to years of life, when speech and language develop. Early hearing intervention matters most in this window (general audiology principle; not studied for DFNB110).
- **Staging:** none defined. Long-term data on adults are not available.

---

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive, HP:0000007 (Autosomal recessive inheritance).
- **Prevalence and incidence:** unknown. The disease is ultra-rare, with about 7 families reported worldwide by 2021.
- **Penetrance:** apparently complete for biallelic null genotypes. All homozygotes reported so far are affected.
- **Heterozygous carriers:** carriers of null alleles have had normal hearing up to at least age 35 (PMID 32562050). Long-term follow-up of older carriers for late-onset loss has not been published, so this remains a counselling question. Danial-Farran et al. note *"a dramatic impact on the accuracy of genetic counseling for both heterozygote and homozygote carriers"* (PMID 32939038).
- **Expressivity:** variable. Severity ranges from mild (Booth proband C) to profound (PKMR266), and vestibular involvement varies.
- **Anticipation and germline mosaicism:** not reported and not expected.
- **Consanguinity:** present or reported in at least 5 of 7 families.
- **Founder effects:**
  - c.984_985dup is concentrated locally in a northern Israeli Christian Arab village (carrier rate 5/100 there, 0/110 outside; PMID 32939038).
  - The recurrent DFNA9 founder variant p.Pro51Ser in Belgium and the Netherlands is a *dominant* allele and should not be confused with DFNB110.
- **Geographic and ethnic spread:** Moroccan (living in Belgium), Iranian, Pakistani, Middle Eastern, European, Christian Arab (Israel), and one family of unknown ancestry.
- **Sex ratio:** too few cases to tell. Reported affected individuals are mostly male, which is probably chance.
- **Carrier frequency:** population-level data not established. Individual alleles are absent from gnomAD or at ≤0.008%.

---

## 10. Diagnostics

**Audiological work-up**
- Newborn hearing screening (OAE/ABR); OAEs are absent.
- Diagnostic ABR (~50 dB nHL thresholds in infants).
- Pure-tone audiometry (NCIT:C38036 (Audiometric Test)), which shows a bilateral down-sloping sensorineural pattern.

**Vestibular work-up**
- Caloric testing / videonystagmography (VNG), video head impulse test (vHIT), velocity-step testing and VEMPs.
- These tests are recommended because vestibular involvement develops over time (PMID 29449721).
- A Korean cohort of 627 patients with genetic hearing loss found *COCH* to be the most frequent gene among autosomal dominant patients with vestibular symptoms. That finding concerns DFNA9 (Han et al. 2024, PMID 38610765).

**Imaging:** CT or MRI of the temporal bone, mainly to exclude structural causes. Results are normal in DFNB110.

**Genetic testing**
- **Usual first step:** GJB2/GJB6 testing, then a multigene NGS hearing-loss panel (*COCH* is on standard panels) or exome sequencing (NCIT:C101295 (Whole Exome Sequencing)).
- How diagnoses were made:
  - Belgian family: GJB2-negative, then a 98-gene panel.
  - Iranian family: exome sequencing after GJB2-negative results.
  - Booth et al.: OtoSCOPE panel or exome.
- **Genome sequencing:** may detect deep-intronic or structural *COCH* variants; no DFNB110 examples reported.
- **Not indicated:** chromosomal microarray, karyotype, FISH, mtDNA testing and repeat-expansion testing (except as part of a broad differential).
- **RNA studies:** minigene assays (PMID 32562050) and RT-PCR on blood leukocytes to test for NMD (PMID 29449721, 32939038) have helped classify variants.
- **Interpretation:** a key point is to separate biallelic LOF (DFNB110) from heterozygous dominant missense variants (DFNA9).

**Biomarkers:** none. Serum cochlin fragments have been studied in mice (PMID 23684986) but have no diagnostic role.

**Differential diagnosis**
- Other DFNB forms: GJB2 (DFNB1), SLC26A4, OTOF, STRC, MYO15A, TECTA and others.
- DFNA9: adult onset with vestibular loss, from a heterozygous *COCH* missense variant.
- Syndromic hearing loss: Usher syndrome (vestibular loss plus later retinitis pigmentosa), Pendred syndrome.
- Congenital CMV infection.

**Screening**
- Universal newborn hearing screening detects affected infants.
- Cascade carrier testing is possible in at-risk families and communities (for example the village with 5% carrier frequency).

---

## 11. Outcome / Prognosis

- **Survival:** normal life expectancy is expected. The disease is nonsyndromic and has no known mortality.
- **Morbidity:** bilateral moderate-to-severe congenital hearing loss with possible progression in childhood. Vestibular hypofunction may develop.
- **Long-term outcomes in adults:** unknown. The oldest reported affected individuals are teenagers (Booth proband C, age 15).
- **Prognostic factors:** not established. In DFNA9, domain location (LCCL vs vWFA) predicts onset and vestibular involvement (French cohort, Balogoun et al. 2026, PMID 42195045), but this has not been studied for recessive cases.
- **Recovery:** none expected without intervention. Outcomes with hearing aids or cochlear implants have not been reported specifically.

---

## 12. Treatment

No disease-specific treatment exists. Management is the standard management of congenital sensorineural hearing loss.

- **Hearing aids:** NCIT:C183182 (Hearing Aid). First-line for moderate loss, fitted early after newborn diagnosis.
- **Cochlear implant:** NCIT:C157820 (Cochlear Implant). For severe-to-profound or progressive loss when hearing aids do not give enough benefit. The hair cells and auditory nerve should be intact, so good outcomes are plausible (inferred; no DFNB110 implant outcome data).
- **Rehabilitation:** early intervention services, speech and language therapy, educational support. Vestibular rehabilitation if hypofunction develops (general principles; not studied for DFNB110).
- **Pharmacotherapy and pharmacogenomics:** none.
- **Gene therapy / RNA therapy:** none in development for *COCH*. Because DFNB110 is loss of function, gene replacement is conceptually suitable. But cochlin is a secreted ECM protein made by non-sensory cells, which differs from hair-cell targets such as OTOF. No preclinical DFNB110 work was found.
- **Clinical trials:** none identified.
- **Genetic counselling:** NCIT:C15240 (Genetic Counseling).

---

## 13. Prevention

- **Primary:** none, other than reproductive options. Carrier testing, prenatal diagnosis and preimplantation genetic testing are possible once the familial variants are known.
- **Secondary:** universal newborn hearing screening, plus early genetic diagnosis to confirm etiology and guide follow-up.
- **Tertiary:**
  - Serial audiograms to detect progression.
  - Periodic vestibular testing.
  - Avoiding noise exposure and ototoxic drugs (general advice).
  - Early amplification or cochlear implants to protect language development.
- **Counselling:** 25% recurrence risk for carrier couples.
- **Community carrier screening:** could be considered where there is endogamy and founder enrichment (PMID 32939038).
- **Vaccination and public-health measures:** not applicable.

---

## 14. Other Species / Natural Disease

- **Naturally occurring disease:** no OMIA entry or naturally occurring *COCH*-related deafness in animals was found. I did not search OMIA directly.
- **Orthologues:** mouse *Coch* (NCBITaxon:10090 (Mus musculus); NCBI Gene 12810, ID taken from the URL; page not read). Cochlin has the conserved LCCL and two vWFA domains.
- **Zebrafish:** NCBITaxon:7955 (Danio rerio) orthologue not verified.
- **Zoonotic potential:** none.

---

## 15. Model Organisms

| Model | Description | Phenotype | Recapitulation | PMID |
|---|---|---|---|---|
| ***Coch*⁻/⁻ null mouse** (genomic deletion downstream of the LCCL domain; LacZ reporter) | Directly models DFNB110 loss of function | No cochlin detected. ABR normal in young adults ("indistinguishable among wild type and homozygous Coch(-/-) mice"). | Poor for onset: humans have congenital loss | 16078052 |
| ***Coch*⁻/⁻ aged** | Same line, aged | ABR raised at 21 months, only at the highest frequency; 9 of 11 had absent ABR. VsEP thresholds raised at 13 and 21 months. *"vestibular function is compromised before cochlear function"*. Heterozygotes are normal. | Captures vestibular involvement and normal carriers, but onset is late | 21073934 |
| ***Coch*^G88E knock-in** | DFNA9 model (LCCL missense) | VsEP raised from about 7–11 months; ABR raised at 21 months at all frequencies. Heterozygotes are affected. | Models DFNA9, not DFNB110. Useful as a comparator. | 18697796, 21073934 |
| ***Coch*⁻/⁻ infection model** | *P. aeruginosa* / *S. aureus* lung infection | Reduced survival; defects in cytokine production, immune-cell recruitment and bacterial clearance | Non-auditory role of cochlin | 23684986 |

**Limitations**
- Mouse null models do not reproduce congenital human hearing loss, which points to species differences in reliance on cochlin.
- MGI lists no mouse models formally annotated to DFNB110 (0 models; https://www.informatics.jax.org/disease/OMIM:618094).
- No zebrafish, iPSC or organoid model of DFNB110 is published. A 2026 preprint on patient-derived inner-ear organoids exists for hereditary inner-ear disorders, but I could not confirm that it covers *COCH*.

**Resources:** MGI, IMSR/MMRRC for *Coch* alleles (not queried).

---

## Key References

1. Janssens de Varebeke SPF, et al. Bi-allelic inactivating variants in the COCH gene cause autosomal recessive prelingual hearing impairment. *Eur J Hum Genet* 2018;26(4):587–591. PMID 29449721; PMC5891501. https://pmc.ncbi.nlm.nih.gov/articles/PMC5891501
2. Mehregan H, et al. Novel Mutations in KCNQ4, LHFPL5 and COCH Genes in Iranian Families with Hearing Impairment. *Arch Iran Med* 2019;22(4):189–197. PMID 31126177.
3. Booth KT, et al. Novel loss-of-function mutations in COCH cause autosomal recessive nonsyndromic hearing loss. *Hum Genet* 2020;139(12):1565–1574. PMID 32562050; PMC7572817. https://link.springer.com/content/pdf/10.1007/s00439-020-02197-5.pdf
4. Danial-Farran N, et al. Homozygote loss-of-function variants in the human COCH gene underlie hearing loss. *Eur J Hum Genet* 2021;29(2):338–342. PMID 32939038; PMC7868373.
5. Makishima T, et al. Targeted disruption of mouse Coch provides functional evidence that DFNA9 hearing loss is not a COCH haploinsufficiency disorder. *Hum Genet* 2005;118(1):29–34. PMID 16078052.
6. Robertson NG, et al. A targeted Coch missense mutation: a knock-in mouse model for DFNA9. *Hum Mol Genet* 2008;17(21):3426–3434. PMID 18697796.
7. Jones SM, et al. Hearing and vestibular deficits in the Coch(-/-) null mouse model. *Hear Res* 2011;272:42–48. PMID 21073934; PMC3039082.
8. Py BF, et al. Cochlin produced by follicular dendritic cells promotes antibacterial innate immunity. *Immunity* 2013;38(5):1063–1072. PMID 23684986.
9. Han JH, et al. Characterization of Vestibular Phenotypes in Patients with Genetic Hearing Loss. *J Clin Med* 2024;13(7):2001. PMID 38610765.
10. Balogoun R, et al. COCH-Related Hearing Loss in a French Cohort. *Genes (Basel)* 2026;17(5):588. PMID 42195045 (DFNA9 only; no biallelic cases).
11. Database records: MedGen 1648377 (https://ncbi.nlm.nih.gov/medgen/1648377); MGI/DO (https://www.informatics.jax.org/disease/OMIM:618094); UniProt O43405 (https://rest.uniprot.org/uniprotkb/O43405.txt); KEGG H00605 (https://www.kegg.jp/entry/H00605); B-ENT 2022 review (https://doaj.org/article/2cb1c3d5a66a48399ec0d0f621b0140d; not read, snippet only).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 15 |
| Resolved | 15 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 15 |
| On topic | 14 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 44 |
| Resolved | 24 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 18 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 22 |
| Terms named correctly | 21 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0000184` (1 mention) - the report calls it "nuclear-transcribed mRNA catabolic process, nonsense-mediated decay; applies to p.Arg98"; GO calls it **nuclear-transcribed mRNA catabolic process, nonsense-mediated decay**

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:618094` (5 mentions)
- `DOID:0111644` (1 mention), reported as "Disease Ontology"

### Terms the ontology service could not be reached for

17 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0054860` (2 mentions)
- `HP:0000399` (1 mention)
- `HP:0005101` (1 mention)
- `HP:0012713` (1 mention)
- `HP:6000182` (1 mention)
- `HP:0001756` (1 mention)
- `GO:0030198` (1 mention)
- `GO:0005518` (1 mention)
- `GO:0042742` (1 mention)
- `GO:0048839` (1 mention)
- `CL:0000442` (1 mention)
- `UBERON:0001846` (1 mention)
- `UBERON:0001844` (1 mention)
- `UBERON:0002276` (1 mention)
- `NCIT:C101295` (1 mention)
- `NCIT:C183182` (1 mention)
- `NCBITaxon:7955` (1 mention)

### Terms whose obsolescence could not be checked

7 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `GO:0000184` (1 mention)
- `GO:0031012` (2 mentions)
- `UBERON:0001862` (1 mention)
- `UBERON:0001849` (1 mention)
- `UBERON:0004721` (1 mention)
- `HP:0000007` (1 mention)
- `NCBITaxon:10090` (1 mention)

24 of 44 terms resolved to a current term; the rest could not be looked up either way.