---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-08T15:51:58.131072'
end_time: '2026-12-08T16:23:40.370042'
duration_seconds: 1902.24
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Mitochondrial Complex II Deficiency, Nuclear Type 4
  mondo_id: MONDO:0030974
  category: Mendelian
  causal_genes: SDHB
  omim_id: OMIM:619224
  synonyms: MC2DN4; SDHB-related Nuclear type mitocondrial complex II deficiency
provider_config:
  trajectory_id: a2dd6819-43ad-4182-8995-62991cd13039
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: a2dd6819-43ad-4182-8995-62991cd13039
trajectory_id: a2dd6819-43ad-4182-8995-62991cd13039
answer_status: successful
citation_count: 58
reference_validation:
  total_references: 17
  verified: 13
  not_found: 4
  unverifiable: 0
  confabulation_rate: 0.235
  relevance_assessed: 13
  on_topic: 6
  unresolved_references:
  - DOI:10.1007/8904_2016_582
  - DOI:10.22037/ijcn.v19i1.35156
  - DOI:10.1530/ec-21-0602
  - DOI:10.1038/s41431-021-00887-w
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 2
  verified: 1
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  not_configured: 1
  not_configured_terms:
  - OMIM:619224
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
artifact_count: 1
artifact_sources:
  edison_message_content: 1
artifacts:
- filename: image-1.png
  path: Mitochondrial_Complex_II_Deficiency_Nuclear_Type_4-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000024 The requested Figure 1, featuring brain
    MRI scans from two siblings with homozygous SDHB mutations, is shown. Panel A
    displays the '
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Mitochondrial Complex II Deficiency, Nuclear Type 4
- **MONDO ID:** MONDO:0030974 (if available)
- **Causal gene(s):** SDHB
- **OMIM:** OMIM:619224
- **Synonyms:** MC2DN4; SDHB-related Nuclear type mitocondrial complex II deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Mitochondrial Complex II Deficiency, Nuclear Type 4** covering all of the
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

# Mitochondrial complex II deficiency, nuclear type 4: SDHB-associated disease

**Scope and evidence standard.** Mitochondrial complex II deficiency, nuclear type 4 (MC2DN4), is the **SDHB-associated** recessive mitochondrial disorder specified by MONDO:0030974 and OMIM:619224. It results from pathogenic variants affecting both copies of the nuclear gene *SDHB*, which encodes the iron–sulfur subunit of succinate dehydrogenase (SDH), or respiratory-chain complex II. Its best-documented presentation is infantile leukoencephalopathy with motor regression and biochemical complex II deficiency. It must not be confused with complex II deficiency due to *SDHA*, *SDHD*, or assembly-factor genes, or with the distinct, predominantly tumor-predisposition phenotype of **heterozygous** *SDHB* carriers. This report synthesizes published patients and experiments, **not individual electronic health records**. The cited patient reports are small, partly overlapping case series rather than a population registry. (alston2012recessivegermlinesdha pages 1-1, ardissone2015mitochondrialleukoencephalopathyand pages 1-2, grønborg2016leukoencephalopathydueto pages 1-2, ucar2025highsuccinatepeak pages 1-4)

## 1. Disease information and identifiers

- **Disease:** recessive, nuclear-gene–encoded mitochondrial respiratory-chain complex II deficiency with prominent neurologic involvement. **Identifiers supplied for this entry:** MONDO:0030974 and OMIM:619224; **gene identifier reported in the case literature:** *SDHB*, OMIM gene entry *185470*. Names include MC2DN4, SDHB-related mitochondrial complex II deficiency, and SDHB-related mitochondrial leukoencephalopathy. The 2012 discovery paper calls its finding the “first example of SDHB mutation as a cause of inherited mitochondrial respiratory chain disease.” A gene-specific Orphanet number, ICD-10/ICD-11 code, and MeSH descriptor could **not be verified** from the retrieved evidence; a general mitochondrial-disease code should not be represented as uniquely identifying MC2DN4. (alston2012recessivegermlinesdha pages 1-1, ardissone2015mitochondrialleukoencephalopathyand pages 1-2)
- **Distinction relevant to database integration:** one retrieved Open Targets association attached *SDHB* to a disease *named* “mitochondrial complex II deficiency, nuclear type 1.” That conflicting label is not evidence for changing this entry’s supplied *SDHB*/MONDO/OMIM mapping; preserve the specified type 4 identity and flag the database discordance for manual reconciliation. (OpenTargets Search: mitochondrial complex II deficiency-SDHB, alston2012recessivegermlinesdha pages 1-1)
- **Evidence provenance:** clinical observations, family segregation, muscle and fibroblast enzyme assays, neuroimaging, yeast complementation, structural experiments, animal models, and consensus recommendations are different evidence classes. Population percentages from *all* complex II deficiencies or from heterozygous *SDHB* cancer carriers must not be stored as MC2DN4 phenotype frequencies. (alston2012recessivegermlinesdha pages 1-1, grønborg2016leukoencephalopathydueto pages 5-7, white2022tumourdetectionand pages 1-2)

## 2. Etiology, risk, protective factors, and gene–environment interaction

**Primary cause.** Biallelic germline *SDHB* missense variants are established in patients with this disorder. In contrast, an inherited pathogenic variant on **one** *SDHB* allele predisposes to paraganglioma/pheochromocytoma (PPGL) and, less commonly, other tumors; tumor formation commonly entails subsequent loss of the remaining functional allele in the tumor. These are related consequences of the same gene but **different inheritance/phenotype questions**. No infectious organism, environmental toxin, diet, occupational exposure, sex, or lifestyle exposure has been established as the initiating cause of MC2DN4. (alston2012recessivegermlinesdha pages 3-4, grønborg2016leukoencephalopathydueto pages 1-2, khazal2024similardeficienciesdifferent pages 1-2)

**Observed modifiers and triggers.** Intercurrent febrile illness immediately preceded regression in one homozygous child, and infections aggravated deterioration in both children in the 2016 report; infection is therefore a plausible **decompensation trigger**, not the genetic cause. Crucially, another sister with the **same homozygous p.Asp48Val genotype** remained neurologically well at age 11 despite tiny bilateral thalamic MRI abnormalities. The authors proposed residual enzyme function and exposure to critical-period stressors as explanations, but neither protective alleles nor a validated molecular modifier were identified. Consanguinity was documented in families with homozygous variants and increases the chance of inheriting the same rare allele twice; it is not itself a biochemical cause. There is no demonstrated MC2DN4-specific protective diet or environmental intervention, and no quantitative gene–environment interaction estimate. (ardissone2015mitochondrialleukoencephalopathyand pages 2-3, ardissone2015mitochondrialleukoencephalopathyand pages 3-4, grønborg2016leukoencephalopathydueto pages 1-2, grønborg2016leukoencephalopathydueto pages 2-5)

## 3. Phenotypes: patient-based evidence rather than population frequencies

The observations below are suitable **phenotype candidates**, not definitive per-feature prevalence estimates. Formal HP identifiers were not verified in the retrieved sources, so phenotype labels are given without speculative CURIEs. Clinical onset was usually in infancy; **one homozygote was asymptomatic at 11 years**. (alston2012recessivegermlinesdha pages 2-3, ardissone2015mitochondrialleukoencephalopathyand pages 2-3, grønborg2016leukoencephalopathydueto pages 2-5, ucar2025highsuccinatepeak pages 1-4)

| Phenotype; category | Direct SDHB-associated evidence, onset/course and functional impact | Frequency interpretation |
|---|---|---|
| Leukodystrophy/leukoencephalopathy; imaging sign | Predominantly bilateral deep cerebral white-matter T2 abnormalities, often sparing subcortical U-fibers, with corpus-callosum, brainstem, cerebellar-pathway and sometimes thalamic involvement; cystic change can develop. Associated with loss of mobility and, in severe patients, feeding dependence. | Repeated across selected case reports; **population frequency unknown**. (alston2012recessivegermlinesdha pages 2-3, ardissone2015mitochondrialleukoencephalopathyand pages 2-3, grønborg2016leukoencephalopathydueto pages 5-7) |
| Hypotonia, motor delay and psychomotor regression; clinical signs | Initially near-normal development followed by deterioration at approximately 6–15 months in several reports; two later-reported sisters had hypotonia by four months. One earlier child remained wheelchair-dependent despite partial recovery. | Repeated, variable in severity; no unbiased denominator. (alston2012recessivegermlinesdha pages 1-2, alston2012recessivegermlinesdha pages 2-3, grønborg2016leukoencephalopathydueto pages 2-5, ucar2025highsuccinatepeak pages 1-4) |
| Spasticity, hyperreflexia, extensor plantar response and clonus; neurologic signs | Documented in the two 2016 patients and the two 2025 sisters; can coexist with axial hypotonia and cause major motor impairment and contractures. | Present in these reports; disease-wide percentage unavailable. (grønborg2016leukoencephalopathydueto pages 2-5, ucar2025highsuccinatepeak pages 1-4, ucar2025highsuccinatepeak pages 4-7) |
| Feeding difficulty and respiratory decompensation; symptoms/complications | Feeding problems or tube/gavage dependence occurred in several severe cases; two 2016 children died after infection-associated multiorgan deterioration, one following respiratory failure. | Not universal and cannot be assigned a reliable frequency. (alston2012recessivegermlinesdha pages 2-3, grønborg2016leukoencephalopathydueto pages 2-5) |
| Cardiomyopathy; organ sign | Severe dilated/hypertrophic cardiomyopathy occurred in the **second SDHB patient** in the 2016 report. The cardiomyopathy in the **first patient of Alston et al.** belongs to an *SDHA* case and must **not** be assigned to *SDHB*. | At least one documented SDHB case; not evidence for a 25% SDHB-specific rate. (alston2012recessivegermlinesdha pages 1-1, grønborg2016leukoencephalopathydueto pages 2-5, grønborg2016leukoencephalopathydueto pages 7-8) |
| Optic atrophy, impaired vision and nystagmus; clinical signs | Documented in the first 2016 SDHB patient, who had bilateral optic atrophy and diminished vision. | Limited case evidence; frequency unknown. (grønborg2016leukoencephalopathydueto pages 2-5, grønborg2016leukoencephalopathydueto pages 7-8) |
| Increased brain succinate, sometimes lactate; imaging/metabolic abnormality | Lesional proton MR spectroscopy can reveal a succinate resonance at approximately **2.4–2.42 ppm**; blood lactate is variable and can be normal. Muscle/fibroblast complex II activity can be markedly depressed. | Diagnostic clue, **not universally present** or a validated severity predictor. (alston2012recessivegermlinesdha pages 2-3, grønborg2016leukoencephalopathydueto pages 5-7, ucar2025highsuccinatepeak pages 1-4, ucar2025highsuccinatepeak pages 4-7) |
| Macrocephaly and growth restriction; physical manifestations | Macrocephaly and early growth retardation were noted in the two 2025 sisters; both 2016 patients had intrauterine growth restriction. | Small and heterogeneous reports; avoid universal annotation. (grønborg2016leukoencephalopathydueto pages 1-2, grønborg2016leukoencephalopathydueto pages 2-5, ucar2025highsuccinatepeak pages 1-4) |

No disease-specific EQ-5D, SF-36, PROMIS, behavioral/psychiatric phenotype prevalence, or standardized caregiver-quality-of-life results were established. Wheelchair dependence, impaired vision, inability to sit or control the head, and feeding-tube needs demonstrate substantial *individual* functional burden; they are not quantified quality-of-life scores. Seizures were **absent** in the affected 2015 proband and the 2025 sisters and must not be inferred from *SDHA*-associated Leigh syndrome. (alston2012recessivegermlinesdha pages 2-3, ardissone2015mitochondrialleukoencephalopathyand pages 2-3, grønborg2016leukoencephalopathydueto pages 2-5, ucar2025highsuccinatepeak pages 1-4)

## 4. Genetic and molecular information

The gene encodes the iron–sulfur component of the nuclear-encoded SDHA–SDHB–SDHC–SDHD heterotetramer. Patient-derived variants reported with clear segregation or biochemical evidence include the following; **historical research descriptions are not current ClinVar/ClinGen ACMG adjudications**. A verified HGNC identifier and current ClinVar assertion for each allele were unavailable, so no classification should be imported without database review. (alston2012recessivegermlinesdha pages 1-1, grønborg2016leukoencephalopathydueto pages 5-7)

| Germline *SDHB* variant | Genotype and evidence | Population frequency and interpretive caution |
|---|---|---|
| **NM_003000.2:c.143A>T, p.(Asp48Val)** | Homozygous in the 2012 patient and two sisters reported in 2015; compound heterozygous with p.(Arg230His) in a 2016 patient and with p.(Met103Thr) in two sisters published in 2025. The 2012 investigators demonstrated reduced patient SDHB and assembled complex II, and reduced yeast Sdh2 enzymatic activity after engineering the analogous substitution. | **rs202101384**; the 2015 paper reported historical ExAC South Asian allele frequency **0.036%, with 0/8,256 homozygotes** in that subgroup. This is **not** a current gnomAD estimate. One homozygote was clinically asymptomatic. (alston2012recessivegermlinesdha pages 3-4, ardissone2015mitochondrialleukoencephalopathyand pages 2-3, grønborg2016leukoencephalopathydueto pages 5-7, ucar2025highsuccinatepeak pages 1-4) |
| **c.769C>G, p.(Leu257Val)** | Homozygous in the first 2016 patient; reduced complex II and SDHB protein; authors judged it likely pathogenic using clinical, segregation, protein, conservation and in-silico evidence. | Historical ExAC **1/121,292 alleles**; ancestry representation was inadequate for estimating population-specific frequency. This is an author interpretation, **not a verified present-day ClinVar classification**. (grønborg2016leukoencephalopathydueto pages 5-7, grønborg2016leukoencephalopathydueto pages 7-8) |
| **c.689G>A, p.(Arg230His)** | In trans with p.(Asp48Val) in the second 2016 patient, each inherited from a different parent; previously described as a heterozygous variant in PPGL and renal cancer families. | Present-day allele frequency and variant-specific cancer penetrance not established here. (grønborg2016leukoencephalopathydueto pages 5-7, grønborg2016leukoencephalopathydueto pages 7-8) |
| **c.308T>C, p.(Met103Thr)** | In trans with p.(Asp48Val) in the two affected sisters reported in 2025; parents carried the respective alleles. | Current population frequency and independently validated ACMG classification unavailable. (ucar2025highsuccinatepeak pages 1-4, ucar2025highsuccinatepeak pages 4-7) |
| **p.(Ala102Thr)** | A 2020 *SDHB* complex II-deficiency case report is identified in later primary literature; the underlying report could not be obtained for reliable patient-level genotype, assay and outcome annotation. The 2023 structure paper proposes a local iron–sulfur-region effect, **not a direct patient-variant biochemical measurement**. | No reliable current population frequency or ACMG classification established from the accessible material. (lee2026functionalcharacterizationof pages 34-37, du2023structureofthe pages 5-6, du2023structureofthe pages 7-7) |

A further 2022 severe biallelic *SDHB* case report was identified bibliographically but its full primary report was not obtainable; its exact genotype and clinical outcome are intentionally **not invented**. No MC2DN4-specific pathogenic copy-number rearrangement, chromosomal translocation, repeat expansion, germline mosaicism, genetic anticipation, validated modifier gene, or disease-specific epigenetic signature was established. Somatic second hits are relevant primarily to the **separate tumor phenotype**, not a requirement for the inherited neurologic disorder. (grønborg2016leukoencephalopathydueto pages 1-2, khazal2024similardeficienciesdifferent pages 1-2)

## 5. Environmental information

There is **no established environmental or infectious cause** of this Mendelian disorder. Illness-associated worsening is documented, but no particular virus or bacterium is etiologically implicated. Hypoxia, pollution, pesticides, smoking, alcohol, diet and exercise have not been shown to determine *SDHB*-associated pediatric leukoencephalopathy risk. Standard infection prevention and individually tailored activity may nonetheless reduce general complications; these are **supportive extrapolations**, not proven genetic protection. (ardissone2015mitochondrialleukoencephalopathyand pages 2-3, grønborg2016leukoencephalopathydueto pages 2-5, sue2022patientcarestandards pages 4-7, parikh2017patientcarestandards pages 7-8)

## 6. Mechanism and pathophysiology

**Ordered causal chain—demonstrated steps versus inference:**

1. **Biallelic germline *SDHB* variants lead to** altered SDHB iron–sulfur subunit stability or structure; reduced protein was demonstrated in patients, whereas the exact atomic effects of individual substitutions are structural **predictions**. (alston2012recessivegermlinesdha pages 5-6, grønborg2016leukoencephalopathydueto pages 5-7, du2023structureofthe pages 5-6)
2. **SDHB dysfunction leads to** reduced stable assembly and activity of SDHA–SDHB–SDHC–SDHD complex II; demonstrated by patient immunoblot/blue-native PAGE, muscle and fibroblast assays, and the modeled p.Asp48Val substitution in yeast. (alston2012recessivegermlinesdha pages 4-5, alston2012recessivegermlinesdha pages 5-6, grønborg2016leukoencephalopathydueto pages 5-7)
3. **Reduced complex II activity leads to** impaired oxidation of succinate to fumarate and electron transfer toward ubiquinone, resulting in **succinate accumulation**; supported in patient brain MR spectroscopy, one patient’s urine, and *sdhb* knockout zebrafish. (alston2012recessivegermlinesdha pages 2-3, grønborg2016leukoencephalopathydueto pages 5-7, dona2021lossofsdhb pages 1-3)
4. **Branch A—metabolic/energetic:** disturbed tricarboxylic-acid-cycle flux and respiratory electron entry **can lead to** altered oxidative energy production; **inference for the amount of ATP deficit in individual MC2DN4 brain cell types**. Yeast with the p.Asp48Val-equivalent variant retained near-normal measured oxygen consumption despite approximately 50% lower SDH activity, cautioning against claiming that every variant abolishes all respiration. (alston2012recessivegermlinesdha pages 4-5, estebanamo2024succinatedehydrogenaseand pages 2-4, dona2021lossofsdhb pages 9-10)
5. **Branch B—succinate signaling:** accumulated succinate **can lead to** inhibition of 2-oxoglutarate-dependent dioxygenases, HIF stabilization and altered DNA/histone demethylation; these are demonstrated or investigated predominantly in **SDH-deficient tumor and cell models**, **not demonstrated drivers of this pediatric leukodystrophy**. Secondary ROS, apoptosis, autophagy, immune activation, lipid remodeling, Wnt/MAPK/mTOR or PI3K–AKT involvement cannot be assigned as established SDHB-MC2DN4 mechanisms. (estebanamo2024succinatedehydrogenaseand pages 2-4, khazal2024similardeficienciesdifferent pages 1-2)
6. **Metabolic dysfunction in vulnerable neural pathways is inferred to lead to** bilateral white-matter and tract damage, sometimes cavitation and thalamic lesions, **resulting in** hypotonia, regression, spasticity, loss of mobility and, in the severest cases, feeding or respiratory compromise. Imaging establishes anatomy, **not** which oligodendrocyte or axonal mechanism produced the lesions. (alston2012recessivegermlinesdha pages 2-3, ardissone2015mitochondrialleukoencephalopathyand media 71890053, grønborg2016leukoencephalopathydueto pages 5-7)
7. **Separate oncologic branch:** an inherited single *SDHB* pathogenic allele plus somatic loss of the remaining functional copy **can lead to** SDH-null neuroendocrine cells and succinate-associated tumor predisposition; **this is not a demonstrated sequence from MC2DN4 leukodystrophy to cancer**. (khazal2024similardeficienciesdifferent pages 1-2, grønborg2016leukoencephalopathydueto pages 7-8)

**Molecular and cellular detail.** The 2023 cryo-electron-microscopy structure resolved human complex II with bound ubiquinone at **2.86 Å**, showing SDHA/SDHB as soluble catalytic components and SDHC/SDHD as membrane-embedded anchors. Mapping p.Asp48Val suggests loss of a favorable hydrophilic SDHA–SDHB interface; p.Ala102Thr may alter contacts near the [4Fe–4S] cluster. These are **structure-guided hypotheses**. Direct patient evidence includes complex II/citrate-synthase activity **0.049** in the 2012 *SDHB* child versus **0.145 ± 0.047** in 25 controls; in the 2016 patients, muscle spectrophotometric activity was **14%** and **7%** of the control mean, with the first patient’s fibroblasts at **6%**. In a yeast substitution model, SDH activity decreased by approximately **50%** without a corresponding reduction of measured oxygen consumption under the assay conditions. (du2023structureofthe pages 1-2, du2023structureofthe pages 5-6, alston2012recessivegermlinesdha pages 4-5, grønborg2016leukoencephalopathydueto pages 5-7)

**Omics/advanced technologies.** Targeted spectroscopy and metabolite profiling support elevated succinate, but no *patient-specific* validated transcriptomic, proteomic, lipidomic, single-cell, spatial-transcriptomic, multi-omics, or CRISPR-screen signature for MC2DN4 was established. A 2024 comparison of *SDHB*-deficient mouse adrenal-derived cells against **SDHC-deficient**, rather than *SDHB*-deficient, fibroblasts found context-dependent preservation of complex I in the former; it studies tumor-model biology and must not be mislabelled as a white-matter experiment. Specific GO biological-process, GO cellular-component and CL cell-type identifiers were not verified and are therefore not guessed; relevant *concepts* for future curation include mitochondrial complex II activity, succinate metabolism, oxidative phosphorylation, inner mitochondrial membrane, and candidate white-matter glial populations. (khazal2024similardeficienciesdifferent pages 1-2, grønborg2016leukoencephalopathydueto pages 5-7)

## 7. Anatomical structures affected

**Directly observed:** cerebral deep white matter and corpus callosum, often bilaterally; brainstem, middle cerebellar peduncles, corticospinal tracts, cerebellar white matter and thalami in selected patients. The 2015 homozygous but clinically unaffected sister had only tiny **bilateral medial-thalamic** lesions. Spinal-cord involvement was seen in the 2016 imaging pattern, but an extensively abnormal spinal cord in the *first* 2012 patient belongs to **SDHA**, not *SDHB*. **Secondary or less frequent:** skeletal muscle biochemical deficiency, visual system involvement, and heart disease in one documented *SDHB* child. At the subcellular level, complex II spans the mitochondrial inner membrane and interfaces with the matrix-facing metabolic machinery. No consistent unilateral lateralization is established. (ardissone2015mitochondrialleukoencephalopathyand media 71890053, alston2012recessivegermlinesdha pages 2-3, grønborg2016leukoencephalopathydueto pages 5-7, alston2012recessivegermlinesdha pages 1-1)

Candidate anatomical/cell labels for later ontology lookup are cerebral white matter, corpus callosum, thalamus, pons, cerebellar peduncle, skeletal myofiber, oligodendrocyte and neuron; direct proof of primary oligodendrocyte targeting is **absent**. Verified UBERON and CL identifier–label pairs were unavailable, so none are assigned. (alston2012recessivegermlinesdha pages 2-3, grønborg2016leukoencephalopathydueto pages 5-7)

## 8. Temporal development

Onset ranges from **four months** in the two later-reported affected sisters to roughly **6–15 months** in several earlier patients, sometimes after initially near-normal development. Progression can be subacute regression over weeks, slow progression with residual motor impairment, or rapid infection-associated decompensation; the 2012 patient subsequently made some developmental gains but remained wheelchair-dependent. The two 2016 children died at **12 and 25 months**; in contrast, one 2015 homozygote remained asymptomatic at **11 years**, and the older 2025 affected sister was **seven years old** when reported. There are **no validated disease stages, mean progression rate, remission probability, or defined critical-window intervention**. No evidence of genetic anticipation was found. (alston2012recessivegermlinesdha pages 2-3, ardissone2015mitochondrialleukoencephalopathyand pages 2-3, grønborg2016leukoencephalopathydueto pages 2-5, grønborg2016leukoencephalopathydueto pages 7-8, ucar2025highsuccinatepeak pages 1-4, ucar2025highsuccinatepeak pages 4-7)

## 9. Inheritance and population

**Neurologic phenotype:** autosomal recessive; two carrier parents have a **25% probability of a child inheriting both variants per pregnancy**, but inheritance of two variants is **not equivalent to a 25% probability of severe symptoms**, because an apparently well homozygote demonstrates incomplete clinical penetrance for p.Asp48Val. Severity also varies. Cases include Pakistani/South Asian, Lebanese, Turkish–Swedish and Turkish families; these reports do **not** establish a founder mutation, ancestry-specific disease prevalence, geographic clustering, population sex ratio or carrier frequency. The historical **approximately 2%** statistic concerns *all isolated complex II deficiencies among respiratory-chain-deficiency diagnoses*, **not** MC2DN4 prevalence or general-population incidence. Neither incidence per 100,000 nor absolute prevalence per 100,000 is established. (alston2012recessivegermlinesdha pages 1-1, ardissone2015mitochondrialleukoencephalopathyand pages 2-3, grønborg2016leukoencephalopathydueto pages 1-2, grønborg2016leukoencephalopathydueto pages 2-5, ucar2025highsuccinatepeak pages 1-4)

**Distinct tumor-risk statistic for heterozygotes:** a cohort of **56 non-index SDHB carriers** estimated PPGL penetrance of **15.2% by age 50** and **47.2% by age 70**; these figures concern **tumor development in carriers**, *not* penetrance of recessive neurologic MC2DN4. They also should not be assumed to apply equally to every rare neurologic allele. (white2022tumourdetectionand pages 1-2, grønborg2016leukoencephalopathydueto pages 8-9)

## 10. Diagnostics and differential diagnosis

**Practical diagnostic sequence:** (1) evaluate infantile regression, tone changes and characteristic bilateral MRI white-matter/brainstem findings; (2) obtain brain MRI with proton MR spectroscopy targeted to abnormal white matter—an approximately **2.4-ppm succinate peak** is a particularly informative clue, often with a **1.3-ppm lactate peak**; (3) perform nuclear-gene sequencing using a mitochondrial disease/leukodystrophy panel or exome/genome, ensuring *SDHB* and *SDHA*, *SDHC*, *SDHD* and relevant assembly genes are assessed, followed by variant segregation; and (4) use muscle/fibroblast spectrophotometric complex II assays, SDH/COX histochemistry, immunoblotting, blue-native PAGE or functional studies when genotype or biochemical causality remains uncertain. Normal circulating lactate **does not exclude** disease; MR spectroscopy can be stage- and voxel-dependent. This is an evidence-informed workflow, **not a formally validated SDHB-only clinical diagnostic criterion**. (alston2012recessivegermlinesdha pages 2-3, grønborg2016leukoencephalopathydueto pages 5-7, ucar2025highsuccinatepeak pages 1-4, ucar2025highsuccinatepeak pages 4-7, roosendaal2021imagingpatternscharacterizing pages 1-3)

**Test-specific findings:** the 2012 patient’s muscle complex II/citrate-synthase result was **0.049** versus controls **0.145 ± 0.047**; the 2016 muscle results were **14% and 7%** of control, and the first patient’s fibroblast result **6%**. In the 2025 sisters, one measured fibroblast complex II value was **55** versus reported control range **375–2,692** in that laboratory; units and assay context should be retained with each result rather than compared numerically across laboratories. A muscle biopsy may show greatly diminished SDH staining with preserved COX staining. MRI and MRS of the affected and asymptomatic 2015 sisters provide a visual example of genotype–phenotype divergence. (alston2012recessivegermlinesdha pages 4-5, grønborg2016leukoencephalopathydueto pages 5-7, ucar2025highsuccinatepeak pages 1-4, ardissone2015mitochondrialleukoencephalopathyand media 71890053)

**Test selection:** whole-exome sequencing identified the 2016 compound-heterozygous patient, while a targeted complex-II gene panel identified the 2015 family; single-gene sequencing is appropriate when an established familial allele is known. Genome sequencing can be considered if panel/exome findings are inconclusive, but no SDHB-specific incremental diagnostic yield was established. Chromosomal microarray, karyotyping and FISH are **not routine confirmatory tests** for sequence-level *SDHB* disease; microarray can help assess a broader differential or homozygosity when indicated. Mitochondrial DNA sequencing may help exclude an alternative mitochondrial disorder, but cannot itself identify a nuclear *SDHB* variant; repeat-expansion testing and tumor liquid biopsy are not established MC2DN4 diagnostic tools. (ardissone2015mitochondrialleukoencephalopathyand pages 1-2, grønborg2016leukoencephalopathydueto pages 5-7, ucar2025highsuccinatepeak pages 1-4)

**Differential diagnosis:** *SDHA*, *SDHD* and *SDHAF1*-related complex II disorders; other mitochondrial or iron–sulfur-associated leukoencephalopathies; and nonmitochondrial white-matter disease including **GFAP-related Alexander disease**, which was investigated in the 2025 sisters. A 2021 imaging cohort of **132 genetically diagnosed mitochondrial leukodystrophies** associated the combined involvement of brainstem, middle cerebellar peduncles and thalami with complex II deficiency—but this is **complex-II-level**, not *SDHB*-specific diagnostic sensitivity. No validated population newborn screen for MC2DN4 was identified; targeted cascade testing is appropriate for a known family variant. (ucar2025highsuccinatepeak pages 1-4, roosendaal2021imagingpatternscharacterizing pages 1-3, lin2021consolidatingbiallelicsdhd pages 1-2)

## 11. Outcome and prognosis

Disease course is heterogeneous: two 2016 patients died in infancy/early childhood after illness-associated decompensation, while the first reported *SDHB* patient survived to the last early-childhood assessment with severe mobility impairment; one homozygous sibling remained neurologically well at 11 years. Therefore **no reliable 5-/10-year survival rate, life expectancy, mortality incidence, sex-specific prognosis or validated prognostic biomarker** can be assigned. Severity of early cardiopulmonary involvement, infection-associated crises, profound loss of complex II activity, and feeding/respiratory failure are clinically important observations, but their independent prognostic value has not been estimated in a sufficiently large *SDHB* cohort. No disease-specific quality-of-life instrument or validated recovery rate was found. (alston2012recessivegermlinesdha pages 2-3, ardissone2015mitochondrialleukoencephalopathyand pages 2-3, grønborg2016leukoencephalopathydueto pages 2-5, grønborg2016leukoencephalopathydueto pages 5-7)

## 12. Treatment and current implementation

**No established disease-modifying or approved *SDHB*-specific therapy was identified.** Management is individualized, multidisciplinary, and largely supportive. In the first *SDHB* patient, oral **coenzyme Q10** was followed by **subjective** strength improvement without controlled efficacy evidence. In the 2015 affected sister, **riboflavin plus coenzyme Q10** was started but she **did not improve** and subsequently developed severe spastic tetraparesis, cognitive impairment and feeding dependence. In the second 2016 patient, riboflavin/coenzyme Q10 coincided with temporary stability before fatal relapse. The two 2025 sisters received biotin, thiamine, riboflavin, carnitine and coenzyme Q10; attention and eye contact improved, but hypotonia and spasticity persisted and the disease remained slowly progressive. These uncontrolled combination observations **do not prove benefit**, establish a response rate, or justify a particular dose. (alston2012recessivegermlinesdha pages 8-8, ardissone2015mitochondrialleukoencephalopathyand pages 3-4, grønborg2016leukoencephalopathydueto pages 2-5, ucar2025highsuccinatepeak pages 4-7)

**Supportive interventions:** manage feeding and nutrition needs, respiratory infection/aspiration risk, tone and contractures, mobility and communication; engage neurology, metabolic specialists, rehabilitation and, when indicated, cardiology and ophthalmology. General mitochondrial-care consensus supports individualized physiotherapy/occupational support, cardiac assessment, preventive vaccination and an emergency care plan for acute illness; it is **not an SDHB-specific randomized treatment guideline**. One 2016 patient’s cardiomyopathy was treated with **enalapril, metoprolol and furosemide**; those medications address the **cardiac complication**, not the underlying enzyme defect. There is no demonstrated disease-specific surgical therapy; feeding-tube placement may be needed for supportive care. (grønborg2016leukoencephalopathydueto pages 2-5, sue2022patientcarestandards pages 4-7, sue2022patientcarestandards pages 7-11, sue2022patientcarestandards pages 17-21)

**Trials and experimental interventions:** no retrieved trial explicitly reported treatment efficacy in a molecularly defined MC2DN4 cohort. The North American mitochondrial registry **NCT01694940** and Leigh registry **NCT03137355** are **observational**, not treatment studies. Leigh-spectrum EPI-743/vatiquinone study **NCT01721733** was completed but provides no *SDHB*-specific response; the nab-sirolimus Leigh study **NCT03747328** was **withdrawn with zero enrollment**. A later sirolimus Leigh pilot, **NCT06843811**, is not explicitly an SDHB study. Genotype-targeted gene replacement/editing, RNA therapy, cell therapy, tumor-directed drugs, checkpoint therapy, or mitochondrial transplantation have **no established clinical application for this disorder** in the evidence reviewed. Any trial enrollment would require individual eligibility review, not an assumption that all *SDHB* leukoencephalopathy satisfies Leigh-syndrome entry criteria. NCIT intervention identifiers were not independently verified and are omitted rather than guessed. (NCT01694940 chunk 1, NCT03137355 chunk 1, NCT01721733 chunk 1, NCT03747328 chunk 1, NCT06843811 chunk 1)

## 13. Prevention and counseling

**Primary prevention of the genetic lesion** by diet, vaccination or avoidance of a specific agent is unavailable. Genetic counseling, testing of both parents and relatives, and discussion of prenatal testing or preimplantation genetic testing when familial variants are established are appropriate reproductive options; counseling must explain both **recessive neurologic risk** and potentially distinct **heterozygous cancer risk**, together with the p.Asp48Val family’s observed incomplete neurologic penetrance. Standard immunization is **not contraindicated** solely because a person has mitochondrial disease; vaccination prevents infections, **not inheritance of MC2DN4**. (alston2012recessivegermlinesdha pages 8-8, ardissone2015mitochondrialleukoencephalopathyand pages 2-3, sue2022patientcarestandards pages 4-7, parikh2017patientcarestandards pages 10-11)

**Secondary/tertiary prevention:** early recognition of regression, expedited MRI/MRS and molecular diagnosis, and an individualized emergency plan for fever, poor intake or respiratory deterioration. Broader mitochondrial guidelines advise assessment of glucose, electrolytes, acid–base status and lactate during serious illness, with carefully individualized hydration/nutrition and cardiac/respiratory support. This is general mitochondrial practice, not evidence that an intervention prevents *SDHB*-specific leukodystrophy. (sue2022patientcarestandards pages 17-21, parikh2017patientcarestandards pages 7-8)

**Separate surveillance of tumor-predisposed relatives:** a consensus for asymptomatic carriers of pathogenic *SDHB* variants supports initial childhood evaluation beginning approximately **ages 6–10**, with clinical assessment, blood-pressure review, biochemical metanephrine testing and MRI-based anatomical surveillance; subsequent imaging intervals are generally approximately **2–3 years**, subject to age, variant and specialist assessment. Assess whether the particular familial variant is considered tumor-predisposing rather than assuming all hypomorphic neurologic alleles have equal tumor risk. In one carrier surveillance cohort, MRI found **22/24** screen-detected tumors while metanephrines were elevated in **5/24**. Another multicenter study found smaller surveillance-detected tumors than proband tumors (**median 27 versus 45 mm**) and estimated 10-year survival of **100% versus 79%**, respectively; these **cancer** outcomes must not be entered as MC2DN4 neurologic treatment or survival outcomes. (amar2021internationalconsensuson pages 3-4, white2022tumourdetectionand pages 1-2, davidoff2022surveillanceimprovesoutcomes pages 1-2, grønborg2016leukoencephalopathydueto pages 7-8)

## 14. Other species and naturally occurring disease

The experimental studies examined laboratory **human**, **mouse**, **zebrafish**, and **yeast** SDHB/Sdhb/Sdh2 systems; reliable NCBITaxon identifier–label pairs and ortholog-specific NCBI Gene identifiers were not verified and are therefore omitted. No confirmed naturally occurring companion-animal, livestock or wildlife counterpart specifically attributable to biallelic *SDHB* was established; consequently no breed/VBO annotation, veterinary incidence or natural comparative pathology can be assigned. This nuclear inherited disorder is **not infectious or zoonotic**. Cross-species conservation is supported by homologous SDH subunits and the engineered yeast functional assay, although even the human p.Asp48 site required a ‘humanized’ yeast comparison because the native yeast residue differs. (alston2012recessivegermlinesdha pages 6-7, dona2021lossofsdhb pages 1-3, du2023structureofthe pages 5-6)

## 15. Model organisms and experimental systems

- **Yeast functional model:** deletion of *Saccharomyces cerevisiae* *sdh2* followed by introduction of humanized wild-type or p.Asn42Val (the human p.Asp48Val–analogous) alleles. The mutant reduced SDH activity by approximately **50%** but did **not** reproduce severe human brain injury, and overall measured oxygen consumption was preserved under the study conditions. Appropriate for **variant-function testing**, not predicting patient severity. (alston2012recessivegermlinesdha pages 4-5, alston2012recessivegermlinesdha pages 6-7)
- **Zebrafish homozygous knockout:** CRISPR-induced *sdhb* frameshift, reported as **p.Val20ArgfsTer43**, produced homozygous larvae with reduced complex II activity, increased succinate, impaired swimming, swim-bladder defects and early mortality; heterozygotes were comparatively viable. The report states that homozygous systemic *Sdhb* knockout mice are **embryonically lethal**, limiting conventional whole-animal mouse disease modeling. The fish reproduces key **metabolic and movement** abnormalities but has not been shown to recapitulate a human multilayered white-matter leukodystrophy or the precise patient missense alleles. (dona2021lossofsdhb pages 1-3, dona2021lossofsdhb pages 7-9, dona2021lossofsdhb pages 9-10)
- **2024 heterozygous adult zebrafish:** increased systemic succinate but **no obvious tumors** and no significant change in measured mitochondrial complex activities. This models **carrier biology**, not biallelic pediatric disease. (miltenburg2024characterisationofan pages 1-2)
- **2024 mouse cellular models:** *SDHB*-loss immortalized adrenal medulla-derived cells compared with **SDHC-loss** mouse embryonic fibroblasts revealed divergent mitochondrial morphology and residual complex I activity in the adrenal-derived cells. Their tumor-oriented background and different deleted genes constrain conclusions about MC2DN4 neural cell types. Patient muscle/fibroblasts and purified human-complex-II cryo-EM preparations provide more direct biochemical and structural evidence, respectively. No disease-specific human iPSC-derived oligodendrocyte, brain organoid, spatial transcriptomic model or validated drug-screening rescue was established. (khazal2024similardeficienciesdifferent pages 1-2, du2023structureofthe pages 1-2, grønborg2016leukoencephalopathydueto pages 5-7)

### Source and ontology-curation notes

**Priority primary sources, with publication dates and links:** Alston et al., *Journal of Medical Genetics*, **September 2012**, https://doi.org/10.1136/jmedgenet-2012-101146; Ardissone et al., *Molecular Genetics and Metabolism Reports*, **2015**, https://doi.org/10.1016/j.ymgmr.2015.10.006; Grønborg et al., *JIMD Reports*, **8 September 2016** online, https://doi.org/10.1007/8904_2016_582; Du et al., *PNAS*, **25 April 2023**, https://doi.org/10.1073/pnas.2216713120; Miltenburg et al., *International Journal of Molecular Sciences*, **1 July 2024**, https://doi.org/10.3390/ijms25137262; Al Khazal et al., *Cancer & Metabolism*, **December 2024**, https://doi.org/10.1186/s40170-024-00369-9; Koc Ucar et al., *Iranian Journal of Child Neurology*, **7 January 2025** online, https://doi.org/10.22037/ijcn.v19i1.35156. An especially useful exact quotation from the 2015 abstract is: **“two sisters, who presented highly different phenotypes (neurological impairment with leukoencephalopathy vs. asymptomatic status) and harbored the same homozygous SDHB mutation, suggesting reduced penetrance.”** Another from the 2016 abstract is: **“Here, we describe two additional patients with respiratory chain deficiency due to bi-allelic SDHB mutations.”** A 2021 imaging series and 2017/2022 care guidance concern broader mitochondrial disorders, not an SDHB-specific prospective cohort. (alston2012recessivegermlinesdha pages 1-1, ardissone2015mitochondrialleukoencephalopathyand pages 1-2, grønborg2016leukoencephalopathydueto pages 1-2, du2023structureofthe pages 1-2, miltenburg2024characterisationofan pages 1-2, khazal2024similardeficienciesdifferent pages 1-2, ucar2025highsuccinatepeak pages 1-4, roosendaal2021imagingpatternscharacterizing pages 1-3, sue2022patientcarestandards pages 4-7)

**PMID and ontology limitation:** the retrieval established the above DOI-linked primary sources and supplied MONDO:0030974 for the disease but did **not** verify PMID values or authoritative identifier–label pairs for HP, GO, CL, UBERON, CHEBI, NCIT, HGNC or NCBITaxon. Accordingly, **no recalled or guessed CURIEs or PMID numbers have been inserted**. Before importing structured ontology annotations, resolve terms in their current primary ontology releases, check the supplied MONDO mapping, and separately check *each allele’s* current ClinVar/ClinGen classification and contemporary population frequency. This is preferable to treating an unsupported identifier or a carrier-cancer phenotype as a verified MC2DN4 annotation. (OpenTargets Search: mitochondrial complex II deficiency-SDHB, alston2012recessivegermlinesdha pages 1-1, grønborg2016leukoencephalopathydueto pages 5-7)

References

1. (alston2012recessivegermlinesdha pages 1-1): Charlotte L Alston, James E Davison, Francesca Meloni, Francois H van der Westhuizen, Langping He, Hue-Tran Hornig-Do, Andrew C Peet, Paul Gissen, Paola Goffrini, Ileana Ferrero, Evangeline Wassmer, Robert McFarland, and Robert W Taylor. Recessive germline sdha and sdhb mutations causing leukodystrophy and isolated mitochondrial complex ii deficiency. Journal of Medical Genetics, 49:569-577, Sep 2012. URL: https://doi.org/10.1136/jmedgenet-2012-101146, doi:10.1136/jmedgenet-2012-101146. This article has 176 citations and is from a domain leading peer-reviewed journal.

2. (ardissone2015mitochondrialleukoencephalopathyand pages 1-2): Anna Ardissone, Federica Invernizzi, Alessia Nasca, Isabella Moroni, Laura Farina, and Daniele Ghezzi. Mitochondrial leukoencephalopathy and complex ii deficiency associated with a recessive sdhb mutation with reduced penetrance. Molecular Genetics and Metabolism Reports, 5:51-54, Dec 2015. URL: https://doi.org/10.1016/j.ymgmr.2015.10.006, doi:10.1016/j.ymgmr.2015.10.006. This article has 33 citations.

3. (grønborg2016leukoencephalopathydueto pages 1-2): Sabine Grønborg, Niklas Darin, Maria J. Miranda, Bodil Damgaard, Jorge Asin Cayuela, Anders Oldfors, Gittan Kollberg, Thomas V. O. Hansen, Kirstine Ravn, Flemming Wibrand, and Elsebet Østergaard. Leukoencephalopathy due to complex ii deficiency and bi-allelic sdhb mutations: further cases and implications for genetic counselling. JIMD reports, 33:69-77, Sep 2016. URL: https://doi.org/10.1007/8904\_2016\_582, doi:10.1007/8904\_2016\_582. This article has 26 citations and is from a peer-reviewed journal.

4. (ucar2025highsuccinatepeak pages 1-4): Habibe Koc Ucar, L. Tekin Orgun, E. Arhan, A. Serdaroǧlu, and K. Aydin. High succinate peak in magnetic resonance spectroscopy: a diagnostic clue for the leukoencephalopathy result from succinate dehydrogenase deficiencies. Iranian Journal of Child Neurology, 19:97-105, Jan 2025. URL: https://doi.org/10.22037/ijcn.v19i1.35156, doi:10.22037/ijcn.v19i1.35156. This article has 0 citations.

5. (OpenTargets Search: mitochondrial complex II deficiency-SDHB): Open Targets Query (mitochondrial complex II deficiency-SDHB, 1 results). Buniello, A. et al. (2025). Open Targets Platform: facilitating therapeutic hypotheses building in drug discovery. Nucleic Acids Research.

6. (grønborg2016leukoencephalopathydueto pages 5-7): Sabine Grønborg, Niklas Darin, Maria J. Miranda, Bodil Damgaard, Jorge Asin Cayuela, Anders Oldfors, Gittan Kollberg, Thomas V. O. Hansen, Kirstine Ravn, Flemming Wibrand, and Elsebet Østergaard. Leukoencephalopathy due to complex ii deficiency and bi-allelic sdhb mutations: further cases and implications for genetic counselling. JIMD reports, 33:69-77, Sep 2016. URL: https://doi.org/10.1007/8904\_2016\_582, doi:10.1007/8904\_2016\_582. This article has 26 citations and is from a peer-reviewed journal.

7. (white2022tumourdetectionand pages 1-2): Gemma White, Anand Velusamy, Samantha Anandappa, Michael Masucci, Louise A Breen, Mamta Joshi, Barbara McGowan, Johnathan G H Hubbard, Rupert Obholzer, Dimitra Christodoulou, Audrey Jacques, Philip Touska, Fahim-Ul Hassan, Louise Izatt, and Paul V Carroll. Tumour detection and outcomes of surveillance screening in sdhb and sdhd pathogenic variant carriers. Endocrine Connections, Feb 2022. URL: https://doi.org/10.1530/ec-21-0602, doi:10.1530/ec-21-0602. This article has 8 citations and is from a peer-reviewed journal.

8. (alston2012recessivegermlinesdha pages 3-4): Charlotte L Alston, James E Davison, Francesca Meloni, Francois H van der Westhuizen, Langping He, Hue-Tran Hornig-Do, Andrew C Peet, Paul Gissen, Paola Goffrini, Ileana Ferrero, Evangeline Wassmer, Robert McFarland, and Robert W Taylor. Recessive germline sdha and sdhb mutations causing leukodystrophy and isolated mitochondrial complex ii deficiency. Journal of Medical Genetics, 49:569-577, Sep 2012. URL: https://doi.org/10.1136/jmedgenet-2012-101146, doi:10.1136/jmedgenet-2012-101146. This article has 176 citations and is from a domain leading peer-reviewed journal.

9. (khazal2024similardeficienciesdifferent pages 1-2): Fatimah J. Al Khazal, Sanjana Mahadev Bhat, Yuxiang Zhu, Cristina M. de Araujo Correia, Sherry X. Zhou, Brandon A. Wilbanks, Clifford D. Folmes, Gary C. Sieck, Judith Favier, and L. James Maher. Similar deficiencies, different outcomes: succinate dehydrogenase loss in adrenal medulla vs. fibroblast cell culture models of paraganglioma. Cancer & Metabolism, Dec 2024. URL: https://doi.org/10.1186/s40170-024-00369-9, doi:10.1186/s40170-024-00369-9. This article has 12 citations and is from a peer-reviewed journal.

10. (ardissone2015mitochondrialleukoencephalopathyand pages 2-3): Anna Ardissone, Federica Invernizzi, Alessia Nasca, Isabella Moroni, Laura Farina, and Daniele Ghezzi. Mitochondrial leukoencephalopathy and complex ii deficiency associated with a recessive sdhb mutation with reduced penetrance. Molecular Genetics and Metabolism Reports, 5:51-54, Dec 2015. URL: https://doi.org/10.1016/j.ymgmr.2015.10.006, doi:10.1016/j.ymgmr.2015.10.006. This article has 33 citations.

11. (ardissone2015mitochondrialleukoencephalopathyand pages 3-4): Anna Ardissone, Federica Invernizzi, Alessia Nasca, Isabella Moroni, Laura Farina, and Daniele Ghezzi. Mitochondrial leukoencephalopathy and complex ii deficiency associated with a recessive sdhb mutation with reduced penetrance. Molecular Genetics and Metabolism Reports, 5:51-54, Dec 2015. URL: https://doi.org/10.1016/j.ymgmr.2015.10.006, doi:10.1016/j.ymgmr.2015.10.006. This article has 33 citations.

12. (grønborg2016leukoencephalopathydueto pages 2-5): Sabine Grønborg, Niklas Darin, Maria J. Miranda, Bodil Damgaard, Jorge Asin Cayuela, Anders Oldfors, Gittan Kollberg, Thomas V. O. Hansen, Kirstine Ravn, Flemming Wibrand, and Elsebet Østergaard. Leukoencephalopathy due to complex ii deficiency and bi-allelic sdhb mutations: further cases and implications for genetic counselling. JIMD reports, 33:69-77, Sep 2016. URL: https://doi.org/10.1007/8904\_2016\_582, doi:10.1007/8904\_2016\_582. This article has 26 citations and is from a peer-reviewed journal.

13. (alston2012recessivegermlinesdha pages 2-3): Charlotte L Alston, James E Davison, Francesca Meloni, Francois H van der Westhuizen, Langping He, Hue-Tran Hornig-Do, Andrew C Peet, Paul Gissen, Paola Goffrini, Ileana Ferrero, Evangeline Wassmer, Robert McFarland, and Robert W Taylor. Recessive germline sdha and sdhb mutations causing leukodystrophy and isolated mitochondrial complex ii deficiency. Journal of Medical Genetics, 49:569-577, Sep 2012. URL: https://doi.org/10.1136/jmedgenet-2012-101146, doi:10.1136/jmedgenet-2012-101146. This article has 176 citations and is from a domain leading peer-reviewed journal.

14. (alston2012recessivegermlinesdha pages 1-2): Charlotte L Alston, James E Davison, Francesca Meloni, Francois H van der Westhuizen, Langping He, Hue-Tran Hornig-Do, Andrew C Peet, Paul Gissen, Paola Goffrini, Ileana Ferrero, Evangeline Wassmer, Robert McFarland, and Robert W Taylor. Recessive germline sdha and sdhb mutations causing leukodystrophy and isolated mitochondrial complex ii deficiency. Journal of Medical Genetics, 49:569-577, Sep 2012. URL: https://doi.org/10.1136/jmedgenet-2012-101146, doi:10.1136/jmedgenet-2012-101146. This article has 176 citations and is from a domain leading peer-reviewed journal.

15. (ucar2025highsuccinatepeak pages 4-7): Habibe Koc Ucar, L. Tekin Orgun, E. Arhan, A. Serdaroǧlu, and K. Aydin. High succinate peak in magnetic resonance spectroscopy: a diagnostic clue for the leukoencephalopathy result from succinate dehydrogenase deficiencies. Iranian Journal of Child Neurology, 19:97-105, Jan 2025. URL: https://doi.org/10.22037/ijcn.v19i1.35156, doi:10.22037/ijcn.v19i1.35156. This article has 0 citations.

16. (grønborg2016leukoencephalopathydueto pages 7-8): Sabine Grønborg, Niklas Darin, Maria J. Miranda, Bodil Damgaard, Jorge Asin Cayuela, Anders Oldfors, Gittan Kollberg, Thomas V. O. Hansen, Kirstine Ravn, Flemming Wibrand, and Elsebet Østergaard. Leukoencephalopathy due to complex ii deficiency and bi-allelic sdhb mutations: further cases and implications for genetic counselling. JIMD reports, 33:69-77, Sep 2016. URL: https://doi.org/10.1007/8904\_2016\_582, doi:10.1007/8904\_2016\_582. This article has 26 citations and is from a peer-reviewed journal.

17. (lee2026functionalcharacterizationof pages 34-37): Sooyeon Lee, Leor Needleman, Julie Park, Rebecca C. Schugar, Qianjin Guo, James M. Ford, and Justin P. Annes. Functional characterization of sdhb variants clarifies hereditary pheochromocytoma and paraganglioma risk and genotype-phenotype relationships. Journal of Clinical Investigation, Nov 2025. URL: https://doi.org/10.1172/jci198165, doi:10.1172/jci198165. This article has 16 citations and is from a highest quality peer-reviewed journal.

18. (du2023structureofthe pages 5-6): Zhanqiang Du, Xiaoting Zhou, Yuezheng Lai, Jinxu Xu, Yuying Zhang, Shan Zhou, Ziyan Feng, Long Yu, Yanting Tang, Weiwei Wang, Lu Yu, Changlin Tian, Ting Ran, Hongming Chen, Luke W. Guddat, Fengjiang Liu, Yan Gao, Zihe Rao, and Hongri Gong. Structure of the human respiratory complex ii. Proceedings of the National Academy of Sciences of the United States of America, Apr 2023. URL: https://doi.org/10.1073/pnas.2216713120, doi:10.1073/pnas.2216713120. This article has 92 citations and is from a highest quality peer-reviewed journal.

19. (du2023structureofthe pages 7-7): Zhanqiang Du, Xiaoting Zhou, Yuezheng Lai, Jinxu Xu, Yuying Zhang, Shan Zhou, Ziyan Feng, Long Yu, Yanting Tang, Weiwei Wang, Lu Yu, Changlin Tian, Ting Ran, Hongming Chen, Luke W. Guddat, Fengjiang Liu, Yan Gao, Zihe Rao, and Hongri Gong. Structure of the human respiratory complex ii. Proceedings of the National Academy of Sciences of the United States of America, Apr 2023. URL: https://doi.org/10.1073/pnas.2216713120, doi:10.1073/pnas.2216713120. This article has 92 citations and is from a highest quality peer-reviewed journal.

20. (sue2022patientcarestandards pages 4-7): Carolyn M. Sue, Shanti Balasubramaniam, Drago Bratkovic, Catherine Bonifant, John Christodoulou, David Coman, Karen Crawley, Fabienne Edema‐Hildebrand, Carolyn Ellaway, Roula Ghaoui, Maina Kava, Lisa S. Kearns, Joy Lee, Christina Liang, David A. Mackey, Sean Murray, Merrilee Needham, Rocio Rius, Jacqui Russell, Nicholas J.C. Smith, Dominic Thyagarajan, and Christine Wools. Patient care standards for primary mitochondrial disease in australia: an australian adaptation of the mitochondrial medicine society recommendations. Nov 2021. URL: https://doi.org/10.1111/imj.15505, doi:10.1111/imj.15505. This article has 19 citations and is from a peer-reviewed journal.

21. (parikh2017patientcarestandards pages 7-8): Sumit Parikh, Amy Goldstein, Amel Karaa, Mary Kay Koenig, Irina Anselm, Catherine Brunel-Guitton, John Christodoulou, Bruce H Cohen, David Dimmock, Gregory M Enns, Marni J Falk, Annette Feigenbaum, Richard E Frye, Jaya Ganesh, David Griesemer, Richard Haas, Rita Horvath, Mark Korson, Michael C Kruer, Michelangelo Mancuso, Shana McCormack, Marie Josee Raboisson, Tyler Reimschisel, Ramona Salvarinova, Russell P Saneto, Fernando Scaglia, John Shoffner, Peter W Stacpoole, Carolyn M Sue, Mark Tarnopolsky, Clara Van Karnebeek, Lynne A Wolfe, Zarazuela Zolkipli Cunningham, Shamima Rahman, and Patrick F Chinnery. Patient care standards for primary mitochondrial disease: a consensus statement from the mitochondrial medicine society. Genetics in Medicine, 19:1380-1397, Dec 2017. URL: https://doi.org/10.1038/gim.2017.107, doi:10.1038/gim.2017.107. This article has 418 citations and is from a highest quality peer-reviewed journal.

22. (alston2012recessivegermlinesdha pages 5-6): Charlotte L Alston, James E Davison, Francesca Meloni, Francois H van der Westhuizen, Langping He, Hue-Tran Hornig-Do, Andrew C Peet, Paul Gissen, Paola Goffrini, Ileana Ferrero, Evangeline Wassmer, Robert McFarland, and Robert W Taylor. Recessive germline sdha and sdhb mutations causing leukodystrophy and isolated mitochondrial complex ii deficiency. Journal of Medical Genetics, 49:569-577, Sep 2012. URL: https://doi.org/10.1136/jmedgenet-2012-101146, doi:10.1136/jmedgenet-2012-101146. This article has 176 citations and is from a domain leading peer-reviewed journal.

23. (alston2012recessivegermlinesdha pages 4-5): Charlotte L Alston, James E Davison, Francesca Meloni, Francois H van der Westhuizen, Langping He, Hue-Tran Hornig-Do, Andrew C Peet, Paul Gissen, Paola Goffrini, Ileana Ferrero, Evangeline Wassmer, Robert McFarland, and Robert W Taylor. Recessive germline sdha and sdhb mutations causing leukodystrophy and isolated mitochondrial complex ii deficiency. Journal of Medical Genetics, 49:569-577, Sep 2012. URL: https://doi.org/10.1136/jmedgenet-2012-101146, doi:10.1136/jmedgenet-2012-101146. This article has 176 citations and is from a domain leading peer-reviewed journal.

24. (dona2021lossofsdhb pages 1-3): Margo Dona, Selma Waaijers, Susan Richter, Graeme Eisenhofer, Jeroen Korving, Sarah M Kamel, Jeroen Bakkers, Elena Rapizzi, Richard J Rodenburg, Jan Zethof, Marnix Gorissen, Gert Flik, Peter M T Deen, and Henri J L M Timmers. Loss of sdhb in zebrafish larvae recapitulates human paraganglioma characteristics. Endocrine-Related Cancer, 28:65-77, Jan 2021. URL: https://doi.org/10.1530/erc-20-0308, doi:10.1530/erc-20-0308. This article has 22 citations and is from a domain leading peer-reviewed journal.

25. (estebanamo2024succinatedehydrogenaseand pages 2-4): María J. Esteban-Amo, Patricia Jiménez-Cuadrado, Pablo Serrano-Lorenzo, Miguel Á. de la Fuente, and María Simarro. Succinate dehydrogenase and human disease: novel insights into a well-known enzyme. Biomedicines, 12:2050, Sep 2024. URL: https://doi.org/10.3390/biomedicines12092050, doi:10.3390/biomedicines12092050. This article has 66 citations.

26. (dona2021lossofsdhb pages 9-10): Margo Dona, Selma Waaijers, Susan Richter, Graeme Eisenhofer, Jeroen Korving, Sarah M Kamel, Jeroen Bakkers, Elena Rapizzi, Richard J Rodenburg, Jan Zethof, Marnix Gorissen, Gert Flik, Peter M T Deen, and Henri J L M Timmers. Loss of sdhb in zebrafish larvae recapitulates human paraganglioma characteristics. Endocrine-Related Cancer, 28:65-77, Jan 2021. URL: https://doi.org/10.1530/erc-20-0308, doi:10.1530/erc-20-0308. This article has 22 citations and is from a domain leading peer-reviewed journal.

27. (ardissone2015mitochondrialleukoencephalopathyand media 71890053): Anna Ardissone, Federica Invernizzi, Alessia Nasca, Isabella Moroni, Laura Farina, and Daniele Ghezzi. Mitochondrial leukoencephalopathy and complex ii deficiency associated with a recessive sdhb mutation with reduced penetrance. Molecular Genetics and Metabolism Reports, 5:51-54, Dec 2015. URL: https://doi.org/10.1016/j.ymgmr.2015.10.006, doi:10.1016/j.ymgmr.2015.10.006. This article has 33 citations.

28. (du2023structureofthe pages 1-2): Zhanqiang Du, Xiaoting Zhou, Yuezheng Lai, Jinxu Xu, Yuying Zhang, Shan Zhou, Ziyan Feng, Long Yu, Yanting Tang, Weiwei Wang, Lu Yu, Changlin Tian, Ting Ran, Hongming Chen, Luke W. Guddat, Fengjiang Liu, Yan Gao, Zihe Rao, and Hongri Gong. Structure of the human respiratory complex ii. Proceedings of the National Academy of Sciences of the United States of America, Apr 2023. URL: https://doi.org/10.1073/pnas.2216713120, doi:10.1073/pnas.2216713120. This article has 92 citations and is from a highest quality peer-reviewed journal.

29. (grønborg2016leukoencephalopathydueto pages 8-9): Sabine Grønborg, Niklas Darin, Maria J. Miranda, Bodil Damgaard, Jorge Asin Cayuela, Anders Oldfors, Gittan Kollberg, Thomas V. O. Hansen, Kirstine Ravn, Flemming Wibrand, and Elsebet Østergaard. Leukoencephalopathy due to complex ii deficiency and bi-allelic sdhb mutations: further cases and implications for genetic counselling. JIMD reports, 33:69-77, Sep 2016. URL: https://doi.org/10.1007/8904\_2016\_582, doi:10.1007/8904\_2016\_582. This article has 26 citations and is from a peer-reviewed journal.

30. (roosendaal2021imagingpatternscharacterizing pages 1-3): S.D. Roosendaal, T. van de Brug, C.A.P.F. Alves, S. Blaser, A. Vanderver, N.I. Wolf, and M.S. van der Knaap. Imaging patterns characterizing mitochondrial leukodystrophies. American Journal of Neuroradiology, 42:1334-1340, Apr 2021. URL: https://doi.org/10.3174/ajnr.a7097, doi:10.3174/ajnr.a7097. This article has 74 citations and is from a peer-reviewed journal.

31. (lin2021consolidatingbiallelicsdhd pages 1-2): Siying Lin, James Fasham, Fida’ Al-Hijawi, Nouar Qutob, Adam Gunning, Joseph S. Leslie, Lucy McGavin, Nishanka Ubeyratna, Wisam Baker, Ramez Zeid, Peter D. Turnpenny, Andrew H. Crosby, Emma L. Baple, and Reham Khalaf-Nazzal. Consolidating biallelic sdhd variants as a cause of mitochondrial complex ii deficiency. European Journal of Human Genetics, 29:1570-1576, May 2021. URL: https://doi.org/10.1038/s41431-021-00887-w, doi:10.1038/s41431-021-00887-w. This article has 17 citations and is from a domain leading peer-reviewed journal.

32. (alston2012recessivegermlinesdha pages 8-8): Charlotte L Alston, James E Davison, Francesca Meloni, Francois H van der Westhuizen, Langping He, Hue-Tran Hornig-Do, Andrew C Peet, Paul Gissen, Paola Goffrini, Ileana Ferrero, Evangeline Wassmer, Robert McFarland, and Robert W Taylor. Recessive germline sdha and sdhb mutations causing leukodystrophy and isolated mitochondrial complex ii deficiency. Journal of Medical Genetics, 49:569-577, Sep 2012. URL: https://doi.org/10.1136/jmedgenet-2012-101146, doi:10.1136/jmedgenet-2012-101146. This article has 176 citations and is from a domain leading peer-reviewed journal.

33. (sue2022patientcarestandards pages 7-11): Carolyn M. Sue, Shanti Balasubramaniam, Drago Bratkovic, Catherine Bonifant, John Christodoulou, David Coman, Karen Crawley, Fabienne Edema‐Hildebrand, Carolyn Ellaway, Roula Ghaoui, Maina Kava, Lisa S. Kearns, Joy Lee, Christina Liang, David A. Mackey, Sean Murray, Merrilee Needham, Rocio Rius, Jacqui Russell, Nicholas J.C. Smith, Dominic Thyagarajan, and Christine Wools. Patient care standards for primary mitochondrial disease in australia: an australian adaptation of the mitochondrial medicine society recommendations. Nov 2021. URL: https://doi.org/10.1111/imj.15505, doi:10.1111/imj.15505. This article has 19 citations and is from a peer-reviewed journal.

34. (sue2022patientcarestandards pages 17-21): Carolyn M. Sue, Shanti Balasubramaniam, Drago Bratkovic, Catherine Bonifant, John Christodoulou, David Coman, Karen Crawley, Fabienne Edema‐Hildebrand, Carolyn Ellaway, Roula Ghaoui, Maina Kava, Lisa S. Kearns, Joy Lee, Christina Liang, David A. Mackey, Sean Murray, Merrilee Needham, Rocio Rius, Jacqui Russell, Nicholas J.C. Smith, Dominic Thyagarajan, and Christine Wools. Patient care standards for primary mitochondrial disease in australia: an australian adaptation of the mitochondrial medicine society recommendations. Nov 2021. URL: https://doi.org/10.1111/imj.15505, doi:10.1111/imj.15505. This article has 19 citations and is from a peer-reviewed journal.

35. (NCT01694940 chunk 1): Michio Hirano, MD. North American Mitochondrial Disease Consortium Patient Registry and Biorepository (NAMDC). Columbia University. 2011. ClinicalTrials.gov Identifier: NCT01694940

36. (NCT03137355 chunk 1): Mary Kay Koenig. The International Registry for Leigh Syndrome. The University of Texas Health Science Center, Houston. 2015. ClinicalTrials.gov Identifier: NCT03137355

37. (NCT01721733 chunk 1):  Safety and Efficacy Study of EPI-743 in Children With Leigh Syndrome. PTC Therapeutics. 2012. ClinicalTrials.gov Identifier: NCT01721733

38. (NCT03747328 chunk 1):  ABI-009 (Nab-sirolimus) in Patients With Genetically-confirmed Leigh or Leigh-like Syndrome. Aadi Bioscience, Inc.. 2022. ClinicalTrials.gov Identifier: NCT03747328

39. (NCT06843811 chunk 1): Matthew Demczko. Sirolimus for Leigh Syndrome. Matthew Demczko. 2025. ClinicalTrials.gov Identifier: NCT06843811

40. (parikh2017patientcarestandards pages 10-11): Sumit Parikh, Amy Goldstein, Amel Karaa, Mary Kay Koenig, Irina Anselm, Catherine Brunel-Guitton, John Christodoulou, Bruce H Cohen, David Dimmock, Gregory M Enns, Marni J Falk, Annette Feigenbaum, Richard E Frye, Jaya Ganesh, David Griesemer, Richard Haas, Rita Horvath, Mark Korson, Michael C Kruer, Michelangelo Mancuso, Shana McCormack, Marie Josee Raboisson, Tyler Reimschisel, Ramona Salvarinova, Russell P Saneto, Fernando Scaglia, John Shoffner, Peter W Stacpoole, Carolyn M Sue, Mark Tarnopolsky, Clara Van Karnebeek, Lynne A Wolfe, Zarazuela Zolkipli Cunningham, Shamima Rahman, and Patrick F Chinnery. Patient care standards for primary mitochondrial disease: a consensus statement from the mitochondrial medicine society. Genetics in Medicine, 19:1380-1397, Dec 2017. URL: https://doi.org/10.1038/gim.2017.107, doi:10.1038/gim.2017.107. This article has 418 citations and is from a highest quality peer-reviewed journal.

41. (amar2021internationalconsensuson pages 3-4): Laurence Amar, Karel Pacak, Olivier Steichen, Scott A. Akker, Simon J. B. Aylwin, Eric Baudin, Alexandre Buffet, Nelly Burnichon, Roderick J. Clifton-Bligh, Patricia L. M. Dahia, Martin Fassnacht, Ashley B. Grossman, Philippe Herman, Rodney J. Hicks, Andrzej Januszewicz, Camilo Jimenez, Henricus P. M. Kunst, Dylan Lewis, Massimo Mannelli, Mitsuhide Naruse, Mercedes Robledo, David Taïeb, David R. Taylor, Henri J. L. M. Timmers, Giorgio Treglia, Nicola Tufton, William F. Young, Jacques W. M. Lenders, Anne-Paule Gimenez-Roqueplo, and Charlotte Lussey-Lepoutre. International consensus on initial screening and follow-up of asymptomatic sdhx mutation carriers. Nature Reviews. Endocrinology, 17:435-444, May 2021. URL: https://doi.org/10.1038/s41574-021-00492-3, doi:10.1038/s41574-021-00492-3. This article has 236 citations.

42. (davidoff2022surveillanceimprovesoutcomes pages 1-2): Dahlia F Davidoff, Diana E Benn, Michael Field, Ashley Crook, Bruce G Robinson, Katherine Tucker, Richard De Abreu Lourenco, John R Burgess, and Roderick J Clifton-Bligh. Surveillance improves outcomes for carriers of sdhb pathogenic variants: a multicenter study. The Journal of Clinical Endocrinology and Metabolism, 107:e1907-e1916, Jan 2022. URL: https://doi.org/10.1210/clinem/dgac019, doi:10.1210/clinem/dgac019. This article has 43 citations.

43. (alston2012recessivegermlinesdha pages 6-7): Charlotte L Alston, James E Davison, Francesca Meloni, Francois H van der Westhuizen, Langping He, Hue-Tran Hornig-Do, Andrew C Peet, Paul Gissen, Paola Goffrini, Ileana Ferrero, Evangeline Wassmer, Robert McFarland, and Robert W Taylor. Recessive germline sdha and sdhb mutations causing leukodystrophy and isolated mitochondrial complex ii deficiency. Journal of Medical Genetics, 49:569-577, Sep 2012. URL: https://doi.org/10.1136/jmedgenet-2012-101146, doi:10.1136/jmedgenet-2012-101146. This article has 176 citations and is from a domain leading peer-reviewed journal.

44. (dona2021lossofsdhb pages 7-9): Margo Dona, Selma Waaijers, Susan Richter, Graeme Eisenhofer, Jeroen Korving, Sarah M Kamel, Jeroen Bakkers, Elena Rapizzi, Richard J Rodenburg, Jan Zethof, Marnix Gorissen, Gert Flik, Peter M T Deen, and Henri J L M Timmers. Loss of sdhb in zebrafish larvae recapitulates human paraganglioma characteristics. Endocrine-Related Cancer, 28:65-77, Jan 2021. URL: https://doi.org/10.1530/erc-20-0308, doi:10.1530/erc-20-0308. This article has 22 citations and is from a domain leading peer-reviewed journal.

45. (miltenburg2024characterisationofan pages 1-2): Jasmijn B. Miltenburg, Marnix Gorissen, Inge van Outersterp, Iris Versteeg, Alex Nowak, Richard J. Rodenburg, Antonius E. van Herwaarden, Andre J. Olthaar, Benno Kusters, Catleen Conrad, Henri J. L. M. Timmers, and Margo Dona. Characterisation of an adult zebrafish model for sdhb-associated phaeochromocytomas and paragangliomas. International Journal of Molecular Sciences, 25:7262, Jul 2024. URL: https://doi.org/10.3390/ijms25137262, doi:10.3390/ijms25137262. This article has 5 citations.

## Artifacts

![## Context ID: pqac-00000024 The requested Figure 1, featuring brain MRI scans from two siblings with homozygous SDHB mutations, is shown. Panel A displays the ](Mitochondrial_Complex_II_Deficiency_Nuclear_Type_4-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 17 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 4 |
| Unverifiable | 0 |
| References weighed for topical relevance | 13 |
| On topic | 6 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1007/8904_2016_582` (13 mentions) - Identifier did not resolve to a record
- `DOI:10.22037/ijcn.v19i1.35156` (7 mentions) - Identifier did not resolve to a record
- `DOI:10.1530/ec-21-0602` (3 mentions) - Identifier did not resolve to a record
- `DOI:10.1038/s41431-021-00887-w` (3 mentions) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 2 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 1 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:619224` (2 mentions)

1 of 2 terms resolved to a current term; the rest could not be looked up either way.