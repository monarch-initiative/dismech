---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-31T01:58:00.848305'
end_time: '2026-12-31T02:03:32.403820'
duration_seconds: 331.56
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: DHX9-Related Neurodevelopmental Disorder
  mondo_id: MONDO:0975838
  category: Mendelian
  causal_genes: DHX9
  omim_id: OMIM:620988
  synonyms: MRD75; DHX9-related NDD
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
  web_search_requests: 6
  num_turns: 14
  total_cost_usd: 1.00883969
  session_id: 7cbe6a3b-aa7a-495a-ab01-66122d06fc95
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 99
  retrieval_calls: 97
  assistant_text_blocks: 2
citation_count: 12
reference_validation:
  total_references: 7
  verified: 7
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 6
  quotes_valid: 4
  quotes_unsupported: 2
  unsupported_quote_references:
  - PMID:37467750
  - PMID:37369308
  relevance_assessed: 7
  on_topic: 6
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 69
  verified: 66
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 48
  labels_matching: 47
  labels_variant: 1
  not_configured: 2
  not_configured_terms:
  - OMIM:620988
  - DOID:0061048
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** DHX9-Related Neurodevelopmental Disorder
- **MONDO ID:** MONDO:0975838 (if available)
- **Causal gene(s):** DHX9
- **OMIM:** OMIM:620988
- **Synonyms:** MRD75; DHX9-related NDD
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **DHX9-Related Neurodevelopmental Disorder** covering all of the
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

Progress: the main source (Calame et al. 2023, AJHG) is now covered. Next I'm checking the second cohort paper and looking up ontology terms.

# DHX9-Related Neurodevelopmental Disorder (MRD75): Research Report

**Scope.** This report covers the disease identified by MONDO:0975838 (intellectual developmental disorder, autosomal dominant 75) and OMIM:620988. Its causal gene is **DHX9**: HGNC:2750 (DHX9), DExH-box helicase 9, chromosome 1q25.3. The gene's own OMIM entry is 603115. The same gene is also linked to adult-onset axonal Charcot-Marie-Tooth disease (CMT2). That phenotype is covered here only where it bears on this disease.

**How this was sourced.**
- The main source is Calame et al. 2023 (PMID 37467750). Its abstract was read verbatim. The detail on the cohort, variants, functional assays and mice came from a full-text read in which the middle of the article was available only as a model-made summary, and the last part was not read. Those numbers are marked "(full-text summary)" below and should be checked against the paper.
- The two smaller reports (PMID 37369308 and PMID 43036232) were read only as abstract summaries.
- No GeneReviews chapter, Orphanet entry, ICD code, natural-history study, guideline or clinical trial was found for this disorder.

---

## 1. Disease Information

**What it is.** MRD75 is a rare, autosomal dominant neurodevelopmental disorder caused by heterozygous, mostly de novo, variants in DHX9.
- The Disease Ontology defines it as: "An autosomal dominant intellectual developmental disorder that has_material_basis_in heterozygous mutation in the DHX9 gene on chromosome 1q25" ([DOID:0061048](https://disease-ontology.org/term/DOID:0061048)).
- The core features are developmental delay or intellectual disability. These vary from mild to severe and can come with behavioural problems, hypotonia, microcephaly, seizures and brain MRI changes.

The gene–disease link was first reported in 2023. Calame et al. said DHX9 "exhibits the highest mutational constraint of all DDX/DHX paralogs but remains unassociated with disease traits in OMIM" before their study ([PMID 37467750](https://pubmed.ncbi.nlm.nih.gov/37467750/); [PMC10432148](https://pmc.ncbi.nlm.nih.gov/articles/PMC10432148/)).

**Identifiers**

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0975838 (intellectual developmental disorder, autosomal dominant 75) |
| Parent concepts | MONDO:0100172 (intellectual disability, autosomal dominant); MONDO:0700092 (neurodevelopmental disorder) |
| OMIM | 620988 (MRD75) ([MGI disease page](https://www.informatics.jax.org/disease/OMIM:620988); [LOVD disease #07221](https://databases.lovd.nl/shared/diseases/07221)) |
| Disease Ontology | DOID:0061048 |
| Orphanet | Not found. No ORPHA code could be confirmed. |
| ICD-10 / ICD-11 | No disease-specific code. Usual practice is to code under the intellectual-disability or developmental-disorder categories, but this was not checked against an ICD source. |
| MeSH | No specific heading found |

**Synonyms.** MRD75; intellectual developmental disorder, autosomal dominant 75; DHX9-related neurodevelopmental disorder (DHX9-related NDD).

**Type of evidence.** All of it comes from individual patients: case series and case reports built from exome sequencing, GeneMatcher-type matchmaking and the Undiagnosed Diseases Network. About 22 people with neurodevelopmental features have been described in total: 17 in Calame et al., 1 in Yamada et al., and 1 in Li et al. 2026.

---

## 2. Etiology

**Cause.** The disease is purely genetic. It is caused by heterozygous, rare, damaging variants in DHX9: missense, nonsense, frameshift and splice changes. Calame et al.: "we identified 20 individuals with de novo, ultra-rare, heterozygous missense or loss-of-function (LoF) DHX9 variant alleles" ([PMID 37467750](https://pubmed.ncbi.nlm.nih.gov/37467750/)).

**Genetic risk factors**
- The only established risk factor is carrying a pathogenic DHX9 variant.
- 14 of the 20 variants in the 2023 cohort were confirmed de novo. Parental status was unknown for the rest (full-text summary).
- The gene is highly intolerant of variation. Reported gnomAD metrics are pLI = 1, LOEUF ≈ 0.1 and missense Z ≈ 5.84, which the authors say is "the greatest missense and pLoF intolerance of all DDX/DHX genes" (full-text summary; check against the paper).
- No GWAS signals, susceptibility loci or modifier genes have been reported.

**Environmental risk factors.** None are known. Because the variants mostly arise de novo, parental age is in theory a general risk factor for new mutations, but no DHX9-specific data exist.

**Protective factors.** None are known, genetic or environmental.

**Gene–environment interactions.** None reported. CTD and GxE resources were not checked for this rare disorder.

---

## 3. Phenotypes

The main source is Calame et al. 2023 ([PMID 37467750](https://pubmed.ncbi.nlm.nih.gov/37467750/)). Clinical detail was available for 14 people with neurodevelopmental disease; counts are from the full-text summary. Two further single cases add to the picture:
- **Yamada et al. 2023**, p.(Gly414Arg): short stature, intellectual disability and left ventricular noncompaction cardiomyopathy ([PMID 37369308](https://pubmed.ncbi.nlm.nih.gov/37369308/)).
- **Li et al. 2026**, p.(His514Tyr): global developmental delay, autism spectrum disorder, facial dysmorphism, epilepsy with myoclonic seizures, microcephaly and abnormal brain MRI ([PMID 43036232](https://pubmed.ncbi.nlm.nih.gov/43036232/)).

| Phenotype | Type | HPO term | Frequency (Calame NDD, n=14) | Onset / severity / course |
|---|---|---|---|---|
| Developmental delay / intellectual disability | Sign | HP:0001263 (Global developmental delay); HP:0001249 (Intellectual disability) | 14/14. Also present in both single cases. | Infancy/childhood. Mild to severe (severe in 4 of 14). Non-progressive as far as is known. |
| Behavioural/neuropsychiatric problems (anxiety, OCD, autism, other) | Behavioural | HP:0000739 (Anxiety); HP:0000722 (Compulsive behaviors); HP:0000717 (Autism) | 8/14. ASD also in Li 2026. | Childhood. One person (individual 4) had autism and speech delay with normal intelligence. |
| Dysmorphic features | Physical | HP:0001999 (Abnormal facial shape) | 8/14 | Congenital. No consistent facial pattern ("gestalt") has been described. |
| Axial hypotonia | Sign | HP:0008936 (Axial hypotonia) | 7/14 | Infancy |
| Microcephaly | Physical | HP:0000252 (Microcephaly) | 6/14 (Z −2.14 to −3.39). Also in Li 2026. | Congenital or postnatal (not specified) |
| Seizures | Sign | HP:0001250 (Seizure) | 6/14. Drug-resistant in 3. Myoclonic seizures in Li 2026. | Childhood. No HPO term was found for "drug-resistant epilepsy". |
| Brain MRI abnormalities | Imaging | HP:0002500 (Abnormal cerebral white matter morphology); HP:0002119 (Ventriculomegaly); HP:0033725 (Thin corpus callosum); HP:0002059 (Cerebral atrophy); HP:0001272 (Cerebellar atrophy) | 5 of those scanned | Mostly in the severe cases |
| Cardiac abnormalities | Physical | HP:0001626 (Abnormality of the cardiovascular system); HP:0030682 (Left ventricular noncompaction) | 4/14. LV noncompaction in Yamada 2023. | Congenital or childhood |
| Hyperreflexia | Sign | HP:0001347 (Hyperreflexia) | 3/14 | — |
| Short stature | Physical | HP:0004322 (Short stature) | 3/14. Also in Yamada 2023. | — |
| Increased limb tone | Sign | HP:0001276 (Hypertonia) | 2/14 | — |
| Failure to thrive | Sign | HP:0001508 (Failure to thrive) | 2/14 | Infancy |
| Recurrent infections | Sign | HP:0002719 (Recurrent infections) | 2/14 | — |
| Axonal sensorimotor polyneuropathy | Sign / electrophysiology | HP:0003477 (Peripheral axonal neuropathy) | 1 NDD individual (on EMG/NCS). 3/3 in the CMT2 group. | CMT2: adolescent/adult onset, distal and symmetric. Painful in 2/3 (HP:0033345 Neuralgia; HP:0002936 Distal sensory impairment). |
| Speech delay | Sign | HP:0000750 (Delayed speech and language development) | Reported, but no count retrieved | — |

**Genotype–phenotype pattern.** "quantitative HPO analysis demonstrated genotype-phenotype correlations" ([PMID 37467750](https://pubmed.ncbi.nlm.nih.gov/37467750/)).
- Loss-of-function variants were linked to milder neurodevelopmental disease.
- Missense variants in the nuclear localisation signal (NLS) and p.Arg141Gln were linked to severe disease.

**Possible neuropathy in later life.** The authors suggest that children with the neurodevelopmental form might develop axonal neuropathy as adults. This is a hypothesis, not an observation (full-text summary).

**Quality of life.** No EQ-5D, SF-36, PROMIS or disease-specific quality-of-life data exist. The functional burden can be inferred from the intellectual disability, behavioural problems and drug-resistant epilepsy in a subset, but it has not been measured.

---

## 4. Genetic and Molecular Information

**Gene.** DHX9 (HGNC:2750)
- Location: 1q25.3. Previous symbols: DDX9 and LKP.
- Identifiers: Entrez Gene 1660; Ensembl ENSG00000135829; UniProt Q08211; OMIM 603115 (from the HGNC REST record).
- Protein: nuclear helicase that "regulat[es] transcription, R-loops, and homologous recombination" and interacts with BRCA1 ([PMID 37467750](https://pubmed.ncbi.nlm.nih.gov/37467750/)).
- Function: an ATP-dependent DEAH-box helicase that unwinds double-stranded RNA and RNA–DNA hybrids ([GeneCards](https://www.genecards.org/card/DHX9)).

**Reported variants** (transcript NM_001357.5; Calame table from the full-text summary)

| Variant | Type | Phenotype group | Origin |
|---|---|---|---|
| c.422G>A p.(Arg141Gln) | Missense (raises R-loops) | Severe NDD | de novo |
| c.3497G>C p.(Arg1166Pro) | Missense in NLS; recurrent in 2 families | Severe NDD | de novo |
| c.3488A>G p.(Lys1163Arg) | Missense in NLS | Severe NDD | de novo |
| c.1822T>G p.(Cys608Gly) | Missense | Mild NDD | de novo |
| c.1417G>A p.(Val473Ile) | Missense; 1 heterozygote in gnomAD | Mild NDD | de novo |
| c.1232G>A p.(Gly411Glu) | Missense, helicase motif I (altered ATPase activity) | Mild NDD | de novo |
| c.2282G>A p.(Arg761Gln) | Missense, motif VI (altered ATPase activity) | Mild NDD | de novo |
| c.2281C>T p.(Arg761Trp) | Missense | NDD | de novo |
| c.3155G>A p.(Arg1052Gln) | Missense (from Iossifov et al. autism cohort) | NDD | de novo |
| c.685C>T p.(Arg229Ter) | Nonsense | Mild NDD | de novo |
| c.2290C>T p.(Arg764Ter) | Nonsense | NDD | unknown |
| c.3787C>T p.(Gln1263Ter) | Nonsense, last exon | NDD | unknown |
| c.2075_2076delGA p.(Glu693GlyfsTer7) | Frameshift | NDD | de novo |
| c.627-4dupA | Splice region | NDD (autism, normal IQ) | de novo |
| c.2786+1G>T; c.674-1G>A | Canonical splice | NDD | unknown |
| c.2537A>G p.(Asp846Gly); c.2510G>C p.(Arg837Thr); c.3763G>A p.(Ala1255Thr) | Missense (accumulate in nucleolus) | CMT2 (not MRD75) | 1 de novo; others unknown |
| p.(Gly414Arg) | Missense, ATP-binding motif | Short stature, ID, LV noncompaction | de novo ([PMID 37369308](https://pubmed.ncbi.nlm.nih.gov/37369308/)) |
| c.1540C>T p.(His514Tyr) | Missense, DEIH motif II | Severe NDD with epilepsy | likely de novo ([PMID 43036232](https://pubmed.ncbi.nlm.nih.gov/43036232/)) |

**Variant facts**
- **Population frequency:** all variants are absent from gnomAD except p.Val473Ile (one heterozygote).
- **Origin:** all are germline. Somatic DHX9 changes in cancer are a separate topic and were not reviewed.
- **ACMG classifications and ClinVar entries:** not retrieved for each variant.

**How the variants act.** The mechanism appears to differ by variant class:
1. **Loss of function / haploinsufficiency** for truncating variants. These give milder disease, and Yamada et al. concluded "heterozygous loss-of-function DHX9 variants can cause a neurodevelopmental disorder" ([PMID 37369308](https://pubmed.ncbi.nlm.nih.gov/37369308/)).
2. **Mislocalisation** for NLS missense variants: "Whereas wild-type DHX9 was restricted to the nucleus, NLS missense variants abnormally accumulated in the cytoplasm" ([PMID 37467750](https://pubmed.ncbi.nlm.nih.gov/37467750/)). The authors suggest this "point[s] toward a gain-of-function (GoF), perhaps dominant-negative mechanism" (full-text summary).
3. **Altered ATPase activity** (p.Gly411Glu, p.Arg761Gln).
4. **More R-loops and DNA damage** (p.Arg141Gln).

**Other genetic factors**
- **Modifier genes:** none reported.
- **Epigenetics:** no DNA-methylation episignature has been reported for DHX9.
- **Chromosomal abnormalities:** none specific. Whether 1q25.3 deletions that include DHX9 cause a similar picture was not assessed in DECIPHER.

---

## 5. Environmental Information

There are no known environmental, lifestyle or infectious contributors. This is not applicable to a monogenic, mostly de novo disorder.

---

## 6. Mechanism and Pathophysiology

### Causal chain

1. A heterozygous germline DHX9 variant arises, usually de novo ([PMID 37467750](https://pubmed.ncbi.nlm.nih.gov/37467750/)). The chain then splits by variant class:
   - **2a. Truncating or splice variants:** these lead to reduced DHX9 dosage (haploinsufficiency). The resulting proteins are found in both nucleus and cytoplasm, and their ATPase activity is at background level (in vitro). Loss of function is inferred from the variant class and mild phenotype ([PMID 37369308](https://pubmed.ncbi.nlm.nih.gov/37369308/)).
   - **2b. NLS missense variants** (p.Lys1163Arg, p.Arg1166Pro): these result in cytoplasmic build-up of DHX9 and loss of nuclear DHX9. This was shown in transfected MCF-7 cells and in fibroblasts from individual 6 (in vitro/ex vivo). Possibly a dominant-negative or gain-of-function effect (inferred).
   - **2c. Helicase-core missense variants** (p.Gly411Glu, p.Arg761Gln, p.Gly414Arg, p.His514Tyr): these lead to altered ATP hydrolysis and helicase activity. ATPase activity was shown in vitro for p.Gly411Glu and p.Arg761Gln. For p.His514Tyr, only reduced stability was predicted by modelling ([PMID 43036232](https://pubmed.ncbi.nlm.nih.gov/43036232/)).
   - **2d. p.Arg141Gln:** localisation is normal, but the variant "increased R-loop levels and double-stranded DNA breaks" (in vitro, MCF-7; [PMID 37467750](https://pubmed.ncbi.nlm.nih.gov/37467750/)).
   - **2e. CMT2-type missense variants:** these result in "aberrant nucleolar DHX9 accumulation, a phenomenon previously associated with cellular stress" ([PMID 37467750](https://pubmed.ncbi.nlm.nih.gov/37467750/)).
3. Too little working nuclear DHX9 leads to poorer R-loop resolution and disturbed control of transcription. This was shown for 2d and partly for 2b and truncating variants in cultured cells; in neurons it is inferred.
4. Unresolved R-loops lead to double-strand DNA breaks, genome instability and cell stress. γH2AX was raised in cells; in neurons this is inferred.
5. Stress and dysfunction in developing neurons lead to abnormal brain development, with microcephaly and white-matter, callosal and atrophic MRI changes. This link is inferred: the brain is shown to be affected, but not the cellular steps.
6. Abnormal brain development results in developmental delay or intellectual disability, behavioural problems, seizures and hypotonia (seen clinically).
7. A separate branch: long-term stress in peripheral neurons, including nucleolar stress, leads to axonal degeneration and CMT2-type neuropathy in adolescence or adulthood (inferred). In mice, loss of Dhx9 results in tremor and sensorineural deafness ([PMID 37467750](https://pubmed.ncbi.nlm.nih.gov/37467750/)).

The authors' summary: "these results establish DHX9 as a critical regulator of mammalian neurodevelopment and neuronal homeostasis."

### Checklist detail

- **Molecular pathways:** R-loop resolution; transcription regulation; homologous-recombination DNA repair, with BRCA1 as a partner. No classic signalling pathway (Wnt, MAPK, mTOR and so on) is implicated.
- **GO terms:**
  - Molecular function: GO:0003724 (RNA helicase activity); GO:0003678 (DNA helicase activity); GO:0016887 (ATP hydrolysis activity)
  - Biological process: GO:0062176 (R-loop processing); GO:0000724 (double-strand break repair via homologous recombination); GO:0006357 (regulation of transcription by RNA polymerase II); GO:0006606 (protein import into nucleus); GO:0006913 (nucleocytoplasmic transport); GO:0007399 (nervous system development)
- **Protein dysfunction:** mislocalisation (NLS variants), ATPase defects (motifs I and VI) and loss of protein (truncating variants). AlphaFold or PDB structural analysis was not reviewed, apart from the modelling in Li 2026.
- **Metabolic changes:** none in humans. Knockout mice showed impaired glucose tolerance on ipGTT, and females had higher creatinine and urea (full-text summary; mouse only).
- **Immune involvement:** 2 of 14 patients had recurrent infections. DHX9 has known innate-immune roles ([GeneCards](https://www.genecards.org/card/DHX9)), but no link to the disorder has been shown.
- **Tissue damage:** DNA double-strand breaks and nucleolar stress (cells only).
- **Epigenetics, transcriptomics, proteomics, metabolomics, single-cell, spatial data, CRISPR screens:** no disease-specific data were found.
- **Cell types (proposed):** CL:0000540 (neuron); CL:0011020 (neural progenitor cell); CL:0000101 (sensory neuron) and CL:0000100 (motor neuron) for the neuropathy branch; CL:0000202 (auditory hair cell) for the mouse hearing loss; CL:0000057 (fibroblast) as the patient cell type actually studied.

---

## 7. Anatomical Structures Affected

- **Primary organ:** UBERON:0000955 (brain). Involved parts include UBERON:0000956 (cerebral cortex) through microcephaly and atrophy, UBERON:0002316 (white matter), UBERON:0002336 (corpus callosum) and UBERON:0002037 (cerebellum).
- **Secondary organs:**
  - UBERON:0000948 (heart): cardiac abnormalities in 4 of 14, and LV noncompaction in one case.
  - UBERON:0000010 (peripheral nervous system) and UBERON:0001021 (nerve): axonal neuropathy.
  - UBERON:0001844 (cochlea): hearing loss in mice only.
- **Body systems:** nervous system (main), cardiovascular system, growth (short stature), and possibly the immune system.
- **Subcellular:** GO:0005634 (nucleus) is the normal location. GO:0005737 (cytoplasm) is where NLS variants accumulate. GO:0005730 (nucleolus) is where CMT variants accumulate.
- **Side of body:** brain findings are diffuse and bilateral. The neuropathy is distal and symmetric.

---

## 8. Temporal Development

- **Onset:** developmental features are congenital or start in early childhood, with gradual (insidious) onset. The mean age of the neurodevelopmental group was 10.5 years (full-text summary). CMT2 began in adulthood in 2 of 3 people and in adolescence in 1 (full-text summary).
- **Course:** the developmental features are presumed static and lifelong. No longitudinal data exist and no stages are defined. A neuropathy might develop later in life (hypothesis from Calame et al.).
- **Remission:** not applicable.
- **Critical periods:** not defined. In principle, early childhood is when developmental therapy matters most.

---

## 9. Inheritance and Population

| Feature | Data |
|---|---|
| Inheritance | Autosomal dominant: HP:0000006 (Autosomal dominant inheritance). Mostly de novo. |
| Prevalence / incidence | Unknown. About 22 people with neurodevelopmental features have been published (2023–2026). |
| Penetrance | Unknown. The de novo pattern points to high penetrance for the neurodevelopmental form. Inherited cases and adult CMT carriers with possibly mild neurodevelopmental traits have not been characterised. |
| Expressivity | Very variable, from autism with normal IQ to severe NDD with drug-resistant epilepsy, and in a different phenotype to adult CMT2. |
| Anticipation | Not applicable (no repeat expansions) |
| Germline mosaicism | Not reported. It remains a general recurrence risk after a de novo case. |
| Founder effects / consanguinity | None. Consanguinity is not relevant to a dominant de novo disorder. |
| Recurrent variant | p.Arg1166Pro in two unrelated families |
| Sex ratio, ethnicity, geography | Not reported. Cases come from multinational cohorts (US-led, plus Japan and China). |

---

## 10. Diagnostics

- **Genetic testing is the only way to diagnose it.**
  - Exome or genome sequencing, NCIT:C101295 (Whole Exome Sequencing), identified every reported case ([PMID 37467750](https://pubmed.ncbi.nlm.nih.gov/37467750/); [PMID 43036232](https://pubmed.ncbi.nlm.nih.gov/43036232/)).
  - Testing both parents with the child (trio testing) helps show a variant is de novo.
  - Whether DHX9 is on commercial ID/epilepsy gene panels was not checked in GTR.
  - Microarray, karyotype, FISH, mitochondrial DNA and repeat-expansion tests are not informative for these variants.
- **Supporting tests:**
  - Brain MRI (white matter, ventricles, corpus callosum, atrophy)
  - EEG when seizures occur
  - Echocardiography (cardiac abnormalities; LV noncompaction in one case)
  - EMG/nerve conduction studies if neuropathy is suspected
  - Hearing tests (suggested by the mouse deafness phenotype; hearing loss has not been shown in patients)
- **Functional tests (research only):** DHX9 localisation in patient fibroblasts (cytoplasmic for NLS variants), and S9.6 (R-loop) and γH2AX (DNA-break) staining.
- **Biomarkers, omics diagnostics, episignature:** none established.
- **Clinical criteria:** none. Diagnosis rests on molecular findings.
- **Differential diagnosis:** other helicase-related neurodevelopmental disorders, such as DDX3X and DHX30 (reviewed in PMID 39828505 and PMID 39149612, found via Europe PMC; contents not read), plus other monogenic causes of ID and epilepsy. CMT2 from other genes is the differential for the neuropathy.
- **Screening:** no newborn or carrier screening exists.

---

## 11. Outcome and Prognosis

- **Survival, life expectancy, mortality:** no data. No deaths were reported in the retrieved sources.
- **Morbidity:** lifelong intellectual and developmental disability. Drug-resistant epilepsy in 3 of 14 and cardiac involvement in some.
- **Prognostic factors:**
  - Variant class is the best predictor so far: NLS missense and p.Arg141Gln go with severe disease, truncating variants with milder disease ([PMID 37467750](https://pubmed.ncbi.nlm.nih.gov/37467750/)).
  - Drug-resistant epilepsy and abnormal MRI go with the severe end.
- **Possible complications:** epilepsy-related morbidity; heart failure or arrhythmia if cardiomyopathy is present (heterozygous p.Gly414Arg knock-in mice had a cardiac conduction abnormality; [PMID 37369308](https://pubmed.ncbi.nlm.nih.gov/37369308/)); later neuropathy (hypothesis).
- **Quality-of-life measurements:** none.

---

## 12. Treatment

There is no disease-specific therapy, no pharmacogenomic guidance and no clinical trial. Nothing for DHX9 was found among the retrieved sources; ClinicalTrials.gov was not searched directly.

Management is symptomatic and supportive. The following are usual care for intellectual disability and epilepsy, not evidence specific to DHX9:
- Early developmental intervention, NCIT:C159524 (Early Intervention)
- NCIT:C15302 (Physical Therapy)
- NCIT:C121351 (Occupational Therapy)
- Speech and language therapy (no exact NCIT term found; the nearest is NCIT:C19177 (Speech Therapist))
- Antiseizure medication, NCIT:C264 (Anticonvulsant Agent). Three patients had drug-resistant epilepsy, but the specific drugs were not retrieved.
- Behavioural and psychiatric care for anxiety, compulsive behaviour and autism
- Cardiac follow-up
- Growth and nutrition support for failure to thrive
- Genetic counselling, NCIT:C15240 (Genetic Counseling)

**Experimental ideas:** none in development. Because the mechanism depends on variant class (haploinsufficiency versus mislocalisation or dominant-negative effects), any future gene-directed therapy would probably have to be chosen by variant. This is speculative.

---

## 13. Prevention

- **Primary prevention:** not possible, since most cases are de novo.
- **Counselling:**
  - **After a confirmed de novo variant:** recurrence risk for the parents is low but above the general population, because of possible germline mosaicism. This is general counselling practice; no DHX9-specific data exist.
  - **Affected individuals:** a 50% chance of passing the variant to each child.
- **Prenatal or preimplantation testing:** technically possible once the family variant is known.
- **Tertiary prevention:** monitor for seizures, heart problems, growth, hearing and, in older patients, neuropathy.
- **Vaccines, public-health measures, preventive medication:** not applicable.

---

## 14. Other Species / Natural Disease

- **Naturally occurring disease in animals:** no DHX9-related disease found (OMIA was not searched directly).
- **Conservation:** DHX9 is a conserved DEAH-box helicase. The Drosophila melanogaster (NCBITaxon:7227) ortholog is *maleless (mle)*, which Calame et al. cite as supporting evidence (full-text summary).
- **Orthologs:** mouse *Dhx9* in Mus musculus (NCBITaxon:10090). Its NCBI Gene ID was not retrieved.
- **Zoonotic potential:** not applicable.

---

## 15. Model Organisms

| Model | Details | How well it matches the human disease |
|---|---|---|
| **Mouse Dhx9 knockout** (Tm1b(EUCOMM)Hmgu; exon 4 deleted, predicted null; homozygous) ([PMID 37467750](https://pubmed.ncbi.nlm.nih.gov/37467750/)) | "Dhx9−/− mice exhibited hypoactivity in novel environments, tremor, and sensorineural hearing loss." The full-text summary also lists less rearing, reduced grip strength, tremor in 3/15, absent auditory brainstem response, lower body weight, impaired glucose tolerance, and blood-count and kidney-marker changes. | Partial: behaviour, neuromuscular signs and growth. Homozygous mice survived, unlike an earlier knockout reported as embryonic lethal (Lee et al. 1998, as cited by Calame et al.). Heterozygous animals, the human-relevant genotype, were not studied. |
| **Mouse Gly414Arg knock-in** (heterozygous) ([PMID 37369308](https://pubmed.ncbi.nlm.nih.gov/37369308/)) | Smaller body size, reduced emotionality, cardiac conduction abnormality | Good for short stature, behaviour and heart involvement |
| **Transgenic Drosophila** expressing DHX9 p.Gly414Arg ([PMID 37369308](https://pubmed.ncbi.nlm.nih.gov/37369308/)) | Abnormal nucleus/cytoplasm localisation; weaker biological effect than wild type, consistent with partial loss of function | Shows mechanism only |
| **Cultured cells** (MCF-7, PC-3, HEK293T transfections; patient fibroblasts) | Localisation, ATPase, R-loop and γH2AX assays | Shows mechanism only; no neuronal cells |

- **Not reported:** zebrafish (Danio rerio, NCBITaxon:7955) models, iPSC-derived neurons and brain organoids. These are the main gaps, since no model yet shows the neuronal mechanism directly.
- **Resources:** MGI ([OMIM:620988 page](https://www.informatics.jax.org/disease/OMIM:620988)); IMPC and EUCOMM for the Dhx9 Tm1b allele.

---

## Key evidence and quotes

| PMID | Type | Key quote or finding |
|---|---|---|
| [37467750](https://pubmed.ncbi.nlm.nih.gov/37467750/) (Calame et al., Am J Hum Genet 2023;110:1394–1413) | Human cohort, cell studies, mouse | "we identified 20 individuals with de novo, ultra-rare, heterozygous missense or loss-of-function (LoF) DHX9 variant alleles"; "NLS missense variants abnormally accumulated in the cytoplasm"; "Two NDD-associated variants, p.Gly411Glu and p.Arg761Gln, altered DHX9 ATPase activity"; "The severe NDD-associated variant p.Arg141Gln … increased R-loop levels and double-stranded DNA breaks"; "Dhx9−/− mice exhibited hypoactivity in novel environments, tremor, and sensorineural hearing loss" |
| [37369308](https://pubmed.ncbi.nlm.nih.gov/37369308/) (Yamada et al., Eur J Med Genet 2023;66:104804) | Human case, fly, mouse | De novo p.(Gly414Arg) with short stature, ID and LV noncompaction cardiomyopathy. The knock-in mouse matched parts of the picture. The authors conclude heterozygous loss-of-function DHX9 variants can cause a neurodevelopmental disorder (paraphrased from the abstract). |
| [43036232](https://pubmed.ncbi.nlm.nih.gov/43036232/) (Li et al., Int J Dev Neurosci 2026;86:e70194) | Human case, computer modelling | c.1540C>T p.(His514Tyr) in the DEIH motif. Features: global developmental delay, autism, epilepsy with myoclonic seizures, microcephaly, abnormal MRI. Modelling predicts reduced protein stability. |
| 39828505 (Trends Genet 2025); 39149612 (Front Mol Neurosci 2024) | Reviews | DEAD/DEAH-box helicases in neurodevelopmental disorders. Found via Europe PMC; contents not read. |

### Sources
- [Calame et al. 2023, PubMed 37467750](https://pubmed.ncbi.nlm.nih.gov/37467750/) and [full text, PMC10432148](https://pmc.ncbi.nlm.nih.gov/articles/PMC10432148/)
- [Yamada et al. 2023, PubMed 37369308](https://pubmed.ncbi.nlm.nih.gov/37369308/) and [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/S1769721223001106)
- [Li et al. 2026, PubMed 43036232](https://pubmed.ncbi.nlm.nih.gov/43036232/) and [Wiley](https://onlinelibrary.wiley.com/doi/10.1002/jdn.70194)
- [Disease Ontology DOID:0061048](https://disease-ontology.org/term/DOID:0061048)
- [MGI OMIM:620988](https://www.informatics.jax.org/disease/OMIM:620988)
- [LOVD MRD75 #07221](https://databases.lovd.nl/shared/diseases/07221)
- [GeneCards DHX9](https://www.genecards.org/card/DHX9)
- [Baylor College of Medicine news](https://www.bcm.edu/news/variations-in-gene-dhx9-underly-wide-spectrum-of-human-neurodevelopmental-disorders-and-neuropathy)
- [medRxiv preprint](https://medrxiv.org/content/10.1101/2023.03.01.23286475v1.full-text)
- Ontology IDs were checked through the EBI OLS4 API; HGNC data came from the genenames.org REST service.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 7 |
| Resolved | 7 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 6 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 2 |
| References weighed for topical relevance | 7 |
| On topic | 6 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

1 of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:37467750`: "quantitative HPO analysis demonstrated genotype-phenotype correlations"
  - closest text in source: "Quantitative Human Phenotype Ontology (HPO) analysis demonstrated genotype-phenotype correlations with LoF variants causing mild NDD phenotypes and nuclear localization signal (NLS) missense variants causing severe NDD"
- `PMID:37369308` *(abstract only)*: "heterozygous loss-of-function DHX9 variants can cause a neurodevelopmental disorder"
  - closest text in source: "In conclusion, we established that heterozygosity for a loss-of-function variant of DHX9 can lead to a new neurodevelopmental disorder."

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 69 |
| Resolved | 66 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 48 |
| Terms named correctly | 47 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `NCBITaxon:10090` (1 mention) - the report calls it "Orthologs:** mouse *Dhx9* in Mus musculus"; NCBITaxon calls it **Mus musculus**

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:620988` (7 mentions)
- `DOID:0061048` (6 mentions), reported as "Disease Ontology"

66 of 69 terms resolved to a current term; the rest could not be looked up either way.