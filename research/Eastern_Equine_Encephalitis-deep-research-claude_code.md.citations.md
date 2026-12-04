# Citations for Research Query

**Query:** # Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Eastern Equine Encephalitis
- **MONDO ID:** MONDO:0005736 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** Eastern equine encephalomyelitis; Neuroinvasive Eastern equine encephalitis virus infection
- **Category:** Infectious Disease

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Eastern Equine Encephalitis** covering all of the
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
**Generated:** 2026-11-30T18:54:33.725299

1. https://www.ncbi.nlm.nih.gov/nuccore/NC_003899
2. https://www.uniprot.org/taxonomy/11021
3. https://pmc.ncbi.nlm.nih.gov/articles/PMC9477611/
4. https://www.nature.com/articles/s41586-021-04326-0
5. https://idp.nature.com/authorize?response_type=cookie&client_id=grover&redirect_uri=https%3A%2F%2Fwww.nature.com%2Farticles%2Fs41586-021-04326-0
6. https://pmc.ncbi.nlm.nih.gov/articles/PMC3559032/
7. https://wwwnc.cdc.gov/eid/article/19/2/12-0039
8. https://www.cdc.gov/easternequineencephalitis/php/statistics/index.html
9. https://www.cdc.gov/easternequineencephalitis/hcp/clinical-signs/index.html
10. http://id.who.int/icd/entity/682536148
11. http://id.nlm.nih.gov/mesh/D004683","label":"Encephalomyelitis
12. https://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FMONDO_0005736
13. http://www.ebi.ac.uk/ols4/api/ontologies/mondo/terms/http%253A%252F%252Fpurl.obolibrary.org%252Fobo%252FMONDO_0005736/parents
14. https://id.nlm.nih.gov/mesh/lookup/descriptor?label=Encephalomyelitis,%20Equine&match=contains
15. https://www.ncbi.nlm.nih.gov/mesh/?term=Encephalomyelitis%2C+Eastern+Equine
16. https://icd.who.int/browse10/2019/en#/A83.2
17. https://www.ebi.ac.uk/ols4/api/ontologies/ncbitaxon/terms?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FNCBITaxon_11021
18. https://www.merckvetmanual.com/nervous-system/equine-arboviral-encephalomyelitis/equine-arboviral-encephalomyelitis
19. https://aaep.org/resource/eastern-western-equine-encephalomyelitis/
20. https://www.woah.org/en/disease/equine-encephalomyelitis-eastern-and-western/
21. https://pmc.ncbi.nlm.nih.gov/articles/PMC7149415/
22. https://pmc.ncbi.nlm.nih.gov/articles/PMC7713729/
23. https://www.pubmed.gov/33172962/
24. https://pubmed.ncbi.nlm.nih.gov/33172962/
25. https://www.pubmed.gov/34840888/
26. https://pubmed.ncbi.nlm.nih.gov/34840888/
27. https://www.ncbi.nlm.nih.gov/books/NBK557692/
28. https://www.cdc.gov/eastern-equine-encephalitis/hcp/treatment-prevention/index.html
29. https://www.cdc.gov/eastern-equine-encephalitis/hcp/clinical-signs/index.html
30. https://www.cdc.gov/eastern-equine-encephalitis/hcp/diagnosis-testing/index.html
31. https://www.cdc.gov/mosquitoes/guidelines/eastern-equine-encephalitis/human-disease.html
32. https://www.cdc.gov/mosquitoes/guidelines/eastern-equine-encephalitis/laboratory-diagnosis-and-testing.html
33. https://www.cdc.gov/eastern-equine-encephalitis/data-maps/historic-data.html
34. https://www.cdc.gov/eastern-equine-encephalitis/media/pdfs/2024/09/EasternEquineEncephalitis-SurveillanceControlGuidelines_508-h.pdf
35. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22eastern%20equine%20encephalitis%20virus%22%20AND%20pathogenesis&format=json&pageSize=15&resultType=core
36. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22eastern%20equine%20encephalitis%20virus%22%20AND%20%22microRNA%22&format=json&pageSize=10&resultType=core
37. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22eastern%20equine%20encephalitis%22%20AND%20%28neuropathology%20OR%20%22brain%20pathology%22%20OR%20autopsy%29&format=json&pageSize=10&resultType=core
38. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22eastern%20equine%20encephalitis%22%20AND%20%28%22magnetic%20resonance%22%20OR%20MRI%20OR%20neuroimaging%29&format=json&pageSize=10&resultType=core
39. https://www.cdc.gov/mmwr/volumes/69/wr/mm6902a4.htm
40. https://wwwnc.cdc.gov/eid/article/27/8/20-3730_article
41. https://www.cdc.gov/eastern-equine-encephalitis/data-maps/current-year-data.html
42. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22eastern%20equine%20encephalitis%22%20AND%20epidemiology%20AND%20%28surveillance%20OR%20incidence%29&format=json&pageSize=15&resultType=core
43. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22eastern%20equine%20encephalitis%20virus%22%20AND%20%28%22Culiseta%20melanura%22%20OR%20%22Culiseta%22%20OR%20vector%29&format=json&pageSize=12&resultType=core
44. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22eastern%20equine%20encephalitis%22%20AND%20%282019%20outbreak%20OR%20%222019%22%29%20AND%20human&format=json&pageSize=12&resultType=core
45. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22Madariaga%20virus%22&format=json&pageSize=10&resultType=core
46. https://www.ebi.ac.uk/ols4/api/search?q=<QUERY
47. https://pmc.ncbi.nlm.nih.gov/articles/PMC11680025/
48. https://www.anthropic.com/legal/aup
49. https://www.orpha.net/en/disease/detail/83594:
50. https://www.orpha.net/consor/cgi-bin/OC_Exp.php?Lng=GB&Expert=83594:
51. https://rarediseases.info.nih.gov/diseases/10821/eastern-equine-encephalitis
52. https://www.ncbi.nlm.nih.gov/medgen/102258
53. https://disease-ontology.org/term/DOID:10841
54. https://pmc.ncbi.nlm.nih.gov/articles/PMC13431584/
55. https://pmc.ncbi.nlm.nih.gov/articles/PMC10397450/
56. https://viralzone.expasy.org/625
57. https://ictv.global/report/chapter/togaviridae/togaviridae
58. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=%22eastern%20equine%20encephalitis%20virus%22%20AND%20%28genome%20OR%20%22complete%20genome%22%20OR%20phylogenetic%29%20AND%20%28lineage%20OR%20%22lineage%20I%22%29&format=json&pageSize=10&resultType=core
59. https://jamanetwork.com/journals/jama/fullarticle/2837066
60. https://doi.org/10.1001/jama.2025.9073
61. https://jamanetwork.com/journals/jama/fullarticle/2836257
62. https://jamanetwork.com/journals/jama/article-abstract/2836257
63. https://pmc.ncbi.nlm.nih.gov/articles/PMC5953388/
64. https://www.ajtmh.org/view/journals/tpmd/98/5/article-p1472.xml
65. https://pmc.ncbi.nlm.nih.gov/articles/PMC12295480/
66. https://www.cdc.gov/mmwr/volumes/75/wr/mm7516a2.htm
67. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE%3A%22Eastern%20Equine%20Encephalitis%20Virus%20in%20the%20United%20States%2C%202003-2016%22&format=json&pageSize=5&resultType=core
68. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE%3A%22Eastern%20equine%20encephalitis%20in%20children%22&format=json&pageSize=5&resultType=core
69. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE%3A%22Clinical%20and%20neuroradiographic%20manifestations%20of%20eastern%20equine%20encephalitis%22&format=json&pageSize=5&resultType=core
70. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE%3A%22Eastern%20equine%20encephalitis%20virus%20in%20mosquitoes%20and%20their%20role%20as%20bridge%20vectors%22&format=json&pageSize=5&resultType=core
71. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE%3A%22Transmission%20of%20Eastern%20Equine%20Encephalitis%20Virus%20From%20an%20Organ%20Donor%22&format=json&pageSize=5&resultType=core
72. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE%3A%22Safety%20and%20immunogenicity%20of%20a%20trivalent%20virus-like%20particle%20vaccine%22&format=json&pageSize=5&resultType=core
73. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE%3A%22Eastern%20equine%20encephalitis%20and%20use%20of%20IV%20immunoglobulin%20therapy%22&format=json&pageSize=5&resultType=core
74. https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE%3A%22Eastern%20equine%20encephalitis%20in%20a%20flock%20of%20emus%22&format=json&pageSize=5&resultType=core
75. https://www.mdpi.com/1999-4915/18/7/692
76. https://link.springer.com/article/10.1038/s41467-024-50887-9
77. https://idp.springer.com/authorize?response_type=cookie&client_id=springerlink&
78. https://www.nature.com/articles/s41467-024-50887-9
79. https://idp.nature.com/authorize?response_type=cookie&client_id=grover&
80. https://www.mdpi.com/1999-4915/18/5/548
81. http://id.who.int/icd/entity/682536148`
82. https://webarchive.library.unt.edu/web/20080916060132/http://www.nwhc.usgs.gov/publications/field_manual/chapter_20.pdf
83. https://rcsb.org/structure/8ys4
84. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2642680/
85. https://www.mass.gov/news/state-health-officials-raise-risk-from-eee-to-high-in-six-communities
86. https://index.mirasmart.com/AAN2025/PDFfiles/AAN2025-005778.html
87. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4114751/
88. https://www.santepubliquefrance.fr/en/node/35766
89. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6936876/
90. https://loinc.org/69035-4
91. https://covenantlab.testcatalog.org/show/MISC2MAYOEEPC
92. https://dph.georgia.gov/node/56351
93. https://www.boston.com/news/local-news/2024/08/24/first-human-case-of-eee-in-mass-since-2020-prompts-warnings-and-in-one-town-a-curfew/
94. https://www.mass.gov/doc/2025-arbovirus-surveillance-and-response-plan/download
95. https://www.mass.gov/doc/2019-aerial-operations-report/download
96. https://www.mass.gov/doc/2024-mosquito-control-emergency-operations-report/download
97. https://complete.bioone.org/journals/journal-of-medical-entomology/volume-58/issue-6/tjab108/Evaluation-of-a-Methoprene-Aerial-Application-for-the-Control-of/10.1093/jme/tjab108.full
98. https://www.qxmd.com/r/9197215
99. https://www.nih.gov/news-events/news-releases/vaccine-rare-deadly-mosquito-borne-viruses-shows-promise-clinical-trial
100. https://pmc.ncbi.nlm.nih.gov/articles/PMC9329218
101. https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11297306/
102. https://www.doi.org/10.1038/NATURE12869
103. https://www.merckvetmanual.com/poultry/viral-encephalitides/eastern-equine-encephalitis-in-poultry
104. https://agris.fao.org/search/en/records/65de5cf70f3e94b9e5ce5982
105. https://www.mayocliniclabs.com/test-catalog/overview/83917
106. https://pmc.ncbi.nlm.nih.gov/articles/PMC11688096
107. https://ncbi.nlm.nih.gov/books/NBK557692
108. https://www.cidrap.umn.edu/eastern-equine-encephalitis/vermont-documents-rise-eastern-equine-encephalitis-cases-people-horses
109. https://medicine.yale.edu/news-article/presence-of-rare-eastern-equine-encephalitis-virus-has-northeast-towns-on-high-alert/
110. https://pmc.ncbi.nlm.nih.gov/articles/PMC3294553
111. https://stacks.cdc.gov/view/cdc/78286
112. https://pmc.ncbi.nlm.nih.gov/articles/PMC5953388
113. https://chiulab.med.harvard.edu/publications/vldlr-and-apoer2-are-receptors-multiple-alphaviruses
114. https://cryoem.hms.harvard.edu/publications/structural-basis-vldlr-recognition-eastern-equine-encephalitis
115. https://pmc.ncbi.nlm.nih.gov/articles/PMC11869868/
116. https://doaj.org/article/818c812af68e461aac9f50ceb81425c2