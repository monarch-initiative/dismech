---
provider: falcon
model: null
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Pyruvate Dehydrogenase Deficiency
  mondo_id: MONDO:0019169
  category: Mendelian
  causal_genes: PDHA1, LONP1, PDHB, DLAT, DLD, PDHX, PDP1
  omim_id: not recorded
  synonyms: PDH; PDHC; Pyruvate Dehydrogenase Complex Deficiency; pyruvate decarboxylase deficiency
recovery:
  edison_task_id: 4d7ab92b-7160-4f67-a373-07ba561ef7f1
  how_obtained: >-
    The local deep-research client submitting this Edison task was killed
    before the task finished; the task itself kept running server-side and
    completed. The report was collected afterwards with
    `deep-research-client edison-trajectory`, so the client's run-time fields
    (start/end time, duration) are absent.
cached: false
provider_config:
  trajectory_id: 4d7ab92b-7160-4f67-a373-07ba561ef7f1
  retrieval_mode: edison_trajectory
provider_job_id: 4d7ab92b-7160-4f67-a373-07ba561ef7f1
trajectory_id: 4d7ab92b-7160-4f67-a373-07ba561ef7f1
answer_status: successful
citation_count: 65
artifact_count: 1
artifact_sources:
  edison_message_content: 1
artifacts:
- filename: image-1.png
  path: report_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000033 The provided fetal MRI panels from Figure
    3 and Figure 4 demonstrate second-trimester cystic ganglionic eminences and corpus
    callos'
---

## Question

You are an expert researcher providing comprehensive, well-cited information.

Provide detailed information focusing on:
1. Key concepts and definitions with current understanding
2. Recent developments and latest research (prioritize 2023-2024 sources)
3. Current applications and real-world implementations
4. Expert opinions and analysis from authoritative sources
5. Relevant statistics and data from recent studies

Format as a comprehensive research report with proper citations. Include URLs and publication dates where available.
Always prioritize recent, authoritative sources and provide specific citations for all major claims.

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Pyruvate Dehydrogenase Deficiency
- **MONDO ID:** MONDO:0019169 (if available)
- **Causal gene(s):** PDHA1, LONP1, PDHB, DLAT, DLD, PDHX, PDP1
- **OMIM:** not recorded
- **Synonyms:** PDH; PDHC; Pyruvate Dehydrogenase Complex Deficiency; pyruvate decarboxylase deficiency
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Pyruvate Dehydrogenase Deficiency** covering all of the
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

# Pyruvate dehydrogenase deficiency: disease-characteristics research report

**Scope and evidence.** Pyruvate dehydrogenase complex deficiency (PDCD; requested **MONDO:0019169**) is a Mendelian disorder of mitochondrial pyruvate oxidation. The established *primary* disease genes are **PDHA1, PDHB, DLAT, DLD, PDHX, and PDP1**. **LONP1**, although included in the supplied gene list, needs a separate annotation: its variants can cause broader mitochondrial disease with *secondary* PDH dysfunction, rather than consistently causing the isolated primary complex defect. This distinction matters for diagnosis, prognosis, and treatment. Findings below come from published cohorts, case studies, laboratory models, a clinician-authored GeneReviews overview, and trial registrations—not from access to individual electronic health records (EHRs). Some underlying studies reviewed medical records, but the figures reported here are aggregated. (savvidou2026anationwidestudy pages 1-2, bruhn2024novelsynonymousand pages 1-2, hannahshmouni2019expandingtheclinical pages 4-6, ganetzky2021primarypyruvatedehydrogenase pages 1-3)

## 1. Disease information and identifiers

The mitochondrial pyruvate dehydrogenase complex (PDHC/PDC) converts glycolysis-derived pyruvate into acetyl-CoA. Primary deficiency limits carbohydrate-derived energy production, particularly during brain development, and commonly combines neurological abnormalities with elevated pyruvate and lactate. Recognized names include **pyruvate dehydrogenase deficiency**, **PDH deficiency**, **PDHC deficiency**, and **pyruvate dehydrogenase complex deficiency**. “Pyruvate decarboxylase deficiency” can refer to the E1 reaction but should not automatically be treated as an exact synonym for every genetic subtype. (ganetzky2021primarypyruvatedehydrogenase pages 1-3, pavlupereira2020pyruvatedehydrogenasecomplex pages 1-2)

The supplied MONDO identifier is **MONDO:0019169**; the disease-level **MeSH identifier is D015325**. There is **no single verified OMIM phenotype number covering all six primary genes**: documented subtype phenotype identifiers are **PDHA1 312170; PDHB 614111; DLAT 245348; PDHX 245349; PDP1 608782**. A DLD phenotype number was not verified from the accessed material and should not be guessed. Likewise, an exact unified Orphanet, ICD-10, or ICD-11 code was not verified; such codes should be resolved against the relevant database before ingestion. The clinician-authored overview was first posted **17 June 2021**: https://www.ncbi.nlm.nih.gov/books/ . (NCT03056794 chunk 2, ganetzky2021primarypyruvatedehydrogenase pages 3-5, ganetzky2021primarypyruvatedehydrogenasea pages 3-5, ganetzky2021primarypyruvatedehydrogenase pages 1-3)

## 2. Etiology, risk, protection, and gene–environment interaction

Pathogenic **germline** PDHA1 variants cause X-linked disease; pathogenic variants in **PDHB, DLAT, DLD, PDHX,** or **PDP1** generally require both alleles to be affected. PDHA1 accounts for approximately **76%–85%** of primary cases in the clinical overview and **44/54 (81%)** in a Swedish nationwide cohort. In a small Portuguese series, the distribution was **7 PDHA1, 5 PDHX, and 1 DLD** among 13 patients; that referral-based distribution must not be generalized to population prevalence. DLD encodes E3, which also serves other dehydrogenase complexes, so DLD disease may include liver dysfunction and branched-chain amino-acid abnormalities. Consanguinity increases the chance of homozygosity for rare autosomal-recessive alleles, rather than constituting an independent environmental cause. (pavlupereira2020pyruvatedehydrogenasecomplex pages 1-2, ganetzky2021primarypyruvatedehydrogenase pages 3-5, savvidou2026anationwidestudy pages 1-2, bedoyan2019anovelnull pages 1-2, ganetzky2021primarypyruvatedehydrogenase pages 11-13)

Variant class, residual activity, X-inactivation, and timing of onset influence expression. In an international PDHA1 dataset comprising **891 individuals**, **305/405 variants with inheritance information (75%)** were de novo; **50%** of distinct variants were missense and **20%** frameshift. These are distributions among ascertained cases, **not population allele frequencies**. Affected female heterozygotes can be severely ill; conversely, a 2024 family study identified previously unrecognized manifestations in **five of seven** identified female carriers. These findings argue against labelling every heterozygous woman an unaffected carrier. (savvidou2024manifestationsofx‐linked pages 1-2, merkevicius2025thegenotypicand pages 1-3, ganetzky2021primarypyruvatedehydrogenase pages 11-13)

**Environmental factors modify crises, not the inherited cause.** Fever, intercurrent infection, physiological stress, exercise, and carbohydrate exposure can worsen lactate accumulation or precipitate episodic neurological symptoms. No infectious agent, pollutant, radiation exposure, occupation, smoking habit, or lifestyle factor was established as a *primary cause* of this Mendelian disease. Maintaining ketosis may reduce manifestations in some affected people, but a ketogenic diet does **not prevent transmission or occurrence of a pathogenic variant**. There is no validated generally protective allele or disease-specific genome-wide association locus. A case report documented recurrent lactic acidosis after carbohydrate-containing feeds, illustrating a plausible substrate–genotype interaction but not a population-wide dietary risk estimate. (sofou2017ketogenicdietin pages 1-2, ganetzky2021primarypyruvatedehydrogenase pages 9-11, ganetzky2021primarypyruvatedehydrogenase pages 7-9, ganetzky2021primarypyruvatedehydrogenase pages 1-3)

## 3. Phenotypes and functional consequences

The following are **suggested HPO mappings** for knowledge-base curation; the percentages are conditional on the study and its evaluated denominator, not lifetime population probabilities. HPO labels and identifiers should be independently checked against the current ontology release before database import. (debrosse2012spectrumofneurological pages 1-2, savvidou2026neurologicalneurodevelopmentaland pages 1-3, ganetzky2021primarypyruvatedehydrogenase pages 1-3)

| Finding; phenotype type | Suggested HPO term | Human evidence, timing, course, and daily impact |
|---|---|---|
| Developmental delay/intellectual disability; neurodevelopmental sign | Global developmental delay **HP:0001263**; intellectual disability **HP:0001249** | Often apparent in infancy and persistent; **33/42 (79%)** had intellectual disability in a 2026 Swedish assessment. Can limit schooling, communication, and independent living. (savvidou2026neurologicalneurodevelopmentaland pages 1-3, ganetzky2021primarypyruvatedehydrogenase pages 1-3) |
| Hypotonia, later weakness/spasticity; examination sign | Hypotonia **HP:0001252**; spasticity, term mapping to verify | Often neonatal or infantile; hypotonia occurred in **89%** of a 59-person historical cohort; spasticity in **19/41 (46%)** of a later cohort. Impairs posture, mobility, and care needs. (debrosse2012spectrumofneurological pages 1-2, savvidou2026neurologicalneurodevelopmentaland pages 1-3) |
| Seizures/epilepsy; clinical event | Seizure **HP:0001250** | Can be recurrent: **57%** in the 59-person historical cohort and lifetime epilepsy **16/41 (39%)** in the 2026 cohort. May disrupt sleep and safety and require continuing treatment. These cohorts are not interchangeable. (debrosse2012spectrumofneurological pages 1-2, savvidou2026neurologicalneurodevelopmentaland pages 1-3) |
| Ataxia, dystonia, episodic deterioration; neurological sign | Ataxia **HP:0001251**; dystonia **HP:0001332** | May be episodic after fever, exercise, or stress, or appear during later disease. The 2026 cohort found ataxia **13/41 (32%)** and dystonia **9/41 (22%)**. Affects balance, walking, and activities of daily living. (savvidou2026neurologicalneurodevelopmentaland pages 1-3, ganetzky2021primarypyruvatedehydrogenase pages 9-11, merkevicius2025thegenotypicand pages 10-12) |
| Peripheral neuropathy and bulbar dysfunction; neurological signs | Peripheral neuropathy, **HPO mapping to verify**; dysphagia, **mapping to verify** | Swedish examinations found polyneuropathy **24/41 (59%)** and bulbar symptoms **22/41 (54%)**. Neuropathy can affect gait and sensation; bulbar disease can compromise feeding and speech. (savvidou2026neurologicalneurodevelopmentaland pages 1-3) |
| Microcephaly and structural brain abnormalities; physical/imaging signs | Microcephaly **HP:0000252**; agenesis of corpus callosum **HP:0001274** where complete agenesis is documented | Congenital or acquired; **49%** had microcephaly and **55%** corpus-callosum abnormalities in a 59-person cohort. Record *dysgenesis* rather than complete agenesis when that is all imaging shows. These findings often accompany enduring cognitive and motor disability. (debrosse2012spectrumofneurological pages 1-2, ganetzky2021primarypyruvatedehydrogenase pages 1-3) |
| Elevated lactate/pyruvate and lactic acidosis; laboratory abnormalities | Lactic acidosis **HP:0003128**; increased circulating lactate and pyruvate, exact HPO mappings to verify | May be neonatal, intermittent, or worsen during crises; among PDHA1 cases with measurements in the 891-person dataset, serum lactate was elevated in **509/564 (90%)** and CSF lactate in **262/280 (94%)**. Severe acidosis can require intensive care. (ganetzky2021primarypyruvatedehydrogenase pages 1-3, merkevicius2025thegenotypicand pages 10-12) |

In the 2026 cohort, **27/39 (69%)** could walk but only **8/39 (21%)** walked at an age-appropriate level; **31/35 (89%)** assessed through caregiver interviews had significant adaptive-function impairment. These are practical measures of disease burden. No PDCD-specific, generally applicable EQ-5D, SF-36, or PROMIS population estimate was verified. (savvidou2026neurologicalneurodevelopmentaland pages 1-3)

**Prenatal imaging update, 2024.** Fortin and colleagues reported fetal MRI in **10 genetically diagnosed fetuses: nine with primary PDHA1 disease and one with secondary TPK1-related PDH dysfunction**. Across this *mixed* cohort, **8/10** had callosal dysgenesis, **6/10** abnormal gyration, **10/10** reduced brain volume, and **9/10** cystic lesions. Second-trimester ganglionic-eminence cystic cavitations are a proposed clue, **not a validated screening test**. Retrieved cropped MRI panels illustrate the finding in PDHA1 fetuses; one other illustrated fetus carried **TPK1**, underscoring its nonspecificity. Publication: *Neurology*, August 2024, https://doi.org/10.1212/WNL.0000000000209728. (fortin2024fetalbrainmri pages 1-5, fortin2024fetalbrainmri media 8659cdcc, fortin2024fetalbrainmri pages 8-11)

## 4. Genetic and molecular information

| Gene | Product and causal interpretation | Disease-specific observation |
|---|---|---|
| **PDHA1** | X-linked E1α catalytic subunit; missense, truncating, deletions, and splice-disrupting alleles can reduce activity. | Major cause; females can be affected through mosaic X-inactivation. HGNC identifier **HGNC:8806** appears in the 2024 carrier study. (savvidou2024manifestationsofx‐linked pages 1-2, merkevicius2025thegenotypicand pages 1-3) |
| **PDHB** | Recessive E1β subunit deficiency. | Often severe early neurological disease and lactic acidosis; four cases occurred in a 59-person genetically confirmed cohort. (debrosse2012spectrumofneurological pages 1-2, ganetzky2021primarypyruvatedehydrogenasea pages 3-5) |
| **DLAT** | Recessive lipoylated E2 acetyltransferase deficiency. | Can cause a comparatively milder, episodic dystonia or basal-ganglia phenotype; phenotype **OMIM 245348**. (ganetzky2021primarypyruvatedehydrogenasea pages 3-5, pavlupereira2020pyruvatedehydrogenasecomplex pages 1-2) |
| **DLD** | Recessive E3 dihydrolipoamide dehydrogenase defect, affecting more than one enzyme complex. | One case in the Portuguese series; liver crises and branched-chain metabolites may suggest this subtype. (pavlupereira2020pyruvatedehydrogenasecomplex pages 1-2, ganetzky2021primarypyruvatedehydrogenase pages 3-5, bedoyan2019anovelnull pages 1-2) |
| **PDHX** | Recessive E3-binding/structural protein deficiency. | Five of 13 Portuguese cases, including a reported local **p.Arg284Ter** variant; this proportion is sample-specific. (pavlupereira2020pyruvatedehydrogenasecomplex pages 1-2, bedoyan2019anovelnull pages 1-2) |
| **PDP1** | Recessive phosphatase catalytic-subunit defect causing inadequate PDHC reactivation. | A documented **c.575dupT, p.Leu192PhefsTer5** biallelic frameshift resulted in absent PDP1 protein and functional PDHC deficiency. Publication: *JIMD Reports*, 2019, **PMID 31392110**, https://doi.org/10.1002/jmd2.12054. (bedoyan2019anovelnull pages 1-2, ganetzky2021primarypyruvatedehydrogenase pages 13-16) |
| **LONP1 — secondary annotation** | Mitochondrial protease/chaperone; recessive CODAS or other mitochondrial cytopathy, and some distinct dominant presentations. | A homozygous **p.Asp463Asn** case had low native fibroblast PDH activity that normalized after dichloroacetate activation, supporting a *regulatory/secondary* PDH abnormality. Do not assign all CODAS manifestations or all LONP1 variants to primary PDCD. (hannahshmouni2019expandingtheclinical pages 4-6, besse2020lonp1denovo pages 1-5, strauss2015codassyndromeis pages 1-2) |

A **2024 WGS/RNA-sequencing study** established that apparently synonymous **PDHA1 c.447A>G, p.(Lys149=)** and **c.570C>T, p.(Cys190=)** alleles disrupt splicing. Deep-intronic **PDHX c.1023+2267G>A** and **c.1023+2302A>G** produced intronic insertion; the same study identified **TPK1 c.185+15054G>A**, which causes a *secondary*, cofactor-related PDH defect. Splicing severity differed between blood and fibroblasts; residual correctly spliced transcript plausibly explains milder disease in two males. This supports RNA investigation when a clinically suspicious synonymous or intronic variant is initially classified as uncertain. Publication: **25 March 2024**, https://doi.org/10.1155/2024/1611838. A VUS must not be promoted to pathogenic solely because it occurs in one of these genes: use segregation, population frequency, RNA/enzyme function, and current ACMG/AMP criteria. Variant-specific gnomAD frequencies were not verified here. (bruhn2024novelsynonymousand pages 1-2)

In the large PDHA1 analysis, **331 distinct variants** were catalogued; **69%** were private, and the authors deposited submissions **SCV006297015–SCV006297345** in ClinVar. This is valuable for interpretation, but the dataset does not establish a universal variant-to-outcome rule. Maternal **germline mosaicism** and a documented male with **somatic PDHA1 mosaicism** complicate counseling. No established protective PDCD allele, disease-specific pathogenic DNA-methylation signature, or recurrent causal aneuploidy was verified. Targeted deletion/duplication assessment may nevertheless be useful when sequencing does not account for an otherwise convincing presentation. (merkevicius2025thegenotypicand pages 4-5, merkevicius2025thegenotypicand pages 1-3, ganetzky2021primarypyruvatedehydrogenase pages 11-13)

## 5. Environmental information

Inherited primary PDCD should not be conflated with **acquired thiamine deficiency** or secondary PDH dysfunction from **TPK1, ECHS1, HIBCH,** and other mitochondrial/cofactor disorders. Infection is a **metabolic stressor**, not an infectious etiology. Carbohydrate load, fasting or poor intake during illness, and exercise can matter clinically; no validated quantitative toxin, pollution, occupational, smoking, or alcohol exposure association specific to primary PDCD was identified. This separation is important because treatments for a secondary cofactor disorder can differ from those for primary PDCD. (ganetzky2021primarypyruvatedehydrogenase pages 3-5, bruhn2024novelsynonymousand pages 1-2, ganetzky2021primarypyruvatedehydrogenase pages 9-11, ganetzky2021primarypyruvatedehydrogenase pages 1-3)

## 6. Mechanism and pathophysiology

**Ordered causal chain**—“demonstrated” identifies measured human or animal findings; “inferred” identifies a biological interpretation rather than a direct disease-specific test:

1. **Pathogenic PDHA1/PDHB/DLAT/DLD/PDHX/PDP1 variants lead to deficient E1 catalysis, E2/E3 function, structural organization, or PDP1-mediated reactivation**, respectively. In a distinct branch, **LONP1 dysfunction can lead to secondary PDH dysregulation together with wider mitochondrial injury**. These variant-to-functional relationships are demonstrated in selected patients or their cells, not for every reported variant. (hannahshmouni2019expandingtheclinical pages 4-6, bedoyan2019anovelnull pages 1-2, pavlupereira2020pyruvatedehydrogenasecomplex pages 1-2, bruhn2024novelsynonymousand pages 1-2)
2. **Reduced active PDHC leads to reduced conversion of mitochondrial pyruvate into acetyl-CoA**, limiting entry of carbohydrate carbon into the tricarboxylic-acid cycle. PDH kinases inactivate E1α by phosphorylation; PDP1 reverses this modification. These are established biochemical relationships, with deficient PDHC activity demonstrated in patient tissues. (stacpoole2026phaseiiitrial pages 1-2, bedoyan2019anovelnull pages 1-2, pavlupereira2020pyruvatedehydrogenasecomplex pages 1-2)
3. **The pyruvate bottleneck branches. Branch A: excess pyruvate leads to lactate formation and alanine production**, resulting in elevated blood/CSF metabolites and sometimes life-threatening acidemia. **Branch B: less pyruvate-derived acetyl-CoA leads to reduced oxidative fuel and biosynthetic carbon supply**; the associated ATP shortfall in an individual human brain is inferred from biochemistry, whereas reduced glucose oxidation and incorporation into fatty acids were directly measured in *Pdha1*-deficient mouse brain. (pavlupereira2020pyruvatedehydrogenasecomplex pages 5-6, ganetzky2021primarypyruvatedehydrogenase pages 1-3, bedoyan2019anovelnull pages 1-2, pliss2013cerebraldevelopmentalabnormalities pages 1-2)
4. **Prenatal and postnatal cerebral energy/biosynthesis insufficiency leads to impaired neural-cell proliferation, migration, and differentiation** in deficient mice and is **inferred** to contribute to human cerebral malformations. Mouse studies directly observed diminished Purkinje-cell dendrites and altered white and gray matter; human fetal neuropathology documents both developmental abnormalities and destructive lesions without itself proving each intermediate biochemical step. (pliss2013cerebraldevelopmentalabnormalities pages 1-2, pirot2016phenotypicandneuropathological pages 10-11)
5. **Developmental injury and/or later metabolic decompensation leads to callosal and cortical abnormalities, basal-ganglia injury, seizures, hypotonia, movement disorders, developmental disability, and sometimes early death**. Clinical associations are directly observed; the precise route from fuel shortage to each individual phenotype remains partly inferred. (debrosse2012spectrumofneurological pages 1-2, savvidou2026neurologicalneurodevelopmentaland pages 1-3, savvidou2026anationwidestudy pages 1-2, pirot2016phenotypicandneuropathological pages 10-11)

The principal annotated pathways are **pyruvate oxidation → acetyl-CoA → TCA cycle/respiratory ATP production**, together with **lactate and alanine metabolism**, **PDK/PDP-dependent PDHC phosphorylation**, and **lipid synthesis during brain development**. A specific Wnt, MAPK, mTOR, or PI3K–AKT cascade is **not established as the initiating mechanism** for this disease. Immune activation and oxidative stress may accompany particular mitochondrial models or LONP1 cases, but no primary autoimmune mechanism was established. Research on nuclear PDHA1-dependent histone acetylation in pluripotent cells is **not evidence that a defined epigenetic lesion causes human PDCD**. Broad disease-specific single-cell, spatial-transcriptomic, proteomic, and lipidomic signatures with clinical validation were not found; clinically useful profiling currently includes metabolic measurements, tissue enzymology, and selected RNA sequencing. (ferriero2013phenylbutyratetherapyfor pages 1-2, bruhn2024novelsynonymousand pages 1-2, hannahshmouni2019expandingtheclinical pages 4-6, pliss2013cerebraldevelopmentalabnormalities pages 1-2, bedoyan2019anovelnull pages 1-2)

**Suggested annotation terms, requiring release-level verification:** GO mitochondrial matrix **GO:0005759** and pyruvate metabolic process **GO:0006090**; PDHC protein-complex and oxidative decarboxylation terms should be mapped against current GO rather than assigned an unverified identifier. Candidate CL concepts include neuronal progenitor, neuron, cerebellar Purkinje cell, oligodendrocyte, skeletal-muscle cell, and cardiomyocyte; **Purkinje neurons and neural precursors have direct model evidence**, whereas naming each cell type as a primary human pathological target would overstate current evidence. Relevant ChEBI entity labels are **pyruvate, lactate, acetyl-CoA, thiamine diphosphate, lipoate, NAD⁺,** and **β-hydroxybutyrate**; exact database IDs were not verified. (pliss2013cerebraldevelopmentalabnormalities pages 1-2, bedoyan2019anovelnull pages 1-2)

## 7. Anatomical structures and localization

**Primary:** the developing and mature **brain**, including cerebral cortex, corpus callosum/white matter, basal ganglia, cerebellum, and sometimes brainstem. **Also affected:** peripheral nerves and skeletal muscle; feeding/bulbar systems; heart and liver in selected subtypes, especially where E3/DLD has wider metabolic effects. **Subcellular site:** the mitochondrial matrix for primary PDHC; LONP1 is also a mitochondrial-matrix protein but has wider proteostasis roles. Candidate UBERON labels are **brain, corpus callosum, basal ganglion, cerebellum, skeletal muscle, peripheral nerve, heart, and liver**; exact UBERON IDs and corresponding CL IDs require ontology lookup. Ventricular enlargement can be asymmetric, while Leigh-like basal-ganglia lesions are commonly bilateral; there is **no universal fixed lateralization**. The fetal MRI figure panels illustrate the anatomical findings, not gene-specific diagnostic proof. (ganetzky2021primarypyruvatedehydrogenase pages 3-5, fortin2024fetalbrainmri media 8659cdcc, ganetzky2021primarypyruvatedehydrogenase pages 1-3, pirot2016phenotypicandneuropathological pages 10-11)

## 8. Temporal development

Presentation ranges from **prenatal abnormalities** through **neonatal lactic acidosis**, infantile developmental impairment or Leigh-like deterioration, to less common **childhood or adult episodic ataxia, dystonia, neuropathy, or myopathy**. In the 891-case PDHA1 dataset, **405/529 (77%)** with recorded onset presented neonatally or in infancy; reported median presentation was **two months in females versus eight months in males**, subject to ascertainment differences. Individual courses may be severe and rapidly fatal, chronic and disabling, or relatively mild with intercurrent episodes. There is no validated universal early/intermediate/end-stage classification or predictable spontaneous remission pattern. Prenatal brain development and early initiation of metabolic support are important opportunities for intervention, but prevention of established malformations by postnatal treatment is unproven. (merkevicius2025thegenotypicand pages 4-5, savvidou2026anationwidestudy pages 1-2, merkevicius2025thegenotypicand pages 1-3, pirot2016phenotypicandneuropathological pages 10-11)

## 9. Inheritance and population

The **2026 population-based Swedish study** found **54 affected individuals**, corresponding to a **birth prevalence of 2.43 per 100,000 live births** (95% CI 1.86–3.17) and **point prevalence of 0.44 per 100,000 residents** (95% CI 0.40–0.65). These are distinct measures; birth prevalence should not be relabelled annual population incidence. A US estimate of approximately **one in 42,000 live births** appears in a 2023-published biomarker paper. Country-to-country comparisons are limited by recognition and case ascertainment. Among Swedish patients, **35/54 were female**; the large international PDHA1 dataset was **53% female**. Neither percentage proves a universal birth sex ratio. (savvidou2026anationwidestudy pages 1-2, verma2024aminoacidratio pages 1-2, merkevicius2025thegenotypicand pages 1-3)

**Counseling:** if a mother carries a PDHA1 pathogenic allele, each pregnancy has a **50% transmission probability**, but a daughter’s severity is unpredictable. If both parents carry a pathogenic allele in the *same* autosomal-recessive gene, each pregnancy has a **25% affected, 50% carrier, 25% neither-allele** probability. A negative maternal blood test does not completely eliminate recurrence risk because germline mosaicism is possible. Disease-specific penetrance and carrier frequency are not reliably quantified; **genetic anticipation is not an established feature**. Reported founder examples include **DLD c.685G>T, p.Gly229Cys** in Ashkenazi Jewish ancestry and **PDHX c.1336C>T, p.Arg446Ter** in Roma ancestry; these are genotype-specific observations, not evidence of ethnicity-specific clinical penetrance. Consanguinity may increase recessive disease risk. (ganetzky2021primarypyruvatedehydrogenase pages 3-5, ganetzky2021primarypyruvatedehydrogenase pages 11-13, ganetzky2021primarypyruvatedehydrogenase pages 13-16)

## 10. Diagnostics and screening

**Clinical approach.** Suspect PDCD with congenital or episodic lactic acidosis plus developmental delay, hypotonia, seizures, movement disorder, or characteristic MRI. Obtain correctly handled **simultaneous lactate and pyruvate**, acid–base profile, plasma amino acids including alanine/proline, urine metabolites, and, when indicated, CSF lactate/pyruvate. In primary PDCD, pyruvate commonly rises **proportionally** to lactate, yielding a **normal or comparatively low lactate:pyruvate ratio, often approximately 10–20**; the Portuguese cohort reported ratios generally **≤16**, lactate **3.0–17.0 mmol/L**, and pyruvate **0.27–0.81 mmol/L**. A single normal sample does **not** exclude intermittent disease, and delayed or improper pyruvate processing can mislead. These measurements are clues, **not stand-alone diagnostic criteria**. In the Swedish cohort CSF lactate was elevated in **all 23 sampled individuals**, a result that should not be extrapolated to every patient. (pavlupereira2020pyruvatedehydrogenasecomplex pages 5-6, savvidou2026anationwidestudy pages 1-2, ganetzky2021primarypyruvatedehydrogenase pages 1-3)

Evaluate **brain MRI**, and use EEG, nerve-conduction/EMG studies, or cardiac investigations as dictated by symptoms. Functional confirmation can include PDHC activity in blood cells, cultured fibroblasts, or skeletal muscle; different tissues may yield different results. In the 13-person Portuguese series, residual activity was **8.5%–30%** of controls, with **30% used as that study’s primary-deficiency cutoff**, not a universal exclusion threshold. In the nationwide Swedish series, the **pyruvate-plus-malate to glutamate-plus-malate oxidation ratio** was abnormal in **33/34** individuals investigated, a specialized diagnostic clue rather than a widely validated screening criterion. (pavlupereira2020pyruvatedehydrogenasecomplex pages 1-2, pavlupereira2020pyruvatedehydrogenasecomplex pages 5-6, savvidou2026anationwidestudy pages 1-2, ganetzky2021primarypyruvatedehydrogenase pages 1-3)

**Genetic confirmation:** order a mitochondrial/pyruvate-metabolism panel containing **PDHA1, PDHB, DLAT, DLD, PDHX, PDP1** and relevant secondary-disease genes when available; use targeted familial-variant testing when a causal allele is already known. **Exome** can identify coding alleles; **genome** can reveal deep-intronic variants; **RNA sequencing and tissue enzyme assays** can adjudicate splice effects or a VUS. Copy-number analysis may be considered if sequencing is inconclusive. Karyotyping, FISH, mitochondrial-DNA sequencing, repeat-expansion assays, liquid biopsy, and epigenomic tests are **not routine confirmatory tests for the defined nuclear-gene primary disorder**, though alternative diagnoses may prompt some of them. (bruhn2024novelsynonymousand pages 1-2, ganetzky2021primarypyruvatedehydrogenase pages 7-9)

**Investigational screening, not universal implementation:** a retrospective study used **plasma**, not universal newborn dried-blood-spot, amino-acid measurements from **201 subjects, including 13 PDCD cases**. **Ala/Lys ≥3.0 AND Ala/Leu ≥5.0** identified **13/13 cases** with **100% sensitivity, approximately 85% specificity, and 31% positive predictive value** in that selected comparison. Earlier dried-blood-spot Ala/Leu and Pro/Leu work should not be assigned those plasma-study performance figures. Independent newborn-population validation and definitive follow-up testing remain necessary. Publication received/accepted in **2023**, appearing in *Molecular Genetics & Genomic Medicine* **2024;12:e2283**: https://doi.org/10.1002/mgg3.2283. (verma2024aminoacidratio pages 8-10, verma2024aminoacidratio pages 1-2)

Key differentials include **pyruvate carboxylase deficiency**, respiratory-chain disorders, acquired thiamine deficiency, and **TPK1/ECHS1/HIBCH-associated secondary PDH dysfunction**. Establishing the actual biochemical/genetic cause *before a restrictive ketogenic intervention* is especially important because treatment appropriateness differs among pyruvate disorders. There is no independently verified single society diagnostic scoring system for all PDCD subtypes. (ganetzky2021primarypyruvatedehydrogenase pages 3-5, bruhn2024novelsynonymousand pages 1-2, ganetzky2021primarypyruvatedehydrogenase pages 5-7)

## 11. Outcome and prognosis

In a historical **59-person** genetically confirmed cohort, **23/59 (39%)** died; **21/23 deaths occurred before age four**, **14/23 before age one**, and **10/23 before three months**. Historical selection bias limits use of those figures as population survival probabilities. In the Swedish population-based cohort, **8/54 (15%)** died during observation; recorded causes were congenital lactic acidosis (**4**), stroke (**2**), and infection (**2**). **97% of affected females** survived versus death in **over 40% of affected males** in that cohort; small sex-specific denominators and referral differences matter. No robust general five- or ten-year survival probability is established from these summaries. (debrosse2012spectrumofneurological pages 1-2, savvidou2026anationwidestudy pages 1-2)

The international PDHA1 analysis reported a **mean survival of 10.9 years among 242 individuals included in its survival analysis**, **not** a universal life expectancy at birth. Reported associations with worse survival included **male sex HR 3.3**, **neonatal presentation HR 5.5**, **frameshift/nonsense variants in a predicted nonsense-mediated-decay region HR 4.0**, and **splice variants HR 2.3**; retrospective mixed-source ascertainment limits individual predictions. Only **36/891 (4%)** in the broader dataset were described as having neither developmental delay nor intellectual disability. A 2012 cohort did **not** establish a reliable genotype–outcome correlation; the newer larger analysis improves group-level counseling without making a particular variant deterministic. Long-term morbidity includes cognition, communication, gait, feeding, epilepsy, neuropathy, and episodic decompensation. (debrosse2012spectrumofneurological pages 1-2, merkevicius2025thegenotypicand pages 1-3, merkevicius2025thegenotypicand pages 10-12)

## 12. Treatment and current implementation

**Practical strategy:** confirm the molecular cause, stabilize acidosis and feeding, involve a metabolic-disease team, then individualize substrate therapy, monitor ketosis and adverse events, treat seizures and other complications, and coordinate developmental rehabilitation. **No verified curative or FDA-approved PDCD-specific pharmacological therapy** was identified in the consulted clinical overview and 2026 trial report. The following suggested NCI Thesaurus (*NCIT*) concepts are **intervention labels, not verified NCIT codes**. (ganetzky2021primarypyruvatedehydrogenase pages 7-9, ganetzky2021primarypyruvatedehydrogenase pages 1-3, stacpoole2026phaseiiitrial pages 1-2)

| Intervention; proposed NCIT-label concept | Mechanism, human evidence, and limitations |
|---|---|
| **Supervised ketogenic diet; “ketogenic diet therapy”** | Provides ketone-derived fuel that partly bypasses defective pyruvate oxidation. In a **19-child** Swedish observational cohort, median treatment was **2.9 years** and median plasma β-hydroxybutyrate **3.3 mmol/L**; reported improvements involved epilepsy, ataxia, speech, sleep, social functioning, and hospitalization frequency. **One patient discontinued because of acute pancreatitis**; poor adherence accompanied relapsing ataxia. In a separate **42-person** 2026 assessment, seizure frequency decreased in **8/9** evaluable treated patients with epilepsy and relapses were reported absent in **15/15** previously affected patients. These are **uncontrolled observations**, not proven comparative response rates. Monitor growth, nutrition, ketosis, acid–base status, and tolerance. (sofou2017ketogenicdietin pages 1-2, savvidou2026neurologicalneurodevelopmentaland pages 1-3, ganetzky2021primarypyruvatedehydrogenase pages 9-11) |
| **Thiamine; “thiamine supplementation”** | Precursor of the E1 cofactor thiamine diphosphate; consider a supervised trial, especially with a potentially cofactor-responsive PDHA1 allele. Response is **variant-dependent** and not a cure. A clinical overview describes **300–1,000 mg/day** divided dosing under specialist direction; this is not a general unsupervised prescription. Distinguish primary PDCD from TPK1-related secondary deficiency. (bruhn2024novelsynonymousand pages 1-2, ganetzky2021primarypyruvatedehydrogenase pages 9-11, pavlupereira2020pyruvatedehydrogenasecomplex pages 1-2) |
| **Sodium dichloroacetate; “dichloroacetate treatment,” investigational** | Inhibits PDH kinase to favor active PDHC. A **34-child phase III randomized crossover trial**, published **22 September 2026**, found **no significant benefit on its prespecified randomized-period motor endpoint (P=0.512)**. Longer-term/open-label analyses reported motor improvement **P=0.002**, plasma-lactate reduction **0.48 mmol/L or 20% (P=0.006)**, and survival exceeding a historical cohort (**P=0.027**). The latter comparisons do **not** overturn the negative primary randomized result. **GSTZ1** haplotypes informed dosing; peripheral neuropathy has limited DCA in other studies. Trial **NCT02616484**: https://clinicaltrials.gov/study/NCT02616484; report: https://doi.org/10.1172/jci.insight.200149. (stacpoole2026phaseiiitrial pages 1-2, NCT02616484 chunk 1) |
| **Sodium/glycerol phenylbutyrate; “phenylbutyrate treatment,” investigational** | Inhibits PDH kinase and raised residual PDHC activity in selected patient fibroblasts; **large PDHA1 deletions with absent protein did not respond** in vitro. Zebrafish rescue is **preclinical**, not clinical efficacy. The completed sodium-phenylbutyrate phase II registration **NCT03734263** enrolled **one** person; a glycerol-phenylbutyrate phase II study **NCT06887777** planned **15**, so neither establishes routine benefit. https://clinicaltrials.gov/study/NCT03734263 and https://clinicaltrials.gov/study/NCT06887777. (ferriero2013phenylbutyratetherapyfor pages 1-2, NCT03734263 chunk 1, ferriero2014phenylbutyrateincreasespyruvate pages 1-2, NCT06887777 chunk 1) |
| **Triheptanoin; “triheptanoin treatment,” investigational** | Anaplerotic dietary intervention under a recruiting **phase I, six-child** study in participants already using a ketogenic diet; no efficacy result should be inferred from registration. **NCT06340685**: https://clinicaltrials.gov/study/NCT06340685. (NCT06340685 chunk 1) |
| **Symptom-directed care; “seizure management,” “nutritional support,” “physical/occupational/speech therapy”** | EEG-guided antiseizure therapy, crisis plans, feeding support and gastrostomy when needed, mobility therapy, and developmental services address disability but do not correct the causal allele. Specific antiseizure drug superiority or a surgical cure was not established. (savvidou2026neurologicalneurodevelopmentaland pages 1-3, ganetzky2021primarypyruvatedehydrogenase pages 9-11, ganetzky2021primarypyruvatedehydrogenase pages 7-9) |

**Other modalities:** no disease-specific approved gene replacement/editing, RNA therapy, cell therapy, immunotherapy, or corrective surgery was established. Treatment experiments in cell lines and animals must not be recorded as effective clinical treatment. For DLD-related disease, the broader enzyme defect can require **different individualized dietary and cofactor management**; this report does not assume a PDHA1 regimen applies uniformly to DLD. (ferriero2013phenylbutyratetherapyfor pages 1-2, ganetzky2021primarypyruvatedehydrogenase pages 3-5, ganetzky2021primarypyruvatedehydrogenase pages 7-9)

## 13. Prevention

**Primary prevention of the inherited lesion** is not achieved by vaccination, infection control, or lifestyle change. After a molecular diagnosis, **genetic counseling**, targeted testing of at-risk relatives, and optional **prenatal or preimplantation genetic testing** can inform reproductive decisions; they do not change penetrance in a fetus that inherited a causal genotype. **Secondary prevention** consists of recognizing symptoms early, considering targeted family testing, and investigating candidate biochemical newborn-screening strategies; the amino-acid-ratio method is not equivalent to an established universal program. **Tertiary prevention** comprises specialist-supervised diet, illness/crisis plans, ketosis and acid–base monitoring, seizure control, and rehabilitation. Routine immunizations can reduce infection exposures as general health care, but there is **no PDCD-specific vaccine or pathogen-directed prophylaxis**. (verma2024aminoacidratio pages 8-10, sofou2017ketogenicdietin pages 1-2, ganetzky2021primarypyruvatedehydrogenase pages 9-11, ganetzky2021primarypyruvatedehydrogenase pages 13-16)

## 14. Other species and naturally occurring disease

The affected human species is **Homo sapiens (NCBI Taxon 9606)**. Orthologous PDHC-system genes support comparative study in **Mus musculus (10090)** and **Danio rerio (7955)**. A publication titled *Identification of a canine model of pyruvate dehydrogenase phosphatase 1 deficiency* was identified bibliographically (**Cameron and colleagues, 2007**, https://doi.org/10.1016/j.ymgme.2006.09.011), but its primary text was not accessible here: a breed, VBO identifier, variant, veterinary frequency, and phenotype should therefore **not** be entered without verifying that report. Exact animal ortholog NCBI Gene IDs and VBO identifiers were not verified. This inherited metabolic condition has **no zoonotic transmission**. (pliss2013cerebraldevelopmentalabnormalities pages 1-2, bedoyan2019anovelnull pages 1-2)

## 15. Experimental models and research uses

**Mouse, primary genetic model:** disrupting X-linked *Pdha1* caused prenatal death in male embryos and surviving mosaic heterozygous females with reduced PDHC activity; approximately **40% of cells** in examined brain regions were PDH-negative. Mouse brain slices had reduced glucose oxidation and glucose-carbon incorporation into fatty acids, and developing brains showed fewer or less mature neuronal populations and abnormal Purkinje dendrites. This directly models developmental energy and biosynthesis deficits, but a mouse null allele does not represent the whole spectrum of viable human missense or splice alleles. *Pliss et al.*, *PLoS ONE*, **June 2013**, https://doi.org/10.1371/journal.pone.0067473. (pliss2013cerebraldevelopmentalabnormalities pages 1-2)

**Zebrafish and human-cell systems:** the *noam631* zebrafish PDHC-deficiency model had morphological, locomotor, and biochemical abnormalities partly rescued by phenylbutyrate; patient fibroblasts permitted defect-specific assessment of enzyme activity, phosphorylation, and treatment response. These models support mechanism and candidate-drug screening, **not demonstrated human outcome improvement**. *Ferriero et al.*, *Science Translational Medicine*, **March 2013**, https://doi.org/10.1126/scitranslmed.3004986; follow-up fibroblast study **June 2014**, https://doi.org/10.1002/acn3.73. The 2024 blood/fibroblast RNA work additionally illustrates why one cell type may not capture another tissue’s splice defect. Model databases for subsequent variant-level annotation include **MGI** and **ZFIN**; no accession number was verified here. (ferriero2013phenylbutyratetherapyfor pages 1-2, ferriero2014phenylbutyrateincreasespyruvate pages 1-2, bruhn2024novelsynonymousand pages 1-2)

### Exact, source-attributed abstract excerpts

* **Female carriers, human study, 2024:** “We identified seven female PDHA1 carriers from five families. Five of them exhibited clinical features of the disease and were previously undiagnosed.” https://doi.org/10.1111/ene.16283. (savvidou2024manifestationsofx‐linked pages 1-2)
* **Splice variants, human molecular study, 2024:** “The splice defects in PDHA1 were more pronounced in cultured fibroblasts than in blood.” https://doi.org/10.1155/2024/1611838. (bruhn2024novelsynonymousand pages 1-2)
* **Population epidemiology, human cohort, 2026:** “A total of 54 patients (35 female patients) were identified, corresponding to a birth prevalence of 2.43 per 100,000 live births.” https://doi.org/10.1212/WNL.0000000000214924. (savvidou2026anationwidestudy pages 1-2)
* **Controlled DCA trial, human study, 2026:** “The primary endpoint, ObsROmotor, was not statistically significantly different between the treatment and placebo groups (P = 0.512).” https://doi.org/10.1172/jci.insight.200149. (stacpoole2026phaseiiitrial pages 1-2)
* **Developmental mechanism, mouse study, 2013:** “cell proliferation, migration and differentiation into neurons by newly generated cells were reduced”. https://doi.org/10.1371/journal.pone.0067473. (pliss2013cerebraldevelopmentalabnormalities pages 1-2)

**Evidence and curation cautions:** Assign cohort percentages only to their specified denominator and gene spectrum. Fortin’s 10-fetus imaging cohort includes **one secondary TPK1 case**; the 891-person survival and variant dataset is **PDHA1-specific**; LONP1-associated abnormal PDH activity is not equivalent to a primary PDHC-component mutation. The 2026 DCA trial’s negative randomized primary endpoint must accompany its favorable exploratory/long-term findings. HPO, GO, CL, UBERON, CHEBI, HGNC, and NCIT labels above are *suggestions* unless an accession was explicitly verified; unverified identifiers, OMIM numbers, allele frequencies, and PMID values have deliberately not been invented. (bruhn2024novelsynonymousand pages 1-2, hannahshmouni2019expandingtheclinical pages 4-6, fortin2024fetalbrainmri pages 8-11, stacpoole2026phaseiiitrial pages 1-2, merkevicius2025thegenotypicand pages 1-3)

References

1. (savvidou2026anationwidestudy pages 1-2): Antri Savvidou, Kalliopi Sofou, Sofia Thunström, Sofia Ygberg, Erik A. Eklund, Karin Naess, Gittan Kollberg, and Niklas Darin. A nationwide study of pyruvate dehydrogenase complex deficiency in sweden. Neurology, May 2026. URL: https://doi.org/10.1212/wnl.0000000000214924, doi:10.1212/wnl.0000000000214924. This article has 3 citations and is from a highest quality peer-reviewed journal.

2. (bruhn2024novelsynonymousand pages 1-2): Helene Bruhn, Karin Naess, Sofia Ygberg, Lucía Peña-Pérez, Nicole Lesko, Rolf Wibom, Christoph Freyer, Henrik Stranneheim, Anna Wedell, and Anna Wredenberg. Novel synonymous and deep intronic variants causing primary and secondary pyruvate dehydrogenase complex deficiency. Human Mutation, 2024:1-16, Mar 2024. URL: https://doi.org/10.1155/2024/1611838, doi:10.1155/2024/1611838. This article has 5 citations and is from a domain leading peer-reviewed journal.

3. (hannahshmouni2019expandingtheclinical pages 4-6): Fady Hannah-Shmouni, Lauren MacNeil, Lauren Brady, Mats I. Nilsson, and Mark Tarnopolsky. Expanding the clinical spectrum of lonp1-related mitochondrial cytopathy. Frontiers in Neurology, Oct 2019. URL: https://doi.org/10.3389/fneur.2019.00981, doi:10.3389/fneur.2019.00981. This article has 19 citations and is from a peer-reviewed journal.

4. (ganetzky2021primarypyruvatedehydrogenase pages 1-3): R Ganetzky, EM McCormick, and MJ Falk. Primary pyruvate dehydrogenase complex deficiency overview. Unknown journal, 2021.

5. (pavlupereira2020pyruvatedehydrogenasecomplex pages 1-2): Hana Pavlu-Pereira, Maria João Silva, Cristina Florindo, Sílvia Sequeira, Ana Cristina Ferreira, Sofia Duarte, Ana Luísa Rodrigues, Patrícia Janeiro, Anabela Oliveira, Daniel Gomes, Anabela Bandeira, Esmeralda Martins, Roseli Gomes, Sérgia Soares, Isabel Tavares de Almeida, João B. Vicente, and Isabel Rivera. Pyruvate dehydrogenase complex deficiency: updating the clinical, metabolic and mutational landscapes in a cohort of portuguese patients. Orphanet Journal of Rare Diseases, Oct 2020. URL: https://doi.org/10.1186/s13023-020-01586-3, doi:10.1186/s13023-020-01586-3. This article has 60 citations and is from a peer-reviewed journal.

6. (NCT03056794 chunk 2): Jirair Krikor Bedoyan. Natural History and Advanced Genetic Study of Pyruvate Dehydrogenase Complex Deficiencies. University of Pittsburgh. 2015. ClinicalTrials.gov Identifier: NCT03056794

7. (ganetzky2021primarypyruvatedehydrogenase pages 3-5): R Ganetzky, EM McCormick, and MJ Falk. Primary pyruvate dehydrogenase complex deficiency overview. Unknown journal, 2021.

8. (ganetzky2021primarypyruvatedehydrogenasea pages 3-5): R Ganetzky, EM McCormick, and MJ Falk. Primary pyruvate dehydrogenase complex deficiency overview. Unknown journal, 2021.

9. (bedoyan2019anovelnull pages 1-2): Jirair K. Bedoyan, Leah Hecht, Shulin Zhang, Stacey Tarrant, Ann Bergin, Didem Demirbas, Edward Yang, Ha Kyung Shin, George J. Grahame, Suzanne D. DeBrosse, Charles L. Hoppel, Douglas S. Kerr, and Gerard T. Berry. A novel null mutation in the pyruvate dehydrogenase phosphatase catalytic subunit gene (<i>pdp1</i>) causing pyruvate dehydrogenase complex deficiency. Jun 2019. URL: https://doi.org/10.1002/jmd2.12054, doi:10.1002/jmd2.12054. This article has 14 citations and is from a peer-reviewed journal.

10. (ganetzky2021primarypyruvatedehydrogenase pages 11-13): R Ganetzky, EM McCormick, and MJ Falk. Primary pyruvate dehydrogenase complex deficiency overview. Unknown journal, 2021.

11. (savvidou2024manifestationsofx‐linked pages 1-2): Antri Savvidou, Kalliopi Sofou, Erik A. Eklund, Johan Aronsson, and Niklas Darin. Manifestations of x‐linked pyruvate dehydrogenase complex deficiency in female pdha1 carriers. European Journal of Neurology, Mar 2024. URL: https://doi.org/10.1111/ene.16283, doi:10.1111/ene.16283. This article has 14 citations and is from a domain leading peer-reviewed journal.

12. (merkevicius2025thegenotypicand pages 1-3): Kajus Merkevicius, Dmitrii Smirnov, Lea D Schlieben, Rebecca Ganetzky, René G Feichtinger, Huafang Jiang, Fang Fang, Tomohiro Ebihara, Kei Murayama, Giulia Ferrera, Anna Ardissone, Dariusz Rokicki, Dorota Wesol-Kucharska, Sabine Schröder, Peter Bauer, Aida Bertoli-Avella, Elsebeth Østergaard, Peter Freisinger, Mirian C H Janssen, Matias Wagner, Omar Abouyousef, Bader Alhaddad, Lama AlAbdi, Fowzan Alkuraya, Charlotte L Alston, Anna Baghdasaryan, Diana Barca, Ivo Barić, Marcello Bellusci, Andrea Bevot, Eugen Boltshauser, Ingo Borggraefe, Juliette Bouchereau, Claudio Bruno, Birute Burnyte, Amy Calhoun, Kari Casas, Mahmut Coker, Ellen Crushell, Pascal De Lonlay, Carlo Dionisi-Vici, Felix Distelmaier, Marni J Falk, Ana Cristina Ferreira, Carlos R Ferreira, Can Ficicioglu, Gulden Fatma Gokçay, Johannes Häberle, Oliver Heath, Albrecht Hellenschmidt, Julia Hoefele, Georg F Hoffmann, Tomas Honzik, Martina Huemer, Patrícia Janeiro, Amel Karaa, Çiğdem Seher Kasapkara, Ilse Kern, Joerg Klepper, Thomas Klopstock, Ina Knerr, Johannes Koch, Zita Krumina, Costanza Lamperti, Elise Lebigot, Zhimei Liu, Esther M Maier, Diego Martinelli, Robert McFarland, Bryce Mendelsohn, Maria Judit Molnar, Helen Mundy, Marie Cecile Nassogne, Anabela Oliveira, Katrin Õunap, Chiara Panicucci, Sumit Parikh, Heidi Peters, Samia Pichard, Barbara Plecko, Danijela P Ramadža, Gabriela M Repetto, Isabel Rivera, Richard J Rodenburg, Alessandro Rossi, Manuel Schiff, Kathrin Seidemann, Wendy E Smith, Sérgia Soares, Barbara Siri, Katja Steinbrucker, Pasquale Striano, Jolanta Sykut-Cegielska, Galit Tal, Robert W Taylor, Konstantinos Tsiakas, Sema Kalkan Ucar, Eva Hoytema van Konijnenburg, Mathias Woidy, Joy Yaplito-Lee, Yilmaz Yildiz, Martin Zenker, Petra Zsidegh, Dominik Westphal, Wolfgang Sperl, Thomas Meitinger, Garry K Brown, Holger Prokisch, Johannes A Mayr, and Saskia B Wortmann. The genotypic and phenotypic landscape of <i>pdha1</i> -related pyruvate dehydrogenase complex deficiency. Brain, 149:2344-2362, Nov 2025. URL: https://doi.org/10.1093/brain/awaf430, doi:10.1093/brain/awaf430. This article has 12 citations and is from a highest quality peer-reviewed journal.

13. (sofou2017ketogenicdietin pages 1-2): Kalliopi Sofou, Maria Dahlin, Tove Hallböök, Marie Lindefeldt, Gerd Viggedal, and Niklas Darin. Ketogenic diet in pyruvate dehydrogenase complex deficiency: short- and long-term outcomes. Journal of Inherited Metabolic Disease, 40:237-245, Jan 2017. URL: https://doi.org/10.1007/s10545-016-0011-5, doi:10.1007/s10545-016-0011-5. This article has 223 citations and is from a peer-reviewed journal.

14. (ganetzky2021primarypyruvatedehydrogenase pages 9-11): R Ganetzky, EM McCormick, and MJ Falk. Primary pyruvate dehydrogenase complex deficiency overview. Unknown journal, 2021.

15. (ganetzky2021primarypyruvatedehydrogenase pages 7-9): R Ganetzky, EM McCormick, and MJ Falk. Primary pyruvate dehydrogenase complex deficiency overview. Unknown journal, 2021.

16. (debrosse2012spectrumofneurological pages 1-2): Suzanne D. DeBrosse, Kazuki Okajima, Shulin Zhang, Ghunwa Nakouzi, Christine L. Schmotzer, Marilyn Lusk-Kopp, Mary Beth Frohnapfel, George Grahame, and Douglas S. Kerr. Spectrum of neurological and survival outcomes in pyruvate dehydrogenase complex (pdc) deficiency: lack of correlation with genotype. Molecular genetics and metabolism, 107 3:394-402, Nov 2012. URL: https://doi.org/10.1016/j.ymgme.2012.09.001, doi:10.1016/j.ymgme.2012.09.001. This article has 152 citations and is from a peer-reviewed journal.

17. (savvidou2026neurologicalneurodevelopmentaland pages 1-3): Antri Savvidou, Colin Reilly, Kalliopi Sofou, Sofia Ygberg, Erik A. Eklund, Karin Naess, and Niklas Darin. Neurological, neurodevelopmental and treatment outcomes in patients with pyruvate dehydrogenase complex deficiency. Annals of Clinical and Translational Neurology, Aug 2026. URL: https://doi.org/10.1002/acn3.70510, doi:10.1002/acn3.70510. This article has 0 citations and is from a peer-reviewed journal.

18. (merkevicius2025thegenotypicand pages 10-12): Kajus Merkevicius, Dmitrii Smirnov, Lea D Schlieben, Rebecca Ganetzky, René G Feichtinger, Huafang Jiang, Fang Fang, Tomohiro Ebihara, Kei Murayama, Giulia Ferrera, Anna Ardissone, Dariusz Rokicki, Dorota Wesol-Kucharska, Sabine Schröder, Peter Bauer, Aida Bertoli-Avella, Elsebeth Østergaard, Peter Freisinger, Mirian C H Janssen, Matias Wagner, Omar Abouyousef, Bader Alhaddad, Lama AlAbdi, Fowzan Alkuraya, Charlotte L Alston, Anna Baghdasaryan, Diana Barca, Ivo Barić, Marcello Bellusci, Andrea Bevot, Eugen Boltshauser, Ingo Borggraefe, Juliette Bouchereau, Claudio Bruno, Birute Burnyte, Amy Calhoun, Kari Casas, Mahmut Coker, Ellen Crushell, Pascal De Lonlay, Carlo Dionisi-Vici, Felix Distelmaier, Marni J Falk, Ana Cristina Ferreira, Carlos R Ferreira, Can Ficicioglu, Gulden Fatma Gokçay, Johannes Häberle, Oliver Heath, Albrecht Hellenschmidt, Julia Hoefele, Georg F Hoffmann, Tomas Honzik, Martina Huemer, Patrícia Janeiro, Amel Karaa, Çiğdem Seher Kasapkara, Ilse Kern, Joerg Klepper, Thomas Klopstock, Ina Knerr, Johannes Koch, Zita Krumina, Costanza Lamperti, Elise Lebigot, Zhimei Liu, Esther M Maier, Diego Martinelli, Robert McFarland, Bryce Mendelsohn, Maria Judit Molnar, Helen Mundy, Marie Cecile Nassogne, Anabela Oliveira, Katrin Õunap, Chiara Panicucci, Sumit Parikh, Heidi Peters, Samia Pichard, Barbara Plecko, Danijela P Ramadža, Gabriela M Repetto, Isabel Rivera, Richard J Rodenburg, Alessandro Rossi, Manuel Schiff, Kathrin Seidemann, Wendy E Smith, Sérgia Soares, Barbara Siri, Katja Steinbrucker, Pasquale Striano, Jolanta Sykut-Cegielska, Galit Tal, Robert W Taylor, Konstantinos Tsiakas, Sema Kalkan Ucar, Eva Hoytema van Konijnenburg, Mathias Woidy, Joy Yaplito-Lee, Yilmaz Yildiz, Martin Zenker, Petra Zsidegh, Dominik Westphal, Wolfgang Sperl, Thomas Meitinger, Garry K Brown, Holger Prokisch, Johannes A Mayr, and Saskia B Wortmann. The genotypic and phenotypic landscape of <i>pdha1</i> -related pyruvate dehydrogenase complex deficiency. Brain, 149:2344-2362, Nov 2025. URL: https://doi.org/10.1093/brain/awaf430, doi:10.1093/brain/awaf430. This article has 12 citations and is from a highest quality peer-reviewed journal.

19. (fortin2024fetalbrainmri pages 1-5): Olivier Fortin, Kelsey Christoffel, Abdullah B. Shoaib, Charu Venkatesan, Kate Cilli, Jason W. Schroeder, Cesar Alves, Rebecca D. Ganetzky, and Jamie L. Fraser. Fetal brain mri abnormalities in pyruvate dehydrogenase complex deficiency. Neurology, Aug 2024. URL: https://doi.org/10.1212/wnl.0000000000209728, doi:10.1212/wnl.0000000000209728. This article has 22 citations and is from a highest quality peer-reviewed journal.

20. (fortin2024fetalbrainmri media 8659cdcc): Olivier Fortin, Kelsey Christoffel, Abdullah B. Shoaib, Charu Venkatesan, Kate Cilli, Jason W. Schroeder, Cesar Alves, Rebecca D. Ganetzky, and Jamie L. Fraser. Fetal brain mri abnormalities in pyruvate dehydrogenase complex deficiency. Neurology, Aug 2024. URL: https://doi.org/10.1212/wnl.0000000000209728, doi:10.1212/wnl.0000000000209728. This article has 22 citations and is from a highest quality peer-reviewed journal.

21. (fortin2024fetalbrainmri pages 8-11): Olivier Fortin, Kelsey Christoffel, Abdullah B. Shoaib, Charu Venkatesan, Kate Cilli, Jason W. Schroeder, Cesar Alves, Rebecca D. Ganetzky, and Jamie L. Fraser. Fetal brain mri abnormalities in pyruvate dehydrogenase complex deficiency. Neurology, Aug 2024. URL: https://doi.org/10.1212/wnl.0000000000209728, doi:10.1212/wnl.0000000000209728. This article has 22 citations and is from a highest quality peer-reviewed journal.

22. (ganetzky2021primarypyruvatedehydrogenase pages 13-16): R Ganetzky, EM McCormick, and MJ Falk. Primary pyruvate dehydrogenase complex deficiency overview. Unknown journal, 2021.

23. (besse2020lonp1denovo pages 1-5): Arnaud Besse, Daniel Brezavar, Jennifer Hanson, Austin Larson, and Penelope E. Bonnen. Lonp1 de novo dominant mutation causes mitochondrial encephalopathy with loss of lonp1 chaperone activity and excessive lonp1 proteolytic activity. Mar 2020. URL: https://doi.org/10.1016/j.mito.2020.01.004, doi:10.1016/j.mito.2020.01.004. This article has 33 citations and is from a peer-reviewed journal.

24. (strauss2015codassyndromeis pages 1-2): Kevin A. Strauss, Robert N. Jinks, Erik G. Puffenberger, Sundararajan Venkatesh, Kamalendra Singh, Iteen Cheng, Natalie Mikita, Jayapalraja Thilagavathi, Jae Lee, Stefan Sarafianos, Abigail Benkert, Alanna Koehler, Anni Zhu, Victoria Trovillion, Madeleine McGlincy, Thierry Morlet, Matthew Deardorff, A. Micheil Innes, Chitra Prasad, Albert E. Chudley, Irene Nga Wing Lee, and Carolyn K. Suzuki. Codas syndrome is associated with mutations of lonp1, encoding mitochondrial aaa+ lon protease. American journal of human genetics, 96 1:121-35, Jan 2015. URL: https://doi.org/10.1016/j.ajhg.2014.12.003, doi:10.1016/j.ajhg.2014.12.003. This article has 210 citations and is from a highest quality peer-reviewed journal.

25. (merkevicius2025thegenotypicand pages 4-5): Kajus Merkevicius, Dmitrii Smirnov, Lea D Schlieben, Rebecca Ganetzky, René G Feichtinger, Huafang Jiang, Fang Fang, Tomohiro Ebihara, Kei Murayama, Giulia Ferrera, Anna Ardissone, Dariusz Rokicki, Dorota Wesol-Kucharska, Sabine Schröder, Peter Bauer, Aida Bertoli-Avella, Elsebeth Østergaard, Peter Freisinger, Mirian C H Janssen, Matias Wagner, Omar Abouyousef, Bader Alhaddad, Lama AlAbdi, Fowzan Alkuraya, Charlotte L Alston, Anna Baghdasaryan, Diana Barca, Ivo Barić, Marcello Bellusci, Andrea Bevot, Eugen Boltshauser, Ingo Borggraefe, Juliette Bouchereau, Claudio Bruno, Birute Burnyte, Amy Calhoun, Kari Casas, Mahmut Coker, Ellen Crushell, Pascal De Lonlay, Carlo Dionisi-Vici, Felix Distelmaier, Marni J Falk, Ana Cristina Ferreira, Carlos R Ferreira, Can Ficicioglu, Gulden Fatma Gokçay, Johannes Häberle, Oliver Heath, Albrecht Hellenschmidt, Julia Hoefele, Georg F Hoffmann, Tomas Honzik, Martina Huemer, Patrícia Janeiro, Amel Karaa, Çiğdem Seher Kasapkara, Ilse Kern, Joerg Klepper, Thomas Klopstock, Ina Knerr, Johannes Koch, Zita Krumina, Costanza Lamperti, Elise Lebigot, Zhimei Liu, Esther M Maier, Diego Martinelli, Robert McFarland, Bryce Mendelsohn, Maria Judit Molnar, Helen Mundy, Marie Cecile Nassogne, Anabela Oliveira, Katrin Õunap, Chiara Panicucci, Sumit Parikh, Heidi Peters, Samia Pichard, Barbara Plecko, Danijela P Ramadža, Gabriela M Repetto, Isabel Rivera, Richard J Rodenburg, Alessandro Rossi, Manuel Schiff, Kathrin Seidemann, Wendy E Smith, Sérgia Soares, Barbara Siri, Katja Steinbrucker, Pasquale Striano, Jolanta Sykut-Cegielska, Galit Tal, Robert W Taylor, Konstantinos Tsiakas, Sema Kalkan Ucar, Eva Hoytema van Konijnenburg, Mathias Woidy, Joy Yaplito-Lee, Yilmaz Yildiz, Martin Zenker, Petra Zsidegh, Dominik Westphal, Wolfgang Sperl, Thomas Meitinger, Garry K Brown, Holger Prokisch, Johannes A Mayr, and Saskia B Wortmann. The genotypic and phenotypic landscape of <i>pdha1</i> -related pyruvate dehydrogenase complex deficiency. Brain, 149:2344-2362, Nov 2025. URL: https://doi.org/10.1093/brain/awaf430, doi:10.1093/brain/awaf430. This article has 12 citations and is from a highest quality peer-reviewed journal.

26. (stacpoole2026phaseiiitrial pages 1-2): Peter W. Stacpoole, Jose E. Abdenur, Jirair K. Bedoyan, Lorenzo Botto, Gregory M. Enns, Marni J. Falk, Rebecca Ganetzky, Cheryl Garganta, Kevin Glinton, Andrea Gropman, Sharon Hamm, Eugenia Henry, Nicola Longo, Richard Neiberger, Russell P. Saneto, Fernando Scaglia, Sub H. Subramony, Jerry Vockley, and Richard E. Wagner. Phase iii trial of sodium dichloroacetate for pyruvate dehydrogenase complex deficiency in children. Sep 2026. URL: https://doi.org/10.1172/jci.insight.200149, doi:10.1172/jci.insight.200149. This article has 1 citations and is from a domain leading peer-reviewed journal.

27. (pavlupereira2020pyruvatedehydrogenasecomplex pages 5-6): Hana Pavlu-Pereira, Maria João Silva, Cristina Florindo, Sílvia Sequeira, Ana Cristina Ferreira, Sofia Duarte, Ana Luísa Rodrigues, Patrícia Janeiro, Anabela Oliveira, Daniel Gomes, Anabela Bandeira, Esmeralda Martins, Roseli Gomes, Sérgia Soares, Isabel Tavares de Almeida, João B. Vicente, and Isabel Rivera. Pyruvate dehydrogenase complex deficiency: updating the clinical, metabolic and mutational landscapes in a cohort of portuguese patients. Orphanet Journal of Rare Diseases, Oct 2020. URL: https://doi.org/10.1186/s13023-020-01586-3, doi:10.1186/s13023-020-01586-3. This article has 60 citations and is from a peer-reviewed journal.

28. (pliss2013cerebraldevelopmentalabnormalities pages 1-2): Lioudmila Pliss, Kathryn A. Hausknecht, Michal K. Stachowiak, Cynthia A. Dlugos, Jerry B. Richards, and Mulchand S. Patel. Cerebral developmental abnormalities in a mouse with systemic pyruvate dehydrogenase deficiency. PLoS ONE, 8:e67473, Jun 2013. URL: https://doi.org/10.1371/journal.pone.0067473, doi:10.1371/journal.pone.0067473. This article has 33 citations and is from a peer-reviewed journal.

29. (pirot2016phenotypicandneuropathological pages 10-11): Nathalie Pirot, Marie Crahes, Homa Adle-Biassette, Anais Soares, Martine Bucourt, Audrey Boutron, Lionel Carbillon, Cyril Mignot, Laetitia Trestard, Soumeya Bekri, and Annie Laquerrière. Phenotypic and neuropathological characterization of fetal pyruvate dehydrogenase deficiency. Journal of Neuropathology & Experimental Neurology, 75:227–238, Mar 2016. URL: https://doi.org/10.1093/jnen/nlv022, doi:10.1093/jnen/nlv022. This article has 54 citations and is from a peer-reviewed journal.

30. (ferriero2013phenylbutyratetherapyfor pages 1-2): Rosa Ferriero, Giuseppe Manco, Eleonora Lamantea, Edoardo Nusco, Maria I. Ferrante, Paolo Sordino, Peter W. Stacpoole, Brendan Lee, Massimo Zeviani, and Nicola Brunetti-Pierri. Phenylbutyrate therapy for pyruvate dehydrogenase complex deficiency and lactic acidosis. Science Translational Medicine, 5:175ra31-175ra31, Mar 2013. URL: https://doi.org/10.1126/scitranslmed.3004986, doi:10.1126/scitranslmed.3004986. This article has 88 citations and is from a highest quality peer-reviewed journal.

31. (verma2024aminoacidratio pages 1-2): Anisha Verma, April N. Lehman, Hatice Gokcan, Lorna Cropcho, Danielle Black, Steven F. Dobrowolski, Jerry Vockley, and Jirair K. Bedoyan. Amino acid ratio combinations as biomarkers for discriminating patients with pyruvate dehydrogenase complex deficiency from other inborn errors of metabolism. Molecular Genetics & Genomic Medicine, Sep 2023. URL: https://doi.org/10.1002/mgg3.2283, doi:10.1002/mgg3.2283. This article has 9 citations and is from a peer-reviewed journal.

32. (verma2024aminoacidratio pages 8-10): Anisha Verma, April N. Lehman, Hatice Gokcan, Lorna Cropcho, Danielle Black, Steven F. Dobrowolski, Jerry Vockley, and Jirair K. Bedoyan. Amino acid ratio combinations as biomarkers for discriminating patients with pyruvate dehydrogenase complex deficiency from other inborn errors of metabolism. Molecular Genetics & Genomic Medicine, Sep 2023. URL: https://doi.org/10.1002/mgg3.2283, doi:10.1002/mgg3.2283. This article has 9 citations and is from a peer-reviewed journal.

33. (ganetzky2021primarypyruvatedehydrogenase pages 5-7): R Ganetzky, EM McCormick, and MJ Falk. Primary pyruvate dehydrogenase complex deficiency overview. Unknown journal, 2021.

34. (NCT02616484 chunk 1):  Trial of Dichloroacetate in Pyruvate Dehydrogenase Complex Deficiency:. Saol Therapeutics Inc. 2020. ClinicalTrials.gov Identifier: NCT02616484

35. (NCT03734263 chunk 1): Nicola Brunetti-Pierri. Use of Phenylbutyrate Therapy for Patients With Pyruvate Dehydrogenase Complex Deficiency.. Fondazione Telethon. 2018. ClinicalTrials.gov Identifier: NCT03734263

36. (ferriero2014phenylbutyrateincreasespyruvate pages 1-2): Rosa Ferriero, Audrey Boutron, Michele Brivet, Douglas Kerr, Eva Morava, Richard J. Rodenburg, Luisa Bonafé, Matthias R. Baumgartner, Yair Anikster, Nancy E. Braverman, and Nicola Brunetti‐Pierri. Phenylbutyrate increases pyruvate dehydrogenase complex activity in cells harboring a variety of defects. Annals of Clinical and Translational Neurology, 1:462-470, Jun 2014. URL: https://doi.org/10.1002/acn3.73, doi:10.1002/acn3.73. This article has 27 citations and is from a peer-reviewed journal.

37. (NCT06887777 chunk 1):  Efficacy and Safety of the Treatment of Pyruvate Dehydrogenase Deficiency Patients With Glycerol Phenylbutyrate (RAVICTI). Assistance Publique - Hôpitaux de Paris. 2025. ClinicalTrials.gov Identifier: NCT06887777

38. (NCT06340685 chunk 1): Jirair Krikor Bedoyan. Triheptanoin for Children With Primary-Specific Pyruvate Dehydrogenase Complex (PDC) Deficiency. Jirair Krikor Bedoyan. 2024. ClinicalTrials.gov Identifier: NCT06340685

## Artifacts

![## Context ID: pqac-00000033 The provided fetal MRI panels from Figure 3 and Figure 4 demonstrate second-trimester cystic ganglionic eminences and corpus callos](report_artifacts/image-1.png)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 23 |
| Resolved | 22 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| References weighed for topical relevance | 22 |
| On topic | 6 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1212/WNL.0000000000214924` (1 mention) - Identifier did not resolve to a record

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 13 |
| Resolved | 12 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Terms whose name was checked | 1 |
| Terms named correctly | 0 |
| Terms named as a **different** term | 1 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0019169` (3 mentions) - the report calls it "if available"; MONDO calls it **pyruvate dehydrogenase deficiency**
