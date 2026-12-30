---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-30T17:15:00.010495'
end_time: '2026-12-30T17:25:38.443147'
duration_seconds: 638.43
template_file: templates/disease_pathophysiology_research.md
template_variables:
  disease_name: Congenital myopathy 26
  mondo_id: MONDO:0979229
  category: Mendelian
  causal_genes: TUBA4A
  omim_id: OMIM:621225
  synonyms: CMYO26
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
  - claude-opus-5-6
  web_search_requests: 8
  num_turns: 37
  total_cost_usd: 2.2671037949999997
  session_id: e0555c03-b78a-4fef-b123-0414edeb278c
  stop_reason: end_turn
  permission_denials: 4
  denied_tools:
  - Bash
  tool_calls: 186
  retrieval_calls: 182
  assistant_text_blocks: 5
citation_count: 34
reference_validation:
  total_references: 19
  verified: 18
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.053
  quotes_checked: 1
  quotes_valid: 1
  relevance_assessed: 18
  on_topic: 8
  off_topic: 2
  off_topic_references:
  - PMID:30760556
  - PMID:36026602
  unresolved_references:
  - DOI:10.1101/2025.06.26.25330266
  needs_review: true
  validator_version: 0.8.0
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Congenital myopathy 26
- **MONDO ID:** MONDO:0979229 (if available)
- **Causal gene(s):** TUBA4A
- **OMIM:** OMIM:621225
- **Synonyms:** CMYO26
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Congenital myopathy 26** covering all of the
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

Shell fetches need approval here, so I'll read the pages with the web-fetch tool instead.

## Report: Johari et al., TUBA4A myo-tubulinopathies

**Source actually read:** the Brain version could not be fetched. Europe PMC (`https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13524141/fullTextXML`) returned HTTP 500, which I treated as a permanent failure and did not retry. I read the medRxiv v1 preprint at `https://pmc.ncbi.nlm.nih.gov/articles/PMC12262762/` (doi 10.1101/2025.06.26.25330266, posted 2025 Jun 28). That page says a peer-reviewed Brain version exists at `https://pmc.ncbi.nlm.nih.gov/articles/PMC13524141/`. I did not fetch it. Numbers may differ in the published version.

**Read status:** I read the PMC preprint verbatim from the start of the Abstract through the Discussion, Conclusion, Funding, and the start of the references. This covers Abstract, Introduction, Methods, Results, Tables 1–3, figure legends, and Discussion. I did not read the last ~26k characters (references 33–62 and associated data) verbatim. Those were not needed. The tool's model summaries were not used; everything below comes from verbatim text unless marked otherwise.

Quotes are under 125 characters each. The source is a non-preapproved preprint, so I have kept quotation to a minimum.

---

### 1. Direct answers to your specific questions

- **Arg105Cys / Arg320Cys are not ALS control variants.** They are ALS-causing comparators from Smith et al. 2014, used only in the COS1 assay. They are not in the 13-variant cohort. Methods: "previously identified TUBA4A ALS-causing substitution p.(Arg105Cys) and p.(Arg320Cys)." The paper does not report their population or control frequencies, and the text does not say whether they were seen in ALS controls.
- **Which variant was previously reported?** The paper names two prior reports, not one:
  - *Leu227Phe* was reported as de novo in two Chinese myopathy probands (Wan et al. 2024). Results: "This same substitution was recently identified to have arisen de novo in two myopathy probands in China."
  - *Glu284Lys* was reported in heterozygous zygotic arrest and infertility (refs 14, 43). Discussion: "This variant has previously been reported in relation to human zygotic arrest."
  - The other variants are not described as previously reported.
- **Gly354Asp / Ser241Phe assignment is internally inconsistent.** Results say Pat.21 has Ser241Phe and Pat.22/23 have Gly354Asp. Table 3 lists Ser241Phe under Pat.21, Gly354Asp under Pat.22/23, but its footnote says Pat.22/23 carry Ser241Phe. The Discussion says Pat.21 carries Gly354Asp. The paper does not resolve this.

### 2. Variant table (Table 3, verbatim; all gnomAD v4.1.0 = 0)

NM_006000.3. "Multisystem" = multisystem proteinopathy. Per the Results, all variants are in exon 4 except Gln11His and Ala12Thr (exon 2). Nine are in the GTPase domain and four in the C-terminal domain.

| c./p. | Zygosity | Inheritance / patients | Phenotype | ACMG |
|---|---|---|---|---|
| c.33G>C p.(Gln11His) | het | de novo, Pat.24 | Multisystem | LP |
| c.34G>A p.(Ala12Thr) | hom | AR, Pat.26 | Multisystem | VUS |
| c.536C>T p.(Thr179Ile) | het | AD family Pat.2 (4 affected [1 family]); sporadic Pat.5 | Myopathy | P |
| c.679C>T p.(Leu227Phe) | het | de novo Pat.7; sporadic Pat.6 | Myopathy | P |
| c.722C>T p.(Ser241Phe) | hom | AR, Pat.21 (footnote says Pat.22/23) | Myopathy | P |
| c.760G>C p.(Glu254Gln) | het | sporadic Pat.9 | Myopathy | LP |
| c.760G>A p.(Glu254Lys) | het | de novo Pat.8 | Myopathy | P |
| c.761A>G p.(Glu254Gly) | het | de novo Pat.10 | Myopathy | P |
| c.761A>C p.(Glu254Ala) | het | sporadic Pat.11 | Myopathy | P |
| c.849C>G p.(His283Gln) | het | sporadic Pat.12 | Myopathy | LP |
| c.850G>A p.(Glu284Lys) | het | AD family Pat.15–18 (11 affected [3 families]); sporadic Pat.13, 14 | Myopathy | VUS |
| c.1049G>T p.(Gly350Val) | het | de novo Pat.25 | Myopathy | P |
| c.1061G>A p.(Gly354Asp) | hom | AR, Pat.22/23 (sibs) | Myopathy | P |

Totals: 3 LP, 8 P, 2 VUS (13 variants). Results: "classification of eight VUSs could be upgraded to 'pathogenic'... three variants to 'likely pathogenic.' Two variants... remained as VUS."

### 3. Per-patient data

The per-patient clinical table is not in the paper. It is in Supplementary Data 1, "available upon request." Known per-patient facts from the text:

- **Pat.7** (Leu227Phe, de novo): fatigability. Decrement up to 17% in ulnar nerve. Salbutamol 0.1–0.3 mg/kg/day for 2–3 months with no improvement.
- **Pat.8** (Glu254Lys, de novo): male, 0–5 years at biopsy/EM.
- **Pat.9** (Glu254Gln, sporadic): male, 0–5 months at EM. Died in the first year.
- **Pat.10** (Glu254Gly, de novo): died in the first year.
- **Pat.21** (homozygous, Ser241Phe per Results): onset in first year; not fatal in that year. Fatigability with decrement on RNS. Parents heterozygous, asymptomatic.
- **Pat.22/23** (sibs, homozygous Gly354Asp per Results): onset in first year; not fatal in that year. Decrement on ulnar and accessory nerve RNS. Pyridostigmine; "Both patients showed improved muscle function post-treatment."
- **Pat.24** (Gln11His, de novo): "mild early-onset cerebellar atrophy along with a myofibrillar myopathy (MFM)."
- **Pat.25** (Gly350Val, de novo): no decrement in ulnar or ocular muscle; deltoid decrement up to 22%. Did not respond well to salbutamol.
- **Pat.26** (Ala12Thr, homozygous): onset 56–60 years. MFM with "late-onset ataxia with cerebellar atrophy." Child is a heterozygous carrier with idiopathic epilepsy and no neuromuscular issues. A healthy sibling had a normal genotype.

ACMG per patient: see Table 3 above. The per-patient clinical table (sex, onset, weakness pattern, respiratory support, CK, death, ambulation) is unavailable in this preprint.

### 4. Summary counts (Table 1, n = 21 with clinical data, 19 families)

Verbatim Table 1 values, shown as x/y (%):

- **Onset:** at birth 4/21 (19%); childhood 11/21 (52%); 18–30 years 2/21 (10%); 30–60 years 4/21 (19%). Mean 15.1 years (range 0–60).
- **Sex:** male 11/21 (52%); female 10/21 (48%).
- **Non-ambulant:** 10/18 (56%).
- **Axial weakness:** 18/19 (95%). Quote: "Axial muscle weakness was a consistent feature in our myo-tubulinopathy cohort (18/19)."
- **Facial weakness:** 9/20 (40%). **Ptosis:** 6/20 (25%). Ophthalmoplegia in 2 individuals and ophthalmoparesis in 1 (text).
- **Respiratory involvement:** 15/19 (79%).
- **Distal UL and LL (MRC 4–5 / 2–3 / 0–1):** 11/20, 4/20, 5/20 for each.
- **Proximal UL:** 7/20, 8/20, 5/20. **Proximal LL:** 7/20, 7/20, 6/20.
- **Asymmetry:** 2/21 (10%) in the table. The text gives 9%.
- **Inheritance (families, n = 19):** AD 4 (21%); AR 3 (16%); de novo 5 (26%); sporadic 7 (47%).
- **CK:** available in 21; three normal. Mean 1,468.5 IU/L (range 143–2,794).

**Internal inconsistencies to note:**
- Sporadic cases: Table 1 gives 7/19. The Discussion says "12 cases had sporadic occurrence." The Results say "nine" with undetermined inheritance.
- p62 denominator: Table 1 gives 5/5. Results say "All examined cases (n=4)." Discussion says n = 5. Methods list six patients stained for aggregate pathology.
- Type 1 fibre predominance: Results say six biopsies. Table 2 shows five "Y."

### 5. Cardiac

Only one sentence, in the Abstract: "Cardiac function remained preserved across the cohort." No cardiac methods, data, or denominator are given.

### 6. EMG / decrement / NCS

- Methods: NCS and needle EMG "were obtained for most patients." No EMG or NCS findings are reported.
- Only repetitive nerve stimulation is reported (Discussion): decrement in Pat.7 (up to 17%, ulnar), Pat.25 (up to 22%, deltoid; none in ulnar or ocular), and the homozygous Pat.21/22/23 (ulnar and accessory nerves).

### 7. Scoliosis, contractures, rigid spine

Not mentioned in the Methods, Results, or Discussion read verbatim.

### 8. MRI

Results: "fatty degeneration of gluteus minimus and erector spinae and often preserved gluteus maximus muscles" (Fig. 1B, six patients shown). Cerebellar atrophy is reported only in Pat.24 and Pat.26 (Discussion). Overall "axial and paraspinal muscle weakness was observed as the most common feature."

### 9. Muscle biopsy

- **n = 13 biopsies** (Table 2), with all 13 showing fibre-size variation. Table 1 histopathology: internal nuclei 11/13 (85%); autophagic vacuoles 4/13; myofibrillar disorganisation 4/13; nemaline bodies 4/13. Endomysial fibrosis 9 (Table 2 count). Spheroid bodies 5. Cores 3.
- **p62:** "p62 positive accumulations" 5/5 (Table 1). Discussion: "p62 positive accumulations are observed in all patients in whom p62 staining was performed (n = 5)."
- **TDP-43 (phospho):** 3/3 in Table 1. Results: "pronounced phosphorylated TDP-43 accumulations in some biopsies and not in others." This is variable, not uniform.
- **TUBA4A:** staining was done in six patients (Pat.5, 8, 9, 11, 12, 24). Result: "heterogenous levels of TUBA4A positive accumulations." Discussion names Pat.8, 9 and 11 as TUBA4A-positive. No count is given.
- **Nemaline bodies by EM:** Pat.9, 12, 25, 26.

### 10. EM microtubule diameter

- Samples: Pat.8 (Glu254Lys) and Pat.9 (Glu254Gln) vs two age-matched control biopsies. Methods: "Ten microtubules were identified in these two patients and only five in controls."
- Result: "significantly thicker microtubules myofibres in patient muscle compared to age-matched healthy controls (p < 0.0001)."
- Actual diameters are not given in the text (figure only). The Discussion says "significantly dilated microtubules" in Pat.8 and Pat.9.
- Sample sizes are very small.

### 11. Cell-model results (COS1, HA-tagged, overexpression)

Verbatim: "Overexpression of wildtype TUBA4A led to an abnormal TUBA4A localisation pattern in ~53% of the cells."

- Glu254Gly ~47%; Glu254Lys ~56%; Glu254Ala ~23%; Glu254Gln ~26%.
- ~87–100% abnormal for Thr179Ile, Leu227Phe, Ser241Phe, Arg320Cys and Gly354Asp.
- Arg105Cys was transfected and described as abnormal in Fig. 4A, but no percentage is given in the text.
- Wild-type baseline of ~53% is high for a control.
- Statistics: two-way ANOVA with Tukey post hoc (Methods). Experiments done in triplicate. The Results give no p-values for localisation.

### 12. Mechanism: demonstrated vs proposed

**Demonstrated (correlational, overexpression or patient tissue):**
- Abnormal localisation of several variants in COS1 cells (above).
- p62-positive accumulations in patient myofibres.
- Thicker microtubules by EM in two patients (n small).

**Computational only:**
- FoldX: "only the p.(Leu227Phe) substitution has a significant decrease in free energy > 1.6 kcal/mol." Ser241Phe showed a significant increase, which the authors say may predict increased stability and is uncertain.
- Aggrescan 4D: Glu254Ala and Glu254Gly increased predicted aggregation. Leu227Phe did not.

**Proposed, not demonstrated:**
- Gln11 and Ala12 near the α-tubulin non-exchangeable GTP site. Quote: "may impair GTP binding and thereby destabilise the TUBA4A structure or its interaction with the β-tubulin."
- "Tubulin code" explanation for phenotype diversity.
- Autophagic disturbance, which the authors say is "not the sole contributor" and is inferred from p62.
- For Glu254: "While variants at this hotspot may promote aggregation, and possibly impact tubulin dimerisation, the exact pathomechanism... requires further investigation."

### 13. Homozygous variants and family data

Verbatim: "The parents of these three patients were heterozygous carriers and did not manifest any symptoms of neuromuscular disease." This refers to the parents of Pat.21, 22 and 23. Carriers are therefore described as asymptomatic in the paper, but no examination details are given.

Pat.26's child is a heterozygous carrier with idiopathic epilepsy and no neuromuscular issues. A healthy sibling had the normal genotype.

### 14. Treatments

- **Pyridostigmine:** given to the homozygous patients with fatigability and decrement. Both improved.
- **Salbutamol:** Pat.7 had no improvement. Pat.25 responded poorly.
- No other treatments are described.

### 15. Prognosis

- Two infants died in the first year: Pat.9 (Glu254Gln) and Pat.10 (Glu254Gly). Results: "Two of these variants... were identified in the patients who died within the first year of life."
- Non-ambulant 10/18 (56%).
- Glu284Lys (13 affected, 5 families) is described as mild.
- No long-term outcome series is reported. The authors say CNS involvement "cannot be excluded at a later age" in the 17/19 families without CNS history.

### 16. Limitations

- Per-patient clinical data are restricted to Supplementary Data 1 and are not available here. Data availability: "this section has been removed from the preprint version."
- Nine sporadic heterozygous cases had no familial DNA to clarify inheritance.
- Ascertainment is "largely focused on myopathic cases from neuromuscular disease cohorts."
- Overexpression cell assay: wild-type shows ~53% abnormal localisation. The authors note "the limitations of in vitro over-expression assays" and divergence between computational, cellular and clinical findings.
- EM: only two patients and two controls. Diameters not reported numerically.
- Denominators vary (Table 1 says so). Abstract says 31 affected individuals; Table 1 aggregates 21.
- Several internal inconsistencies noted above (Gly354Asp/Ser241Phe assignment, sporadic count, p62 n, asymmetry 9% vs 10%).
- The paper's own Table 3 and footnote disagree on Pat.22/23.
- A FLNC variant (p.(Thr2419Met)) was earlier suggested for Pat.26; ClinVar lists it as "likely benign" and the authors judge it unlikely to be the sole cause.

### Files and URLs read

- `https://pmc.ncbi.nlm.nih.gov/articles/PMC12262762/` (read verbatim, three offset passes: 0, 39941, 79882)
- Not read: `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13524141/fullTextXML` (HTTP 500, permanent per policy; resending the URL would fail the same way)
- Not fetched: `https://pmc.ncbi.nlm.nih.gov/articles/PMC13524141/` (peer-reviewed Brain version, linked from the preprint page). I can fetch it if you want the published numbers.

I have the clinical, variant, mouse-model and care-guideline sources. Ontology IDs are still being checked, and I'm running one last search for newer TUBA4A cases before I write the report.

All 49 queries were run (exact first, then without `exact` where exact returned nothing). Two CHEBI and NCIT lookups still need attention, noted below the table. No JSON `is_obsolete` field appears in these responses, so "false" comes from the `isObsolete` facet counts in each response.

| Ontology | Query label | obo_id | Label returned | Obsolete | Notes |
|---|---|---|---|---|---|
| HP | Axial muscle weakness | HP:0003327 | Axial muscle weakness | false | exact |
| HP | Respiratory insufficiency due to muscle weakness | HP:0002747 | Respiratory insufficiency due to muscle weakness | false | exact |
| HP | Loss of ambulation | HP:0002505 | Loss of ambulation | false | exact |
| HP | Nemaline bodies | HP:0003798 | Nemaline bodies | false | exact |
| HP | Endomysial fibrosis | HP:0100297 | Increased endomysial connective tissue | false | matched via exact synonym; label differs |
| HP | Fatigable weakness | HP:0003473 | Fatigable weakness | false | exact |
| HP | Decremental response of compound muscle action potential to repetitive nerve stimulation | HP:0003403 | EMG: decremental response of compound muscle action potential to repetitive nerve stimulation | false | exact gave 0; found without exact; label differs |
| HP | Facial palsy | HP:0010628 | Facial palsy | false | exact |
| HP | Cerebellar atrophy | HP:0001272 | Cerebellar atrophy | false | exact |
| HP | Ataxia | HP:0001251 | Ataxia | false | exact |
| HP | Seizure | HP:0001250 | Seizure | false | exact |
| HP | Hypotonia | HP:0001252 | Hypotonia | false | exact |
| HP | Autophagic vacuoles | HP:0003736 | Autophagic vacuoles | false | exact |
| HP | Infantile onset | HP:0003593 | Infantile onset | false | exact |
| HP | Congenital onset | HP:0003577 | Congenital onset | false | exact |
| HP | Autosomal recessive inheritance | HP:0000007 | Autosomal recessive inheritance | false | exact |
| HP | Type 1 muscle fiber predominance | HP:0003803 | Type 1 muscle fiber predominance | false | exact |
| HP | Paraspinal muscle atrophy | none | none | n/a | 0 results with and without exact |
| GO | protein ubiquitination | GO:0016567 | protein ubiquitination | false | exact |
| GO | autophagy | GO:0006914 | autophagy | false | exact; also returned GO:0016236 macroautophagy (broad synonym "autophagy"), false |
| GO | microtubule polymerization | GO:0046785 | microtubule polymerization | false | exact |
| GO | sarcomere organization | GO:0045214 | sarcomere organization | false | exact |
| GO | myofibril assembly | GO:0030239 | myofibril assembly | false | exact |
| GO | Z disc | GO:0030018 | Z disc | false | exact |
| GO | neuromuscular junction | GO:0031594 | neuromuscular junction | false | exact |
| GO | autophagosome | GO:0005776 | autophagosome | false | exact |
| CL | skeletal muscle fiber | CL:0008002 | skeletal muscle fiber | false | exact |
| CL | Purkinje cell | CL:0000121 | Purkinje cell | false | exact |
| CL | oocyte | CL:0000023 | oocyte | false | exact |
| CL | megakaryocyte | CL:0000556 | megakaryocyte | false | exact |
| UBERON | skeletal muscle tissue | UBERON:0001134 | skeletal muscle tissue | false | exact |
| UBERON | gluteus minimus | UBERON:0008521 | gluteus minimus | false | exact |
| UBERON | erector spinae muscle group | UBERON:0002462 | erector spinae muscle group | false | exact |
| UBERON | neuromuscular junction | none | none | n/a | no UBERON term; the only hit is GO:0031594 (IRI is GO_, though the UBERON filter returned it) |
| UBERON | cerebellum | UBERON:0002037 | cerebellum | false | exact |
| NCIT | Physical Therapy | NCIT:C15302 | Physical Therapy | false | exact |
| NCIT | Noninvasive Ventilation | NCIT:C171457 | Non-Invasive Mechanical Ventilation | false | exact gave 0; found without exact; matched via exact synonym "Non-Invasive Ventilation" |
| NCIT | Genetic Counseling | NCIT:C15240 | Genetic Counseling | false | exact |
| NCIT | Pyridostigmine | NCIT:C76139 | Pyridostigmine | false | exact |
| NCIT | Albuterol | NCIT:C215 | Albuterol | false | exact |
| NCIT | Amifampridine | NCIT:C82687 | Amifampridine | unclear | the isObsolete facet shows both false and true for this single hit; check the record directly |
| NCIT | Spinal Fusion | NCIT:C157986 | Spinal Fusion | false | exact |
| NCIT | Occupational Therapy | NCIT:C121351 | Occupational Therapy | false | exact; 3 docs returned, others NCIT:C217383 (Diagnostic Occupational Therapy) and NCIT:C212692 (Occupational Therapy Service Type), both false |
| NCIT | Speech Therapy | none exact; closest NCIT:C19177 | Speech Therapist | unclear | exact gave 0; without exact, 5 hits (top: NCIT:C19177, NCIT:C212785 Speech Therapist Service Type, NCIT:C205598 Speech Therapist Assistant); facet shows one obsolete=true among the 5, not identified |
| NCIT | Respiratory Therapy | NCIT:C15322 | Respiratory Therapy | false | exact |
| CHEBI | pyridostigmine | CHEBI:8665 | Pyridostigmine | false | exact |
| CHEBI | albuterol | not verified | n/a | n/a | WebFetch timed out twice (30s, no response); retry it later |
| CHEBI | 3,4-diaminopyridine | none | none | n/a | 0 results with and without exact |
| CHEBI | GTP | CHEBI:15996 | GTP | false | exact; also returned CHEBI:37565 GTP(4-), false |

Still open: the CHEBI albuterol lookup, which timed out on both attempts. The NCIT Amifampridine and Speech Therapy obsolete status is ambiguous from the facets alone.

Pages read: `https://www.ebi.ac.uk/ols4/api/search?q=...` for each query above, with the query strings as given in the request.

# Congenital myopathy 26 (CMYO26; TUBA4A; MONDO:0979229; OMIM:621225)

## Scope and reading notes

Congenital myopathy 26 is a skeletal-muscle disease caused by heterozygous germline missense variants in ***TUBA4A*** (tubulin alpha 4a, 2q35). The founding report described two unrelated Chinese patients with the same de novo variant, c.679C>T (p.Leu227Phe) (Wan 2024, [PMID 38413182](https://pubmed.ncbi.nlm.nih.gov/38413182/)). The evidence base is small: two founding patients, one multicentre cohort, one adult case report, one laboratory poster and one mouse model.

**Interpretation used.** I treat two tiers separately:
- **Core CMYO26:** infantile or neonatal onset, heterozygous, mostly p.Leu227Phe.
- **Wider "TUBA4A myo-tubulinopathy":** includes adult-onset, homozygous and multisystem cases. Whether these belong in the CMYO26 entry is a lump/split decision (see "Curation decisions").

**What was and was not read**

| Source | Access |
|---|---|
| Wan 2024 (founding paper) | Abstract, plus structured patient records derived from it (HPO annotations and phenopackets). Full text is paywalled. |
| Johari 2026, *Brain* | Abstract only. Cohort detail comes from its **medRxiv preprint** ([PMC12262762](https://pmc.ncbi.nlm.nih.gov/articles/PMC12262762/)), so numbers may differ in the final paper. |
| Milone 2026 (case report) | Abstract only |
| Hines 2026 (mouse) | Abstract, preprint text and part of the journal version |
| OMIM, PubMed, PanelApp pages | Blocked. PanelApp content is cited from search results only. |

Quotes were extracted through a page-reading tool. Check them against PubMed before using them as exact snippets.

---

## 1. Disease information

**Overview.** The Disease Ontology describes it as "A congenital myopathy characterized by limb muscle weakness and mild motor delay apparent from infancy" ([DOID:0061257](https://disease-ontology.org/term/DOID:0061257/owl)). UniProt records autosomal dominant inheritance, with myofibrillar disorganisation and rimmed vacuoles on biopsy ([P68366](https://rest.uniprot.org/uniprotkb/P68366.txt)).

| Identifier | Value | Source |
|---|---|---|
| MONDO | MONDO:0979229 | [Monarch](https://api-v3.monarchinitiative.org/v3/api/entity/MONDO:0979229) |
| OMIM phenotype / gene | 621225 / 191110 | Monarch; [HGNC](https://rest.genenames.org/fetch/symbol/TUBA4A) |
| DOID | DOID:0061257 | Disease Ontology |
| GARD / MedGen / UMLS | GARD:0028107 / 1876488 / C6012732 | Monarch |
| Parent terms | MONDO:0019952 (congenital myopathy); MONDO:0700223 (hereditary skeletal muscle disorder) | Monarch |
| Orphanet disease, ICD-10/11, MeSH | No disease-specific code found | – |

**Synonyms.** CMYO26; "myopathy, congenital, type 26" ([LOVD](https://databases.lovd.nl/shared/diseases/07251), search listing). "Myo-tubulinopathy" is a broader term introduced by Johari et al.

**Information source.** Published individual patients and one research cohort, not EHR or registry data.

---

## 2. Etiology

- **Cause:** monogenic, through germline *TUBA4A* missense variants.
- **Genetic risk:** most early-onset cases with parental testing are de novo. In the wider cohort, inheritance was dominant, recessive or de novo (Johari 2026, [PMID 41678358](https://pubmed.ncbi.nlm.nih.gov/41678358/)).
- **Environmental risk, protective factors, gene–environment interaction:** no evidence found for any of these.

---

## 3. Phenotypes

### 3a. Core CMYO26: the two founding patients

Both patients were female. Patient 1 had infantile onset and was last seen at 14 years. Patient 2 had neonatal onset and was last seen at 6 years. Data are from the [HPO annotations](https://ontology.jax.org/api/network/annotation/OMIM:621225) and the phenopackets for [Patient 1](https://raw.githubusercontent.com/monarch-initiative/phenopacket-store/main/notebooks/TUBA4A/phenopackets/PMID_38413182_Patient_1.json) and [Patient 2](https://raw.githubusercontent.com/monarch-initiative/phenopacket-store/main/notebooks/TUBA4A/phenopackets/PMID_38413182_Patient_2.json), all derived from PMID 38413182.

| Phenotype | HPO | Count | Type |
|---|---|---|---|
| Motor delay | HP:0001270 | 2/2 | Sign |
| Proximal upper limb weakness | HP:0008997 | 2/2 | Sign |
| Distal upper limb weakness | HP:0008959 | 2/2 | Sign |
| Proximal lower limb weakness | HP:0008994 | 2/2 | Sign |
| Distal lower limb weakness | HP:0009053 | 2/2 | Sign |
| Waddling gait | HP:0002515 | 2/2 | Sign |
| Diminished deep tendon reflex | HP:0001315 | 2/2 | Sign |
| High palate | HP:0000218 | 2/2 | Sign |
| Elevated circulating CK | HP:0003236 | 2/2 | Laboratory |
| EMG: myopathic abnormalities | HP:0003458 | 2/2 | Electrophysiology |
| Fatty replacement of skeletal muscle | HP:0012548 | 2/2 | Imaging |
| Rimmed vacuoles | HP:0003805 | 2/2 | Biopsy |
| Z-band streaming | HP:0020203 | 2/2 | Biopsy |
| Increased variability in muscle fiber diameter | HP:0003557 | 2/2 | Biopsy |
| Centrally nucleated fibers | HP:0003687 | 1/2 | Biopsy |
| Ptosis | HP:0000508 | 1/2 | Sign |
| Ophthalmoparesis | HP:0000597 | 1/1 | Sign |
| Scapular winging | HP:0003691 | 1/1 | Sign |
| Asthenia | HP:0025406 | 1/1 | Symptom |

**Recorded as absent:** ophthalmoplegia (0/2), sensory dysfunction (0/2), abnormal nerve conduction velocity (0/2), arrhythmia (0/1), abnormal left ventricular function (0/1), fiber type grouping (0/1).

### 3b. An additional child with p.Leu227Phe

A Baylor Genetics [ASHG 2025 poster](https://www.baylorgenetics.com/wp-content/uploads/2025/12/Baylor-Genetics-Reassessment-of-Rare-TUBA4A-Variants-in-Patients.pdf) (not peer reviewed) reports a female with hypotonia from birth or infancy.
- **Motor:** moderate-to-severe lower limb weakness, Gowers sign, not running, wide-based gait.
- **Other:** patellar and Achilles hyporeflexia, hip dysplasia, delayed language.
- **At 25 months:** normal cognition.
- **Absent:** ptosis, swallowing difficulty and dysarthria.

The poster summarises four earlier p.Leu227Phe patients as having neonatal or infantile onset, generalised limb weakness, a waddling gait and a "Stagnant or mild" progression.

### 3c. Wider myo-tubulinopathy cohort

These counts come from the preprint: 21 individuals with clinical data from 19 families. **They mix adult-onset, homozygous and multisystem cases, so they should not be entered as CMYO26 frequencies without that caveat.**

| Feature | HPO | Count |
|---|---|---|
| Axial weakness | HP:0003327 | 18/19 (95%) |
| Respiratory involvement | HP:0002747 (closest term) | 15/19 (79%) |
| Non-ambulant | HP:0002505 (closest term; "loss" is not established) | 10/18 (56%) |
| Facial weakness | HP:0010628 (closest term) | 9/20 |
| Ptosis | HP:0000508 | 6/20 |
| Ophthalmoplegia | HP:0000602 | 2 individuals |
| Repetitive-stimulation decrement | HP:0003403 | 5 named patients |
| Cerebellar ataxia and/or seizures | HP:0001251, HP:0001250 | 2 families |

- **Onset:** at birth 4/21, childhood 11/21, 18–30 years 2/21, 30–60 years 4/21. Mean 15.1 years.
- **CK:** mean 1,468.5 IU/L (range 143–2,794); normal in three.
- **Arithmetic problem:** the preprint prints 40% and 25% for facial weakness and ptosis, but 9/20 is 45% and 6/20 is 30%. Use the raw counts.
- **Heart:** "Cardiac function remained preserved across the cohort" (Johari 2026 abstract).

### 3d. Adult neuromuscular-junction presentation

Milone 2026 ([PMID 42725680](https://pubmed.ncbi.nlm.nih.gov/42725680/)) describes a 53-year-old woman with heterozygous p.Glu284Lys.
- Fatigability and proximal weakness began in her mid-30s, with mildly raised CK and infertility.
- "2 Hz RNS showed decrement (-14% to -48%) in limb muscles", with 231% facilitation in the trapezius.
- The abstract notes that four recently reported patients with neonatal or childhood-onset TUBA4A myopathy also had a decrement.

**Quality of life.** No formal measures found. Non-ambulation and respiratory involvement are the best available indicators of burden.

---

## 4. Genetic and molecular information

**Gene.** *TUBA4A*: HGNC:12407, NCBI Gene 7277, OMIM 191110, UniProt P68366, MANE transcript NM_006000.3, 448 amino acids ([HGNC](https://rest.genenames.org/fetch/symbol/TUBA4A); [UniProt](https://rest.uniprot.org/uniprotkb/P68366.txt)). The UniProt record lists the Human Protein Atlas RNA category as "Tissue enhanced (skeletal muscle, tongue)".

### Variants reported with myopathy

All are missense and, per the preprint, absent from gnomAD v4.1.0. Classifications are the preprint authors' own and used evidence generated in the same study.

| Variant | Zygosity / inheritance | Phenotype | Class |
|---|---|---|---|
| c.679C>T p.(Leu227Phe) | het; 1 de novo, 1 sporadic (plus 2 de novo in Wan 2024) | Myopathy | P |
| c.536C>T p.(Thr179Ile) | het; 1 dominant family, 1 sporadic | Myopathy | P |
| c.760G>A p.(Glu254Lys) | het; de novo | Myopathy | P |
| c.760G>C p.(Glu254Gln) | het; sporadic; infant death | Myopathy | LP |
| c.761A>G p.(Glu254Gly) | het; de novo; infant death | Myopathy | P |
| c.761A>C p.(Glu254Ala) | het; sporadic | Myopathy | P |
| c.849C>G p.(His283Gln) | het; sporadic | Myopathy | LP |
| c.850G>A p.(Glu284Lys) | het; 3 dominant families, 2 sporadic | Mild myopathy | VUS |
| c.1049G>T p.(Gly350Val) | het; de novo | Myopathy | P |
| c.722C>T p.(Ser241Phe) | homozygous | Myopathy | P |
| c.1061G>A p.(Gly354Asp) | homozygous (siblings) | Myopathy | P |
| c.33G>C p.(Gln11His) | het; de novo | Multisystem | LP |
| c.34G>A p.(Ala12Thr) | homozygous | Multisystem | VUS |

The preprint assigns p.Ser241Phe and p.Gly354Asp to different patients in different places. Check this against the *Brain* version.

The Baylor poster adds a de novo c.747T>G (p.Asn249Lys), with proposed class likely pathogenic. That patient had neonatal hypotonia, elbow and foot contractures, wheelchair dependence at 9 years, intellectual disability, and autophagic vacuoles with TUBA4A-positive aggregates on biopsy.

### Structured databases

- **ClinVar:** p.Leu227Phe is Pathogenic, with multiple submitters and no conflicts (VCV004854417). p.Glu284Lys has **conflicting classifications** (VCV003901254). p.Gly13Asp is VUS (VCV005006220). Source: [ClinVar summary](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=clinvar&retmode=json&id=5006220,4854417,3901254,3901247).
- **ClinGen:** **no gene–disease validity curation for myopathy** was listed. The two TUBA4A curations are Moderate for ALS type 22 (2025-03-27) and Limited for autosomal dominant macrothrombocytopenia (2026-02-02). Source: [ClinGen](https://search.clinicalgenome.org/kb/genes/HGNC:12407).
- **PanelApp:** Genomics England lists TUBA4A as Green on its [congenital myopathy panel](https://panelapp.genomicsengland.co.uk/panels/225/gene/TUBA4A/) (from search results).
- **Constraint:** pLI 0 and LOEUF 0.95, shown on the ClinGen page. This fits poorly with simple haploinsufficiency (my inference).

**Origin:** germline. No somatic role found.

**Functional class:** probably dominant-negative or toxic gain of function for heterozygous variants (see section 6). The mechanism of homozygous disease is unresolved.

**Modifier genes, epigenetic changes, chromosomal abnormalities:** none reported.

### Allelic disorders to keep separate

| Disorder | ID | Key source |
|---|---|---|
| Spastic ataxia 11 (SPAX11) | OMIM 621226; MONDO:0979230 | Torella 2023, [PMID 37418012](https://pubmed.ncbi.nlm.nih.gov/37418012/); Benkirane 2024, [PMID 38884572](https://pubmed.ncbi.nlm.nih.gov/38884572/) |
| ALS type 22 / FTDALS9 | OMIM 616208; MONDO:0014531 | Smith 2014, [PMID 25374358](https://pubmed.ncbi.nlm.nih.gov/25374358/) |
| Oocyte/zygote/embryo maturation arrest 23 (OZEMA23) | OMIM 621231; MONDO:0979231 | Hu 2024, [PMID 39209701](https://pubmed.ncbi.nlm.nih.gov/39209701/); Li 2023, [PMID 39872894](https://pubmed.ncbi.nlm.nih.gov/39872894/) |
| Macrothrombocytopenia | MONDO:0015372 | Strassel 2019, [PMID 30760556](https://pubmed.ncbi.nlm.nih.gov/30760556/) |

---

## 5. Environmental information

Not applicable on current evidence. No toxic, lifestyle or infectious contributor was found.

---

## 6. Mechanism and pathophysiology

### Causal chain

1. A heterozygous *TUBA4A* missense variant **results in** a mutant α-tubulin expressed in skeletal muscle. *Demonstrated genetically.*
2. The altered protein **leads to** instability or abnormal behaviour. For p.Leu227Phe, FoldX predicts destabilisation. *Computational only.*
3. Mutant protein **leads to** cytoplasmic aggregates that co-localise with ubiquitin. *Demonstrated by overexpression in cells and by staining of patient muscle (Wan 2024).*
4. The mechanism then branches:
   - **4a. Protein quality control.** Aggregation **leads to** p62-positive accumulations, autophagic features and rimmed vacuoles. *Observed in patient tissue; causal order inferred.*
   - **4b. Microtubule disruption.** Mutant tubulin **leads to** altered microtubules. *Limited evidence: thicker microtubules on electron microscopy in two patients.*
   - **4c. Neuromuscular junction.** The variant **leads to** impaired transmission. *Physiology demonstrated in some patients; molecular link not established.*
5. Branches 4a and 4b **result in** focal myofibrillar disorganisation and Z-band streaming. *Structural change demonstrated; causal link inferred.*
6. Myofibre damage **leads to** fibre-size variation, internal nuclei, fibrosis and fatty replacement. *Observed; sequence inferred.*
7. Muscle loss, with or without 4c, **results in** weakness, motor delay, waddling gait and, in some patients, respiratory involvement and fatigability.

### Evidence by step

**Human tissue**
- Wan 2024: "Immunofluorescence showed ubiquitin-positive TUBA4A protein aggregates in the muscle fibres with rimmed vacuoles."
- Johari 2026: "protein accumulations positive for TDP-43 (n = 2), p62 (n = 5) and TUBA4A (n = 6)".
- The electron microscopy finding rests on 10 patient and 5 control microtubules (preprint).

**In vitro**
- Wan 2024: "Overexpression of the L227F mutant TUBA4A resulted in cytoplasmic aggregates".
- In COS1 cells, about 87–100% of cells showed abnormal localisation for p.Thr179Ile, p.Leu227Phe, p.Ser241Phe and p.Gly354Asp (preprint).
- **This assay is weak:** wild-type protein was also abnormal in about 53% of cells. The p.Glu254 variants scored 23–56%, no worse than wild type, despite causing severe disease.

**Mouse** (Hines 2026, [PMID 42680205](https://pubmed.ncbi.nlm.nih.gov/42680205/))
- Mice heterozygous for a frameshift deletion have no overt phenotype, "arguing against haploinsufficiency".
- The authors call the dominant missense allele "consistent with a dominant negative/toxic gain-of-function effect of the mutation". They did not test this directly.

**An unresolved conflict.** Patient muscle shows TUBA4A *accumulation*, whereas TUBA4A was undetectable by western blot in soleus of 6-month-old mutant mice. Differences in variant, disease stage or method could explain this, but no source resolves it.

**Domain effects.** Johari 2026 proposes that "domain specificity within TUBA4A influences both the pattern of muscle involvement" and the degree of microtubule disruption. For the p.Glu254 hotspot, the preprint states that the exact mechanism requires further investigation.

### Coverage checklist

- **Molecular profiling:** Wan 2024 used laser-capture proteomics to find the candidate gene. No accessible dataset was found.
- **Transcriptomics:** Milone 2026 analysed one muscle sample. A search summary of the full text reports the variant in 46% of transcripts.
- **Metabolic, immune, epigenetic, single-cell, spatial data:** none found. In the Milone case, AChR, MuSK, LRP4 and P/Q-type calcium channel antibodies were negative.

### Suggested ontology terms

- **GO process:** microtubule cytoskeleton organization (GO:0000226); microtubule polymerization (GO:0046785); autophagy (GO:0006914); protein ubiquitination (GO:0016567); myofibril assembly (GO:0030239); sarcomere organization (GO:0045214)
- **GO function:** structural constituent of cytoskeleton (GO:0005200); GTP binding (GO:0005525); GTPase activity (GO:0003924)
- **CL:** skeletal muscle fiber (CL:0008002)
- **CHEBI:** GTP (CHEBI:15996)

---

## 7. Anatomical structures affected

- **Primary tissue:** skeletal muscle tissue (UBERON:0001134).
- **Specific muscles:** the preprint MRI data show fatty degeneration of gluteus minimus (UBERON:0008521) and erector spinae (UBERON:0002462), often with gluteus maximus preserved.
- **Secondary:** respiratory function. Cerebellum (UBERON:0002037) was affected only in the multisystem cases.
- **Spared:** heart; sensory nerves in the founding patients.
- **Subcellular:** microtubule (GO:0005874), Z disc (GO:0030018), autophagosome (GO:0005776), neuromuscular junction (GO:0031594).
- **Laterality:** generally symmetric. Asymmetry was recorded in 2/21 (preprint).

---

## 8. Temporal development

- **Onset:** neonatal (HP:0003623) in one founding patient and infantile (HP:0003593) in the other. The wider spectrum extends to late adulthood.
- **Course:** chronic. Reported p.Leu227Phe patients are summarised as stagnant or mildly progressive (Baylor poster). No longitudinal natural-history study exists.
- **Staging, remission, critical periods:** no data. Mutant mice were largely normal at 3 weeks and abnormal by 30 days, which suggests a postnatal window. Applying that to children is speculative.

---

## 9. Inheritance and population

- **Inheritance:** autosomal dominant (HP:0000006) for CMYO26 as defined by OMIM-derived resources. Homozygous cases (HP:0000007) occur in the wider cohort: "three probands had recessive inheritance due to homozygous variants", with asymptomatic heterozygous carriers (Johari 2026).
- **Family counts disagree.** The *Brain* abstract gives 4 dominant, 3 recessive, 5 de novo and 9 sporadic, which totals 21 rather than 19. The preprint variant table supports 7 sporadic, which does total 19 (my recount).
- **Penetrance:** not formally estimated for heterozygotes.
- **Expressivity:** variable. p.Glu284Lys has been linked to mild myopathy, a myasthenic syndrome and zygotic arrest.
- **Prevalence and incidence:** unknown for CMYO26. For **all** congenital myopathies, pooled prevalence is 1.62 per 100,000 (95% CI 1.13–2.11) at all ages and 2.76 (1.34–4.18) in children. These are the corrected values ([corrigendum, PMID 35237233](https://www.frontiersin.org/journals/neurology/articles/10.3389/fneur.2022.857959/full)); the original abstract of PMID 34795634 gives superseded figures.
- **Sex ratio:** 11 male to 10 female in the cohort (preprint).
- **Population:** the founding patients were Chinese and the cohort was multicentre. No founder effect was reported.
- **Anticipation, germline mosaicism, carrier frequency, consanguinity:** no data found.

---

## 10. Diagnostics

| Test | Finding |
|---|---|
| CK | Normal to highly elevated; normal CK does not exclude the diagnosis |
| EMG | Myopathic (2/2 founding patients) |
| Nerve conduction | Velocity normal (2/2) |
| Repetitive nerve stimulation | Decrement in some; worth testing because it may guide treatment. One patient's was seen only in the deltoid, not in ulnar or ocular muscles (preprint). |
| Muscle MRI | Fatty replacement; see section 7 for the cohort pattern |
| Biopsy, founding patients | "muscle fibres with focal myofibrillar disorganisation and rimmed vacuoles" |
| Biopsy, cohort (n=13, preprint) | Fibre-size variation 13/13; internal nuclei 11/13; endomysial fibrosis 9; autophagic vacuoles, myofibrillar disorganisation and nemaline bodies 4/13 each |

**Genetic testing**
- Exome sequencing found the gene (Wan 2024), and genome sequencing identified the Milone case.
- A practical approach is a neuromuscular panel that includes *TUBA4A*, or trio exome or genome sequencing. Trio testing matters because de novo status carries much of the interpretive weight. This is my inference, not a published guideline.
- The reported variants are small missense changes, so microarray, karyotype, FISH, mitochondrial and repeat-expansion tests would not detect them. They serve only to exclude other diagnoses.

**Diagnostic criteria:** none specific to CMYO26.

**Differential diagnosis** (partly my inference)
- Other congenital myopathies. Nemaline bodies and core-like regions overlap with the *NEB*, *ACTA1* and *RYR1* groups.
- Myofibrillar and rimmed-vacuole myopathies.
- Congenital myasthenic syndromes, given the decrement.
- Allelic SPAX11, if spasticity or cerebellar signs are present.

**Screening:** no newborn or population screening found. Testing relatives is reasonable once a familial variant is confirmed.

---

## 11. Outcome and prognosis

- **Mortality:** two infants in the cohort, with p.Glu254Gln and p.Glu254Gly, died in the first year of life (preprint). No survival curve or life-expectancy estimate exists.
- **p.Leu227Phe:** the founding patients were alive at last contact, aged 14 and 6 years.
- **Function:** 10/18 of the wider cohort were non-ambulant.
- **Possible prognostic factor:** genotype. Changes at Glu254 included the two lethal cases, whereas p.Glu284Lys was described as mild. Numbers are too small for counselling with confidence.
- **Late CNS disease:** the preprint notes that later CNS involvement cannot be excluded in families currently without it.

---

## 12. Treatment

No disease-modifying therapy exists. A [ClinicalTrials.gov](https://clinicaltrials.gov/api/v2/studies?query.term=TUBA4A&pageSize=20) search for TUBA4A returned only an unrelated kidney-transplant study.

### Drug responses (uncontrolled, individual patients)

| Drug | NCIT | Patients | Response |
|---|---|---|---|
| Pyridostigmine | C76139 | Homozygous patients with decrement | Improved muscle function (preprint) |
| 3,4-diaminopyridine (amifampridine) + albuterol | C82687, C215 | Heterozygous p.Glu284Lys adult | "Patient improved with 3,4-DAP and albuterol." (Milone 2026) |
| Salbutamol (albuterol) 0.1–0.3 mg/kg/day for 2–3 months | C215 | p.Leu227Phe child | No improvement (preprint) |
| Salbutamol | C215 | p.Gly350Val | Poor response (preprint) |

The one treated p.Leu227Phe patient did not respond to salbutamol, so benefit should not be generalised to core CMYO26.

### Supportive care

These recommendations are extrapolated from the consensus guideline for **all** congenital myopathies (Wang 2012, [PMID 22431881](https://pubmed.ncbi.nlm.nih.gov/22431881/)), which predates CMYO26.

- **Follow-up:** every 3–4 months under 12 months of age, then every 6–12 months, ideally in a multidisciplinary clinic.
- **Respiratory** (Respiratory Therapy, NCIT:C15322): spirometry (from age 5), inspiratory and expiratory pressures, and peak cough flow every 6–12 months. Yearly overnight oximetry with CO₂ if polysomnography is unavailable.
- **Ventilation** (NCIT:C171457): bilevel support for hypoventilation. CPAP is not recommended for the usual respiratory complications.
- **Cardiac:** screening about every 2 years in asymptomatic patients, particularly when the genetic diagnosis is uncertain.
- **Spine:** examination at every visit. Spinal fusion (NCIT:C157986) is considered for curves beyond 50°.
- **Rehabilitation:** physical therapy (NCIT:C15302) and occupational therapy (NCIT:C121351), regular submaximal exercise, standing programmes and orthoses.
- **Botulinum toxin:** contraindicated in skeletal muscle in children with primary muscle disease.
- **Nutrition:** growth monitoring, swallow assessment, vitamin D.
- **Anaesthesia:** avoid succinylcholine and volatile agents where possible. This is a general precaution; no TUBA4A-specific malignant hyperthermia risk was found.

**Gene, cell, RNA-based and immune therapies; pharmacogenomics:** none found. If the mechanism is dominant-negative, allele-selective knockdown would be a logical research direction (my inference).

---

## 13. Prevention

- **Primary:** none for de novo cases. Prenatal or preimplantation testing is technically possible once a familial variant is known.
- **Tertiary:** Wang 2012 recommends pneumococcal and influenza vaccination, secretion clearance, contracture management, and scoliosis and bone-health surveillance.
- **Genetic counselling** (NCIT:C15240):
  - 50% transmission risk from a heterozygous affected person, and 25% sibling risk in proven homozygous families (standard Mendelian expectations).
  - Low but non-zero sibling risk after an apparently de novo variant, because of possible parental mosaicism. No TUBA4A-specific figure exists.
  - **Fertility:** TUBA4A variants also cause female infertility through early embryo arrest (Hu 2024), and the Milone patient had both. Consider raising this at an appropriate age. No study has assessed fertility in CMYO26.

---

## 14. Other species and natural disease

- **Orthologues:** mouse *Tuba4a* (NCBI Gene 22145, taxon 10090); rat *Tuba4a* (NCBI Gene 316531, taxon 10116) ([MyGene](https://mygene.info/v3/query?q=symbol:TUBA4A&species=human,mouse,rat,zebrafish&fields=entrezgene,symbol,name,taxid,MIM,ensembl.gene)).
- **Naturally occurring disease in companion or wild animals:** none found. OMIA was not searched directly.
- **Transmission or zoonotic potential:** not applicable.

---

## 15. Model organisms

### Mouse Tuba4a p.Gln176Pro ("Biltong"): the closest model

Source: Hines 2026, *Hum Mol Genet*, [PMID 42680205](https://pubmed.ncbi.nlm.nih.gov/42680205/); details from its [preprint](https://www.biorxiv.org/content/10.64898/2026.03.06.710113v1.full).

- **Origin:** ENU screen, with causation confirmed by CRISPR knock-in.
- **Genetics:** dominant and fully penetrant (43 of 91 offspring affected). No homozygotes were recovered.
- **Muscle:** from about 30 days, fibrosis, central nuclei, inclusions and atrophic fibres. Electron microscopy showed Z-band streaming and disorganised myofibrils.
- **Neuromuscular junction:** decrement at 22 and 30 days but not later, with reduced endplate innervation.
- **Match to human disease:** "Our mice exhibit hallmark features of SPAX11 and CMYO26, but do not show motor neuron degeneration."
- **Limitations:** Purkinje cell loss and ataxia go beyond typical CMYO26. The variant is not a reported CMYO26 allele. TDP-43 and tubulin aggregates were not examined, and there was no formal survival study.

### Other models

| Model | Finding | Relevance to CMYO26 |
|---|---|---|
| *Tuba4a* knockout mouse | No notable phenotype unless combined with β1-tubulin loss, per Hines 2026. The double loss causes platelet spherocytosis (Kimmerlin 2022, [PMID 36026602](https://pubmed.ncbi.nlm.nih.gov/36026602/)). | Argues against simple loss of function |
| *Tuba4a* missense mouse | Macrothrombocytopenia (Strassel 2019) | Platelet disease model |
| Zebrafish morpholino knockdown | "induced a motor axonopathy and a significantly disturbed motor behavior" (Van Schoor 2024, [PMID 38463699](https://pubmed.ncbi.nlm.nih.gov/38463699/)) | ALS model, not a myopathy model |
| Overexpression in cells | Aggregates or mislocalisation | Useful for p.Leu227Phe; high wild-type background in COS1 |

No patient-derived iPSC or p.Leu227Phe animal model was found.

---

## Curation decisions to make

1. **Scope.** I recommend anchoring the entry to heterozygous, early-onset disease, and recording the wider myo-tubulinopathy spectrum as a labelled subtype or discussion note. Adult-onset p.Glu284Lys disease and homozygous disease fit poorly under "congenital, autosomal dominant".
2. **Multisystem cases.** Keep p.Gln11His and p.Ala12Thr separate. They have ataxia, epilepsy or both, and p.Ala12Thr is a VUS.
3. **Frequencies.** Use the n=2 founding counts for core CMYO26, and label cohort counts as myo-tubulinopathy.
4. **p.Glu284Lys.** Do not list it as an established pathogenic CMYO26 variant. ClinVar is conflicting and the preprint calls it VUS, although Milone 2026 calls it pathogenic.
5. **Gene–disease validity.** State that no ClinGen myopathy curation was found, rather than citing the ALS assertion.

## Main evidence gaps

- Full clinical detail from Wan 2024, and the per-patient supplement of Johari 2026
- Natural history, penetrance and prevalence
- Direct proof of a dominant-negative mechanism in muscle
- Any controlled treatment data
- Platelet and fertility status in people with CMYO26

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 19 |
| Resolved | 18 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 18 |
| On topic | 8 |
| Off topic | 2 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1101/2025.06.26.25330266` (1 mention) - Identifier did not resolve to a record

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:30760556` (3 mentions) - An essential role for α4A-tubulin in platelet biogenesis.
  - shared terms: function, cell
- `PMID:36026602` (3 mentions) - Loss of α4A- and β1-tubulins leads to severe platelet spherocytosis and strongly impairs hemostasis in mice.
  - shared terms: none

Weighed against this report's own most characteristic terms: `patient`, `muscle`, `tuba4a`, `variant`, `leu227phe`, `cmyo26`, `myopathy`, `pat`, `found`, `heterozygous`, `disease`, `cohort`, `homozygous`, `novo`, `weakness`, `glu284ly`, `function`, `congenital`, `year`, `cell`.