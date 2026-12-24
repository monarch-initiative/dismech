---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-23T22:30:00.633475'
end_time: '2026-12-23T22:37:20.898973'
duration_seconds: 440.27
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Tolchin-Le Caignec Syndrome
  mondo_id: MONDO:0033544
  category: Mendelian
  causal_genes: SOX6
  omim_id: OMIM:618971
  synonyms: intellectual developmental disorder with behavioral abnormalities and
    variable bone defects; intellectual developmental disorder with behavioural abnormalities
    and variable bone defects; TOLCAS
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
  web_search_requests: 7
  num_turns: 22
  total_cost_usd: 1.6253160000000002
  session_id: 4c45e19d-b388-4893-9bb1-444e34a643a9
  stop_reason: end_turn
  permission_denials: 1
  denied_tools:
  - Read
  tool_calls: 76
  retrieval_calls: 75
  assistant_text_blocks: 9
citation_count: 13
reference_validation:
  total_references: 9
  verified: 8
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.111
  quotes_checked: 1
  quotes_valid: 1
  relevance_assessed: 8
  on_topic: 5
  unresolved_references:
  - PMC:PMC4787819
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 41
  verified: 38
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 28
  labels_matching: 27
  labels_variant: 1
  not_configured: 2
  not_configured_terms:
  - ORPHA:528084
  - DOID:9005634
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Tolchin-Le Caignec Syndrome
- **MONDO ID:** MONDO:0033544 (if available)
- **Causal gene(s):** SOX6
- **OMIM:** OMIM:618971
- **Synonyms:** intellectual developmental disorder with behavioral abnormalities and variable bone defects; intellectual developmental disorder with behavioural abnormalities and variable bone defects; TOLCAS
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Tolchin-Le Caignec Syndrome** covering all of the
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

I'll research Tolchin-Le Caignec Syndrome systematically. Let me start by retrieving sources from key databases.

Let me retrieve the primary paper and key database entries, and search additional topics in parallel.

PMC and OMIM are blocked. Let me check the proxy README and try alternate full-text sources.

Let me try alternate accessible full-text sources (Europe PMC, repositories) and key database pages.

Europe PMC XML worked well. Let me retry the Tolchin paper there (500 may be transient), get gene constraint data, and retrieve the earlier case reports.

I have strong secondary coverage but want the primary Tolchin paper's abstract and detail. Let me try the Europe PMC search API and other routes.

The PMID 32442411 was wrong (it's a different paper). Let me get the correct PMID and abstract via the PMCID, which I know is PMC7273536.

I now have the correct PMID (32442410) and strong content. To properly populate the ontology annotations, let me retrieve the actual CURIEs from the EBI OLS API (same host that worked).

I have enough verified material to write the report. Compiling now.

---

# Research Report: Tolchin-Le Caignec Syndrome (TOLCAS)

**Causal gene: `HGNC:16421` (SOX6)** · **MONDO:0033544** · **OMIM #618971** · **ORPHA:528084**

> **Scope and interpretation note.** This report concerns the SOX6-related neurodevelopmental disorder (Tolchin-Le Caignec syndrome, TOLCAS), caused by heterozygous loss-of-function alterations of the **SOX6** gene (`HGNC:16421`, SRY-box transcription factor 6) at chromosome 11p15.2. It is an ultra-rare "SOXopathy" first delineated as a defined syndrome by Tolchin, Le Caignec et al. in 2020 (PMID 32442410). Because the disorder is ultra-rare (<25 published cases as of 2022), the evidence base is almost entirely a small number of human case series/reports plus supporting developmental-biology work on SOX6 function; there are no clinical trials, no formal epidemiology, and no disease-specific therapeutics. Sections that have no disease-specific data are marked **Not available/Not applicable** rather than filled from general knowledge.
>
> **Retrieval caveats.** OMIM, Orphanet detail pages, NCBI Gene, gnomAD and KEGG could not be fetched in this session (403/CAPTCHA/proxy refusals). The disease-level content below comes from the retrievable MedGen record, the Europe PMC full-text/metadata of the primary literature, and web-search summaries of those same primary papers. Where a specific number (e.g., gnomAD constraint score, Orphanet prevalence class) could not be independently retrieved, this is stated.

---

## 1. Disease Information

**Overview.** Tolchin-Le Caignec syndrome (TOLCAS) is a developmental disorder caused by heterozygous loss-of-function alterations of **SOX6**. Per the OMIM-derived MedGen definition, it is "a developmental disorder characterized by mildly to moderately impaired intellectual development and behavioral problems, such as autism, ADHD, labile mood, and aggressive episodes," and many patients additionally have highly variable bony abnormalities including osteochondroma, craniosynostosis, dysmorphic facies, arachnodactyly, and large head circumference (MedGen UID 1724999, definition "summary by Tolchin et al., 2020"; https://www.ncbi.nlm.nih.gov/medgen/1724999). The defining primary study concluded that "SOX6 haploinsufficiency leads to a neurodevelopmental SOXopathy" that often includes ADHD and abnormal skeletal and other features (Tolchin et al. 2020, PMID 32442410; https://pmc.ncbi.nlm.nih.gov/articles/PMC7273536).

**Key identifiers (retrieved this session):**
- **MONDO:** MONDO:0033544 (Tolchin-Le Caignec syndrome) — MedGen cross-reference and Monarch Initiative (https://monarchinitiative.org/MONDO:0033544)
- **OMIM:** #618971 (disease/phenotype), 607257 (SOX6 gene) — MedGen; OMIM entry title "TOLCHIN-LE CAIGNEC SYNDROME; TOLCAS" (https://www.omim.org/entry/618971)
- **Orphanet:** ORPHA:528084 (listed on the OMIM entry; Orphanet detail page could not be fetched)
- **UMLS:** C5436509 (MedGen)
- **MedGen UID:** 1724999
- **GARD:** 18525 (MedGen consumer-resource link)
- **Disease Ontology:** DOID:9005634 (Rat Genome Database ontology browser; https://rgd.mcw.edu/rgdweb/ontology/view.html?acc_id=DOID:9005634)
- **ICD-10 / ICD-11 / MeSH disease ID:** Not found on retrievable pages (MedGen lists no ICD or MeSH disease code). **Not available.**

**Synonyms / alternative names (confirmed):** Tolchin-Le Caignec syndrome; TOLCAS; "intellectual developmental disorder with behavioral abnormalities and variable bone defects" (MedGen synonym, rendered in all caps on the record); "neurodevelopmental SOXopathy" (authors' descriptive term, Tolchin et al. 2020).

**Data derivation.** Information is **disease-level / aggregated from small published case series and case reports**, not from a population EHR cohort. The two principal human sources are a 19-individual/17-family international case series (Tolchin et al. 2020, PMID 32442410) and single/few case reports (Schneider et al. 2022, PMID in PMC9747553; Ebrahimi-Fakhari et al. 2015; Tagariello et al. 2006).

---

## 2. Etiology

**Primary cause — genetic.** TOLCAS is a Mendelian, monogenic disorder caused by heterozygous (monoallelic) loss-of-function alterations of **SOX6** (11p15.2). PanelApp records the mode of inheritance as "MONALLELIC, autosomal or pseudoautosomal, NOT imprinted" with the gene rated high-evidence/green (https://panelapp-aus.org/panels/93/gene/SOX6/). The 2020 series established that diverse SOX6-inactivating lesions all produce the phenotype, supporting haploinsufficiency as the mechanism (Tolchin et al. 2020, PMID 32442410).

**Genetic risk factors / causal variant classes (Tolchin et al. 2020, PMID 32442410):**
- Intragenic microdeletions
- Balanced structural rearrangements (translocations)
- Frameshift variants
- Nonsense variants
- Missense variants at conserved residues (4 individuals), absent from gnomAD and predicted damaging

All were heterozygous; **14/19 de novo**, **1 inherited from a mosaic father**, and **4 offspring in 2 families carried a paternally inherited variant**. The earlier disrupting events were a de novo balanced t(9;11)(q33;p15) truncating SOX6 (Tagariello et al. 2006, J Med Genet 43:534-540; https://pmc.ncbi.nlm.nih.gov/articles/PMC2564540) and a de novo 84-kb deletion of 11p15.2 removing SOX6 exons 14-16 (Ebrahimi-Fakhari et al. 2015, Pediatr Neurol 52:115-118).

**Environmental risk factors / lifestyle / infectious agents:** None identified; TOLCAS is a congenital monogenic disorder. **Not applicable.**

**Protective factors (genetic or environmental):** No protective variants or modifier alleles described. **Not available.**

**Gene–environment interactions:** None described. **Not applicable.**

---

## 3. Phenotypes

The phenotype is **highly variable** with incomplete, inconsistent features; developmental delay/intellectual disability is the near-constant finding. Frequencies below are from the 19-individual series (Tolchin et al. 2020, PMID 32442410); the MedGen HPO-derived feature list (https://www.ncbi.nlm.nih.gov/medgen/1724999) does not provide frequencies. HP CURIEs below were retrieved via the EBI OLS this session.

**Core neurodevelopmental / behavioral phenotypes (type: developmental, cognitive, behavioral):**
| Phenotype | HP term | Frequency (Tolchin 2020) |
|---|---|---|
| Developmental delay / intellectual disability | HP:0001249 (Intellectual disability); HP:0001263 (Global developmental delay) | Universal; 18/19 with ID |
| Abnormal behavior (any) | — | 14/19 |
| Attention deficit hyperactivity disorder | HP:0007018 (Attention deficit hyperactivity disorder) | 10/19 |
| Autistic behavior / autism spectrum | HP:0000729 (Autistic behavior) | 4/19 |
| Aggressive episodes / labile mood | HP:0000718 (Aggressive behavior) | Reported, variable |
| Dysgraphia | — (MedGen lists "Dysgraphia") | Variable |

- **Onset:** neonatal/early childhood (developmental delay recognized in infancy/early childhood).
- **Severity:** mild to moderate intellectual impairment.
- **Progression:** developmental phenotype is static/non-progressive; associated movement disorder (below) may have onset in later childhood and can progress.

**Movement-disorder phenotype (a recurring sub-presentation):** dopa-responsive dystonia and dystonic tremor. HP:0001332 (Dystonia). Ebrahimi-Fakhari et al. 2015 described "a rapid-onset generalized dopa-responsive dystonia" in a 15-year-old; Schneider et al. 2022 described cervical dystonia with dystonic head tremor plus hand postural/kinetic/rest tremor, onset ~age 10 (PMC9747553). Scott et al. 2014 (cited in Schneider) reported parkinsonism. This supports a dystonia-parkinsonism dimension to the syndrome.

**Skeletal / craniofacial phenotypes (type: physical/structural, inconsistent):**
| Phenotype | HP term | Notes |
|---|---|---|
| Craniosynostosis | HP:0001363 (Craniosynostosis) | Inconsistent; historically the first SOX6-linked feature (Tagariello 2006) |
| Multiple osteochondromas (exostoses) | HP:0030431 (Osteochondroma) | Inconsistent |
| Macrocephaly / large head circumference | HP:0000256 (Macrocephaly) | Variable |
| Scoliosis | HP:0002650 (Scoliosis) | e.g., lumbar Cobb 32° (Schneider 2022) |
| Arachnodactyly | HP:0001166 (Arachnodactyly) | MedGen feature |
| Clinodactyly of 5th finger | HP:0004209 (Clinodactyly of the 5th finger) | MedGen feature |
| Mandibular coronoid process hypertrophy | — (not retrieved) | Restricted mouth opening (Schneider 2022) |

**Facial dysmorphism (variable, "mild"):** MedGen lists high forehead, narrow forehead, triangular/long face, large nose, wide nasal bridge, hypertelorism (HP:0000316, Hypertelorism), short palpebral fissure, hooded eyelid, microstomia, congenital micrognathia, submucous cleft of hard palate, Byzantine arch palate, low-set ears, macrotia, prominent occiput, facial asymmetry. (https://www.ncbi.nlm.nih.gov/medgen/1724999)

**Other / organ-specific features reported (variable, individual):**
- Ophthalmologic: keratoconus — HP:0000563 (Keratoconus); reported as the first keratoconus in a SOX6 carrier (Schneider 2022).
- Hearing: sensorineural hearing loss — HP:0000407 (Sensorineural hearing impairment); abnormal vestibular function (MedGen).
- Endocrine: precocious puberty — HP:0000826 (Precocious puberty) (MedGen).
- Integument: hirsutism/increased eyebrow hair growth; food allergy (MedGen).
- Neoplasm: cardiac rhabdomyoma (MedGen).
- Abdominal wall: umbilical hernia, diastasis recti (MedGen).

**Quality-of-life impact:** No formal QoL instruments (EQ-5D/SF-36/PROMIS) have been applied to this disorder. Functional impact is driven by intellectual disability, behavioral problems (ADHD/autism), and, when present, dystonia affecting handwriting/schoolwork; levodopa improved handwriting, concentration, and school performance in one case (Schneider 2022, PMC9747553). **Formal QoL data: Not available.**

---

## 4. Genetic / Molecular Information

**Causal gene:** `HGNC:16421` **SOX6** (SRY-box transcription factor 6), OMIM 607257, NCBI Gene ID 55553, chromosome **11p15.2** (MedGen; GeneCards https://www.genecards.org/card/SOX6). SOX6 is a member of the SOXD subgroup (SOXD Transcription Factors, per MeSH on the primary paper).

**Pathogenic variants (Tolchin et al. 2020, PMID 32442410):**
- **Variant types/classes:** intragenic microdeletions; balanced structural rearrangements; frameshift; nonsense; missense. All predicted to inactivate the SOX6 allele; the four missense variants hit conserved residues.
- **Representative variant:** c.277C>T (p.Arg93*), a de novo heterozygous nonsense/truncating variant; this is Tolchin patient #10 (UK2) and the same variant later reported by Schneider et al. 2022 (PMC9747553), which describes it as truncating the N-terminus "upstream of any known functional domain" and "almost undoubtedly a loss-of-function variant."
- **Allele frequency:** The four missense variants were **absent from gnomAD**; loss-of-function variants are not expected in controls (direct gnomAD constraint metrics — pLI/LOEUF — could not be retrieved this session). **Specific constraint scores: Not retrieved.**
- **Classification:** Consistent with ACMG pathogenic/likely-pathogenic for LoF variants in a haploinsufficient gene; a ClinVar variation page exists (e.g., VCV000974903; https://www.ncbi.nlm.nih.gov/clinvar/variation/974903). Formal per-variant ACMG tallies not retrieved.
- **Origin:** Germline (de novo predominantly; one mosaic paternal transmission; paternal inheritance in two families). No somatic/cancer association described.
- **Functional consequence:** **Loss of function / haploinsufficiency.** Two missense variants located in the HMG (high-mobility-group) DNA-binding domain abolished SOX6 transcriptional activity in vitro (Tolchin et al. 2020).

**Historical variant:** p.D68N missense found in 1/104 additional craniosynostosis patients but also present in a healthy mother — of uncertain significance (Tagariello et al. 2006).

**Modifier genes:** None identified; "no clear genotype–phenotype correlations were found" (Tolchin et al. 2020). **Not available.**

**Epigenetic information:** SOX6 acts as a transcriptional regulator cooperating with chromatin/super-enhancers (see §6), but no disease-specific DNA-methylation signature ("episignature") has been reported for TOLCAS. **Not available.**

**Chromosomal abnormalities:** De novo balanced t(9;11)(q33;p15) disrupting SOX6 (Tagariello 2006); de novo 84-kb 11p15.2 microdeletion removing SOX6 exons 14-16 (Ebrahimi-Fakhari 2015); intragenic microdeletions and balanced rearrangements (Tolchin 2020). Chromosomal microarray and karyotype/FISH can detect these.

---

## 5. Environmental Information

No environmental, lifestyle, toxicological, or infectious contributors are known or expected; TOLCAS is a congenital monogenic haploinsufficiency disorder arising predominantly from de novo variants. **Not applicable.**

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

1. A heterozygous SOX6-inactivating lesion (microdeletion, truncating SV, frameshift, nonsense, or HMG-domain missense) **leads to** loss of one functional SOX6 allele.
2. This **results in** reduced SOX6 transcription-factor dosage, i.e., **haploinsufficiency** (demonstrated functionally for HMG-domain missense variants, which abolished SOX6 transcriptional activity in vitro; inferred for truncating/deletion alleles via predicted inactivation) (Tolchin et al. 2020, PMID 32442410).
3. Reduced SOX6 dosage **impairs its cooperative transcriptional functions** in two principal programs that then branch:
   - **Branch A — skeletal/chondrogenic:** diminished SOX6 co-activity with SOX9 (and redundant SOX5) at chondrocyte super-enhancers **reduces** proper expression of cartilage matrix genes (e.g., Col2a1, aggrecan) and growth-plate chondrocyte differentiation **→** disordered skeletal growth/differentiation **→** craniosynostosis, osteochondromas, macrocephaly, scoliosis, dysmorphism (mechanistic link to cartilage inferred from SOX6 biology; SOX6 "known to be involved in chondrocyte differentiation"; Tolchin et al. 2020; Lefebvre-lab reviews).
   - **Branch B — neurodevelopmental:** reduced SOX6 function during CNS development **impairs** specification/differentiation of cortical (GABAergic) interneurons and of substantia-nigra-pars-compacta dopaminergic neurons **→** developmental delay/intellectual disability and behavioral abnormalities (ADHD, autism), and, in a subset, a **dopaminergic deficit → dopa-responsive dystonia/tremor** (Ebrahimi-Fakhari et al. 2015 cite Sox6 as "crucial for the differentiation and development of cortical interneurons and dopaminergic neurons of the substantia nigra pars compacta"; Schneider et al. 2022 cite Panman et al. 2014 for SOX6 in dopaminergic neuron specification).
4. The dopaminergic branch **predicts** the observed clinical levodopa responsiveness — restoring dopaminergic signaling downstream of the developmental deficit **ameliorates** dystonia/tremor (Schneider et al. 2022; Ebrahimi-Fakhari et al. 2015).

### Supporting detail (checklist coverage)

- **Molecular pathways / cellular processes:** SOX6 is a transcriptional regulator. In cartilage it forms the "SOX trio" with SOX9 and SOX5: SOX9 is the master chondrogenic driver carrying the potent transactivation domain, while SOX5/SOX6 (which lack a strong transactivation domain and share ~50% SOX-domain identity with SOX9) potentiate SOX9 by binding adjacent recognition sites; SOX9 and SOX5/SOX6 cooperate genome-wide, primarily through super-enhancers, to implement the growth-plate chondrocyte differentiation program (Lefebvre lab/Liu & Lefebvre; https://pmc.ncbi.nlm.nih.gov/articles/PMC4787819, https://jci.org/references/scholar/45255/B63). GO: GO:0002062 (chondrocyte differentiation); GO:0051216 (cartilage development); GO:0003700 (DNA-binding transcription factor activity); GO:0045944 (positive regulation of transcription by RNA polymerase II); GO:0003682 (chromatin binding); GO:0007417 (central nervous system development); GO:0071542 (dopaminergic neuron differentiation).
- **Protein dysfunction:** HMG-domain missense variants abolish DNA-binding/transcriptional activity (loss of function); truncating/deletion variants remove functional domains (Tolchin 2020). Mechanism is haploinsufficiency, not dominant-negative (no evidence for the latter).
- **Cell types involved:** CL:0000138 (chondrocyte); CL:0000700 (dopaminergic neuron); CL:0010011 (cerebral cortex GABAergic interneuron) / CL:0008031 (cortical interneuron). SOX6 also represses genes in skeletal muscle (secondary role).
- **Anatomical/subcellular:** SOX6 is a nuclear transcription factor (MeSH "Active Transport, Cell Nucleus" on the primary paper reflects experiments on nuclear localization of variants). Subcellular compartment: nucleus. (GO cellular-component CURIE not separately retrieved.)
- **Metabolic / immune / oxidative / fibrotic mechanisms:** Not implicated; this is a developmental transcription-factor disorder. **Not applicable.**
- **Molecular profiling (omics):** The primary study used RNA-Seq/transcriptome methods (MeSH: RNA-Seq, Transcriptome) in characterizing the gene; no disease-specific patient omics signature is established. Proteomics/metabolomics/lipidomics: **Not available.**
- **Advanced technologies (single-cell/spatial/CRISPR screens):** No TOLCAS-specific datasets retrieved. **Not available.**

---

## 7. Anatomical Structures Affected

- **Organ/system level:**
  - **Nervous system** (primary): brain development — cerebral cortex (UBERON:0000956) and substantia nigra / substantia nigra pars compacta (UBERON:0002038 / UBERON:0001965). MeSH on the primary paper lists "Brain (embryology, growth & development, metabolism)."
  - **Skeletal system** (UBERON:0001434): cranial sutures (UBERON:0003685) — craniosynostosis; long bones/growth plate — osteochondromas; spine — scoliosis; craniofacial skeleton — dysmorphism/mandibular coronoid processes.
  - **Secondary/variable involvement:** eye (keratoconus), ear (sensorineural hearing loss, vestibular), endocrine (precocious puberty), skin, abdominal wall (hernia), heart (rhabdomyoma, individual report).
- **Tissue/cell level:** cartilage tissue (UBERON:0002418) and the epiphyseal/growth plate (UBERON:0002516) — chondrocytes (CL:0000138); nervous tissue — dopaminergic neurons (CL:0000700) and cortical GABAergic interneurons (CL:0010011). Neural crest derivatives relevant to craniofacial skeleton (CL:0011012, neural crest cell).
- **Subcellular level:** nucleus (SOX6 is a nuclear DNA-binding transcription factor).
- **Lateralization:** Skeletal/craniofacial and ophthalmologic findings are frequently **bilateral** (bilateral keratoconus, bilateral mandibular coronoid hypertrophy; Schneider 2022), though facial **asymmetry** is also reported.

---

## 8. Temporal Development

- **Onset:** Congenital/early-childhood for the core neurodevelopmental phenotype (developmental delay recognized in infancy/early childhood). Movement disorder (dystonia/tremor) tends to **later childhood/adolescence** onset (~age 10 in Schneider 2022; age 15 presentation in Ebrahimi-Fakhari 2015). Keratoconus diagnosed age 15; craniosynostosis is congenital.
- **Onset pattern:** Insidious/chronic for cognition; the dystonia in one case was described as **"rapid-onset"** (Ebrahimi-Fakhari 2015).
- **Progression:** Cognitive/developmental phenotype is static (non-progressive). Scoliosis described as progressive; dystonia may progress but is treatment-responsive.
- **Course / duration:** Chronic, lifelong. One patient reached independent living with monitoring (Schneider 2022).
- **Remission:** Dystonia/movement disorder shows **treatment-induced improvement/remission on levodopa** (Ebrahimi-Fakhari 2015 reported sustained remission on levodopa/carbidopa; Schneider 2022 substantial improvement).
- **Critical period for intervention:** The levodopa responsiveness suggests a therapeutic window for the dopaminergic movement component; no formal natural-history study exists. **Limited data.**

---

## 9. Inheritance and Population

- **Epidemiology:** Ultra-rare. Schneider et al. 2022 state the disorder is "ultrarare with less than 25 cases described in the literature" (PMC9747553). Monarch/MONDO lists frequency only as "Rare." No prevalence/incidence figures (Orphanet detail page not retrievable). **Quantitative prevalence/incidence: Not available.**
- **Inheritance pattern:** **Autosomal dominant / monoallelic**, predominantly **de novo** (14/19 de novo in Tolchin 2020). PanelApp: "MONOALLELIC, autosomal or pseudoautosomal, NOT imprinted" (https://panelapp-aus.org/panels/93/gene/SOX6/).
- **Penetrance / expressivity:** Highly **variable expressivity**; "no clear genotype–phenotype correlations" (Tolchin 2020). Penetrance appears high for the neurodevelopmental phenotype but is not formally quantified; the p.D68N missense was present in a reportedly healthy mother (Tagariello 2006), raising the possibility of reduced penetrance/incomplete expressivity for some variants.
- **Mosaicism:** **Parental mosaicism documented** — one variant inherited from a mosaic father (Tolchin 2020), relevant to recurrence-risk counseling.
- **Inherited transmission:** Paternally inherited variants in 2 families affecting 4 offspring (Tolchin 2020) confirm vertical transmission is possible.
- **Anticipation / founder effects / consanguinity / carrier frequency:** Not described / not applicable (dominant, mostly de novo). **Not available.**
- **Demographics:** Reported across multiple countries (international consortium including Genomics England). No ethnic predilection, sex ratio, or geographic clustering established. **Not available.**

---

## 10. Diagnostics

- **Primary diagnostic modality — genetic testing.** Diagnosis rests on identifying a heterozygous inactivating SOX6 alteration. Useful modalities:
  - **Exome/genome sequencing (WES/WGS), trio-based:** the main route to diagnosis (de novo detection; Schneider 2022, Tolchin 2020 used genomic sequencing including Genomics England data).
  - **Chromosomal microarray (CMA):** detects intragenic microdeletions (e.g., 84-kb 11p15.2 deletion, Ebrahimi-Fakhari 2015).
  - **Karyotype/FISH:** detects balanced structural rearrangements disrupting SOX6 (t(9;11), Tagariello 2006).
  - **Gene panels:** SOX6 is included in craniosynostosis and neurodevelopmental panels (Genomics England PanelApp "Rare syndromic craniosynostosis or isolated multisuture synostosis," https://panelapp.genomicsengland.co.uk/panels/168/gene/SOX6; GTR lists deletion/duplication, full-coding-sequence, and targeted-variant tests — https://www.ncbi.nlm.nih.gov/gtr/genes/55553).
- **Supportive clinical evaluation:** developmental/neuropsychological assessment; skeletal survey/radiographs (craniosynostosis, osteochondromas, scoliosis Cobb angle); craniofacial assessment; ophthalmologic exam (keratoconus); audiology/vestibular testing; nerve conduction (mild sural slowing reported); ECG/echocardiogram (cardiac rhabdomyoma reported).
- **Biomarkers / lab tests / specific enzyme assays:** None specific. **Not available.**
- **Differential diagnosis:** other SOXopathies and neurodevelopmental syndromes; isolated/syndromic craniosynostoses; hereditary multiple osteochondromas (EXT1/EXT2); Marfanoid/connective-tissue disorders (given arachnodactyly/marfanoid habitus); and **dopa-responsive dystonia / dystonia-parkinsonism syndromes** — the authors recommend considering SOX6 in unexplained dopa-responsive dystonia and complex dystonia-parkinsonism (Ebrahimi-Fakhari 2015; Schneider 2022).
- **Screening:** No population or newborn screening. Cascade testing of at-risk relatives and parental testing (including for mosaicism) is appropriate for recurrence-risk assessment.
- **Omics-based diagnostics (RNA-seq episignature, etc.):** **Not available** for TOLCAS.

---

## 11. Outcome / Prognosis

- **Survival/mortality:** No evidence of reduced life expectancy; no disease-specific mortality reported. The movement-disorder and skeletal features are non-lethal; one adult patient lives independently (Schneider 2022). **No formal survival data** (ultra-rare, non-lethal).
- **Morbidity / function:** Driven by mild-to-moderate intellectual disability and behavioral problems (ADHD, autism, aggression, labile mood), plus variable skeletal burden (scoliosis, craniosynostosis requiring surgery, osteochondromas) and, in a subset, dystonia affecting fine motor function.
- **Complications:** craniosynostosis (possible increased intracranial pressure/need for surgery), scoliosis progression, restricted mouth opening (coronoid hypertrophy), keratoconus (visual impairment), sensorineural hearing loss.
- **Recovery potential:** The dopaminergic/dystonic component is notably **treatable** — substantial, sometimes sustained improvement with levodopa (Ebrahimi-Fakhari 2015; Schneider 2022). Cognitive/developmental deficits are stable rather than progressive.
- **Prognostic factors / biomarkers:** None validated; "no clear genotype–phenotype correlations" (Tolchin 2020). **Not available.**
- **Quality-of-life measures:** **Not available** (no standardized instruments applied).

---

## 12. Treatment

There is **no disease-modifying or gene-specific therapy**; management is **symptomatic and multidisciplinary**.

- **Pharmacotherapy — movement disorder:** **Levodopa** (CHEBI:15765, L-dopa; NCIT concept: antiparkinson agent/levodopa — NCIT CURIE not retrieved). In Schneider 2022, levodopa 375 mg/day "substantially ameliorated dystonic hand and head movements" and improved handwriting, concentration, and school performance; Ebrahimi-Fakhari 2015 reported sustained remission on levodopa/carbidopa. Rationale: SOX6's role in dopaminergic-neuron development. **Botulinum toxin** gave only minor, temporary benefit in one case and was discontinued after 5 sessions (Schneider 2022).
- **Pharmacotherapy — behavioral:** Standard management of ADHD and behavioral problems is implied but not detailed in the literature (no disorder-specific regimens).
- **Surgical/interventional:** Craniosynostosis repair when indicated; **resection of hypertrophic mandibular coronoid processes** (improved mouth opening, Schneider 2022); scoliosis managed conservatively (bracing) in the reported case; orthopedic management of symptomatic osteochondromas.
- **Supportive/rehabilitative:** Developmental, educational, speech, occupational, and physical therapy; **hard contact lenses** for keratoconus; hearing support for sensorineural loss.
- **Advanced therapeutics (gene/cell/RNA therapy), targeted/immunotherapy, clinical trials:** **None** registered or reported for TOLCAS. **Not available.**
- **Pharmacogenomics / personalized medicine:** The main genotype-guided insight is a **therapeutic trial of levodopa** when a SOX6 variant with a dystonia/dopaminergic phenotype is identified (Schneider 2022 recommend considering SOX6 in complex dystonia-parkinsonism because of treatment implications).

---

## 13. Prevention

- **Primary prevention:** Not possible (predominantly de novo genetic disorder). **Not applicable.**
- **Genetic counseling / reproductive options:** Counseling should address the predominantly de novo origin, documented **parental (paternal) mosaicism** and vertical transmission (recurrence risk; Tolchin 2020). Prenatal diagnosis and preimplantation genetic testing are theoretically available once a familial variant is known. Cascade testing of relatives for a known variant.
- **Secondary/tertiary prevention:** Early developmental intervention; surveillance and management of craniosynostosis, scoliosis, hearing, and vision to prevent complications; **early levodopa trial** for dopa-responsive movement features.
- **Immunization / public health / environmental / behavioral prevention:** **Not applicable** (non-infectious, non-environmental genetic disorder).

---

## 14. Other Species / Natural Disease

- **Taxonomy / orthologs:** SOX6 is conserved across vertebrates; the mouse ortholog *Sox6* (NCBITaxon:10090, *Mus musculus*) is well studied. Specific NCBI Gene IDs for orthologs were not retrieved this session.
- **Natural disease in other species / veterinary relevance / zoonotic potential:** No naturally occurring TOLCAS-equivalent disease in companion animals or wildlife was retrieved (OMIA not directly queried). The relevant comparative data are **experimental mouse models**, not spontaneous animal disease. **Natural-disease data: Not available.**
- **Comparative biology / evolutionary conservation:** SOX6 function in chondrogenesis (with SOX5/SOX9) and in CNS neuronal specification is evolutionarily conserved, underpinning the mouse model relevance below.

---

## 15. Model Organisms

Mouse (*Mus musculus*, NCBITaxon:10090) is the principal model. Evidence retrieved via the Schneider 2022 review and SOX6-biology literature:

- **Sox6 single-null mice:** have **skeletal malformations** (Schneider et al. 2022, citing the Sox6 mouse literature).
- **Sox5/Sox6 double-null fetuses:** have **severe chondrodysplasia** — establishing the largely redundant, essential role of SOX5/SOX6 in cartilage/growth-plate formation (Schneider et al. 2022; Lefebvre-lab studies, e.g., Smits/Lefebvre; https://pmc.ncbi.nlm.nih.gov/articles/PMC4787819). In mouse embryos with multiple null alleles, Sox5/Sox6 permit formation of growth-plate columnar zones by maintaining chondroblast proliferation and delaying prehypertrophy.
- **CNS models:** Sox6 is required for proper development of cortical GABAergic interneurons and substantia-nigra dopaminergic neurons (Ebrahimi-Fakhari 2015 citing mouse work; Schneider 2022 citing Panman et al. 2014 for dopaminergic-neuron specification), providing the mechanistic model for the neurodevelopmental and dopa-responsive-dystonia features.
- **A classic allele** historically associated with *Sox6* loss in mouse is the **p100H** cardioskeletal-myopathy mutant (referenced in SOX6 literature; exact genotype details not re-verified this session).

**Phenotype recapitulation:** Mouse nulls recapitulate the **skeletal/chondrogenic** dimension strongly (chondrodysplasia, skeletal malformation) and the **neuronal-specification** dimension (interneuron/dopaminergic). **Limitations:** homozygous nulls are far more severe than the human heterozygous haploinsufficiency state, and no single published model is annotated as a faithful TOLCAS model reproducing the full variable human syndrome (ADHD/autism-like behavior plus mild skeletal features). **Model databases (MGI, IMPC) were not directly queried this session**; specific allele/strain IDs: **Not retrieved.**

---

## Evidence Summary & Key Citations

| Source | Type | Key contribution |
|---|---|---|
| **Tolchin D, … Le Caignec C, et al. 2020.** *Am J Hum Genet* 106(6):830-845. **PMID 32442410**; PMCID PMC7273536; DOI 10.1016/j.ajhg.2020.04.015 | Human case series (19 individuals/17 families) | Defined TOLCAS; variant spectrum; phenotype frequencies; functional proof that HMG-domain missense abolishes activity; "SOX6 haploinsufficiency leads to a neurodevelopmental SOXopathy." |
| **Schneider SA, et al. 2022.** *Mol Genet Genomic Med* 10(12):e2051. PMCID PMC9747553; DOI 10.1002/mgg3.2051 | Human case report | Dystonia + levodopa response; first keratoconus; "ultrarare with less than 25 cases"; recommends SOX6 in dystonia-parkinsonism. |
| **Ebrahimi-Fakhari D, et al. 2015 (online 2014).** *Pediatr Neurol* 52(1):115-118. DOI 10.1016/j.pediatrneurol.2014.08.021 | Human case report | 84-kb de novo 11p15.2 deletion (exons 14-16); first dopa-responsive movement disorder with SOX6 disruption. |
| **Tagariello A, et al. 2006.** *J Med Genet* 43(6):534-540. PMCID PMC2564540 | Human case + cohort screen | De novo t(9;11) disrupting SOX6 in craniosynostosis; p.D68N in healthy mother. |
| **Liu & Lefebvre 2015 and related reviews** (https://pmc.ncbi.nlm.nih.gov/articles/PMC4787819) | Developmental biology | SOX trio (SOX9 + SOX5/SOX6) cooperation via super-enhancers in chondrogenesis. |
| **MedGen UID 1724999 / C5436509** (https://www.ncbi.nlm.nih.gov/medgen/1724999) | Aggregated database | Definition, 42 HPO-derived features, cross-references (MONDO:0033544, OMIM 618971, GARD 18525). |

**Ontology terms retrieved this session (EBI OLS / MedGen / Monarch):** MONDO:0033544; DOID:9005634; `HGNC:16421` (SOX6); HP:0001249, HP:0001263, HP:0007018, HP:0000729, HP:0000718, HP:0001363, HP:0030431, HP:0001332, HP:0002650, HP:0000256, HP:0001166, HP:0000316, HP:0000563, HP:0004209, HP:0000407, HP:0000826; GO:0002062, GO:0051216, GO:0003700, GO:0045944, GO:0007417, GO:0071542, GO:0003682; CL:0000138, CL:0000700, CL:0010011, CL:0008031, CL:0011012; UBERON:0001434, UBERON:0003685, UBERON:0002418, UBERON:0002516, UBERON:0002038, UBERON:0001965, UBERON:0000956; CHEBI:15765 (L-dopa).

**Not retrieved / data gaps:** OMIM full clinical synopsis and Orphanet prevalence class (pages blocked); gnomAD constraint scores (pLI/LOEUF); ICD-10/ICD-11 and MeSH disease codes; MGI/IMPC model strain IDs; NCIT treatment CURIEs; HPO frequency annotations; any omics/single-cell TOLCAS datasets. These are noted in-section as **Not available/Not retrieved** rather than inferred.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 9 |
| Resolved | 8 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 8 |
| On topic | 5 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMC:PMC4787819` (4 mentions) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 41 |
| Resolved | 38 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 28 |
| Terms named correctly | 27 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `UBERON:0002418` (2 mentions) - the report calls it "Tissue/cell level:** cartilage tissue"; UBERON calls it **cartilage tissue**, and lists "portion of cartilage tissue" among its other names

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:528084` (2 mentions), reported as "listed on the OMIM entry; Orphanet detail page could not be fetched"
- `DOID:9005634` (4 mentions)

38 of 41 terms resolved to a current term; the rest could not be looked up either way.