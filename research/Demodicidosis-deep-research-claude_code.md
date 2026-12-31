---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-11-30T01:57:00.372825'
end_time: '2026-11-30T02:00:13.464801'
duration_seconds: 193.09
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Demodicidosis
  mondo_id: MONDO:0017280
  category: Infectious Disease
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: Demodex disease or disorder; Demodex infectious disease; Demodex caused
    disease or disorder; Demodicosis; demodectic mange; red mange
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
  web_search_requests: 21
  num_turns: 30
  total_cost_usd: 1.1881211
  session_id: c6f64bc7-9495-45bd-a809-25398e2258dc
  stop_reason: end_turn
  permission_denials: 5
  denied_tools:
  - Bash
  tool_calls: 29
  retrieval_calls: 22
  assistant_text_blocks: 2
citation_count: 38
reference_validation:
  total_references: 29
  verified: 29
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 8
  quotes_valid: 7
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMC:PMC12316822
  quotes_not_checkable: 2
  relevance_assessed: 29
  on_topic: 20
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
  labels_matching: 1
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Demodicidosis
- **MONDO ID:** MONDO:0017280 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Demodex disease or disorder; Demodex infectious disease; Demodex caused disease or disorder; Demodicosis; demodectic mange; red mange
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Demodicidosis** covering all of the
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

I'm pulling demodicosis literature from PubMed. Running scripts needs approval, so I'm switching to direct web queries instead.

I'm writing the report now from the sources I found through web search.

# Demodicidosis (Demodicosis): Disease Characteristics Report

**Scope and interpretation.** This report covers MONDO:0017280, Demodicidosis. It is an infestation by *Demodex* mites, mainly *Demodex folliculorum* and *Demodex brevis* in humans and *Demodex canis* in dogs. **There is no human causal gene.** The template records none, and this is an infectious or parasitic condition, not a Mendelian one. Host susceptibility markers (HLA, and DLA in dogs) are covered as risk factors.

**Method limits.** Programmatic PubMed access (E-utilities) was blocked in this session. All evidence below comes from web searches of PubMed, PMC, publisher and guideline pages.
- **PMIDs:** Given only where a retrieved PubMed or PMC record showed one. Several landmark papers are cited by DOI or journal details because their PMIDs could not be confirmed.
- **Quotes:** Text in quotation marks is abstract or record wording as returned by the search tool, not checked against the full papers.
- **Ontology terms:** Given as labels only. Their numeric IDs were not retrieved and should be looked up before loading into the knowledge base.

---

## 1. Disease Information

**Overview.** *Demodex* mites are near-universal commensals of the human pilosebaceous unit.
- **Universal carriage:** A DNA-based study found that "100% of people over 18 years of age appear to host at least one Demodex species, suggesting that Demodex mites may be universal associates of adult humans" (Thoemmes et al., PLoS One 2014, PMID 25162399; https://pubmed.ncbi.nlm.nih.gov/25162399/).
- **Disease definition:** Demodicosis is disease linked to mite overgrowth, usually measured as density, together with inflammation.
- **Classification:** Chen and Plewig proposed "to classify human demodicosis into a primary form and a secondary form, which is associated mainly with immunosuppression" (Br J Dermatol 2014;170(6):1219–1225, DOI 10.1111/bjd.12850; https://zendy.io/title/10.1111/bjd.12850; PMID not confirmed).
  - Primary forms: spinulate demodicosis (pityriasis folliculorum); papulopustular or nodulocystic (conglobate); ocular; and auricular.
  - A descriptive classification was published in response (PMID 25600359; https://pubmed.ncbi.nlm.nih.gov/25600359/).

**Identifiers**

| System | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0017280 (Demodicidosis) | Template |
| ICD-10 (WHO) | B88.0 "Other acariasis" (includes dermatitis due to *Demodex* species) | NHS ICD-10 browser: https://classbrowser.nhs.uk/ICD-10-5TH-Edition/vol1/block-b85-b89.htm |
| ICD-10-CM | B88.01 "Infestation by Demodex mites" (new subcode split from B88.0) | https://www.unboundmedicine.com/icd/view/ICD-10-CM/1432564/all/B88_01___Infestation_by_Demodex_mites ; https://findacode.com/newsletters/aha-coding-clinic/icd/demodex-blepharitis-I124003.html |
| SNOMED CT | 414495006 "Infestation by Demodex" (maps to ICD-10 B88.0) | https://terminologie.nictiz.nl/terminology/snomed/viewConcept/414495006 |
| Orphanet / OMIM / MeSH | Not verified. No OMIM entry is expected (non-genetic). The likely MeSH home is "Mite Infestations", but this is unconfirmed. | — |

**Synonyms:** demodicosis; Demodex infestation; Demodex disease or disorder; demodectic mange and red mange (veterinary); pityriasis folliculorum (spinulate form); Demodex blepharitis (ocular form).

**Evidence source type.** The evidence is aggregated disease-level literature: case-control studies, meta-analyses, randomized trials, case series and reviews. None of it is EHR-derived.

---

## 2. Etiology

**Causal agents**
- **Human:** *D. folliculorum* (hair follicle) and *D. brevis* (sebaceous glands and ducts).
  - Cheng, Sheha and Tseng: "Demodex folliculorum causes chronic anterior blepharitis whereas Demodex brevis causes posterior blepharitis, meibomian gland dysfunction, recurrent chalazia, and refractory keratoconjunctivitis" (Curr Opin Ophthalmol 2015;26(4):295–300, DOI 10.1097/ICU.0000000000000168; PMID not confirmed).
- **Proposed bacterial co-factor:** *Bacillus oleronius* "has been isolated from a Demodex mite from a patient with papulopustular rosacea" (Jarmuda et al. review; https://mural.maynoothuniversity.ie/id/eprint/4092/1/SJ_Demodex_folliculorum.pdf).

**Risk factors: host genetic (human)**
- **HLA class I:** In 25 patients and 150 controls, Akilov and Mumcuoglu found demodicosis associated with HLA-A3-Cw4, A3-Cw2, A3-B17, A3-B35 and B35-Cw4 haplotypes.
  - The Cw2/Cw4 association was linked to fewer NK cells.
  - Clin Exp Dermatol 2003, indexed as MEDLINE 12558635: https://pesquisa.bvsalud.org/portal/resource/en/mdl-12558635.
  - Follow-up: Mumcuoglu and Akilov, Dermatology 2005;210:109–114, DOI 10.1159/000082565.
- **Caveat:** These are small, older studies. Treat them as preliminary.

**Risk factors: environmental and host state**
- **Immunosuppression:** The defining driver of secondary demodicosis. Reported settings include HIV/AIDS, immunosuppressive treatment, cancer and chemotherapy (leukaemia, lymphoma), and diabetes.
- **Mixed evidence on immunosuppression:** A 2022 review found "4 original works deny the correlation between demodicosis and immunosuppression whereas 9 original works suggest that correlation" (Marquardt-Feszler et al., Postepy Dermatol Alergol 2022, PMID 36457664, PMC9704464; https://pmc.ncbi.nlm.nih.gov/articles/PMC9704464).
- **Age:** Carriage rises with age. DNA was found in only about 70% of 18-year-olds, against 100% of older adults (https://www.nationalgeographic.com/science/article/you-almost-certainly-have-mites-on-your-face, reporting PMID 25162399).
- **Rosacea:** In a meta-analysis of 23 case-control studies (1,513 rosacea patients), rosacea had OR 9.039 (95% CI 4.827–16.925) for *Demodex* infestation (Chang and Huang, JAAD 2017, PMID 28711190; https://pubmed.ncbi.nlm.nih.gov/28711190/).

**Protective factors**
- The HLA-A2 phenotype was reported as "2.9 times more resistant to demodicosis" (Akilov and Mumcuoglu 2003; https://pesquisa.bvsalud.org/portal/resource/en/mdl-12558635).
- No environmental protective factors were established in the retrieved literature.

**Gene–environment interaction**
- The working model combines HLA-linked susceptibility with immune state. Under that model, overgrowth follows when host immune control is weakened by immunosuppression.
- In dogs, a heritable defect in T-cell responses to *Demodex* is proposed (Section 14).
- No formal G×E studies were found.

---

## 3. Phenotypes

Frequencies are mostly unavailable. They are given where sources reported them.

| Phenotype | Type | Onset, severity, course | Frequency or evidence | Suggested HPO term (label) |
|---|---|---|---|---|
| Facial erythema, rosacea-like eruption | Sign | Adult; chronic, fluctuating | *Demodex* in 70.4% of rosacea patients vs 31.8% of controls (PMID 28711190) | Facial erythema |
| Papules and pustules (papulopustular demodicosis) | Sign | Adult; mild to moderate | Primary-form subtype (Chen and Plewig 2014) | Papule; Pustule; Folliculitis |
| Follicular scaling, "spinulate" plugs (pityriasis folliculorum) | Sign | Adult; non-inflammatory | Primary-form subtype | Follicular hyperkeratosis |
| Nodulocystic or conglobate lesions | Sign | Severe, uncommon | Primary-form subtype | Skin nodule |
| Cylindrical eyelash dandruff (collarettes) | Sign, often pathognomonic | Prevalence rises with age; chronic | 57.7% of patients at eye clinics (Titan study) | Blepharitis |
| Anterior/posterior blepharitis, meibomian gland dysfunction, chalazia, keratoconjunctivitis | Sign | Chronic, relapsing | Cheng et al. 2015 | Blepharitis; Chalazion; Keratoconjunctivitis |
| Eyelid itching, irritation, eyelash loss | Symptom | Chronic | — | Pruritus; Madarosis |
| External ear canal itching (auricular demodicosis) | Symptom | — | Primary-form subtype | Pruritus |
| Widespread or severe eruptions in immunosuppressed patients | Sign | Variable, can be severe | Secondary form (PMID 36457664) | — |

**Titan study.** Collarettes were present in 57.7% (595/1,032) of consecutive patients at six US eye clinics. Of those with collarettes, 44% had never been diagnosed with blepharitis (Trattler et al., Clin Ophthalmol 2022; PMC9017705, https://pmc.ncbi.nlm.nih.gov/articles/PMC9017705).

**Quality of life.** No validated, demodicosis-specific quality-of-life data were found. Ocular symptoms and visible facial lesions are the main burdens.

---

## 4. Genetic and Molecular Information

**Causal genes, pathogenic variants (ClinVar/ACMG), allele frequencies, epigenetics, chromosomal abnormalities: not applicable.** This is a parasitic infestation with no germline or somatic causal variants.

**Host modifiers:** HLA class I (A2 protective; Cw2/Cw4 risk), from small association studies (Section 2).

**Pathogen genome**
- The *D. folliculorum* nuclear genome is about 51.5 Mbp and about 97.4% BUSCO-complete.
- It shows "extensive genome reduction through relaxed selection and genetic drift" from its permanent association with the host.
- The authors propose the mite is transitioning "from an ectoparasite to an obligate symbiont."
- The press-reported loss of UV-protection and daylight-wake genes is unverified against the paper.
- Source: Smith and Manzano-Marín et al., Mol Biol Evol 2022;39(6):msac125; PMC9218549, https://pmc.ncbi.nlm.nih.gov/articles/PMC9218549. The PMID was not retrieved, and one count reported (9,707 proteins) conflicts with the abstract's "smallest gene set" framing, so check it before use.

---

## 5. Environmental Information

**Infectious agents**
- *Demodex folliculorum*, *D. brevis* (human); *D. canis* (dog); *D. musculi* (mouse).
- *Bacillus oleronius* has been proposed as a mite-associated bacterium. Its antigens reportedly induce peripheral blood mononuclear cell proliferation in rosacea patients (PMC7584533 figure legend).
- NCBI Taxonomy IDs were not retrieved.

**Lifestyle and toxins**
- No toxicant data (CTD) were found.
- Proposed factors such as cosmetics or oily skin were not supported by retrieved primary data.

---

## 6. Mechanism / Pathophysiology

**Causal chain**
1. Universal colonization of pilosebaceous units by *D. folliculorum* and *D. brevis*, which complete a roughly 14–18-day life cycle on the host. This leads to a stable, low-density commensal population.
   - Sources: PMID 25162399; review PMC12316822, https://pmc.ncbi.nlm.nih.gov/articles/PMC12316822.
2. At low density, the mites dampen host Toll-like receptor (TLR) signalling, which favours their survival.
   - Evidence: in vitro, SZ95 sebocyte line.
   - Source: Lacey et al., Br J Dermatol 2018;179:420–430, PMID 29532463, https://pubmed.ncbi.nlm.nih.gov/29532463.
3. A loss of host control lets mites overgrow, reaching densities above 5 mites/cm² on standardized skin surface biopsy (SSSB). Two branches lead here:
   - **(a)** Immunosuppression, giving secondary demodicosis (PMID 36457664).
   - **(b)** Host-genetic susceptibility such as HLA-Cw2/Cw4 with reduced NK cells, or unknown primary causes, giving primary demodicosis. This branch is inferred from association studies.
4. High mite density activates TLR2, which results in pro-inflammatory cytokine and IL-8 secretion by sebocytes.
   - "High numbers of Demodex induced proinflammatory cytokine secretion, whereas lower numbers did not" (PMID 29532463, in vitro).
   - TLR2 and NLRP3 upregulation in rosacea is proposed (review figure, PMC7584533). This is inferred in humans.
5. Three further damage routes feed inflammation (review-level synthesis; https://pmc.ncbi.nlm.nih.gov/articles/PMC10351901):
   - **(a)** Direct mechanical damage: follicle distension, and in the eyelid, collarettes and lash follicle damage.
   - **(b)** Vector role for bacteria such as *B. oleronius*.
   - **(c)** Hypersensitivity to mite debris.
6. Perifollicular inflammation produces papules, pustules and erythema (papulopustular demodicosis, or worsening of rosacea).
   - On the eyelid, it produces blepharitis, meibomian gland dysfunction, chalazia and keratitis (Cheng et al. 2015).
7. Rosacea causality is unresolved. "A causal relationship could not be established by case-control studies" (PMID 28711190).

**Mechanism checklist**
- **Pathways:** TLR2 signalling; NLRP3 inflammasome (proposed); IL-8 chemokine signalling.
- **Suggested GO processes:** toll-like receptor 2 signaling pathway; inflammatory response; NLRP3 inflammasome complex assembly; interleukin-8 production; defense response to other organism.
- **Suggested CL cell types:** sebocyte; keratinocyte; natural killer cell; T cell; neutrophil.
- **Omics:** No published GEO, proteomic, metabolomic, single-cell or spatial datasets specific to human demodicosis were found.

---

## 7. Anatomical Structures Affected

**Organ and system**
- **Primary:** skin (integumentary system), especially facial skin (cheeks, nose, forehead).
- **Ocular adnexa:** eyelid margin, eyelash follicles, meibomian glands.
- **Other:** external auditory canal.
- **Secondary:** cornea and conjunctiva (keratoconjunctivitis).

**Tissue and cell level**
- *D. folliculorum* lives in the hair follicle infundibulum.
- *D. brevis* lives in sebaceous glands and ducts, "feeding on gland cells" (PMC12316822).
- Suggested CL: sebocyte; keratinocyte.

**Subcellular level:** not applicable.

**Suggested UBERON labels:** skin of face; hair follicle; sebaceous gland; eyelid; eyelash; tarsal (meibomian) gland; external acoustic meatus.

**Lateralization:** facial disease is usually bilateral and symmetric. Unilateral presentations occur, but no frequency was retrieved.

---

## 8. Temporal Development

**Onset**
- Usually adult or older adult. Colonization rises after puberty: 70% DNA positivity at age 18, against 100% in older adults (PMID 25162399).
- Onset is insidious and chronic.

**Course**
- Chronic and relapsing.
- No formal staging exists.
- Treatment-induced remission is typical, but recurrence is common (Section 12).

**Critical periods**
- Periods of immunosuppression: HIV, chemotherapy, transplant.
- In dogs, the juvenile period (Section 14).

---

## 9. Inheritance and Population

**Inheritance in humans:** not Mendelian. HLA associations suggest polygenic or immunogenetic susceptibility. Penetrance, anticipation and similar concepts do not apply.

**Epidemiology**
- **Colonization:** 100% of adults by DNA, but mites were seen directly in only 14% of 253 volunteers (PMID 25162399 and coverage).
- **Ocular disease:** collarette prevalence of 57.7% among eye-clinic patients (PMC9017705). This is a clinic-based figure, not a population prevalence.
- **Rosacea association:** 70.4% of rosacea patients were mite-positive vs 31.8% of controls (PMID 28711190).
- **Population-based figures:** no population incidence or prevalence of clinical demodicosis per 100,000 was found. Sex ratio and geographic data are not established.

---

## 10. Diagnostics

**Standardized skin surface biopsy (SSSB)**
- A density above 5 mites/cm² was reported as 98% specific for papulopustular rosacea (Forton and Seys, 1993).
- A two-step criterion gave 98.7% sensitivity and 95.5% specificity in 1,044 patients: first biopsy above 5/cm², or second biopsy (same site, after ether cleansing) above 10/cm².
  - Source: Forton and De Maertelaer, Acta Derm Venereol 2017;97(2):242–248, DOI 10.2340/00015555-2528; https://www.medicaljournals.se/acta/content/abstract/10.2340/00015555-2528.
- Thresholds vary across studies (for example, ≥6/cm²).

**Other tests**
- **Ocular:** slit-lamp detection of collarettes; microscopy of epilated lashes.
- **Skin:** direct microscopic examination, skin scraping, histopathology showing perifollicular infiltrate with mites.
- **PCR:** detects *Demodex* DNA, but carriage is universal, so a positive result is not diagnostic by itself.

**Genetic testing, CMA, karyotype and omics diagnostics:** not applicable.

**Differential diagnosis**
- Rosacea; acne vulgaris; perioral dermatitis; bacterial folliculitis; seborrhoeic dermatitis.
- Staphylococcal and meibomian blepharitis for the ocular form.
- Scabies, which is coded separately as B86.

**Screening:** no population screening applies. Examination for collarettes is advised in patients seen for eye care, given underdiagnosis (PMC9017705).

---

## 11. Outcome / Prognosis

- **Mortality:** no deaths were reported in the retrieved literature.
- **Course:** chronic, with relapses.
- **Morbidity:** ocular surface inflammation, chalazia and keratitis.
- **Secondary demodicosis:** more extensive and severe eruptions in immunosuppressed people (PMID 36457664).
- **Prognostic factors and biomarkers:** none validated. Mite density is used as a monitoring endpoint.

---

## 12. Treatment

**Lotilaner ophthalmic solution 0.25% (Xdemvy)**
- **Mechanism:** isoxazoline; GABA-Cl channel antagonist.
- **Approval:** FDA-approved in July 2023 for *Demodex* blepharitis (https://eyewiki.aao.org/Lotilaner).
- **Saturn-2 trial:** phase 3, n = 412, twice daily for 6 weeks.
  - Collarette cure at day 43: 56.0% vs 12.5% for vehicle (P < 0.0001).
  - Mite eradication: 51.8% vs 14.6%.
  - "Generally safe and well tolerated."
  - Source: Gaddie et al., Ophthalmology 2023, PMID 37285925, https://pubmed.ncbi.nlm.nih.gov/37285925/.
- **Saturn-1 trial:** mite eradication 67.9% vs 17.6% (PMC11368203).
- **Pivotal FDA review:** https://www.accessdata.fda.gov/drugsatfda_docs/nda/2023/217603Orig1s000MedR.pdf

**Ivermectin 1% cream**
- **Mechanism:** macrocyclic lactone with acaricidal and anti-inflammatory effects.
- **Pilot data:** in 20 patients with moderate-to-severe papulopustular rosacea, mite density fell significantly at weeks 6 and 12 (P < 0.001).
  - The authors concluded that "Topical ivermectin 1% cream acts by a dual, anti-inflammatory and anti-parasitic mode of action."
  - Source: Schaller et al., JEADV 2017, PMID 28653460, https://pubmed.ncbi.nlm.nih.gov/28653460/. Small and uncontrolled.
- **Pivotal rosacea trials:** Stein Gold 2014, PMID 24595578.

**Tea tree oil and terpinen-4-ol (lid hygiene)**
- Terpinen-4-ol "was the most potent ingredient" and "the only ingredient in TTO that remained effective at a concentration of 1%."
- Source: Tighe, Gao and Tseng, Transl Vis Sci Technol 2013, PMID 24349880, https://pmc.ncbi.nlm.nih.gov/articles/PMC3860352.
- **Conflict of interest:** the authors hold patents and employment ties to a company that sells it.

**Other therapies**
- Metronidazole, permethrin and oral ivermectin are commonly used.
- Chen and Plewig note treatment is "weakly evidence based" and optimal acaricide concentrations remain undetermined (DOI 10.1111/bjd.12850). The immunocompromised-patient review agrees (PMID 36457664).

**Advanced therapeutics** (gene, cell, RNA, immunotherapy): not applicable.

**Pharmacogenomics:** none established.

**Trial:** Demodex Blepharitis Treatment Study (NCT01647217; https://classic.clinicaltrials.gov/ct2/show/NCT01647217).

**Suggested NCIT labels:** Lotilaner; Ivermectin; Metronidazole; Permethrin; Tea Tree Oil; Terpinen-4-ol.

---

## 13. Prevention

- **Primary prevention:** no vaccine and no validated measure. Colonization is universal.
- **Secondary prevention:** routine examination for collarettes at eye-care visits (PMC9017705).
- **Tertiary prevention:** sustained lid hygiene, and monitoring of mite density after treatment to limit relapse.
- **Immunosuppressed patients:** awareness of demodicosis.
- **Genetic counselling:** not applicable in humans. In dogs, affected juvenile-onset dogs should not be bred (https://wcvm.usask.ca/learnaboutparasites/parasites/demodex-canis.php).

---

## 14. Other Species / Natural Disease

**Dogs (*D. canis*; demodectic or "red" mange)**
This is the most important veterinary form.

- **Heritability:** "A genetic predisposition for developing canine juvenile generalized demodicosis exists; however, the primary defect leading to the disease remains unknown." A heritable T-cell defect specific to *D. canis* is proposed.
  - Source: Ferrer et al., "Immunology and pathogenesis of canine demodicosis," PMID 24910252, https://pubmed.ncbi.nlm.nih.gov/24910252/.
- **Breeds (UK VetCompass):** bulldog and bull terrier types and Shar-Pei had high odds of juvenile demodicosis. Labrador retrievers and German shepherds had reduced odds (https://link.springer.com/article/10.1186/s13071-020-04159-2).
- **Dog genetics:**
  - A DLA class II association, and a candidate risk locus still awaiting validation, were reported by the SLU (Swedish University of Agricultural Sciences) group, including a protective DLA haplotype (https://slu.se/en/faculties/vh/research/forskningsprojekt/hund/hundgenetikgruppen-demodikos).
  - Microsatellite associations were reported in Boxers and Argentinean Mastiffs.
  - No published GWAS was found.
  - OMIA and VBO identifiers were not retrieved.
- **Diagnosis:** "Deep skin scrapings are the diagnostic gold standard" (Mueller et al., WAVD consensus, Vet Dermatol 2020, DOI 10.1111/vde.12806).
- **Treatment (WAVD 2020):**
  - Oral ivermectin 0.3–0.6 mg/kg daily, moxidectin 0.3–0.5 mg/kg, milbemycin oxime 1–2 mg/kg, or subcutaneous doramectin 0.6 mg/kg weekly.
  - Isoxazolines are "an excellent treatment option."
  - Monitor monthly until the second negative scraping.
  - Earlier guidelines: PMID 22329600.
- **Isoxazoline evidence:** fluralaner was "highly effective" in a 134-dog European trial (Parasites and Vectors; https://link.springer.com/article/10.1186/s13071-020-04159-2 context). Prognosis has shifted from guarded to good (https://open.lib.umn.edu/animaldermatology/chapter/canine-demodicosis-new).

**Comparative biology**
- Juvenile-onset canine disease is strongly familial and immunogenetic, a parallel to the human HLA findings.
- Both species show overgrowth under immunosuppression.

**Zoonotic potential:** none. *Demodex* species are host-specific. This is inferred from host specificity; no dedicated zoonosis source was retrieved.

---

## 15. Model Organisms

**Mouse (*Demodex musculi*)**

Natural outbreaks in immunodeficient colonies serve as de facto models.
- **Th2-deficient strain:** among cohoused strains, clinical signs appeared only in Th2-deficient BALB/c-Tg(DO11.10)Il13-null mice, "suggesting that the phenotypic dysfunction of Th2 immunity is sufficient for persistent infestation." Infestation was also seen in NSG and Rag2/Il2rg-null mice.
  - Source: Smith et al., Comp Med 2016; PMC4983169, https://pmc.ncbi.nlm.nih.gov/articles/PMC4983169.
- **Rag1-null TRP1/TCR mice:** developed ocular lesions and ulcerative dermatitis. The authors suggest Rag1-null mice "may serve as a useful model to study human and canine demodecosis" (PMC5557203, https://pmc.ncbi.nlm.nih.gov/articles/PMC5557203).
- **Strain comparison:** after experimental infestation, NSG mice had the highest mite burden. BALB/c mice mounted the most effective response of the immunocompetent strains (Henderson, Schietinger and Lipman 2020; PMC7446637).
- **Detection methods:** compared in Nashat et al. (PMC5868384).

**Limitations**
- Mouse models use a different mite species.
- Disease requires profound immunodeficiency.
- No rosacea-like or ocular-adnexal phenotype matches human disease.

**In vitro:** SZ95 sebocyte co-culture with mites (PMID 29532463).

**Not available:** zebrafish, *Drosophila*, worm and organoid models.

---

### Key uncertainties
- **Rosacea causality:** the causal role of *Demodex* in rosacea is unproven (PMID 28711190).
- **Human host genetics:** rests on small HLA studies.
- **Therapy evidence:** outside lotilaner for blepharitis and ivermectin in rosacea, the evidence for therapy is weak.
- **Epidemiology:** population-level epidemiology of clinical demodicosis is lacking.

---

## Sources
- https://pubmed.ncbi.nlm.nih.gov/25162399/
- https://zendy.io/title/10.1111/bjd.12850
- https://pubmed.ncbi.nlm.nih.gov/25600359/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC9704464
- https://pmc.ncbi.nlm.nih.gov/articles/PMC12316822
- https://pesquisa.bvsalud.org/portal/resource/en/mdl-12558635
- https://pubmed.ncbi.nlm.nih.gov/29532463
- https://pubmed.ncbi.nlm.nih.gov/28711190/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC7584533/figure/Fig3
- https://mural.maynoothuniversity.ie/id/eprint/4092/1/SJ_Demodex_folliculorum.pdf
- https://pmc.ncbi.nlm.nih.gov/articles/PMC10351901
- https://pmc.ncbi.nlm.nih.gov/articles/PMC9017705
- https://www.medicaljournals.se/acta/content/abstract/10.2340/00015555-2528
- https://pubmed.ncbi.nlm.nih.gov/37285925/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC11368203
- https://eyewiki.aao.org/Lotilaner
- https://www.accessdata.fda.gov/drugsatfda_docs/nda/2023/217603Orig1s000MedR.pdf
- https://pubmed.ncbi.nlm.nih.gov/28653460/
- https://pubmed.ncbi.nlm.nih.gov/24595578/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC3860352
- https://classic.clinicaltrials.gov/ct2/show/NCT01647217
- https://pmc.ncbi.nlm.nih.gov/articles/PMC9218549
- https://pubmed.ncbi.nlm.nih.gov/24910252/
- https://link.springer.com/article/10.1186/s13071-020-04159-2
- https://open.lib.umn.edu/animaldermatology/chapter/canine-demodicosis-new
- https://wcvm.usask.ca/learnaboutparasites/parasites/demodex-canis.php
- https://pubmed.ncbi.nlm.nih.gov/22329600
- https://zendy.io/title/10.1111/vde.12806
- https://slu.se/en/faculties/vh/research/forskningsprojekt/hund/hundgenetikgruppen-demodikos
- https://pmc.ncbi.nlm.nih.gov/articles/PMC4983169
- https://pmc.ncbi.nlm.nih.gov/articles/PMC5557203
- https://pmc.ncbi.nlm.nih.gov/articles/PMC7446637
- https://pmc.ncbi.nlm.nih.gov/articles/PMC5868384
- https://classbrowser.nhs.uk/ICD-10-5TH-Edition/vol1/block-b85-b89.htm
- https://www.unboundmedicine.com/icd/view/ICD-10-CM/1432564/all/B88_01___Infestation_by_Demodex_mites
- https://terminologie.nictiz.nl/terminology/snomed/viewConcept/414495006
- https://www.nationalgeographic.com/science/article/you-almost-certainly-have-mites-on-your-face

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 29 |
| Resolved | 29 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 8 |
| Quoted claims found in source | 7 |
| Quoted claims **not** found in source | 1 |
| Quoted claims with nothing to check against | 2 |
| References weighed for topical relevance | 29 |
| On topic | 20 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMC:PMC12316822` *(abstract only)*: "feeding on gland cells"
  - Text part not found as substring: 'feeding on gland cells' (note: only abstract available for PMID:40319165, full text may contain this excerpt)

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1111/bjd.12850`: "to classify human demodicosis into a primary form and a secondary form, which is associated mainly with immunosuppression"
  - Reference resolved but exposes no abstract or full text to search
- `DOI:10.1097/ICU.0000000000000168`: "Demodex folliculorum causes chronic anterior blepharitis whereas Demodex brevis causes posterior blepharitis, meibomian gland dysfunction, recurrent chalazia, and refractory keratoconjunctivitis"
  - Reference resolved but exposes no abstract or full text to search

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
| Terms named correctly | 1 |
| Terms named as a **different** term | 0 |

Every term resolved, and every label the report gave matched.