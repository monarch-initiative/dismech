---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T00:34:26.955525'
end_time: '2026-12-24T00:42:20.398988'
duration_seconds: 473.44
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Buratti-Harel Syndrome
  mondo_id: MONDO:0859144
  category: Mendelian
  causal_genes: SIAH1
  omim_id: OMIM:619314
  synonyms: BURHAS; BUHAS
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
  - claude-opus-4-8
  web_search_requests: 4
  num_turns: 20
  total_cost_usd: 1.7130837699999997
  session_id: 53494337-aea7-47b0-bb47-1eb8d2f6e47f
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  - Read
  tool_calls: 64
  retrieval_calls: 60
  assistant_text_blocks: 11
citation_count: 7
reference_validation:
  total_references: 18
  verified: 15
  not_found: 3
  unverifiable: 0
  confabulation_rate: 0.167
  relevance_assessed: 15
  on_topic: 7
  off_topic: 1
  off_topic_references:
  - PMID:29081737
  unresolved_references:
  - DOI:10.1002/ajmg.a.64048
  - DOI:10.3389/fnins.2025.1677646
  - DOI:10.1155/crig/8822406
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 29
  verified: 29
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 28
  labels_matching: 28
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Buratti-Harel Syndrome
- **MONDO ID:** MONDO:0859144 (if available)
- **Causal gene(s):** SIAH1
- **OMIM:** OMIM:619314
- **Synonyms:** BURHAS; BUHAS
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Buratti-Harel Syndrome** covering all of the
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

I'll research Buratti-Harel Syndrome. Let me begin by retrieving primary sources.

Let me run several searches in parallel.

Let me fetch the primary papers. I'll get the original Buratti et al. paper (JMG), the 2025 Frontiers paper, and the Chilean case report.

The fetches are being refused by the proxy/sites. Let me check the proxy README and try direct retrieval.

Let me try the Europe PMC API via curl, which is machine-readable and usually accessible.

Let me use the web-fetch agent against Europe PMC's API, which serves machine-readable content.

Europe PMC works. Let me get the original 2021 paper and the loss-of-function expansion paper, plus full text of the open-access 2025 papers.

I have strong material. Now let me get the two remaining primary papers' abstracts (Buratti 2021 original; Douiev 2025 LoF) and gene identifiers.

I have the core clinical and molecular literature. Let me verify the ontology identifiers I plan to cite via the EBI OLS API.

Let me grab a few more anatomy/cell/chemical terms and the mouse ortholog, then I'll write the report.

I now have enough primary-source material to write the report. Here it is.

---

# Comprehensive Research Report: Buratti-Harel Syndrome (BURHAS)

**Interpretation note:** This report covers the disorder designated `MONDO:0859144 (Buratti-Harel syndrome)` / OMIM 619314, caused by de novo heterozygous variants in **SIAH1** (Siah E3 ubiquitin protein ligase 1; `hgnc:10857 (SIAH1)`). All identifiers point consistently to the same entity, and the gene is correctly SIAH1 (not the paralog SIAH2).

**Evidence base and important caveat:** This is an ultra-rare, recently described disorder. The entire literature as of this writing consists of **four primary clinical reports totaling ~14 genetically confirmed individuals**, plus supporting molecular/model-organism work on the SIAH1/Siah protein. The four clinical papers are:

- **Buratti et al. 2021** — original description, 5 individuals. *J Med Genet* 58(3):205–212; PMID 32430360; DOI 10.1136/jmedgenet-2019-106335. (Abstract retrieved via Europe PMC; full text was behind a paywall and could not be retrieved this session — details below are drawn from its abstract and from secondary citation within the other three papers.)
- **Douiev et al. 2025** — 8 additional families. *Am J Med Genet A* 197(8):e64048; PMID 40156476; DOI 10.1002/ajmg.a.64048. (Abstract only; full text not retrieved.)
- **Zheng, Zhang & Li 2025** — 1 Chinese patient + 14-case genotype–phenotype review. *Front Neurosci* 19:1677646; PMID 41574050; PMCID PMC12819744; DOI 10.3389/fnins.2025.1677646. (Full open-access text retrieved.)
- **Nakousi, Nakousi & Perez 2025** — 1 Chilean patient + literature review. *Case Rep Genet* 2025:8822406; PMID 41189745; PMCID PMC12582652; DOI 10.1155/crig/8822406. (Full open-access text retrieved.)

Because the two full-text papers I could read contain several internal arithmetic/labeling inconsistencies (noted where relevant), case counts and frequency percentages should be treated as approximate. Evidence source types are flagged throughout as **[human clinical]**, **[in vitro]**, **[computational]**, or **[model organism]**.

---

## 1. Disease Information

**Overview.** Buratti-Harel syndrome (BURHAS; also abbreviated BUHAS) is a rare autosomal dominant neurodevelopmental disorder caused by de novo heterozygous variants in *SIAH1*. The Zheng et al. 2025 paper describes it as "characterized by infantile hypotonia, global developmental delay, and variable multisystem involvement" **[human clinical; PMID 41574050]**. The original cohort shared developmental delay, infantile hypotonia, dysmorphic features, and laryngomalacia **[human clinical; PMID 32430360]**.

**Key identifiers:**
- OMIM: 619314
- MONDO: `MONDO:0859144 (Buratti-Harel syndrome)` (verified via OLS; single exact match)
- UMLS CUI: C5543351 (per MedGen record surfaced in search)
- Causal gene: `hgnc:10857 (SIAH1)`, chromosome 16q12.1
- KEGG Disease: H02715 ("Neurodevelopmental disorder with defects of ubiquitin-proteasome system" family, per KEGG entry surfaced in search)
- ICD-10/ICD-11/MeSH: **No dedicated code was retrieved.** The disorder is too new/rare to have a specific ICD or MeSH term confirmed this session; it would fall under generic neurodevelopmental-disorder codes. Not available/not confirmed.

**Synonyms:** BURHAS; BUHAS; "SIAH1-related/-associated neurodevelopmental disorder"; informally "SIAH1-associated developmental delay, hypotonia and dysmorphic features." Named for authors Buratti and Harel (senior author Tamar Harel).

**Data provenance:** Information is derived from **individual patient reports** (case reports and small multi-family case series with exome sequencing), not from large aggregated disease-level registries. No EHR-scale cohorts or population registries exist for this disorder.

---

## 2. Etiology

**Causal factor:** Monogenic. Heterozygous (monoallelic), de novo variants in *SIAH1* **[human clinical; PMID 32430360, 40156476, 41574050, 41189745]**. No environmental, infectious, or multifactorial cause is implicated; this is a Mendelian dominant disorder arising from new mutations.

**Genetic risk factors:** The causal variants themselves are the only established genetic risk factor. All reported cases are de novo (neither parent carries the variant), so there is no transmitted susceptibility locus. The gene is highly constrained in population data — Zheng et al. report, citing gnomAD, **pLI = 1**, a loss-of-function observed/expected ratio of **0.09**, and a missense Z-score of **4.84**, indicating strong intolerance to both LoF and missense variation **[computational/population; PMID 41574050]**.

**Environmental risk factors:** None identified. Advanced parental age is a general correlate of de novo mutation but was not specifically implicated; in the Zheng case the parents were 40 (mother) and 33 (father) **[human clinical; PMID 41574050]**.

**Protective factors (genetic or environmental):** None identified or studied. Not applicable at current knowledge.

**Gene–environment interactions:** None described. Not applicable.

---

## 3. Phenotypes

The pooled genotype–phenotype table (Table 2) in Zheng et al. 2025 aggregates ~14 genetically confirmed cases; **denominators vary by feature and the paper contains internal inconsistencies**, so percentages are approximate **[human clinical; PMID 41574050]**. Phenotype types are predominantly clinical signs, physical/dysmorphic manifestations, and developmental/behavioral features.

| Phenotype | Approx. frequency (pooled) | Suggested HPO term |
|---|---|---|
| Motor developmental delay | 14/14 (~100%) | `HP:0001270 (Motor delay)` |
| Speech/language delay | 13/13 (~100%) | `HP:0000750 (Delayed speech and language development)` |
| Intellectual disability (mild–moderate) | 10/10 (~100%) | `HP:0001249 (Intellectual disability)` |
| Craniofacial dysmorphism | 14/14 (~100%) | — (composite) |
| Global developmental delay | characteristic | `HP:0001263 (Global developmental delay)` |
| Infantile/neonatal hypotonia | ~10/13 (~77%) | `HP:0001319 (Neonatal hypotonia)` |
| Ear abnormality | ~11/14 (~79%) | `HP:0000369 (Low-set ears)` (representative) |
| Digestive-system abnormality | ~7/9 (~78%) | — |
| Hand/foot abnormality | ~10/13 (~77%) | `HP:0004209 (Clinodactyly of the 5th finger)` (representative) |
| Genitourinary anomaly | ~6/8 (~75%) | — |
| Endocrine abnormality | ~3/4 (~75%) | — |
| Laryngomalacia | ~9/14 (~64%) | `HP:0001601 (Laryngomalacia)` |
| Cardiovascular anomaly | ~5/11 (~45%) | — |
| Recurrent infections | ~5/11 (~45%) | `HP:0002719 (Recurrent infections)` |
| Brain imaging abnormality | ~3/9 (~33%) | — |

**Representative dysmorphic/other features** reported across the two readable case reports: ptosis `HP:0000508 (Ptosis)`, blepharophimosis, hypertelorism `HP:0000316 (Hypertelorism)`, low-set ears/microtia, broad nasal bridge, high-arched palate, adducted thumb; and in the Chilean patient hypertelorism, upslanted palpebral fissures, prognathism, 5th-finger clinodactyly, mild brachydactyly, gastroesophageal reflux `HP:0002020 (Gastroesophageal reflux)`, and attention-deficit/hyperactivity disorder `HP:0007018 (Attention deficit hyperactivity disorder)` **[human clinical; PMID 41574050, 41189745]**.

The Douiev et al. abstract adds that **hearing loss, gastrointestinal problems, endocrine abnormalities, and recurrent infections were each seen in over 50%** of their 8-family cohort, and that "motor and speech delay and intellectual disability of varying severity were seen in all individuals" **[human clinical; PMID 40156476]**.

**Characteristics:**
- **Age of onset:** Congenital/infantile. In the Zheng patient, delay was noted at 4 months; hypotonia is "infantile" by definition in these reports **[human clinical; PMID 41574050]**.
- **Severity:** Variable — intellectual disability is typically mild to moderate (`HP:0001256 (Mild intellectual disability)` applies to many cases); the Zheng infant scored in the "severe delay" range early but improved to "slight delay" with rehabilitation.
- **Progression:** Developmental delay is generally static/non-degenerative with potential gains on rehabilitation; no neurodegeneration reported. Dysmorphism is congenital and stable.
- **QoL impact:** No formal QoL instrument (EQ-5D, SF-36, PROMIS) data exist. Functional impact includes need for neurorehabilitation, curricular adaptation at school, and (in the Chilean case) dependence for personal hygiene at age 9 **[human clinical; PMID 41189745]**. Not formally quantified.

---

## 4. Genetic / Molecular Information

**Causal gene:** `hgnc:10857 (SIAH1)`, "Siah E3 ubiquitin protein ligase 1," located at chromosome **16q12.1** (verified via OLS/MedGen). Reference transcript used in reports: NM_003031.4 (Buratti, Douiev, Zheng) and NM_001006610.1 (Nakousi).

**Pathogenic variants reported to date** (compiled from the four papers; counts approximate due to source inconsistencies):

*Buratti et al. 2021 — 5 de novo missense* **[human clinical; PMID 32430360]**, as tabulated in Nakousi et al.:
- c.121T>G p.(Cys41Gly) — RING domain
- c.149C>T p.(Pro50Leu) — RING domain
- c.383G>T p.(Cys128Phe) — zinc finger motif
- c.502A>G p.(Thr168Ala) — downstream of RING
- c.520G>C p.(Gly174Arg) — downstream of RING

*Douiev et al. 2025 — 8 variants (6 predicted LoF, 2 missense)* **[human clinical; PMID 40156476]**, as tabulated in Nakousi et al.:
- c.15_16insA p.(Ala6Serfs*29) — frameshift
- c.19dup p.(Thr7Asnfs*28) — frameshift
- c.71_75del p.(Ala24Aspfs*9) — frameshift
- c.104T>A p.(Leu35Ter) — nonsense
- c.165T>A p.(Cys55Ter) — nonsense
- c.337_338del p.(Glu113Lysfs*5) — frameshift
- c.455A>G p.(His152Arg) — missense (zinc finger)
- c.529G>C p.(Asp177His) — missense (downstream)

*Zheng et al. 2025* — c.288C>G p.(Phe96Leu), de novo missense in **zinc-finger ZnF-1 domain** **[human clinical; PMID 41574050]**.

*Nakousi et al. 2025* — NM_001006610.1 c.116dup p.(Leu40Ilefs*26), heterozygous de novo frameshift in exon 2, predicted to truncate at amino acid 66 **[human clinical; PMID 41189745]**.

**Variant classification (ACMG/AMP):**
- Zheng variant classified **Likely Pathogenic** (PS2, PM2, PP2, PP3) **[human clinical; PMID 41574050]**.
- Nakousi variant was initially reported as a **VUS**; authors argue for likely pathogenic (PM1, PM2, PS2) **[human clinical; PMID 41189745]**.
- Nakousi cite **ClinVar as listing ~70 germline SIAH1 variants** (19 pathogenic, 12 likely pathogenic by their count — note the pathogenic subtotals do not sum cleanly, a flagged inconsistency), reportedly all in exon 2 **[human clinical, citing ClinVar; PMID 41189745]**.

**Variant types:** missense, frameshift, and nonsense. The spectrum has expanded from pure missense (Buratti) to include truncating/LoF alleles (Douiev).

**Allele frequency:** The reported pathogenic variants are **absent from gnomAD (v3.1.2), 1000 Genomes, ESP6500, ExAC** **[computational/population; PMID 41574050, 41189745]**.

**Somatic vs germline:** Germline (constitutional, de novo). (Note: SIAH1 also appears in cancer/somatic contexts in the broader literature, but that is unrelated to BURHAS.)

**Functional consequences:** Debated — see Mechanism (§6). Zheng et al. favor **haploinsufficiency/loss-of-function**; Nakousi et al. note LoF is the leading hypothesis but, because many pathogenic SNVs are missense, raise the possibility of a **dominant-negative** effect **[PMID 41574050, 41189745]**. In silico predictors for the Zheng missense variant: SIFT 0.00, PolyPhen-2 0.999, CADD 28.7, REVEL 0.89, AlphaMissense 0.98 **[computational; PMID 41574050]**.

**Modifier genes / epigenetics / large chromosomal abnormalities:** None described. ClinVar reportedly includes some copy-number gains/losses at the locus (per Nakousi), but these are not characterized as a distinct BURHAS mechanism. Not applicable at current knowledge.

**GO/ontology for gene function:** `GO:0061630 (ubiquitin protein ligase activity)`, `GO:0016567 (protein ubiquitination)`, `GO:0000209 (protein polyubiquitination)`, `GO:0060070 (canonical Wnt signaling pathway)`, `GO:0090263 (positive regulation of canonical Wnt signaling pathway)`.

---

## 5. Environmental Information

No environmental, lifestyle, toxic, occupational, or infectious factors are implicated in BURHAS. It is a monogenic de novo disorder. Recurrent infections occur as a *consequence* (phenotype) in some patients rather than as a cause **[human clinical; PMID 40156476, 41574050]**. **Not applicable.**

---

## 6. Mechanism / Pathophysiology

### Causal chain (initiating lesion → clinical manifestation)

1. A **de novo heterozygous variant arises in *SIAH1*** (missense in RING/zinc-finger/substrate-binding regions, or a truncating frameshift/nonsense allele) **[human clinical; PMID 32430360, 40156476, 41574050, 41189745]**.
2. This **leads to** altered or reduced function of the SIAH1 protein, a RING-type E3 ubiquitin ligase. For missense zinc-finger variants, computational modeling indicates the change **destabilizes the ZnF-1 domain** (ΔΔG = −2.09 kcal/mol for p.Phe96Leu), likely impairing zinc-ion–mediated structural integrity **[computational; PMID 41574050]**. For truncating variants, the product is predicted to lose downstream functional domains **[human clinical; PMID 40156476, 41189745]**.
3. This **results in** loss of SIAH1 E3 ligase activity. In vitro, mutant SIAH1 **lost the ability to stimulate Wnt/β-catenin signaling** in luciferase (SuperTOPFlash) reporter assays and **failed to drive Axin degradation** in HEK293 cells **[in vitro; PMID 32430360, reported in PMID 41574050]**.
4. Reduced SIAH1 activity **leads to** dysregulated proteostasis of its substrates. Normally SIAH1 promotes canonical Wnt signaling by **ubiquitinating Axin** for proteasomal degradation (`GO:0043161`) **[in vitro; Ji et al., cited PMID 28546513]**, and controls neural substrates including **Akt3** turnover **[cited PMID 31471318]** and presynaptic proteins (synaptophysin, α-synuclein, synphilin-1) **[cited PMID 23403927]**.
5. **Branch A — Wnt/β-catenin dysregulation:** Impaired Wnt signaling (`GO:0060070`) **leads to** disrupted neurodevelopmental programs (neuronal differentiation, axon outgrowth/guidance, dendrite development, synaptic plasticity) **[inferred from Wnt biology; cited PMID 23847469]**. The original authors propose "Wnt/β-catenin dysregulation may contribute to pathogenesis" **[PMID 32430360]** — this causal link is **inferred/proposed**, not demonstrated in patient neural tissue.
6. **Branch B — synaptic/neuronal proteostasis:** Loss of ubiquitin-dependent control of Akt3 and presynaptic proteins **results in** impaired neuronal development, migration, polarity, and synaptic proteostasis **[model organism/in vitro, inferred; cited PMIDs 31471318, 29081737]**.
7. These converge and **lead to** the clinical phenotype: infantile hypotonia, global developmental delay, intellectual disability, speech/motor delay, craniofacial dysmorphism, and multisystem (laryngeal, GI, ear, cardiac, endocrine) involvement **[human clinical; PMID 32430360, 40156476, 41574050, 41189745]**.

**Upstream vs downstream:** The SIAH1 variant and loss of ligase activity are upstream; Wnt/Axin and Akt3/synaptic proteostasis dysregulation are intermediate; the neurodevelopmental and dysmorphic phenotype is downstream. The dominant mechanism (haploinsufficiency vs dominant-negative) remains **unresolved** — explicitly stated as "unclear" by Nakousi et al. **[PMID 41189745]**.

**Molecular pathways:** ubiquitin-proteasome system; canonical Wnt/β-catenin pathway. **Cellular processes:** protein ubiquitination (`GO:0016567`), proteasome-mediated degradation (`GO:0043161`), neuronal development/synaptic function. **Protein dysfunction:** loss of E3 ligase activity ± zinc-finger destabilization; possible dominant-negative interference with wild-type SIAH1 dimers. **Cell types:** neurons (`CL:0000540 (neuron)`). 

**Molecular profiling (transcriptomics/proteomics/metabolomics/single-cell/spatial/CRISPR screens):** No patient-derived omics datasets exist for BURHAS. Zheng et al. list conditional knockout models and multi-omics as *future* directions **[PMID 41574050]**. **Not available.**

---

## 7. Anatomical Structures Affected

- **Primary organ/system:** Central nervous system / brain — `UBERON:0000955 (brain)`; body system: nervous system. Manifests as developmental delay, ID, hypotonia **[human clinical; all four reports]**. Brain imaging abnormalities in ~33% (e.g., frontotemporal subarachnoid-space widening in the Zheng patient) **[PMID 41574050]**.
- **Larynx:** `UBERON:0001737 (larynx)` — laryngomalacia in ~64% **[PMID 41574050]**.
- **Secondary/multisystem involvement:** gastrointestinal/digestive tract, ears (hearing/microtia), cardiovascular (e.g., persistent ductus arteriosus in the Chilean patient), genitourinary, and endocrine systems **[human clinical; PMID 40156476, 41574050, 41189745]**.
- **Musculoskeletal:** hands/feet (clinodactyly, brachydactyly, adducted thumb) **[PMID 41574050, 41189745]**.
- **Tissue/cell level:** neurons (`CL:0000540 (neuron)`) are the implicated cell type based on SIAH1's role in neuronal development; no patient histopathology of specific cell populations has been reported.
- **Subcellular level:** cytoplasm/nucleus where SIAH1 operates as a ubiquitin ligase; the variant chemically perturbs a **zinc ion** (`CHEBI:27365 (zinc ion)`)–coordinating zinc-finger domain for ZnF variants **[computational; PMID 41574050]**.
- **Lateralization:** Dysmorphic features can be asymmetric (bilateral facial asymmetry noted in the Zheng patient); systemic features are generally bilateral/midline. No consistent lateralization pattern.

---

## 8. Temporal Development

- **Onset:** Congenital/infantile. Hypotonia and dysmorphism present from birth/early infancy; developmental delay recognized in the first months to year of life **[human clinical; PMID 32430360, 41574050, 41189745]**.
- **Onset pattern:** Insidious/chronic (developmental), not acute.
- **Progression:** Static/non-progressive neurodevelopmental course — no neurodegeneration reported. Developmental gains occur with rehabilitation (e.g., the Zheng infant improved from "severe" to "slight" delay; the Chilean child achieved independent walking after 2 years with extensive neurorehabilitation) **[human clinical; PMID 41574050, 41189745]**.
- **Disease course / duration:** Chronic, lifelong.
- **Remission patterns / critical periods:** No remission; early intervention (physical/occupational/speech therapy) during infancy/early childhood appears beneficial, though this is anecdotal. No formal critical-window data. **Not formally studied.**

---

## 9. Inheritance and Population

- **Inheritance pattern:** **Autosomal dominant**, `HP:0000006 (Autosomal dominant inheritance)`; all reported cases are **de novo** (monoallelic) **[human clinical; PMID 32430360, 40156476, 41574050, 41189745]**.
- **Epidemiology — prevalence/incidence:** **Unknown / not established.** With ~14 reported individuals worldwide, this is an ultra-rare disorder; no prevalence or incidence figures were retrievable. Not available.
- **Penetrance / expressivity:** Not formally quantified; **variable expressivity** is evident across cases (ranging from mild to severe ID and differing multisystem involvement). Penetrance not discussed; de novo dominant disorders of this type are generally considered highly penetrant, but this is **not established** for BURHAS **[PMID 41189745 notes phenotypic variability as a limitation]**.
- **Genetic anticipation:** Not applicable (not a repeat-expansion disorder).
- **Germline mosaicism / founder effects / consanguinity / carrier frequency:** No germline mosaicism, founder effect, or consanguinity reported; cases are sporadic de novo. Carrier frequency not applicable (de novo dominant). Reported families were non-consanguineous **[PMID 41574050, 41189745]**.
- **Population demographics:** Cases reported from diverse backgrounds — Chinese (Zheng), Chilean/Latin American (Nakousi), and others in the original/Douiev cohorts. No ethnic predilection. **Sex ratio** in the pooled ~14 cases was approximately **7 female : 7 male** (no sex bias) **[human clinical; PMID 41574050]**. Age range of reported individuals: ~5 months to 21 years **[PMID 41574050]**.
- **Geographic distribution of variants:** All reported pathogenic variants cluster in exon 2 of *SIAH1*, encompassing the RING, zinc-finger, and adjacent regions (per Nakousi et al.); no geographic variant-specific pattern **[PMID 41189745]**.

---

## 10. Diagnostics

- **Primary diagnostic modality:** **Genetic testing**, specifically **trio whole-exome sequencing (WES)**, which identified the de novo *SIAH1* variant in all four reports **[human clinical; PMID 32430360, 41574050, 41189745]**. Trio analysis is essential to establish de novo status.
  - **WGS:** not specifically required but applicable; WES has been sufficient.
  - **Gene panels:** Zheng et al. explicitly **advocate including SIAH1 in diagnostic panels** for unexplained neurodevelopmental disorders with dysmorphism **[PMID 41574050]**.
  - **Single-gene/Sanger testing:** used to confirm variant and parental (de novo) status **[PMID 41189745]**.
  - **Karyotype/CMA:** normal karyotype (46,XX) reported in the Chilean patient, used to exclude chromosomal causes **[PMID 41189745]**.
- **Variant interpretation:** ACMG/AMP criteria applied (InterVar in Zheng); in silico tools and population-database absence support pathogenicity **[PMID 41574050]**.
- **Supportive/ancillary tests (non-diagnostic, for characterization):** brain MRI/CT, developmental assessments (Bayley-III, Alberta Infant Motor Scale in Zheng), echocardiography, thyroid studies, hearing evaluation — used to delineate multisystem involvement, not to diagnose the syndrome per se **[PMID 41574050, 41189745]**.
- **Biomarkers / omics diagnostics / liquid biopsy:** No disease-specific biochemical biomarker exists; diagnosis is molecular. Omics-based diagnostics not applicable. **Not available.**
- **Clinical criteria:** No formal consensus diagnostic criteria (no DSM/ICD-specific criteria); diagnosis rests on the combination of a characteristic phenotype (neurodevelopmental delay + infantile hypotonia + dysmorphism ± laryngomalacia) plus a pathogenic/likely-pathogenic de novo *SIAH1* variant.
- **Differential diagnosis:** Broad — other syndromic neurodevelopmental disorders with hypotonia and dysmorphism; distinguished by molecular diagnosis. Specific differentials were not enumerated in the retrieved sources.
- **Screening:** No newborn or carrier screening (de novo dominant, ultra-rare). Not applicable.

---

## 11. Outcome / Prognosis

- **Survival/mortality:** No disease-specific mortality or reduced-survival data reported; no deaths described in the small cohort. Life expectancy appears not substantially reduced based on available cases (including a 21-year-old and a 9-year-old), but formal data are absent. **Not established.**
- **Morbidity/function:** Principal burden is neurodevelopmental — intellectual disability (mild–moderate, ~100% of assessed), speech and motor delay, and need for long-term rehabilitation and educational support **[human clinical; PMID 41574050, 41189745]**. Multisystem complications (laryngomalacia, GI/reflux, hearing loss, cardiac, endocrine, recurrent infections) contribute additional morbidity **[PMID 40156476, 41574050]**.
- **Recovery potential:** Developmental progress with early intervention is documented (notable catch-up in the Zheng infant; independent walking achieved with neurorehabilitation in the Chilean child) **[PMID 41574050, 41189745]**.
- **Quality-of-life measures:** No standardized QoL instrument data. **Not available.**
- **Prognostic factors:** A proposed genotype–phenotype correlation (from Zheng et al.): **RING-domain/truncating variants** appear "enriched for severe developmental delay and reproductive anomalies," whereas **zinc-finger missense variants** show "broader phenotypic heterogeneity." This is explicitly limited by the small cohort (n=14) and should be regarded as preliminary **[human clinical; PMID 41574050]**.
- **Prognostic biomarkers:** None. Not applicable.

---

## 12. Treatment

**There is no disease-specific or disease-modifying therapy for BURHAS.** Management is **supportive and symptomatic** **[human clinical; PMID 41574050, 41189745]**.

- **Pharmacotherapy / pharmacogenomics:** No targeted drug therapy. The Chilean patient received no pharmacological treatment for her core disorder; endocrine follow-up was provided for coincident thyroid autoimmunity **[PMID 41189745]**. No pharmacogenomic considerations reported.
- **Advanced therapeutics (gene/cell/RNA/targeted/immunotherapy):** None available or in trials. Conditional knockout models and future mechanistic study are proposed but no therapeutic program exists **[PMID 41574050]**. Not applicable.
- **Surgical/interventional:** Only as dictated by specific complications (e.g., management of laryngomalacia or cardiac anomalies per standard pediatric practice); no syndrome-specific surgery described.
- **Supportive & rehabilitative (mainstay):** **Neurorehabilitation, physical therapy, occupational therapy, and speech therapy**, plus special-education/curricular adaptation `NCIT suggestion: rehabilitation therapy` (specific NCIT codes not looked up this session). Nutritional/feeding and reflux management as needed **[human clinical; PMID 41574050, 41189745]**.
- **Experimental treatments / clinical trials:** **No registered clinical trials** were identified for BURHAS. Not available.
- **Treatment outcomes / adverse events:** Not applicable (no disease-specific therapy to report response rates for).
- **Treatment strategy:** Multidisciplinary, individualized symptomatic care coordinated across neurology, developmental pediatrics, rehabilitation, ENT, cardiology, GI, endocrinology, and genetics/genetic counseling.

*(NCIT clinical-intervention term CURIEs were not individually verified this session and are therefore not asserted.)*

---

## 13. Prevention

- **Primary prevention:** Not possible — the disorder arises from de novo mutations; there are no modifiable risk factors. Not applicable.
- **Secondary prevention / early detection:** Early developmental surveillance and prompt genetic (trio WES) diagnosis in an infant with hypotonia, developmental delay, and dysmorphism enables early initiation of rehabilitation and surveillance for multisystem complications **[human clinical; PMID 41574050, 41189745]**.
- **Tertiary prevention:** Monitoring and managing complications (airway/laryngomalacia, feeding/reflux, hearing, cardiac, endocrine, recurrent infections) to limit disability **[PMID 40156476]**.
- **Genetic counseling:** Important for families. Because cases are de novo, **recurrence risk for parents is low** (though germline mosaicism cannot be formally excluded and prenatal/preimplantation options may be discussed for a known familial variant). Nakousi et al. recommend WES as a first-line test for nonspecific dysmorphism with neurodevelopmental delay and infantile hypotonia, and emphasize parental testing and variant reclassification **[human clinical; PMID 41189745]**.
- **Immunization / public-health / environmental / prophylaxis interventions:** Not applicable (non-infectious, non-environmental genetic disorder).

---

## 14. Other Species / Natural Disease

- **Taxonomy of relevance:** Human — `NCBITaxon:9606 (Homo sapiens)`. The gene family is evolutionarily conserved; SIAH proteins are homologs of the *Drosophila melanogaster* (`NCBITaxon:7227 (Drosophila melanogaster)`) **"seven in absentia" (sina)** gene **[model organism; noted in Fiucci et al., PMID 14985507]**.
- **Orthologs:** Mouse (`NCBITaxon:10090 (Mus musculus)`) has paralogs **Siah1a** and **Siah1b** (plus Siah2). (NCBI Gene IDs were not retrieved this session.)
- **Naturally occurring disease in other species:** **No naturally occurring animal disease equivalent to BURHAS was identified** (no OMIA entry retrieved). Not available.
- **Comparative biology / evolutionary conservation:** The ubiquitin-ligase function and neural roles of Siah/sina are conserved from *Drosophila* to mammals, underpinning the relevance of model systems **[model organism; PMID 29081737 — Ong & Solecki 2017, "Seven in Absentia E3 Ubiquitin Ligases: Central Regulators of Neural Cell Fate and Neuronal Polarity"]**.
- **Zoonotic potential / cross-species transmission:** Not applicable (genetic disorder).

---

## 15. Model Organisms

No model has been engineered specifically to replicate BURHAS; inferences come from pre-existing *Siah1a*/*Siah2* mouse models and invertebrate *sina* biology. Zheng et al. explicitly list **conditional knockout models** as a future direction **[PMID 41574050]**.

- **Mouse (`NCBITaxon:10090`):**
  - **Siah1a knockout** — Dickins et al. 2002, *Mol Cell Biol* 22(7):2294–2303, PMID 11884614: mutant mice are **normal weight at birth but postnatally growth-retarded**, and **males are sterile due to a block in spermatogenesis (completion of meiosis I)** **[model organism]**. Title: "The ubiquitin ligase component Siah1a is required for completion of meiosis I in male mice." (Metadata retrieved; phenotype details come from a secondary summary of the abstract and should be confirmed against the primary paper.)
  - **Siah2 mutant** — Frew et al. 2003, *Mol Cell Biol*, PMID 14645526: **fertile and largely phenotypically normal**, contrasting with Siah1a **[model organism]** (confirming functional divergence among paralogs).
- **Drosophila (`NCBITaxon:7227`):** the *sina* (seven-in-absentia) ortholog has well-characterized roles in eye/photoreceptor (R7) development; Siah proteins are its vertebrate homologs **[model organism; PMID 14985507]**.
- **Model characteristics / phenotype recapitulation:** Existing rodent models (focused on spermatogenesis, growth, and neural cell-fate/polarity) **do not recapitulate the human neurodevelopmental syndrome**; they inform gene function rather than model BURHAS directly. A faithful BURHAS model (e.g., knock-in of patient variants or neural conditional knockout) **does not yet exist**.
- **Resources (MGI, IMPC, etc.):** Not directly queried this session; Siah1a/Siah1b/Siah2 alleles exist in mouse resources but specific database records were not retrieved. Not confirmed.

---

## Summary of Evidence Gaps

- **Prevalence/incidence, penetrance, survival, QoL** — no data (ultra-rare, recently described).
- **Mechanism** — loss-of-function/haploinsufficiency is favored but **dominant-negative is not excluded**; Wnt-dysregulation causal link to phenotype is **inferred, not proven in patient neural tissue**.
- **Patient-derived omics, biomarkers, and clinical trials** — none exist.
- **Dedicated animal model of BURHAS** — none exists; current mouse/fly models inform SIAH1 function only.
- **ICD/MeSH codes and some NCIT/animal-database identifiers** — not confirmed this session.
- The two readable 2025 papers contain **internal inconsistencies** in case counts (e.g., "12" vs "13" patients), variant-type tallies, and ClinVar subtotals; figures above are reported with that caveat.

---

## Key Sources

- Buratti J, Ji L, Keren B, et al. "De novo variants in *SIAH1*, encoding an E3 ubiquitin ligase, are associated with developmental delay, hypotonia and dysmorphic features." *J Med Genet* 2021;58(3):205–212. PMID 32430360; DOI 10.1136/jmedgenet-2019-106335. [jmg.bmj.com/content/58/3/205.info](https://jmg.bmj.com/content/58/3/205.info)
- Douiev L, Alvarez PF, Frank M, et al. "Expanding the SIAH1-Associated Phenotypic Spectrum: Insights From Loss-of-Function Variants." *Am J Med Genet A* 2025;197(8):e64048. PMID 40156476; DOI 10.1002/ajmg.a.64048.
- Zheng H, Zhang L, Li F. "A novel variant in SIAH1 associated with autosomal dominant Buratti-Harel syndrome." *Front Neurosci* 2025;19:1677646. PMID 41574050; PMCID PMC12819744; DOI 10.3389/fnins.2025.1677646. [ncbi.nlm.nih.gov/pmc/articles/PMC12819744](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12819744/)
- Nakousi CN, Nakousi MC, Perez CG. "Novel SIAH1 Frameshift Variant in a Chilean Patient With Buratti–Harel Syndrome." *Case Rep Genet* 2025;2025:8822406. PMID 41189745; PMCID PMC12582652; DOI 10.1155/crig/8822406. [ncbi.nlm.nih.gov/pmc/articles/PMC12582652](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12582652/)
- Dickins RA, Frew IJ, House CM, et al. "The ubiquitin ligase component Siah1a is required for completion of meiosis I in male mice." *Mol Cell Biol* 2002;22(7):2294–2303. PMID 11884614.
- Frew IJ, et al. "Generation and analysis of Siah2 mutant mice." *Mol Cell Biol* 2003. PMID 14645526.
- Ong T, Solecki DJ. "Seven in Absentia E3 Ubiquitin Ligases: Central Regulators of Neural Cell Fate and Neuronal Polarity." *Front Cell Neurosci* 2017;11:322. PMID 29081737.
- Supporting SIAH1-function references cited within the above: Ji et al. (Wnt/Axin) PMID 28546513; Akt3 degradation PMID 31471318; presynaptic proteostasis PMID 23403927; Wnt in neurodevelopment PMID 23847469.
- MONDO/HGNC/HPO/GO/CHEBI/NCBITaxon/UBERON/CL identifiers verified via EBI OLS4 ([ebi.ac.uk/ols4](https://www.ebi.ac.uk/ols4/)); bibliographic records via Europe PMC ([ebi.ac.uk/europepmc](https://www.ebi.ac.uk/europepmc/)).
- Additional disease-registry identifiers: KEGG DISEASE H02715 ([kegg.jp/entry/H02715](https://www.kegg.jp/entry/H02715)); GeneCards SIAH1 ([genecards.org/card/SIAH1](https://www.genecards.org/card/SIAH1)).

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 18 |
| Resolved | 15 |
| Unresolved (possible confabulation) | 3 |
| Unverifiable | 0 |
| References weighed for topical relevance | 15 |
| On topic | 7 |
| Off topic | 1 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1002/ajmg.a.64048` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.3389/fnins.2025.1677646` (2 mentions) - Identifier did not resolve to a record
- `DOI:10.1155/crig/8822406` (2 mentions) - Identifier did not resolve to a record

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:29081737` (2 mentions) - Seven in Absentia E3 Ubiquitin Ligases: Central Regulators of Neural Cell Fate and Neuronal Polarity.
  - shared terms: cell, ligase

Weighed against this report's own most characteristic terms: `clinical`, `human`, `zheng`, `variant`, `patient`, `siah1`, `novo`, `developmental`, `disorder`, `burhas`, `delay`, `chilean`, `gene`, `hypotonia`, `phenotype`, `cell`, `genetic`, `ligase`, `neurodevelopmental`, `model`.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 29 |
| Resolved | 29 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Terms whose name was checked | 28 |
| Terms named correctly | 28 |
| Terms named as a **different** term | 0 |

Every term resolved, and every label the report gave matched.