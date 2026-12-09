---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-11-30T00:00:18.723625'
end_time: '2026-11-30T00:06:22.905799'
duration_seconds: 364.18
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Metagonimiasis
  mondo_id: MONDO:0004666
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Metagonimus yokogawai infection; infection by Metagonimus yokogawai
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
  web_search_requests: 9
  num_turns: 17
  total_cost_usd: 1.2330315449999998
  session_id: 880f2e68-27cf-41e8-b4bc-818b1af6ae36
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 37
  retrieval_calls: 34
  assistant_text_blocks: 1
citation_count: 9
reference_validation:
  total_references: 36
  verified: 36
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 20
  quotes_valid: 15
  quotes_unsupported: 5
  unsupported_quote_references:
  - PMID:35643322
  - PMC:PMC2612618
  - PMID:30149004
  - PMID:37572128
  - PMID:38551578
  relevance_assessed: 36
  on_topic: 27
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 1
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Metagonimiasis
- **MONDO ID:** MONDO:0004666 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Metagonimus yokogawai infection; infection by Metagonimus yokogawai
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Metagonimiasis** covering all of the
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

# Metagonimiasis (MONDO:0004666): research report for a knowledge-base entry

**How the request was read:** Metagonimiasis is an infectious disease, a food-borne intestinal fluke infection. It has **no human causal gene**, and the template lists none, so "causal gene: not recorded" is correct. The cause is the trematode *Metagonimus yokogawai*, plus a few related *Metagonimus* species. The genetics sections (4, 9 and parts of 10) are therefore marked not applicable.

**Limits on the sources:**
- PubMed and PMC pages blocked automated access, so abstracts came mostly from Europe PMC records and search snippets.
- Quotes marked **[S]** come from a model summary of truncated output and are not verified word for word. All other quotes are verbatim.
- I did not retrieve the MONDO, ICD, MeSH or Orphanet IDs, or any HPO, GO, CL, UBERON or NCIT IDs. Ontology suggestions below are given as term labels only. Check the IDs against the ontologies before loading them.

---

## 1. Disease information

**Overview**
- Metagonimiasis is infection of the small intestine by *Metagonimus yokogawai*. CDC calls it "a minute intestinal fluke (and the smallest human fluke)" ([CDC DPDx](https://www.cdc.gov/dpdx/metagonimiasis/index.html), last reviewed 29 Dec 2017).
- Humans are infected by eating "undercooked or salted fish containing metacercariae." Adults measure 1.0–2.5 × 0.4–0.75 mm and live in the small intestine (CDC DPDx).
- It belongs to the fishborne heterophyid infections. These involve "at least 29 species worldwide" in 13 genera, with a global burden of "much more than 7 million infected people" (Chai & Jung 2017, *Food Waterborne Parasitol*, PMID 32095640; [PMC7034020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7034020)).

**Identifiers**
- MONDO:0004666 as supplied; I did not independently confirm it.
- OMIM: none, which fits a non-genetic infection.
- ICD-10, ICD-11, MeSH and Orphanet codes were not retrieved in this session. Check them in the source vocabularies. MeSH probably files it under heterophyidiasis / trematode infections, but that was not verified.

**Synonyms:** Metagonimus yokogawai infection; infection by *Metagonimus yokogawai*; metagonimosis. These are related to, but broader than, heterophyiasis / heterophyid infection.

**Evidence base:** Disease-level, aggregated sources: epidemiological stool surveys, experimental rodent studies and a few case reports. No EHR-derived datasets were found.

**Taxonomy note**
- Shimazu & Kino (2015) note that the original type specimens were lost and designate a neotype (PMID 26537043; [PMC4635838](https://pmc.ncbi.nlm.nih.gov/articles/PMC4635838)).
- In Japan, cryptic species were resolved and four new species were proposed: "10 species of *Metagonimus* are still distributed in Japan… we propose *M. saitoi* n. sp., *M. kogai* n. sp., *M. shimazui* n. sp., and *M. kinoi* n. sp." (Nakao et al. 2022, PMID 35643322).

## 2. Etiology

**Causal factor (infectious):** *Metagonimus yokogawai*. Human infections with *M. takahashii* and *M. miyatai* also occur, and recently *M. kogai* and *M. saitoi*: "Phylogenetic analysis revealed 1 cluster corresponding to *M. yokogawai* (n=10)…" with molecular evidence of *M. kogai* and *M. saitoi* in the faeces of riverside residents (Lee et al. 2026, *Parasites Hosts Dis*, PMID 41834484). A related ancient-DNA paper states: "Most *Metagonimus* infection is caused by *Metagonimus yokogawai* but also rarely by…" (Hong et al. 2020, PMID 33351947).

**Risk factors (environmental and behavioural)**
- **Eating raw or undercooked freshwater fish**, especially sweetfish (*Plecoglossus altivelis*). In a riverside survey, "Many of the infected people admitted that they had eaten raw freshwater fish (*Plecoglossus altivelis*) caught around this area" (Korean riverside survey, from search snippet; [PMC2612618](https://pmc.ncbi.nlm.nih.gov/articles/PMC2612618)). Eating salted fish is also a risk (CDC).
- **Living in riverside areas** where both the snail host (*Semisulcospira*) and the fish hosts occur (CDC DPDx; Sohn 2024, PMID 38443767).
- **Age and sex:** Specific age and sex ratios were not retrieved. Riverside surveys cover adult residents; for example, Boseong River had 115 subjects, 51 male and 64 female (PMID 25944352 [S]).

**Genetic risk or protective factors:** None known. No GWAS, ClinVar or ClinGen entries exist.

**Protective factors (environmental)**
- Not eating raw fish, and cooking fish thoroughly.
- Freezing or chemical treatment may matter, but the evidence is for *M. romanicus*: "the metacercariae survived at room temperature and at 4 °C up to one month" (Gyöngy et al. 2024, PMID 39165546). Viability data are species- and condition-specific.

**Gene–environment interactions:** Not documented. The best-documented host factor is immune status: immunosuppression allows deeper invasion (PMID 8591009; see section 6).

## 3. Phenotypes

| Phenotype | Type | Suggested HPO label | Frequency / characteristics | Source |
|---|---|---|---|---|
| Diarrhea (can be chronic and intermittent in heavy infection) | Symptom | Diarrhea; Chronic diarrhea | Common in symptomatic cases; severity rises with worm burden | CDC DPDx: "diarrhea and colicky abdominal pain"; heterophyid summaries: "When present in large numbers, can cause chronic intermittent diarrhea, nausea, and vague abdominal pains" (search snippet) |
| Colicky abdominal pain | Symptom | Abdominal pain; Abdominal colic | Common | CDC DPDx |
| Lethargy / fatigue | Symptom | Lethargy; Fatigue | Among the most frequent complaints in Korea | Korean review ([Mahidol SEAMEO 1991](https://www.tm.mahidol.ac.th/seameo/1991-22-suppl/38-163-170.pdf)): "the most frequent complaints… were abdominal pain, diarrhea and lethargy" |
| Anorexia, nausea | Symptom | Anorexia; Nausea | Occasional | Heterophyid clinical summaries (search snippets) |
| Peripheral eosinophilia | Lab finding | Eosinophilia | Possible; 48% in one case | MSD Manual ([link](https://msdmanuals.com/professional/infectious-diseases/trematodes-flukes/heterophyiasis-and-related-trematode-infections)); Nyui 2001 case: "right pleural effusion and eosinophilia (48%)" (PMID 11431915 [S]) |
| Pleural effusion (eosinophilic, Charcot-Leyden crystals) | Sign (rare) | Pleural effusion | Single case report | PMID 11431915 [S]: "The pleural fluid contained many Charcot-Leyden crystals" |
| Asymptomatic infection | — | — | Probably the majority of light infections | Flukes "are often asymptomatic unless in large numbers" (search snippet) |
| Extraintestinal egg embolisation (heart, brain) | Rare complication | — | Rare; reported for heterophyids generally | CDC DPDx |

- **Onset:** about 5–9 days after eating infected fish (MSD Manual; secondary sources).
- **Course:** usually mild and self-limited. Adult flukes are expelled spontaneously in animal models.
- **Severity:** depends on worm burden. Very heavy burdens occur: in Samchok, "A total of 242,119 adult flukes (average 22,010 per person" were recovered after treatment (Chai et al. 2000, PMID 10743357 [S]).
- **Quality of life:** No EQ-5D, SF-36 or other quality-of-life data were found.

## 4. Genetic / molecular information (host)

- Not applicable. There are no causal genes, pathogenic variants, modifier genes, epigenetic or chromosomal abnormalities.
- **Parasite molecular markers:** 28S rDNA and mitochondrial COI distinguish *M. yokogawai*, *M. takahashii* and *M. miyatai* (Lee et al. 2004, PMID 15381861). Cytochrome b has been used as a marker for *M. suifunensis* (PMID 33583451).

## 5. Environmental information

**Infectious agent:** *Metagonimus yokogawai* (Katsurada, 1912) (Trematoda: Digenea: Heterophyidae). I did not retrieve its NCBI Taxonomy ID.

**Life cycle (CDC DPDx)**
1. Embryonated eggs are passed in faeces.
2. They infect *Semisulcospira* snails, the first intermediate host.
3. Cercariae encyst as metacercariae in "a suitable fresh/brackish water fish," the second intermediate host.
4. Mammals or birds eat the fish and become definitive hosts.

**Fish hosts in Korea:** Over 2011–2020, "A total of 19,568 fish in 87 species were examined," and *Metagonimus* metacercariae "were detected in fish from all 44 survey areas in 9 water systems" (Sohn 2024, PMID 38443767).

**Lifestyle:** Raw-fish dishes (e.g., Korean *hoe*, Japanese sashimi of sweetfish) are the dominant behavioural exposure. No data on smoking or alcohol were found.

## 6. Mechanism / pathophysiology

**Causal chain** (from human epidemiology and rodent experiments)

1. **Eating raw or undercooked fish containing metacercariae** leads to excystation in the upper small intestine (CDC DPDx).
2. **Juvenile flukes settle in the intervillous spaces** of the duodenum, jejunum and ileum, which leads to mechanical and chemical irritation of the villous epithelium. In ICR mice, worms were found in the intervillous spaces at 6 h to 1 day post-infection, and no worm went beyond the mucosa (koreascience mouse histopathology; search snippet).
3. **The epithelial injury leads to villous atrophy and crypt hyperplasia.** Crypt cell proliferation also falls: "The villus/crypt (V/C) ratio was also decreased significantly in *M. yokogawai* infected mice," and "*M. yokogawai* induce more serious intestinal pathology than *Metagonimus* Miyata type" (Yu, Myong & Chai 1997, PMID 9446904). Reduced crypt proliferation as the cause of atrophy is the authors' inference.
4. **Brush-border damage results in altered digestive enzyme activity,** which probably leads to malabsorptive or osmotic diarrhea (Hong et al. 1991, PMID 1911629, which measured brush-border membrane enzymes). The enzyme-to-diarrhea link is inferred, not demonstrated in humans.
5. **The mucosal immune response leads to worm expulsion.** This step branches:
   - **5a. Mucosal mastocytosis.** In rats: "The average worm recovery rates were 16.2% and 13.8% on the week 1 and week 2"; "The peak level of mastocytosis was observed on the week 3 PI"; "MMCs might be involved in the expulsion process of flukes from the rat intestine" (Chai et al. 1993, PMID 8343454; [koreascience](https://koreascience.or.kr/article/JAKO199311919411625.page?lang=en)).
   - **5b. Intraepithelial lymphocytes (IELs).** "The number of IEL increased at the early stage of infection, but decreased thereafter" (Chai et al. 1994, rats, PMID 7834238 [S]).
   - **5c. Increased mucosal permeability.** This was associated with expulsion and mast-cell kinetics in ddY mice (Ohnishi et al.; search snippet, PMID not retrieved).
   - **5d. Goblet-cell hyperplasia.** This is reported for intestinal trematodes as a group. The STAT6/IL-13 dependence was shown for *Gymnophalloides seoi*, not *Metagonimus* (PMID 24327788). Treat this as inferred for *Metagonimus*.
6. **Expulsion results in spontaneous recovery of the mucosa.** In mice, worms recovered were "less than 10% after 2 weeks and almost zero after 28 weeks" (PMID 1911629 [S]). In rats, lesions peaked at days 5–15 and recovered after day 24 (search snippet).
7. **Branch: host immunosuppression leads to deep invasion.** In prednisolone-treated mice, "*Metagonimus yokogawai* was found deeply invaded into the submucosa of the small intestine," causing severe short-term mucosal destruction (Chai, Kim & Lee 1995, PMID 8591009).
8. **Branch: rare egg embolisation.** Eggs that enter the lymphatic or vascular circulation can produce extraintestinal lesions (CDC DPDx; mechanism not demonstrated for *Metagonimus* specifically).

**Immunomodulation and microbiome**
- **Microbiome:** "*Lactobacillus* species with known immunomodulatory role… were increased in the infected group" (Kim et al. 2018, mouse caecum, PMID 30149004 [S]).
- **Anti-inflammatory effect of worm protein:** "the frequencies of IFN-γ and IL-17A producing cells were significantly reduced after MYp treatment," and "MYp treatment significantly suppressed arthritis and enthesitis in the SKG mouse model" (Won et al. 2024, PMID 38369180).
- **Allergic rhinitis model:** intralymphatic *M. yokogawai* protein reduced allergic rhinitis in mice (Yang et al. 2021, PMID 33176304).

**Not available:** No studies were found on molecular pathways (KEGG or Reactome), human transcriptomics, proteomics, metabolomics, single-cell or spatial profiling, or CRISPR screens. Parasite antigens are characterised, for example a 100-kDa somatic antigen (PMID 24850966).

**Suggested GO process labels:** response to other organism; mast cell activation; inflammatory response; intestinal epithelial cell proliferation (decreased); regulation of intestinal epithelial permeability; type 2 immune response.

**Suggested CL labels:** enterocyte; intestinal crypt stem / transit-amplifying cell; mucosal mast cell; intraepithelial lymphocyte; goblet cell; eosinophil.

## 7. Anatomical structures affected

**Organs**
- Primary: small intestine, mainly the jejunum and duodenum, sometimes the ileum.
- Rare secondary sites: heart and brain (egg embolism; CDC), and the pleura (one case, PMID 11431915).
- Body system: digestive.

**Tissue and cell level:** intestinal mucosa, specifically the villous epithelium and the crypts of Lieberkühn. The submucosa is involved only in immunosuppressed hosts (PMID 8591009).

**Subcellular level:** brush-border microvilli. Suggested GO cellular component label: brush border membrane (PMID 1911629).

**Suggested UBERON labels:** small intestine; jejunum; duodenum; ileum; intestinal villus; intestinal crypt of Lieberkühn; submucosa; pleura.

**Lateralization:** not applicable. The one pleural case was right-sided.

## 8. Temporal development

- **Onset:** acute to subacute, about 5–9 days after exposure. It occurs at any age after exposure, mostly in adults.
- **Course:** usually self-limited. Rodent data show spontaneous expulsion between about 3 and 28 days (PMIDs 8343454, 1911629).
- **Chronic infection:** Re-exposure in endemic areas sustains chronic infection. The lifespan of adult worms in humans was not retrieved.
- **Remission:** spontaneous through immune expulsion, or after praziquantel treatment.
- **Critical period:** the first 1–2 weeks of infection, when mucosal damage is greatest. In immunosuppressed hosts the risk of deep invasion is higher.

## 9. Inheritance and population

- **Inheritance:** not applicable (infectious). Penetrance, anticipation, founder effects and carrier frequency are also not applicable.
- **Geographic distribution:** "Mostly the Far East, as well as Siberia, Manchuria, the Balkan states, Israel, and Spain" (CDC). The European records have been questioned: "Molecular evidence of the absence of *Metagonimus yokogawai*… in Europe" (PMID 37572128). The European species are *M. romanicus* and *M. ciureanus*, whose "zoonotic significance… appears to be low in Europe" (Scholz et al. 2024, PMID 38551578).
- **Korea, national level:** "1.2% egg positive rate in 1981, 1.0% in 1986, and 0.3% in 1992 and 1997" (search snippet from a Korean survey review). In the 2012 (8th) national survey, the all-parasite egg-positive rate was 2.6%. I did not retrieve the Metagonimus-specific 2012 figure.
- **Korea, endemic foci:**
  - Samchok: "The egg positive rate of *M. yokogawai* was 29.7%" (PMID 10743357 [S]).
  - Tamjin River: "egg positive rate of all helminths was 50.0%, and that of *M. yokogawai* was 37.5%"; worm burdens "appeared to have decreased remarkably, although the prevalence did not decrease at all" (Lee et al. 2008, PMID 19127339 [S]).
  - Boseong River: 28 of 115 residents (24.3%) were positive (Chai et al. 2015, PMID 25944352).
- **Global burden:** Heterophyids as a group affect more than 7 million people (PMID 32095640). No GBD figures exist for metagonimiasis specifically.
- **Historical:** Ancient DNA has been found in faeces from 16th–17th-century Joseon-period mummies (PMIDs 33351947, 34731404).

## 10. Diagnostics

- **Stool microscopy (standard):** "Diagnosis is based on the microscopic identification of eggs in the stool." The eggs are "indistinguishable from those of *Heterophyes heterophyes*" and resemble *Clonorchis* and *Opisthorchis* eggs (CDC DPDx). Egg dimensions were not captured from the CDC page.
- **Species confirmation:** Adult worms are recovered after anthelmintic treatment and purging, or at autopsy. The ventral sucker sits "to the side of the midline" (CDC).
- **Molecular methods:**
  - COI and 28S rDNA PCR and sequencing on faeces (PMIDs 15381861, 41834484).
  - A duplex PCR for *M. yokogawai* and *Haplorchis taichui* (PMID 26541032).
  - Commercial multiplex fecal PCR panels are being evaluated in travel clinics (PMID 42908692; title only).
- **Serology:** Antigenic fractions that react with patient sera exist (PMID 8512898) and a 100-kDa antigen has been characterised (PMID 24850966). No validated commercial serological test was found.
- **Blood count:** Eosinophilia is supportive but non-specific.
- **Not applicable:** imaging, electrophysiology, host genetic testing (WGS, WES, panels, CMA, karyotype) and omics diagnostics. No standardised diagnostic criteria were found.
- **Differential diagnosis:** heterophyiasis (*Heterophyes*, *Haplorchis*); clonorchiasis and opisthorchiasis (similar eggs but biliary disease); echinostomiasis; gymnophalloidiasis; giardiasis; other causes of infectious diarrhea.
- **Screening:** Stool surveys of riverside residents in endemic areas are used, as in the Korean national and river-basin surveys.

## 11. Outcome / prognosis

- **Prognosis:** generally excellent. No mortality data specific to metagonimiasis were retrieved, and deaths would be expected only after rare extraintestinal egg embolism (CDC).
- **Morbidity:** gastrointestinal symptoms that scale with worm burden. No data on disability or quality of life exist.
- **Complications (rare):** egg embolism to the heart or brain; eosinophilic pleural effusion (PMID 11431915); severe invasion in immunosuppressed hosts (animal data, PMID 8591009).
- **Recovery:** complete with treatment. Spontaneous expulsion also occurs.
- **Prognostic factors:** worm burden and host immune status, which is inferred from the animal data. No prognostic biomarkers were found.

## 12. Treatment

- **Praziquantel is the drug of choice.** "*Dibothriocephalus* and *Metagonimus* are mainly treated with praziquantel" (Cong & Elsheikha 2021, PMID 34211350). "Praziquantel has been proved to be highly effective against most of the patients infected with heterophyid flukes" (PMID 32095640).
- **Clinical trial data:** a Korean trial in 156 patients reported cure rates of **85.0% with a single 10 mg/kg dose** and **88.0% with 20 mg/kg**. Egg reduction rates across the drugs tested were 80.2–100%, and two doses of 20 mg/kg cured all 10 patients treated that way. This comes from the "Anthelmintic effects of various drugs against metagonimiasis" record ([bvsalud wpr-66923](https://search.bvsalud.org/gim/resource/en/wpr-66923)). I did not retrieve its authors, year or PMID, because the page returned 403.
- **Mechanism:** praziquantel disrupts the tegument and causes muscle contraction. Its ultrastructural effects on *M. yokogawai* are described by Mehlhorn et al. 1983 (PMID 6338885).
- **Suggested NCIT label:** Praziquantel.
- **Pharmacogenomics:** none specific to this disease.
- **Supportive care:** fluids and symptomatic treatment of diarrhea.
- **Not applicable:** gene, cell, RNA, targeted or immunotherapy; surgery; rehabilitation.
- **Clinical trials:** no registered NCT trials were found.
- **Adverse effects:** the usual transient praziquantel effects (abdominal discomfort, dizziness). No disease-specific adverse-event data were retrieved.

## 13. Prevention

- **Primary prevention:**
  - Avoid raw, undercooked or lightly salted freshwater fish, especially sweetfish.
  - Cook fish thoroughly.
  - Run health education in riverside communities.
- **Secondary prevention:** stool surveys and treatment of positive residents in endemic river basins. Korean control efforts reduced worm burdens even where prevalence persisted (PMID 19127339).
- **Public health:** sanitation to stop faeces reaching rivers; surveillance of fish for metacercariae (PMID 38443767).
- **Not applicable:** vaccines, genetic counselling and chemoprophylaxis. No vaccine exists.

## 14. Other species / natural disease

- **Definitive hosts:** fish-eating mammals such as cats and dogs, and birds (CDC). Other reported hosts:
  - experimentally infected domestic ducks (PMID 19897304);
  - raccoon dogs, for *M. hakubaensis* (PMID 33840724);
  - domestic cats, for *M. romanicus* in Europe (PMID 41767607).
- **Zoonosis:** yes. Fish are an obligatory intermediate host, and reservoir mammals sustain transmission.
- **Not applicable:** breed predisposition (VBO), OMIA entries and orthologous genes.

## 15. Model organisms

| Model | Findings | Recapitulation and limits | PMID |
|---|---|---|---|
| ICR mice (oral metacercariae) | Villous atrophy, crypt hyperplasia, lower V/C ratio and PCNA changes; rapid expulsion | Reproduces acute mucosal pathology. Mice are a less permissive host and clear worms quickly | 9446904; 1911629 |
| Prednisolone-immunosuppressed ICR mice | Worms invade the submucosa; severe mucosal destruction | Models the immunocompromised host | 8591009 |
| Sprague-Dawley rats | Mast cells peak at week 3; IELs change over time; lesions worst at days 5–15 | Good model for expulsion mechanisms | 8343454; 7834238 |
| Mice (microbiome) | Caecal *Lactobacillus* increases | Host–microbe interaction | 30149004 |
| SKG mice / human PBMCs; allergic rhinitis mice | Worm protein suppresses Th1/Th17 responses and arthritis | Helminth-therapy research, not a disease model | 38369180; 33176304 |
| Hamsters, dogs | Used to obtain adult worms for taxonomy | — | 9446902 |

- **Genetic models:** no knockout or transgenic models specific to *Metagonimus* were found. STAT6-dependent goblet-cell expulsion has been shown only for the related fluke *G. seoi* (PMID 24327788).
- **Overall limitation:** rodents clear the infection faster than humans, and no chronic heavy-burden human-like model was found.

---

### Key sources
- [CDC DPDx – Metagonimiasis](https://www.cdc.gov/dpdx/metagonimiasis/index.html)
- [Chai & Jung 2017, PMC7034020](https://pmc.ncbi.nlm.nih.gov/articles/PMC7034020) (PMID 32095640)
- [Shimazu & Kino 2015, PMC4635838](https://pmc.ncbi.nlm.nih.gov/articles/PMC4635838) (PMID 26537043)
- [Chai et al. 1993, rat mucosal mast cells (koreascience)](https://koreascience.or.kr/article/JAKO199311919411625.page?lang=en)
- [Korean riverside survey, PMC2612618](https://pmc.ncbi.nlm.nih.gov/articles/PMC2612618)
- [Mahidol SEAMEO 1991, intestinal trematodes in Korea](https://www.tm.mahidol.ac.th/seameo/1991-22-suppl/38-163-170.pdf)
- [MSD Manual – Heterophyiasis](https://msdmanuals.com/professional/infectious-diseases/trematodes-flukes/heterophyiasis-and-related-trematode-infections)
- [bvsalud wpr-66923, anthelmintic trial](https://search.bvsalud.org/gim/resource/en/wpr-66923)
- [Europe PMC REST API](https://www.ebi.ac.uk/europepmc/webservices/rest/search), used for these records: 8591009, 9446904, 8343454, 7834238, 1911629, 10743357, 19127339, 25944352, 30149004, 38369180, 33176304, 38443767, 38551578, 35643322, 41834484, 11431915, 34211350

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 36 |
| Resolved | 36 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 20 |
| Quoted claims found in source | 15 |
| Quoted claims **not** found in source | 5 |
| References weighed for topical relevance | 36 |
| On topic | 27 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

4 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:35643322` *(abstract only)*: "10 species of *Metagonimus* are still distributed in Japan… we propose *M. saitoi* n. sp., *M. kogai* n. sp., *M. shimazui* n. sp., and *M. kinoi* n. sp."
  - closest text in source: "The present survey resolves a long-standing controversy on the microtaxonomy of Metagonimus in Japan since the first discovery of Metagonimus yokogawai in 1912, and shows that 10 species of Metagonimus are still distributed in Japan, although human metagonimiasis is almost eradicated."
- `PMC:PMC2612618` *(abstract only)*: "Many of the infected people admitted that they had eaten raw freshwater fish (*Plecoglossus altivelis*) caught around this area"
  - closest text in source: "The Tamjin River which flows from Jangheung-gun via Gangjin-gun to the South Sea was reported to be a highly endemic area of Metagonimus yokogawai infection in 1977 and 1985"
- `PMID:30149004` *(abstract only)*: "*Lactobacillus* species with known immunomodulatory role… were increased in the infected group"
  - closest text in source: "Furthermore, several Lactobacillus species with known immunomodulatory role in immune-mediated diseases were increased in the infected group."
- `PMID:37572128` *(abstract only)*: "Molecular evidence of the absence of *Metagonimus yokogawai*… in Europe"
  - closest text in source: "In the present study, we provided DNA-based evidence that metacercariae of Metagonimus, which are commonly found in the scales of various cyprinoids in Central Europe (Danube River in Hungary) do not belong to M"
- `PMID:38551578`: "zoonotic significance… appears to be low in Europe"
  - closest text in source: "ciureanus is not clear, but appears to be low in Europe"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 1 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |

Every term resolved, and every label the report gave matched.