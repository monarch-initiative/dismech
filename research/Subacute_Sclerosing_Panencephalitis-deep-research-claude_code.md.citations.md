# Citations for Research Query

**Query:** # Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Subacute Sclerosing Panencephalitis
- **MONDO ID:** MONDO:0009835 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** OMIM:260470
- **Synonyms:** Immunosuppressive measles encephalitis; SSPE; Subacute inclusion body encephalitis; Subacute sclerosing panencephalitis (disorder) [ambiguous]; Van Bogaert disease; Van Bogaert encephalitis
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Subacute Sclerosing Panencephalitis** covering all of the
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

**Provider:** claude_code
**Generated:** 2026-12-01T02:43:18.109839

1. https://pmc.ncbi.nlm.nih.gov/articles/PMC11808179/**
2. https://pmc.ncbi.nlm.nih.gov/articles/PMC8721695/**:
3. https://www.ncbi.nlm.nih.gov/books/NBK560673/**
4. https://pmc.ncbi.nlm.nih.gov/articles/PMC8286205/**
5. https://www.omim.org/entry/260470
6. https://www.ncbi.nlm.nih.gov/medgen/52527
7. https://www.orpha.net/en/disease/detail/2806
8. https://meshb.nlm.nih.gov/record/ui?name=Subacute%20Sclerosing%20Panencephalitis
9. http://id.nlm.nih.gov/mesh/D013344
10. https://bmcpediatr.biomedcentral.com/articles/10.1186/1471-2431-5-47`
11. https://link.springer.com/article/10.1186/1471-2431-5-47`
12. https://idp.springer.com/authorize?...`
13. https://academic.oup.com/cid/article/65/2/226/3106013`
14. https://www.msdmanuals.com/professional/pediatrics/miscellaneous-viral-infections-in-infants-and-children/subacute-sclerosing-panencephalitis-sspe`
15. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE%3A%22subacute%20sclerosing%20panencephalitis%22%20AND%20(PUB_YEAR%3A2019%20OR%20PUB_YEAR%3A2020%20OR%20PUB_YEAR%3A2021%20OR%20PUB_YEAR%3A2022%20OR%20PUB_YEAR%3A2023%20OR%20PUB_YEAR%3A2024%20OR%20PUB_YEAR%3A2025
16. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE%3A%22subacute%20sclerosing%20panencephalitis%22%20AND%20(incidence%20OR%20epidemiology%20OR%20prognosis%20OR%20survival%20OR%20clinical%20profile
17. https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FMONDO_0009835
18. https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FMONDO_0009835/hierarchicalParents
19. https://ontology.jax.org/api/network/annotation/OMIM:260470
20. https://www.ebi.ac.uk/ols4/api/search
21. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22subacute%20sclerosing%20panencephalitis%22%20AND%20(fusion%20protein%20OR%20hyperfusogenic%20OR%20matrix%20protein%20OR%20neuropathogenesis%20OR%20persistence
22. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22subacute%20sclerosing%20panencephalitis%22%20AND%20(treatment%20OR%20isoprinosine%20OR%20inosiplex%20OR%20interferon%20OR%20ribavirin%20OR%20favipiravir%20OR%20therapy
23. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22subacute%20sclerosing%20panencephalitis%22%20AND%20(mouse%20OR%20mice%20OR%20hamster%20OR%20transgenic%20OR%20animal%20model%20OR%20CD46%20OR%20SLAM%20OR%20organoid%20OR%20iPSC
24. https://www.ebi.ac.uk/ols4/api/search`
25. https://journals.plos.org/plospathogens/article?id=10.1371/journal.ppat.1011817
26. https://www.mdpi.com/1999-4915/14/4/733
27. https://doi.org/10.3390/v14040733
28. https://ijponline.biomedcentral.com/articles/10.1186/s13052-025-02026-3
29. https://link.springer.com/article/10.1186/s13052-025-02026-3
30. https://idp.springer.com/authorize?
31. https://www.nature.com/articles/s44298-023-00014-0
32. https://idp.nature.com/authorize?
33. https://pubmed.ncbi.nlm.nih.gov/3167982/
34. https://www.msdmanuals.com/professional/pediatrics/miscellaneous-viral-infections-in-infants-and-children/subacute-sclerosing-panencephalitis-sspe
35. https://www.findacode.com/icd-11/code-1098683540.html
36. https://www.cismef.org/page/detail/en/ICD11_SS_1098683540
37. https://www.aapc.com/codes/icd-10-codes/A81.1
38. https://secure.ssa.gov/POMS.NSF/lnx/0423022505
39. https://academic.oup.com/cid/article/65/2/226/3106013
40. https://pubmed.ncbi.nlm.nih.gov/16554134/
41. https://pubmed.ncbi.nlm.nih.gov/16464898/
42. https://pubmed.ncbi.nlm.nih.gov/40432323/
43. https://pubmed.ncbi.nlm.nih.gov/40107908/
44. https://pubmed.ncbi.nlm.nih.gov/40485409/
45. https://pubmed.ncbi.nlm.nih.gov/40235044/
46. https://wwwnc.cdc.gov/eid/article/9/10/pdfs/03-0180.pdf
47. https://academic.oup.com/ije/article/36/6/1334/821076
48. https://pmc.ncbi.nlm.nih.gov/articles/PMC11808179
49. https://www.ncbi.nlm.nih.gov/books/NBK560673/
50. https://thieme-connect.de/products/all/doi/10.1055/s-2006-924724
51. https://www.jstage.jst.go.jp/article/juoeh/32/2/32_KJ00006394168/_article
52. https://www.thieme-connect.de/products/ejournals/html/10.1055/s-0033-1338134
53. https://pmc.ncbi.nlm.nih.gov/articles/PMC1719740
54. https://www.cdc.gov/mmwr/volumes/65/wr/mm6501a3.htm
55. https://rupress.org/jem/article/202/9/1185/52960/A-role-for-dual-viral-hits-in-causation-of
56. https://pubmed.ncbi.nlm.nih.gov/35262436/
57. https://pubmed.ncbi.nlm.nih.gov/38748762/
58. https://pubmed.ncbi.nlm.nih.gov/39904487/
59. https://pubmed.ncbi.nlm.nih.gov/40531784/
60. https://pubmed.ncbi.nlm.nih.gov/40064161/
61. https://pubmed.ncbi.nlm.nih.gov/17652019/
62. https://sciforum.net/paper/37377
63. https://clinicaltrials.gov/study/NCT04014543
64. https://www.frontiersin.org/article/10.3389/fmicb.2019.01832/full
65. https://technet-21.org/en/manual-introduction/chapter-1-measles-and-rubella-an-overview/1-1-the-structure-and-biology-of-measles-virus
66. https://uniprot.org/taxonomy/11234
67. https://swissmodel.expasy.org/repository/uniprot/P69358
68. https://pubmed.ncbi.nlm.nih.gov/2915379/
69. https://pubmed.ncbi.nlm.nih.gov/6888557/
70. https://pubmed.ncbi.nlm.nih.gov/25520515/
71. https://pmc.ncbi.nlm.nih.gov/articles/PMC4325728
72. https://pmc.ncbi.nlm.nih.gov/articles/PMC8106313
73. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12090747/
74. https://pmc.ncbi.nlm.nih.gov/articles/PMC2953189
75. https://pubmed.ncbi.nlm.nih.gov/29466428/
76. https://pubmed.ncbi.nlm.nih.gov/38329336/
77. https://doaj.org/article/0f60ff328b434ef0b770237889f31a93
78. https://link.springer.com/content/pdf/10.1186/1743-422X-10-283.pdf
79. https://pmc.ncbi.nlm.nih.gov/articles/PMC6364028
80. https://pubmed.ncbi.nlm.nih.gov/7565688/
81. https://uniprot.org/taxonomy/3052345
82. https://pmc.ncbi.nlm.nih.gov/articles/PMC8263006
83. https://hpscreg.eu/browse/publication/3754
84. https://pubmed.ncbi.nlm.nih.gov/36706187/
85. https://pubmed.ncbi.nlm.nih.gov/2754393/
86. https://actaneurocomms.biomedcentral.com/counter/pdf/10.1186/s40478-023-01565-2.pdf
87. https://omicsdi.org/dataset/geo/GSE272560
88. https://www.omicsdi.org/dataset/geo/GSE155884
89. https://www.omicsdi.org/dataset/geo/GSE42264
90. https://pubmed.ncbi.nlm.nih.gov/8846771/
91. https://pubmed.ncbi.nlm.nih.gov/41489140/
92. https://radiopaedia.org/articles/subacute-sclerosing-panencephalitis-1?lang=us
93. https://pubmed.ncbi.nlm.nih.gov/11545478/
94. https://wwwnc.cdc.gov/eid/article/32/11/26-1395
95. https://pubmed.ncbi.nlm.nih.gov/4113955/
96. https://kenbenoit.net/pdfs/J%20Child%20Neurol-2003-Gascon-819-27.pdf
97. https://pubmed.ncbi.nlm.nih.gov/40024890/
98. https://www.journals.vu.lt/neurologijos_seminarai/en/article/view/38407/39252
99. https://pubmed.ncbi.nlm.nih.gov/20706040/
100. https://pubmed.ncbi.nlm.nih.gov/42460048/
101. https://pubmed.ncbi.nlm.nih.gov/16356180/
102. https://rarediseases.org/rare-diseases/subacute-sclerosing-panencephalitis/
103. https://rarediseases.info.nih.gov/diseases/7708/subacute-sclerosing-panencephalitis
104. https://pubmed.ncbi.nlm.nih.gov/40701692/
105. https://pubmed.ncbi.nlm.nih.gov/40483442/
106. https://pubmed.ncbi.nlm.nih.gov/10905971/
107. https://pubmed.ncbi.nlm.nih.gov/16829007/
108. https://pubmed.ncbi.nlm.nih.gov/26809815/
109. https://pubmed.ncbi.nlm.nih.gov/40893417/
110. https://pubmed.ncbi.nlm.nih.gov/3531224/
111. https://pubmed.ncbi.nlm.nih.gov/41600783/
112. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8286205/
113. https://pubmed.ncbi.nlm.nih.gov/40250857/
114. https://pubmed.ncbi.nlm.nih.gov/40291041/
115. https://pubmed.ncbi.nlm.nih.gov/22002104/
116. https://pubmed.ncbi.nlm.nih.gov/40323619/
117. https://pubmed.ncbi.nlm.nih.gov/40695445/
118. https://pubmed.ncbi.nlm.nih.gov/40024891/
119. https://jamanetwork.com/journals/jamaneurology/fullarticle/577907
120. https://brit-thoracic.org.uk/document-library/clinical-statements/aspiration-pneumonia/bts-clinical-statement-on-aspiration-pneumonia
121. https://doi.org/10.21203/rs.3.rs-5899666/v1
122. https://pubmed.ncbi.nlm.nih.gov/39583179/
123. https://pubmed.ncbi.nlm.nih.gov/41205057/
124. https://pubmed.ncbi.nlm.nih.gov/15561836/
125. https://neuro.psychiatryonline.org/doi/10.1176/appi.neuropsych.12100244
126. https://www.cdc.gov/measles/downloads/measles-immune-globulin-post-exposure-prophylaxis.pdf
127. https://www.immunize.org/ask-experts/when-is-it-appropriate-to-use-mmr-vaccine-for-measles-post-exposure-prophylaxis
128. https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_miscellaneous_70079068
129. https://wwwnc.cdc.gov/eid/article/31/12/pdfs/25-0329.pdf
130. https://pmc.ncbi.nlm.nih.gov/articles/PMC20780
131. https://pubmed.ncbi.nlm.nih.gov/3262624/
132. https://catalog.lib.kyushu-u.ac.jp/opac_download_md/1931825/med3139.pdf
133. https://pubmed.ncbi.nlm.nih.gov/4118868/
134. https://pubmed.ncbi.nlm.nih.gov/4203087/
135. https://www.merckmanuals.com/professional/pediatrics/common-viral-infections-in-infants-and-children/subacute-sclerosing-panencephalitis-sspe
136. https://bvbvf1.bib-bvb.de/vufind/PrimoRecord/cdi_proquest_miscell
137. https://library.kab.ac.ug/Record/doaj-art-1c2b6a8fb24d4fffb436dd03af966b82
138. https://library.kab.ac.ug/Record/doaj-art-869d9907d8a54fd8809b59278b41a043
139. https://openaccess.library.uitm.edu.my/find/Record/doaj-art-e83cfa5dac934a30a76f3d20b4d58b89/Description
140. https://www.ebi.ac.uk/europepmc/webservices/rest/search
141. https://pubmed.ncbi.nlm.nih.gov/16260490/
142. https://pubmed.ncbi.nlm.nih.gov/37143123/
143. https://pubmed.ncbi.nlm.nih.gov/39924947/
144. https://pubmed.ncbi.nlm.nih.gov/33910952/
145. https://pubmed.ncbi.nlm.nih.gov/37166307/
146. https://pubmed.ncbi.nlm.nih.gov/34788082/
147. https://pubmed.ncbi.nlm.nih.gov/31619560/
148. https://pubmed.ncbi.nlm.nih.gov/29298883/
149. https://pubmed.ncbi.nlm.nih.gov/33903248/
150. https://pubmed.ncbi.nlm.nih.gov/42485314/
151. https://pubmed.ncbi.nlm.nih.gov/34452447/
152. https://pubmed.ncbi.nlm.nih.gov/24109233/
153. https://pubmed.ncbi.nlm.nih.gov/34061592/
154. https://pubmed.ncbi.nlm.nih.gov/33916225/
155. https://pubmed.ncbi.nlm.nih.gov/37034052/
156. https://pubmed.ncbi.nlm.nih.gov/35340572/
157. https://pubmed.ncbi.nlm.nih.gov/33467470/
158. https://pubmed.ncbi.nlm.nih.gov/39509004/
159. https://pubmed.ncbi.nlm.nih.gov/35458463/
160. https://pubmed.ncbi.nlm.nih.gov/38512528/
161. https://pubmed.ncbi.nlm.nih.gov/32818389/
162. https://pubmed.ncbi.nlm.nih.gov/36278299/
163. https://pubmed.ncbi.nlm.nih.gov/30728259/
164. https://pubmed.ncbi.nlm.nih.gov/27040363/
165. https://pubmed.ncbi.nlm.nih.gov/42418784/
166. https://pubmed.ncbi.nlm.nih.gov/38380931/
167. https://pubmed.ncbi.nlm.nih.gov/42259188/
168. https://pubmed.ncbi.nlm.nih.gov/30487282/