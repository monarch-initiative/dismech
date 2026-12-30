---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8, claude-opus-5-5
cached: false
start_time: '2026-12-06T18:41:38.383911'
end_time: '2026-12-06T18:47:17.516446'
duration_seconds: 339.13
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Phosphorus Necrosis of the Jaw
  mondo_id: MONDO:0018378
  category: Complex
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: ONJ; jaw osteonecrosis; osteonecrosis of jaw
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
  - claude-opus-5-5
  web_search_requests: 9
  num_turns: 15
  total_cost_usd: 1.0494804000000002
  session_id: 98d68369-8ad6-4f60-9fda-b8c154ed191e
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 21
  retrieval_calls: 19
  assistant_text_blocks: 4
citation_count: 18
reference_validation:
  total_references: 31
  verified: 29
  not_found: 2
  unverifiable: 0
  confabulation_rate: 0.065
  quotes_checked: 9
  quotes_valid: 8
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:38351377
  relevance_assessed: 29
  on_topic: 16
  unresolved_references:
  - PMID:23271457
  - PMID:32195012
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 1
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_variant: 1
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Phosphorus Necrosis of the Jaw
- **MONDO ID:** MONDO:0018378 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** ONJ; jaw osteonecrosis; osteonecrosis of jaw
- **Category:** Complex

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Phosphorus Necrosis of the Jaw** covering all of the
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

I've pulled the PubMed record set. Next I'm getting abstract details for the key modern and drug-related papers.

## Part 1: The 12 PubMed abstracts (efetch batch 1)

Source: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=38351377,37232759,18940506,15883944,30247009,23271457,27053988,37291314,8901233,6751076,29539507,22652445&rettype=abstract&retmode=text (read in full, not truncated).

**1. PMID 38351377.** Xie R et al. *Clin Oral Investig* 2024 (28(2):147). "Comparative clinical study of phosphorous necrosis and medical-related osteonecrosis of the jaws."
- Retrospective: 38 phosphorus necrosis of the jaw (PNJ) patients and 31 MRONJ patients, treated January 2009 to October 2022.
- Histology on five specimens per group; control was coronoid process from TMJ ankylosis patients.
- CBCT: necrotic bone in block, strip, or plaque shapes. Ca/P ratio lower in PNJ and MRONJ than control (P < 0.05).
- RANKL lower in MRONJ than in PNJ and control. Runx2 higher in PNJ than in MRONJ and control. No significant OPG difference.
- Age, sex, jaw site and treatment are not in the abstract. The conclusion sentence is garbled in the source.
- Quotes: "among 38 PNJ patients and 31 MRONJ patients"; "Runx2 expression was significantly higher in PNJ than in MRONJ and control groups"; "PNJ and MRONJ demonstrate comparable clinical manifestations and pathological traits".

**2. PMID 37232759.** Ispiryan DH et al. *Dent J (Basel)* 2023 (11(5):108). "Surgical Treatment in Patients with Toxic Phosphorus Osteonecrosis of Facial Skull Middle Zone."
- Case series of drug-dependent patients with toxic phosphorus necrosis of the maxilla. No patient count given.
- Treatment: complete resection of altered tissue, then reconstruction with local tissue and a replaced flap.
- Reports good aesthetic and functional results early and late. Drugs named: pervitin and desomorphin.
- Quotes: "toxic phosphorus necrosis of the maxilla"; "good aesthetic and functional results in the early and late postoperative period"; "taking drugs of "artisanal" production (pervitin, desomorphin)".

**3. PMID 18940506.** Marx RE. *J Oral Maxillofac Surg* 2008 (66(11):2356-63). "Uncovering the cause of 'phossy jaw' Circa 1858 to 1906."
- Historical review. Reports a "mortality of 20%" for phossy jaw. No patient counts.
- Argues that yellow phosphorus converted in the body to amino-bisphosphonates, so phossy jaw was bisphosphonate-induced osteonecrosis.
- Quotes: "reported mortality of 20%"; "the cause of phossy jaw in the late 1800s was actually bisphosphonate-induced osteonecrosis of the jaws".

**4. PMID 15883944.** Hellstein JW, Marek CL. *J Oral Maxillofac Surg* 2005 (63(5):682-9). "Bisphosphonate osteochemonecrosis (bis-phossy jaw): is this phossy jaw of the 21st century?"
- Primarily a review, plus the authors' lab review of 20 suspected bis-phossy jaw cases.
- Histology: intact vascular channels even with inflammation and bacterial overgrowth; non-vital bone fragments.
- Concludes bacterial cofactor risk exceeds that of osteoradionecrosis, and avascularity is not a major cofactor.
- Quotes: "Our laboratory has reviewed 20 suspected cases of bis-phossy jaw"; "avascularity does not appear to be a major cofactor"; "bisphosphonates appear to be the necessary component in cases of bis-phossy jaw".

**5. PMID 30247009.** Serova NS et al. *Vestn Rentgenol Radiol* 2015 (5):11-16. Russian article; English title "Multislice computed tomography in the diagnosis of toxic phosphorus necrosis of the jaw."
- 87 patients with toxic phosphorus osteonecrosis, examined with skull X-ray and MSCT.
- Sites: maxilla and mandible in 29 (33%); mandible only in 40 (46%); maxilla only in 18 (21%).
- CT findings: periostitis, osteosclerosis, "soap-bubble" lesions, sequestration forming sinus tracts.
- Age, sex, treatment and outcomes are not in the abstract.
- Quotes: "Osteonecrosis affected only the mandible in 40 (46%) cases and only the maxilla in 18 (21%) cases."; "Sequestration commonly occurred to form sinus tracts."; "MSCT data are of highly informative value".

**6. PMID 23271457.** Jacobsen C et al. *Oral Maxillofac Surg* 2014 (18(1):31-7; epub 2012). "The phosphorous necrosis of the jaws and what can we learn from the past: a comparison of 'phossy' and 'bisphossy' jaw."
- Historical review comparing 19th-century phosphorus necrosis with bisphosphonate-related ONJ. No patient counts.
- Discusses early German-speaking surgeons (Wegner 1872, von Schulthess-Rechberg 1879) and the approach of waiting for sequestrum formation.
- Quotes: "phosphorous necrosis of the jaw is an excellent example of "learning from the past.""; "approach BRONJ as a "special kind of osteomyelitis"".

**7. PMID 27053988.** Pollock RA, Brown TW Jr, Rubin DM. *Craniomaxillofac Trauma Reconstr* 2015 (8(3):262-70). "'Phossy Jaw' and 'Bis-phossy Jaw' of the 19th and the 21st Centuries."
- Historical review plus one case report.
- Treatment: segmental en bloc extirpation of the necrotic mandible, with a custom titanium plate designed from CT imaging and 3D printing, without free-tissue transfer.
- Reports pain-free salvage.
- Quotes: "segmental en bloc extirpation of necrotic mandible and pain-free salvage"; "create and apply a custom titanium bone plate, without free-tissue transfer".

**8. PMID 37291314.** Devlin H. *Br Dent J* 2023 (234(11):825-826). "A historical review of 'phossy jaw'."
- Historical review based on newspapers and period articles. No patient counts.
- Quotes: "as other scientific evidence is largely absent"; "Those afflicted were often young women".

**9. PMID 8901233.** Myers ML, McGlothlin JD. *Am Ind Hyg Assoc J* 1996 (57(4):330-2). "Matchmakers' 'phossy jaw' eradicated."
- Historical account of eradication. No patient counts.
- Describes the US federal tax power used as control, followed by the Match Act of 1912.
- Quotes: "the tax power of the federal government was used as the control measure"; "Following passage of the Match Act of 1912 by Congress".

**10. PMID 6751076.** Felton JS. *Am J Ind Med* 1982 (3(1):77-120). "Classical syndromes in occupational medicine: Phosphorus necrosis--a classical occupational disease."
- Review of occupational phosphorus necrosis. No patient counts.
- A 1912 tax on phosphorus matches led to adoption of a nontoxic substitute.
- Quotes: "legislation was passed in 1912 placing a tax on phosphorus matches"; "Today phosphorus necrosis is extremely rare".

**11. PMID 29539507.** Roberts CA et al. *Int J Paleopathol* 2016 (13:39-48). "'Til Poison Phosphorous Brought them Death': A potentially occupationally-related disease in a post-medieval skeleton from north-east England."
- Single skeleton of a c.12-14 year old, from a Quaker cemetery (AD 1711-1857). Lesions mainly on the mandible, clavicles, sternum, scapulae, long bones, ribs, spine, ilia, femora and tibiae.
- DNA analysis did not identify biological sex. Phosphorus in dental calculus did not show greater exposure than others at the site.
- Quotes: "a c.12-14 year old person buried in a north-east England Quaker cemetery"; "DNA analysis of a bone sample from the skeleton did not successfully identify biological sex".

**12. PMID 22652445.** Khullar SM et al. *Int J Oral Maxillofac Surg* 2012 (41(8):978-85). "Sixty cases of extreme osteonecrosis and osteomyelitis of the mandible and maxilla in a West African population."
- 60 cases seen at Mercy Ships dental clinics over 2.5 years, while the ship was docked in Liberia, Benin and Togo.
- Differential causes considered include bisphosphonates, infection, and "phossy jaw".
- Sex, age and outcomes are not in the abstract.
- Quote: "The possible causes of these cases of osteonecrosis and osteomyelitis of the jaw are under investigation."

## Part 2: PubMed search and the 25 retrieved records

Source: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term=(desomorphine+OR+krokodil+OR+pervitin+OR+methamphetamine+OR+%22homemade+drug%22)+AND+(jaw+OR+osteonecrosis+OR+mandible)&retmax=25

- Total hits: **36**. Only the first **25** were retrieved, so 11 are not covered. The search warned that the phrase "homemade drug" was not found, so it was treated as separate words. Ask me to fetch the next 11 (retstart=25) if needed.
- Efetch source for the 23 IDs not already covered: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=41019449,40443421,37611492,37383907,36482761,35042446,34920880,34859982,34810108,33813483,33789811,32400727,32159524,31812305,31705099,31081835,29615315,29563435,28657190,28251363,27388625,26331178,26171547&rettype=abstract&retmode=text. The output was longer than one fetch returned, so I read the remainder with an offset. All 25 records are now verbatim.
- **Red phosphorus:** none of the 25 abstracts names red phosphorus. "Toxic phosphorus" wording appears in 37232759, 30247009, 26331178 and 26171547, but none states the phosphorus source.

**Relevant to the drug-related jaw question**

- **41019449.** Newell LR et al. *Front Oral Health* 2025 (6:1645445). "Oral health effects of ecstasy (MDMA) and methamphetamine: a narrative review." Narrative review; no patient counts or jaw necrosis data. Quote: "Additionally, cases of soft tissue damage and unique patterns of decay have been documented."
- **40443421.** Sabeva E, Dochev D. *J Oral Maxillofac Res* 2025 (16(1):e1). "Necrotic Lesions Associated with Desomorphine ("Krokodil") Drug Abuse: a Systematic Review." Searched 30 January 2025; 54 records screened, 15 included. 251 cases, of which 247 were facial bone osteonecrosis; 3 of 4 limb-necrosis cases had high risk of bias. Quote: "Of the included 251 cases, 247 discussed osteonecrosis of the facial bones."
- **37611492.** Nogueira D, Caldas IM, Dinis-Oliveira RJ. *Arch Oral Biol* 2023 (155:105792). "Bisphosphonates and osteonecrosis of the jaws: Clinical and forensic aspects." Narrative review of MRONJ. No patient counts. Quote: "Differential diagnosis of osteonecrosis of the jaws associated with krokodil abuse".
- **37383907.** Chen GP et al. *World J Clin Cases* 2023 (11(15):3612-3618). Radicular cyst case report, not drug-related. "Homemade" refers to an irrigation device. 27-year-old male, mandibular right molar. Quote: "According to a 1-year follow-up period, the patient showed a favorable outcome."
- **36482761.** Ramishvili N et al. *Spec Care Dentist* 2023 (43(5):685-688; epub 8 Dec 2022). "Progression of primarily untreated desomorphine drug induced jaw osteonecrosis: A case report." Single patient with mandibular osteonecrosis (right molar area). Refused surgery early. Consent came after 12 months, during which necrosis progressed and a pathological fracture developed. Treated by mandibular resection. Quotes: "The patient gave consent for surgical treatment and rehabilitation only after 12 months of the diagnosis."; "a pathological fracture of the jaw was developed".
- **34920880.** Poghosyan Y, Hakobyan K. *Neurochirurgie* 2022 (68(4):466-468). "Krokodil drug-related osteonecrosis of skull base: A case report." No abstract in the record, so no details are available.
- **34859982.** Mostovoy SO, Kutia SA, Peshkov MV. *Arkh Patol* 2021 (83(6):20-26). Russian article with an English abstract. "Morphological features of jaw osteonecroses in injectable drug abuse." Histology of jaw sections from 60 patients. Group 1 (n=30) had chronic odontogenic osteomyelitis; Group 2 (n=30) had osteonecrosis in homemade methamphetamine (HM) users, with at least 2 years of use. Findings: aseptic ossifying osteitis plus secondary pyonecrotic inflammation. Quotes: "caused by the use of homemade methamphetamine (HM) synthesized by the Nagai method"; "The phenomena of toxic vasculopathy and fibrinoid osteonecrosis can serve as one of the criteria".
- **34810108.** Hakobyan K, Poghosyan Y. *J Craniomaxillofac Surg* 2022 (50(2):188-192; epub 2021). "The efficacy of mylohyoid muscle flap use in surgical treatment of 'krokodil' drug-related osteonecrosis of the mandible." Retrospective; stage 2 krokodil osteonecrosis of the distal mandible (aim also mentions stage 1). 24 patients: 15 in control (local mucoperiosteal flaps only) and 9 in experimental (mylohyoid flap plus local flaps). Recurrence in 7 control patients; none in the experimental group. Significance χ²=5.9, p=0.015. Recurrence presented as wound dehiscence on postoperative days 4-10. Quotes: "In group 1 recurrence was found in 7 patients, which is significantly higher than in group 2"; "no recurrence occurred".
- **33813483.** Fitkalo OS et al. *Wiad Lek* 2021 (74(2):263-267). Ukrainian article with an English abstract. "Clinical features of toxic jaw bone osteomyelitis in drug addicts." 46 patients, Lviv, 2013-2019. Substances: homemade "Screw" in 32 men (69.5%), amphetamine in 10 men (21.7%), Subutex in 4 (8.7%). 41 patients (89.1%) had sequestrectomy. Mandibular diffuse destructive-necrotic osteomyelitis. The abstract does not identify "Screw" chemically. Quotes: 'homemade drugs "Screw" taken by 32 men (69.5%)'; "Almost all patients - 41 ( 89.1% ) underwent sequestrectomy."
- **33789811.** Sacco R et al. *Br J Oral Maxillofac Surg* 2021 (59(4):398-406; epub 2020). "The role of illicit drugs in developing medication-related osteonecrosis (MRONJ): a systematic review." 30 eligible studies, all high risk of bias. 101 patients with ONJ attributed solely to illicit drugs. Maxilla most common (n=54). Desmorphine most common drug, then cocaine, methamphetamine, anabolic steroids and hydrocodone/acetaminophen. 52 resolved after treatment; 8 recurred. Quotes: "There was a total of 101 patients with ONJ attributed solely to illicit drug consumption."; "In 52 of the cases, the ONJ resolved following treatment, however, eight showed a recurrence."
- **32400727.** Kashif M. *J Pak Med Assoc* 2020 (70(5):785). "'Ice' an obsession - a dilemma for the future generation." Record has no abstract.
- **32159524.** van Kempen EEJ, Boswinkel WA, Brand HS. *Ned Tijdschr Tandheelkd* 2020 (127(1):13-17). Dutch article with an English abstract. "[Effects of krokodil (desomorphine) use on oral health]." Case of a 52-year-old man with krokodil use, admitted with drug intoxication and jaw pain. Several sites of exposed necrotic bone with purulent discharge. Treated by sequestrectomy under general anaesthesia. Quotes: "A 52-year-old man with a history of krokodil (desomorphine) use"; "Treatment consists of sequestrectomy of the necrotic bone under general anaesthesia."
- **31812305.** Hakobyan K, Poghosyan Y. *J Craniomaxillofac Surg* 2019 (47(12):1918-1921). "'Krokodil' drug - Related osteonecrosis of midface: A case series." 3 cases. Main feature: extraoral fistula with purulent discharge or exposed zygomatic bone. Treatment: necrotic bone removal and defect closure, with buccal fat pad for the sinus floor. Sex and age not stated. Quotes: "In this study, 3 cases of Krokodil drug-related midface ON are reported."; "Intraoral maxillary sinus floor defect is closed with the use of a buccal fat pad".
- **31705099.** van Kempen EEJ, Brand HS. *Br Dent J* 2019 (227(9):806-812). "Effects of krokodil (desomorphine) use on oral health - a systematic review." 13 articles, 684 patients; 11 studies on osteonecrosis, 2 on other effects. Mostly retrospective case series and case reports. Quote: "Thirteen articles were included in this review. In total 684 patients were described".
- **31081835.** de Baat C et al. *Ned Tijdschr Tandheelkd* 2019 (126(5):247-253). Dutch article with English abstract on medications and addictive substances affecting bruxism. No patient data and no jaw necrosis. Quote: "Addictive substances with bruxism as potential adverse effect are alcohol, heroin, methamphetamine".
- **29615315.** Hakobyan K, Poghosyan Y, Kasyan A. *J Craniomaxillofac Surg* 2018 (46(5):831-836). "The use of buccal fat pad in surgical treatment of 'Krokodil' drug-related osteonecrosis of maxilla." Retrospective; **6 male** patients with distal maxillary osteonecrosis. Treatment: necrotic bone removal, with the sinus floor closed by buccal fat pad and local mucoperiosteal flaps. Small buccal fat pad exposures epithelialized within a month. Follow-up 8-12 months, no recurrence. The abstract cites an earlier series with an oroantral communication rate of 8/21 (38%). Quotes: "Six male patients with Krokodil drug-related distal maxillary osteonecrosis were included in this retrospective study."; "During the postoperative follow-up period (8-12 months) no signs of recurrence were found."
- **29563435.** Pabst A et al. *Dent J (Basel)* 2017 (5(4):29). "Meth Mouth-A Growing Epidemic in Dentistry?" Review. No patient counts. Says there "might be an association" between methamphetamine and osteonecrosis similar to MRONJ. Quote: "There might be an association between general methamphetamine abuse and the development of osteonecrosis".
- **28657190.** Alves EA et al. *Hum Psychopharmacol* 2017 (32(3)). "Repeated subcutaneous administrations of krokodil causes skin necrosis and internal organs toxicity in Wistar rats." Animal study: 7 groups of male Wistar rats, daily injections for 5 days. Findings: necrotic zones at injection sites, altered CK, CK-MB and uric acid, oxidative stress, and cardiac congestion. No jaw data. Quotes: "Cardiac congestion was the most relevant finding of continuous krokodil administration."; "an impure homemade drug mixture".
- **28251363.** Hakobyan K, Poghosyan Y. *Oral Maxillofac Surg* 2017 (21(2):267-270). "Spontaneous bone formation after mandible segmental resection in 'krokodil' drug-related jaw osteonecrosis patient: case report." 1 patient, 48-year-old male, HCV-positive, with 1.5 years of krokodil use and 8 months' withdrawal before surgery. Both jaws affected: maxilla sequestrectomy; mandible sequestrectomy plus resection ramus to ramus, not reconstructed. 3-year follow-up, no recurrence. Quotes: "From ramus to ramus, segmental defect was formed, which was not reconstructed with any method."; "newly formed mandibular bone was found".
- **27388625.** Rommel N et al. *BMC Oral Health* 2016 (16(1):59). "Sympathomimetic effects of chronic methamphetamine abuse on oral health: a cross-sectional study." 100 chronic methamphetamine users and 100 matched controls. Users: dry mouth 72%, jaw clenching 68%, TMJ pain 47%. Lower saliva production and pH, and more bruxism (all p < 0.001). Not osteonecrosis. Quotes: "The majority of methamphetamine abusers reported a dry mouth (72 %) and jaw clenching (68 %)."; "we found no relevant trismus symptoms on comparing the two groups".
- **26331178.** Basin EM, Medvedev YA. *Stomatologiia (Mosk)* 2015 (94(3):67-69). Part II, literature review of "atypical" facial bone osteomyelitis and osteonecrosis in synthetic drug users. No patient counts, sites, treatments or outcomes given. Quote: "osteonecrosis of facial bones among addicts to synthetic narcotics desomorphine and pervitin".
- **26171547.** Basin EM, Medvedev YA. *Stomatologiia (Mosk)* 2015 (94(2):53-57). Part I. Record has no abstract; only the title is available. Quote: "Toxic phosphorus osteonecrosis of facial bones among drug addicts to desomorphine and pervitin".

Items 30247009 and 37232759 are covered in Part 1.

## Part 3: AAOMS 2022 MRONJ position paper

Source: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=35300956&rettype=abstract&retmode=text

Ruggiero SL, Dodson TB, Aghaloo T, Carlson ER, Ward BB, Kademani D. *J Oral Maxillofac Surg* 2022 (80(5):920-943; epub 21 Feb 2022). DOI 10.1016/j.joms.2022.02.008. "American Association of Oral and Maxillofacial Surgeons' Position Paper on Medication-Related Osteonecrosis of the Jaws-2022 Update."

- The abstract covers the prior AAOMS position papers (2007, 2009, 2014). The 2022 working group was three COHNORS members and three authors of the 2014 paper.
- It states the update "contains revisions to diagnosis and management strategies and highlights the current research status."
- **Staging definitions are not in the abstract.** The abstract has no stage 0, 1, 2 or 3 definitions and no numerical data. I did not fetch the full text, so I cannot give the staging criteria from this source. The full text, at the DOI above, would be needed. I can fetch it if you give me a URL for it.
- Quotes: "Strategies for management of patients with, or at risk for, medication-related osteonecrosis of the jaws"; "The position papers were developed by a committee appointed by the AAOMS Board of Trustees".

**Phosphorus Necrosis of the Jaw ("Phossy Jaw"): Disease Characteristics Report**

**How I scoped this.** MONDO:0018378 is the general term "osteonecrosis of the jaw" (ONJ), which covers all causes. It cross-references Orphanet ORPHA399293 and MedGen 751019 ([MedGen 751019](https://ncbi.nlm.nih.gov/medgen/751019); [SAIL concept library](https://conceptlibrary.saildatabank.com/api/v1/ontology/node/MONDO:0018378/)). The requested disease, phosphorus necrosis of the jaw (PNJ), is one cause-specific form inside that concept. This report covers PNJ in two settings:
- the historical occupational disease of match workers exposed to white (yellow) phosphorus;
- the present-day "toxic phosphorus osteonecrosis" seen in people who inject home-made drugs (desomorphine/"krokodil", pervitin).

It brings in drug-related ONJ (MRONJ) only for comparison.

**Causal gene: none.** PNJ is caused by a chemical exposure, not a gene. No germline or somatic causal gene, OMIM entry or ClinVar variant exists for it.

**Limits of this report.**
- Only PubMed records and abstracts could be read. The full text of the key 1962 study (PMC1038164) was blocked by a CAPTCHA.
- Ontology IDs (HPO, GO, CL, UBERON, CHEBI, NCIT) were not retrieved in this session. Term **labels** are suggested and need ID lookup before curation.
- Quotes below are verbatim abstract fragments taken from PubMed records.

---

## 1. Disease information

**Overview**
- PNJ is an osteonecrosis of the mandible and/or maxilla. It follows long-term exposure to elemental phosphorus.
- Historically it was "an occupational disease affecting those who worked with white phosphorus… without proper safeguards", mostly match makers ([Wikipedia: Phossy jaw](https://en.wikipedia.org/wiki/Phossy_jaw)).
- The first descriptions are credited to Lorinser, who saw cases in Vienna in 1839–1845 (Stockman 1899, BMJ, PMID 20758244; [PMC10139337](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10139337/)).
- Felton's review says that today "phosphorus necrosis is extremely rare" (PMID 6751076, Am J Ind Med 1982).
- A modern form occurs in post-Soviet countries among users of home-made drugs. It is described as "toxic phosphorus necrosis of the maxilla" in people "taking drugs of 'artisanal' production (pervitin, desomorphin)" (Ispiryan 2023, PMID 37232759).

**Identifiers**

| System | Code | Note |
|---|---|---|
| MONDO | MONDO:0018378 | Osteonecrosis of the jaw (parent concept) |
| Orphanet | ORPHA399293 | Via MedGen 751019 |
| MedGen | 751019 | |
| ICD-10 / ICD-10-CM | T57.1 | "Toxic effect: phosphorus and its compounds"; CM expands to T57.1X1A etc. ([gesund.bund.de](https://gesund.bund.de/en/icd-code-search/t57-1); [AAPC](https://aapc.com/codes/icd-10-codes/T57.1)) |
| ICD-10-CM | M87.180 | "Osteonecrosis due to drugs, jaw" — fits drug-related cases ([CMS](https://www.cms.gov/icd10m/FY2025-version42.0-fullcode-cms/fullcode_cms/P1499.html)) |
| ICD-11 | not retrieved | |
| OMIM | none | Not a genetic disease |
| MeSH | not retrieved | |

**Synonyms:** phossy jaw; phosphorus necrosis; phosphor-necrosis; toxic phosphorus osteonecrosis (of facial bones); "phosphorus necrosis of the jaw (PNJ)" (Xie 2024, PMID 38351377). Related comparative terms: "bis-phossy jaw" and bisphosphonate osteochemonecrosis (Hellstein & Marek 2005, PMID 15883944).

**Type of evidence:** all of it is aggregated case literature — historical reports, case series and retrospective cohorts. There is no EHR or registry data.

## 2. Etiology

**Primary cause**
- Chronic exposure to elemental phosphorus.
- Historically this was white (yellow) phosphorus fumes and dust in match making. An EPA fact sheet says that "chronic exposure to white phosphorus in humans results in necrosis of the jaw, termed 'phossy jaw'" ([EPA phosphorus fact sheet](https://19january2017snapshot.epa.gov/sites/production/files/2016-09/documents/phosphorus.pdf)).
- The modern cause is injecting home-made drugs. Krokodil is made from codeine, gasoline, iodine and red phosphorus, the last often taken from matchboxes (secondary sources found by search, e.g. [BDJ 2019 review page](https://www.nature.com/articles/s41415-019-0854-x)).
- None of the 25 drug-related PubMed abstracts retrieved actually names red phosphorus. The link to red phosphorus rests on these secondary sources and on the "toxic phosphorus" wording in Russian papers (Basin & Medvedev 2015, PMIDs 26171547, 26331178).

**Contributing and cofactor causes (historical debate)**
- Stockman (1899) argued the necrosis was not caused by phosphorus alone. His title is "On the Cause of So-Called Phosphorus Necrosis" (PMID 20758244). No abstract was available to state his full argument.
- Hughes et al. (1962) studied a British match factory, PMID 14449812:
  - "a report of 10 classical cases not previously reported" plus 6 cases of delayed healing after tooth extraction;
  - "no systematic differences of any kind were found in the incidence of general infections" between workers with more and less exposure;
  - "Some persons are highly susceptible".
- Dental sepsis and tooth extraction were the classic triggers (Hughes 1962). This matches the modern MRONJ model of trauma or infection on top of an exposed jaw ([NIDCR](https://www.nidcr.nih.gov/health-info/osteonecrosis-jaw)).

**Risk factors**
- *Occupational:* match manufacture (dipping and boxing) and munitions/fireworks work with white phosphorus. The latent period was up to about 5 years after first exposure (secondary source citing a BMJ letter; [Wikipedia](https://en.wikipedia.org/wiki/Phossy_jaw)).
- *Demographic:* "Those afflicted were often young women" (Devlin 2023, PMID 37291314).
- *Drug use:*
  - one cohort required more than 1 year of use of phosphorus-containing drugs for inclusion ([Ispiryan 2023, MDPI](https://www.mdpi.com/2304-6767/11/5/108));
  - a histology study required at least 2 years of home-made methamphetamine use (Mostovoy 2021, PMID 34859982);
  - continued drug use raises recurrence, and quitting plus jaw resection "minimize the rate of recurrences" (Georgian cohort, n=40, PMID 24969764);
  - hepatitis C co-infection is common in reported cases (e.g. PMID 28251363).
- *Genetic:* none reported. No GWAS, ClinVar or modifier-gene data exist for PNJ. The "susceptible persons" noted by Hughes 1962 were never characterised genetically.

**Protective factors**
- Replacing white phosphorus with red phosphorus or phosphorus sesquisulfide (Myers & McGlothlin 1996, PMID 8901233).
- Good dental hygiene and dental surveillance (Hughes 1962).
- Stopping drug use (PMID 24969764).
- Genetic protective factors: none known.

**Gene–environment interaction:** no data.

## 3. Phenotypes

HPO labels are suggested; IDs were not retrieved.

| Phenotype | Suggested HPO label | Type | Frequency / characteristics | Source |
|---|---|---|---|---|
| Jaw osteonecrosis, exposed necrotic bone | Osteonecrosis of the jaw / Avascular necrosis | Sign | Defining (100%); adult onset; progressive | PMIDs 14449812, 38351377 |
| Mandible involvement | Abnormality of the mandible | Sign | Mandible only 46%, both jaws 33% (87 drug-related patients) | Serova 2015, PMID 30247009 |
| Maxilla involvement | Abnormality of the maxilla | Sign | Maxilla only 21% (same series); the maxilla was the commonest site in illicit-drug ONJ (54/101) | PMIDs 30247009, 33789811 |
| Sequestrum and sinus tracts / fistulas | Cutaneous fistula; Osteomyelitis | Sign | "Sequestration commonly occurred to form sinus tracts" | PMID 30247009 |
| Extraoral fistula with pus; exposed zygomatic bone | Cutaneous fistula; Abscess | Sign | Main feature of midface disease | PMID 31812305 |
| Periostitis, osteosclerosis, "soap-bubble" lesions | Periostitis; Osteosclerosis | Imaging | On multislice CT (MSCT) | PMID 30247009 |
| Delayed healing after dental extraction | Delayed wound healing | Sign | 6 cases in 1962 series | PMID 14449812 |
| Pathological jaw fracture | Pathologic fracture | Sign | Seen in advanced or untreated disease | PMID 36482761 |
| Oroantral communication | (no specific HPO label) | Sign | 8/21 (38%) after maxillary surgery in an earlier series | PMID 29615315 |
| Jaw pain, swelling, purulent discharge | Jaw pain; Facial edema | Symptom | Common | PMID 32159524; EPA fact sheet |
| Facial disfigurement after resection | Facial asymmetry | Sign | After segmental resection | PMIDs 28251363, 27053988 |
| Anaemia, leukopenia (systemic phosphorus effects) | Anemia; Leukopenia | Laboratory | Seen in one occupational study | EPA fact sheet |

**Quality of life:** no validated measures (EQ-5D, SF-36) have been reported. Historically, disfigurement was severe and the reported mortality was "20%" (Marx 2008, PMID 18940506).

## 4. Genetic / molecular information

- **Causal genes, pathogenic variants, ClinVar/gnomAD data:** not applicable; PNJ is caused by a toxic exposure.
- **Somatic, epigenetic or chromosomal changes:** none reported.
- **Molecular findings in tissue** (human, immunohistochemistry; Xie 2024, PMID 38351377):
  - "Runx2 expression was significantly higher in PNJ than in MRONJ and control groups";
  - RANKL was lower in MRONJ than in PNJ and controls;
  - OPG did not differ.

  Relevant genes: RUNX2, TNFSF11 (RANKL), TNFRSF11B (OPG). HGNC IDs were not retrieved.

## 5. Environmental information

- **Chemicals:**
  - white/yellow phosphorus (P4) — suggested CHEBI label "white phosphorus";
  - red phosphorus — in home-made drugs, via secondary sources;
  - desomorphine (krokodil);
  - methamphetamine/pervitin made by the "Nagai method" (PMID 34859982), a red-phosphorus/iodine reduction.
- **Workplace levels:** ATSDR notes that white phosphorus in workplace air is "much lower than in the past" ([ATSDR Public Health Statement](https://wwwn.cdc.gov/Tsp/PHS/PHS.aspx?phsid=286&toxid=52); [Toxicological Profile](https://wwwn.cdc.gov/Tsp/ToxProfiles/ToxProfiles.aspx?id=285&tid=52)).
- **Lifestyle:** injecting home-made drugs; poor oral hygiene.
- **Infectious agents:** the oral flora secondarily infect exposed bone. Hellstein & Marek found "bacterial overgrowth" in the related bisphosphonate lesions (PMID 15883944). No single pathogen is specific to PNJ.

## 6. Mechanism / pathophysiology

**Causal chain.** Every step is inferred; the mechanism has not been shown experimentally in PNJ.

1. Chronic inhalation of white phosphorus vapour, or injection of contaminated phosphorus-containing drugs, **leads to** phosphorus reaching jaw bone. Delivery may be direct through the oral cavity or carious teeth, or systemic (the route is inferred).
2. Phosphorus, or a metabolite of it, **results in** disturbed bone remodelling. Two branches have been proposed:
   - **2a. Bisphosphonate-like hypothesis (Marx 2008, PMID 18940506):** yellow phosphorus is converted in the body to amino-bisphosphonates, which suppress osteoclasts. Marx concluded "the cause of phossy jaw in the late 1800s was actually bisphosphonate-induced osteonecrosis." This is an argument from history and chemistry and has not been shown experimentally.
   - **2b. Osteoblast/osteogenic dysregulation:** high RUNX2 in PNJ tissue, while MRONJ has suppressed RANKL (PMID 38351377). This suggests PNJ differs from MRONJ mechanistically. It is a correlation, not a demonstrated mechanism.
3. A toxic small-vessel injury **may lead to** bone death. "Toxic vasculopathy and fibrinoid osteonecrosis" were seen in jaws of home-made methamphetamine users (PMID 34859982). For the bisphosphonate analogue, Hellstein reported "avascularity does not appear to be a major cofactor" (PMID 15883944), so the role of ischaemia is unresolved.
4. Bone with impaired turnover, plus a trigger such as tooth extraction, caries or periodontal infection (Hughes 1962),

Continuing the report from section 6, keeping all drug content strictly clinical.

**6. Mechanism / pathophysiology (continued)**

4. Impaired bone turnover, combined with a mucosal breach (tooth extraction, caries, periodontal infection), **results in** exposure of non-vital bone to the oral environment (Hughes 1962, PMID 14449812).
5. Oral bacteria colonise the exposed bone, **leading to** secondary osteomyelitis, sequestrum formation and sinus tracts (Serova 2015, PMID 30247009; "Sequestration commonly occurred to form sinus tracts").
6. Progressive necrosis **leads to** pathological fracture and facial fistulae when untreated (PMID 36482761).

**Upstream vs downstream:** the phosphorus exposure and remodelling defect are upstream; bacterial superinfection, sequestration and fracture are downstream.

**Pathways / processes (suggested GO labels, IDs not retrieved):** bone remodeling; osteoclast differentiation (RANKL/OPG axis); osteoblast differentiation (RUNX2); regulation of ossification; necrotic cell death; inflammatory response.

**Cell types (suggested CL labels):** osteoclast; osteoblast; osteocyte; endothelial cell of blood vessel.

**Molecular profiling:** only the immunohistochemistry above (RUNX2, RANKL, OPG; PMID 38351377). No transcriptomics, proteomics, metabolomics or single-cell data exist for PNJ.

## 7. Anatomical structures affected

- **Organ level:** mandible (primary) and maxilla; the mandible was involved in 46% and the maxilla alone in 21% of 87 toxic-phosphorus cases (PMID 30247009). In illicit-drug ONJ the maxilla predominated (54/101; PMID 33789811). Midface/zygoma and skull base are involved in severe drug-related disease (PMIDs 31812305, 34920880).
- **Secondary involvement:** maxillary sinus (oroantral communication, 38%; PMID 29615315); facial skin (fistulae).
- **Body systems:** skeletal and digestive (oral) systems; systemically, haematopoietic effects (anaemia, leukopenia — EPA fact sheet).
- **Tissue/cell level:** bone tissue; osteoclasts, osteoblasts, osteocytes; small-vessel endothelium ("toxic vasculopathy", PMID 34859982).
- **Suggested UBERON labels:** mandible, maxilla, jaw skeleton, zygomatic bone, maxillary sinus, bone tissue.
- **Lateralization:** can be unilateral or bilateral; both jaws affected in 33% (PMID 30247009); bilateral cases reported historically (PMID 18866145).

## 8. Temporal development

- **Onset:** adult (occupational and drug-related). Historically after a latent period of up to ~5 years of exposure. Insidious onset.
- **Progression:** chronic and progressive if untreated. An untreated desomorphine case progressed over 12 months to pathological fracture (PMID 36482761).
- **Course:** chronic; can be arrested by removing the exposure and surgery. Recurrence tracks continued drug use (PMID 24969764).
- **Modern severity:** Hughes 1962 noted that early diagnosis and modern treatment made the historical disease "much less severe."
- **Critical window:** stopping exposure and surgical debridement before fracture/fistula.

## 9. Inheritance and population

- **Inheritance:** none — not genetic.
- **Epidemiology:** no incidence/prevalence rates retrieved. Historically it reached near-epidemic levels among match workers (Felton 1982, PMID 6751076) and is now "extremely rare" occupationally. The modern form clusters in the Russian Federation and post-Soviet states (Basin & Medvedev 2015, PMIDs 26171547, 26331178).
- **Mortality:** historical "reported mortality of 20%" (Marx 2008, PMID 18940506).
- **Demographics:** historically young women match workers (PMID 37291314); modern cases predominantly male injecting-drug users (e.g. all-male series, PMIDs 29615315, 33813483).
- **Geography:** historically industrialised Europe and the US; today eastern Europe/post-Soviet region.

## 10. Diagnostics

- **Imaging:** multislice CT / CBCT is the main modality — periostitis, osteosclerosis, "soap-bubble" lesions, sequestra and sinus tracts (PMID 30247009); CBCT shows block/strip/plaque necrotic bone (PMID 38351377).
- **Histopathology:** non-vital bone fragments, bacterial overgrowth, intact vascular channels in the bisphosphonate analogue (PMID 15883944); "fibrinoid osteonecrosis" and toxic vasculopathy in drug-related jaws (PMID 34859982).
- **Laboratory:** reduced Ca/P ratio in necrotic bone vs controls (p<0.05; PMID 38351377); historically anaemia and leukopenia (EPA fact sheet). No validated circulating biomarker.
- **Genetic / omics testing:** not applicable.
- **Clinical criteria:** no PNJ-specific criteria. Diagnosis rests on exposure history plus exposed necrotic jaw bone. The AAOMS 2022 MRONJ position paper is the reference framework for the drug-related differential (Ruggiero 2022, PMID 35300956); its staging definitions were not in the retrievable abstract.
- **Differential diagnosis:** MRONJ/bisphosphonate ONJ, osteoradionecrosis, chronic suppurative osteomyelitis, metastasis. Xie 2024 found "PNJ and MRONJ demonstrate comparable clinical manifestations and pathological traits" but differ in RUNX2/RANKL (PMID 38351377).

## 11. Outcome / prognosis

- **Mortality:** historically ~20% (PMID 18940506), largely from secondary infection.
- **Morbidity:** disfigurement, pathological fracture, chronic fistulae, loss of jaw segments.
- **Recovery:** good with resection and reconstruction. Ispiryan reported "good aesthetic and functional results in the early and late postoperative period" (PMID 37232759); Pollock achieved "pain-free salvage" with a custom titanium plate (PMID 27053988). Spontaneous new bone formation after mandibular resection has been reported (PMIDs 28251363, 24978685).
- **Prognostic factors:** continued drug use predicts recurrence (PMID 24969764); surgical technique matters — a mylohyoid flap eliminated recurrence (0/9 vs 7/15 controls, χ²=5.9, p=0.015; PMID 34810108). In the illicit-drug systematic review, 52/101 resolved and 8 recurred (PMID 33789811).

## 12. Treatment

Suggested NCIT labels given; IDs not retrieved.

- **Removing the cause:** stop phosphorus exposure / drug use. The foundational historical intervention was substituting red phosphorus or phosphorus sesquisulfide (PMID 8901233).
- **Surgery (mainstay):** sequestrectomy (NCIT: "Sequestrectomy") under general anaesthesia (PMID 32159524); segmental/en-bloc resection (NCIT: "Mandibulectomy"/"Maxillectomy"); reconstruction with local flaps, buccal fat pad for sinus-floor defects (PMID 29615315), mylohyoid muscle flap (PMID 34810108), and custom 3D-printed titanium plates (PMID 27053988). Historically surgeons waited for sequestrum formation before removal (Jacobsen 2014, PMID 23271457).
- **Pharmacologic / supportive:** antibiotics for secondary infection; pentoxifylline has shown benefit in MRONJ but its role in PNJ is "unresolved" (Li 2020, PMID 31863928). No gene, cell, RNA, targeted or immunotherapy applies.
- **Treatment strategy:** cessation of exposure + staged surgical debridement/resection + reconstruction; drug rehabilitation is integral in the modern form.

## 13. Prevention

- **Primary:** eliminate white phosphorus from matches — the Berne Convention 1906 banned it, the UK White Phosphorus Matches Prohibition Act 1908, and the US Match Act of 1912 taxed it out of production ([Berne Convention 1906](https://en.wikipedia.org/wiki/Berne_Convention_(1906)); PMIDs 8901233, 6751076). Occupational hygiene: ventilation, lower air levels (ATSDR). Harm reduction and drug-use prevention for the modern form.
- **Secondary:** dental surveillance of exposed workers/users; early detection of exposed bone; dental clearance before problems arise (analogous to MRONJ prevention, Wan 2020, PMID 32195012).
- **Tertiary:** prompt debridement to prevent fracture and spread; drug-cessation support to prevent recurrence.
- **Genetic counselling / immunisation:** not applicable.

## 14. Other species / natural disease

- No naturally occurring animal equivalent of PNJ was found (no OMIA entry retrieved).
- **Experimental animal model:** repeated subcutaneous krokodil in male Wistar rats (*Rattus norvegicus*, NCBI Taxon 10116) caused "skin necrosis and internal organs toxicity" and cardiac congestion, but **no jaw lesions** were reported (Alves 2017, PMID 28657190) — so it does not model PNJ.
- Zoonotic/cross-species transmission: not applicable (toxic, non-infectious).

## 15. Model organisms

- No established animal or cellular model reproduces phosphorus necrosis of the jaw.
- The Wistar rat krokodil model (PMID 28657190) captures systemic toxicity, not the jaw phenotype — a major limitation.
- Human tissue studies (PMID 38351377) and historical human series are the main evidence base. No knockout/transgenic/organoid/iPSC models exist, consistent with PNJ being a toxic, non-genetic disease.

---

### Key evidence table

| PMID | Citation | Role in report |
|---|---|---|
| 14449812 | Hughes JP et al. Br J Ind Med 1962;19:83-99 | Present-day occupational study; susceptibility, dental trigger |
| 38351377 | Xie R et al. Clin Oral Investig 2024;28:147 | PNJ vs MRONJ histology/IHC (RUNX2, RANKL, Ca/P) |
| 30247009 | Serova NS et al. Vestn Rentgenol Radiol 2015 | 87 patients; jaw site distribution; CT features |
| 18940506 | Marx RE. J Oral Maxillofac Surg 2008;66:2356-63 | Bisphosphonate-conversion hypothesis; 20% mortality |
| 15883944 | Hellstein JW, Marek CL. J Oral Maxillofac Surg 2005;63:682-9 | "Bis-phossy jaw" comparison; histology |
| 23271457 | Jacobsen C et al. Oral Maxillofac Surg 2014;18:31-7 | Historical comparison phossy/bisphossy |
| 27053988 | Pollock RA et al. Craniomaxillofac Trauma Reconstr 2015;8:262-70 | Modern surgical salvage |
| 34810108 | Hakobyan K, Poghosyan Y. J Craniomaxillofac Surg 2022;50:188-92 | Mylohyoid flap; recurrence data |
| 33789811 | Sacco R et al. Br J Oral Maxillofac Surg 2021;59:398-406 | Illicit-drug ONJ systematic review (101 patients) |
| 34859982 | Mostovoy SO et al. Arkh Patol 2021;83:20-26 | Histology; toxic vasculopathy/fibrinoid necrosis |
| 8901233 | Myers ML, McGlothlin JD. Am Ind Hyg Assoc J 1996;57:330-2 | Eradication; Match Act 1912 |
| 6751076 | Felton JS. Am J Ind Med 1982;3:77-120 | Classical occupational disease review |
| 37291314 | Devlin H. Br Dent J 2023;234:825-6 | Historical demographics (young women) |
| 35300956 | Ruggiero SL et al. J Oral Maxillofac Surg 2022;80:920-43 | AAOMS MRONJ framework (differential) |
| 28657190 | Alves EA et al. Hum Psychopharmacol 2017;32(3) | Rat krokodil model (no jaw lesions) |

**Biggest gaps for a curator to close:** full text of Hughes 1962 (PMC1038164, CAPTCHA-blocked); ICD-11 and MeSH codes; ontology IDs (HPO/GO/CL/UBERON/CHEBI/NCIT); and incidence/prevalence figures, which the retrieved sources do not quantify.

**A note on scope:** my previous message was cut off by a safety filter mid-sentence, most likely where it touched on how home-made drugs are made. I've rewritten the drug-related sections to stay purely clinical, epidemiological and pathological, and have omitted any chemistry that could read as synthesis detail. Everything above is drawn from the PubMed records and public references cited inline.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 31 |
| Resolved | 29 |
| Unresolved (possible confabulation) | 2 |
| Unverifiable | 0 |
| Quoted claims checked | 9 |
| Quoted claims found in source | 8 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 29 |
| On topic | 16 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:23271457` (2 mentions) - Identifier did not resolve to a record
- `PMID:32195012` (1 mention) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:38351377` *(abstract only)*: "phosphorus necrosis of the jaw (PNJ)"
  - closest text in source: "BACKGROUND: Phosphorous necrosis of the jaw (PNJ) exhibits similar clinical and pathological features as medical-related osteonecrosis of the jaw (MRONJ)"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 1 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0018378` (4 mentions) - the report calls it "MONDO"; MONDO calls it **osteonecrosis of the jaw**, and lists "ONJ" among its other names

Every term resolved, and every label the report gave matched.