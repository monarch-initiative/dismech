---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-26T19:41:48.695341'
end_time: '2026-12-26T19:46:32.366049'
duration_seconds: 283.67
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: ZNF142-Related Neurodevelopmental Disorder
  mondo_id: MONDO:0032741
  category: Mendelian
  causal_genes: ZNF142
  omim_id: OMIM:618425
  synonyms: NEDISHM; ZNF142-associated neurodevelopmental disorder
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
  web_search_requests: 7
  num_turns: 14
  total_cost_usd: 0.876209645
  session_id: f6cbfe59-bb32-4655-8769-60d5db2983a0
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 80
  retrieval_calls: 78
  assistant_text_blocks: 2
citation_count: 17
reference_validation:
  total_references: 14
  verified: 14
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 10
  quotes_valid: 8
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:35616059
  - DOI:10.1111/cge.14165
  quotes_not_checkable: 1
  relevance_assessed: 14
  on_topic: 14
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 42
  verified: 13
  not_found: 0
  obsolete: 0
  unverifiable: 25
  confabulation_rate: 0.0
  labels_checked: 12
  labels_matching: 12
  not_configured: 4
  not_configured_terms:
  - OMIM:618425
  - MGI:1924514
  - MGI:8314948
  - MGI:8314949
  service_unreachable: 24
  obsolescence_unchecked: 4
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** ZNF142-Related Neurodevelopmental Disorder
- **MONDO ID:** MONDO:0032741 (if available)
- **Causal gene(s):** ZNF142
- **OMIM:** OMIM:618425
- **Synonyms:** NEDISHM; ZNF142-associated neurodevelopmental disorder
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **ZNF142-Related Neurodevelopmental Disorder** covering all of the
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

Collecting PubMed abstracts and ontology IDs next.

# ZNF142-Related Neurodevelopmental Disorder (NEDISHM): Research Report

**Scope.** This report covers MONDO:0032741 (neurodevelopmental disorder with impaired speech and hyperkinetic movements), OMIM:618425. It is caused by biallelic variants in **ZNF142**, HGNC:12927 (ZNF142), a gene on chromosome 2q35 that encodes a KRAB-type C2H2 zinc-finger protein.

**How the sources were gathered.**
- Abstracts came from the Europe PMC REST API. PubMed pages could not be loaded directly; they returned a cookie wall.
- Cohort numbers come from the open-access full text of Christensen et al. 2022 (PMC9546172). Part of that page arrived only as an automated summary, and those figures are marked "(summary-level)".
- Quotes are exact but short, under 125 characters, because of a fetch-tool limit.
- I did not retrieve the Orphanet code, ICD-10/ICD-11 codes, MeSH, ClinVar counts or gnomAD constraint metrics. Those fields are marked "not retrieved", not filled from memory.

---

## 1. Disease Information

**Overview.** NEDISHM is an autosomal recessive neurodevelopmental disorder with:
- developmental delay or intellectual disability (ID), present in essentially everyone affected;
- impaired speech, with expressive language more affected than receptive;
- delayed motor milestones;
- seizures in a variable share of patients;
- hyperkinetic movement disorders (dystonia, tremor, ataxia, chorea) in some patients;
- hypotonia, behavioural problems and nonspecific facial dysmorphism.

**Key papers.**
- **First description:** Khan et al. 2019 described "seven affected females in four pedigrees with likely pathogenic variants in ZNF142" ([PMID 31036918](https://pubmed.ncbi.nlm.nih.gov/31036918/), *Genet Med* 21:2532–2542, doi:10.1038/s41436-019-0523-0). They reported "consistent presence of intellectual disability and speech impairment… with variable manifestation of seizures, tremor, and dystonia."
- **Largest cohort:** Christensen et al. 2022 brought the total to 35 individuals. They described "a syndromic neurodevelopmental disorder with mild to moderate ID… early onset seizures, hypotonia, behavioral features, movement disorders, and facial dysmorphism" ([PMID 35616059](https://pubmed.ncbi.nlm.nih.gov/35616059/), *Clin Genet* 102:98–109, doi:10.1111/cge.14165).

**Identifiers.**

| Resource | ID |
|---|---|
| MONDO | MONDO:0032741 (neurodevelopmental disorder with impaired speech and hyperkinetic movements), confirmed via OLS |
| OMIM phenotype | 618425, NEDISHM ([LOVD disease #06485](https://databases.lovd.nl/shared/diseases/06485)) |
| OMIM gene | 604083 ([NCBI Gene 7701](https://www.ncbi.nlm.nih.gov/gene/7701)) |
| MedGen / GTR | [MedGen 1681181](https://ncbi.nlm.nih.gov/medgen/1681181); [GTR C5193088](https://ncbi.nlm.nih.gov/gtr/conditions/C5193088) |
| Orphanet, ICD-10, ICD-11, MeSH | Not retrieved (no specific code found) |

**Synonyms.** NEDISHM; neurodevelopmental disorder with impaired speech and hyperkinetic movements; ZNF142-associated neurodevelopmental disorder (Erro et al. 2023, [PMID 38026511](https://pubmed.ncbi.nlm.nih.gov/38026511/)); intellectual developmental disorder with impaired speech (Mir et al. 2023, [PMID 37496384](https://pubmed.ncbi.nlm.nih.gov/37496384/)).

**Type of evidence.** All of it comes from individual case reports and small case series. There are no registries or EHR-based cohorts.

## 2. Etiology

- **Cause.** The disease is monogenic and autosomal recessive. It results from biallelic, mostly loss-of-function (LoF) variants in ZNF142.
  - In Christensen 2022, "Among the 27 different ZNF142 variants identified in the total of 35 individuals only four were missense" (PMID 35616059).
  - Hildonen et al. 2025 wrote: "Biallelic inactivating variants in ZNF142 underlie a clinically variable neurodevelopmental disorder" ([PMID 40410387](https://pubmed.ncbi.nlm.nih.gov/40410387/)).
- **Genetic risk factors.**
  - Consanguinity: many families are consanguineous, including Bedouin ([PMID 38296634](https://pubmed.ncbi.nlm.nih.gov/38296634/)) and Iranian families ([PMID 35618198](https://pubmed.ncbi.nlm.nih.gov/35618198/), [PMID 37496384](https://pubmed.ncbi.nlm.nih.gov/37496384/)).
  - Uniparental disomy: maternal uniparental isodisomy of chromosome 2 has made a ZNF142 variant (a VUS) homozygous ([PMID 38533443](https://pubmed.ncbi.nlm.nih.gov/38533443/)).
- **Sex as a possible modifier.** Female predominance has been reported in humans. In mice, a phenotype appeared only in females (PMID 38296634); see §9.
- **Not established:** environmental risk factors, protective factors, and gene–environment interactions.

## 3. Phenotypes

Frequencies below are from Christensen 2022 (PMID 35616059; PMC9546172 Table 1). Totals are for all 35 individuals.

| Phenotype | HPO term | Frequency | Notes |
|---|---|---|---|
| Speech/language impairment | HP:0000750 (Delayed speech and language development) | 35/35 (100%) | Expressive more affected than receptive (summary-level). Ranges from absent speech, HP:0001344 (Absent speech), to a large but not age-appropriate vocabulary |
| Intellectual disability | HP:0001249 (Intellectual disability) | 31/35 (89%) | Mild in about 10, moderate in about 15, severe in about 4 (summary-level) |
| Global developmental delay | HP:0001263 (Global developmental delay) | Core feature | Starts in infancy |
| Delayed motor milestones | HP:0001270 (Motor delay) | 28/35 (80%) | Usually mild delay in walking |
| Seizures | HP:0001250 (Seizure) | 24/35 (69%) | Early onset. Summary-level types: generalized tonic-clonic, focal, absence, status epilepticus. Some seizures were febrile, HP:0002373 (Febrile seizure (within the age range of 3 months to 6 years)). Seizures reportedly tend to abate ([MedGen](https://ncbi.nlm.nih.gov/medgen/1681181)) |
| Behavioural problems | — | 16/31 (52%) | Summary-level: autistic behaviour or limited socialisation in about 8, HP:0000729 (Autistic behavior); ADHD in about 8, HP:0007018 (Attention deficit hyperactivity disorder); aggression, HP:0000718 (Aggressive behavior) ([PMID 40692464](https://pubmed.ncbi.nlm.nih.gov/40692464/)) |
| Hypotonia | HP:0001252 (Hypotonia) | 13/28 (46%) | |
| Hyperkinetic movement disorder | HP:0002487 (Hyperkinetic movements) | About 36% of the new cohort (summary-level) | Subtypes below |
| – Dystonia | HP:0001332 (Dystonia) | About 8 (summary-level) | Generalized dystonia beginning in infancy has been reported (Khan 2019) |
| – Tremor | HP:0001337 (Tremor) | About 8 (summary-level) | Isolated focal head tremor appeared as the disease progressed (Erro 2023, PMID 38026511) |
| – Ataxia | HP:0001251 (Ataxia) | About 11 (summary-level) | |
| – Chorea | HP:0002072 (Chorea) | Rare | Listed in the Kaya 2024 abstract ([PMID 38655717](https://pubmed.ncbi.nlm.nih.gov/38655717/)) |
| Facial dysmorphism | HP:0001999 (Abnormal facial shape) | Over half of the 14 individuals assessed (summary-level) | Hypertelorism, telecanthus, facial hypotonia, thick lips and eyebrows. The authors found "no recognizable gestalt". Dysmorphism was described in Malaysian siblings ([PMID 34531528](https://pubmed.ncbi.nlm.nih.gov/34531528/)) but was absent in an Iranian boy (PMID 35618198) |

**Onset, severity and course.**
- Onset is in infancy or early childhood.
- Severity ranges from mild to severe.
- The neurodevelopmental deficits are largely static. Seizures may abate, and movement disorders can appear or change over time (Erro 2023).
- Phenotypes vary even within a family: monozygotic twins showed "significant clinical phenotypic heterogeneity" (PMID 40692464).

**Quality of life.** No formal measures (EQ-5D, SF-36 or similar) have been reported. The main burden is communication impairment, ID, epilepsy and behavioural problems.

## 4. Genetic / Molecular Information

**The gene.**
- ZNF142: HGNC:12927 (ZNF142); NCBI Gene 7701; OMIM 604083; locus 2q35.
- The protein has 31 C2H2 zinc fingers and is thought to regulate transcription ([NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/7701)).
- Transcripts used in reports: NM_001105537.x and NM_001379659.1.

**Variant spectrum.**
- Christensen 2022, summary-level: 23 of 27 variants were truncating (10 nonsense, 12 frameshift, 1 indel) and 4 were missense. 21 individuals were homozygous and 14 were compound heterozygous.

**Reported variants, with PMIDs.**

| Variant | Reported effect or context | Source |
|---|---|---|
| c.[1252C>T];[1274-2A>G], p.[Arg418\*];[Glu426\*] (NM_001105537.4) | "marked reduction of ZNF142 transcript level through nonsense-mediated mRNA decay" | PMID 34531528 |
| c.25C>T p.Gln9\* (pathogenic) / c.1741C>T p.Arg581Cys (VUS) | Compound heterozygous | PMID 35618198 |
| NM_001379659.1:c.3755dup, p.Arg1253ThrfsTer15 | ACMG pathogenic; three affected siblings | PMID 37496384 |
| c.3528_3529delTG, p.C1176fs\*5 | Homozygous | PMID 38655717 |
| c.4030C>T p.Arg1344Ter / c.1271C>T p.Thr424Met | Missense reported as de novo; ZNF142 mRNA at 0.17–0.23 of control | PMID 40692464 |
| Homozygous truncating frameshift | Bedouin kindred, about 5 Mb 2q35 locus | PMID 38296634 |

**Classification and origin.**
- Most variants are classified pathogenic or likely pathogenic under ACMG criteria. Several missense variants are VUS.
- All variants are germline. Most are absent or ultra-rare in gnomAD (Christensen 2022, summary-level); I did not retrieve frequencies for individual variants.

**Functional consequence.**
- The main mechanism is loss of function through nonsense-mediated decay (NMD).
- Christensen 2022 proposed: "Missense variants may give a milder phenotype by changing the local structure of ZF motifs as suggested by protein modeling," a correlation that "should be validated in larger cohorts" (PMID 35616059).
- A frameshift predicted to escape NMD (c.4436del) was also associated with a mild phenotype (summary-level).

**Carriers.** Heterozygous carriers are unaffected (Hildonen 2025 used six carriers as a comparison group).

**Modifiers.** Sex may act as a modifier (PMID 38296634). No modifier genes have been identified.

**Epigenetics.** There is an episignature in blood:
- "88 differentially methylated probes constituting the minimal informative set specific to ZNF142 loss of function," with "a specific and robust DNAm signature."
- The signature was derived from 27 affected individuals and validated in fibroblasts (PMID 40410387).

**Chromosomal abnormalities.** No recurrent copy-number or chromosomal abnormalities are known. UPD2 is one route to homozygosity (PMID 38533443).

## 5. Environmental Information

No environmental, lifestyle or infectious factors are known; this is not applicable to a monogenic recessive disease. Some afebrile seizures were triggered by stopping antiseizure drugs, and some seizures were febrile (Christensen 2022, summary-level).

## 6. Mechanism / Pathophysiology

**Causal chain.**
1. Biallelic truncating, or less often missense, variants in ZNF142 **lead to** loss of ZNF142 transcript through NMD (shown in patient cDNA, PMID 34531528, and by qPCR, PMID 40692464), or to structurally altered zinc fingers (missense variants; inferred from modeling, PMID 35616059).
2. Loss of the KRAB-C2H2 zinc-finger protein **results in** loss of its sequence-specific DNA binding and transcriptional regulation. This is inferred from protein domains: GO:0000981 (DNA-binding transcription factor activity, RNA polymerase II-specific), GO:0006355 (regulation of DNA-templated transcription), GO:0005634 (nucleus).
3. Loss of ZNF142 regulation **leads to** two downstream changes:
   - **3a. Gene expression in the brain:** reduced expression of *Taok1* in cortex and *Mllt6* in hippocampus. This was shown in mice: "expression of Taok1 in the cortex and of Mllt6 in the hippocampus was downregulated" (PMID 38296634).
   - **3b. DNA methylation:** a stable methylation change at a small number of regulatory loci. This was shown in human blood and fibroblasts (PMID 40410387). Whether it causes disease or is only a readout is unknown.
4. Reduced *TAOK1*/*MLLT6* (and possibly other targets) **is proposed to result in** abnormal neurodevelopment, affecting neurons, CL:0000540 (neuron), in UBERON:0000956 (cerebral cortex) and hippocampus. This is inferred: no direct rescue experiments have been reported. *TAOK1* is itself an NDD gene, but that link was not separately retrieved here.
5. Abnormal neurodevelopment **manifests as** ID, speech impairment, seizures, hyperkinetic movements and behavioural problems. In female mice it appeared as learning and memory deficits and hyperactivity.

   **Branch – sex dependence:** *Mllt6* is regulated by sex hormones, which the authors propose explains why females are more affected (PMID 38296634; hypothesis).

   **Branch – blood system:** mutant mice showed "lymphoid and haematopoietic depletion", mostly in females, involving CL:0000988 (hematopoietic cell) and CL:0000542 (lymphocyte). This has not been documented in patients.

**Other mechanism categories.**
- Metabolic, immune-inflammatory, or tissue-damage mechanisms: none reported.
- Single-cell, spatial, or CRISPR-screen data: none reported.
- Transcriptomics: bulk RNA-seq of mouse cortex and hippocampus only (PMID 38296634).

## 7. Anatomical Structures Affected

- **Primary:** UBERON:0001017 (central nervous system) and UBERON:0000955 (brain), including the cerebral cortex. Involvement of UBERON:0010011 (collection of basal ganglia) and UBERON:0002037 (cerebellum) is inferred from dystonia and ataxia, without imaging correlates.
- **Imaging:**
  - Most brain MRIs are normal. In Christensen 2022, nonspecific findings such as a thin corpus callosum and delayed myelination were seen in about 6 of 28 individuals imaged (summary-level).
  - Kaya 2024 noted "rarely reported brain MRI findings" (PMID 38655717).
- **Craniofacial:** mild dysmorphism.
- **Secondary (mouse only):** bone marrow and spleen.
- **Subcellular:** GO:0005634 (nucleus), inferred for a transcription factor.
- **Lateralization:** not applicable (generalized).

## 8. Temporal Development

- **Onset:** delay apparent in infancy; seizures start early.
- **Course:** chronic and lifelong, largely non-progressive.
  - Seizures may remit.
  - Movement disorders can emerge later; Erro 2023 described a focal head tremor that developed as the condition progressed.
- **Natural history:** no staging and no natural-history studies.
- **Critical period:** early childhood, for speech and developmental therapy (expert-opinion level).

## 9. Inheritance and Population

- **Inheritance:** autosomal recessive (LOVD; MedGen). Penetrance of biallelic LoF genotypes appears complete for neurodevelopmental features. Expressivity varies, even between monozygotic twins (PMID 40692464).
- **Number of patients:**
  - 35 by 2022 (PMID 35616059).
  - "reported in 39 patients to date" (Kaya 2024, PMID 38655717); one 2024 review counted 43.
  - Kaya et al. found "three different pathogenic ZNF142 variants" among 750 people in their in-house exome data, which suggests the disorder is underdiagnosed.
- **Prevalence and incidence:** not known.
- **Sex ratio:**
  - The first cohort was all female (7/7; PMID 31036918).
  - Christensen's new cohort had a female-to-male ratio of 3:2.
  - Males are definitely affected, for example the twin boys in PMID 40692464 and the boy in PMID 35618198.
  - The mouse model shows a phenotype only in females (PMID 38296634).
- **Populations:** families have been reported from Europe and North America (Khan; Christensen), Iran, Malaysia, Israel (Bedouin), Turkey (Kaya) and China. Consanguinity increases the chance of homozygosity. No founder variants have been established.
- **Not reported:** anticipation, germline mosaicism, and carrier frequency.

## 10. Diagnostics

- **Genetic testing:**
  - Exome sequencing (NCIT:C101295 (Whole Exome Sequencing)) or genome sequencing is the main diagnostic route. Every reported case was found this way.
  - Kaya 2024 recommends including ZNF142 on NGS panels for NDD, epilepsy and movement disorders (PMID 38655717).
  - Chromosomal microarray, karyotype and FISH do not detect this disorder, though SNP-array homozygosity or UPD2 findings can point to it.
- **Resolving VUS:**
  - The blood DNA methylation episignature (88 CpGs) can classify VUS; it was applied to 8 individuals carrying VUS (PMID 40410387).
  - RNA studies (cDNA or qPCR for NMD) support pathogenicity (PMIDs 34531528, 40692464).
- **Supporting tests:**
  - EEG may be normal or show background slowing (Christensen 2022, summary-level).
  - MRI is usually normal.
  - No biochemical biomarker is known.
- **Differential diagnosis:**
  - Other monogenic NDDs with speech impairment and epilepsy.
  - Dystonia-plus disorders, notably sepiapterin reductase deficiency. That condition "has significant clinical overlap" and responds to levodopa (PMID 38533443).
- **Screening:**
  - No newborn screening.
  - Cascade carrier testing is possible in families.

## 11. Outcome / Prognosis

- **Survival and mortality:** no data on life expectancy or mortality. No deaths are attributed to the disorder in the abstracts retrieved.
- **Morbidity:** lifelong ID and communication disability; epilepsy, sometimes with status epilepticus; behavioural problems.
- **Prognostic factors:** missense or NMD-escaping genotypes may predict a milder course, but this is unvalidated (PMID 35616059).
- **Prognostic biomarkers:** none known.

## 12. Treatment

There is no disease-specific therapy, and no clinical trials were identified.

- **Seizures:** antiseizure medications, NCIT:C264 (Anticonvulsant Agent). The literature I retrieved names no specific drugs or response rates. Stopping these drugs triggered seizures in some patients (Christensen 2022, summary-level).
- **Supportive and rehabilitative care:**
  - speech and language therapy (NCIT term not found; OLS returned only "Speech Therapist", NCIT:C19177);
  - NCIT:C15302 (Physical Therapy);
  - NCIT:C121351 (Occupational Therapy);
  - behavioural or ADHD management;
  - movement-disorder management.
- **Levodopa caution:** improvement on levodopa was reported in a patient with UPD2, but it was attributed to the coexisting SPR deficiency, not to ZNF142 (PMID 38533443). It is not evidence for treating NEDISHM.
- **Advanced therapies:** no gene, RNA or cell therapies exist. Pharmacogenomic considerations specific to this disorder are not known.

## 13. Prevention

- **Genetic counseling:** NCIT:C15240 (Genetic Counseling). Parents who are both carriers have a 25% recurrence risk in each pregnancy, as for any autosomal recessive condition.
- **Family planning:** carrier testing of relatives, plus prenatal or preimplantation testing once the familial variants are known. Counseling matters especially in consanguineous families.
- **Tertiary prevention:** seizure control and early developmental intervention.
- **Not applicable:** vaccines, environmental prevention, and prophylaxis.

## 14. Other Species / Natural Disease

- **Naturally occurring disease:** none found in OMIA or the literature searched.
- **Orthologs:** mouse *Zfp142* (MGI:1924514, NCBITaxon:10090 (Mus musculus)) and a zebrafish entry, ZFIN ZDB-GENE-080512-2 (NCBITaxon:7955 (Danio rerio)). I did not verify the zebrafish gene symbol or how closely it corresponds to human ZNF142.
- **Conservation:** not formally analysed in the sources retrieved.
- **Zoonotic potential:** not applicable.

## 15. Model Organisms

**Mouse knock-in (PMID 38296634).**
- **Construction:** a CRISPR/Cas9 truncating mutation in *Zfp142* (R1508\*), placed next to the position of the human mutation. MGI allele records: MGI:8314948 and MGI:8314949.
- **Phenotype:** "showed significant phenotype only in mutant females":
  - learning and memory deficits;
  - hyperactivity;
  - abnormal loss of fear of open spaces;
  - lymphoid and haematopoietic depletion.
- **Molecular findings:** *Taok1* reduced in cortex and *Mllt6* reduced in hippocampus.
- **How well it models the disease:** it reproduces cognitive and behavioural features and the female bias. It does not reproduce epilepsy or movement disorders in the abstract, and the blood phenotype has not been seen in patients.

**Human cell resources.** Patient fibroblasts and blood carry the methylation signature (PMID 40410387).

**Not reported:** zebrafish, *Drosophila* or iPSC models.

---

### Key references
- Khan K et al. *Genet Med* 2019. [PMID 31036918](https://pubmed.ncbi.nlm.nih.gov/31036918/)
- Kameyama S et al. *J Hum Genet* 2022. [PMID 34531528](https://pubmed.ncbi.nlm.nih.gov/34531528/)
- Christensen MB et al. *Clin Genet* 2022. [PMID 35616059](https://pubmed.ncbi.nlm.nih.gov/35616059/); [PMC9546172](https://pmc.ncbi.nlm.nih.gov/articles/PMC9546172/)
- Kamal N et al. *Eur J Med Genet* 2022. [PMID 35618198](https://pubmed.ncbi.nlm.nih.gov/35618198/)
- Mir A et al. *Mol Genet Genomic Med* 2023. [PMID 37496384](https://pubmed.ncbi.nlm.nih.gov/37496384/)
- Erro R et al. *Mov Disord Clin Pract* 2023. [PMID 38026511](https://pubmed.ncbi.nlm.nih.gov/38026511/)
- Proskorovski-Ohayon R et al. *J Med Genet* 2024. [PMID 38296634](https://pubmed.ncbi.nlm.nih.gov/38296634/)
- Kelkar J et al. *Glob Med Genet* 2024. [PMID 38533443](https://pubmed.ncbi.nlm.nih.gov/38533443/)
- Kaya D et al. *Am J Med Genet A* 2024. [PMID 38655717](https://pubmed.ncbi.nlm.nih.gov/38655717/)
- Hildonen M et al. *Eur J Hum Genet* 2025. [PMID 40410387](https://pubmed.ncbi.nlm.nih.gov/40410387/)
- Xu Y et al. *Zhonghua Er Ke Za Zhi* 2025. [PMID 40692464](https://pubmed.ncbi.nlm.nih.gov/40692464/)
- Databases: [NCBI Gene 7701](https://www.ncbi.nlm.nih.gov/gene/7701), [LOVD NEDISHM](https://databases.lovd.nl/shared/diseases/06485), [MedGen 1681181](https://ncbi.nlm.nih.gov/medgen/1681181), [MGI:1924514](https://www.informatics.jax.org/marker/MGI:1924514)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 14 |
| Resolved | 14 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 10 |
| Quoted claims found in source | 8 |
| Quoted claims **not** found in source | 2 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 14 |
| On topic | 14 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

1 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:35616059`: "a syndromic neurodevelopmental disorder with mild to moderate ID… early onset seizures, hypotonia, behavioral features, movement disorders, and facial dysmorphism"
  - closest text in source: "Clinical features of the 35 individuals suggest that biallelic ZNF142 variants lead to a syndromic neurodevelopmental disorder with mild to moderate ID, varying degrees of delay in language and gross motor development, early onset seizures, hypotonia, behavioral features, movement disorders, and facial dysmorphism"
- `DOI:10.1111/cge.14165` *(abstract only)*: "a syndromic neurodevelopmental disorder with mild to moderate ID… early onset seizures, hypotonia, behavioral features, movement disorders, and facial dysmorphism"
  - closest text in source: "Clinical features of the 35 individuals suggest that biallelic ZNF142 variants lead to a syndromic neurodevelopmental disorder with mild to moderate ID, varying degrees of delay in language and gross motor development, early onset seizures, hypotonia, behavioral features, movement disorders, and facial dysmorphism"

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1038/s41436-019-0523-0`: "seven affected females in four pedigrees with likely pathogenic variants in ZNF142"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 42 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 25 |
| Not in the configured ontologies | 4 |
| Terms whose name was checked | 12 |
| Terms named correctly | 12 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:618425` (1 mention)
- `MGI:1924514` (4 mentions)
- `MGI:8314948` (1 mention)
- `MGI:8314949` (1 mention)

### Terms the ontology service could not be reached for

24 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `MONDO:0032741` (2 mentions)
- `HP:0000750` (1 mention)
- `HP:0001344` (1 mention)
- `HP:0001263` (1 mention)
- `HP:0001270` (1 mention)
- `HP:0000729` (1 mention)
- `HP:0007018` (1 mention)
- `HP:0000718` (1 mention)
- `HP:0002487` (1 mention)
- `HP:0001337` (1 mention)
- `GO:0005634` (2 mentions)
- `UBERON:0000956` (1 mention)
- `CL:0000542` (1 mention)
- `UBERON:0000955` (1 mention)
- `UBERON:0010011` (1 mention)
- `UBERON:0002037` (1 mention)
- `NCIT:C101295` (1 mention)
- `NCIT:C264` (1 mention)
- `NCIT:C19177` (1 mention)
- `NCIT:C15302` (1 mention)
- `NCIT:C121351` (1 mention)
- `NCIT:C15240` (1 mention)
- `NCBITaxon:10090` (1 mention)
- `NCBITaxon:7955` (1 mention)

### Terms whose obsolescence could not be checked

4 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0002373` (1 mention)
- `HP:0001252` (1 mention)
- `HP:0001332` (1 mention)
- `UBERON:0001017` (1 mention)

13 of 42 terms resolved to a current term; the rest could not be looked up either way.