---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T08:33:34.903865'
end_time: '2026-12-24T08:43:10.432158'
duration_seconds: 575.53
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Intellectual Developmental Disorder, X-Linked, Syndromic, Pilorge
    Type
  mondo_id: MONDO:0024772
  category: Mendelian
  causal_genes: GLRA2
  omim_id: OMIM:301076
  synonyms: MRXSP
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
  web_search_requests: 5
  num_turns: 17
  total_cost_usd: 1.6261079449999998
  session_id: 27832ae4-d77a-47f9-b6da-38796bada4c2
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 66
  retrieval_calls: 64
  assistant_text_blocks: 11
citation_count: 0
reference_validation:
  total_references: 13
  verified: 12
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.077
  quotes_checked: 5
  quotes_valid: 3
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:26370147
  - PMID:40007572
  relevance_assessed: 12
  on_topic: 9
  unresolved_references:
  - DOI:10.3389/fnmol.2022.886729
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 39
  verified: 35
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  not_configured: 3
  not_configured_terms:
  - OMIM:301076
  - DOID:0070422
  - GARD:0025464
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Intellectual Developmental Disorder, X-Linked, Syndromic, Pilorge Type
- **MONDO ID:** MONDO:0024772 (if available)
- **Causal gene(s):** GLRA2
- **OMIM:** OMIM:301076
- **Synonyms:** MRXSP
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Intellectual Developmental Disorder, X-Linked, Syndromic, Pilorge Type** covering all of the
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

I'll research this disease systematically. Let me start by loading the search tools and running initial queries.

GLRA2 is indeed on the X chromosome (Xp22.2) in humans — the search's uncertainty was misplaced. Let me fetch the primary sources.

Now let me fetch the key primary sources in detail.

The fetch proxy blocked those. Let me use NCBI E-utilities and Europe PMC APIs, which are more reliable via curl.

Let me try PubMed and Europe PMC via the web-fetch agent (those hosts are usually accessible).

Europe PMC works. Let me pull the full text XML for the key papers via Europe PMC.

The subject table came from a model summary — I need the verbatim GLRA2 section to cite it reliably. Let me have the agent read the actual text.

The GLRA2 main text is not at offset 139914. It starts earlier, at about 39914, and I have now read it verbatim. Offsets 0 to 179,828 are verbatim in my reads. Text after 179,828 (including Table 2 and any figure legends) is still summary-only or unread. Quotes are kept under 125 characters because the source is non-preapproved.

## 1. Subjects: nomenclature, sex, inheritance (verbatim case histories, STAR Methods)

Subjects 1 to 8 are female and 9 to 13 are male. All female variants are de novo. The case histories give:

| Subj | Sex | Variant as written | Inheritance as written |
|---|---|---|---|
| 1 | F | c.887C>T, p.Thr296Met | "de novo, heterozygous variant of unknown clinical significance" |
| 2 | F | c.887C>T, p.Thr296Met | "de novo, heterozygous variant of unknown clinical significance" |
| 3 | F | c.887C>T, p.Thr296Met | "de novo heterozygous variant"; also CACNA1B c.5381C>T, p.Thr1794Met |
| 4 | F | c.887C>T, p.Thr296Met | "de novo heterozygous variant" |
| 5 | F | c.887C>T, p.Thr296Met | "de novo, heterozygous variant of unknown clinical significance" |
| 6 | F | c.887C>T, p. Thr296Met (NM_002063.4) | "de novo missense variant" |
| 7 | F | c.140T>C, p.Phe47Ser | "de novo heterozygous variant" |
| 8 | F | c.777C>G, p.Ile259Met | "de novo heterozygous variant" |
| 9 | M | c.754C>T, p.Arg252Cys | "rare variant ... which was inherited from mother" |
| 10 | M | c.862G>A, p.Ala288Thr | "maternally inherited variant" |
| 11 | M | c.1186C>A, p.Pro396Thr | "maternally inherited variant" |
| 12 | M | c.1199C>T, p.Pro400Leu | "maternally inherited variant" |
| 13 | M | c.1334G>A, p.Arg445Gln | "maternally inherited hemizygous missense variant" |

All 13 nomenclatures, sexes, and inheritance statements match the table I gave earlier. Two earlier statements need correcting (see section 5).

## 2. Cohort-wide phenotype counts (verbatim, Results, paragraph P25)

- "We identified rare GLRA2 variants in 13 unrelated subjects with or without autistic features."
- "4/13 subjects have microcephaly, 6/13 subjects have a history of epilepsy, and 10/13 subjects have ocular manifestations, including congenital nystagmus that improved with age in three of the cases."
- "Four of the five male subjects had diagnosed or suspected ASD."
- Developmental delay: "developmental and cognitive delay of variable severity" (no count given).
- Hypotonia, intellectual disability, and speech/language have no cohort counts. Hypotonia is reported only for subject 9, and intellectual disability and speech only per subject.
- P24 says GLRA2 causes "a neurodevelopmental syndrome with developmental delay (DD), intellectual disability (ID), ASD, and epilepsy."

## 3. Drosophila functional results (verbatim, Results, paragraphs P24 to P27)

- **N136S, LoF.** The paper says "acts as a LoF allele based on overexpression studies." The humanized flies "loses the toxic effect on copulation caused by expression of the humanized reference protein." In Figure 4B, N136S is annotated LoF under ubiquitous overexpression.
- **R252C (subject 9), LoF.** Ubiquitous overexpression shows "GLRA2 R252C behaves as a LoF allele." With Rh1-GAL4 ERG, both R252C and N136S show "a decrease in amplitude of OFF transients," read as decreased synaptic transmission.
- **T296M, GoF.** Ubiquitous overexpression "did not distinguish" T296M from reference. With pnr-GAL4, T296M "causes lethality when expressed at high levels." At lower expression it produces melanized thoracic nodules, "a phenotype that we never observe when the reference or other GLRA2 variants are overexpressed."
- **T296M ERG (nSyb-GAL4).** "a significant increase in amplitudes of 'OFF' transients with GLRA2 T296M." The text says this "supports the finding in the notum that p.T296M behaves as a GoF allele."
- Rh1-GAL4 showed no difference between T296M and reference.
- Other variants (F47S, I259M, A288T, P396T, P400L, R445Q) have no fly functional data in the verbatim text.
- Methods: ERG on nSyb-GAL4 and Rh1-GAL4 at 5 days post-eclosion, 4 to 10 flies per genotype, repeated at least 3 times per fly.

## 4. Mechanism statements (verbatim, Discussion P33)

- "The X-linked status of GLRA2 may mean that variants causing reduced GLRA2 activity lead to disease in males but can be tolerated in heterozygous females."
- "This is supported by asymptomatic mothers of male probands who had maternally inherited alleles (subjects 9–11 and 13)."
- "GoF variants in this channel could be overrepresented in females since hyperactivation of this channel may cause neurological defects."
- On nodules: "indicative of an innate immune response," "potentially as a result of leaky ion channel function."
- The summary sentence is: "a recurrent missense DNM in females acts as a GoF allele, whereas rare variants found in male subjects behave as LoF alleles."

## 5. Discrepancies with my earlier report

1. **Wrong offset.** My earlier claim that the GLRA2 text sat at 139914 and was unread was wrong. The model summary I relied on for the 39914 to 139914 range was accurate in substance, but it was not verbatim. The second summary, which said the GLRA2 main text was absent, was also wrong.
2. **Subject 12's mother.** I wrote that she was "mildly affected" with learning problems. The paper says "The five male subjects had inherited GLRA2 variants from unaffected mothers," and then "The mother of subject 12 has a history of learning problems." The mother's status is therefore ambiguous. Both phrases are verbatim.
3. **"Developmental delay present in all subjects."** I wrote this as a count, but the paper gives no count for developmental delay. It says only "developmental and cognitive delay of variable severity."
4. **Autism count.** I counted ASD only in males (4 of 5). Subject 2 is female with ASD according to her case history, and the paper's cohort sentence counts only males.
5. **PMIDs.** I said the excerpt contained no PMIDs. The reference list does contain PMIDs (for example, Adzhubei 2010 is PMID 20354512). The paper's own PMID (35294868) was correct.
6. **Melanized nodules.** I wrote "may reflect an innate immune response." The paper says "indicative of," which is stronger.
7. **Additional findings not in my earlier report.** The paper says R252C behaves as LoF under ubiquitous overexpression (Figure 5B), and that N136S is one of only two variants (with KCND3 R86P) detected as LoF in both the rescue and overexpression screens. Subject 9's mother had 82% skewed X-inactivation, and subject 12's mother had 60:40.

Not verified verbatim: Table 2, the Figure 5 legend, and the Table 1 "P.N136S" row that the earlier summary described. These sit in the summary-only range beyond 179,828. The GLRA2 text I read verbatim covers the subjects, the cohort counts, the Drosophila results, and the mechanism statements in full.

I have verbatim-confirmed clinical and functional data. Let me confirm the key ontology IDs via the EBI OLS API before writing.

Let me confirm a few remaining IDs (MONDO, NCBITaxon for model organisms, GO glycine channel, NCIT treatment terms).

I now have sufficient verbatim-confirmed data from the primary literature and ontology services. Writing the report.

---

# Research Report: Intellectual Developmental Disorder, X-Linked, Syndromic, Pilorge Type (MRXSP)

**Causal gene: `GLRA2` (`HGNC:4327`), encoding the glycine receptor α2 subunit.** This report concerns the disorder catalogued as `MONDO:0024772` (intellectual developmental disorder, X-linked, syndromic, Pilorge type) / `OMIM:301076`, which is caused by variants in *GLRA2* on chromosome Xp22.2. This is distinct from the many similarly-named "syndromic X-linked intellectual developmental disorder" serial entries that involve other genes; all content below is anchored to *GLRA2* and the identifiers given.

**Interpretation note:** The disease name ("Pilorge type") honors Marion Pilorge, first author of the 2016 *Molecular Psychiatry* paper that first implicated *GLRA2* in autism (PMID 26370147). The disease entity *as a syndromic multi-feature disorder* was delineated by Marcogliese et al. in *Cell Reports* 2022 (PMID 35294868), which is the single most important clinical source and the basis for the OMIM entry. I have treated these two papers, plus the Chen et al. 2022 functional study (PMID 35571374) and the Fraser & Harvey 2025 review (PMID 40007572), as the primary evidence base. OMIM, humandiseasegenes.nl, GeneReviews, and Orphanet full pages were not directly retrievable in this session (bot/proxy blocks); where I rely on secondary descriptions I say so.

**Evidence-source legend:** [HUMAN] = human clinical/genetic; [FLY]/[FISH]/[MOUSE] = model organism; [IN VITRO] = cell/electrophysiology; [COMP] = computational/bioinformatic.

---

## 1. Disease Information

**Overview.** MRXSP is a rare Mendelian neurodevelopmental disorder caused by variants in *GLRA2*, the gene for the α2 subunit of the inhibitory glycine receptor (GlyR). The clinical core is **global developmental delay, variably impaired intellectual development, and speech delay**, frequently with **autistic features, epilepsy, ocular abnormalities (notably congenital nystagmus), and microcephaly** (PMID 35294868, *Cell Reports* 2022; PMID 40007572, *Front Mol Neurosci* 2025). Marcogliese et al. describe it verbatim as "a neurodevelopmental syndrome with developmental delay (DD), intellectual disability (ID), ASD, and epilepsy" (PMID 35294868).

**Key identifiers.**
- MONDO: `MONDO:0024772` — label "intellectual developmental disorder, X-linked, syndromic, Pilorge type" (confirmed via EBI OLS; the MONDO record cross-references OMIM:301076, DOID:0070422, GARD:0025464).
- OMIM: `OMIM:301076` (phenotype).
- Disease Ontology: `DOID:0070422`.
- GARD: `GARD:0025464` (from MONDO xrefs).
- Gene: `HGNC:4327` / NCBI Gene 2742 / Ensembl ENSG00000101958 (GLRA2).
- ICD-10 / ICD-11 / MeSH disease-specific codes: **No dedicated code confirmed in this session.** MeSH terms attached to the primary paper's record are *Receptors, Glycine*; *Autism Spectrum Disorder*; *Neurodevelopmental Disorders* (Europe PMC metadata, PMID 35294868). Orphanet: a dedicated Orphanet entry was **not confirmed** in this session.

**Synonyms / alternative names.** MRXSP; "Intellectual developmental disorder, X-linked, syndromic, Pilorge type." In the research literature the gene-level concept also appears as "GLRA2-related neurodevelopmental disorder" and, in early work, as part of "glycinergic signaling in autism" (PMID 26370147). `MONDO:0024772` lists the synonym "MRXSP."

**Data derivation.** Disease-level knowledge derives almost entirely from **aggregated small-cohort case series** collected through international data-sharing (GeneMatcher-style matchmaking), combined with model-organism and in-vitro functional studies — not from large EHR or registry datasets. The defining cohort is 13 unrelated individuals (PMID 35294868) [HUMAN].

---

## 2. Etiology

**Disease causal factors.** MRXSP is a **monogenic (Mendelian), genetic** disorder. The cause is a pathogenic or likely-pathogenic sequence variant (or microdeletion) in *GLRA2* on Xp22.2 (PMID 35294868; PMID 26370147). There is **no established environmental, infectious, or mechanical cause**.

**Genetic risk factors.**
- *Causal variants:* Missense variants in *GLRA2* (see §4) and, in the earliest report, a terminal microdeletion (Δex8–9) (PMID 26370147) [HUMAN].
- *X-linkage as a modifier of risk expression:* Because *GLRA2* is X-linked, the paper proposes that loss-of-function alleles "lead to disease in males but can be tolerated in heterozygous females" (verbatim, PMID 35294868). X-inactivation status is therefore a determinant of female expression — subject 9's mother showed 82% skewed X-inactivation; subject 12's mother 60:40 (PMID 35294868) [HUMAN].

**Environmental / lifestyle risk factors.** **None identified.** No toxin, occupational, dietary, or lifestyle risk factor has been associated. Sex is a relevant demographic modifier of phenotype (see §9), but not a conventional "exposure."

**Protective factors (genetic or environmental).** **None characterized.** In females, a *favorably skewed X-inactivation* silencing the mutant allele is a plausible protective mechanism for loss-of-function alleles (inference from the X-linkage argument in PMID 35294868), but this is hypothesized, not demonstrated protective data.

**Gene–environment interactions.** **No specific GxE interactions reported** for MRXSP. The only "interaction" documented is the gene-dosage/X-inactivation interplay above, which is gene-intrinsic rather than environmental.

---

## 3. Phenotypes

All frequencies below are from the defining cohort of 13 individuals unless stated (PMID 35294868) [HUMAN]. Verbatim cohort statement: *"4/13 subjects have microcephaly, 6/13 subjects have a history of epilepsy, and 10/13 subjects have ocular manifestations, including congenital nystagmus that improved with age in three of the cases"* (PMID 35294868). Onset is **congenital to infantile/early-childhood**; course is generally **non-progressive/static** for the developmental features (with epilepsy variably active), though formal natural-history data are lacking.

| Phenotype | Type | Frequency (n=13) | Onset / course notes | HPO term |
|---|---|---|---|---|
| Developmental & cognitive delay | clinical sign / developmental | "variable severity," present across the cohort (no exact count given) | Congenital/infantile; static | `HP:0001263` (Global developmental delay) |
| Intellectual disability | cognitive | Reported per-subject (no cohort count) | Childhood, lifelong | `HP:0001249` (Intellectual disability) |
| Epilepsy / seizures (incl. myoclonic, atonic, infantile spasms/West syndrome) | clinical sign | 6/13 (46%) | Often infantile onset | `HP:0001250` (Seizure); `HP:0012469` (Infantile spasms) |
| Ocular manifestations (congenital nystagmus, strabismus, ptosis, oculomotor apraxia, opsoclonus-like movements, myopia) | physical sign | 10/13 (77%); nystagmus improved with age in 3 | Congenital | `HP:0000639` (Nystagmus); `HP:0000486` (Strabismus) |
| Autism / autistic features | behavioral | 4/5 males diagnosed/suspected; ≥1 female (subject 2) | Early childhood | `HP:0000729` (Autistic behavior) |
| Microcephaly | physical sign | 4/13 (31%) | Congenital/postnatal | `HP:0000252` (Microcephaly) |
| Speech / language impairment (non-verbal to expressive language disorder) | clinical sign | Per-subject; several non-verbal | Childhood | `HP:0000750` (Delayed speech and language development) |
| Hypotonia | clinical sign | Reported for subject 9 only | Infantile | `HP:0001252` (Hypotonia) |
| Behavioral: hyperactivity, inattention, sleep disturbance | behavioral | Per-subject (e.g., subjects 7, 2, 8) | Childhood | (hyperactivity/attention/sleep HPO terms not individually looked up this session) |
| Ataxic / abnormal gait | clinical sign | Subject 3 | Childhood | (not looked up this session) |
| Craniofacial dysmorphism | physical sign | Subject 9 | Congenital | (not looked up this session) |

**Severity spectrum.** Highly variable — from mild learning disability with only an abnormal EEG (subject 8) to severe DD with intractable epilepsy and early death (subject 4 died at 7 months, reported in the context of COVID-19 complications) (PMID 35294868) [HUMAN]. The 2025 review summarizes the human spectrum as "ASD, developmental delay... and/or intellectual disability, often accompanied by microcephaly, language delay and epilepsy" (paraphrase, PMID 40007572).

**Quality-of-life impact.** No disease-specific QoL instrument (EQ-5D, SF-36, PROMIS) data exist for MRXSP. Functional impact is inferred from phenotype severity: non-verbal status, intractable epilepsy, and intellectual disability imply substantial lifelong dependence in the more severe cases, while milder cases (learning disability only) have limited impact. **No quantitative QoL data available.**

---

## 4. Genetic / Molecular Information

**Causal gene.** *GLRA2* (glycine receptor alpha 2; `HGNC:4327`; NCBI Gene 2742; Ensembl ENSG00000101958), Xp22.2, 13 exons, RefSeq transcript NM_002063.4 used in variant reporting (PMID 35294868). Encodes the GlyR α2 subunit (UniProt protein; subunit of a pentameric ligand-gated chloride channel).

**Pathogenic variants (the 13-subject cohort, NM_002063.4; PMID 35294868) [HUMAN]:**

| Subject(s) | Sex | cDNA | Protein | Inheritance | Functional class (where tested) |
|---|---|---|---|---|---|
| 1–6 (recurrent) | F | c.887C>T | p.Thr296Met (p.T296M) | **De novo**, heterozygous | **Gain-of-function** [FLY] |
| 7 | F | c.140T>C | p.Phe47Ser (p.F47S) | De novo | not tested in fly |
| 8 | F | c.777C>G | p.Ile259Met (p.I259M) | De novo | not tested in fly |
| 9 | M | c.754C>T | p.Arg252Cys (p.R252C) | Maternal | **Loss-of-function** [FLY] |
| 10 | M | c.862G>A | p.Ala288Thr (p.A288T) | Maternal | not tested in fly |
| 11 | M | c.1186C>A | p.Pro396Thr (p.P396T) | Maternal | not tested in fly |
| 12 | M | c.1199C>T | p.Pro400Leu (p.P400L) | Maternal | not tested in fly |
| 13 | M | c.1334G>A | p.Arg445Gln (p.R445Q) | Maternal, hemizygous | not tested in fly |

Additional historical variants: **p.Asn136Ser (p.N136S)** — de novo, in a boy with ASD; LoF (PMID 26370147; also re-tested as LoF in fly, PMID 35294868). **p.Arg153Gln (p.R153Q)** — de novo missense in ASD male; impaired surface expression and markedly reduced glycine sensitivity (PMID 26370147) [IN VITRO]. **GLRA2 Δex8–9** microdeletion removing the terminal exons — protein fails to reach the membrane (PMID 26370147) [IN VITRO].

Variants from functional-mechanism literature (Chen et al. 2022, PMID 35571374) [IN VITRO/COMP]: **p.V-22L** (signal-peptide region; partial LoF — altered predicted signal-peptide cleavage, reduced surface expression); **p.N38K** (reduced surface expression, reduced glycine affinity, reduced IPSC magnitude); **p.K213E** (gain-of-function — slightly reduced surface expression but larger IPSCs with faster rise/decay); **p.T269M** (altered function — high glycine sensitivity with substantial leak current). The review also cites extracellular LoF variants **p.N109S** and **p.R126Q**, and an intracellular M3–M4 gain-of-function variant **p.R323L** (PMID 35571374).

**Variant classification (ACMG/AMP).** The cohort variants were reported largely as de novo (females) VUS→likely-pathogenic; e.g., a ClinVar record classifies **p.Arg445Gln as likely pathogenic** citing this cohort (ClinVar, RCV001813920; note a cDNA transcription discrepancy c.1134G>A vs the paper's c.1334G>A — apparent ClinVar typo). Recurrence of de novo p.T296M in multiple unrelated females and absence from gnomAD are strong pathogenicity criteria (PMID 35294868).

**Variant type/class.** Predominantly **missense**; plus one **structural microdeletion** (Δex8–9). No canonical frameshift/nonsense hotspot reported.

**Allele frequency.** p.T296M is reported **absent from gnomAD** (PMID 35294868); it had also been seen once in the DDD study (2017). Other cohort variants are rare/private. (Exact gnomAD counts per variant were not independently retrieved.)

**Somatic vs germline.** All reported variants are **germline** (de novo or maternally transmitted). No somatic/cancer involvement — *GLRA2* is not a cancer driver in this context.

**Functional consequences — a key feature of this disease.** *GLRA2* variants can produce **loss-of-function, gain-of-function, or altered function**, and this heterogeneity maps onto the sex-biased inheritance (verbatim summary, PMID 35294868: *"a recurrent missense DNM in females acts as a GoF allele, whereas rare variants found in male subjects behave as LoF alleles"*). Chen et al. conclude missense variants "can result in a loss, gain or alteration of GlyR α2 function," proposing this underlies clinical heterogeneity (PMID 35571374).

**Modifier genes.** None established. Note subject 3 also carried a *CACNA1B* VUS (c.5381C>T, p.Thr1794Met) and subject 2 the context of sleep disturbance — but no *GLRA2* modifier gene is defined (PMID 35294868).

**Epigenetic information.** The relevant epigenetic factor is **X-chromosome inactivation** governing female expression (skewing data above). No DNA-methylation episignature or histone-modification signature has been reported for *GLRA2*/MRXSP.

**Chromosomal abnormalities.** The GLRA2 Δex8–9 terminal microdeletion is the only sub-gene structural lesion reported (PMID 26370147). No recurrent large cytogenetic rearrangement defines the disorder.

**Suggested terms:** `HGNC:4327` (GLRA2); molecular function `GO:0022852` (glycine-gated chloride ion channel activity).

---

## 5. Environmental Information

- **Environmental factors:** **None identified.** No toxin, radiation, or pollution association.
- **Lifestyle factors:** **None identified / not applicable** (congenital genetic disorder).
- **Infectious agents:** **None / not applicable.** (Note: subject 4's death was reported in the context of COVID-19 complications, but SARS-CoV-2 is not a cause or trigger of the disorder; PMID 35294868.)

---

## 6. Mechanism / Pathophysiology

### Ordered causal chain (initiating lesion → clinical manifestation)

**Branch A — Loss-of-function alleles (chiefly affected males; e.g., p.R252C, p.N136S, Δex8–9, p.N109S, p.R126Q):**
1. A LoF *GLRA2* variant (reduced surface expression, reduced glycine sensitivity, or failure to traffic to the membrane) **leads to** reduced functional GlyR α2 at the cell surface (demonstrated in vitro and in fly: *"behaves as a LoF allele"*; PMID 26370147; PMID 35294868) [IN VITRO/FLY].
2. Reduced GlyR α2 chloride-channel activity **results in** deficient glycinergic (and, developmentally, excitatory-acting GlyR) signaling.
3. During corticogenesis this **leads to** impaired cortical interneuron migration and reduced basal (intermediate) progenitor generation (shown in *Glra2* knockout mice) (PMID 40007572) [MOUSE].
4. Reduced basal progenitors **result in** fewer cortical projection neurons → **microcephaly and abnormal neuronal morphology** at birth (PMID 40007572) [MOUSE].
5. Disrupted inhibitory/excitatory balance and synaptic plasticity (impaired prefrontal long-term potentiation; object-recognition memory deficits in KO mice) **lead to** developmental delay, intellectual disability, autistic behavior, and seizure susceptibility (PMID 26370147; PMID 40007572) [MOUSE].

**Branch B — Gain-of-function / altered-function alleles (chiefly de novo in females; e.g., p.T296M, p.K213E, p.T269M, p.R323L):**
1. A GoF variant **leads to** enhanced glycinergic signaling — larger/faster inhibitory postsynaptic currents (p.K213E), increased ERG "OFF"-transient amplitude in fly neurons (p.T296M), or a tonic **leak current** from a constitutively/hypersensitively open channel (p.T269M) (PMID 35294868; PMID 35571374) [FLY/IN VITRO].
2. Channel hyperactivation / aberrant chloride flux **results in** disturbed neuronal excitability and, in the fly notum overexpression model, overt toxicity (lethality; melanized thoracic nodules interpreted as an innate-immune response to "leaky ion channel function") (PMID 35294868) [FLY].
3. This **leads to** the neurodevelopmental phenotype; the X-linkage argument holds that GoF may be "overrepresented in females since hyperactivation of this channel may cause neurological defects" (verbatim, PMID 35294868).

*Upstream vs downstream:* the *GLRA2* variant and its channel-level consequence are **upstream**; interneuron migration/progenitor homeostasis defects are **intermediate (developmental)**; cortical hypoplasia, altered synaptic plasticity, seizures, and cognitive/behavioral phenotypes are **downstream**.

### Checklist detail
- **Molecular pathways:** Inhibitory **glycinergic neurotransmission** via pentameric ligand-gated chloride channels (GlyR). In immature cortex GlyR signaling is depolarizing/trophic and contributes to neurogenesis and migration (PMID 40007572). (Not a classical Wnt/MAPK/mTOR disorder.)
- **Cellular processes:** Cortical **interneuron migration**, **progenitor (basal/intermediate progenitor) homeostasis and neurogenesis**, synaptic plasticity (LTP) (PMID 40007572; PMID 26370147). Suggested GO: `GO:1904936` (interneuron migration); `GO:0048699` (generation of neurons); `GO:0021895` (cerebral cortex neuron differentiation); `GO:1900271` (regulation of long-term synaptic potentiation); `GO:0060080` (inhibitory postsynaptic potential).
- **Protein dysfunction:** Mislocalization/failed trafficking (Δex8–9; p.V-22L signal-peptide variant), reduced glycine sensitivity (LoF), or increased sensitivity/leak (GoF) of the GlyR α2 subunit (PMID 26370147; PMID 35571374).
- **Metabolic changes:** None specific (not a metabolic disorder).
- **Immune involvement:** Only an *inferred* innate-immune response in the fly model (melanized nodules from leaky channel), not human immune pathology (PMID 35294868).
- **Tissue damage mechanisms:** Developmental (hypoplastic cortex), not degenerative/ischemic/fibrotic.
- **Biochemical abnormality:** **Ion-channel (chloride) dysfunction** — the core defect. Suggested GO: `GO:0022852` (glycine-gated chloride ion channel activity); `GO:1902476` (chloride transmembrane transport). CHEBI: `CHEBI:15428` (glycine); `CHEBI:17996` (chloride).
- **Epigenetic:** X-inactivation (see §4).
- **Molecular profiling (transcriptomics/proteomics/metabolomics/lipidomics):** **No disease-specific omics datasets** identified for MRXSP.
- **Advanced technologies:** Functional genomics via **Drosophila humanization/overexpression screen** (PMID 35294868) and **zebrafish knockdown with rescue** (PMID 26370147). No single-cell/spatial human datasets specific to this disorder were found.

**Cell types / anatomy suggested:** `CL:0000099` (interneuron); `CL:0011005` (GABAergic interneuron); `UBERON:0000956` (cerebral cortex).

---

## 7. Anatomical Structures Affected

- **Organ level:** **Brain** is the primary affected organ; the **central nervous system** is the body system involved. Secondary: **eyes / oculomotor system** (nystagmus, strabismus, ptosis, oculomotor apraxia — 10/13) (PMID 35294868). `UBERON:0000955` (brain) — *not independently looked up this session*; confirmed term `UBERON:0000956` (cerebral cortex).
- **Tissue/cell level:** **Cortical neurons** and especially **cortical interneurons**; **basal/intermediate progenitors** (reduced generation) (PMID 40007572). Suggested: `CL:0000099` (interneuron), `CL:0011005` (GABAergic interneuron).
- **Subcellular level:** **Postsynaptic membrane** / plasma membrane where GlyR localizes; the **secretory/trafficking pathway** is implicated where variants impair surface delivery (PMID 26370147; PMID 35571374). Suggested GO cellular component: `GO:0045211` (postsynaptic membrane).
- **Localization:** Prefrontal cortex specifically implicated for LTP/memory deficits (mouse) (PMID 26370147). **Bilateral** CNS involvement (microcephaly is a global brain finding); ocular findings typically bilateral (nystagmus). `UBERON:0000956` (cerebral cortex).

---

## 8. Temporal Development

- **Onset:** **Congenital / infantile.** Developmental delay and ocular signs (congenital nystagmus) are evident from infancy; seizures (including infantile spasms/West syndrome) present in infancy to early childhood (PMID 35294868) [HUMAN]. Onset pattern is **insidious/developmental** rather than acute.
- **Progression:** Developmental features are generally **static/non-progressive**; nystagmus **improved with age in 3 cases** (PMID 35294868). Epilepsy severity ranges from a single abnormal EEG without clinical seizures (subject 8) to **intractable epilepsy** (subject 13). Disease is **chronic/lifelong**.
- **Stages:** No formal staging system exists.
- **Patterns / critical periods:** The mechanistically critical window is **corticogenesis** (interneuron migration, progenitor homeostasis) — a prenatal developmental window (inference from mouse data, PMID 40007572). No remission pattern described; one early death reported (subject 4, at 7 months) (PMID 35294868).

---

## 9. Inheritance and Population

- **Epidemiology:** **Prevalence and incidence unknown.** The disorder was delineated only in 2022 from 13 individuals; it is ultra-rare. No registry-based rate exists. OMIM/secondary sources state prevalence is unknown because the disorder was recently identified.
- **Inheritance pattern:** **X-linked** (`HP:0001417`, X-linked inheritance). Distinctive two-mode pattern: in **females, de novo heterozygous** (often gain/altered-function, e.g., recurrent p.T296M); in **males, maternally inherited hemizygous** (often loss-of-function), frequently from **unaffected/mildly affected mothers** (PMID 35294868) [HUMAN].
- **Penetrance / expressivity:** **Highly variable expressivity**; incomplete penetrance in carrier females (unaffected transmitting mothers). Verbatim: *"The five male subjects had inherited GLRA2 variants from unaffected mothers"* (one mother, subject 12's, had "a history of learning problems") (PMID 35294868).
- **Genetic anticipation:** Not applicable (not a repeat-expansion disorder).
- **Germline mosaicism:** Not specifically reported.
- **Founder effects / geographic variant distribution:** None reported; p.T296M recurrence reflects a **mutational hotspot / recurrent de novo event**, not a founder haplotype.
- **Consanguinity:** Not relevant (X-linked dominant de novo and X-linked recessive mechanisms, not autosomal recessive).
- **Carrier frequency:** Unknown; individual causal variants are absent or ultra-rare in gnomAD (p.T296M absent).
- **Population demographics:** No ethnic predilection reported (cohort assembled internationally). 
- **Sex ratio:** Both sexes affected; in the defining cohort **8 females : 5 males**, but with *different* molecular mechanisms by sex (see above) (PMID 35294868). ASD was more prominent in males (4/5) (PMID 35294868).
- **Age distribution:** Pediatric-onset; affected individuals identified in childhood.

---

## 10. Diagnostics

- **Clinical/laboratory tests:** No specific blood/urine biomarker or enzyme assay. **EEG** is important given epilepsy (abnormal EEG even without clinical seizures — subject 8) (PMID 35294868) [HUMAN]. **Brain MRI** is used (microcephaly assessment); ophthalmologic exam documents nystagmus/strabismus/oculomotor abnormalities.
- **Biomarkers:** No validated molecular/circulating biomarker. Diagnosis is **genetic**.
- **Genetic testing (the diagnostic cornerstone):**
  - **Exome (WES) / genome (WGS) sequencing** with trio analysis is the principal route — the cohort was identified through exome/genome sequencing and matchmaking (PMID 35294868). Trio testing distinguishes de novo (female) from maternally inherited (male) alleles — critical for interpretation.
  - ***GLRA2* single-gene / epilepsy-ID gene panels:** *GLRA2* is curated on neurodevelopmental/genetic-epilepsy gene panels (Genomics England PanelApp lists GLRA2 as high-evidence "green" for this phenotype).
  - **Chromosomal microarray (CMA):** detects the Δex8–9 microdeletion class (PMID 26370147).
  - **X-inactivation studies** in carrier females help interpret phenotype (skewing data, PMID 35294868).
  - Karyotype/FISH/mtDNA/repeat-expansion testing: **not indicated** for this disorder.
- **Omics diagnostics:** None in clinical use.
- **Clinical criteria:** No consensus diagnostic criteria; diagnosis = compatible neurodevelopmental phenotype + pathogenic *GLRA2* variant.
- **Differential diagnosis:** Other genetic causes of syndromic X-linked ID, infantile epileptic encephalopathies / West syndrome of other etiologies, other GlyR-related conditions (note *GLRA1*/*GLRB* cause **hyperekplexia**, a distinct phenotype), and congenital nystagmus of other causes. *GLRA2* is distinguished by the molecular finding plus the nystagmus-prominent, sex-dimorphic pattern.
- **Screening:** No population newborn or carrier screening program exists; **cascade testing** of relatives (especially to identify carrier females) is appropriate once a familial variant is known.

---

## 11. Outcome / Prognosis

- **Survival/mortality:** No systematic survival data. The disorder is **not intrinsically lethal**, but one of 13 individuals died in infancy (subject 4, at 7 months, severe phenotype with infantile spasms, reported amid COVID-19 complications) (PMID 35294868). Severe early-onset epileptic encephalopathy forms carry higher risk.
- **Morbidity/function:** Substantial in severe cases — **intellectual disability, non-verbal status, intractable epilepsy**; mild in others (isolated learning disability). Lifelong disability in moderate–severe cases.
- **Quality-of-life measures:** No disease-specific data.
- **Complications:** Epilepsy (including drug-resistant), feeding/sleep disturbance, visual dysfunction from oculomotor abnormalities; obstructive sleep apnea in one case (subject 9) (PMID 35294868).
- **Recovery potential:** Developmental deficits are static/lifelong; some improvement in specific signs (nystagmus improved with age in 3) (PMID 35294868).
- **Prognostic factors:** Severity appears to track with **variant functional class and sex** (severe epileptic encephalopathy in some de novo female GoF p.T296M carriers; variable male LoF), epilepsy onset/control, and degree of microcephaly — but with a cohort of 13 these are **associations, not validated prognostic models**. No prognostic biomarker established.

---

## 12. Treatment

**There is no disease-specific or disease-modifying therapy.** Management is **symptomatic and supportive** (`NCIT:C15747`, Supportive Care).

- **Pharmacotherapy:** **Anti-seizure medications** for epilepsy, chosen per seizure type (including infantile spasms/West syndrome management). No *GLRA2*-specific drug is established; drug choice follows general pediatric epilepsy practice. (I did not confirm an NCIT class term for "antiepileptic agent"; specific agents such as perampanel exist as `NCIT:C75029` but no agent is validated specifically for MRXSP.)
- **Pharmacogenomics:** None established for *GLRA2*.
- **Advanced therapeutics (gene/cell/RNA/targeted/immuno):** **None approved or in trials.** The 2025 review explicitly notes the field's gaps — limited functional validation of variants, **no gain-of-function mouse model**, and little knowledge of GlyR α2 interacting proteins — while "discussing routes toward personalized treatment" as a future prospect (paraphrase, PMID 40007572). A mechanistic implication is that LoF vs GoF alleles might eventually warrant opposite pharmacologic strategies (GlyR potentiation vs inhibition), but this is **conceptual**, not clinical.
- **Surgical/interventional:** None specific; epilepsy surgery only in the general sense for refractory epilepsy.
- **Supportive & rehabilitative:** **Physical therapy** (`NCIT:C15302`, Physical Therapy), **occupational therapy**, **speech-language therapy** (closest confirmed NCIT: `NCIT:C159273`, Speech Language Therapy; `NCIT:C19177` is "Speech Therapist"), developmental/educational support, ophthalmologic management, sleep management.
- **Experimental treatments / trials:** **No registered trials identified** for MRXSP.
- **Treatment outcomes / adverse events / algorithms / combination / personalized:** No disease-specific data; care follows general neurodevelopmental-disorder and epilepsy guidelines.

---

## 13. Prevention

- **Primary prevention:** None possible for de novo events. For families with a known maternally transmitted variant, **genetic counseling** and reproductive options (prenatal diagnosis, preimplantation genetic testing) apply.
- **Secondary prevention / early detection:** Early developmental surveillance, EEG, and early intervention therapies in known-variant families.
- **Immunization:** Not applicable.
- **Genetic screening:** **Cascade/carrier testing** of at-risk female relatives; prenatal/PGT once a familial variant is identified. No population screening.
- **Risk stratification:** Family-based, via the known variant and (for females) X-inactivation considerations.
- **Behavioral/public-health/environmental/prophylaxis:** Not applicable (no environmental contribution).
- **Counseling:** **Genetic counseling is central** — explaining the sex-dimorphic inheritance (de novo in affected females vs maternal transmission in affected males, with often-unaffected carrier mothers and variable penetrance) (PMID 35294868).

---

## 14. Other Species / Natural Disease

- **Taxonomy / orthologs:** *GLRA2* is conserved. Orthologs used experimentally: mouse *Glra2* (`NCBITaxon:10090`, *Mus musculus*; MGI marker corresponding to UniProt Q7TNC8), zebrafish *glra2* (`NCBITaxon:7955`, *Danio rerio*), and a *Drosophila* system was used via humanization (`NCBITaxon:7227`, *Drosophila melanogaster*) (PMID 26370147; PMID 35294868). (Exact ortholog NCBI Gene IDs were not independently confirmed this session.)
- **Natural disease in other species:** **No naturally occurring *GLRA2* disease reported** in companion animals or wildlife (no OMIA entry confirmed this session). Note: natural *GLRB/GLRA1* mutations cause **hyperekplexia/"myoclonus"** in cattle, dogs, horses, and mice — a *related glycine-receptor* phenotype but a **different subunit/gene**, so not this disease.
- **Comparative biology / evolutionary conservation:** The glycinergic inhibitory system and GlyR α2's developmental role are conserved across vertebrates, supporting cross-species modeling (axon-branching role in zebrafish; cortical development in mouse) (PMID 26370147; PMID 40007572).
- **Transmission / zoonotic potential:** Not applicable (genetic disorder).

---

## 15. Model Organisms

- **Mouse (`NCBITaxon:10090`) — *Glra2* knockout [MOUSE]:** The most informative model. KO mice show (paraphrased from PMID 40007572; original data in cited primary literature therein): impaired **cortical interneuron migration** and **reduced basal progenitor generation → fewer cortical projection neurons**, **microcephaly at birth**, neuronal-morphology defects, **increased seizure susceptibility**, and behavioral deficits — **novel object recognition, motor memory consolidation, righting reflexes, novelty-induced locomotion, and reward-motivated tasks**. Earlier work found **object-recognition memory deficits and impaired prefrontal-cortex long-term potentiation** (PMID 26370147). **Phenotype recapitulation:** strong for microcephaly, seizures, and cognitive/memory domains, giving good face and construct validity for the LoF side of the disorder.
  - **Key limitation:** there is **no gain-of-function mouse model**, so the female GoF mechanism (e.g., p.T296M) is not modeled in mammals — a gap flagged explicitly in the 2025 review (PMID 40007572).
- **Zebrafish (`NCBITaxon:7955`) — *glra2* morpholino knockdown [FISH]:** Produced severe **axon-branching defects**, rescued by wild-type human *GLRA2* transcript but **not** by Δex8–9 or p.R153Q transcripts — establishing these as loss-of-function (PMID 26370147).
- ***Drosophila melanogaster* (`NCBITaxon:7227`) — humanization/overexpression screen [FLY]:** Used to classify human variants functionally: **p.N136S and p.R252C = LoF** (reduced ERG "OFF"-transient amplitude under Rh1-GAL4; loss of the humanized-reference toxic effect on copulation); **p.T296M = GoF** (increased "OFF"-transient amplitude under nSyb-GAL4; lethality and melanized thoracic nodules under pnr-GAL4 — a phenotype never seen with reference or other variants) (PMID 35294868). This platform is the basis for the "GoF in females / LoF in males" model.
- **In vitro / cellular [IN VITRO]:** Heterologous expression (e.g., HEK/oocyte-style trafficking and electrophysiology, artificial synapses) defined surface expression, glycine sensitivity, IPSC kinetics, and leak currents for individual variants (PMID 26370147; PMID 35571374). No iPSC/organoid MRXSP model was identified this session.
- **Model databases:** MGI (mouse *Glra2*), ZFIN (zebrafish *glra2*), FlyBase (humanization lines) are the relevant repositories; a FlyBase human-disease model report for OMIM:301076 (FBhh0001445) appeared in search results.

---

## Summary of Suggested Ontology Terms (looked up this session)

- Disease: `MONDO:0024772`; also OMIM:301076, DOID:0070422, GARD:0025464.
- Gene: `HGNC:4327` (GLRA2).
- Phenotype (HP): `HP:0001263` (Global developmental delay), `HP:0001249` (Intellectual disability), `HP:0001250` (Seizure), `HP:0012469` (Infantile spasms), `HP:0000729` (Autistic behavior), `HP:0000252` (Microcephaly), `HP:0000639` (Nystagmus), `HP:0000486` (Strabismus), `HP:0000750` (Delayed speech and language development), `HP:0001252` (Hypotonia), `HP:0001417` (X-linked inheritance).
- Process/function (GO): `GO:0022852` (glycine-gated chloride ion channel activity), `GO:0016934` (extracellularly glycine-gated chloride channel activity), `GO:1902476` (chloride transmembrane transport), `GO:0060080` (inhibitory postsynaptic potential), `GO:1904936` (interneuron migration), `GO:0048699` (generation of neurons), `GO:0021895` (cerebral cortex neuron differentiation), `GO:1900271` (regulation of long-term synaptic potentiation), `GO:0045211` (postsynaptic membrane).
- Cell (CL): `CL:0000099` (interneuron), `CL:0011005` (GABAergic interneuron).
- Anatomy (UBERON): `UBERON:0000956` (cerebral cortex).
- Chemical (CHEBI): `CHEBI:15428` (glycine), `CHEBI:17996` (chloride).
- Treatment (NCIT): `NCIT:C15747` (Supportive Care), `NCIT:C15302` (Physical Therapy), `NCIT:C159273` (Speech Language Therapy).
- Taxa (NCBITaxon): `NCBITaxon:10090` (Mus musculus), `NCBITaxon:7955` (Danio rerio), `NCBITaxon:7227` (Drosophila melanogaster).

---

## Key References (retrieved this session)

- **Marcogliese PC, et al. "Drosophila functional screening of de novo variants in autism uncovers damaging variants and facilitates discovery of rare neurodevelopmental diseases." *Cell Reports* 2022;38(11):110517. PMID 35294868; PMCID PMC8983390; DOI 10.1016/j.celrep.2022.110517.** — Defining 13-subject clinical cohort; Drosophila functional classification (GoF/LoF); sex-dimorphic mechanism. [verbatim full-text GLRA2 section reviewed]
- **Pilorge M, et al. "Genetic and functional analyses demonstrate a role for abnormal glycinergic signaling in autism." *Molecular Psychiatry* 2016;21(7):936–945. PMID 26370147; PMCID PMC5382231; DOI 10.1038/mp.2015.139.** — Original GLRA2–autism link; p.R153Q, p.N136S, Δex8–9; zebrafish and KO-mouse data.
- **Chen X, et al. "Loss, Gain and Altered Function of GlyR α2 Subunit Mutations in Neurodevelopmental Disorders." *Frontiers in Molecular Neuroscience* 2022;15:886729. PMID 35571374; PMCID PMC9103196; DOI 10.3389/fnmol.2022.886729.** — Functional classification of p.V-22L, p.N38K, p.K213E, p.T269M (and p.N109S, p.R126Q, p.R323L).
- **Fraser SD, Harvey RJ. "The emerging role of glycine receptor α2 subunit defects in neurodevelopmental disorders." *Frontiers in Molecular Neuroscience* 2025;18:1550863. PMID 40007572; PMCID PMC11850347; DOI 10.3389/fnmol.2025.1550863.** — Review; mouse phenotype synthesis; research gaps and treatment outlook.

**Supporting resources consulted:** NCBI Gene 2742 (GLRA2, Xp22.2); Atlas of Genetics and Cytogenetics in Oncology (HGNC:4327, ENSG00000101958); Genomics England PanelApp (GLRA2 green/high-evidence); Disease Ontology (DOID:0070422); MONDO (MONDO:0024772 via EBI OLS); ClinVar (p.Arg445Gln likely pathogenic, RCV001813920); FlyBase human-disease model FBhh0001445; EBI OLS4 (all ontology IDs above).

### Gaps / not available
- No dedicated ICD-10/ICD-11 code, Orphanet entry, or OMIA entry confirmed this session.
- No prevalence/incidence, formal survival, or QoL data exist (ultra-rare, recently described).
- No disease-specific omics (transcriptomic/proteomic/metabolomic) datasets, no iPSC/organoid model, no GoF mouse model, and no clinical trials or disease-modifying therapies.
- OMIM, humandiseasegenes.nl, and the publisher/PMC full-text HTML pages were blocked by bot/proxy challenges; content was obtained via Europe PMC full-text XML/metadata and EBI OLS APIs instead. Secondary descriptors (e.g., OMIM clinical synopsis wording) are flagged as such where used.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 13 |
| Resolved | 12 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 5 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 12 |
| On topic | 9 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.3389/fnmol.2022.886729` (1 mention) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

1 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:26370147` *(abstract only)*: "glycinergic signaling in autism"
  - Text part not found as substring: 'glycinergic signaling in autism' (note: only abstract available for PMID:26370147, full text may contain this excerpt)
- `PMID:40007572`: "ASD, developmental delay... and/or intellectual disability, often accompanied by microcephaly, language delay and epilepsy"
  - closest text in source: "Consistent with these findings, we and others have identified missense variants and microdeletions in the human GlyR α2 subunit gene (GLRA2) in individuals with autism spectrum disorder (ASD), developmental delay (DD) and/or intellectual disability (ID), often accompanied by microcephaly, language delay and epilepsy"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 39 |
| Resolved | 35 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 3 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:301076` (5 mentions), reported as "FBhh0001445"
- `DOID:0070422` (4 mentions)
- `GARD:0025464` (3 mentions)

35 of 39 terms resolved to a current term; the rest could not be looked up either way.