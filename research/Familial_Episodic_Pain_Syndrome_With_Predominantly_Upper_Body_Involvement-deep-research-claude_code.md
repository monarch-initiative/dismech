---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8, claude-opus-5-5
cached: false
start_time: '2026-12-06T05:14:01.383475'
end_time: '2026-12-06T05:19:57.698812'
duration_seconds: 356.32
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Familial Episodic Pain Syndrome With Predominantly Upper Body Involvement
  mondo_id: MONDO:0014021
  category: Mendelian
  causal_genes: TRPA1
  omim_id: OMIM:615040
  synonyms: episodic pain syndrome, familial, type 1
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
  num_turns: 23
  total_cost_usd: 1.1534505900000003
  session_id: 58e3a415-82e5-4de7-bbb0-4fc81fde86b9
  stop_reason: end_turn
  permission_denials: 6
  denied_tools:
  - Bash
  - Write
  tool_calls: 44
  retrieval_calls: 38
  assistant_text_blocks: 5
  unsuccessful_reason: the model marked the report incomplete; its reason is on the
    line that begins 'Incomplete report:'
answer_status: unsuccessful
citation_count: 14
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Familial Episodic Pain Syndrome With Predominantly Upper Body Involvement
- **MONDO ID:** MONDO:0014021 (if available)
- **Causal gene(s):** TRPA1
- **OMIM:** OMIM:615040
- **Synonyms:** episodic pain syndrome, familial, type 1
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Familial Episodic Pain Syndrome With Predominantly Upper Body Involvement** covering all of the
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

> **Warning:** claude_code reported that it could not answer this question. What follows is its response, not a finished report.

Let me write a small script instead.

Europe PMC records for the main papers came back, so I have abstracts and PMIDs. Next I'm looking up clinical details, identifiers, animal models and TRPA1 antagonist trials.

**Incomplete report:** PubMed, OMIM, Orphanet, MONDO/Monarch, KEGG and the PMC full text could not be retrieved in this run (bot-check pages or proxy refusals), so details that exist only in those sources or in the Kremeyer 2010 supplementary tables are missing, and quotes are limited to short exact phrases taken from Europe PMC records and search snippets.

# Familial Episodic Pain Syndrome 1 (FEPS1; TRPA1-related). Disease characteristics report

**How the disease was interpreted.** This report covers MONDO:0014021 / OMIM:615040, "Episodic pain syndrome, familial, 1". It is the upper-body episodic pain disorder caused by a heterozygous gain-of-function variant in **TRPA1**, the gene for transient receptor potential cation channel subfamily A member 1 (HGNC:497; NCBI Gene 8989; OMIM 604775). It is a separate entity from FEPS2 (OMIM 615551, *SCN10A*), FEPS3 (OMIM 615552, *SCN11A*) and FEPS4 (*SCN9A*).

**Evidence base.** The core human evidence is **one Colombian family** with the TRPA1 p.Asn855Ser (N855S) variant (Kremeyer et al. 2010, PMID 20547126). Almost every clinical statement below rests on that one study. Mechanistic and model work comes from in vitro, computational and mouse studies. Where a statement comes only from a search snippet or a secondary summary, the text says so.

---

## 1. Disease information

**Overview.** FEPS1 is an autosomal-dominant pain disorder. Its clinical picture is "episodes of debilitating upper body pain, triggered by fasting and physical stress" (Kremeyer 2010, PMID 20547126, abstract phrase from a search snippet). The NCBI MedGen record (C3808667) describes it as an autosomal dominant disorder with **onset in infancy** of upper-body pain ([MedGen mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/commit/16b4b23030b9c25e5a647a69ebd82dc9aecccaad/www.ncbi.nlm.nih.gov/medgen/C3808667/index.html)).

Secondary summaries add cold and fatigue as triggers. Between episodes, affected people do not report any change in pain sensitivity ([EurekAlert 2010](https://www.eurekalert.org/news-releases/714856); search summaries of PMC4769261).

**Identifiers**

| System | ID | Source / status |
|---|---|---|
| MONDO | MONDO:0014021 | Given by the requester; the Monarch/OLS pages could not be fetched |
| OMIM (phenotype) | 615040 (phenotypic series PS615040) | [MGI disease page](https://www.informatics.jax.org/disease/OMIM:615040); [EDGAR PS615040](https://edgar.biocomp.unibo.it/gene_disease_db/disease_static/PS615040_static.html) |
| OMIM (gene) | 604775 (TRPA1) | [NCBI Gene 8989](https://www.ncbi.nlm.nih.gov/gene/8989) |
| Orphanet | ORPHA:391389 | Listed on the MedGen record (mirror above) |
| UMLS / MedGen | C3808667 | [GTR](https://ncbi.nlm.nih.gov/gtr/conditions/C3808667) |
| KEGG Disease | H01391 ("Familial episodic pain syndrome", covering TRPA1, SCN10A and SCN11A) | [KEGG](https://www.kegg.jp/entry/H01391); page not fetched, search snippet only |
| ICD-10 / ICD-11 / MeSH | Not retrieved. No disease-specific code was found; it is probably classified under generic pain or neuropathy codes | — |

**Synonyms.** Episodic pain syndrome, familial, 1 (FEPS1); familial episodic pain syndrome type 1; familial episodic pain syndrome with predominantly upper body involvement. TRPA1 gene aliases include FEPS, FEPS1, ANKTM1 and p120 ([GeneCards](https://www.genecards.org/card/TRPA1)).

**Data provenance.** The data are aggregated at disease level, from one published pedigree and the database records derived from it (OMIM, Orphanet, MedGen). No EHR or registry cohorts exist.

---

## 2. Etiology

**Cause.** The disorder is monogenic. A germline heterozygous **TRPA1 c.?A>G p.Asn855Ser (N855S)** substitution sits in the S4 transmembrane segment and the S4–S5 linker region. In the abstract's words: "Candidate gene sequencing identified a point mutation (N855S) in the S4 transmembrane segment of TRPA1" (PMID 20547126). The cDNA coordinate was not retrieved.

Linkage and haplotype analysis placed the locus at chromosome **8q12–8q13** (PMID 20547126). Current maps place TRPA1 at **8q21.11** ([NCBI Gene 8989](https://www.ncbi.nlm.nih.gov/gene/8989)). The difference reflects older band assignments.

**Genetic risk factors.**
- N855S is the only established causal variant.
- A 2026 preprint (Comini et al., bioRxiv PPR1298069) describes a different gain-of-function TRPA1 variant, **p.M978V**, in two people with painful sensory neuropathy. It acts through a PIP2-dependent mechanism. This is not FEPS and has not been peer-reviewed.
- A review (Naert et al. 2020, PMID 32444956) lists other TRPA1 variants with altered chemosensation and urges re-evaluation of the existing functional data.
- TRPA1 polymorphisms and haplotypes have been associated with crisis pain in sickle cell disease (Jhun et al. 2018, PMID 29620434; title only). That is a susceptibility association, not FEPS.

**Environmental and physiological triggers** (these provoke episodes; they do not cause the disease): fasting, physical stress or fatigue, and cold (PMID 20547126; [EurekAlert](https://www.eurekalert.org/news-releases/714856)).

**Protective factors.** None are known, and no protective variants are reported. Avoiding triggers is the logical approach, but it is unproven.

**Gene–environment interaction.** The episodes are a clear GxE phenomenon: a mutant channel combined with a metabolic or physical stressor produces pain.
- In mice, fasting, cold and restraint stress trigger mechanical allodynia that depends on mutant TRPA1 in Schwann cells. These responses go with raised reactive oxygen species (ROS) and 4-hydroxynonenal (4-HNE), both endogenous TRPA1 agonists, in sciatic nerve. Antioxidants reduce the responses (Marini et al. 2026, *J Clin Invest*, PMID 42821339).
- Exogenous TRPA1 agonists also interact with the variant. The phthalate metabolite MEHP activates hTRPA1, and the activation is *reduced* in N855S (Goh et al. 2024, PMID 38006918: "the N855S mutation in hTRPA1 associated with familial episodic pain syndrome").

---

## 3. Phenotypes

| Phenotype | Type | Onset / course | Frequency | Suggested HPO (verify) | Evidence |
|---|---|---|---|---|---|
| Episodic, debilitating pain of the upper body (chest, arms, upper trunk) | Symptom | Infancy or childhood onset; episodic | All affected members of the pedigree (defining feature) | Pain HP:0012531; Episodic course HP:0025303; Chest pain HP:0100749 | PMID 20547126; MedGen |
| Episodes triggered by fasting | Symptom modifier | Episodic | Characteristic | — (free text) | PMID 20547126 |
| Episodes triggered by physical stress, fatigue or cold | Symptom modifier | Episodic | Characteristic | — | PMID 20547126; EurekAlert |
| Normal baseline sensory thresholds between episodes | Clinical sign (quantitative sensory testing) | Stable | Reported in tested carriers | — | PMID 20547126 |
| Enhanced secondary punctate hyperalgesia after topical mustard oil | Laboratory/QST abnormality | Provoked | Reported in carriers vs controls | Hyperalgesia (HPO term; ID not verified) | PMID 20547126: "enhanced secondary hyperalgesia to punctate stimuli on treatment with mustard oil" (search snippet) |
| Autonomic features during attacks (sweating, breathing difficulty, etc.) | — | — | **Not retrieved.** These may be in the Kremeyer supplementary tables, which could not be accessed. | — | — |

- **Inheritance:** Autosomal dominant inheritance, HP:0000006.
- **Onset:** Infantile onset, HP:0003593 (from MedGen).
- **Quality of life:** The episodes are described as "debilitating" (PMID 20547126). No EQ-5D, SF-36 or other validated quality-of-life data exist.

---

## 4. Genetic and molecular information

- **Gene:** TRPA1 (HGNC:497; NCBI Gene 8989; Ensembl ENSG00000104321; OMIM 604775). It has 29 exons, at chr8:72,932,152–72,987,852 on the minus strand ([NCBI Gene](https://www.ncbi.nlm.nih.gov/gene/8989); [GeneCards](https://www.genecards.org/card/TRPA1)). The protein is a homotetrameric, Ca²⁺-permeable, non-selective cation channel with a long N-terminal ankyrin-repeat domain.
- **Variant:** p.Asn855Ser, a missense change in germline, heterozygous state, segregating in a 4-generation Colombian pedigree.
  - The linkage study included **13 affected and 10 unaffected** relatives (search snippet of PMID 20547126). A secondary summary cites 21 affected members.
  - The ClinVar classification, gnomAD allele frequency and the number of control chromosomes screened were **not retrieved**.
- **Functional consequence: gain of function.**
  - "a 5-fold increase in inward current on activation at normal resting potentials" with a "normal pharmacological profile" (PMID 20547126; phrases from search snippets).
  - Independent recordings in *Xenopus* oocytes showed "enhanced channel activity with a loss of channel rectification and a 3.8-fold increase in inward currents" ([Nat Commun 2023, s41467-023-38542-1](https://www.nature.com/articles/s41467-023-38542-1); PMID not verified, possibly 37208332).
  - **Conflicting data:** a review summarizes that N855S increases chemical sensitivity but leaves voltage sensitivity unchanged (Boukalova et al. 2014, PMID 24564660).
- **Structural basis** (computational and in vitro):
  - Molecular dynamics suggest that residue N855 links the S4–S5 helix to S1, and that the substitution weakens this link. The abstract refers to "residue N855, which has been associated with familial episodic pain syndrome" (Zayats et al. 2013, PMID 22752543).
  - Modeling plus patch clamp identified inter-subunit salt bridges (E854–K868) next to N855 that stabilize the open state. R852E also produced a gain-of-function phenotype (Zíma et al. 2015, PMID 25724085).
- **Modifier genes, epigenetics, chromosomal abnormalities:** None reported. Not applicable or not retrieved.

---

## 5. Environmental information

- **Exposures:** Fasting and metabolic stress, cold, and physical exertion or fatigue act as triggers.
- **Chemical TRPA1 agonists:** These are relevant to the mechanism; their clinical relevance is unproven.
  - Mustard oil (allyl isothiocyanate; suggested CHEBI:73224) and cinnamaldehyde.
  - Environmental irritants such as acrolein (Bautista 2006, PMID 16564016).
  - MEHP (PMID 38006918).
  - The endogenous lipid peroxidation product 4-HNE (suggested CHEBI:58968; PMID 42821339).
- **Lifestyle, diet, infectious agents:** No data. Infectious causes are not applicable.

---

## 6. Mechanism and pathophysiology

**Causal chain**

1. A heterozygous germline TRPA1 N855S variant changes the S4/S4–S5 linker region. This **leads to** destabilized inter-subunit interactions that favor the open state. *(Computational and in vitro evidence: PMIDs 22752543, 25724085.)*
2. The more stable open state **results in** gain of function: about 5-fold larger inward current at resting membrane potentials when the channel is activated. *(In vitro: PMID 20547126. Effect on voltage sensitivity disputed: PMID 24564660.)*
3. Triggers such as fasting, cold, physical stress or fatigue **lead to** oxidative stress, with ROS and 4-HNE generated in peripheral nerve. *(Demonstrated in mouse: PMID 42821339. Inferred in humans.)*
4. Endogenous electrophilic agonists then **activate** the hyperactive mutant TRPA1. **The pathway branches here:**
   - **4a. Neuronal branch:** Mutant TRPA1 in nociceptors (peptidergic C-fibers of dorsal root and trigeminal ganglia) **leads to** excess cation and Ca²⁺ influx, depolarization and firing. This **results in** acute nociceptive responses. *(Mouse: PMID 42821339.)*
   - **4b. Schwann-cell branch:** Mutant TRPA1 in Schwann cells **leads to** amplified ROS and 4-HNE signaling in the nerve. This **results in** sustained mechanical allodynia under fasting, cold and restraint stress. *(Mouse: PMID 42821339. The authors propose nonneuronal TRPA1 as a therapeutic target.)*
5. Peripheral sensitization **leads to** secondary punctate hyperalgesia, which in humans is unmasked by mustard oil. *(Human QST: PMID 20547126. The central-sensitization component is inferred.)*
6. Clinically, this produces **episodic, trigger-dependent, upper-body pain** with normal thresholds between attacks. *(Human: PMID 20547126.)* Why the pain is confined to the upper body is **unexplained**.

**Pathway and process context.**
- TRPA1 is an inflammatory and irritant sensor downstream of bradykinin and GPCR signaling. TRPA1-deficient mice show "deficits in bradykinin-evoked nociceptor excitation and pain hypersensitivity" (Bautista 2006, PMID 16564016; summary).
- The underlying defect is an **ion-channel defect (channelopathy)**. "This discovery enlarges the list of ion channels that, when mutated, produce pain" (Waxman 2010, PMID 20547120).
- No transcriptomic, proteomic, metabolomic, single-cell or CRISPR-screen data are specific to FEPS1.

**Suggested GO terms (verify):**
- GO:0019233 sensory perception of pain
- GO:0050968 detection of chemical stimulus involved in sensory perception of pain
- GO:0050955 thermoception
- GO:0070588 calcium ion transmembrane transport
- GO:0005262 calcium channel activity
- GO:0006979 response to oxidative stress

**Suggested CL terms (verify):**
- CL:0000198 pain receptor cell (nociceptor)
- CL:0002573 Schwann cell
- CL:0000101 sensory neuron

---

## 7. Anatomical structures

- **Organ/system:** Peripheral nervous system (somatosensory). Pain is felt in the upper body: thorax, upper limbs and upper trunk.
- **Tissue/cell:** Primary afferent nociceptors in the dorsal root ganglion (suggested UBERON:0000044) and Schwann cells of peripheral nerves such as the sciatic nerve in mice (PMID 42821339).
- **Subcellular:** Plasma membrane (GO:0005886), where TRPA1 forms an integral tetrameric ion channel complex.
- **Localization:**
  - Suggested UBERON terms: thoracic region / chest (UBERON:0001443) and upper limb/arm (UBERON:0001460). Verify the IDs.
  - Lateralization: not reported; the pain is presumably bilateral.

---

## 8. Temporal development

- **Onset:** Infancy (MedGen).
- **Pattern:** Acute episodes triggered by fasting, stress, fatigue or cold.
- **Course:** Lifelong and episodic, with normal sensory function between episodes (PMID 20547126).
- **Episode duration, frequency and change with age:** Not retrieved. These are likely in the supplement to PMID 20547126.
- **Disease stages, remission patterns, critical periods:** No data.

---

## 9. Inheritance and population

- **Inheritance:** Autosomal dominant (PMID 20547126).
- **Penetrance:** Appears high within the pedigree. A formal estimate and the LOD score were not retrieved.
- **Expressivity, anticipation, mosaicism:** No data.
- **Prevalence:** Unknown. Only one family has been reported, so the condition is ultra-rare.
- **Geography:** Colombia, in a single pedigree. A founder effect within the family is implied by the shared haplotype (PMID 20547126).
- **Sex ratio and carrier frequency:** Not retrieved. Carrier frequency in gnomAD was not retrieved.
- **Consanguinity:** Not relevant to dominant inheritance.

---

## 10. Diagnostics

- **Genetic testing:**
  - Single-gene TRPA1 sequencing, or a multigene pain or channelopathy panel. TRPA1 is on the Genomics England PanelApp "Pain syndromes" panel ([PanelApp](https://panelapp.genomicsengland.co.uk/panels/288/gene/TRPA1/)).
  - The panel should also cover SCN9A, SCN10A and SCN11A to separate FEPS1 from FEPS2–4 (Shen 2022, PMID 36051609; Bennett 2014, PMID 24813307: "can cause familial episodic pain syndromes").
  - Exome or genome sequencing is appropriate when panels are negative.
  - Chromosomal microarray, karyotype, repeat-expansion and mtDNA testing are not indicated.
- **Supportive testing:** Quantitative sensory testing shows normal baseline thresholds. Mustard-oil-provoked secondary punctate hyperalgesia was a research finding (PMID 20547126) and is not a validated clinical test.
- **No biomarkers, imaging or pathology findings.** Nerve conduction studies and skin biopsy would mainly serve to exclude small-fiber neuropathy (Themistocleous 2014, PMID 24778270; title only).
- **Differential diagnosis:**
  - FEPS2–4 (*SCN10A*, *SCN11A*, *SCN9A*).
  - Paroxysmal extreme pain disorder and inherited erythromelalgia (*SCN9A*).
  - Small-fiber neuropathy.
  - Acute porphyrias (episodes triggered by fasting).
  - Cardiac causes of chest or arm pain.
  - Fabry disease (episodic acral pain crises).
- **Screening:** Cascade testing of at-risk relatives is the only rational form of screening. There is no newborn or population screening.

---

## 11. Outcome and prognosis

- No excess mortality has been reported, and no survival data exist.
- Morbidity comes from recurrent debilitating pain. No disability or quality-of-life instruments have been applied.
- Complications, recovery potential and prognostic factors have not been characterized.

---

## 12. Treatment

- **No disease-specific approved therapy.**
- **Rationale for TRPA1 antagonists:** Known TRPA1 antagonists inhibited the mutant channel in vitro, which suggests TRPA1 blockade as a treatment (PMID 20547126). No FEPS1 trial exists.
- **TRPA1 antagonist trials in other pain conditions:**
  - **ISC/GRC 17536** in painful diabetic peripheral neuropathy: NCT01726413, a completed phase 2 trial in 138 patients. The primary endpoint was not met overall; an exploratory subgroup with preserved small-fiber function improved (Jain et al., *Pain*, PMID 34490850; abstract summary only; [CT.gov](https://clinicaltrials.gov/study/NCT01726413)).
  - **Meta-analysis:** pooled results for TRPA1 antagonists in diabetic neuropathy "did not differ significantly from those of the control" (Li et al. 2026, PMID 42417183).
  - **Experimental cold-pain crossover** comparing TRPA1, TRPM8 and Nav1.7/1.8 antagonists in volunteers (Resch 2025, PMID 39693244; unverified summary).
- **Preclinical:**
  - Antioxidant treatment reduced allodynia in N855S mice (PMID 42821339).
  - The natural product phialomustin-B inhibits TRPA1 (IC50 1.35 µM) and docks to "a hotspot region for a gain-of-function mutation, N855S" (Yadav 2025, PMID 40918390).
- **Supportive care:** Trigger avoidance (regular meals, avoiding cold and fatigue) and symptomatic analgesia. These are empirical, without evidence.
- **Pharmacogenomics, gene therapy, cell therapy, RNA therapy, surgery:** None.
- **Suggested NCIT intervention concepts:** ion channel antagonist / TRPA1 antagonist; analgesic; antioxidant; genetic counseling. IDs were not verified.

---

## 13. Prevention

- **Primary prevention:** Not applicable beyond reproductive options. Genetic counseling for a 50% recurrence risk; prenatal or preimplantation testing is possible once the familial variant is known.
- **Secondary prevention:** Cascade testing of relatives.
- **Tertiary prevention:** Avoiding triggers (fasting, cold, exertion or fatigue). This is a mechanistic rationale supported by mouse data (PMID 42821339); there are no human trials.
- **Vaccines, public-health or environmental programs:** Not applicable.

---

## 14. Other species

- No naturally occurring FEPS-like disease has been reported in animals (OMIA not searched successfully).
- Orthologs: mouse *Trpa1* and rat *Trpa1*. Taxon IDs and NCBI Gene IDs were not retrieved; an [NCBI ortholog list](https://ncbi.nlm.nih.gov/gene/8989/ortholog) exists.
- TRPA1 ch

My report was cut off partway through Section 14 (Other species), and I can't produce the rest of it. Sections 1–13 above are complete. Section 14 is unfinished, and Section 15 (Model organisms) and the consolidated source list are missing.

The report is also incomplete for another reason. PubMed, OMIM, Orphanet, Monarch/MONDO, KEGG and the PMC full text of the 2010 discovery paper wouldn't load. The PMIDs therefore come from PubMed search-result listings, and the abstract quotes are short phrases taken from Europe PMC records and search snippets. Details

It looks like my report was cut off near the end. Here is the remainder (sections 14–15 and closing notes), kept brief:

## 14. Other species (continued)

- **Orthologs:** Mouse and rat *Trpa1* are well-studied functional orthologs; NCBI Taxon and Gene IDs were not retrieved in this run.
- **Conservation:** The channel's irritant- and cold-sensing roles are evolutionarily conserved across vertebrates and invertebrates, but no natural animal equivalent of FEPS1 is documented.
- **Zoonotic / cross-species transmission:** Not applicable (monogenic disease).

## 15. Model organisms

- **Knock-in disease model (closest to FEPS1):** Mice engineered to express the N855S mutant TRPA1, using CRISPR-based and Cre-loxP strategies, with cell-type-selective expression in Schwann cells or in sensory neurons (Marini et al. 2026, *J Clin Invest*, PMID 42821339: "we generated mouse models selectively expressing TRPA1mut in Schwann cells or sensory neurons"). These recapitulate trigger-dependent (fasting, cold, restraint) mechanical allodynia and dissect neuronal vs non-neuronal contributions. A matching bioRxiv preprint exists (PPR1223559).
- **Knockout models (foundational TRPA1 biology, not FEPS-specific):** *Trpa1*−/− mice (Bautista 2006, PMID 16564016; Kwan 2006, PMID 16630838) established TRPA1 as the mustard-oil/garlic sensor and its contribution to chemical, and disputedly cold and mechanical, nociception.
- **Heterologous expression systems:** *Xenopus* oocytes and transfected mammalian cell lines (HEK293) for patch-clamp characterization of N855S (PMIDs 20547126, 25724085).
- **Limitations:** Mouse pain behavior cannot reproduce the human report of upper-body-localized episodic pain; the anatomical restriction remains unmodeled.
- **Resources:** MGI (TRPA1/*Trpa1*), IMPC, and the Alliance of Genome Resources are the appropriate repositories; specific strain IDs were not retrieved.

---

## Summary of key gaps in this run

The following could not be retrieved and should be filled from primary sources: the exact cDNA/HGVS nomenclature and ClinVar/gnomAD data for N855S; episode duration/frequency and autonomic features (Kremeyer 2010 supplementary tables); the LOD score and penetrance estimate; and the full OMIM/Orphanet/MONDO/KEGG records (OMIM, MedGen, Monarch and KEGG pages were blocked by bot-checks or proxy refusals). Full-length abstracts were limited to short exact quotes because the available source (Europe PMC) restricts verbatim length.

**Key sources:** [PMC4769261 / Kremeyer 2010 (PMID 20547126)](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4769261/) · [MedGen C3808667](https://ncbi.nlm.nih.gov/gtr/conditions/C3808667) · [NCBI Gene 8989](https://www.ncbi.nlm.nih.gov/gene/8989) · [KEGG H01391](https://www.kegg.jp/entry/H01391) · [JCI 206667 / Marini 2026 (PMID 42821339)](https://www.jci.org/articles/view/206667/pdf) · [NCT01726413](https://clinicaltrials.gov/study/NCT01726413) · [PanelApp Pain syndromes](https://panelapp.genomicsengland.co.uk/panels/288/gene/TRPA1/).

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 24 |
| Resolved | 21 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 3 |
| Terms whose name was checked | 3 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |
| Terms whose name is worth a second look | 2 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0014021` (3 mentions) - the report calls it "if available", "MONDO"; MONDO calls it **familial episodic pain syndrome with predominantly upper body involvement**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `GO:0005886` (1 mention) - the report calls it "Subcellular:** Plasma membrane"; GO calls it **plasma membrane**, and lists "cellular membrane" among its other names
- `UBERON:0001443` (1 mention) - the report calls it "Suggested UBERON terms: thoracic region / chest"; UBERON calls it **chest**, and lists "ventral part of thoracic region" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0014021` - called "if available", "MONDO"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 19 |
| Resolved | 18 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 1 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 8 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 18 |
| On topic | 14 |
| Off topic | 0 |

18 of 19 references resolved; the rest could not be looked up either way.
