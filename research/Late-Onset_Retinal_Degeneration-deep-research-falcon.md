---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-12-12T09:03:00.387529'
end_time: '2026-12-12T09:13:23.084148'
duration_seconds: 622.7
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Late-Onset Retinal Degeneration
  mondo_id: MONDO:0011579
  category: Mendelian
  causal_genes: C1QTNF5
  omim_id: OMIM:605670
  synonyms: LORD; autosomal dominant late-onset retinal degeneration
provider_config:
  trajectory_id: f742d288-64dd-4b37-aca2-4c4426f4a484
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
provider_job_id: f742d288-64dd-4b37-aca2-4c4426f4a484
trajectory_id: f742d288-64dd-4b37-aca2-4c4426f4a484
answer_status: successful
citation_count: 80
reference_validation:
  total_references: 20
  verified: 20
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 20
  on_topic: 7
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
artifact_count: 2
artifact_sources:
  edison_answer_artifacts: 1
  edison_message_content: 1
artifacts:
- filename: artifact-00.md
  path: Late-Onset_Retinal_Degeneration-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: image-1.png
  path: Late-Onset_Retinal_Degeneration-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000028 Figure 2 provides the requested graphs
    illustrating age- and retinal-location-specific photoreceptor loss and sub-RPE
    deposits in L'
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Late-Onset Retinal Degeneration
- **MONDO ID:** MONDO:0011579 (if available)
- **Causal gene(s):** C1QTNF5
- **OMIM:** OMIM:605670
- **Synonyms:** LORD; autosomal dominant late-onset retinal degeneration
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Late-Onset Retinal Degeneration** covering all of the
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

# Disease-characteristics report: C1QTNF5-associated late-onset retinal degeneration

**Late-onset retinal degeneration (L-ORD, also LORD)** is a rare, predominantly ocular, autosomal-dominant Mendelian disorder caused by heterozygous pathogenic variants in **C1QTNF5** (also called **CTRP5**). Dysfunction begins chiefly at the retinal pigment epithelium (RPE) and its interface with Bruch’s membrane; impaired dark adaptation and night vision precede progressive bilateral retinal atrophy and, eventually, central and peripheral visual loss. This report specifically concerns **MONDO:0011579 (late-onset retinal degeneration)** and disease **OMIM 605670**, not a similarly named retinal disorder caused by another gene. The **C1QTNF5 gene** has a separate OMIM entry, **608752**. (cheloni2024longitudinalchangesof pages 1-2, jeffery2024macularneovascularizationin pages 1-2, soumplis2013phenotypicfindingsin pages 1-3)

**Evidence scope.** The clinical estimates below come from affected people or their medical records; the molecular evidence also includes patient-derived cells, engineered cells and mice. They are *not* population-wide frequencies or an individual patient’s EHR entry. Primary 2023 studies are particularly informative; an article sometimes indexed under a 2024 institutional repository record was actually published in **December 2023**. Identifiers and ontology mappings that could not be independently verified are deliberately not supplied. (li2023treatmentstrategywith pages 1-2, cheloni2024longitudinalchangesof pages 1-2)

## 1. Disease information and identifiers

Reported names include *late-onset retinal degeneration*, *L-ORD*, *LORD*, *late-onset retinal macular degeneration* or *L-ORMD*, *C1QTNF5 retinopathy*, and historically *autosomal dominant hemorrhagic macular dystrophy*. The disease is distinguished from age-related macular degeneration (AMD) by its Mendelian inheritance, often widespread extramacular involvement, prominent dark-adaptation deficit and sometimes long anterior lens zonules. Relevant confirmed identifiers are **MONDO:0011579 (late-onset retinal degeneration)**, as specified for this entry, and **OMIM 605670** for disease; **OMIM 608752** identifies the gene. A disease-specific Orphanet number, MeSH descriptor and ICD-10/ICD-11 subcode were **not verified** from retrieved authoritative material; an unspecified generic retinal-dystrophy code should not be substituted. (shu2006diseasemechanismsin pages 1-2, li2023treatmentstrategywith pages 1-2, cheloni2024longitudinalchangesof pages 1-2, jeffery2024macularneovascularizationin pages 1-2)

## 2. Etiology: causal, risk and protective factors

**Established causal factor:** a constitutional heterozygous pathogenic **C1QTNF5** variant. The classic founder substitution is **c.489C>G, p.(Ser163Arg)**; a distinct nucleotide substitution, **c.489C>A**, also yields p.(Ser163Arg). Other reported L-ORD-associated missense changes include **p.(Pro186Ser), p.(Pro188Thr), p.(Pro188Leu), p.(Ser190Trp)** and **p.(Gly216Cys)**. Variant-specific presentation differs; the C1QTNF5 **p.(Gln180Glu)** gyrate-atrophy-like choroidal dystrophy must not automatically be coded as the canonical L-ORD phenotype. (stanton2017novelpathogenicmutations pages 3-4, li2023treatmentstrategywith pages 1-2, oncel2023extensivetemporalsubretinal pages 1-3, stanton2026extendingthegenotypes pages 1-2)

**Risk:** having an affected parent or the pathogenic allele is the decisive known risk factor; age changes *when* an inherited genotype becomes clinically evident. The p.(Ser163Arg) founder has been traced to southeast Scotland and families elsewhere in Britain and North America. Neither a validated environmental trigger, a replicated human modifier gene nor a clinically established genetic or lifestyle *protective* factor emerged from the disease-specific evidence. Smoking, diet, exercise and alcohol should **not** be annotated as established L-ORD causes or preventives by importing evidence from AMD. Likewise, no demonstrated L-ORD-specific gene–environment interaction or infectious cause was identified. Mouse genetic background changes penetrance of experimental phenotypes, but this is not proof of a human modifier. (li2023treatmentstrategywith pages 1-2, shu2011characterisationofa pages 3-4, lando2022lateonsetretinaldegeneration pages 6-8)

## 3. Phenotypes and effects on daily life

The frequencies below are **within small, selected series**, not population prevalence; absent reporting must not be interpreted as absence of a feature. Suggested phenotype concepts are given in words because specific HPO identifiers were not independently verified. (lando2023anteriorsegmentphenotypic pages 1-3, lando2023anteriorsegmentphenotypic pages 3-4, soumplis2013phenotypicfindingsin pages 1-3)

| Phenotype; suggested HPO concept | Type, timing, course and severity | Documented frequency or functional effect |
|---|---|---|
| Delayed dark adaptation; **abnormal dark adaptation** | Functional abnormality, sometimes detectable while the fundus and visual acuity remain normal; becomes symptomatic in mid-adulthood. | Impairs transitions into dim lighting; measured sensitivity losses can precede structural photoreceptor loss by **more than a decade**. No generalizable frequency available. (li2023treatmentstrategywith pages 1-2, lando2022lateonsetretinaldegeneration pages 15-17) |
| Nyctalopia; **night blindness** | Symptom, typically in the 40s–50s, progressive. | **4/4** affected participants reported presentation in their 50s in one series; night-time mobility becomes difficult. This fraction is not a population estimate. (soumplis2013phenotypicfindingsin pages 1-3) |
| Long anterior zonular insertions; **abnormal lens zonules** | Anterior-segment sign that may precede fundus symptoms; variable by genotype. | **3/4** in one case series; **12 eyes of six selected p.(Ser163Arg) patients** had a median **160** identifiable long zonules/eye, range **11–372**. Selection on visible zonules prevents estimating frequency from the latter study. (lando2023anteriorsegmentphenotypic pages 1-3, lando2023anteriorsegmentphenotypic pages 3-4, soumplis2013phenotypicfindingsin pages 1-3) |
| Peripupillary iris atrophy/transillumination; **iris atrophy** | Clinical sign; may add glare or photophobia. | **3/4** affected people in one series; defects in **11/12 eyes** of a selected six-person anterior-segment study. (lando2023anteriorsegmentphenotypic pages 3-4, soumplis2013phenotypicfindingsin pages 1-3) |
| Sub-RPE deposits and subretinal drusenoid deposits; **retinal deposits** | OCT/fundus sign, often early and progressive; RPE–Bruch membrane separation can follow. | Sub-RPE deposits were already detectable in the youngest members of a 25-person p.(Ser163Arg) cohort, including eyes without other detectable structural or functional abnormalities; by modeled critical age, thickness reached **25 μm extrafoveally** and **19 μm foveally**. (li2023treatmentstrategywith pages 1-2) |
| RPE/outer-retinal or chorioretinal atrophy; **retinal atrophy** | Imaging/pathology sign, generally later, progressive, often scalloped and initially temporal; photoreceptor loss follows. | A 16-person retrospective cohort documented accelerating autofluorescence-defined atrophy and ellipsoid-zone loss after approximately age 50. A 2023 OCT case series documented outer-retinal corrugations in **13 eyes of nine patients**, but its design does not establish their frequency in all L-ORD. (cheloni2024longitudinalchangesof pages 1-2, duncan2023outerretinalcorrugations pages 1-2) |
| Field loss, reduced acuity and central scotoma; **visual field defect**, **decreased visual acuity** | Symptoms/functional signs, progressive and sometimes severe after foveal involvement. | **Three of four** patients developed central loss in their 60s in one series. Loss affects reading, driving and independent travel; validated disease-specific EQ-5D/SF-36 estimates were not identified. (soumplis2013phenotypicfindingsin pages 1-3, lando2022lateonsetretinaldegeneration pages 8-9) |
| Choroidal/macular neovascularization; **choroidal neovascularization** | Complication in a subset, often late, potentially causing abrupt distortion or hemorrhage. | A reliable L-ORD-wide percentage was not found; sudden new central symptoms warrant prompt retinal assessment. (chavali2011actrp5gene pages 1-2, lando2022lateonsetretinaldegeneration pages 4-5) |

The 2013 case-series abstract states: **“All four patients presented in their 50s with nyctalopia and developed central visual loss in their 60s.”** Its detailed results clarify that **three**, rather than all four, developed additional central visual loss; the internal discrepancy is a reason not to turn the abstract statement into a four-of-four frequency. (soumplis2013phenotypicfindingsin pages 1-3)

## 4. Genetic and molecular information

**Causal gene:** C1QTNF5, chromosome **11q23.3**, encodes a secreted collagen-like C1q/TNF-family protein with a globular C-terminal domain that helps assemble trimers and larger multimers. The C1QTNF5 and neighboring **MFRP** genes can be expressed from a bicistronic transcript; **MFRP-associated recessive retinal disease is a different diagnosis**, not evidence that MFRP variants cause the specific dominant entry considered here. The verified disease and gene OMIM numbers are **605670** and **608752**, respectively; an HGNC numeric identifier was not verified and is not supplied. (shu2006diseasemechanismsin pages 1-2, jeffery2024macularneovascularizationin pages 1-2, chekuri2019late‐onsetretinaldegeneration pages 1-2)

The recurrent p.(Ser163Arg) substitution and the other variants above are **germline missense** changes in affected families, not reported acquired retinal tumor mutations. Segregation and functional evidence support pathogenicity of the established L-ORD alleles, but **variant classification is allele- and transcript-specific**: a candidate change must undergo current ACMG/AMP and ClinVar review rather than inherit a gene-level designation. In particular, **c.538C>G, p.(Gln180Glu)** is associated with a different, chiefly peripheral gyrate-atrophy-like pattern; a 2026 study additionally described a de novo **c.548G>A, p.(Gly183Glu)**, classified *likely pathogenic* for noncanonical retinal disease and absent from population databases. This 2026 expansion does **not** retroactively establish those alleles as causes of classic p.(Ser163Arg)-type L-ORD. Reliable numerical gnomAD frequencies, inherited structural rearrangements, germline mosaicism and disease-specific epigenetic changes were not established by the retrieved studies. (stanton2017novelpathogenicmutations pages 3-4, stanton2026extendingthegenotypes pages 8-11, li2023treatmentstrategywith pages 1-2, stanton2026extendingthegenotypes pages 1-2)

For the inherited missense alleles studied in RPE cells, co-expression can destabilize wild-type C1QTNF5, supporting a **dominant-negative** component. A knockout mouse also develops RPE disease, showing that **loss of normal protein function can contribute**; these observations are complementary, not proof that every human variant acts through a single mechanism. The 2017 original-study abstract states: **“all appear to destabilise the wildtype protein in co-transfection experiments.”** (stanton2017novelpathogenicmutations pages 1-3, borooah2023anovelmouse pages 1-4)

## 5. Environmental information

No toxin, radiation, occupational exposure, pollution, particular diet or infectious agent has been established as the primary cause or reproducible clinical modifier of **C1QTNF5-associated** L-ORD. Normal aging is relevant to its delayed expression, not a substitute for the pathogenic genotype. Retinal light exposure, lipid stress and feeding photoreceptor outer segments are experimental conditions or plausible biological stresses, **not verified human exposure risks**. No zoonotic or person-to-person transmission applies to a germline disorder. (li2023treatmentstrategywith pages 1-2, miyagishima2021ampkmodulationameliorates pages 1-2, chavali2011actrp5gene pages 1-2)

## 6. Mechanism and pathophysiology

**Ordered causal chain; branches indicate mechanistic alternatives rather than a proven universal sequence:**

1. **Inherited heterozygous pathogenic C1QTNF5 missense variation leads to** altered C1QTNF5 folding, assembly, secretion or tissue localization in RPE; the exact combination **depends on the allele**. (shu2006diseasemechanismsin pages 1-2, stanton2017novelpathogenicmutations pages 1-3, xu2023distinctphenotypicconsequences pages 1-2)
2. **Branch A—intracellular:** misfolded p.(Ser163Arg) protein **leads to** endoplasmic-reticulum retention and proteasomal turnover, **resulting in** reduced normal extracellular protein; whether intracellular stress itself is an obligatory cause of human visual loss remains **inferred**. (shu2006diseasemechanismsin pages 1-2, shu2006diseasemechanismsin pages 2-3)
3. **Branch B—extracellular matrix:** aberrant secretion or basolateral misrouting, combined in some models with resistance of mutant C1QTNF5 to HTRA1 cleavage, **leads to** altered RPE–Bruch membrane matrix homeostasis and sub-RPE deposits. AAV-expressed p.(Ser163Arg) produces conspicuous basal deposits in mice, whereas p.(Pro188Thr) and p.(Gly216Cys) chiefly affect the apical RPE–photoreceptor interface in the same experimental comparison. **The complete causal linkage in untreated human eyes remains inferred.** (xu2023distinctphenotypicconsequences pages 1-2, xu2023distinctphenotypicconsequences pages 2-3, chekuri2019late‐onsetretinaldegeneration pages 1-2)
4. **Branch C—metabolic:** reduced or abnormal C1QTNF5 interaction with ADIPOR1 **leads to** dysregulated, sustained AMPK signaling in patient-derived RPE, **resulting in** impaired energy sensing, lipid handling, mitochondrial respiration and ATP production, reduced neuroprotectin D1 production and altered VEGF secretion. The receptor-binding prediction and extension of culture findings to human retinal progression are **inferences**. (miyagishima2021ampkmodulationameliorates pages 1-2, miyagishima2021ampkmodulationameliorates pages 7-8, miyagishima2021ampkmodulationameliorates pages 9-12)
5. These RPE and extracellular changes **lead to** photoreceptor-support deficits, early rod-mediated sensitivity loss and slower dark adaptation; the proposition that **each specific deposit directly causes** adjacent neuronal loss is **inferred**, although human imaging shows functional impairment well before measurable cell loss. (li2023treatmentstrategywith pages 1-2, li2023treatmentstrategywith pages 11-12, miyagishima2021ampkmodulationameliorates pages 1-2)
6. Progressive RPE, photoreceptor and choriocapillaris injury **results in** enlarging bilateral atrophy, field deficits and central visual loss; a **secondary branch** can **result in** macular neovascularization, hemorrhage and scarring. (cheloni2024longitudinalchangesof pages 1-2, lando2022lateonsetretinaldegeneration pages 8-9, soumplis2013phenotypicfindingsin pages 1-3)

**Evidence behind the branches.** Shu and colleagues’ 2006 original-study abstract reports: **“wild-type C1QTNF5 is secreted, whereas mutant C1QTNF5 is misfolded and retained within the endoplasmic reticulum (ER).”** They demonstrated MFRP binding by yeast two-hybrid, pull-down and co-immunoprecipitation, but this does **not** establish a specific Wnt cascade as the causal pathway. Chekuri and colleagues found that C1QTNF5 binds HTRA1 and acts as an HTRA1 substrate, whereas p.(Ser163Arg) resists cleavage; mouse Bruch membrane–choroid accumulated both proteins and other extracellular-matrix substrates. They cautioned that in-vivo HTRA1 activity had not been definitively quantified. (shu2006diseasemechanismsin pages 1-2, chekuri2019late‐onsetretinaldegeneration pages 11-12, chekuri2019late‐onsetretinaldegeneration pages 1-2)

In patient-derived iPSC-RPE, metformin or augmentation with wild-type C1QTNF5 improved several disease-associated cellular readouts, supporting **experimental** ADIPOR1–AMPK and lipid-metabolism involvement, not demonstrating patient benefit. Reported neuroprotectin D1 output was approximately **tenfold lower** in patient-derived than comparator RPE in the cited assay. There is no well-established L-ORD-specific MAPK, mTOR, PI3K–AKT, classical complement activation, autoimmune, histone-modification or methylation causal cascade; the protein’s **C1q-like structural name alone does not establish complement activation**. Disease-specific single-cell or spatial transcriptomic maps, validated patient-fluid proteomic/metabolomic signatures, and a clinically diagnostic multi-omics panel were not found. (miyagishima2021ampkmodulationameliorates pages 1-2, miyagishima2021ampkmodulationameliorates pages 7-8, miyagishima2021ampkmodulationameliorates pages 8-9, miyagishima2021ampkmodulationameliorates pages 9-12)

**Annotation concepts:** protein folding, protein secretion, extracellular-matrix organization, cellular lipid metabolism, cellular response to energy status, visual perception and photoreceptor maintenance are candidate **GO biological-process searches**; endoplasmic reticulum, extracellular region, RPE apical/basal membrane and mitochondrion are candidate **GO cellular-component searches**. RPE cell, rod photoreceptor, cone photoreceptor and choroidal endothelial cell are candidate **CL searches**. These are *concept suggestions*, **not assigned CURIEs**: corresponding GO/CL accession numbers and official labels were not independently verified. (shu2006diseasemechanismsin pages 1-2, xu2023distinctphenotypicconsequences pages 2-3, miyagishima2021ampkmodulationameliorates pages 1-2)

## 7. Anatomical structures affected

The **eye**, particularly the **bilateral RPE–Bruch membrane–outer retina complex**, is primary. Involvement can extend from temporal paramacular retina toward foveal and wider retinal regions; the **rods and cones**, inner choroid/choriocapillaris, ciliary epithelium, iris and anterior lens zonules are relevant. Deposits sit chiefly *beneath the RPE*; some subretinal drusenoid material sits at a different interface, so these imaging features should not be conflated. Intracellular localization includes the **endoplasmic reticulum** for misfolded protein; abnormal basolateral extracellular localization is shown particularly in an AAV mouse model, and mitochondrial dysfunction in patient-derived RPE. Findings tend to be **bilateral and substantially symmetric**, although early asymmetry occurs. There is no established primary systemic organ disease or reliable unilateral form. Candidate **UBERON** structures are retina, retinal pigment epithelium, choroid, ciliary body, iris and lens zonule; no unverified UBERON, CL or GO numerical accessions are assigned. (li2023treatmentstrategywith pages 1-2, lando2023anteriorsegmentphenotypic pages 3-4, xu2023distinctphenotypicconsequences pages 2-3, lando2022lateonsetretinaldegeneration pages 8-9)

## 8. Temporal development and recent quantitative natural history

The onset is **insidious and age-dependent**, generally with early-adult or middle-age subclinical changes, symptomatic dark-adaptation impairment and nyctalopia during roughly ages **40–60**, and later diffuse atrophy and loss of central acuity. A useful *descriptive*, not universally validated, sequence is: **early** long zonules/sub-RPE deposits with preserved acuity; **intermediate** night blindness, drusenoid changes and temporal outer-retinal dysfunction; **advanced** scalloped RPE/outer-retinal atrophy and field loss; **late complications** foveal atrophy, possible neovascularization and severe vision impairment. The course is chronic and progressive, without a demonstrated spontaneous retinal-atrophy remission. Variant-specific trajectories can differ. (cheloni2024longitudinalchangesof pages 1-2, cheloni2024longitudinalchangesof pages 2-4, lando2022lateonsetretinaldegeneration pages 8-9)

**December 2023, Li et al., human observational study:** **25** p.(Ser163Arg) carriers, ages **33–77** (median **59**), were mapped with widefield OCT and chromatic perimetry. The model estimated onset of photoreceptor loss at **48 years** in temporal paramacular retina versus **74 years** in inferior midperipheral retina; sensitivity impairment appeared **over a decade before** outer-segment shortening and photoreceptor loss. These are modeled location-specific *critical ages*, **not** universal ages of diagnosis or prospective individual-patient forecasts. Figure 2 visually shows the regional structure-and-deposit profiles. Despite its title about a “treatment strategy with gene editing,” **this paper did not administer gene editing to people or mice**. (li2023treatmentstrategywith pages 1-2, li2023treatmentstrategywith media 0ea09f1e)

**December 2023, Cheloni et al., retrospective longitudinal study:** **16 patients**, median baseline age **62.3 years** and median observation **5.1 years**, exhibited estimated atrophy-area and ellipsoid-zone-width inflections at **53.9** and **50.8 years**, respectively, with normalized change **4.3–4.5%/year** thereafter. Retinal-thickness parameters changed approximately **1.6–2.5%/year** later; acuity loss accelerated near **70 years**. The article is *Translational Vision Science & Technology* **2023;12(12):14**, DOI **[10.1167/tvst.12.12.14](https://doi.org/10.1167/tvst.12.12.14)**; the separately indexed [2024 repository item](https://doi.org/10.25418/crick.24925761) is **not an additional 2024 study**. (cheloni2024longitudinalchangesof pages 1-2, cheloni2024longitudinalchangesof pages 4-6)

The **potential intervention window** is the area with residual photoreceptors but impaired function, before fixed neuronal loss. This is a trial-design inference, not a demonstrated successful therapeutic window in patients. (li2023treatmentstrategywith pages 11-12, li2023treatmentstrategywith pages 10-11)

## 9. Inheritance and population

Inheritance is **autosomal dominant**, with strong reported penetrance **by later adult age**, variable age of expression and intrafamilial phenotypic differences. A person with a pathogenic heterozygous allele can transmit it to each child with a **50% Mendelian probability**; this is transmission risk, not a 50% chance that a carrier has current symptoms. Founder p.(Ser163Arg) contributes substantially to reported families, particularly in populations linked historically to southeast Scotland. **Over 100** molecularly or clinically identified individuals had been mentioned in the literature/review as of 2022, but repeat reporting within pedigrees, referral bias and AMD misdiagnosis preclude deriving **population prevalence, incidence or carrier frequency** from that number. No reliable L-ORD-specific births/year, deaths/year, male:female population ratio, ethnic prevalence gradient, genetic anticipation or relevant consanguinity estimate was identified. Six-patient anterior-segment and 16-patient natural-history cohorts must not be used for population inference. (li2023treatmentstrategywith pages 1-2, lando2023anteriorsegmentphenotypic pages 1-3, lando2022lateonsetretinaldegeneration pages 6-8, stanton2026extendingthegenotypes pages 1-2)

## 10. Diagnosis and differential diagnosis

**Clinical work-up:** document multigenerational history, timing of night-vision symptoms, central and peripheral function and bilateral ocular findings. Slit-lamp/retroillumination can reveal long anterior zonules and peripupillary iris transillumination; color and widefield imaging identify temporal or midperipheral deposits and scalloped atrophy. **Fundus autofluorescence (FAF)** quantifies atrophic area; **spectral-domain OCT** assesses sub-RPE/subretinal deposits, RPE–Bruch separation, ellipsoid-zone width and outer-retinal thickness. **OCT angiography**, with retinal examination as appropriate, investigates suspected neovascularization. **Dark adaptometry**, chromatic/kinetic perimetry, microperimetry and full-field/pattern electroretinography characterize early rod-dominant and later cone/macular dysfunction. These are ocular biomarkers; there is no established diagnostic serum enzyme or metabolite test. Histopathology is usually **not** needed for diagnosis: donor eyes show unusually thick sub-RPE material and photoreceptor/RPE degeneration. (cheloni2024longitudinalchangesof pages 1-2, li2023treatmentstrategywith pages 1-2, lando2023anteriorsegmentphenotypic pages 3-4, chavali2011actrp5gene pages 1-2, soumplis2013phenotypicfindingsin pages 1-3)

**Confirmatory testing:** sequence **C1QTNF5**, including the relevant coding region and transcript, either as a single gene when a characteristic familial allele is known or within a comprehensive **inherited-retinal-disease gene panel** when the phenotype is ambiguous. Confirm candidate variants, evaluate segregation and apply current allele-level pathogenicity criteria. Exome/genome sequencing can help after an unresolved panel or when the phenotype suggests another disorder; a published six-family WES series reclassified one initially diagnosed dominant-retinitis-pigmentosa family after detecting **C1QTNF5 p.(Ser163Arg)**. Routine karyotype, FISH, mitochondrial sequencing, repeat-expansion testing, liquid biopsy and generic metabolomics have **no established routine role** for uncomplicated C1QTNF5-L-ORD; copy-number/structural-variant testing is considered only if the broader phenotype or unresolved sequencing warrants it. (li2023treatmentstrategywith pages 1-2, lando2022lateonsetretinaldegeneration pages 1-3, soumplis2013phenotypicfindingsin pages 1-3)

**Differential:** AMD, **EFEMP1-associated** Doyne honeycomb retinal dystrophy, **TIMP3-associated** Sorsby fundus dystrophy, retinitis pigmentosa, choroideremia and atypical chorioretinal atrophies. Distinguishing evidence includes family segregation, marked extramacular or temporal involvement, dark-adaptation abnormalities, anterior zonules and a pathogenic **C1QTNF5** result—not drusen alone. A peripheral, foveal-sparing **p.(Gln180Glu)** phenotype should be recorded separately from classic L-ORD. No disease-specific formal diagnostic point-score or population/newborn screening program was established. (stanton2026extendingthegenotypes pages 8-11, duncan2023outerretinalcorrugations pages 1-2, jeffery2024macularneovascularizationin pages 1-2, soumplis2013phenotypicfindingsin pages 1-3)

## 11. Outcome and prognosis

The major burden is progressive **visual disability**, not an established reduction in overall survival. Atrophy often expands toward the fovea; night vision and field loss can long predate decreased chart acuity. In one 2017 affected family, a patient progressed to complete blindness by age **72**, illustrating potential severity but **not** a population risk estimate. A separate review summarized a small prospective series with mean atrophy enlargement **2.67 mm²/year** and square-rooted rate approximately **0.57 mm/year**; measurement method, genotype and cohort must accompany any imported value. FAF atrophy and OCT ellipsoid-zone width are emerging *monitoring/prognostic candidates*, not validated individual-level prediction tools. Choroidal neovascularization and cataract can add potentially treatable visual impairment. Disease-specific mortality, life expectancy, standardized vision-related quality-of-life scores, long-term recovery probabilities and externally validated prognostic models were not available. (stanton2017novelpathogenicmutations pages 3-4, lando2022lateonsetretinaldegeneration pages 12-14, cheloni2024longitudinalchangesof pages 1-2, lando2022lateonsetretinaldegeneration pages 8-9)

## 12. Treatment and real-world implementation

**No established therapy reverses the underlying C1QTNF5 retinal degeneration.** Current care emphasizes genetically confirmed diagnosis, periodic retinal structure/function monitoring, low-vision services and prompt evaluation of sudden central distortion or hemorrhage. **Intravitreal anti-VEGF** can be considered for **documented active neovascularization**, not for prophylaxis against the Mendelian disease: a published L-ORD case received **three monthly ranibizumab injections** with a reported favorable response, and an aflibercept-treated case has been published. These are case reports, **not L-ORD-specific response-rate trials**; retinal imaging and acuity guide follow-up. Cataract management follows clinical need, while rehabilitation, lighting adaptations and mobility/reading aids address vision-related function. (lando2022lateonsetretinaldegeneration pages 8-9, lando2022lateonsetretinaldegeneration pages 4-5, lando2022lateonsetretinaldegeneration pages 20-21, fernandez2025lateonsetretinaldegeneration pages 6-8)

**Investigational treatments:** patient-derived RPE experiments support wild-type C1QTNF5 augmentation and AMPK modulation with **metformin**, but **neither has proven patient-level efficacy**. High-dose **vitamin A** produced inconsistent results in small uncontrolled patient observations; benefits were often limited to adaptation measurements or subjective reporting, so it is **not an established disease-modifying or protective prescription**. Mutant-allele suppression/correction and prime-editing are strategies motivated by dominant-negative behavior and a mutant-specific PAM for c.489C>G. The **December 2023 Li et al. study selected patient ages, retinal regions and endpoints for hypothetical editing**, rather than reporting a treated cohort. A search of ClinicalTrials.gov results did not establish a registered **C1QTNF5-L-ORD-specific therapeutic trial or efficacy estimate**; trials for other inherited retinal diseases should not be attributed to L-ORD. No verified, disease-specific **NCIT clinical-intervention CURIEs** were retrieved, so no codes are assigned. (li2023treatmentstrategywith pages 1-2, miyagishima2021ampkmodulationameliorates pages 1-2, miyagishima2021ampkmodulationameliorates pages 8-9, lando2022lateonsetretinaldegeneration pages 4-5)

## 13. Prevention and counseling

**Primary prevention of an inherited allele** is not possible through vaccination, infection control, toxin avoidance or a proven diet. Genetic counseling, parental testing when appropriate and reproductive options—including prenatal or preimplantation testing where requested and locally available—can address **transmission**, not erase disease in an existing carrier. **Secondary prevention of avoidable disability** is targeted family cascade testing and ophthalmic assessment of at-risk adult relatives, potentially including dark-adaptation testing and multimodal imaging before acuity declines. **Tertiary prevention** is monitoring for and treating neovascular complications, managing cataract when indicated and providing low-vision rehabilitation. No validated L-ORD prophylactic medication, population screening schedule or preventive environmental intervention was identified. (li2023treatmentstrategywith pages 1-2, duncan2023outerretinalcorrugations pages 1-2, lando2022lateonsetretinaldegeneration pages 8-9, lando2022lateonsetretinaldegeneration pages 4-5)

## 14. Other species and naturally occurring disease

The human disease is established through patients with **C1QTNF5** variants; mice carry the ortholog **C1qtnf5** and are used as deliberately engineered models. The retrieved evidence did **not** identify a verified spontaneous C1QTNF5-L-ORD syndrome in a companion-animal breed or wildlife population. Consequently, breed/VBO annotations, veterinary prevalence, cross-species natural transmission and zoonotic potential are **not applicable or not established**. Exact **NCBITaxon** identifiers and mouse ortholog NCBI Gene ID were not independently checked and should not be guessed. The high reported human–mouse protein similarity supports comparative work but does not guarantee faithful retinal phenotypes. (borooah2023anovelmouse pages 1-4, shu2011characterisationofa pages 1-2)

## 15. Model organisms, platforms and limitations

**Mouse p.(Ser163Arg) knock-in:** one 2011 model reproduced slower rod-b-wave recovery, autofluorescent spots, RPE/Bruch abnormalities, deposits and photoreceptor injury. An independently generated 2011 knock-in model, however, found **no significant phenotype through two years** in heterozygotes or homozygotes. Different genetic backgrounds and targeting designs are possible explanations, **not a resolved human modifier mechanism**. The phenotype-positive models primarily recapitulate early disease, rather than uniformly reproducing decades of severe human macular atrophy. (shu2011characterisationofa pages 3-4, chavali2011actrp5gene pages 1-2, shu2011characterisationofa pages 1-2)

**2023 homozygous C1qtnf5 knockout:** histology showed RPE vacuolization/thinning by **six months**, sub-RPE basal-laminar deposits from **11 months**, and increased autofluorescent spots at approximately **19 months** (**P < 0.0001**). This supports a normal protein requirement but does **not** recreate the heterozygous variant’s exact molecular mechanism. **2023 AAV-expression mouse models:** p.(Ser163Arg) was preferentially misrouted toward the basal RPE and generated pronounced deposits; p.(Pro188Thr) and p.(Gly216Cys) affected the RPE–photoreceptor interface differently, emphasizing allele-dependent pathology. The AAV model tests expression under artificial vector delivery, not spontaneous disease in another species. (borooah2023anovelmouse pages 1-4, xu2023distinctphenotypicconsequences pages 1-2, xu2023distinctphenotypicconsequences pages 2-3)

**Human cellular systems:** patient-derived iPSC-RPE permits secretion, phagocytosis, energy-metabolism and pharmacologic-rescue assays; a characterized **UCLi023-A** iPSC line was generated in **2023** from a 61-year-old p.(Ser163Arg) carrier and is listed at [hpscreg.eu/cell-line/UCLi023-A](https://hpscreg.eu/cell-line/UCLi023-A). Such cultures omit aging, the full choroid and the intact photoreceptor–RPE interface. No disease-specific zebrafish, rat, fly or naturally diseased canine model was substantiated in the reviewed evidence. (miyagishima2021ampkmodulationameliorates pages 1-2, fernandez2023establishmentandcharacterization pages 1-2)

**Cross-study evidence summary.** The following table keeps observational human endpoint work distinct from treatment experiments and identifies the main DOI-linked primary sources. (li2023treatmentstrategywith pages 1-2, cheloni2024longitudinalchangesof pages 1-2, miyagishima2021ampkmodulationameliorates pages 1-2)

| Study (year) | Evidence type and sample | Verified key result | DOI |
|---|---|---|---|
| Li et al. (Dec 2023) | Human observational phenomapping and trial-planning study; 25 people with heterozygous p.Ser163Arg, ages 33–77 | **No genome editing was performed.** Modeled onset of photoreceptor loss varied from age 48 in temporal paramacular retina to 74 in inferior midperipheral retina. Sub-RPE deposits preceded other abnormalities; light-sensitivity loss preceded outer-segment shortening and photoreceptor loss by more than a decade. (li2023treatmentstrategywith pages 1-2, li2023treatmentstrategywith pages 11-12) | [10.1167/iovs.64.15.33](https://doi.org/10.1167/iovs.64.15.33) |
| Cheloni et al. (Dec 2023; repository record 2024) | Retrospective human longitudinal cohort; 16 molecularly confirmed patients, median baseline age 62.3 years and follow-up 5.1 years | Atrophy area and ellipsoid-zone width accelerated after estimated inflection ages 53.9 and 50.8 years, respectively, at normalized rates of 4.3–4.5%/year; thickness measures declined 1.6–2.5%/year later. Journal publication is TVST 2023, despite a repository record labeled 2024. (cheloni2024longitudinalchangesof pages 1-2, cheloni2024longitudinalchangesof pages 4-6) | [10.1167/tvst.12.12.14](https://doi.org/10.1167/tvst.12.12.14) |
| Lando et al. (2023) | Prospective longitudinal anterior-segment cohort; 6 p.Ser163Arg patients, 12 eyes; longitudinal images for 4 eyes | Median 160 long anterior zonules per eye (range 11–372), strongly symmetric between eyes; iris transillumination defects occurred in 11/12 eyes. Longitudinal findings were exploratory and not statistically significant. (lando2023anteriorsegmentphenotypic pages 1-3, lando2023anteriorsegmentphenotypic pages 3-4) | [10.1007/s00417-023-06041-0](https://doi.org/10.1007/s00417-023-06041-0) |
| Borooah et al. (2023) | Homozygous **Ctrp5** knockout mouse; imaging, histology, TEM, immunostaining and qRT-PCR at 6, 11 and 18.5–19 months | Loss of Ctrp5 caused RPE vacuolization and thinning by 6 months, progressive basal-laminar sub-RPE deposits from 11 months, and significantly more autofluorescent spots at 19 months, supporting an essential normal RPE function for CTRP5. (borooah2023anovelmouse pages 1-4) | [10.1007/978-3-031-27681-1_48](https://doi.org/10.1007/978-3-031-27681-1_48) |
| Xu et al. (2023) | AAV-mediated expression in mouse RPE; S163R, P188T and G216C constructs; ≥20 mice per vector group, plus human-donor histopathology comparison | S163R was basolaterally misrouted and produced progressively thick sub-RPE deposits resembling human pathology; P188T and G216C primarily altered the RPE–photoreceptor interface without basal-laminar deposits, demonstrating variant-specific mechanisms. (xu2023distinctphenotypicconsequences pages 1-2, xu2023distinctphenotypicconsequences pages 2-3) | [10.1016/j.ajpath.2022.10.004](https://doi.org/10.1016/j.ajpath.2022.10.004) |
| Miyagishima et al. (2021) | Patient-derived iPSC-RPE and unaffected-sibling controls; metabolic, secretion and rescue assays | Mutant CTRP5 reduced secretion and dysregulated ADIPOR1–AMPK signaling, lipid metabolism, mitochondrial respiration, ATP and neuroprotectin D1. Metformin and wild-type CTRP5 augmentation rescued several **cell-culture** phenotypes; no patients were treated. (miyagishima2021ampkmodulationameliorates pages 1-2, miyagishima2021ampkmodulationameliorates pages 7-8, miyagishima2021ampkmodulationameliorates pages 8-9, miyagishima2021ampkmodulationameliorates pages 9-12) | [10.1038/s42003-021-02872-x](https://doi.org/10.1038/s42003-021-02872-x) |
| Chekuri et al. (2019) | Yeast two-hybrid, biochemical assays and proteomics of wild-type, heterozygous and homozygous S163R knock-in mouse Bruch membrane–choroid | CTRP5 bound HTRA1 through its C-terminal PDZ-binding motif, stimulated its protease activity and served as a substrate. S163R retained binding but resisted cleavage; CTRP5, HTRA1 and other HTRA1-substrate ECM proteins accumulated in mutant mice. (chekuri2019late‐onsetretinaldegeneration pages 1-2) | [10.1111/acel.13011](https://doi.org/10.1111/acel.13011) |
| Stanton et al. (2017) | Human families plus structural modeling and co-transfection in human RPE cells | Newly identified p.Gly216Cys, p.Pro188Thr and p.Pro186Ser variants disturbed folding, assembly or secretion polarity and destabilized co-expressed wild-type C1QTNF5, supporting an assembly-mediated dominant-negative mechanism rather than simple haploinsufficiency. (stanton2017novelpathogenicmutations pages 3-4, stanton2017novelpathogenicmutations pages 1-3) | [10.1038/s41598-017-11898-3](https://doi.org/10.1038/s41598-017-11898-3) |


*Table: Comparison of pivotal human, cellular and mouse studies defining C1QTNF5-LORD natural history, mechanisms and therapeutic rationale. It distinguishes observational trial planning from actual experimental interventions.*

### Representative exact abstract statements and source dates

* **Li et al., published 22 December 2023**, *Investigative Ophthalmology & Visual Science*, [doi:10.1167/iovs.64.15.33](https://doi.org/10.1167/iovs.64.15.33): **“Loss of light sensitivity preceded shortening of outer segments and loss of photoreceptors by more than a decade.”** This is a **human observational** result, not evidence of gene-editing efficacy. (li2023treatmentstrategywith pages 1-2)
* **Cheloni et al., published 12 December 2023**, *Translational Vision Science & Technology*, [doi:10.1167/tvst.12.12.14](https://doi.org/10.1167/tvst.12.12.14): **“EZ width and AA showed rapid progression and high interocular correlation, representing promising outcome metrics.”** This is a **retrospective human cohort**. (cheloni2024longitudinalchangesof pages 1-2)
* **Borooah et al., 2023**, *Retinal Degenerative Diseases XIX*, [doi:10.1007/978-3-031-27681-1_48](https://doi.org/10.1007/978-3-031-27681-1_48): **“Increased RPE stress with vacuolization and thinning was observed as early as 6 mo in Ctrp5−/− mice.”** This is **mouse**, not human, evidence. (borooah2023anovelmouse pages 1-4)
* **Xu et al., 2023**, *American Journal of Pathology*, [doi:10.1016/j.ajpath.2022.10.004](https://doi.org/10.1016/j.ajpath.2022.10.004): **“Both mutants primarily impacted the RPE/photoreceptor interface and did not generate basal laminar deposits.”** Here *both* refers specifically to **p.(Pro188Thr) and p.(Gly216Cys)** in the **AAV mouse** experiment, contrasted with p.(Ser163Arg). (xu2023distinctphenotypicconsequences pages 1-2)
* **Miyagishima et al., 2021**, *Communications Biology*, [doi:10.1038/s42003-021-02872-x](https://doi.org/10.1038/s42003-021-02872-x): **“Gene augmentation of L-ORD-iRPE with WT CTRP5 or modulation of AMPK, by metformin, re-sensitize L-ORD-iRPE to changes in cellular energy status.”** This describes **patient-derived cells in vitro**, not treated patients. (miyagishima2021ampkmodulationameliorates pages 1-2)

**Knowledge-base curation limits:** Retain the supplied, disease-matched **MONDO:0011579 (late-onset retinal degeneration)** and confirmed disease/gene OMIM identifiers. Suggested HPO phenotype, GO mechanism/compartment, CL cell, UBERON anatomy, CHEBI chemical and NCIT treatment *concepts* above require a separate authoritative ontology lookup before assigning **any** CURIE: an apparently plausible ID or label was not treated as verified. PMIDs were not consistently present in retrieved source metadata; the DOI hyperlinks and publication dates above are supplied instead of inventing PMIDs. Population incidence/prevalence, standardized phenotype frequencies beyond explicitly stated small cohorts, disease-specific quality-of-life or mortality estimates, and clinically effective genotype-directed treatment remain unestablished from the examined evidence. (cheloni2024longitudinalchangesof pages 1-2, lando2022lateonsetretinaldegeneration pages 6-8, soumplis2013phenotypicfindingsin pages 1-3)

References

1. (cheloni2024longitudinalchangesof pages 1-2): Riccardo Cheloni, Ashwin Venkatesh, Ana Catalina Rodriguez-Martinez, and Mariya Moosajee. Longitudinal changes of retinal structure in molecularly confirmed c1qtnf5 patients with late-onset retinal degeneration. Text, Jan 2024. URL: https://doi.org/10.25418/crick.24925761, doi:10.25418/crick.24925761. This article has 2 citations and is from a peer-reviewed journal.

2. (jeffery2024macularneovascularizationin pages 1-2): Rachael C. Heath Jeffery and Fred K. Chen. Macular neovascularization in inherited retinal diseases: a review. Survey of Ophthalmology, 69:1-23, Jan 2024. URL: https://doi.org/10.1016/j.survophthal.2023.07.007, doi:10.1016/j.survophthal.2023.07.007. This article has 25 citations and is from a peer-reviewed journal.

3. (soumplis2013phenotypicfindingsin pages 1-3): Vasileios Soumplis, Panagiotis I. Sergouniotis, Anthony G. Robson, Michel Michaelides, Anthony T. Moore, Graham E. Holder, and Andrew R. Webster. Phenotypic findings in c1qtnf5 retinopathy (late‐onset retinal degeneration). Acta Ophthalmologica, May 2013. URL: https://doi.org/10.1111/aos.12010, doi:10.1111/aos.12010. This article has 46 citations and is from a domain leading peer-reviewed journal.

4. (li2023treatmentstrategywith pages 1-2): Randa T. H. Li, Alejandro J. Roman, Alexander Sumaroka, Chloe M. Stanton, Malgorzata Swider, Alexandra V. Garafalo, Elise Heon, Ajoy Vincent, Alan F. Wright, Roly Megaw, Tomas S. Aleman, Andrew C. Browning, Baljean Dhillon, and Artur V. Cideciyan. Treatment strategy with gene editing for late-onset retinal degeneration caused by a founder variant in <i>c1qtnf5</i>. Investigative Opthalmology &amp; Visual Science, 64:33, Dec 2023. URL: https://doi.org/10.1167/iovs.64.15.33, doi:10.1167/iovs.64.15.33. This article has 7 citations.

5. (shu2006diseasemechanismsin pages 1-2): Xinhua Shu, Brian Tulloch, Alan Lennon, Dafni Vlachantoni, Xinzhi Zhou, Caroline Hayward, and Alan F. Wright. Disease mechanisms in late-onset retinal macular degeneration associated with mutation in c1qtnf5. Human Molecular Genetics, 15(10):1680-1689, Apr 2006. URL: https://doi.org/10.1093/hmg/ddl091, doi:10.1093/hmg/ddl091. This article has 63 citations and is from a domain leading peer-reviewed journal.

6. (stanton2017novelpathogenicmutations pages 3-4): Chloe M. Stanton, Shyamanga Borooah, Camilla Drake, Joseph A. Marsh, Susan Campbell, Alan Lennon, Dinesh C. Soares, Neeru A. Vallabh, Jayashree Sahni, Artur V. Cideciyan, Baljean Dhillon, Veronique Vitart, Samuel G. Jacobson, Alan F. Wright, and Caroline Hayward. Novel pathogenic mutations in c1qtnf5 support a dominant negative disease mechanism in late-onset retinal degeneration. Scientific Reports, Sep 2017. URL: https://doi.org/10.1038/s41598-017-11898-3, doi:10.1038/s41598-017-11898-3. This article has 54 citations and is from a peer-reviewed journal.

7. (oncel2023extensivetemporalsubretinal pages 1-3): Deniz Oncel, Giulia Corradetti, and SriniVas R. Sadda. Extensive temporal subretinal drusenoid deposits as an early manifestation of late-onset retinal degeneration. Canadian Journal of Ophthalmology, 58:e225-e228, Oct 2023. URL: https://doi.org/10.1016/j.jcjo.2023.03.012, doi:10.1016/j.jcjo.2023.03.012. This article has 1 citations.

8. (stanton2026extendingthegenotypes pages 1-2): Chloe M. Stanton, Susannah K. Leese, Hailey Kadonoff, Maria-Ariadna Ghiuta, Gillian A. Folk, Ines D. Otto, Naomi E. Wagner, Shadi M. Al Ashwal, Camilla Drake, John D. Pound, Linda M. Reis, Sarah E. Seese, Elena V. Semina, Christina Kiel, Valerie Wenzel, Heidi Stöhr, Bernhard H. F. Weber, Ulrich Kellner, Katarina Stingl, Joseph A. Marsh, Susanne Kohl, and Shyamanga Borooah. Extending the genotypes and phenotypes of c1qtnf5-associated retinal disease. Genes, 17:1375, Oct 2026. URL: https://doi.org/10.3390/genes17111375, doi:10.3390/genes17111375. This article has 0 citations.

9. (shu2011characterisationofa pages 3-4): Xinhua Shu, Ulrich F. O. Luhmann, Tomas S. Aleman, Susan E. Barker, Alan Lennon, Brian Tulloch, Mei Chen, Heping Xu, Samuel G. Jacobson, Robin Ali, and Alan F. Wright. Characterisation of a c1qtnf5 ser163arg knock-in mouse model of late-onset retinal macular degeneration. PLoS ONE, 6:e27433, Nov 2011. URL: https://doi.org/10.1371/journal.pone.0027433, doi:10.1371/journal.pone.0027433. This article has 24 citations and is from a peer-reviewed journal.

10. (lando2022lateonsetretinaldegeneration pages 6-8): Leonardo Lando and Shyamanga Borooah. Late-onset retinal degeneration: clinical perspectives. Clinical Ophthalmology (Auckland, N.Z.), 16:3225-3246, Sep 2022. URL: https://doi.org/10.2147/opth.s362691, doi:10.2147/opth.s362691. This article has 19 citations.

11. (lando2023anteriorsegmentphenotypic pages 1-3): Leonardo Lando, Anne Xuan-Lan Nguyen, Randa Tsz Ha Li, Roly Megaw, Baljean Dhillon, and Shyamanga Borooah. Anterior segment phenotypic changes in late-onset retinal degeneration with ser163arg mutation in ctrp5/c1qtnf5. Graefe's Archive for Clinical and Experimental Ophthalmology, 261:2507-2516, Apr 2023. URL: https://doi.org/10.1007/s00417-023-06041-0, doi:10.1007/s00417-023-06041-0. This article has 3 citations.

12. (lando2023anteriorsegmentphenotypic pages 3-4): Leonardo Lando, Anne Xuan-Lan Nguyen, Randa Tsz Ha Li, Roly Megaw, Baljean Dhillon, and Shyamanga Borooah. Anterior segment phenotypic changes in late-onset retinal degeneration with ser163arg mutation in ctrp5/c1qtnf5. Graefe's Archive for Clinical and Experimental Ophthalmology, 261:2507-2516, Apr 2023. URL: https://doi.org/10.1007/s00417-023-06041-0, doi:10.1007/s00417-023-06041-0. This article has 3 citations.

13. (lando2022lateonsetretinaldegeneration pages 15-17): Leonardo Lando and Shyamanga Borooah. Late-onset retinal degeneration: clinical perspectives. Clinical Ophthalmology (Auckland, N.Z.), 16:3225-3246, Sep 2022. URL: https://doi.org/10.2147/opth.s362691, doi:10.2147/opth.s362691. This article has 19 citations.

14. (duncan2023outerretinalcorrugations pages 1-2): Holly Joan Duncan, Thomas W. McNally, Mariantonia Ferrara, and Ajay Kotagiri. Outer retinal corrugations in late-onset retinal degeneration: a diagnostic finding demonstrated with multimodal imaging. BMJ Open Ophthalmology, 8:e001370, Oct 2023. URL: https://doi.org/10.1136/bmjophth-2023-001370, doi:10.1136/bmjophth-2023-001370. This article has 1 citations and is from a peer-reviewed journal.

15. (lando2022lateonsetretinaldegeneration pages 8-9): Leonardo Lando and Shyamanga Borooah. Late-onset retinal degeneration: clinical perspectives. Clinical Ophthalmology (Auckland, N.Z.), 16:3225-3246, Sep 2022. URL: https://doi.org/10.2147/opth.s362691, doi:10.2147/opth.s362691. This article has 19 citations.

16. (chavali2011actrp5gene pages 1-2): Venkata R.M. Chavali, Naheed W. Khan, Catherine A. Cukras, Dirk-Uwe Bartsch, Monica M. Jablonski, and Radha Ayyagari. A ctrp5 gene s163r mutation knock-in mouse model for late-onset retinal degeneration. Human molecular genetics, 20 10:2000-14, Feb 2011. URL: https://doi.org/10.1093/hmg/ddr080, doi:10.1093/hmg/ddr080. This article has 79 citations and is from a domain leading peer-reviewed journal.

17. (lando2022lateonsetretinaldegeneration pages 4-5): Leonardo Lando and Shyamanga Borooah. Late-onset retinal degeneration: clinical perspectives. Clinical Ophthalmology (Auckland, N.Z.), 16:3225-3246, Sep 2022. URL: https://doi.org/10.2147/opth.s362691, doi:10.2147/opth.s362691. This article has 19 citations.

18. (chekuri2019late‐onsetretinaldegeneration pages 1-2): Anil Chekuri, Katarzyna Zientara‐Rytter, Angel Soto‐Hermida, Shyamanga Borooah, Marina Voronchikhina, Pooja Biswas, Virender Kumar, David Goodsell, Caroline Hayward, Peter Shaw, Chloe Stanton, Donita Garland, Suresh Subramani, and Radha Ayyagari. Late‐onset retinal degeneration pathology due to mutations in ctrp5 is mediated through htra1. Aging Cell, Aug 2019. URL: https://doi.org/10.1111/acel.13011, doi:10.1111/acel.13011. This article has 35 citations and is from a domain leading peer-reviewed journal.

19. (stanton2026extendingthegenotypes pages 8-11): Chloe M. Stanton, Susannah K. Leese, Hailey Kadonoff, Maria-Ariadna Ghiuta, Gillian A. Folk, Ines D. Otto, Naomi E. Wagner, Shadi M. Al Ashwal, Camilla Drake, John D. Pound, Linda M. Reis, Sarah E. Seese, Elena V. Semina, Christina Kiel, Valerie Wenzel, Heidi Stöhr, Bernhard H. F. Weber, Ulrich Kellner, Katarina Stingl, Joseph A. Marsh, Susanne Kohl, and Shyamanga Borooah. Extending the genotypes and phenotypes of c1qtnf5-associated retinal disease. Genes, 17:1375, Oct 2026. URL: https://doi.org/10.3390/genes17111375, doi:10.3390/genes17111375. This article has 0 citations.

20. (stanton2017novelpathogenicmutations pages 1-3): Chloe M. Stanton, Shyamanga Borooah, Camilla Drake, Joseph A. Marsh, Susan Campbell, Alan Lennon, Dinesh C. Soares, Neeru A. Vallabh, Jayashree Sahni, Artur V. Cideciyan, Baljean Dhillon, Veronique Vitart, Samuel G. Jacobson, Alan F. Wright, and Caroline Hayward. Novel pathogenic mutations in c1qtnf5 support a dominant negative disease mechanism in late-onset retinal degeneration. Scientific Reports, Sep 2017. URL: https://doi.org/10.1038/s41598-017-11898-3, doi:10.1038/s41598-017-11898-3. This article has 54 citations and is from a peer-reviewed journal.

21. (borooah2023anovelmouse pages 1-4): Shyamanga Borooah, Anil Chekuri, Shikha Pachauri, Bhubananda Sahu, Marina Vorochikhina, John J. Suk, Dirk-Uwe Bartsch, Venkata R. M. Chavali, Monica M. Jablonski, and Radha Ayyagari. A novel mouse model for late-onset retinal degeneration (l-ord) develops rpe abnormalities due to the loss of c1qtnf5/ctrp5. Advances in experimental medicine and biology, 1415:335-340, Jan 2023. URL: https://doi.org/10.1007/978-3-031-27681-1\_48, doi:10.1007/978-3-031-27681-1\_48. This article has 2 citations and is from a peer-reviewed journal.

22. (miyagishima2021ampkmodulationameliorates pages 1-2): Kiyoharu J. Miyagishima, Ruchi Sharma, Malika Nimmagadda, Katharina Clore-Gronenborn, Zoya Qureshy, Davide Ortolan, Devika Bose, Mitra Farnoodian, Congxiao Zhang, Andrew Fausey, Yuri V. Sergeev, Mones Abu-Asab, Bokkyoo Jun, Khanh V. Do, Marie-Audrey Kautzman Guerin, Jorgelina Calandria, Aman George, Bin Guan, Qin Wan, Rachel C. Sharp, Catherine Cukras, Paul A. Sieving, Robert B. Hufnagel, Nicolas G. Bazan, Kathleen Boesze-Battaglia, Sheldon Miller, and Kapil Bharti. Ampk modulation ameliorates dominant disease phenotypes of ctrp5 variant in retinal degeneration. Communications Biology, Dec 2021. URL: https://doi.org/10.1038/s42003-021-02872-x, doi:10.1038/s42003-021-02872-x. This article has 48 citations and is from a peer-reviewed journal.

23. (xu2023distinctphenotypicconsequences pages 1-2): Lei Xu, William N. Ruddick, Susan N. Bolch, Mikael Klingeborn, Frank M. Dyka, Manoj M. Kulkarni, Chiab P. Simpson, William A. Beltran, Catherine Bowes Rickman, W. Clay Smith, and Astra Dinculescu. Distinct phenotypic consequences of pathogenic mutants associated with late-onset retinal degeneration. The American Journal of Pathology, 193:1706-1720, Nov 2023. URL: https://doi.org/10.1016/j.ajpath.2022.10.004, doi:10.1016/j.ajpath.2022.10.004. This article has 5 citations.

24. (shu2006diseasemechanismsin pages 2-3): Xinhua Shu, Brian Tulloch, Alan Lennon, Dafni Vlachantoni, Xinzhi Zhou, Caroline Hayward, and Alan F. Wright. Disease mechanisms in late-onset retinal macular degeneration associated with mutation in c1qtnf5. Human Molecular Genetics, 15(10):1680-1689, Apr 2006. URL: https://doi.org/10.1093/hmg/ddl091, doi:10.1093/hmg/ddl091. This article has 63 citations and is from a domain leading peer-reviewed journal.

25. (xu2023distinctphenotypicconsequences pages 2-3): Lei Xu, William N. Ruddick, Susan N. Bolch, Mikael Klingeborn, Frank M. Dyka, Manoj M. Kulkarni, Chiab P. Simpson, William A. Beltran, Catherine Bowes Rickman, W. Clay Smith, and Astra Dinculescu. Distinct phenotypic consequences of pathogenic mutants associated with late-onset retinal degeneration. The American Journal of Pathology, 193:1706-1720, Nov 2023. URL: https://doi.org/10.1016/j.ajpath.2022.10.004, doi:10.1016/j.ajpath.2022.10.004. This article has 5 citations.

26. (miyagishima2021ampkmodulationameliorates pages 7-8): Kiyoharu J. Miyagishima, Ruchi Sharma, Malika Nimmagadda, Katharina Clore-Gronenborn, Zoya Qureshy, Davide Ortolan, Devika Bose, Mitra Farnoodian, Congxiao Zhang, Andrew Fausey, Yuri V. Sergeev, Mones Abu-Asab, Bokkyoo Jun, Khanh V. Do, Marie-Audrey Kautzman Guerin, Jorgelina Calandria, Aman George, Bin Guan, Qin Wan, Rachel C. Sharp, Catherine Cukras, Paul A. Sieving, Robert B. Hufnagel, Nicolas G. Bazan, Kathleen Boesze-Battaglia, Sheldon Miller, and Kapil Bharti. Ampk modulation ameliorates dominant disease phenotypes of ctrp5 variant in retinal degeneration. Communications Biology, Dec 2021. URL: https://doi.org/10.1038/s42003-021-02872-x, doi:10.1038/s42003-021-02872-x. This article has 48 citations and is from a peer-reviewed journal.

27. (miyagishima2021ampkmodulationameliorates pages 9-12): Kiyoharu J. Miyagishima, Ruchi Sharma, Malika Nimmagadda, Katharina Clore-Gronenborn, Zoya Qureshy, Davide Ortolan, Devika Bose, Mitra Farnoodian, Congxiao Zhang, Andrew Fausey, Yuri V. Sergeev, Mones Abu-Asab, Bokkyoo Jun, Khanh V. Do, Marie-Audrey Kautzman Guerin, Jorgelina Calandria, Aman George, Bin Guan, Qin Wan, Rachel C. Sharp, Catherine Cukras, Paul A. Sieving, Robert B. Hufnagel, Nicolas G. Bazan, Kathleen Boesze-Battaglia, Sheldon Miller, and Kapil Bharti. Ampk modulation ameliorates dominant disease phenotypes of ctrp5 variant in retinal degeneration. Communications Biology, Dec 2021. URL: https://doi.org/10.1038/s42003-021-02872-x, doi:10.1038/s42003-021-02872-x. This article has 48 citations and is from a peer-reviewed journal.

28. (li2023treatmentstrategywith pages 11-12): Randa T. H. Li, Alejandro J. Roman, Alexander Sumaroka, Chloe M. Stanton, Malgorzata Swider, Alexandra V. Garafalo, Elise Heon, Ajoy Vincent, Alan F. Wright, Roly Megaw, Tomas S. Aleman, Andrew C. Browning, Baljean Dhillon, and Artur V. Cideciyan. Treatment strategy with gene editing for late-onset retinal degeneration caused by a founder variant in <i>c1qtnf5</i>. Investigative Opthalmology &amp; Visual Science, 64:33, Dec 2023. URL: https://doi.org/10.1167/iovs.64.15.33, doi:10.1167/iovs.64.15.33. This article has 7 citations.

29. (chekuri2019late‐onsetretinaldegeneration pages 11-12): Anil Chekuri, Katarzyna Zientara‐Rytter, Angel Soto‐Hermida, Shyamanga Borooah, Marina Voronchikhina, Pooja Biswas, Virender Kumar, David Goodsell, Caroline Hayward, Peter Shaw, Chloe Stanton, Donita Garland, Suresh Subramani, and Radha Ayyagari. Late‐onset retinal degeneration pathology due to mutations in ctrp5 is mediated through htra1. Aging Cell, Aug 2019. URL: https://doi.org/10.1111/acel.13011, doi:10.1111/acel.13011. This article has 35 citations and is from a domain leading peer-reviewed journal.

30. (miyagishima2021ampkmodulationameliorates pages 8-9): Kiyoharu J. Miyagishima, Ruchi Sharma, Malika Nimmagadda, Katharina Clore-Gronenborn, Zoya Qureshy, Davide Ortolan, Devika Bose, Mitra Farnoodian, Congxiao Zhang, Andrew Fausey, Yuri V. Sergeev, Mones Abu-Asab, Bokkyoo Jun, Khanh V. Do, Marie-Audrey Kautzman Guerin, Jorgelina Calandria, Aman George, Bin Guan, Qin Wan, Rachel C. Sharp, Catherine Cukras, Paul A. Sieving, Robert B. Hufnagel, Nicolas G. Bazan, Kathleen Boesze-Battaglia, Sheldon Miller, and Kapil Bharti. Ampk modulation ameliorates dominant disease phenotypes of ctrp5 variant in retinal degeneration. Communications Biology, Dec 2021. URL: https://doi.org/10.1038/s42003-021-02872-x, doi:10.1038/s42003-021-02872-x. This article has 48 citations and is from a peer-reviewed journal.

31. (cheloni2024longitudinalchangesof pages 2-4): Riccardo Cheloni, Ashwin Venkatesh, Ana Catalina Rodriguez-Martinez, and Mariya Moosajee. Longitudinal changes of retinal structure in molecularly confirmed c1qtnf5 patients with late-onset retinal degeneration. Text, Jan 2024. URL: https://doi.org/10.25418/crick.24925761, doi:10.25418/crick.24925761. This article has 2 citations and is from a peer-reviewed journal.

32. (li2023treatmentstrategywith media 0ea09f1e): Randa T. H. Li, Alejandro J. Roman, Alexander Sumaroka, Chloe M. Stanton, Malgorzata Swider, Alexandra V. Garafalo, Elise Heon, Ajoy Vincent, Alan F. Wright, Roly Megaw, Tomas S. Aleman, Andrew C. Browning, Baljean Dhillon, and Artur V. Cideciyan. Treatment strategy with gene editing for late-onset retinal degeneration caused by a founder variant in <i>c1qtnf5</i>. Investigative Opthalmology &amp; Visual Science, 64:33, Dec 2023. URL: https://doi.org/10.1167/iovs.64.15.33, doi:10.1167/iovs.64.15.33. This article has 7 citations.

33. (cheloni2024longitudinalchangesof pages 4-6): Riccardo Cheloni, Ashwin Venkatesh, Ana Catalina Rodriguez-Martinez, and Mariya Moosajee. Longitudinal changes of retinal structure in molecularly confirmed c1qtnf5 patients with late-onset retinal degeneration. Text, Jan 2024. URL: https://doi.org/10.25418/crick.24925761, doi:10.25418/crick.24925761. This article has 2 citations and is from a peer-reviewed journal.

34. (li2023treatmentstrategywith pages 10-11): Randa T. H. Li, Alejandro J. Roman, Alexander Sumaroka, Chloe M. Stanton, Malgorzata Swider, Alexandra V. Garafalo, Elise Heon, Ajoy Vincent, Alan F. Wright, Roly Megaw, Tomas S. Aleman, Andrew C. Browning, Baljean Dhillon, and Artur V. Cideciyan. Treatment strategy with gene editing for late-onset retinal degeneration caused by a founder variant in <i>c1qtnf5</i>. Investigative Opthalmology &amp; Visual Science, 64:33, Dec 2023. URL: https://doi.org/10.1167/iovs.64.15.33, doi:10.1167/iovs.64.15.33. This article has 7 citations.

35. (lando2022lateonsetretinaldegeneration pages 1-3): Leonardo Lando and Shyamanga Borooah. Late-onset retinal degeneration: clinical perspectives. Clinical Ophthalmology (Auckland, N.Z.), 16:3225-3246, Sep 2022. URL: https://doi.org/10.2147/opth.s362691, doi:10.2147/opth.s362691. This article has 19 citations.

36. (lando2022lateonsetretinaldegeneration pages 12-14): Leonardo Lando and Shyamanga Borooah. Late-onset retinal degeneration: clinical perspectives. Clinical Ophthalmology (Auckland, N.Z.), 16:3225-3246, Sep 2022. URL: https://doi.org/10.2147/opth.s362691, doi:10.2147/opth.s362691. This article has 19 citations.

37. (lando2022lateonsetretinaldegeneration pages 20-21): Leonardo Lando and Shyamanga Borooah. Late-onset retinal degeneration: clinical perspectives. Clinical Ophthalmology (Auckland, N.Z.), 16:3225-3246, Sep 2022. URL: https://doi.org/10.2147/opth.s362691, doi:10.2147/opth.s362691. This article has 19 citations.

38. (fernandez2025lateonsetretinaldegeneration pages 6-8): Ana Alonso-Carriazo Fernández and Amanda-Jayne F. Carr. Late-onset retinal degeneration: clinical features and c1qtnf5/ctrp5 function. Advances in experimental medicine and biology, 1468:511-516, Jan 2025. URL: https://doi.org/10.1007/978-3-031-76550-6\_83, doi:10.1007/978-3-031-76550-6\_83. This article has 3 citations and is from a peer-reviewed journal.

39. (shu2011characterisationofa pages 1-2): Xinhua Shu, Ulrich F. O. Luhmann, Tomas S. Aleman, Susan E. Barker, Alan Lennon, Brian Tulloch, Mei Chen, Heping Xu, Samuel G. Jacobson, Robin Ali, and Alan F. Wright. Characterisation of a c1qtnf5 ser163arg knock-in mouse model of late-onset retinal macular degeneration. PLoS ONE, 6:e27433, Nov 2011. URL: https://doi.org/10.1371/journal.pone.0027433, doi:10.1371/journal.pone.0027433. This article has 24 citations and is from a peer-reviewed journal.

40. (fernandez2023establishmentandcharacterization pages 1-2): Ana Alonso-Carriazo Fernández, Phoebe Ashley-Norman, Zaynab Butt, Mariya Moosajee, and Amanda-Jayne Francis Carr. Establishment and characterization of an ipsc line (ucli023-a) derived from a late-onset retinal degeneration patient carrying a founder mutation in c1qtnf5. Jun 2023. URL: https://doi.org/10.1016/j.scr.2023.103110, doi:10.1016/j.scr.2023.103110. This article has 2 citations and is from a peer-reviewed journal.

## Artifacts

- [Edison artifact artifact-00](Late-Onset_Retinal_Degeneration-deep-research-falcon_artifacts/artifact-00.md)
![## Context ID: pqac-00000028 Figure 2 provides the requested graphs illustrating age- and retinal-location-specific photoreceptor loss and sub-RPE deposits in L](Late-Onset_Retinal_Degeneration-deep-research-falcon_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 20 |
| Resolved | 20 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 20 |
| On topic | 7 |
| Off topic | 0 |

All extracted references resolved successfully.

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