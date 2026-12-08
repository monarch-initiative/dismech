---
provider: claude_code
model: claude-fable-5-2, claude-haiku-5-5
cached: false
start_time: '2026-12-05T23:55:48.038800'
end_time: '2026-12-06T00:01:48.702195'
duration_seconds: 360.66
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Chronic Recurrent Multifocal Osteomyelitis 3
  mondo_id: MONDO:0958177
  category: Mendelian
  causal_genes: not recorded
  omim_id: OMIM:259680
  synonyms: not recorded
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
  - claude-fable-5-2
  - claude-haiku-5-5
  web_search_requests: 8
  num_turns: 18
  total_cost_usd: 2.0800382149999996
  session_id: 84bedb03-7b78-4611-92a8-3c786dc75930
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 69
  retrieval_calls: 66
  assistant_text_blocks: 2
citation_count: 14
reference_validation:
  total_references: 12
  verified: 12
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 2
  quotes_valid: 1
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMC:PMC7216525
  relevance_assessed: 12
  on_topic: 2
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 4
  verified: 3
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 1
  labels_matching: 0
  labels_variant: 1
  unresolvable_prefixes:
  - MGI
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Chronic Recurrent Multifocal Osteomyelitis 3
- **MONDO ID:** MONDO:0958177 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** OMIM:259680
- **Synonyms:** not recorded
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Chronic Recurrent Multifocal Osteomyelitis 3** covering all of the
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

Still gathering sources: I've confirmed the causal gene is IL1R1 (not FBLIM1) and am now pulling the primary paper's patient, variant and mouse-model details.

# Chronic Recurrent Multifocal Osteomyelitis 3 (CRMO3; MONDO:0958177; OMIM #259680)

**Interpretation and scope.** The causal gene was "not recorded" in the request. The identifiers resolve to ***IL1R1*** (interleukin-1 receptor type 1, 2q11.2-12.1, NCBI Gene 3554), not *FBLIM1*, which is a separate and contested CRMO candidate gene. The whole disease rests on one published patient (Wang et al., Immunity 2023, PMID 37315560).

**Retrieval limits.** The full text of that paper, omim.org, UniProt, MGI, Orphanet, Monarch and the HPO lookup service were all blocked in this session. Each claim below is therefore tagged by evidence level:

- **[Abstract]** — the PubMed abstract of PMID 37315560.
- **[DB]** — MedGen or ClinVar records.
- **[Snippet]** — search-engine summaries of the paper, OMIM or secondary coverage that I could not open and check directly.

Ontology terms are given as labels only, because no ontology IDs could be retrieved; they need mapping before loading. Items I could not source are stated as such rather than filled from memory.

---

## 1. Disease Information

**Overview.** CRMO3 is a monogenic autoinflammatory bone disease caused by a heterozygous de novo gain-of-signalling missense variant in *IL1R1*. MedGen (quoting OMIM) describes it as an "autosomal dominant autoinflammatory bone disease" with early-childhood onset of bone pain and arthritis caused by sterile osteomyelitis. It results from constitutive activation of the IL-1 inflammatory pathway because the receptor loses sensitivity to its antagonist IL1RN [DB: [MedGen 1054073](https://www.ncbi.nlm.nih.gov/medgen/1054073)].

**Identifiers.**

| Resource | Identifier | Source |
|---|---|---|
| MONDO | MONDO:0958177, "chronic recurrent multifocal osteomyelitis 3" | OLS4 search, MedGen |
| OMIM (phenotype) | 259680 | MedGen, ClinVar |
| OMIM (gene) | 147810 (IL1R1); allelic variant 147810.0001 | ClinVar cross-reference |
| MedGen | UID 1054073; Concept ID CN376807 | MedGen |
| NCBI Gene | 3554 (IL1R1) | MedGen |
| Parent concept | MONDO:0009813, chronic recurrent multifocal osteomyelitis (CNO/CRMO) | OLS4 |
| Orphanet, ICD-10/11, MeSH | No CRMO3-specific code retrieved | — |

**Synonyms.**
- CRMO3 [DB].
- "Loss of IL-1R1 Sensitivity to IL-1Ra" (LIRSA), the name proposed by the discovering authors in 2023 [DB: MedGen nomenclature note; Snippet].

**Related entries (do not confuse).**
- CRMO2 (OMIM 612852) is caused by *IL1RN* on 2q14, is autosomal recessive and presents in early infancy [Snippet of OMIM/MedGen text].
- Majeed syndrome (OMIM 605519; MONDO:0012316) is a sibling concept in MedGen.
- *FBLIM1* was reported as a recessive CRMO gene in 2017 ([PMC5354242](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5354242/)), but a 2020 follow-up concluded that *FBLIM1* variants "do not contribute to SAPHO syndrome and chronic recurrent multifocal osteomyelitis in typical patient groups" ([PMC7216525](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7216525/)). It is not the gene for OMIM 259680.

**Data provenance.** Information derives from a single individual patient report plus functional and mouse work, curated into aggregated resources (OMIM, MedGen, ClinVar). No cohort, registry or EHR-scale data exist.

## 2. Etiology

**Causal factor.** A germline de novo missense variant, *IL1R1* p.Lys131Glu, was found in a patient with CRMO: "a de novo missense variant in IL-1R1 (p.Lys131Glu)" [Abstract, PMID 37315560].

**Genetic risk factors.** Only this one variant is known. No susceptibility loci or modifier genes have been reported for CRMO3.

**Environmental risk factors, protective factors, gene–environment interactions.** None reported.

## 3. Phenotypes

Patient-level detail (sex, exact age at onset, sites, laboratory values) was not retrievable. The table reflects only what the retrieved sources support, with n = 1.

| Phenotype | Type | Onset / course | Evidence | Suggested HPO label |
|---|---|---|---|---|
| Sterile (non-bacterial) multifocal osteomyelitis | Clinical sign / imaging | Early childhood; chronic | DB (MedGen/OMIM definition) | Osteomyelitis; Sterile osteomyelitis (verify term) |
| Bone pain | Symptom | Early childhood | DB | Bone pain |
| Arthritis | Clinical sign | Early childhood | DB | Arthritis |
| Systemic hyperinflammation with inflammatory signatures in monocytes and neutrophils | Laboratory / transcriptomic | — | Abstract | Elevated circulating C-reactive protein concentration; Elevated erythrocyte sedimentation rate (candidate terms only; actual values not retrieved) |
| Impaired mobility, restored on treatment | Functional | Reversible | Snippet (patient "able to rope skipping" after 3 months of canakinumab) | Limitation of joint mobility or Gait disturbance (candidate terms) |

- **Frequencies** cannot be estimated from one patient.
- **Quality of life:** no formal measures were found; the secondary report of restored physical activity is the only functional datum.
- **Not established for CRMO3:** skin pustulosis, fever and growth effects. These occur in related IL-1 pathway disorders but could not be confirmed for this patient.

## 4. Genetic/Molecular Information

**Causal gene.** *IL1R1*, 2q11.2-12.1, NCBI Gene 3554, OMIM *147810. The HGNC ID and UniProt accession could not be retrieved.

**Pathogenic variant.**

| Attribute | Value | Source |
|---|---|---|
| HGVS | NM_000877.4(IL1R1):c.391A>G (p.Lys131Glu); alias K131E | ClinVar |
| ClinVar | Variation ID 2574622; VCV002574622.1; RCV004566075; SCV004023250 | ClinVar |
| Classification | Pathogenic, last evaluated 2023-08-02; review status "no assertion criteria provided"; single submitter | ClinVar |
| Position | GRCh38 chr2:102165209; GRCh37 chr2:102781669 | ClinVar |
| Other IDs | ClinGen allele CA347928834; OMIM 147810.0001; UniProt variant VAR_088970 (page not opened) | ClinVar; Snippet |
| Type | Missense, in the second extracellular immunoglobulin-like domain | ClinVar; Snippet of OMIM |
| Origin | Germline, de novo | Abstract |
| Zygosity | Heterozygous is implied by autosomal dominant inheritance; not directly confirmed | DB |
| Population frequency | Not retrieved (gnomAD not queried) | — |
| Functional class | Gain of signalling through selective loss of antagonist binding; not a classic constitutively active receptor | Abstract |

**Other ClinVar records.** The remaining pathogenic records that include *IL1R1* are large 2q copy-number gains or losses spanning many genes, with no link to CRMO3 [DB].

**Modifier genes, epigenetics, chromosomal abnormalities.** None reported.

## 5. Environmental Information

No environmental, lifestyle or infectious contributors are reported. The osteomyelitis is sterile by definition [DB].

## 6. Mechanism / Pathophysiology

**Causal chain.**

1. A de novo germline *IL1R1* c.391A>G (p.Lys131Glu) variant replaces a positively charged lysine in the receptor's extracellular ligand-binding region with glutamate [Abstract; ClinVar]. This leads to step 2.
2. The mutant receptor loses binding of the antagonist ligand: the variant "disrupted the binding of the antagonist ligand, IL-1Ra, but not IL-1α or IL-1β" [Abstract]. Reported dissociation constants for IL-1Ra are 3.690 × 10⁻¹¹ M (wild type) versus 1.415 × 10⁻⁹ M (K131E), about 40-fold weaker [Snippet of the paper]. This results in step 3.
3. IL-1α and IL-1β still engage the receptor while endogenous IL-1Ra can no longer compete, producing unopposed IL-1 signalling [Abstract]. The downstream pathway is NF-κB (listed as an author keyword; signalling readouts not retrieved). This leads to step 4.
4. Innate immune cells become hyperinflammatory: patient PBMCs showed strong inflammatory signatures, mainly in monocytes and neutrophils [Abstract]. This leads to two branches.
   - **Branch 4a (bone).** IL-1 drives pathological osteoclastogenesis. This is demonstrated in mice: bone-marrow-derived macrophages from homozygous knock-in mice were more prone to osteoclastogenesis, and mouse IL-1Ra blocked IL-1β-driven osteoclastogenesis only in wild-type cells [Abstract; Snippet]. It is inferred, not shown, that the same process causes the patient's sterile osteolytic bone lesions and bone pain.
   - **Branch 4b (joint/systemic).** Hyperinflammation leads to arthritis. Knock-in mice showed "greater susceptibility to collagen antibody-induced arthritis" [Abstract]; the link to the patient's arthritis is inferred from that.
5. **Therapeutic consequence.** Because the receptor does not bind IL-1Ra, recombinant IL-1Ra (anakinra) is predicted to be ineffective, whereas neutralising the ligand works. The patient reportedly responded quickly to canakinumab (anti-IL-1β) [Snippet].

**Upstream versus downstream.** The receptor–antagonist binding defect is the upstream lesion. NF-κB activation, myeloid inflammatory transcription and osteoclast differentiation are downstream.

**Contrast with DIRA/CRMO2.** In *IL1RN* deficiency the antagonist is absent; in CRMO3 the antagonist is present but the receptor cannot respond to it.

**Molecular profiling.** Single-cell transcriptomics of patient PBMCs localised the inflammatory signature to monocytes and neutrophils [Abstract]. Specific genes and pathways were not retrievable. No proteomic, metabolomic, lipidomic, epigenetic or CRISPR-screen data were found.

**Suggested ontology labels (IDs to be mapped).**
- GO biological process: interleukin-1-mediated signaling pathway; positive regulation of canonical NF-κB signal transduction; osteoclast differentiation; inflammatory response.
- GO molecular function: interleukin-1 receptor activity.
- CL: monocyte; neutrophil; osteoclast; macrophage.

## 7. Anatomical Structures Affected

- **Organ level:** skeletal system (bone) and joints are primary [DB]. Specific sites, lateralisation and any secondary organ involvement were not retrievable.
- **Tissue and cell level:** bone tissue and synovial joints; circulating monocytes and neutrophils; osteoclast lineage (mouse) [Abstract].
- **Subcellular level:** plasma membrane, receptor extracellular domain (GO cellular component label: plasma membrane; external side of plasma membrane).
- **Suggested UBERON labels:** bone element; skeletal joint; bone marrow.

## 8. Temporal Development

- **Onset:** early childhood [DB].
- **Course:** chronic autoinflammatory disease by definition; the precise pattern (relapsing versus persistent) was not retrievable.
- **Remission:** treatment-induced improvement under IL-1β blockade within about 3 months [Snippet]. Spontaneous remission is not documented.
- **Critical periods:** none defined.

## 9. Inheritance and Population

- **Inheritance:** autosomal dominant, arising de novo [DB; Abstract].
- **Prevalence and incidence:** not estimable; one reported patient worldwide in the retrieved literature. No further *IL1R1* osteomyelitis cases were found in PubMed searches up to 2026.
- **Penetrance, expressivity, anticipation, mosaicism, founder effects, consanguinity, carrier frequency, sex ratio:** no data. Carrier frequency is not applicable to a dominant de novo disorder.
- **Geography:** the report comes from Zhejiang University, China; the patient's ethnicity was not confirmed.
- **Context from sporadic CNO/CRMO (not CRMO3-specific):** reported incidence ranges from under 1 per 100,000 children per year (0.4 in Germany, 1 in Australia) to rates approaching bacterial osteomyelitis ([PMC9195463](https://pmc.ncbi.nlm.nih.gov/articles/PMC9195463); [Eur J Pediatr 2024](https://link.springer.com/article/10.1007/s00431-024-05823-w)) [Snippet].

## 10. Diagnostics

- **Genetic testing:** sequencing of *IL1R1* by exome, genome or an autoinflammatory panel that includes the gene. Trio analysis is the logical route to a de novo variant, but the method used in the index case was not confirmed. Chromosomal microarray, karyotype, FISH, mitochondrial and repeat-expansion testing are not relevant.
- **Imaging, laboratory, biopsy:** no CRMO3-specific data were retrievable. For CNO/CRMO generally:
  - It is a diagnosis of exclusion with no validated criteria or biomarkers (PMID 33870159; PMID 42155695).
  - Whole-body MRI is the recommended skeletal imaging where available (PMID 42155695; PMID 39604722).
- **Differential diagnosis:**
  - Sporadic CNO/CRMO (MONDO:0009813).
  - DIRA/CRMO2 (*IL1RN*, recessive, infantile onset).
  - Majeed syndrome (CRMO with congenital dyserythropoietic anaemia and inflammatory dermatosis, per the MONDO definition).
  - Bacterial osteomyelitis and malignancy, as standard exclusions under the CNO guidelines.
- **Distinguishing clue:** IL-1-driven sterile osteomyelitis that fails to respond to anakinra but responds to IL-1β neutralisation. This is mechanistically predicted and supported by snippet-level evidence only.
- **Screening:** none established. Cascade testing of parents confirms de novo status.

## 11. Outcome/Prognosis

- No survival, mortality or long-term data exist.
- The single patient improved markedly on canakinumab [Snippet].
- For CNO generally, prognosis is good with adequate treatment, though vertebral compression fractures can occur (PMID 33870159). This is not CRMO3-specific.
- Prognostic factors and biomarkers: none defined.

## 12. Treatment

| Treatment | Rationale / evidence | Level | Suggested NCIT label |
|---|---|---|---|
| Canakinumab (anti-IL-1β monoclonal antibody) | Patient "responded quickly with ameliorated inflammation"; restored activity by about 3 months | Snippet, n = 1 | Canakinumab |
| Anakinra (recombinant IL-1Ra) | Predicted and reported resistance, since the mutant receptor does not bind IL-1Ra | Snippet; mechanism from Abstract | Anakinra |
| Rilonacept (IL-1 trap) | Would neutralise IL-1α/β; no patient data. It also traps IL-1Ra, which is the design problem the authors set out to fix | Abstract (inference) | Rilonacept |
| "Rilabnacept" (engineered K131E-containing IL-1 trap) | Preclinical; "traps IL-1β and IL-1α, but not IL-1Ra" | Abstract; drug name from Snippet and author keyword | No NCIT term expected |

- **Standard CNO therapy (not CRMO3-specific):** first-line NSAIDs and short-term corticosteroids; second-line conventional or biologic DMARDs and bisphosphonates; with vertebral involvement, rapid bisphosphonates and/or TNF inhibitors (GKJR consensus, PMID 42155695). No medication is licensed for CNO (PMID 33870159).
- **Response of the CRMO3 patient to conventional agents:** not retrievable.
- **Gene, cell and RNA therapy; clinical trials; pharmacogenomics:** none found. The genotype itself is the personalised-medicine marker: block the ligand rather than supply the antagonist.

## 13. Prevention

- No primary prevention exists for a de novo variant.
- Genetic counselling: recurrence risk for parents is low but not zero (germline mosaicism cannot be excluded); an affected individual has a 50% transmission risk under dominant inheritance. This is standard reasoning, not a CRMO3-specific source.
- Tertiary prevention is by early IL-1β-directed therapy to limit bone damage; this is inferred.
- Immunisation, population screening and public-health measures are not applicable.

## 14. Other Species / Natural Disease

- No naturally occurring *IL1R1*-associated osteomyelitis in animals was retrieved; OMIA was not searched.
- The disease is not infectious or zoonotic.
- The mechanism is conserved in mouse: the homologous residue is Arg134, and the equivalent substitution reproduces hyperinflammation [Abstract; Snippet].

## 15. Model Organisms

- **Knock-in mouse.** Allele *Il1r1*<sup>em1Qizh</sup> (MGI:7519061), p.R134E, the equivalent of human p.K131E [Snippet of the MGI record; page not opened].
  - Phenotype: "similar hyperinflammation and greater susceptibility to collagen antibody-induced arthritis, accompanied with pathological osteoclastogenesis" [Abstract].
  - Homozygous bone-marrow-derived macrophages show enhanced osteoclastogenesis that is resistant to IL-1Ra [Snippet].
- **Recapitulation and limits.** The model reproduces the inflammatory and osteoclast phenotypes. Whether mice develop spontaneous multifocal sterile osteomyelitis, and what heterozygotes show, could not be confirmed.
- **In vitro.** Receptor–ligand binding assays and cell-based signalling assays with the K131E receptor [Abstract; Snippet]; cell lines not retrieved.
- **Related models.** *Pstpip2*-deficient mice are an established autoinflammatory osteomyelitis model (PMID 40503910, title-level only). This is not a CRMO3 model.
- **Resource:** MGI.

---

## Key evidence items

| Claim | Quote | Source |
|---|---|---|
| Causal variant | "a de novo missense variant in IL-1R1 (p.Lys131Glu)" | PMID 37315560 |
| Mechanism | "disrupted the binding of the antagonist ligand, IL-1Ra, but not IL-1α or IL-1β" | PMID 37315560 |
| Mouse model | "Mice with a homologous mutation exhibited similar hyperinflammation" | PMID 37315560 |
| Therapeutic design | "traps IL-1β and IL-1α, but not IL-1Ra" | PMID 37315560 |
| Disease definition | "autosomal dominant autoinflammatory bone disease" | MedGen 1054073 (from OMIM 259680) |

## Gaps to close before curation

- Patient demographics, lesion sites, laboratory values, imaging and prior-treatment history: these need the full text and supplement of PMID 37315560.
- OMIM clinical synopsis for 259680.
- gnomAD frequency of c.391A>G.
- HGNC and UniProt IDs for *IL1R1*.
- All HPO, GO, CL, UBERON and NCIT identifiers.
- MGI phenotype annotations for MGI:7519061.

## Sources

- Wang Y, et al. Identification of an IL-1 receptor mutation driving autoinflammation directs IL-1-targeted drug design. Immunity 2023;56(7):1485-1501.e7. PMID 37315560. doi:10.1016/j.immuni.2023.05.014. [PubMed](https://www.pubmed.gov/37315560/) · [Cell Press](https://www.cell.com/immunity/fulltext/S1074-7613(23)00231-5)
- Garlanda C, Supino D. Genetics of autoinflammation instructs selective IL-1 targeting. Immunity 2023;56(7):1429-1431. PMID 37437532.
- [MedGen 1054073, CRMO3](https://www.ncbi.nlm.nih.gov/medgen/1054073)
- ClinVar VCV002574622.1 (Variation ID 2574622), retrieved via NCBI E-utilities.
- [OMIM *147810, IL1R1](https://www.ncbi.nlm.nih.gov/omim/147810) (search-snippet level only)
- [MGI:7519061, Il1r1em1Qizh](https://www.informatics.jax.org/allele/MGI:7519061) (snippet level)
- [UniProt variant VAR_088970](https://web.expasy.org/variant_pages/VAR_088970.html) (snippet level)
- [ZJU Newsroom coverage, 2023](https://www.zju.edu.cn/english/_t874/2023/1004/c19573a2808816/page.htm) and [Chinese Society for Immunology summary](https://www.csi.org.cn/en/article/502) (snippet level)
- Schnabel A, et al. GKJR consensus recommendations on CNO/CRMO. Autoimmun Rev 2026;25(7):104075. PMID 42155695.
- Triaille C, et al. Update on the diagnosis and treatment of CNO in children. Eur J Pediatr 2024;184(1):48. PMID 39604722. [Springer](https://link.springer.com/article/10.1007/s00431-024-05823-w)
- Zhao DY, et al. CNO and CRMO. J Transl Autoimmun 2021;4:100095. PMID 33870159. [PMC8040271](https://pmc.ncbi.nlm.nih.gov/articles/PMC8040271)
- Belgian CNO cohort: [PMC9195463](https://pmc.ncbi.nlm.nih.gov/articles/PMC9195463)
- FBLIM1 in CRMO: [PMC5354242](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5354242/) and [PMC7216525](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7216525/)
- [Nature Reviews Rheumatology 2023 year-in-review mentioning LIRSA](https://www.nature.com/articles/s41584-023-01063-8.pdf) (snippet level)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 12 |
| Resolved | 12 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 2 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 12 |
| On topic | 2 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMC:PMC7216525` *(abstract only)*: "do not contribute to SAPHO syndrome and chronic recurrent multifocal osteomyelitis in typical patient groups"
  - closest text in source: "BACKGROUND: Syndrome of synovitis acne pustulosis hyperostosis osteitis (SAPHO) and chronic recurrent multifocal osteomyelitis (CRMO) present two diseases of a dermatologic and rheumatologic spectrum that are variable in manifestation und therapeutic response"

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 4 |
| Resolved | 3 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `MONDO:0009813` (2 mentions) - the report calls it "Sporadic CNO/CRMO"; MONDO calls it **chronic recurrent multifocal osteomyelitis**, and lists "CNO/CRMO" among its other names

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `MGI`.

3 of 4 terms resolved to a current term; the rest could not be looked up either way.