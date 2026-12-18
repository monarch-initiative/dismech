---
provider: openrouter
model: moonshotai/kimi-k3.1-pro
cached: false
start_time: '2026-12-15T20:09:58.670466'
end_time: '2026-12-15T20:14:13.932688'
duration_seconds: 255.26
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Dicarboxylic Aminoaciduria
  mondo_id: MONDO:0009110
  category: Mendelian
  causal_genes: SLC1A1
  omim_id: OMIM:222730
  synonyms: glutamate-aspartate transport defect
provider_config:
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    blocked_domains: []
provider_job_id: gen-1797383399-JnBR1zJjywTGrM62OFn5
run_metadata:
  web_search: true
  upstream_provider: Morph
  usage:
    prompt_tokens: 9850
    completion_tokens: 26652
    total_tokens: 36502
    cost: 0.311879756
    is_byok: false
    prompt_tokens_details:
      cached_tokens: 0
      cache_write_tokens: 0
      audio_tokens: 0
      video_tokens: 0
    cost_details:
      upstream_inference_cost: 0.304879756
      upstream_inference_prompt_cost: 0.0162919
      upstream_inference_completions_cost: 0.288587856
    completion_tokens_details:
      reasoning_tokens: 17676
      image_tokens: 0
      audio_tokens: 0
citation_count: 5
reference_validation:
  total_references: 4
  verified: 4
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 4
  on_topic: 1
  validator_version: 0.8.0
term_validation:
  total_terms: 7
  verified: 5
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 5
  labels_matching: 4
  labels_variant: 1
  not_configured: 2
  not_configured_terms:
  - HSA:6505
  - ORPHA:2195
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Dicarboxylic Aminoaciduria
- **MONDO ID:** MONDO:0009110 (if available)
- **Causal gene(s):** SLC1A1
- **OMIM:** OMIM:222730
- **Synonyms:** glutamate-aspartate transport defect
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Dicarboxylic Aminoaciduria** covering all of the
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

# Dicarboxylic Aminoaciduria: Disease Characteristics Research Report

**Dicarboxylic aminoaciduria (DCBXA; MONDO:0009110 (dicarboxylic aminoaciduria); OMIM #222730) is caused by biallelic loss-of-function variants in _SLC1A1_**, the gene encoding the high-affinity glutamate/aspartate transporter EAAT3, also called EAAC1 in rodents. The defining abnormality is failure of renal glutamate and aspartate reabsorption, producing marked urinary excretion of these anionic amino acids. The strongest human evidence comes from two pedigrees containing three affected individuals, together with segregation, renal-localization, and cellular functional studies; evidence for kidney stones, intellectual impairment, and obsessive-compulsive disorder (OCD) is much more limited. [ncbi.nlm.nih.gov](https://ncbi.nlm.nih.gov/pmc/articles/PMC3007158/) [omim.org](https://omim.org/entry/222730)

**Evidence limitations.** The retrieved literature contained no large 2023–2024 clinical cohort, natural-history study, therapeutic trial, or outcomes study. Most knowledge therefore remains based on the 2011 molecular study, older case reports, database summaries, and engineered mouse models. Clinical associations should not be interpreted as established, uniformly penetrant features.

*Ontology identifiers are included below only where they were present in the retrieved records. Unverified HGNC, GO, CL, UBERON, CHEBI, NCIT, and NCBITaxon numeric identifiers have deliberately not been guessed.*

---

## 1. Disease Information

### Overview

DCBXA is an autosomal-recessive inborn error of **amino-acid transport**, not a primary disorder of glutamate or aspartate synthesis. Loss of renal _SLC1A1_/EAAT3 function leads to incomplete reabsorption of glutamate and aspartate from glomerular filtrate and hence their selective accumulation in urine. Other urinary amino acids can remain normal. [ncbi.nlm.nih.gov](https://ncbi.nlm.nih.gov/pmc/articles/PMC3007158/) [mdpi.com](https://www.mdpi.com/1422-0067/21/1/119)

The urinary abnormality is striking, but the clinical phenotype is inconsistent. Some patients were ascertained through screening, whereas others came to attention because of kidney stones or were reported historically with neurodevelopmental abnormalities. GARD summarizes the evidence succinctly: **“Symptoms have varied greatly among the few reported cases.”** [rarediseases.info.nih.gov](https://rarediseases.info.nih.gov/diseases/1855/dicarboxylic-aminoaciduria)

### Key identifiers

| Identifier system | Identifier |
|---|---|
| Disease name | Dicarboxylic aminoaciduria |
| MONDO | MONDO:0009110 (dicarboxylic aminoaciduria) |
| OMIM phenotype | **#222730** |
| Causal gene | **_SLC1A1_**, OMIM **\*133550** |
| Gene location | **9p24.2** |
| NCBI Gene/KEGG gene cross-reference | **6505 / HSA:6505** |
| Orphanet | **ORPHA:2195** |
| ICD-11 | **5C60.Y** |
| MeSH | **C536171** |
| SNOMED CT | **716747007** |
| KEGG disease | **H00911** |
| GARD | Disease **1855** |
| ICD-10 | No disease-specific ICD-10 code was verified in the retrieved sources |

Sources: [omim.org](https://omim.org/entry/222730), [kegg.jp](https://www.kegg.jp/entry/H00911), and [rarediseases.info.nih.gov](https://rarediseases.info.nih.gov/diseases/1855/dicarboxylic-aminoaciduria).

### Synonyms and alternative names

- Dicarboxylic aminoaciduria
- Dicarboxylicaminoaciduria
- Dicarboxylic aminoaciduria syndrome
- DCBXA
- DA
- Glutamate-aspartate transport defect
- Glutamate aspartate transport defect

### Evidence provenance

The information is predominantly:

1. **Individual-patient and pedigree evidence:** historical case reports and the two molecularly characterized pedigrees reported by Bailey et al.
2. **Experimental evidence:** heterologous transport assays and surface-expression studies in a canine kidney cell line.
3. **Model-organism evidence:** _Slc1a1_/EAAC1-deficient mice.
4. **Aggregated disease-level resources:** OMIM, GARD, Orphanet cross-references, KEGG, and reviews.

It is **not derived from a large EHR cohort, disease registry, or population-based outcomes dataset**.

---

## 2. Etiology

### Primary causal factor

The established cause is **biallelic germline loss of _SLC1A1_ function**. In the molecular study:

- Two affected brothers were homozygous for the missense variant **p.Arg445Trp (R445W)**.
- An affected child in a second pedigree was homozygous for the in-frame deletion **p.Ile395del (I395del)**.
- Unaffected parents or other family members were heterozygous, consistent with autosomal-recessive inheritance.
- Both variants segregated with the urinary phenotype and had severe functional effects in experimental assays. [ncbi.nlm.nih.gov](https://ncbi.nlm.nih.gov/pmc/articles/PMC3007158/)

### Risk factors

| Risk factor | Assessment |
|---|---|
| Biallelic pathogenic _SLC1A1_ variants | Established necessary disease mechanism in the reported molecular cases |
| Family history of DCBXA | Important because siblings of an affected patient may be at risk |
| Two heterozygous carrier parents | Established reproductive risk configuration |
| Consanguinity | Would generally increase the probability of a rare autosomal-recessive disorder, but no specific consanguineous DCBXA pedigree was documented in the retrieved evidence |
| Age or sex | No established effect on whether the biochemical disorder occurs |
| Environmental toxins, occupation, diet, smoking, alcohol, infection | No evidence that these cause DCBXA |
| Common _SLC1A1_ polymorphisms associated with OCD | These are separate susceptibility observations and should **not** be annotated as established DCBXA-causing variants |

Hydration, diet, and other conventional kidney-stone modifiers could theoretically influence stone expression, but **no gene–environment interaction has been demonstrated in DCBXA**.

### Protective factors

No protective allele, modifier gene, diet, lifestyle measure, exposure, or environmental intervention has been shown to prevent the renal transport defect or modify its clinical expression. Heterozygous carrier status was compatible with being unaffected in the reported pedigrees, but this is not a “protective variant” finding.

---

## 3. Phenotypes

### Phenotype table

| Phenotype | Type and evidence | Onset, severity, progression, and frequency | Quality-of-life implications | Ontology annotation |
|---|---|---|---|---|
| **Excess urinary glutamate and aspartate** | Core laboratory abnormality; demonstrated in affected homozygotes | Congenital transport defect; neonatal biochemical detection was documented in one child. Usually described as an isolated, marked aminoaciduria. Longitudinal stability is plausible but not well quantified. Present in all gene-confirmed cases because it defines the diagnosis. | No direct quality-of-life effect has been measured | `HP:0032401 (Aspartic aciduria)` is supported by OMIM. A verified HPO identifier for glutamic aciduria was not present in the retrieved records. |
| **Kidney stones** | Clinical manifestation in the two affected brothers in pedigree 1 | Both reportedly developed stones at approximately **age 20 years**. The proband was diagnosed with DCBXA at age 44 and his brother at age 40. Frequency in the wider disease population is unknown; two familial cases cannot establish penetrance. | Stone-related pain, procedures, or recurrence could affect functioning, but no DCBXA-specific quality-of-life data exist | `HP:0000787 (Nephrolithiasis)` |
| **Impaired intellectual development** | Reported in historical clinical cases; not established as a consistent feature of molecularly confirmed _SLC1A1_ deficiency | The 2011 paper noted that, among four previously examined independent cases, two reported an association with intellectual impairment. Severity and course were heterogeneous or insufficiently described. | Potentially substantial when present, but not quantified in DCBXA | No verified identifier supplied here |
| **Obsessive-compulsive disorder/behavior** | Behavioral association in one 44-year-old male proband | Described as lifelong; the patient declined formal psychological assessment. A single observation does not establish causality or disease frequency. | Could be clinically important in that individual, but no standardized assessment was reported | `HP:0000722 (Obsessive-compulsive behavior)` |
| **Hyperprolinemia and hypoglycemia** | Laboratory abnormalities reported in one historical child with impaired intellectual development | Isolated historical findings; not reproduced as a consistent biochemical signature in the molecular pedigrees | Unknown | No verified identifiers supplied |
| **Minimal or unrecognized clinical disease** | Supported indirectly by screening-based and delayed adult ascertainment | A French Canadian girl was identified through newborn screening and had the diagnosis confirmed at age 4. The OMIM summary does not provide enough information to label her permanently asymptomatic. Adult diagnosis in the brothers also shows that clinical onset and diagnostic age must be distinguished. | Potentially little impact when only the biochemical abnormality is present, but this has not been formally studied | Not applicable |

### Quantitative biochemical findings

In pedigree 1, urinary amino-acid analysis showed:

- **Proband:** glutamate **1,377 μmol/mmol creatinine** and aspartate **46 μmol/mmol creatinine**.
- **Affected brother:** glutamate **1,052 μmol/mmol creatinine** and aspartate **51 μmol/mmol creatinine**.
- Other urinary amino acids were reported as normal in the proband. [omim.org](https://omim.org/entry/222730)

These values illustrate the characteristic pattern—especially marked glutamate excretion with a smaller absolute increase in aspartate—but they are **not validated diagnostic thresholds**.

### Overall phenotype interpretation

- **Established:** selective dicarboxylic aminoaciduria.
- **Recognized but inconsistently observed:** nephrolithiasis.
- **Possible associations requiring confirmation:** intellectual impairment and OCD.
- **Not established:** a uniform malformation syndrome, progressive kidney failure, recurrent metabolic decompensation, or progressive human neurodegeneration.
- No EQ-5D, SF-36, PROMIS, or disease-specific quality-of-life studies were identified.

---

## 4. Genetic and Molecular Information

### Causal gene and protein

**_SLC1A1_**, at **9p24.2**, encodes solute carrier family 1 member 1, also called:

- Excitatory amino-acid transporter 3 (**EAAT3**)
- Excitatory amino-acid carrier 1 (**EAAC1**, particularly in rodent literature)

It is a high-affinity, sodium-dependent transporter of glutamate and aspartate and can also transport cysteine. In kidney it participates in apical epithelial reabsorption; in brain it is neuronal and contributes to glutamate handling and cysteine availability. The gene is NCBI Gene **6505**. A numeric HGNC identifier was not independently verified in the retrieved material. [ncbi.nlm.nih.gov](https://ncbi.nlm.nih.gov/pmc/articles/PMC3007158/) [kegg.jp](https://www.kegg.jp/entry/H00911)

### Disease-causing variants reported in the landmark study

| Variant | Zygosity and pedigree | Variant class | Functional consequence | Population/classification evidence |
|---|---|---|---|---|
| **c.1333C>T; p.Arg445Trp (R445W)**, exon 12 | Homozygous in two affected brothers; unaffected relatives were heterozygous | Missense | Markedly impaired transporter function; experimental work demonstrated impaired glutamate/cysteine transport and near-absent surface expression | Described as novel and absent from the ethnically matched controls examined at publication. Current ClinVar classification, review status, rs identifier, and gnomAD frequency were not verified. |
| **c.1184_1186delTCA**, also written c.1184–1186delTCA; **p.Ile395del (I395del)**, exon 10 | Homozygous in the affected child; both parents heterozygous | Three-base-pair **in-frame deletion**, not a frameshift | Loss of a conserved isoleucine; severe impairment/abrogation of transport and markedly reduced surface expression | Also novel and absent from studied controls at publication. Current database classification and population frequency were not verified. |

The original abstract states:

> “These mutations of conserved residues impeded or abrogated glutamate and cysteine transport by SLC1A1 and led to near-absent surface expression in a canine kidney cell line.”

And concludes:

> “These findings provide evidence that SLC1A1 is the major renal transporter of glutamate and aspartate in humans…”  
> —Bailey et al., PMID **21123947**. [ncbi.nlm.nih.gov](https://ncbi.nlm.nih.gov/pmc/articles/PMC3007158/)

The original evidence combines **segregation, evolutionary conservation, absence from studied controls, functional transport assays, and compatible renal expression**. Nevertheless, a current ACMG/AMP classification should be taken from an up-to-date clinical variant database rather than inferred solely from this report.

### Additional genetic characteristics

- **Origin:** germline; no somatic DCBXA mechanism is known.
- **Functional class:** loss of function, with impaired transport and defective cell-surface expression.
- **Mechanism of surface-expression loss:** consistent with abnormal protein processing or trafficking, but specific misfolding or endoplasmic-reticulum retention was not established by the quoted evidence.
- **Modifier genes:** none established.
- **Epigenetic causes:** no disease-associated methylation, histone, or chromatin mechanism has been reported.
- **Chromosomal abnormalities:** no aneuploidy, translocation, inversion, or recurrent copy-number mechanism is established.
- **Genetic anticipation:** not reported and not mechanistically expected from the known variants.
- **Somatic cancer relevance:** not applicable to the Mendelian disease mechanism.

---

## 5. Environmental Information

No environmental, occupational, lifestyle, dietary, toxic, radiation, or infectious exposure has been shown to cause or trigger the inherited transport defect.

- **Infectious agents:** none implicated.
- **Toxins/pollutants:** none implicated.
- **Smoking, alcohol, exercise, or diet:** no established effect on the underlying aminoaciduria.
- **Kidney-stone expression:** conventional stone risk factors remain clinically relevant when stones occur, but their interaction with _SLC1A1_ deficiency has not been studied.
- **Environmental protective factors:** none established.

Secondary aminoaciduria from generalized renal tubular injury is a diagnostic alternative, not evidence that environmental injury causes inherited DCBXA.

---

## 6. Mechanism and Pathophysiology

### Ordered causal chain

1. **Biallelic germline loss-of-function variants in _SLC1A1_ lead to production of dysfunctional EAAT3 transporter protein.**  
   *Evidence: human pedigree segregation; demonstrated for R445W and I395del.*

2. **The variant proteins lead to markedly reduced functional transporter activity and near-absent cell-surface expression in experimental kidney cells.**  
   *Evidence: in vitro functional and expression studies. The experiments support a combined trafficking/surface-expression and transport defect, but do not by themselves prove the precise folding intermediate.*

3. **Loss of functional apical EAAT3 in renal proximal-tubule epithelium leads to failure of normal high-affinity, sodium-dependent glutamate and aspartate reabsorption.**  
   *Evidence: human renal localization, patient urinary phenotype, and experimental transport loss. This is strongly supported rather than merely speculative.*

4. **Reduced tubular reabsorption results in glutamate and aspartate remaining in tubular fluid and being excreted in urine, producing isolated dicarboxylic aminoaciduria.**  
   *Evidence: direct human biochemical observation. Bailey et al. concluded that_ SLC1A1 _is responsible for “the majority, if not all, of renal glutamate and aspartate reabsorption.”* [ncbi.nlm.nih.gov](https://ncbi.nlm.nih.gov/pmc/articles/PMC3007158/)

5. **The biochemical transport defect does not inevitably result in a recognizable symptomatic illness.**  
   Clinical expression ranges from screening/diagnostic ascertainment without a defined symptom complex to patients with additional findings.

### Branch A: kidney stones

6A. **The renal transport disorder co-occurred with nephrolithiasis in two affected brothers.**  
However, it has **not been demonstrated that urinary glutamate/aspartate excess itself leads to stone nucleation, crystal growth, or a particular stone composition**. The intermediate stone-forming mechanism, if any, remains unresolved. Nephrolithiasis should therefore be annotated as an associated clinical feature, not an obligatory downstream consequence.

### Branch B: possible neurobehavioral manifestations

6B. **It is biologically plausible, but unproven in patients, that neuronal _SLC1A1_ dysfunction leads to altered glutamate buffering and/or reduced neuronal cysteine uptake, which could contribute to behavioral or neurodevelopmental manifestations.**

- Human genetic association studies have separately implicated _SLC1A1_ variation in OCD susceptibility.
- The DCBXA proband had lifelong OCD, and historical cases included intellectual impairment.
- These observations **do not establish that R445W or I395del causes OCD or intellectual disability**, and no human imaging, electrophysiological, neuropathological, or biomarker chain has been demonstrated.

### Branch C: mouse-only neuronal oxidative-stress mechanism

6C. **In engineered EAAC1-deficient mice, loss of neuronal cysteine transport leads to reduced neuronal glutathione and oxidative stress, with age-dependent neurodegeneration reported in a later study.**  
This is a model-organism mechanism and **must not be represented as established human DCBXA pathophysiology**. No corresponding progressive human neurodegenerative phenotype has been documented. [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/16311588/)

### Mechanistic checklist

- **Molecular pathway:** renal anionic amino-acid transport; no Wnt, MAPK, mTOR, PI3K–AKT, or other signaling cascade is implicated as the primary defect.
- **Cellular process:** transporter delivery to, and function at, the plasma membrane; epithelial reabsorption.
- **Protein dysfunction:** loss of transport and near-absent surface expression.
- **Metabolic change:** selective renal loss of glutamate and aspartate. A consistent systemic energy-metabolism disorder has not been demonstrated.
- **Immune involvement:** none established; no autoimmune, inflammatory, or immunodeficiency mechanism.
- **Tissue injury:** no established human fibrosis, necrosis, ischemia, or inflammatory tubular injury. Stone-related tissue effects, if they occur, are secondary and nonspecific.
- **Biochemical defect:** transporter deficiency rather than an enzyme, receptor, or ion-channel deficiency.
- **Epigenetic mechanism:** none reported.
- **Transcriptomics, proteomics, metabolomics, lipidomics:** no disease-specific omics signature was identified beyond conventional urinary amino-acid measurements.
- **Single-cell, spatial transcriptomics, multi-omics, CRISPR/RNAi screens:** no disease-defining studies identified.
- **Upstream versus downstream:** genotype and transporter dysfunction are upstream; failed renal reabsorption and aminoaciduria are downstream; stones and neuropsychiatric findings remain incompletely resolved clinical branches.

Relevant concepts for later ontology curation include **glutamate transport, aspartate transport, renal amino-acid reabsorption, apical plasma membrane, renal proximal-tubule epithelial cell, and neuron**; numeric GO/CL identifiers were not verified in the retrieved records.

---

## 7. Anatomical Structures Affected

| Level | Structure and involvement |
|---|---|
| **Primary organ** | **Kidney**, specifically the proximal tubular reabsorptive apparatus |
| **Primary cell population** | Renal proximal-tubule epithelial cells expressing apical EAAT3 |
| **Subcellular site** | Cell-surface/apical plasma membrane; defective surface expression is central to the experimental phenotype |
| **Secondary urinary structures** | Urinary tract may be affected clinically if nephrolithiasis occurs; stone location and laterality were not specified |
| **Nervous system** | _SLC1A1_ is expressed in neurons and has neuronal transport functions, but no specific human brain region, structural lesion, or lateralized abnormality has been demonstrated in DCBXA |
| **Intestine** | _SLC1A1_ participates in intestinal glutamate/aspartate transport in rodents, but no consistent human intestinal malabsorption phenotype has been established |
| **Other systems** | No consistent cardiovascular, respiratory, endocrine, musculoskeletal, or immune organ involvement |

The renal transport defect is physiologically bilateral. There is no established anatomical asymmetry. Numeric UBERON, CL, and GO Cellular Component identifiers were not available in the retrieved evidence and are therefore not asserted.

---

## 8. Temporal Development

### Onset

- **Molecular onset:** congenital, because the disorder results from biallelic germline variants.
- **Biochemical onset:** presumed present from early life; newborn-screening detection in one patient provides direct support for neonatal detectability.
- **Clinical onset:** variable and not synonymous with diagnostic age.
- **Stone onset:** approximately age 20 in both affected brothers.
- **Diagnostic onset:** ranged from birth to the fifth decade in the molecularly described families.

### Progression and course

- The transport defect is expected to be **chronic and lifelong**, but rigorous longitudinal urinary data are lacking.
- There is no validated early/intermediate/advanced staging system.
- No established relapsing-remitting or episodic metabolic course exists.
- Progressive human neurodegeneration has not been demonstrated.
- Spontaneous remission of the genetic transport defect has not been reported.
- No developmental critical period for treatment has been established.
- Age-dependent neurodegeneration in older knockout mice should not be extrapolated to the human temporal course.

---

## 9. Inheritance and Population

### Inheritance

The disease follows **autosomal-recessive inheritance**, supported by homozygosity in affected individuals and heterozygosity in unaffected relatives: `HP:0000007 (Autosomal recessive inheritance)`. [omim.org](https://omim.org/entry/222730)

For two carrier parents, standard Mendelian recurrence risks for each pregnancy are:

- **25%** affected/biallelic
- **50%** heterozygous carrier
- **25%** inheriting neither familial variant

These are genetic-counseling risks, not empirically measured DCBXA recurrence rates.

### Penetrance and expressivity

- **Biochemical penetrance:** the urinary phenotype segregated with homozygosity in the reported pedigrees, suggesting high penetrance for aminoaciduria when residual transporter function is absent. The sample is far too small for a formal percentage.
- **Clinical penetrance:** unknown; stones and neuropsychiatric findings are not uniformly present.
- **Expressivity:** variable, from screening-based ascertainment to stone disease and, in isolated cases, neurodevelopmental or behavioral findings.
- **Anticipation:** not reported.
- **Germline mosaicism:** not reported.
- **Founder effects:** none established.
- **Consanguinity:** no specific role demonstrated.

### Epidemiology

The 2011 paper cited an **estimated historical frequency of approximately 1 in 36,000**, equivalent to about **2.8 per 100,000**. This should be recorded as a historical frequency estimate, **not** as a validated contemporary global prevalence or annual incidence. [ncbi.nlm.nih.gov](https://ncbi.nlm.nih.gov/pmc/articles/PMC3007158/)

| Epidemiological parameter | Current assessment |
|---|---|
| Contemporary prevalence | Not available |
| Annual incidence | Not available |
| Number of living patients | Not available; clinically reported cases remain very few |
| Carrier frequency | Not available |
| Sex ratio | Not estimable; the molecular report included two affected brothers and one affected girl |
| Age distribution | Biochemical detection from birth; diagnosis also reported in adulthood |
| Geographic distribution | No established endemic region |
| Ancestral enrichment | Not established |
| Reported ancestral backgrounds | Australian patient of Italian ancestry and a French Canadian child; these isolated observations do not demonstrate population enrichment |
| Geographic variant distribution | Not available |

---

## 10. Diagnostics

### Diagnostic synthesis

No formal society-endorsed diagnostic criteria were identified. A practical diagnostic approach, based on the reported evidence rather than a formal guideline, is:

1. **Quantify urinary amino acids**, using an appropriate chromatographic or mass-spectrometric amino-acid method and age-appropriate reference intervals.
2. Identify **marked glutamate and aspartate excretion**, ideally showing that other amino acids are not broadly elevated.
3. Repeat or confirm the pattern when pre-analytical or secondary causes are a concern.
4. Evaluate for generalized proximal tubular dysfunction and other metabolic explanations.
5. Confirm the diagnosis by identifying **biallelic pathogenic or likely pathogenic _SLC1A1_ variants**, with parental testing where possible to establish phase and segregation.
6. Perform symptom-directed renal-stone, developmental, or psychiatric assessment without treating these associated findings as diagnostic requirements.

### Laboratory tests and biomarkers

- **Primary biochemical biomarkers:** urinary glutamate and aspartate, usually normalized to urinary creatinine.
- **Primary molecular biomarker:** biallelic pathogenic _SLC1A1_ genotype.
- **No validated diagnostic concentration cutoff** was identified.
- Plasma amino acids are not established as the principal diagnostic test.
- Transporter-activity and surface-expression assays are research tools, not routine clinical tests.
- No FDA-qualified DCBXA biomarker was identified.

### Genetic testing utility

| Test | Utility in DCBXA |
|---|---|
| **_SLC1A1_ single-gene sequencing** | Most direct confirmatory test when the characteristic selective urinary pattern is present |
| **Gene panel** | An aminoaciduria, renal tubular transport, or broader inherited metabolic panel may be useful when the biochemical phenotype is not sufficiently specific; DCBXA-specific panel performance has not been studied |
| **Exome sequencing** | Reasonable when the phenotype is atypical, single-gene testing is negative, or another disorder is suspected; no DCBXA-specific diagnostic-yield estimate exists |
| **Genome sequencing** | Potentially useful for unresolved cases or noncoding/structural hypotheses, but utility is theoretical rather than established |
| **Deletion/duplication analysis** | May be considered if sequencing finds only one variant or none despite strong suspicion; no recurrent large deletion has been established |
| **Chromosomal microarray** | Not routinely indicated for classic DCBXA |
| **Karyotype/FISH** | Not indicated for the known molecular mechanism |
| **Mitochondrial DNA testing** | Not applicable unless an alternative mitochondrial disorder is suspected |
| **Repeat-expansion testing** | Not applicable |
| **RNA sequencing, epigenomics, proteomics, or broad metabolomics** | No established clinical diagnostic role |
| **Liquid biopsy** | Not applicable |

### Imaging, electrophysiology, and pathology

- **Renal ultrasound or CT:** useful only for evaluating suspected stones or their complications; neither establishes DCBXA.
- **EEG, EMG, ECG, nerve-conduction studies, and functional cardiac/pulmonary tests:** no routine diagnostic role.
- **Kidney biopsy:** not indicated for diagnosis; no characteristic histopathological or immunohistochemical diagnostic pattern has been established.
- **Brain imaging:** no validated DCBXA-specific finding.

### Differential diagnosis

| Alternative | Distinguishing feature |
|---|---|
| **Generalized proximal renal tubular dysfunction/Fanconi syndrome** | Usually generalized aminoaciduria and often additional abnormalities such as glycosuria, phosphaturia, bicarbonate wasting, or other tubular losses, rather than selective glutamate/aspartate excretion |
| **Secondary renal tubular injury** | Clinical exposure or disease context and broader tubular abnormalities |
| **Overflow aminoaciduria** | Driven by increased filtered amino-acid load, often with abnormal plasma amino acids, rather than an isolated renal reabsorption defect |
| **Cystinuria** | Excess urinary cystine and dibasic cationic amino acids; characteristic stone risk, but a different amino-acid pattern |
| **Hartnup-type neutral aminoaciduria** | Predominantly neutral amino acids rather than selective anionic amino acids |
| **Iminoglycinuria** | Proline, hydroxyproline, and glycine pattern |
| **Dicarboxylic aciduria associated with fatty-acid oxidation or other organic-acid disorders** | Organic dicarboxylic acids, not the amino acids glutamate and aspartate; the similar terminology can cause misclassification |
| **Nonspecific or pre-analytical urinary amino-acid variation** | Lack of a reproducible selective pattern and/or failure to confirm biallelic _SLC1A1_ disease variants |

OCD, intellectual disability, or nephrolithiasis alone is not diagnostically suggestive of DCBXA.

### Screening

- One patient was detected by **newborn screening**, demonstrating biochemical detectability, but this does not establish that DCBXA is included in routine contemporary newborn-screening programs.
- **Cascade testing** of siblings and other at-risk relatives is appropriate when familial variants are known.
- Carrier testing and reproductive testing should be guided by family history rather than unsupported population-carrier estimates.

---

## 11. Outcome and Prognosis

### Survival and mortality

No mortality series, survival curve, life-expectancy analysis, or disease-specific mortality rate is available. It is therefore inappropriate to assign a five- or ten-year survival percentage or to assert definitively that life expectancy is normal. No deaths directly attributable to DCBXA were identified in the retrieved case summaries.

### Morbidity and function

- The aminoaciduria itself has no clearly quantified disability burden.
- Kidney stones are a potential source of morbidity, but their recurrence rate and long-term renal consequences in DCBXA are unknown.
- Intellectual impairment and OCD may cause substantial morbidity when present, but their causal relationship and frequency are unresolved.
- Progressive chronic kidney disease, organ failure, and progressive human neurodegeneration are not established outcomes.
- No standardized disability, rehabilitation, or quality-of-life outcomes have been reported.

### Course and prediction

- The genetic and biochemical disorder is expected to persist; spontaneous molecular recovery is not expected.
- Clinical recovery from an individual stone episode is possible with ordinary stone care, but this does not correct the transport defect.
- No validated prognostic factor, biomarker, clinical calculator, or genotype–phenotype algorithm exists.
- Current evidence is insufficient to predict which patients will develop stones or neuropsychiatric findings.

---

## 12. Treatment

### Established treatment

There is **no established disease-specific pharmacotherapy, approved transporter-restoring treatment, or evidence-based treatment algorithm** for DCBXA. No human treatment-response rates or disease-specific adverse-event data are available.

| Clinical situation | Reasonable approach | Evidence status |
|---|---|---|
| Isolated biochemical aminoaciduria without complications | Specialist confirmation and individualized observation; no drug or restricted diet has been proven to correct the transport defect | Expert synthesis, not a tested DCBXA protocol |
| Nephrolithiasis | Standard stone evaluation, stone-composition/metabolic assessment where available, hydration and conventional preventive measures as appropriate, analgesia, and urologic intervention when clinically indicated | General nephrolithiasis care; efficacy specifically in DCBXA is unstudied |
| Intellectual/developmental impairment | Standard developmental assessment and educational/rehabilitative support | Treats the individual manifestation; does not establish a DCBXA-specific mechanism |
| OCD or other psychiatric symptoms | Standard psychiatric and psychological care | No evidence that psychiatric symptoms respond differently in DCBXA |

There is no evidence that dietary glutamate/aspartate restriction, amino-acid supplementation, or cysteine-directed treatment improves human DCBXA. Mouse neuronal glutathione findings should not be used to recommend antioxidant treatment for patients.

### Advanced and experimental therapies

No human DCBXA studies of the following were identified:

- Gene replacement or gene editing
- CRISPR-based therapy
- Cell therapy or stem-cell transplantation
- Antisense oligonucleotides, siRNA, or mRNA therapy
- Targeted small molecules
- Immunotherapy
- Disease-modifying surgery
- Clinical trials with an NCT identifier

Surgery may be required for an ordinary kidney-stone complication but is not treatment of the underlying transporter disorder. No disease-specific pharmacogenomic guidance is available. Numeric NCIT intervention identifiers were not verified and are therefore not assigned.

---

## 13. Prevention

### Primary prevention

The inherited transporter defect cannot presently be prevented by vaccination, diet, lifestyle modification, environmental remediation, or prophylactic medication. Reproductive options for families with known causal variants include:

- Genetic counseling
- Carrier testing of relatives and, where relevant, reproductive partners
- Prenatal diagnostic testing
- Preimplantation genetic testing for a monogenic disorder
- Discussion of other reproductive options according to family preferences

These measures concern reproductive risk and early diagnosis, not treatment of an existing patient.

### Secondary prevention

- **Cascade screening** of at-risk siblings using familial-variant testing and/or urinary amino-acid analysis.
- Biochemical evaluation of a newborn at known familial risk.
- Early assessment of stone symptoms so that complications can be managed promptly.
- Developmental or behavioral assessment only when clinically indicated, not because these features are inevitable.

There is no evidence supporting general population newborn screening or population carrier screening specifically for DCBXA.

### Tertiary prevention

For patients with stones, conventional measures aimed at preventing stone recurrence and complications are reasonable, but their DCBXA-specific effectiveness has not been tested. No prophylactic medication has been shown to prevent the aminoaciduria or its alleged neuropsychiatric associations.

### Public-health measures

No sanitation, vector-control, immunization, infection-control, pollution-control, or occupational-health intervention is applicable to prevention of this inherited disorder.

---

## 14. Other Species and Natural Disease

- Naturally occurring human DCBXA is associated with **_SLC1A1_** deficiency.
- Engineered **_Slc1a1_/EAAC1-deficient mice** develop dicarboxylic aminoaciduria and provide strong comparative support for the renal mechanism.
- No naturally occurring companion-animal, livestock, or wildlife DCBXA condition, affected breed, or veterinary outbreak was identified in the retrieved evidence.
- No breed-specific or veterinary public-health importance has been established.
- Conservation of the affected residues and recapitulation of aminoaciduria in mice support functional conservation of the transporter, but the human neuropsychiatric associations cannot be assumed to generalize across species.
- There is no zoonotic potential, cross-species transmission, or infectious susceptibility component.

Numeric NCBITaxon identifiers and mouse NCBI Gene identifiers were not verified in the retrieved sources and are not guessed here.

---

## 15. Model Organisms and Experimental Systems

| Model | Type | Findings and phenotype recapitulation | Limitations and applications |
|---|---|---|---|
| **EAAC1/_Slc1a1_-deficient mouse**, Peghini et al., 1997 | Germline knockout mammalian model | The paper title reports that EAAC-1-deficient mice **“develop dicarboxylic aminoaciduria and behavioral abnormalities but no neurodegeneration.”** The urinary phenotype strongly recapitulates the human renal defect. PMID **9233792**. [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/9233792/) | Useful for studying renal transport and behavioral consequences. It does not carry the human R445W or I395del alleles, and behavioral abnormalities cannot be equated with human OCD or intellectual disability. |
| **EAAC1-deficient mouse studied for neuronal glutathione**, Aoyama et al., 2006 | Knockout mouse with age-dependent neuronal phenotyping | Reported neuronal glutathione deficiency, oxidative stress, and age-dependent neurodegeneration, supporting a role for EAAC1-mediated cysteine transport in neuronal redox homeostasis. PMID **16311588**. [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/16311588/) | Extends the model beyond renal aminoaciduria but does not establish progressive neurodegeneration in human DCBXA. Differences in age and endpoints help explain why the earlier study reported no neurodegeneration. |
| **Transfected canine kidney cell line**, Bailey et al. | In vitro protein-expression and trafficking system | Demonstrated near-absent surface expression of the mutant transporters; complementary transport assays showed impaired or abrogated glutamate and cysteine transport | Recapitulates molecular dysfunction, not organ-level disease. Useful for variant functional assessment and future trafficking/rescue studies. |

### Model gaps

No verified patient-variant knock-in mouse, conditional humanized model, zebrafish, _Drosophila_, _C. elegans_, yeast, patient-derived organoid, iPSC, or naturally occurring animal model was identified. No specific MGI/IMSR stock number was verified.

The most informative future models would separate:

1. Renal aminoaciduria from stone susceptibility.
2. Renal transport loss from neuronal cysteine/glutathione effects.
3. Variant-specific trafficking defects from complete gene deletion.
4. Genuine neurobehavioral phenotypes from nonspecific knockout effects.

---

## Key References

1. **Bailey CG et al.** “Loss-of-function mutations in the glutamate transporter SLC1A1 cause human dicarboxylic aminoaciduria.” *Journal of Clinical Investigation*. 2011;121(1):446–453. Published online **December 1, 2010**. PMID **21123947**; PMCID **PMC3007158**; DOI **10.1172/JCI44474**. This is the principal human genetic and functional source. [ncbi.nlm.nih.gov](https://ncbi.nlm.nih.gov/pmc/articles/PMC3007158/) [doi.org](https://doi.org/10.1172/JCI44474)

2. **Peghini P, Janzen J, Stoffel W.** “Glutamate transporter EAAC-1-deficient mice develop dicarboxylic aminoaciduria and behavioral abnormalities but no neurodegeneration.” *EMBO Journal*. **1997**;16:3822–3832. PMID **9233792**. [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/9233792/)

3. **Aoyama K et al.** “Neuronal glutathione deficiency and age-dependent neurodegeneration in the EAAC1 deficient mouse.” *Nature Neuroscience*. **2006**;9:119–126. PMID **16311588**. [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/16311588/)

4. **“Amino Acid Transport Defects in Human Inherited Metabolic Disorders.”** *International Journal of Molecular Sciences*. **2020**;21(1):119. Review of DCBXA as excess urinary acidic amino-acid excretion caused by incomplete renal anionic amino-acid reabsorption. [mdpi.com](https://www.mdpi.com/1422-0067/21/1/119)

5. **OMIM #222730: Dicarboxylic aminoaciduria; DCBXA.** Source for pedigree details, quantitative urinary values, kidney-stone and OCD annotations, inheritance, and phenotype cross-references. [omim.org](https://omim.org/entry/222730)

6. **GARD: Dicarboxylic aminoaciduria.** Aggregated rare-disease summary emphasizing variable symptoms and autosomal-recessive _SLC1A1_-related etiology. [rarediseases.info.nih.gov](https://rarediseases.info.nih.gov/diseases/1855/dicarboxylic-aminoaciduria)

7. **KEGG Disease H00911.** Source for ICD-11, MeSH, gene, and disease cross-references. [kegg.jp](https://www.kegg.jp/entry/H00911)

### Knowledge-base bottom line

The highest-confidence annotation is:

**Biallelic germline _SLC1A1_ loss of function → reduced EAAT3 surface expression/transport → impaired renal proximal-tubule glutamate and aspartate reabsorption → selective dicarboxylic aminoaciduria.**

Nephrolithiasis is an observed but incompletely penetrant association; intellectual impairment and OCD remain tentative clinical associations; neuronal glutathione deficiency and age-dependent neurodegeneration are **mouse-model findings, not established human disease mechanisms**.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 4 |
| Resolved | 4 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 4 |
| On topic | 1 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 7 |
| Resolved | 5 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 5 |
| Terms named correctly | 4 |
| Terms named as a **different** term | 0 |
| Terms whose name is worth a second look | 1 |

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0000787` (1 mention) - the report calls it "Nephrolithiasis"; HP calls it **Kidney stone**, and lists "Nephrolithiasis" among its other names

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `HSA:6505` (1 mention)
- `ORPHA:2195` (1 mention), reported as "Orphanet"

5 of 7 terms resolved to a current term; the rest could not be looked up either way.