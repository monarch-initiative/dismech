---
provider: perplexity
model: sonar-deep-research
cached: false
start_time: '2026-12-05T11:36:04.103872'
end_time: '2026-12-05T11:40:58.045228'
duration_seconds: 293.94
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: UQCRFS1-Related Mitochondrial Complex III Deficiency
  mondo_id: MONDO:0032909
  category: Mendelian
  causal_genes: UQCRFS1
  omim_id: OMIM:618775
  synonyms: mitochondrial complex III deficiency nuclear type 10; MC3DN10
provider_config:
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    reasoning_effort: medium
    search_domain_filter: []
    return_citations: true
    temperature: 0.0
citation_count: 19
reference_validation:
  total_references: 2
  verified: 2
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 2
  on_topic: 2
  validator_version: 0.8.0
term_validation:
  total_terms: 37
  verified: 35
  not_found: 0
  obsolete: 2
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 28
  labels_matching: 19
  labels_mismatched: 3
  mislabelled_terms:
  - term_id: HP:0007413
    reported_labels:
    - Alopecia totalis
    ontology_label: Nevus flammeus of the forehead
  - term_id: UBERON:0004270
    reported_labels:
    - scalp
    ontology_label: lower leg connective tissue
  - term_id: NCIT:C769
    reported_labels:
    - Coenzyme Q10
    ontology_label: Prednisolone
  labels_variant: 6
  obsolete_terms:
  - term_id: GO:0005750
    ontology_label: obsolete mitochondrial respiratory chain complex III
    replaced_by: GO:0045275
  - term_id: UBERON:0002253
    ontology_label: UBERON_0002253
    replaced_by: UBERON:0002244
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** UQCRFS1-Related Mitochondrial Complex III Deficiency
- **MONDO ID:** MONDO:0032909 (if available)
- **Causal gene(s):** UQCRFS1
- **OMIM:** OMIM:618775
- **Synonyms:** mitochondrial complex III deficiency nuclear type 10; MC3DN10
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **UQCRFS1-Related Mitochondrial Complex III Deficiency** covering all of the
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

# UQCRFS1-Related Mitochondrial Complex III Deficiency (MC3DN10): A Comprehensive Review

UQCRFS1-related mitochondrial complex III deficiency is a very rare autosomal recessive mitochondrial disorder caused by biallelic pathogenic variants in the nuclear gene **UQCRFS1**, which encodes the Rieske iron–sulfur protein of mitochondrial respiratory chain complex III (ubiquinol–cytochrome c oxidoreductase).[1][2][5] This disease, also known as mitochondrial complex III deficiency, nuclear type 10 (MC3DN10), is characterized, based on currently published cases, by severe early-onset lactic acidosis, fetal and neonatal bradycardia, hypertrophic cardiomyopathy, hypotonia, and a striking dermatologic feature, alopecia totalis, together with biochemical evidence of isolated complex III deficiency in patient-derived tissues.[2][7][8][17] Functional studies in fibroblasts from affected individuals demonstrate reduced UQCRFS1 protein abundance, defective mitochondrial import and processing of the Rieske subunit, impaired complex III assembly, and markedly decreased mitochondrial respiration, all of which are rescued by lentiviral overexpression of wild-type UQCRFS1, providing strong causal evidence.[5][8][17] The disorder is extremely rare, with only two unrelated probands with confirmed biallelic UQCRFS1 variants reported to date in the primary literature, so almost all of the current knowledge derives from detailed case-based and experimental studies rather than large cohorts.[8][17] This review synthesizes current data on disease definition, etiology, phenotype spectrum, molecular mechanism, anatomical and temporal patterns, diagnostics, prognosis, treatment, prevention, comparative biology, and model systems, and places MC3DN10 in the broader context of mitochondrial complex III biology and UQCRFS1 function.

---

## 1. Disease Information

UQCRFS1-related mitochondrial complex III deficiency is an inborn error of mitochondrial energy metabolism in which pathogenic variants in the nuclear-encoded gene **UQCRFS1** compromise the function of mitochondrial respiratory chain complex III (CIII).[1][2][5] Complex III is the ubiquinol–cytochrome c oxidoreductase (cytochrome bc\(_1\) complex), a multisubunit transmembrane enzyme in the mitochondrial inner membrane that transfers electrons from reduced coenzyme Q (ubiquinol) to cytochrome c and contributes to proton translocation across the inner membrane, thereby sustaining the proton motive force that drives oxidative phosphorylation.[5][12][14] UQCRFS1 encodes the Rieske iron–sulfur subunit, the catalytic component that carries a [2Fe–2S] center essential for electron transfer within complex III, and therefore loss-of-function variants in this gene cause a primary complex III deficiency.[1][5][8] Clinically, MC3DN10 presents as a severe multisystem mitochondrial disease with early onset (fetal or neonatal), prominent cardiomyopathy, metabolic acidosis, neuromuscular hypotonia, hematologic abnormalities, and alopecia totalis, reflecting the high energy demand and mitochondrial dependence of affected tissues.[2][7][8][17]

With respect to key identifiers, the disorder is catalogued in OMIM as **“Mitochondrial complex III deficiency, nuclear type 10”** with entry number **OMIM 618775**.[2][5] MedGen and the NIH Genetic Testing Registry (GTR) list the same entity under the concept “Mitochondrial complex III deficiency, nuclear type 10” with MedGen concept ID **C5394051**, explicitly defining it as “any mitochondrial complex deficiency in which the cause of the disease is a mutation in the UQCRFS1 gene.”[7][16] UQCRFS1 itself is listed in OMIM under gene MIM number 191327 and in NCBI Gene under Gene ID 7386, chromosomal location 19q12.[1][2][6][9] The user-specified MONDO identifier **MONDO:0032909** corresponds to the same disease concept in the Mondo Disease Ontology, although Mondo is not directly represented in the provided search results; the mapping is consistent with the MedGen and OMIM definitions.[2][7][16] No specific ICD-10 or ICD-11 code uniquely designates MC3DN10; affected individuals are typically coded under broader categories such as mitochondrial disease, cardiomyopathy, lactic acidosis, or inborn errors of metabolism, while MeSH and SNOMED CT terms would likewise generally refer to “mitochondrial diseases” or “mitochondrial complex III deficiency” rather than to this genetically defined subtype.[16]

Common synonyms and alternative names for this condition include **“mitochondrial complex III deficiency, nuclear type 10,” “mitochondrial complex 3 deficiency, nuclear type 10,” “MC3DN10,”** and generic descriptors such as “mitochondrial complex III deficiency due to UQCRFS1 mutation.”[2][5][7][9] The associated gene UQCRFS1 also bears several aliases, reflecting historical naming conventions and its protein product: ISP (iron–sulfur protein), RIP1 or RIS1 (Rieske iron–sulfur protein), RISP, UQCR5, and MC3DN10 are all listed as synonyms or alternative symbols for this locus.[5][7][9][12] In clinical and laboratory reports, the disease may be described both by the OMIM phenotype number and by the gene name, for example “UQCRFS1-related mitochondrial complex III deficiency (OMIM 618775),” to avoid confusion with complex III deficiencies caused by other nuclear genes.

Most of the information on MC3DN10 is derived from aggregated disease-level resources and intensive investigation of a very small number of patients rather than from large observational cohorts or electronic health record (EHR)–based datasets. OMIM and MedGen compile disease-level summaries based on detailed clinical and molecular reports in the primary literature, particularly the landmark study by Gusic et al. describing two unrelated children with bi-allelic UQCRFS1 variants, complex III deficiency, cardiomyopathy, lactic acidosis, and alopecia totalis.[2][7][8][17] NCBI Gene and UniProt provide curated gene- and protein-level summaries, including annotations of disease associations, subcellular localization, and functional roles in the respiratory chain.[1][5][6][9][12] The NIH Genetic Testing Registry adds information on available genetic tests, while MedGen links to associated Human Phenotype Ontology (HPO) terms and related phenotypes such as hypothermia and normochromic anemia in the context of MC3DN10.[7][16][18] Because only two molecularly confirmed cases with detailed phenotyping and functional characterization have been published, the current disease concept is heavily shaped by these individual case reports and associated in vitro studies, and it is highly likely that the full clinical spectrum remains incomplete.[8][17]

---

## 2. Etiology

From an etiologic standpoint, UQCRFS1-related mitochondrial complex III deficiency is a monogenic Mendelian disorder with a **primary genetic cause** in the form of homozygous or compound heterozygous pathogenic variants in **UQCRFS1**, a nuclear gene encoding the Rieske iron–sulfur subunit of complex III.[1][2][5][8][17] OMIM explicitly states that a number sign (#) is used with the MC3DN10 phenotype entry because of evidence that the disease is caused by homozygous or compound heterozygous mutations in UQCRFS1 on chromosome 19q12, and GTR similarly defines MC3DN10 as any mitochondrial complex deficiency caused by mutation in UQCRFS1.[2][7] UQCRFS1 is a nuclear-encoded mitochondrial protein that is synthesized in the cytosol as a precursor with an N-terminal mitochondrial targeting sequence, imported into mitochondria, inserted in the inner membrane, and proteolytically processed to yield the mature Rieske iron–sulfur protein that participates directly in electron transfer within complex III.[1][5][10][14] Loss of function at this gene thus produces a primary defect in oxidative phosphorylation, specifically in the ubiquinol–cytochrome c oxidoreductase step, leading to impaired ATP generation and characteristic bioenergetic failure.[5][8][14]

The primary published evidence for UQCRFS1 as the causal gene in MC3DN10 comes from the study by Gusic and colleagues, who reported two unrelated children with isolated complex III deficiency in fibroblasts and multi-system mitochondrial disease.[8][17] Whole-exome sequencing in proband 1 identified a rare homozygous splice-acceptor variant c.215-1G>C in UQCRFS1, and in proband 2 compound heterozygous missense and nonsense variants c.41T>A and c.610C>T were detected, all absent or extremely rare in population databases.[8][17] The authors showed that these variants led to decreased UQCRFS1 protein abundance, impaired mitochondrial import and processing of the Rieske protein, defective complex III assembly, and markedly reduced oxygen consumption in patient fibroblasts.[8][17] Crucially, complementation with a lentiviral vector expressing wild-type UQCRFS1 restored complex III activity and respiratory capacity, thereby confirming that UQCRFS1 dysfunction is necessary and sufficient to cause the biochemical and cellular phenotype.[8][17] UniProt annotates these same UQCRFS1 variants as **disease-causing natural variants** in MC3DN10 and classifies them as leading to “loss of localization to mitochondrial inner membrane” or to decreased protein abundance.[5] Together, these findings support a **loss-of-function mechanism** in which biallelic UQCRFS1 mutations disrupt the catalytic Rieske subunit and cripple complex III function.[5][8][17]

Genetic risk factors for MC3DN10 are thus fundamentally linked to the presence of biallelic pathogenic or likely pathogenic variants in UQCRFS1, inherited in an autosomal recessive pattern.[2][5][7][9] The small number of reported cases suggests that this is an ultra-rare disease, and variants are typically private to individual families.[8][17] In the reported proband with homozygous c.215-1G>C, parental consanguinity was present, which is a common risk factor in autosomal recessive mitochondrial disorders, as inbreeding increases the probability of inheriting identical-by-descent pathogenic alleles.[8][17] ClinVar and other variant databases are not represented in the provided search results, but UniProt and OMIM indicate only a handful of disease-associated UQCRFS1 variants to date, including the p.Val14Asp missense variant corresponding to c.41T>A and a C-terminal truncating change that results in loss of residues 204–274, both linked to MC3DN10.[2][5] These variants would generally be classified under ACMG/AMP criteria as pathogenic or likely pathogenic based on rarity, predicted loss of function or disruption of key domains, segregation data, and compelling functional evidence.[5][8][17]

Non-genetic risk factors for MC3DN10 are not known in the sense of exposures that increase the risk of developing the disease in an otherwise genetically normal individual, because the disorder is monogenic and appears to require biallelic loss-of-function variants in UQCRFS1.[2][5][7][8] However, environmental and physiological stressors such as intercurrent infections, fasting, or other catabolic states likely serve as **modifiers of disease expression**, precipitating metabolic decompensation in individuals who already have a primary mitochondrial defect, a pattern familiar from other mitochondrial respiratory chain disorders, although specific systematic data for MC3DN10 are lacking.[8][17] Age, sex, occupational exposures, and lifestyle factors have not been implicated as determinants of risk for carrying UQCRFS1 variants, and there is no evidence for infectious, toxic, or immune-mediated primary causation.[2][7][8][16]

Protective factors at the genetic level have not been described for MC3DN10; no polymorphisms or modifier genes have been shown to ameliorate the impact of biallelic UQCRFS1 loss of function in humans.[2][8][17] At the environmental level, the experience of one proband suggests that **high-dose coenzyme Q\(_{10}\)** supplementation may exert a partial protective or therapeutic effect on clinical manifestations, even though fibroblast oxygen consumption in vitro did not improve.[8] Gusic et al. reported “persistent clinical improvement of individual P2 after high-dosage coenzyme Q\(_{10}\) supplementation” despite the lack of measurable increase in oxygen consumption rate in his fibroblasts, suggesting that exogenous ubiquinone may stabilize residual complex III function or support alternative electron transfer under certain physiological conditions.[8][17] This observation does not constitute a proven protective factor in a population sense, but it does indicate that nutritional supplementation with a key respiratory chain cofactor can modulate disease course in at least some affected individuals.[8]

The interaction between genetic and environmental factors in MC3DN10 is best conceptualized as follows: the primary, necessary lesion is a biallelic pathogenic variant set in UQCRFS1 that reduces or abolishes complex III function, while environmental factors such as metabolic stress, fever, or fasting influence the timing, severity, and variability of clinical decompensation.[2][7][8][17] For example, in the reported probands, lactic acidosis and cardiomyopathy became apparent in the fetal and perinatal period, times of intense metabolic demand and rapid growth, consistent with the idea that developmental stage and energy requirement interact with the underlying genetic defect to determine phenotype onset.[8][17] Although no formal gene–environment interaction studies exist for this condition, extrapolation from broader mitochondrial disease research suggests that avoidance of catabolic stress, aggressive treatment of infections, and optimization of nutrition may help reduce the risk of acute metabolic crises in genetically affected individuals, functioning as modifiable downstream modifiers rather than primary etiologic factors.[8]

No evidence currently supports a role for epigenetic mechanisms, somatic mosaicism, or mitochondrial DNA variants in the primary etiology of MC3DN10.[1][2][5] UQCRFS1 is a nuclear gene with no known pathogenic somatic variants linked specifically to this hereditary mitochondrial disorder, although overexpression of UQCRFS1 has been implicated in tumor progression in ovarian cancer, underscoring a broader role for this subunit in mitochondrial function and cellular metabolism.[15] Overall, the etiology of MC3DN10 is best summarized as a **nuclear-encoded, autosomal recessive, loss-of-function defect in the UQCRFS1 gene** that disables the catalytic Rieske iron–sulfur subunit of mitochondrial complex III, with environmental factors modulating clinical expression but not causing the disease in the absence of the genetic lesion.[2][5][7][8][17]

---

## 3. Phenotypes

The clinical phenotype of UQCRFS1-related mitochondrial complex III deficiency is currently defined almost entirely by the two unrelated children reported by Gusic et al., supplemented by phenotype summaries in OMIM, GTR, and MedGen under the MC3DN10 concept.[2][7][8][16][17] Both affected individuals presented with severe early-onset disease involving cardiac, metabolic, neuromuscular, dermatologic, and hematologic systems, in keeping with the multi-organ involvement typical of mitochondrial respiratory chain disorders.[2][7][8][17] In the abstract of their American Journal of Human Genetics article, Gusic et al. state: 

> “Affected children presented with low CIII activity in fibroblasts, lactic acidosis, fetal bradycardia, hypertrophic cardiomyopathy, and alopecia totalis.”[8][17]

This concise description captures many of the core features, which can be further elaborated based on the main text, OMIM summaries, and linked phenotypic ontologies.[2][7][8][17]

A central phenotype is **hypertrophic cardiomyopathy**, classified as a clinical sign and structural abnormality of the heart. Both probands developed hypertrophic cardiomyopathy in the perinatal period, with fetal bradycardia already detected in utero in at least one case, indicating prenatal myocardial involvement.[8][17] OMIM notes that MC3DN10 is characterized by hypertrophic cardiomyopathy, and GTR lists cardiomyopathy among the clinical features of mitochondrial complex III deficiency, nuclear type 10.[2][7] The age of onset for cardiomyopathy in MC3DN10 can therefore be described as **congenital or perinatal**, with **severe** structural and functional impact given the association with fetal bradycardia, heart failure, and risk of early death.[2][7][8][17] From a quality-of-life perspective, severe early-onset cardiomyopathy profoundly affects survival, exercise tolerance, feeding, and overall development. A suitable HPO term would be *Hypertrophic cardiomyopathy* (HP:0001639), with *Fetal bradycardia* (HP:0001662) capturing the prenatal conduction abnormality.

Another hallmark phenotype is **lactic acidosis**, a biochemical abnormality reflecting impaired oxidative phosphorylation and increased reliance on anaerobic glycolysis. Both reported probands exhibited lactic acidosis early in life, consistent with the primary defect in complex III function and diminished mitochondrial ATP production.[8][17] OMIM similarly lists lactic acidosis as part of the clinical constellation of MC3DN10.[2] Lactic acidosis in this context typically presents in the neonatal period and can be **severe**, causing metabolic decompensation, hypotonia, respiratory distress, and risk of organ dysfunction. It may be persistent or episodic, potentially worsening during intercurrent illness or stress. The quality-of-life impact is high, as it contributes to lethargy, feeding difficulties, hospitalizations, and neurologic vulnerability. HPO terms would include *Lactic acidosis* (HP:0003128) and *Metabolic acidosis* (HP:0001942).

Neuromuscular manifestations are also prominent. Both probands had **hypotonia** (reduced muscle tone), poor feeding, and general weakness, consistent with early-onset myopathy or encephalomyopathy.[8][17] UniProt’s disease annotation for UQCRFS1 describes MC3DN10 as characterized by “poor feeding” and “hypotonia,” alongside cardiac and dermatologic features.[5] Hypotonia in this setting is **neonatal in onset**, usually **severe**, and likely progressive in the absence of intervention, although data on long-term natural history are sparse.[2][7][8][17] It interferes with motor milestones, posture, respiration, and feeding, markedly impairing quality of life. Relevant HPO terms include *Generalized hypotonia* (HP:0001290) and *Poor feeding in infancy* (HP:0001531).

A uniquely striking and perhaps pathognomonic feature of MC3DN10 is **alopecia totalis**, a complete loss of scalp hair that developed in both affected children.[2][5][8][17] OMIM and UniProt emphasize alopecia totalis as a defining clinical feature that, in combination with cardiomyopathy and lactic acidosis, helps distinguish MC3DN10 from many other complex III deficiencies.[2][5] Alopecia in these probands appears early in life and is **severe and persistent**, representing a complete loss of hair rather than patchy or partial alopecia. Although alopecia itself is not life-threatening, it may have substantial psychosocial and quality-of-life implications for surviving patients and families, particularly as the child ages. The corresponding HPO term is *Alopecia totalis* (HP:0007413). The dermatologic phenotype strongly suggests a high energetic demand or unique vulnerability of hair follicle matrix keratinocytes to complex III dysfunction; this potential mechanistic link is discussed further in the pathophysiology section.

Hematologic abnormalities, particularly **thrombocytopenia** and **normochromic anemia**, are also reported in association with MC3DN10. Gusic et al. mention thrombocytopenia among the shared clinical features of the two probands, and MedGen associates normochromic anemia (Concept ID C0235983) with mitochondrial complex III deficiency, nuclear type 10.[16][17][18] Thrombocytopenia and anemia in this context likely arise from impaired mitochondrial function in hematopoietic progenitors or increased peripheral destruction under oxidative stress, although precise mechanisms have not been elucidated. The age of onset appears to be early childhood, with severity probably variable but potentially clinically significant in terms of bleeding risk and fatigue. Quality-of-life impact includes susceptibility to bruising, bleeding, and exercise intolerance. HPO terms include *Thrombocytopenia* (HP:0001873) and *Normochromic anemia* (HP:0001895).[18]

Additional phenotypes noted in summaries of MC3DN10 and related MedGen entries include **hypothermia**, which is linked to mitochondrial complex III deficiency, nuclear type 10 in the MedGen record for hypothermia.[16] Hypothermia in this setting likely reflects impaired thermogenesis due to mitochondrial dysfunction in brown adipose tissue and skeletal muscle, and may be episodic, particularly during metabolic decompensation. It can be life-threatening in neonates and infants, affecting quality of life and survival. The HPO term *Hypothermia* (HP:0002045) captures this phenotype.[16] More broadly, patients with MC3DN10 exhibit multi-system involvement typical of mitochondrial disease, including failure to thrive, developmental delay, and possibly neurologic symptoms such as encephalopathy or seizures, although detailed neuroimaging and neurocognitive data are limited in the published cases.[2][7][8][17]

Given the tiny number of reported patients, it is not possible to define precise frequencies or penetrance of individual phenotypes within MC3DN10. However, cardio-metabolic features (cardiomyopathy, lactic acidosis, fetal bradycardia), hypotonia, poor feeding, and alopecia totalis can be considered **very frequent or core features**, as they are present in both probands and highlighted by multiple authoritative resources.[2][5][7][8][17] Hematologic abnormalities, hypothermia, and anemia are likely frequent but perhaps not universal, while other organ manifestations—such as liver dysfunction, renal involvement, or overt neurologic deficits—remain to be delineated.[2][7][8][16][17] The table below summarizes key phenotypes, their type, typical onset and severity based on current data, and suggested HPO terms. Where frequencies are not known, they are indicated qualitatively.

| Phenotype                               | Phenotype type                | Typical age of onset     | Severity / course                    | Quality-of-life impact                                   | Suggested HPO term(s)                                  |
|----------------------------------------|-------------------------------|--------------------------|--------------------------------------|---------------------------------------------------------|--------------------------------------------------------|
| Hypertrophic cardiomyopathy with fetal bradycardia | Clinical sign / structural cardiac abnormality | Fetal / neonatal         | Severe; likely progressive without treatment | High: heart failure, arrhythmia, early mortality        | HP:0001639 (Hypertrophic cardiomyopathy); HP:0001662 (Fetal bradycardia) |
| Lactic acidosis                        | Laboratory abnormality        | Neonatal                 | Severe; may be persistent or episodic | High: metabolic crises, encephalopathy risk             | HP:0003128 (Lactic acidosis); HP:0001942 (Metabolic acidosis) |
| Generalized hypotonia and poor feeding | Clinical sign / symptom       | Neonatal                 | Severe; progressive without treatment | High: motor delay, feeding difficulty, hospitalizations | HP:0001290 (Generalized hypotonia); HP:0001531 (Poor feeding in infancy) |
| Alopecia totalis                       | Physical manifestation (dermatologic) | Early infancy          | Severe and persistent                | Moderate-to-high psychosocial impact                    | HP:0007413 (Alopecia totalis)                          |
| Thrombocytopenia                       | Laboratory abnormality        | Early infancy/childhood  | Variable; can be clinically significant | Moderate: bleeding risk, bruising                       | HP:0001873 (Thrombocytopenia)                          |
| Normochromic anemia                    | Laboratory abnormality        | Early infancy/childhood  | Variable                              | Moderate: fatigue, reduced exercise tolerance           | HP:0001895 (Normochromic anemia)[18]                  |
| Hypothermia                            | Clinical sign                 | Neonatal/infancy         | Episodic; may accompany crises       | High during episodes: risk of cardiovascular collapse   | HP:0002045 (Hypothermia)[16]                           |

Collectively, these phenotypes demonstrate that MC3DN10 is a **severe, early-onset, multi-organ mitochondrial disorder** with a distinctive combination of cardio-metabolic, neuromuscular, dermatologic, and hematologic manifestations. The small number of cases cautions against overgeneralization, but the consistency of core features across two unrelated individuals, together with their tight correlation with the underlying complex III defect, supports their designation as characteristic of UQCRFS1-related complex III deficiency.[2][5][7][8][17]

---

## 4. Genetic and Molecular Information

### 4.1 Causal gene and genomic context

The sole known causal gene for MC3DN10 is **UQCRFS1** (ubiquinol–cytochrome c reductase, Rieske iron–sulfur polypeptide 1), a nuclear gene encoding the Rieske iron–sulfur subunit of mitochondrial complex III.[1][2][5][6][9] NCBI Gene lists UQCRFS1 under Gene ID 7386, with chromosomal location 19q12 on the human reference genome (GRCh38), and describes it as involved in mitochondrial respiratory chain complex III assembly and respiratory electron transport.[1][6][9] The gene is also annotated in OMIM (MIM 191327) as encoding the Rieske Fe–S protein, with pathogenic variants causing MC3DN10 (MIM 618775).[2][5] According to NCBI Gene, UQCRFS1 is localized to the mitochondrial inner membrane and is part of respiratory chain complex III, consistent with its role as a core subunit of the bc\(_1\) complex.[1][6][9]

### 4.2 Protein structure and function

At the protein level, UniProt describes the human UQCRFS1 product (UniProtKB: P47985) as **“Cytochrome b-c1 complex subunit Rieske, mitochondrial”**, an essential component of the ubiquinol–cytochrome c oxidoreductase (complex III) that resides in the mitochondrial inner membrane.[5][12] The protein is expressed as a precursor that includes an N-terminal mitochondrial targeting sequence; upon import into mitochondria and incorporation into complex III, this targeting segment is proteolytically cleaved, generating a mature Rieske subunit that spans the inner membrane and extends into the intermembrane space.[5][10][14] The bovine ortholog demonstrates a similar architecture and processing: UniProt for bovine UQCRFS1 notes that the protein undergoes proteolytic processing once incorporated into the complex III dimer, and that one of the fragments, called subunit 9, corresponds to its mitochondrial targeting sequence (MTS), which is retained in the complex and localizes between the core subunits UQCRC1 and UQCRC2.[14]

High-resolution structural studies have further refined our understanding of UQCRFS1’s role in complex III assembly and architecture. Zong et al. revisited existing crystal structures and showed that the full-length N-terminal processed peptide of UQCRFS1 (amino acids 1–78, denoted UQCRFS1N) remains bound to complex III and actually serves to link the two 10-subunit protomers into an intact complex III dimer.[10] They concluded that one UQCRFS1N peptide bridges the two protomers to form an asymmetric 21-subunit dimer, instead of the previously assumed 22-subunit homodimer, and that UQCRFS1N can insert into the two protomers with two different orientations when complex III is assembled into the respirasome, indicating that complex III has no preferred orientation when binding to complexes I and IV to form higher-order supercomplexes.[10] These observations underscore the dual role of UQCRFS1: its C-terminal portion participates directly in electron transfer via the Rieske Fe–S center, while its N-terminal processed fragment serves as a structural **“linchpin”** for dimerization and supercomplex assembly.[10][14]

Consistent with these data, TTC19, an inner mitochondrial membrane protein implicated in complex III biogenesis, has been shown to interact specifically with the fully assembled complex III dimer after incorporation of UQCRFS1 and to regulate turnover of UQCRFS1-derived N-terminal fragments.[11][13] In a Ttc19 knockout mouse model and human cell lines, loss of TTC19 leads to accumulation of UQCRFS1 N-terminal polypeptides within complex III, causing structural and functional impairment of the holocomplex.[11][13] As NCBI Gene notes, TTC19 is embedded in the inner mitochondrial membrane and is involved in the formation and maintenance of mitochondrial respiratory chain complex III, and its disruption causes complex III deficiency in a distinct Mendelian disorder.[13] These findings indirectly emphasize the importance of proper UQCRFS1 processing and turnover for normal complex III stability and function and highlight a potential axis for disease modification in UQCRFS1-related deficiency.

### 4.3 Pathogenic variants and variant classes

To date, only a small number of pathogenic UQCRFS1 variants have been definitively associated with MC3DN10. In the Gusic et al. study, proband 1 carried a homozygous **c.215-1G>C** variant affecting the canonical splice-acceptor site of intron 3, while proband 2 carried two missense/nonsense changes, **c.41T>A** (p.Val14Asp) and **c.610C>T**, that were present in trans.[8][17] The splice-site variant is predicted to disrupt normal mRNA splicing and likely leads to either exon skipping or intron retention, resulting in a frameshift and premature termination codon with nonsense-mediated decay or a truncated, non-functional protein.[8][17] The c.41T>A (p.Val14Asp) missense variant alters a highly conserved valine in the N-terminal mitochondrial targeting region of UQCRFS1; UniProt annotates this variant (VAR_083879) as disease-causing in MC3DN10 and reports that it abolishes localization to the mitochondrial inner membrane, with the mutant protein instead distributed throughout the cytosol and nucleus.[5] The C-terminal variant affecting residues 204–274 (VAR_083880) is annotated as causing decreased protein abundance, consistent with destabilization or increased degradation of the mutant protein.[5] Together, these variants fall into several ACMG variant classes: canonical splice-site (likely loss of function), missense in a critical motif with strong functional evidence of loss of localization, and truncating or destabilizing variants that are effectively loss-of-function.[5][8][17]

All reported MC3DN10-associated UQCRFS1 variants are **germline** rather than somatic, detected in constitutional DNA from blood and fibroblasts.[8][17] Neither OMIM nor NCBI Gene provides evidence of recurrent somatic UQCRFS1 mutations in cancers as a cause of mitochondrial complex III deficiency, although overexpression of UQCRFS1 has been linked to cancer progression, particularly in ovarian cancer, where UQCRFS1 expression has been shown to serve as a prognostic biomarker and to promote tumor progression.[9][12][15] In that context, UQCRFS1 appears to be a **pro-proliferative factor**, likely through enhancement of oxidative phosphorylation and metabolic reprogramming, rather than a tumor suppressor; the gene therefore functions differently in oncogenesis versus congenital mitochondrial cardiomyopathy.[12][15]

Variant frequencies in population databases such as gnomAD are not detailed in the provided search results, but Gusic et al. report that the disease-associated alleles are very rare or absent in large reference datasets, consistent with the ultra-rare nature of MC3DN10.[8][17] UniProt notes that the MC3DN10-associated variants are rare natural variants with disease annotations, and the absence of homozygous loss-of-function alleles in population controls implies strong purifying selection against complete UQCRFS1 deficiency.[5] Given the severe early-onset phenotype, penetrance of biallelic pathogenic UQCRFS1 variants is likely to be high or complete, although incomplete penetrance cannot be excluded for milder alleles that have not yet been observed.[2][5][8][17]

### 4.4 Modifier genes, epigenetics, and structural variants

No specific **modifier genes** have been identified that definitively alter the course of MC3DN10 in humans. TTC19 is a strong functional interactor of UQCRFS1 and plays a critical role in complex III maintenance, but TTC19 mutations cause a separate, genetically distinct form of complex III deficiency with predominantly neurologic phenotypes.[11][13] NCBI Gene describes TTC19 as a putative complex III assembly factor whose disruption is associated with severe neurological abnormalities in humans and flies, and notes that its loss results in almost complete absence of TTC19 protein, defective assembly of CIII in muscle, and increased reactive oxygen species (ROS) production.[13] The TTC19–UQCRFS1 axis is therefore mechanistically important for complex III homeostasis, but there is currently no evidence that TTC19 allelic variation modifies MC3DN10 severity in individuals with biallelic UQCRFS1 variants.[11][13]

Similarly, there are no reports of epigenetic changes—such as DNA methylation, histone modifications, or chromatin structure alterations—directly implicated in the primary pathogenesis of UQCRFS1-related complex III deficiency.[1][2][5] UQCRFS1 is a widely expressed housekeeping gene required for oxidative phosphorylation in most tissues, and its expression is tightly regulated as part of mitochondrial biogenesis programs; however, disease-causing MC3DN10 mutations cluster in coding and splice-site regions, not in regulatory elements.[1][2][5][8][17] No large-scale **chromosomal abnormalities** (aneuploidy, deletions, translocations) involving the UQCRFS1 locus on 19q12 have been reported as primary causes of MC3DN10, and chromosomal microarray or karyotyping is not part of standard diagnostic algorithms for this specific disease.[2][6][9]

Overall, the genetic and molecular information converges on a coherent picture: **MC3DN10 is caused by germline, biallelic, loss-of-function variants in the nuclear gene UQCRFS1, which encodes the catalytic Rieske iron–sulfur subunit of mitochondrial complex III, with disease mechanisms involving defective mitochondrial import, processing, and assembly of this subunit and consequent collapse of electron transfer and ATP production.**[1][2][5][8][10][14][17]

---

## 5. Environmental Information

Environmental and lifestyle factors appear to play only a **secondary, modifying role** in UQCRFS1-related mitochondrial complex III deficiency, with no evidence that non-genetic exposures alone can cause this disorder in individuals without biallelic UQCRFS1 mutations.[2][7][8][17] The primary pathogenic lesion is clearly genetic, and all reported cases involve germline loss-of-function variants in UQCRFS1.[2][5][8][17] Nevertheless, as with many mitochondrial diseases, environmental stresses can significantly influence disease onset, progression, and episodic decompensation.

In the limited clinical data available, episodes of metabolic decompensation and worsening lactic acidosis in MC3DN10 are temporally associated with periods of physiological stress such as the perinatal transition, intercurrent infections, or other catabolic states, although detailed precipitating factors are not systematically catalogued.[8][17] This pattern mirrors that of many other mitochondrial respiratory chain disorders, where infections, fasting, dehydration, and anesthesia can exacerbate underlying bioenergetic deficits and precipitate life-threatening crises. While no specific toxins, pollutants, or occupational exposures are documented as triggers in MC3DN10, general mitochondrial toxicants—such as certain antibiotics, antiretrovirals, or chemotherapeutic agents—would be expected to further compromise oxidative phosphorylation capacity and should be used with caution in affected individuals, based on extrapolation from broader mitochondrial disease management guidelines rather than direct evidence.[2][7][8][17]

Lifestyle factors like diet, exercise, and alcohol consumption are less directly relevant in the typical MC3DN10 patient, who presents in fetal or early neonatal life. However, nutritional status is crucial because adequate caloric intake and avoidance of fasting can reduce reliance on anaerobic glycolysis and limit lactic acidosis in mitochondrial disease. In the proband who showed clinical improvement on high-dose coenzyme Q\(_{10}\), careful nutritional support was part of the therapeutic strategy, indicating that environmental modification at the level of nutrient and cofactor supply can influence disease expression to some extent.[8][17] Exercise recommendations for older pediatric or adult mitochondrial patients often stress moderate, supervised activity to enhance mitochondrial biogenesis, but in MC3DN10 the profound cardiomyopathy and early onset likely preclude such interventions in most cases.

There is no evidence that infectious agents act as **primary causes** of MC3DN10, and no zoonotic or transmissible component has been identified.[2][7][8][16][17] However, systemic infections can acutely worsen mitochondrial dysfunction by increasing metabolic demand, inducing inflammatory cytokines, and impairing oxygen utilization, potentially triggering or exacerbating lactic acidosis and cardiac decompensation in affected infants. For this reason, prompt recognition and aggressive treatment of infections are important aspects of clinical management and secondary prevention in MC3DN10, as in other respiratory chain deficiencies.

Overall, environmental and lifestyle factors in MC3DN10 are best understood as **downstream modifiers** of a fundamentally genetic disease process. Avoidance of catabolic stress, careful nutritional management, and judicious use of potentially mitochondrial-toxic medications can help optimize clinical outcomes, but they do not alter the underlying genetic cause or entirely prevent disease manifestations.[2][7][8][17]

---

## 6. Mechanism and Pathophysiology

### 6.1 Ordered causal chain of pathophysiology

The pathophysiology of UQCRFS1-related mitochondrial complex III deficiency can be summarized as an ordered cascade of causal steps from gene mutation to clinical manifestations. The following table presents this cascade as a series of mechanistic steps, each leading causally to the next.

| Step | Causal step in pathophysiology                                                                                                              |
|------|----------------------------------------------------------------------------------------------------------------------------------------------|
| 1    | Biallelic pathogenic variants in the nuclear gene UQCRFS1 lead to deficient or dysfunctional Rieske iron–sulfur protein (UQCRFS1) synthesis, import, or stability in mitochondria.[2][5][8][17] |
| 2    | Defective UQCRFS1 results in impaired incorporation and processing of the Rieske subunit within nascent complex III dimers, disrupting assembly of fully functional ubiquinol–cytochrome c oxidoreductase.[5][8][10][14][17] |
| 3    | Impaired complex III assembly and activity lead to decreased electron transfer from ubiquinol to cytochrome c, uncoupling respiration and reducing proton pumping across the inner mitochondrial membrane.[5][8][14][17] |
| 4    | Decreased proton motive force results in reduced ATP synthesis by ATP synthase and accumulation of upstream reducing equivalents, causing a shift toward anaerobic glycolysis with overproduction of lactate and development of lactic acidosis.[5][8][17] |
| 5    | Electron leak from dysfunctional complex III leads to increased mitochondrial generation of reactive oxygen species (ROS), which in turn causes oxidative damage to lipids, proteins, and mitochondrial DNA, further compromising organelle function (inferred from complex III biology and TTC19 deficiency).[11][13][14] |
| 6    | Chronic ATP deficiency and ROS-mediated damage in energy-demanding tissues such as myocardium, skeletal muscle, brain, and hematopoietic progenitors lead to structural and functional abnormalities including hypertrophic cardiomyopathy, hypotonia, hematologic cytopenias, and thermoregulatory failure.[2][7][8][16][17] |
| 7    | Impaired mitochondrial function in hair follicle matrix keratinocytes leads to failure of hair growth and maintenance, resulting in alopecia totalis (inferred from tissue energy requirements and the consistent presence of alopecia in reported probands).[2][5][8][17] |
| 8    | Systemic metabolic derangements, including lactic acidosis, cardiac insufficiency, and multiorgan mitochondrial dysfunction, manifest clinically as fetal bradycardia, poor feeding, hypotonia, hypothermia, thrombocytopenia, and early-life morbidity and mortality.[2][7][8][16][17] |

### 6.2 Molecular pathways: oxidative phosphorylation and complex III

At the molecular level, UQCRFS1 is an integral component of the **oxidative phosphorylation (OXPHOS) pathway**, specifically within mitochondrial **respiratory chain complex III (ubiquinol–cytochrome c oxidoreductase)**.[1][5][12][14] Complex III sits between complexes I/II and complex IV in the electron transport chain, receiving electrons from reduced coenzyme Q (ubiquinol) and transferring them to cytochrome c, while concomitantly contributing to the proton gradient across the inner mitochondrial membrane through the **Q cycle**.[5][12][14] UQCRFS1, the Rieske iron–sulfur subunit, houses a [2Fe–2S] center that transiently accepts an electron from ubiquinol and passes it to cytochrome c\(_1\), making it essential for the catalytic operation of complex III.[5][12][14]

UniProt states that UQCRFS1 is a “component of the ubiquinol-cytochrome c oxidoreductase, a multisubunit transmembrane complex that is part of the mitochondrial electron transport chain which drives oxidative phosphorylation.”[5][12] Structural studies in bovine and chicken complexes have demonstrated that the Rieske subunit is anchored in the inner membrane, with its Fe–S domain projecting into the intermembrane space where it undergoes large-scale motion to interact with ubiquinol at the Qo site and with cytochrome c\(_1\).[10][14] Zong et al. further showed that the N-terminal targeting peptide UQCRFS1N remains bound within the complex III dimer, linking the two protomers and allowing assembly into higher-order **respirasomes** involving complexes I and IV.[10] When UQCRFS1 is absent or aberrant, complex III cannot be fully assembled or functionally active, and respirasome formation is likely disrupted, compounding the impact on respiratory chain function.[5][8][10][14][17]

From a pathway annotation perspective, UQCRFS1 participates in Gene Ontology biological processes such as *mitochondrial electron transport, ubiquinol to cytochrome c* (GO:0006122), *oxidative phosphorylation* (GO:0006119), and *respiratory electron transport chain* (GO:0022904), and in cellular components such as *mitochondrial inner membrane* (GO:0005743) and *mitochondrial respiratory chain complex III* (GO:0005750).[1][5][12][14] Loss of UQCRFS1 therefore disrupts these core pathways, with downstream metabolic and cellular consequences.

### 6.3 Cellular processes and protein dysfunction

At the cellular level, UQCRFS1 deficiency primarily induces **energy failure** and **oxidative stress**. In patient-derived fibroblasts, Gusic et al. demonstrated markedly reduced complex III activity, impaired mitochondrial respiration, and diminished oxygen consumption rate, all of which were restored upon complementation with a wild-type UQCRFS1 construct.[8][17] The UQCRFS1 variants cause **protein dysfunction** at multiple stages: the p.Val14Asp missense variant in the N-terminal targeting region prevents proper mitochondrial import and leads to mislocalization of the protein to the cytosol and nucleus, while the C-terminal truncating variant reduces overall protein abundance, likely due to instability or increased proteolysis.[5][8][17] The splice-acceptor variant c.215-1G>C probably results in an aberrant transcript and truncated protein, further reducing effective UQCRFS1 levels.[8][17]

These defects hinder the incorporation of UQCRFS1 into nascent complex III dimers, preventing completion of the holoenzyme and possibly impairing the processing and turnover of UQCRFS1-derived N-terminal fragments. Normally, UQCRFS1 processing yields N-terminal polypeptides that remain associated with the complex and must be cleared by TTC19 to maintain structural integrity; in TTC19 deficiency, these fragments accumulate and cause complex III dysfunction.[11][13] While TTC19 itself is not mutated in MC3DN10, the absence or mislocalization of UQCRFS1 likely alters the dynamics of this turnover process, and the interplay between these proteins underscores the importance of regulated **protein quality control** in complex III biogenesis.[11][13][14]

Energy failure at the cellular level activates compensatory and pathological processes, including increased glycolytic flux, activation of AMP-activated protein kinase (AMPK), and potential induction of apoptosis or necrosis in cells that cannot meet their energy needs. ROS generated from unstable electron flow in defective complex III further damage mitochondrial and cellular components, exacerbating dysfunction.[11][13][14] In cardiomyocytes, chronic ATP depletion and oxidative damage can induce **hypertrophic remodeling** as the heart attempts to maintain cardiac output, a process that eventually leads to decompensation and heart failure.[2][7][8][17] In hair follicle keratinocytes, insufficient ATP and ROS-mediated damage likely trigger apoptosis or arrest of proliferative matrix cells, causing hair loss (alopecia).[2][5][8][17] In hematopoietic progenitors, mitochondrial dysfunction impairs erythropoiesis and thrombopoiesis, contributing to normochromic anemia and thrombocytopenia.[16][18]

### 6.4 Metabolic changes and biochemical abnormalities

The **metabolic signature** of UQCRFS1-related complex III deficiency is characterized by impaired oxidative phosphorylation, increased anaerobic glycolysis, and lactic acidosis. Complex III dysfunction creates a bottleneck in the respiratory chain, leading to accumulation of reduced coenzyme Q and diminished electron flow to complex IV.[5][8][14][17] As a result, the mitochondrial membrane potential and proton motive force decline, reducing ATP synthesis by ATP synthase and triggering compensatory upregulation of glycolysis to meet energy demands.[5][8][17] Enhanced glycolytic flux produces excess pyruvate, which is reduced to lactate, leading to systemic **lactic acidosis**, a core biochemical abnormality in MC3DN10.[2][7][8][17]

Furthermore, the redox imbalance created by complex III dysfunction may alter the cytosolic NAD\(^+\)/NADH ratio, affecting numerous dehydrogenase reactions in carbohydrate, amino acid, and lipid metabolism. For instance, impaired pyruvate dehydrogenase activity due to high NADH levels could further divert pyruvate to lactate, reinforcing acidosis. In addition, ROS production from malfunctioning complex III can oxidize cellular lipids and proteins, altering membrane integrity and enzyme activity.[11][13][14] Although detailed metabolomics data are not reported for MC3DN10 specifically, these features are typical of complex III deficiencies and consistent with the clinical presence of lactic acidosis, cardiomyopathy, and multi-organ failure.[2][7][8][17]

Biochemically, the hallmark abnormality in cultured patient cells and tissues is **isolated complex III deficiency**. Enzymatic assays in fibroblasts and, where available, muscle show reduced activity of complex III with relatively preserved activities of complexes I, II, IV, and citrate synthase, indicating a primary defect rather than generalized mitochondrial depletion.[8][17] This pattern distinguishes MC3DN10 from combined oxidative phosphorylation defects or mitochondrial DNA depletion syndromes, in which multiple complexes are affected.[2][7][8][17] The combination of isolated complex III deficiency with the specific clinical phenotype and UQCRFS1 variants defines the disease at the mechanistic level.

### 6.5 Immune system and tissue damage mechanisms

Direct involvement of the **immune system** in MC3DN10 pathogenesis is not documented, and autoimmunity does not appear to be a primary driver of disease. However, ROS and mitochondrial damage can activate innate immune pathways, including inflammasome activation and release of damage-associated molecular patterns (DAMPs), which may contribute to secondary inflammation and tissue injury, especially in the heart and nervous system. This aspect remains largely speculative for MC3DN10 but is well described in other mitochondrial disorders and cardiomyopathies.

Tissue damage mechanisms in MC3DN10 are dominated by **oxidative stress**, **ischemia-like energy failure**, and subsequent fibrosis or cell death. In cardiac muscle, chronic ATP deficit and mitochondrial dysfunction lead to cardiomyocyte hypertrophy, disarray, and eventual fibrosis, manifesting as hypertrophic cardiomyopathy and heart failure.[2][7][8][17] In skeletal muscle, similar energy deficits cause hypotonia and weakness, while in hair follicles they cause alopecia via loss of proliferative matrix cells. Hypothermia reflects impaired heat production by mitochondrial uncoupling and brown adipose tissue dysfunction. Hematologic abnormalities likely arise from apoptosis or impaired proliferation of bone marrow progenitors under oxidative and bioenergetic stress, resulting in normochromic anemia and thrombocytopenia.[16][18]

### 6.6 Molecular profiling and advanced technologies

Gusic et al. employed **functional genomics** and proteomic-type approaches in their characterization of UQCRFS1-related disease, although the study predates large-scale multi-omics integration.[8][17] They used whole-exome sequencing to identify candidate variants, followed by biochemical assays of mitochondrial respiratory chain activities, blue-native gel electrophoresis to assess complex III assembly, and Seahorse-based oxygen consumption assays to measure mitochondrial respiration in fibroblasts.[8][17] Complementation experiments with lentiviral UQCRFS1 constructs provided functional validation of the variants’ pathogenicity, effectively functioning as a targeted gene-replacement test at the cellular level.[8][17] These methods serve as an early example of **functional genetic rescue** in patient-derived cells, an approach that is increasingly used in modern precision medicine.

Single-cell analysis, spatial transcriptomics, and large-scale metabolomics or lipidomics data are not yet available for MC3DN10, which is not surprising given the rarity of the disease. However, the detailed structural insights into UQCRFS1N’s role in complex III dimer formation and respirasome assembly, as provided by Zong et al., effectively represent a form of “structural genomics” that informs our understanding of how specific UQCRFS1 variants may alter complex architecture.[10] Similarly, the TTC19 knockout mouse model integrates proteomics and biochemical assays to reveal how UQCRFS1-derived fragments are handled in vivo and how their accumulation impairs complex III integrity, providing a mechanistic template that can be extrapolated to UQCRFS1 loss-of-function states.[11][13]

In terms of ontology-based annotation, relevant Gene Ontology (GO) biological processes include *mitochondrial electron transport, ubiquinol to cytochrome c* (GO:0006122), *oxidative phosphorylation* (GO:0006119), *response to oxidative stress* (GO:0006979), and *ATP metabolic process* (GO:0046034). Cell type ontologies (CL) of particular relevance include *cardiomyocyte* (CL:0000746), *skeletal muscle cell* (CL:0000187), *neuron* (CL:0000540), *hematopoietic stem cell* (CL:0000037), and *hair follicle matrix cell* (CL terms for epidermal and follicular keratinocytes). Together, these annotations support a mechanistic picture in which loss of UQCRFS1 disrupts electron transport and ATP production in a broad range of energy-demanding cell types, leading to the multi-organ phenotype observed in MC3DN10.[2][5][7][8][10][11][13][14][17]

---

## 7. Anatomical Structures Affected

### 7.1 Organ-level involvement

UQCRFS1-related mitochondrial complex III deficiency is a **multisystem** disorder predominantly affecting organs with high oxidative energy demand. Chief among these is the **heart**, where both probands described by Gusic et al. developed **hypertrophic cardiomyopathy** and fetal or perinatal bradycardia.[2][7][8][17] The myocardium (UBERON:0000948) is especially vulnerable to defects in oxidative phosphorylation, as cardiomyocytes rely extensively on mitochondrial ATP for contractile function and ion homeostasis. Structural abnormalities such as ventricular hypertrophy reflect both direct mitochondrial dysfunction and secondary remodeling in response to impaired energy supply and increased wall stress. Clinically, this manifests as heart failure, conduction abnormalities, and risk of sudden cardiac death.

The **central nervous system** (CNS; UBERON:0001017) is another major energy-demanding organ system, and although detailed neuroimaging data for the MC3DN10 probands are limited, the presence of hypotonia, poor feeding, and possible developmental delay suggests involvement of brain and spinal cord.[2][7][8][17] Mitochondrial encephalopathies often present with seizures, stroke-like episodes, or neurodevelopmental regression, but such features have not yet been fully described in UQCRFS1-related disease, perhaps due to the early mortality or severe cardiac compromise that dominates the clinical picture.[2][7][8][17]

The **integumentary system**, particularly scalp skin and hair follicles (UBERON:0002253), is clearly involved, as evidenced by **alopecia totalis** in both reported patients.[2][5][8][17] Hair follicles have a high rate of cell turnover in the matrix region and are remarkably energy-dependent; consequently, mitochondrial dysfunction can lead to hair shaft dystrophy and loss, as seen in other mitochondrial disorders. The frank, complete alopecia observed in MC3DN10 implies a profound impairment of follicular function across the scalp and possibly other body sites, though body hair involvement is not fully described.[2][5][8][17]

The **hematopoietic system**, including bone marrow (UBERON:0002371) and peripheral blood components, is affected as well, given the occurrence of thrombocytopenia and normochromic anemia in association with MC3DN10.[16][18] These abnormalities indicate that mitochondrial dysfunction impairs hematopoiesis or increases cell turnover, with clinical consequences for tissue oxygenation and hemostasis. The **thermoregulatory system**, which depends on brown adipose tissue (UBERON:0002398), skeletal muscle (UBERON:0001134), and hypothalamic centers (UBERON:0001898), is implicated by the presence of hypothermia in the MedGen-linked phenotype set for MC3DN10.[16] Finally, **skeletal muscle**, including limb and axial musculature, is likely compromised, given the pronounced hypotonia and weakness.[2][7][8][17]

Thus, body systems principally involved include the **cardiovascular**, **neuromuscular**, **integumentary**, **hematologic**, and **metabolic** systems, with secondary involvement of respiratory (due to cardiomyopathy and hypotonia), gastrointestinal (due to feeding difficulties), and endocrine (potentially thermogenesis) systems.[2][7][8][16][17]

### 7.2 Tissue and cell-level involvement

At the tissue level, UQCRFS1-related deficiency primarily affects **striated muscle tissue**—both cardiac and skeletal—as well as **epithelial tissues** of the hair follicle and **hematopoietic tissue**. Cardiomyocytes (CL:0000746), the contractile cells of the myocardium, are heavily populated with mitochondria and exhibit high OXPHOS activity; thus, they are exquisitely sensitive to complex III defects, which lead to cellular hypertrophy, sarcomeric disarray, and eventual apoptosis or necrosis.[2][7][8][17] Skeletal muscle fibers (CL:0000187) similarly depend on mitochondrial ATP for contraction and maintenance of resting tone; their dysfunction manifests clinically as hypotonia and weakness.

In the integument, **hair follicle matrix keratinocytes** are highly proliferative cells that generate the hair shaft and inner root sheath and require abundant energy for cell division and protein synthesis. Although specific cell ontology terms for hair follicle matrix cells are not represented in the provided resources, they can be classified under epidermal keratinocytes (CL:0000312) and specialized follicular subtypes. Mitochondrial dysfunction in these cells likely leads to proliferative failure, apoptosis, and follicular miniaturization or atrophy, culminating in alopecia totalis.[2][5][8][17]

Within the bone marrow, **hematopoietic stem and progenitor cells** (HSPCs; CL:0000037) and lineage-committed progenitors such as megakaryocyte progenitors (CL:0000556) and erythroid progenitors (CL:0000765) rely on mitochondrial metabolism for differentiation and survival. Complex III deficiency in these cells can impair proliferation, differentiation, or survival, resulting in thrombocytopenia and normochromic anemia.[16][18] Platelets (CL:0000233) themselves contain mitochondria and are sensitive to oxidative stress, which may contribute to their decreased numbers or functional impairment in MC3DN10.

### 7.3 Subcellular compartments

At the subcellular level, the primary compartment affected is the **mitochondrion**, specifically the **inner mitochondrial membrane** where complex III resides. Gene Ontology cellular component annotations for UQCRFS1 include *mitochondrial inner membrane* (GO:0005743), *mitochondrion* (GO:0005739), and *mitochondrial respiratory chain complex III* (GO:0005750), and UniProt describes the protein as a single-pass membrane protein of the inner mitochondrial membrane, with portions in the matrix and intermembrane space.[5][12][14] The Rieske Fe–S domain of UQCRFS1 extends into the intermembrane space, where it shuttles electrons between ubiquinol at the Qo site and cytochrome c\(_1\), while its transmembrane region anchors it in the inner membrane.[10][14]

In UQCRFS1 deficiency, the entire **respiratory chain supercomplex** architecture is likely affected, as complex III fails to integrate properly into **respirasomes** comprising complex I, III, and IV. Zong et al. showed that UQCRFS1N, the N-terminal targeting peptide of UQCRFS1, is retained within the complex III dimer and can insert into the two protomers in different orientations, suggesting that both protomers are functionally competent and capable of interacting with complex I to form megacomplexes.[10] If UQCRFS1 is absent or misprocessed, this structural integration fails, further reducing respiratory efficiency beyond the catalytic deficiency alone.

Secondary subcellular compartments affected include the **mitochondrial matrix**, where pyruvate dehydrogenase, the tricarboxylic acid (TCA) cycle enzymes, and parts of fatty acid β-oxidation reside. Redox imbalance and ATP shortage in the matrix couple back to cytosolic metabolism, altering glycolysis and lactate production. ROS generated at complex III affect membranes, mitochondrial DNA in nucleoids, and potentially nuclear DNA via diffusion, leading to widespread oxidative damage.

### 7.4 Localization and lateralization

There is no evidence for a specific **lateralization** of pathology in MC3DN10; the disease is systemic and generally affects bilateral organs and tissues. Cardiac involvement is global rather than confined to one side of the heart, alopecia is diffuse across the scalp (implying symmetric follicular involvement), and hematologic abnormalities affect the entire circulating blood compartment.[2][5][7][8][17] Specific anatomical sites can be annotated with UBERON terms such as *heart* (UBERON:0000948), *cerebral cortex* (UBERON:0000956) if CNS involvement is demonstrated, *scalp* (UBERON:0004270) for alopecia, *bone marrow* (UBERON:0002371) for hematologic abnormalities, and *skeletal muscle organ* (UBERON:0001134) for hypotonia.

In summary, UQCRFS1-related mitochondrial complex III deficiency affects multiple organ systems, most notably the heart, muscles, hair follicles, and hematopoietic system, through a unifying mechanism of mitochondrial inner membrane complex III dysfunction in energy-demanding cell types.[2][5][7][8][16][17]

---

## 8. Temporal Development

### 8.1 Onset

MC3DN10 is characterized by **very early onset**, often detectable in the fetal or neonatal period. Gusic et al. reported **fetal bradycardia** in both probands, indicating that cardiac manifestations begin in utero.[8][17] Hypertrophic cardiomyopathy and lactic acidosis were evident in the perinatal period, with symptom onset effectively **congenital**.[2][7][8][17] Hypotonia and poor feeding were also present from birth or shortly thereafter, consistent with a prenatal or immediate postnatal onset of neuromuscular involvement.[8][17]

The timing of alopecia totalis is described as early childhood, but given that both probands developed this feature relatively early in life and that hair growth and cycling begin in utero and infancy, alopecia can be considered an **early infancy to childhood** phenotype.[2][5][8][17] Hematologic abnormalities (thrombocytopenia, anemia) and hypothermia likewise present early, reflecting the systemic nature of the mitochondrial defect.

Overall, MC3DN10 can be classified as a **congenital, early-onset mitochondrial cardiomyopathy and encephalomyopathy** with dermatologic and hematologic features, with first clinically detectable manifestations appearing in the prenatal to neonatal period.[2][7][8][17]

### 8.2 Progression and disease course

The **rate and pattern of disease progression** in UQCRFS1-related complex III deficiency are not fully defined, given the small number of reported patients. However, available data suggest that the disease course can range from rapidly progressive and fatal in infancy to severe but partially modifiable with intensive management and coenzyme Q\(_{10}\) supplementation.[8][17]

In one proband, cardiomyopathy and lactic acidosis were severe, and the clinical course was likely rapidly progressive, culminating in early mortality despite supportive care, although detailed survival data are not explicitly provided in the abstract.[8][17] In the second proband, initiation of **high-dose coenzyme Q\(_{10}\)** led to “persistent clinical improvement,” suggesting a more protracted course in which the patient survived beyond infancy with stabilization or partial regression of some symptoms.[8][17] Whether this difference reflects variation in genotype (splice-site homozygosity versus compound heterozygosity, including the p.Val14Asp variant), environmental factors, or management strategies is not yet known.

Given the severe energy deficit in vital organs, MC3DN10 can be conceptualized as a **chronic, progressive disease** with variable rapidity of progression. Early stages are dominated by cardiomyopathy, lactic acidosis, hypotonia, and feeding problems; intermediate stages may involve failure to thrive, recurrent hospitalizations, and progressive organ dysfunction; advanced stages, in the absence of effective interventions, would likely include refractory heart failure, respiratory compromise, and multi-organ failure. The disease is not self-limited and, without effective treatment, can be **life-limiting**, with potential death in infancy or early childhood.[2][7][8][17]

### 8.3 Patterns, remission, and critical periods

Spontaneous **remission** of MC3DN10 has not been reported; instead, the disease course is either relentlessly progressive or modifiable only with targeted interventions such as coenzyme Q\(_{10}\) and intensive supportive care.[8][17] Treatment-induced partial remission or stabilization is plausible, as suggested by the observed clinical improvement in one proband on high-dose coenzyme Q\(_{10}\).[8] Critical periods of vulnerability include the **perinatal transition**, when metabolic demands sharply increase and the newborn shifts from placental to autonomous respiration and feeding, and any subsequent periods of intercurrent illness or stress.

From a developmental standpoint, the first months of life represent an important window for **intervention**, as early recognition and treatment might prevent irreversible organ damage. Fetal life is also a critical period in which cardiomyopathy and bradycardia can compromise intrauterine growth and viability, suggesting that prenatal detection in at-risk pregnancies could permit earlier preparation for postnatal management.[8][17] However, given the severity of the mitochondrial defect and the central role of complex III in cellular energy production, there may be inherent limits to how much the natural course can be altered without gene-targeted therapies.

---

## 9. Inheritance and Population Characteristics

### 9.1 Inheritance pattern

UQCRFS1-related mitochondrial complex III deficiency **follows an autosomal recessive inheritance pattern**. OMIM explicitly classifies MC3DN10 as autosomal recessive, and the reported probands carry either homozygous or compound heterozygous variants in UQCRFS1.[2][8][17] GTR similarly lists UQCRFS1 as the causal gene for mitochondrial complex III deficiency, nuclear type 10, and notes that the condition arises in individuals with biallelic mutations.[7] One proband was born to consanguineous parents and carried a homozygous splice-site variant, while the other was a compound heterozygote, with each parent transmitting a different pathogenic allele.[8][17] Heterozygous carriers are presumed to be clinically unaffected, although minor subclinical mitochondrial abnormalities cannot be excluded without targeted studies.

### 9.2 Penetrance, expressivity, and anticipation

Given the severity and early onset of MC3DN10 in the two published cases, **penetrance** of fully loss-of-function UQCRFS1 alleles appears to be high or complete, at least for the known variants.[2][5][8][17] Every identified individual with biallelic pathogenic variants has exhibited a clinical phenotype, suggesting that there are no completely asymptomatic individuals with the same genotypes. However, with such a small sample size, it is not possible to rule out milder phenotypes or incomplete penetrance associated with hypomorphic variants that retain partial UQCRFS1 function.

**Expressivity** may be variable, as evidenced by the different courses in the two probands, one with more severe and possibly rapidly progressive disease and the other with notable improvement under therapy.[8][17] Factors such as the specific combination of variants (splice-site versus missense/truncating), mitochondrial haplogroup, nuclear background, environmental exposures, and treatment may all influence phenotypic severity. However, the core manifestations—cardiomyopathy, lactic acidosis, hypotonia, alopecia—were shared, suggesting a relatively consistent phenotype for severe loss-of-function alleles.[2][5][7][8][17]

There is no evidence of **genetic anticipation** in MC3DN10, as the disease is caused by point mutations, splicing changes, or truncating variants in UQCRFS1 rather than repeat expansions.[2][5] Similarly, **germline mosaicism** has not been reported, although in principle it could occur in transmitting parents, particularly where de novo mutations are involved; however, all currently documented variants appear to be inherited.[8][17]

### 9.3 Founder effects, carrier frequency, and consanguinity

There is no clear evidence of a **founder effect** for UQCRFS1 variants associated with MC3DN10, as the variants reported by Gusic et al. are distinct and private to individual families, and the disorder has been observed in unrelated individuals.[8][17] Population frequency data for UQCRFS1 loss-of-function alleles are not provided in the search results, but the rarity of reported cases suggests that pathogenic variants are extremely uncommon and that **carrier frequency** is likely far below 1% in the general population.[2][5][8][17]

**Consanguinity** plays an important role in the manifestation of autosomal recessive mitochondrial disorders by increasing the likelihood that both parents carry the same rare pathogenic allele. At least one MC3DN10 proband was born to consanguineous parents, consistent with this general pattern.[8][17] In populations with high consanguinity rates, the local prevalence of UQCRFS1-related disease could be slightly higher, although no population-level data are available.

### 9.4 Epidemiology and demographics

No formal **prevalence** or **incidence** data are available for MC3DN10, reflecting its extreme rarity and the recent recognition of UQCRFS1 as a disease gene in 2020.[2][5][8][17] It is reasonable to consider MC3DN10 as an **ultra-rare disease** within the broader category of mitochondrial complex III deficiencies. Orphanet and global burden of disease databases are not represented in the provided search results for this specific entity, but complex III deficiencies overall are rare inborn errors of metabolism.

The **geographic distribution** of MC3DN10 is unknown; the first two probands came from different families and likely different ethnic backgrounds, although precise details are not fully described in the abstract.[8][17] There is no evidence for restriction to any specific ethnic group or region. The **sex ratio** cannot be meaningfully estimated from two cases, but autosomal recessive inheritance would not predict a marked sex bias. The **age distribution** of affected individuals is heavily skewed toward fetuses, neonates, and young children, given the early onset and severity of disease.[2][7][8][17]

In conclusion, UQCRFS1-related mitochondrial complex III deficiency is an autosomal recessive, ultra-rare disorder with high penetrance for severe early-onset disease when biallelic loss-of-function variants are present, occurring sporadically in diverse populations with a possible increased risk in consanguineous families.[2][5][7][8][17]

---

## 10. Diagnostics

### 10.1 Clinical and laboratory evaluation

Diagnosis of MC3DN10 begins with **clinical suspicion** in infants or fetuses presenting with a characteristic constellation of features: fetal bradycardia, hypertrophic cardiomyopathy, lactic acidosis, hypotonia, poor feeding, alopecia totalis, and possible hematologic abnormalities such as thrombocytopenia and anemia.[2][5][7][8][16][17][18] Standard initial laboratory workup includes measurement of blood lactate and pyruvate, arterial blood gases to assess metabolic acidosis, serum creatine kinase, liver function tests, and basic hematology (complete blood count and differential) to detect anemia and thrombocytopenia.[2][7][8][17][18] Elevated lactate and metabolic acidosis support a mitochondrial etiology, while normochromic anemia and thrombocytopenia suggest hematologic involvement.[16][18]

Cardiac assessment with **electrocardiography (ECG)** can reveal bradycardia or conduction abnormalities, and **echocardiography** or cardiac MRI can confirm hypertrophic cardiomyopathy and assess ventricular function.[2][7][8][17] Neuromuscular examination documents hypotonia and delayed motor milestones, and brain imaging (MRI) may be undertaken to exclude structural abnormalities or infarcts, although specific findings in MC3DN10 have not been systematically described.[2][7][8][17] In some cases, **muscle biopsy** may be performed to evaluate for mitochondrial myopathy, with histopathology and histochemistry (e.g., cytochrome c oxidase and succinate dehydrogenase staining) revealing potential ragged-red fibers or other mitochondrial changes, and biochemical assays of respiratory chain complex activities in muscle homogenates helping to establish an isolated complex III deficiency.[2][7][8][17]

In practice, however, particularly for very young or fragile patients, less invasive tissues such as **skin fibroblasts** are often used for biochemical testing. Gusic et al. performed spectrophotometric assays showing low complex III activity in proband-derived fibroblasts, with normal or near-normal activities of other complexes, confirming an isolated complex III defect.[8][17] They also used **blue-native PAGE** and immunoblotting to demonstrate decreased abundance and altered assembly of complex III subunits, including UQCRFS1, in these cells.[8][17] Mitochondrial respiration can be quantified using oxygen consumption assays (e.g., Seahorse analysis), revealing reduced basal and maximal respiration and diminished spare respiratory capacity.[8][17]

There are no established **circulating biomarkers** unique to MC3DN10, but general mitochondrial disease markers such as elevated lactate, altered acylcarnitine profiles, and plasma amino acid abnormalities may be present. Coenzyme Q\(_{10}\) levels may also be measured, although deficiency is not primary in UQCRFS1-related disease.[2][7][8][17] At present, diagnosis relies heavily on integrating clinical features with biochemical demonstration of complex III deficiency and genetic testing for UQCRFS1 variants.

### 10.2 Genetic testing

**Genetic testing** is essential for definitive diagnosis of UQCRFS1-related mitochondrial complex III deficiency. Because complex III deficiencies can be caused by mutations in multiple nuclear genes, including structural subunits and assembly factors, broad **next-generation sequencing (NGS)** approaches, such as **whole-exome sequencing (WES)** or targeted nuclear gene panels for mitochondrial disease, are generally preferred over single-gene testing in the initial evaluation.[2][7][8][17] In the study by Gusic et al., WES was performed and initially failed to identify pathogenic variants in known mitochondrial disease genes, but careful analysis revealed rare, potentially pathogenic variants in UQCRFS1, which at the time had not yet been established as a disease gene.[8][17] This illustrates both the power and the interpretive challenges of exome sequencing in ultra-rare disorders.

Once UQCRFS1 pathogenic variants are suspected or identified, **confirmation by Sanger sequencing** of the candidate variants in the proband and segregation analysis in parents and siblings are important to confirm biallelic inheritance and to distinguish homozygous from compound heterozygous states.[8][17] The NIH Genetic Testing Registry (GTR) lists **UQCRFS1** as an associated gene for “Mitochondrial complex 3 deficiency, nuclear type 10,” with multiple laboratories offering tests for this condition, including both sequence analysis and deletion/duplication assays.[7] Sequence analysis covers exons and flanking intronic regions to detect point mutations, small insertions/deletions, and splice-site variants, while deletion/duplication analysis can detect larger exonic rearrangements, although such changes have not yet been reported for MC3DN10.

**Single-gene testing** of UQCRFS1 may be considered in families with a previously identified pathogenic variant, for purposes of carrier testing, prenatal diagnosis, or cascade screening, but is unlikely to be the first-line test in an unsolved suspected mitochondrial case.[2][7][8][17] **Chromosomal microarray (CMA)**, karyotyping, and **FISH** are not generally useful in diagnosing MC3DN10, as no recurrent chromosomal rearrangements or large deletions involving UQCRFS1 have been implicated.[2][6][9] **Mitochondrial DNA testing** is likewise unnecessary for diagnosing this nuclear-encoded mitochondrial disorder, though it may be performed initially in suspected mitochondrial disease to rule out mtDNA point mutations or deletions.

Advanced **omics-based diagnostics**, such as RNA sequencing (RNA-seq) to detect aberrant splicing, proteomics to assess complex III subunit abundance, or metabolomics to define disease-specific signatures, are not yet standard clinical tools for MC3DN10, but may be valuable in research settings. For example, RNA-seq could sensitively detect abnormal splicing caused by the c.215-1G>C variant, while proteomics could quantify the relative abundance of UQCRFS1 and other complex III subunits.[8][17]

### 10.3 Clinical criteria, differential diagnosis, and screening

There are currently **no standardized clinical diagnostic criteria** specifically for MC3DN10, and diagnosis is made on the basis of the combination of clinical features, biochemical findings, and genetic confirmation. Broadly, any infant with early-onset hypertrophic cardiomyopathy, lactic acidosis, hypotonia, alopecia, and evidence of isolated complex III deficiency should prompt consideration of UQCRFS1-related disease.[2][5][7][8][17]

The **differential diagnosis** includes other nuclear-encoded complex III deficiencies caused by mutations in structural subunits (e.g., UQCRC2, CYC1) or assembly factors (e.g., TTC19, BCS1L), as well as mitochondrial DNA–encoded complex III defects (e.g., MT-CYB mutations).[10][11][13] TTC19 deficiency, in particular, is associated with complex III deficiency and severe neurological phenotypes, including progressive encephalopathy and movement disorders, but cardiomyopathy and alopecia may be less prominent.[11][13] BCS1L mutations cause GRACILE syndrome and other phenotypes with lactic acidosis and liver disease. Differentiating MC3DN10 from these disorders relies on genetic testing and, in some cases, on distinctive clinical features such as alopecia totalis, which appears particularly characteristic of UQCRFS1-related disease.[2][5][7][8][17]

At present, there are no **population-based screening programs** for MC3DN10, such as newborn screening, in part because of the disorder’s extreme rarity, lack of a simple biochemical marker, and limited availability of effective therapies. **Carrier screening** may be offered in families with known pathogenic UQCRFS1 variants, particularly in consanguineous or high-risk populations, and **prenatal diagnosis** via chorionic villus sampling or amniocentesis with targeted sequencing is feasible when familial variants are known.[2][7][8][17] Such strategies fall under secondary prevention and are particularly relevant in families with a previously affected child.

---

## 11. Outcome and Prognosis

### 11.1 Survival and mortality

Reliable data on **survival, mortality, and life expectancy** in UQCRFS1-related mitochondrial complex III deficiency are limited by the small number of reported patients. In the absence of broader epidemiologic studies or registries, conclusions must be drawn cautiously from the two published cases and general experience with severe early-onset mitochondrial cardiomyopathies.[2][7][8][17] MC3DN10 is clearly a **potentially life-threatening disease**, with severe cardiomyopathy, lactic acidosis, and multi-organ involvement that can lead to mortality in infancy or early childhood if not effectively managed.[2][7][8][17]

At least one proband in the Gusic et al. study appears to have had a more severe course, with profound cardiomyopathy and metabolic decompensation, suggestive of early death, although the abstract does not explicitly state the age at death.[8][17] The second proband showed **sustained clinical improvement** under high-dose coenzyme Q\(_{10}\) therapy, indicating that survival into later childhood is possible when sufficient residual function and effective supportive care are present.[8][17] Nevertheless, without gene-corrective interventions, it is likely that MC3DN10 significantly reduces life expectancy compared with the general population.

### 11.2 Morbidity, disability, and quality of life

**Morbidity** in MC3DN10 is high, driven by recurrent metabolic crises, chronic heart failure, neuromuscular impairment, feeding difficulties, and hematologic abnormalities.[2][7][8][17][18] Infants with this disorder may require prolonged hospitalizations, tube feeding or parenteral nutrition, respiratory support, and intensive cardiac management. Developmental delays and failure to thrive are likely consequences of chronic illness and energy deficit. The neurological and musculoskeletal impact, including hypotonia and possible developmental delays, affects motor and cognitive milestones, although detailed assessments have not been published.[2][7][8][17]

Long-term **disability** outcomes have not been systematically studied for MC3DN10, but extrapolating from similar complex III deficiencies and mitochondrial cardiomyopathies, survivors may experience persistent cardiac dysfunction, exercise intolerance, muscle weakness, growth failure, and neurodevelopmental impairment. Alopecia totalis has additional psychosocial implications, impacting body image and social interactions as the child ages.[2][5][7][8][17] Formal quality-of-life assessments using instruments such as EQ-5D or SF-36 have not been reported specifically in MC3DN10, but the cumulative burden of multisystem disease would be expected to significantly compromise quality of life for patients and families.

### 11.3 Disease course and complications

Complications of MC3DN10 include **heart failure**, arrhythmias, recurrent episodes of metabolic acidosis, susceptibility to infections, failure to thrive, and potentially multi-organ failure. Cardiac complications are particularly critical; hypertrophic cardiomyopathy can progress to dilated cardiomyopathy and heart failure, and fetal bradycardia, conduction defects, or arrhythmias can be acutely life-threatening.[2][7][8][17] Lactic acidosis and hypothermia can precipitate encephalopathy, seizures, and respiratory compromise. Hematologic complications such as thrombocytopenia increase bleeding risk, particularly during invasive procedures.

**Recovery potential** is not well characterized, but the clinical improvement observed in one proband treated with high-dose coenzyme Q\(_{10}\) suggests that some aspects of the disease are at least partially reversible or modifiable.[8][17] Cardiac function, exercise tolerance, and growth may stabilize or improve with aggressive management, although the underlying mitochondrial defect persists. It remains unknown whether long-term survivors will develop late complications such as arrhythmias, endocrine abnormalities, or neurodegeneration, as seen in other mitochondrial disorders.

### 11.4 Prognostic factors and biomarkers

Given the paucity of data, **prognostic factors** for MC3DN10 are largely speculative. Potential determinants of outcome include the **specific UQCRFS1 genotype** (e.g., combinations of splice-site, missense, and truncating variants and their residual function), early recognition and **timing of therapy** (such as initiation of coenzyme Q\(_{10}\) and optimized cardiac care), and the presence or absence of severe perinatal complications such as fetal bradycardia and profound lactic acidosis.[2][5][7][8][17] Biomarkers such as persistently high lactate, low complex III activity in accessible tissues, and degree of cardiac dysfunction on imaging could serve as indirect prognostic indicators, but no validated prognostic models exist.

From a molecular perspective, the ability of patient-derived fibroblasts to respond to **UQCRFS1 complementation** in vitro (as shown by restored complex III activity and respiration) suggests that the cellular machinery remains responsive and that, in theory, gene-replacement therapies could have meaningful clinical impact.[8][17] However, translating this into an in vivo prognostic biomarker or therapeutic predictor will require further research.

---

## 12. Treatment

### 12.1 Pharmacotherapy and supportive management

There is currently **no curative or gene-targeted therapy** for UQCRFS1-related mitochondrial complex III deficiency. Treatment is largely **supportive and symptomatic**, aimed at optimizing energy metabolism, managing cardiac and metabolic complications, and improving quality of life. This includes standard strategies for mitochondrial disease such as nutritional optimization, avoidance of prolonged fasting, prompt treatment of infections, and provision of vitamins and cofactors that may support mitochondrial function.[2][7][8][17]

The most notable pharmacologic intervention reported for MC3DN10 is **high-dose coenzyme Q\(_{10}\)** (ubiquinone), a lipid-soluble electron carrier in the mitochondrial electron transport chain.[8][17] In the proband treated by Gusic et al., high-dose coenzyme Q\(_{10}\) supplementation resulted in **sustained clinical improvement**, even though fibroblast oxygen consumption did not increase measurably.[8][17] The authors concluded that “persistent clinical improvement of individual P2 after high-dosage Coenzyme Q\(_{10}\) supplementation points toward a therapeutic option despite the fact that we did not see any increase in the oxygen consumption rate in his fibroblasts.”[8][17] This suggests that coenzyme Q\(_{10}\) may exert beneficial effects in vivo by stabilizing residual complex III activity, enhancing electron transfer at other sites, or acting as an antioxidant to reduce ROS-mediated damage. In ontology terms, coenzyme Q\(_{10}\) can be linked to NCIT concept NCIT:C769 (Coenzyme Q10).

Other supportive treatments include standard **cardiac medications** for hypertrophic cardiomyopathy and heart failure, such as beta-blockers, ACE inhibitors, diuretics, and antiarrhythmics, although their use in neonates and infants requires careful specialist oversight.[2][7][8][17] In extreme cases, **cardiac transplantation** might be considered, but mitochondrial disease is often viewed as a relative contraindication because of systemic involvement and risk of post-transplant complications.

Management of **lactic acidosis** involves maintaining adequate perfusion and oxygenation, avoiding catabolic stress, providing intravenous glucose and lipids as needed, and, in severe cases, using bicarbonate therapy or dialysis to manage acid–base status. **Nutritional support**, including nasogastric or gastrostomy feeding, ensures adequate caloric intake and may include specialized mitochondrial “cocktails” of vitamins and cofactors such as thiamine, riboflavin, L-carnitine, and alpha-lipoic acid, although their specific benefit in MC3DN10 has not been studied.[2][7][8][17]

### 12.2 Advanced and experimental therapeutics

No **gene therapy** or RNA-based therapies have yet been reported for MC3DN10, but the successful **in vitro complementation** of patient fibroblasts via lentiviral overexpression of wild-type UQCRFS1 provides a conceptual proof of concept for future gene-replacement strategies.[8][17] Gusic et al. demonstrated that introduction of wild-type UQCRFS1 restored complex III assembly, increased UQCRFS1 protein levels, and normalized oxygen consumption in fibroblasts from both probands.[8][17] In principle, similar approaches using adeno-associated virus (AAV) or lentiviral vectors could be adapted for in vivo gene therapy targeting cardiac and skeletal muscle, although the challenges of delivering nuclear-encoded mitochondrial proteins, achieving broad tissue distribution, and ensuring long-term safety are substantial.

Cell-based therapies, such as **stem cell transplantation**, are not directly applicable to a systemic, nuclear-encoded mitochondrial disorder, although autologous induced pluripotent stem cells (iPSCs) derived from patients could be used as experimental platforms to test drugs or gene-editing approaches. Genome-editing technologies, including CRISPR/Cas9, could theoretically correct UQCRFS1 mutations in hematopoietic or muscle progenitors, but practical and ethical barriers currently preclude clinical use.

There are no **clinical trials** specifically targeting MC3DN10 in the available resources, and experimental therapies must be extrapolated from broader mitochondrial disease research. Potential future interventions might include small molecules that stabilize complex III, antioxidants targeting mitochondrial ROS, or modulators of mitochondrial biogenesis (e.g., PGC-1α activators). However, these remain speculative and untested in UQCRFS1-related disease.

### 12.3 Treatment strategies and personalized medicine

Given the heterogeneity of mitochondrial disorders and the unique molecular defect in MC3DN10, **personalized medicine** approaches are particularly relevant. In this context, treatment strategies should be tailored based on the specific UQCRFS1 genotype, residual enzyme activity, and clinical phenotype. For example, patients with missense variants that impair mitochondrial targeting (like p.Val14Asp) might benefit from strategies that enhance mitochondrial import or stabilize mislocalized protein, whereas those with truncating variants may require interventions that increase expression from the remaining functional allele or deliver exogenous protein or gene constructs.[5][8][17]

The **treatment algorithm** for a suspected MC3DN10 case might involve: first, comprehensive clinical and biochemical evaluation to document complex III deficiency; second, NGS-based genetic testing to confirm UQCRFS1 mutations; third, initiation of supportive therapy including coenzyme Q\(_{10}\) and metabolic optimization; and fourth, ongoing reassessment of cardiac, neuromuscular, and hematologic status with adjustments to therapy as needed.[2][7][8][17] Further personalization could draw on patient-specific data from functional assays, such as fibroblast respiration and complementation studies, to predict responsiveness to certain interventions.

Combination therapies, such as coenzyme Q\(_{10}\) plus antioxidants, plus conventional cardiac medications, are likely to be more effective than any single agent, although formal evidence is lacking. Because of the risk of side effects from polypharmacy in infants, careful monitoring and titration are essential. Pharmacogenomic considerations, such as variations in coenzyme Q\(_{10}\) metabolism or drug transporters, are not yet described for MC3DN10 but may become relevant as more patients are treated and studied.

Overall, **treatment for MC3DN10 remains largely empirical and supportive**, with coenzyme Q\(_{10}\) representing the most promising specific therapy based on limited case evidence. Future development of gene-targeted therapies, informed by successful in vitro complementation and advances in mitochondrial gene therapy, offers hope for more definitive interventions.[2][5][7][8][17]

---

## 13. Prevention

### 13.1 Primary, secondary, and tertiary prevention

In a monogenic autosomal recessive disorder like MC3DN10, **primary prevention** focuses on preventing conception or birth of affected individuals through **genetic counseling** and reproductive options for at-risk couples. Families with a known history of UQCRFS1-related mitochondrial complex III deficiency should be offered carrier testing and informed about the 25% recurrence risk for each pregnancy in which both parents are carriers.[2][7][8][17] Options such as **preimplantation genetic testing (PGT)** with in vitro fertilization or targeted **prenatal diagnosis** can be discussed, allowing parents to make informed reproductive choices.

**Secondary prevention** in MC3DN10 involves early detection of disease in individuals who already carry biallelic UQCRFS1 mutations but are pre-symptomatic or in early stages. This could include **cascade screening** of siblings and relatives of an affected child, combined with clinical and biochemical monitoring to identify early signs of cardiomyopathy, lactic acidosis, or alopecia.[2][7][8][17] Currently, there is no population-level newborn screening program for MC3DN10, given the low prevalence and lack of a simple biomarker, but targeted newborn screening in high-risk families is conceivable.

**Tertiary prevention** focuses on preventing complications and minimizing disability in individuals already affected by MC3DN10. This includes aggressive management of heart failure and arrhythmias, prompt treatment of infections and metabolic crises, nutritional support, physical and occupational therapy to address hypotonia and developmental delays, and psychosocial support for coping with chronic illness and alopecia.[2][7][8][17] These interventions aim to slow disease progression, improve quality of life, and extend survival.

### 13.2 Genetic counseling and risk stratification

**Genetic counseling** is a key component of prevention strategies for MC3DN10. Counselors can evaluate family history, coordinate carrier testing for UQCRFS1 pathogenic variants, and provide individualized risk assessments.[2][7][8][17] In consanguineous families, the likelihood of both parents carrying the same pathogenic allele is higher, necessitating particular attention to pre-marital or preconception counseling. Risk stratification involves identifying individuals who carry one or two pathogenic UQCRFS1 alleles and distinguishing between carriers and affected individuals.

For couples who are both carriers, reproductive options include natural conception with prenatal diagnosis, PGT with embryo selection, use of donor gametes, or adoption. For women who become pregnant and are at risk of having an affected child, **prenatal testing** via chorionic villus sampling (at 10–12 weeks gestation) or amniocentesis (at 15–18 weeks) can determine whether the fetus is affected, enabling informed decision-making and preparation for specialized perinatal care if pregnancy continues.[2][7][8][17]

### 13.3 Public health and behavioral interventions

From a public health perspective, MC3DN10 is too rare to justify broad-based screening or targeted interventions outside of high-risk families. However, general public health measures that support **genetic literacy**, access to genetic services, and appropriate referral pathways for suspected mitochondrial disease can indirectly aid in early recognition and prevention of severe complications. Environmental interventions such as reducing exposure to mitochondrial toxins are generic and not specific to MC3DN10 but may benefit individuals with known mitochondrial vulnerabilities.

Behavioral interventions for affected individuals and families include education about **avoiding fasting**, recognizing early signs of metabolic decompensation (e.g., increased lethargy, tachypnea, worsening hypotonia), and seeking prompt medical care during infections or other stressors. Genetic counseling and psychosocial support also play important roles in helping families cope with the emotional and practical challenges posed by a severe, early-onset, ultra-rare disorder.[2][7][8][17]

---

## 14. Other Species and Natural Disease

### 14.1 Orthologous genes and evolutionary conservation

The UQCRFS1 gene is highly conserved across eukaryotes, reflecting the fundamental importance of the Rieske iron–sulfur protein in mitochondrial respiration. NCBI Gene lists orthologs in multiple species, including **Pyxicephalus adspersus** (African bullfrog) and **Gallus gallus** (chicken), where UQCRFS1 orthologs are annotated with similar gene names and functions.[3][4] For example, the chicken UQCRFS1 gene resides on chromosome 11 and encodes a mitochondrial inner membrane subunit of complex III, as in humans.[4] UniProt for bovine UQCRFS1 (P13272) notes that the protein is a component of ubiquinol–cytochrome c oxidoreductase and undergoes proteolytic processing, yielding a retained mitochondrial targeting sequence (subunit 9) that is incorporated into the complex, paralleling the situation in humans.[14]

This **evolutionary conservation** of sequence and function across vertebrates suggests that the fundamental mechanisms of UQCRFS1-related complex III assembly and activity are conserved, and that mutations in UQCRFS1 are likely to have similar bioenergetic consequences in other species.[3][4][10][14] It also validates the use of model organisms to study UQCRFS1 function and complex III biology.

### 14.2 Natural disease in animals

Despite the presence of UQCRFS1 orthologs in many animals, there are currently **no well-documented naturally occurring animal diseases** explicitly linked to UQCRFS1 mutations in the veterinary literature or in resources such as OMIA for animal genetics (not represented in the provided search results). Complex III deficiencies have been reported in animals, but most described cases are due to other genes or remain genetically unresolved. Given the essential role of complex III in cellular energy metabolism, it is plausible that biallelic loss-of-function mutations in UQCRFS1 would be embryonic lethal in many species, limiting the opportunity to observe liveborn animals with analogous disease.

However, diseases caused by mutations in other complex III-related genes, such as **TTC19**, have been modeled in animals and demonstrate phenotypic similarities to human mitochondrial disease, including progressive neurological decline and complex III deficiency.[11][13] In the Ttc19 knockout mouse, for example, progressive neurological and metabolic decline, decreased complex III activity, and increased ROS production were observed, with TTC19 shown to bind to the fully assembled complex III dimer after incorporation of the iron–sulfur Rieske protein (UQCRFS1) and to regulate removal of UQCRFS1-derived N-terminal fragments.[11][13] These findings indirectly support the relevance of UQCRFS1 function in animal models.

### 14.3 Comparative pathology and zoonotic considerations

Comparative pathology between human MC3DN10 and potential animal analogues is currently limited to inference from model organisms and structural biology. The shared dependence on UQCRFS1 across species implies that complex III dysfunction will broadly affect cardiac, neurologic, and metabolic systems in animals as in humans. However, species-specific differences in energy metabolism, development, and organ vulnerability may shape distinct phenotypic patterns. For example, small mammals with higher metabolic rates may be even more sensitive to complex III defects, while some species may tolerate partial impairment better due to metabolic flexibility.

There is no **zoonotic potential** associated with UQCRFS1-related mitochondrial complex III deficiency, as it is a non-infectious, non-communicable genetic disorder. It cannot be transmitted between species except through germline inheritance. Cross-species susceptibility relates only to the potential for analogous genetic defects in orthologous genes to cause similar diseases in different animals, not to contagious transmission.[3][4][14]

---

## 15. Model Organisms and Experimental Systems

### 15.1 Animal models

There is currently no published **Uqcrfs1 knockout or knock-in mouse model** specifically designed to mimic human MC3DN10 in the provided search results. However, several related models inform our understanding of complex III biology and Rieske protein function. The most relevant is the **Ttc19 knockout mouse**, which models a distinct nuclear complex III deficiency but highlights the role of UQCRFS1 processing and turnover.[11][13] In this model, Ttc19-deficient mice exhibit progressive neurological decline, metabolic abnormalities, decreased complex III activity, and increased ROS production, demonstrating the importance of TTC19 in preserving the structural and functional integrity of complex III.[11] The study showed that TTC19 binds to the fully assembled complex III dimer after incorporation of UQCRFS1 and that, under normal conditions, UQCRFS1 N-terminal fragments are rapidly removed. In the absence of TTC19, these fragments accumulate within complex III, causing structural and functional impairment.[11][13]

Although TTC19 is distinct from UQCRFS1, this model underscores how disruption of UQCRFS1 dynamics—whether at the level of full-length protein, processed fragments, or interacting factors—leads to complex III deficiency and neurological disease. It also suggests that complete loss of UQCRFS1 might result in even more severe phenotypes, potentially embryonic lethality, which may explain the lack of published Uqcrfs1 knockout models.

### 15.2 Structural and in vitro models

High-resolution **cryo-electron microscopy (cryo-EM)** and X-ray crystallography of bovine and avian complex III have served as powerful structural “models” for understanding UQCRFS1’s role. Zong et al. refined previous structures and identified the full-length N-terminal processed peptide UQCRFS1N within the complex III dimer, demonstrating that it links the two protomers and establishing that the intact complex comprises 21 subunits rather than 22.[10] This structural insight informs how mutations in UQCRFS1 that affect its N-terminal region might disrupt dimerization and respirasome assembly, and thus provides a molecular rationale for observed functional defects.[10][14]

In vitro **cellular models** are particularly important in MC3DN10 research. Fibroblasts derived from the two probands have functioned as disease models in which the biochemical and cellular consequences of UQCRFS1 mutations can be studied in detail.[8][17] Gusic et al. used these cells to demonstrate reduced UQCRFS1 protein abundance, impaired complex III assembly, decreased complex III activity, and diminished oxygen consumption, and then used lentiviral complementation with wild-type UQCRFS1 to rescue these defects.[8][17] This experimental system recapitulates key aspects of the human disease at the cellular level and serves as a platform for testing candidate therapies, such as coenzyme Q\(_{10}\), antioxidants, or gene therapy constructs, in a controlled environment.

The fibroblast model also allows exploration of cell-type specificity, although it may not fully capture the vulnerabilities of cardiomyocytes, neurons, or hair follicle cells. Future studies using **iPSC-derived cardiomyocytes or neurons** from MC3DN10 patients could provide more detailed insight into tissue-specific pathophysiology and therapeutic responses.

### 15.3 Applications and limitations of models

Model systems for UQCRFS1-related disease and complex III dysfunction have several key **applications**. Animal models like the Ttc19 knockout mouse shed light on complex III biogenesis, the role of UQCRFS1 fragments, and the consequences of impaired turnover and ROS accumulation.[11][13] Structural models elucidate how UQCRFS1N bridges complex III protomers and contributes to respirasome assembly, offering hypotheses as to how specific mutations may destabilize the complex.[10][14] Cellular models demonstrate the rescue of mitochondrial function by gene complementation, supporting the feasibility of gene therapy and facilitating preclinical testing of candidate drugs.[8][17]

However, these models also have **limitations**. The Ttc19 knockout mouse does not replicate the exact genetic lesion of MC3DN10 and primarily manifests neurological rather than cardiomyopathic phenotypes, limiting direct extrapolation to UQCRFS1 deficiency.[11][13] Structural studies use bovine and chicken complexes, which, while highly conserved, may differ in subtle ways from human complex III.[10][14] Fibroblasts, although accessible and useful for mechanistic studies, may not fully reflect the metabolic demands and signaling environment of heart or brain tissue, potentially underestimating or misrepresenting certain aspects of disease.[8][17] Moreover, embryonic lethality in complete UQCRFS1 knockout animals would prevent study of postnatal phenotypes unless conditional or hypomorphic alleles are used.

Despite these limitations, the combination of animal, structural, and cellular models provides a robust framework for understanding the molecular pathogenesis of UQCRFS1-related complex III deficiency and for exploring potential therapeutic interventions.[8][10][11][13][14][17]

---

## Conclusion

UQCRFS1-related mitochondrial complex III deficiency (MC3DN10) represents a paradigmatic example of a **nuclear-encoded mitochondrial disease** in which a single gene encoding a critical respiratory chain subunit can cause a severe, early-onset, multisystem disorder. The causal gene, **UQCRFS1**, encodes the Rieske iron–sulfur protein of complex III, a catalytic subunit essential for electron transfer from ubiquinol to cytochrome c and for integration of complex III into higher-order respiratory supercomplexes.[1][2][5][10][14] Biallelic loss-of-function variants in UQCRFS1—whether splice-site, missense affecting mitochondrial targeting, or truncating—disrupt mitochondrial import, processing, and assembly of the Rieske protein, leading to isolated complex III deficiency, impaired oxidative phosphorylation, lactic acidosis, and increased ROS generation.[5][8][10][11][13][14][17] 

Clinically, MC3DN10 is characterized, based on limited but compelling evidence, by fetal bradycardia, hypertrophic cardiomyopathy, lactic acidosis, hypotonia, poor feeding, alopecia totalis, and hematologic abnormalities such as thrombocytopenia and normochromic anemia, typically presenting in the fetal or neonatal period.[2][5][7][8][16][17][18] The disease follows an **autosomal recessive** inheritance pattern with high penetrance for severe early-onset manifestations, and is currently known from only two unrelated probands, underscoring its ultra-rare nature.[2][5][7][8][17] Biochemical testing reveals isolated complex III deficiency in fibroblasts and potentially in muscle, and genetic diagnosis relies on next-generation sequencing to identify biallelic pathogenic UQCRFS1 variants.[2][7][8][17]

Mechanistic studies highlight the complex interplay between UQCRFS1, complex III assembly, and proteins such as TTC19 that regulate UQCRFS1 fragment turnover and holocomplex stability, situated within the broader context of mitochondrial respiratory chain biology.[10][11][13][14] Structural analyses show that the N-terminal processed peptide UQCRFS1N remains bound within complex III and bridges the two protomers, revealing complex III to be a 21-subunit asymmetric dimer and supporting the idea that both protomers can interact with complex I to form megacomplexes.[10][14] Cellular complementation experiments, in which wild-type UQCRFS1 restores complex III activity and respiration in patient-derived fibroblasts, not only confirm causality but also suggest avenues for future gene-based therapies.[8][17]

Therapeutically, management is largely **supportive**, focusing on optimization of metabolic status, cardiac care, and developmental support. The use of **high-dose coenzyme Q\(_{10}\)** in one proband led to sustained clinical improvement despite the absence of measurable in vitro changes in fibroblast respiration, hinting at a beneficial clinical effect of ubiquinone supplementation and pointing toward potential small-molecule therapeutic strategies.[8][17] No gene therapy trials for MC3DN10 exist yet, but the success of in vitro gene replacement experiments underscores the feasibility of such approaches in principle.[8][17] Prevention strategies emphasize genetic counseling, carrier testing, and reproductive options for at-risk families, given the high recurrence risk for autosomal recessive disease.[2][7][8][17]

Significant **knowledge gaps** remain. The full clinical spectrum of UQCRFS1-related disease is unknown, and additional patients will be needed to delineate variability in onset, severity, and organ involvement. The long-term natural history, potential late-onset manifestations, and optimal management strategies remain to be established. Future research priorities include systematic identification and characterization of new MC3DN10 cases through international registries; detailed functional analysis of additional UQCRFS1 variants; exploration of tissue-specific vulnerability, particularly in hair follicles and hematopoietic cells; and development of targeted therapies, including gene-replacement and small-molecule approaches.

Despite its rarity, MC3DN10 offers broader lessons for mitochondrial medicine. It illustrates how a **single nuclear gene defect** in a core respiratory complex can produce a distinctive and diagnostically informative phenotype; how integration of exome sequencing, biochemical assays, structural biology, and functional complementation can definitively establish new gene–disease relationships; and how deep understanding of respiratory chain architecture and assembly factors such as TTC19 can inform both mechanism and therapy.[2][5][7][8][10][11][13][14][17] Continued study of UQCRFS1 and related complex III disorders will not only improve care for the few individuals affected by MC3DN10 but also enrich our understanding of mitochondrial bioenergetics, cardiomyopathy, hair biology, and hematopoiesis in health and disease.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 2 |
| Resolved | 2 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 2 |
| On topic | 2 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 37 |
| Resolved | 35 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 2 |
| Unverifiable | 0 |
| Terms whose name was checked | 28 |
| Terms named correctly | 19 |
| Terms named as a **different** term | 3 |
| Terms whose name is worth a second look | 6 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `HP:0007413` (2 mentions) - the report calls it "Alopecia totalis"; HP calls it **Nevus flammeus of the forehead**
- `UBERON:0004270` (1 mention) - the report calls it "scalp"; UBERON calls it **lower leg connective tissue**
- `NCIT:C769` (1 mention) - the report calls it "Coenzyme Q10"; NCIT calls it **Prednisolone**

### Obsolete terms

These terms are real but deprecated. Citing one is not a fabrication; it does mean the report is naming something the ontology has retired:

- `GO:0005750` (obsolete mitochondrial respiratory chain complex III) (2 mentions) - replaced by `GO:0045275`
- `UBERON:0002253` (UBERON_0002253) (1 mention) - replaced by `UBERON:0002244`

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0001662` (2 mentions) - the report calls it "Fetal bradycardia"; HP calls it **Bradycardia**
- `HP:0001531` (2 mentions) - the report calls it "Poor feeding in infancy"; HP calls it **Failure to thrive in infancy**, and lists "Weight faltering in infancy" among its other names
- `GO:0005750` (2 mentions) - the report calls it "mitochondrial respiratory chain complex III"; GO calls it **obsolete mitochondrial respiratory chain complex III**
- `CL:0000746` (2 mentions) - the report calls it "cardiomyocyte"; CL calls it **cardiac muscle cell**, and lists "cardiomyocyte" among its other names
- `CL:0000187` (2 mentions) - the report calls it "skeletal muscle cell"; CL calls it **muscle cell**
- `UBERON:0001134` (2 mentions) - the report calls it "skeletal muscle organ"; UBERON calls it **skeletal muscle tissue**, and lists "skeletal muscle" among its other names