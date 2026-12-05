---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-05T07:56:12.950361'
end_time: '2026-12-05T07:59:09.644794'
duration_seconds: 176.69
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Anterior Segment Dysgenesis 5
  mondo_id: MONDO:0011414
  category: Mendelian
  causal_genes: PAX6
  omim_id: OMIM:604229
  synonyms: anterior segment dysgenesis 5, multiple subtypes; Peters anomaly (disease);
    Peters congenital glaucoma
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
  web_search_requests: 19
  num_turns: 24
  total_cost_usd: 1.085835005
  session_id: 81f61d27-a639-4c54-b8c3-90c651d409a7
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 25
  retrieval_calls: 23
  assistant_text_blocks: 3
  unsuccessful_reason: the model marked the report incomplete; its reason is on the
    line that begins 'Incomplete report:'
answer_status: unsuccessful
citation_count: 45
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Anterior Segment Dysgenesis 5
- **MONDO ID:** MONDO:0011414 (if available)
- **Causal gene(s):** PAX6
- **OMIM:** OMIM:604229
- **Synonyms:** anterior segment dysgenesis 5, multiple subtypes; Peters anomaly (disease); Peters congenital glaucoma
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Anterior Segment Dysgenesis 5** covering all of the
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

> **Warning:** claude_code reported that it could not answer this question. What follows is its response, not a finished report.

Neither page could be fetched. Both requests failed with the same error, "proxy refused the connection," so I have no content from either page.

- **https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/604229** (OMIM #604229 mirror): the fetch proxy refused the connection. This is a permanent failure from the fetch layer, so retrying the same URL would fail the same way. I did not retry or try variants.
- **https://ncbi.nlm.nih.gov/medgen/91031**: the fetch proxy refused the connection. Same conclusion: a retry would fail the same way, so I did not repeat it.

Because both failed, I have nothing to report on the title, alternative names, description, clinical features, molecular genetics, inheritance, animal model, clinical synopsis, or the MedGen identifiers, synonyms, and HPO features. I did not fill any of these from memory.

The proxy refusal may be a policy on these hosts rather than a transient problem. If you need these pages, you could try fetching them directly with `gh` or `curl` through the configured proxy, or ask whoever manages the fetch proxy whether these hosts are allowed.

Still researching: I've gathered the founding PAX6 papers, incidence figures and surgical outcomes, and am now looking up mechanism, model and trial details.

**Incomplete report:** PubMed/NCBI E-utilities, OMIM, MedGen and the full-text fetch tools were unreachable from this session, so the report rests on web-search abstracts and snippets; several sections are thin or marked "not retrieved."

# Anterior Segment Dysgenesis 5 (ASGD5; PAX6-related Peters anomaly spectrum): research report

**How I read the request:** This report covers the disease with **MONDO:0011414 / OMIM #604229**. Its causal gene is **PAX6** (paired box 6; HGNC:8620; NCBI Gene 5080; gene MIM 607108; chromosome 11p13). It does not cover Peters anomaly caused by other genes (FOXC1, PITX2, CYP1B1, B3GLCT and others), except where they are needed for the differential diagnosis.

Each claim carries a PMID or URL. Anything not retrieved in this session is marked as such.

---

## 1. Disease information

**Overview.** ASGD5 is "caused by heterozygous mutation in the PAX6 gene on chromosome 11p13." It is autosomal dominant. Reported patients have **Peters anomaly, Axenfeld anomaly and Rieger anomaly** subtypes. Source: OMIM #604229 as summarised in search results ([OMIM mirror](https://git.lsit.ucsb.edu/publicdata/nih-gov/raw/branch/main/www.ncbi.nlm.nih.gov/omim/604229); [LOVD disease 02487](https://databases.lovd.nl/shared/diseases/02487)).

In Peters anomaly the front of the eye develops abnormally: the cornea fails to separate fully from the iris or lens, and the cornea is cloudy ([MedlinePlus](https://medlineplus.gov/genetics/condition/peters-anomaly)).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0011414 | given in the request |
| OMIM (phenotype) | #604229, ASGD5 | [LOVD](https://databases.lovd.nl/shared/diseases/02487) |
| OMIM (gene) | 607108, PAX6 | [NCBI Gene 5080](https://www.ncbi.nlm.nih.gov/gene?term=5080) |
| Orphanet | ORPHA:708 (Peters anomaly) | [DO](https://disease-ontology.org/term/DOID:0060673), [GARD JSON](https://rarediseases.info.nih.gov/assets/singles/7377.json), [Pharos](https://pharos.nih.gov/idg/diseases/MIM:604229) |
| ICD-10(-CM) | Q13.4 (other congenital corneal malformations) | [DO](https://disease-ontology.org/term/DOID:0060673), [PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/6181) |
| MeSH | C537884 (supplementary concept "Peters anomaly") | [MeSH](https://meshb.nlm.nih.gov/record/ui?ui=C537884) |
| Disease Ontology | DOID:0060673 | [DO](https://disease-ontology.org/term/DOID:0060673) |
| MedGen | 91031 | [MedGen](https://ncbi.nlm.nih.gov/medgen/91031) |
| ICD-11 | not retrieved | — |

The ORPHA, ICD and MeSH mappings were checked only on aggregator sites; I could not open Orphanet itself.

**Synonyms:** anterior segment dysgenesis 5, multiple subtypes; ASGD5; Peters anomaly; Peters congenital glaucoma; anterior segment mesenchymal dysgenesis (PAX6-related).

**Inheritance discrepancy:** OMIM gives autosomal dominant. MedGen reportedly lists autosomal recessive, which seems to come from the umbrella Peters anomaly concept. The PAX6 evidence supports **AD** (PMID 8162071).

**Type of data:** All of it is aggregated disease-level data (OMIM, Orphanet, case series). No EHR-derived data were found.

---

## 2. Etiology

**Causal factor:** Germline heterozygous PAX6 variants. Hanson et al. (1994) gave three lines of evidence (PMID [8162071](https://pubmed.ncbi.nlm.nih.gov/8162071/); Nat Genet 6:168–173):
- "a child with Peters' anomaly is deleted for one copy of PAX6";
- in a family with "dominantly inherited anterior segment malformations with variable expression, including typical Peters' anomaly and Rieger anomaly", affected members "are heterozygous for an R26G mutation in the PAX6 paired box";
- "a proportion of Sey/+ Smalleye mice, heterozygous for a nonsense mutation in murine Pax‑6, have an ocular phenotype resembling Peters' anomaly."

**PAX6 explains only a minority of Peters anomaly:**
- Churchill et al. found no PAX6 coding mutations in 15 individuals and concluded that "for the majority of cases PAX 6 is not the 'Peters' anomaly gene'" (PMID [9683959](https://pubmed.ncbi.nlm.nih.gov/9683959/)).
- An exome study of 27 patients with Peters anomaly found one de novo PAX6 variant, c.155G>A p.(Cys52Tyr) ([PMC4395516](https://pmc.ncbi.nlm.nih.gov/articles/PMC4395516)).
- A 2024 J Hum Genet anterior segment dysgenesis cohort notes that a genetic diagnosis is found in about 25% of Peters anomaly cases ([s10038-024-01237-6](https://www.nature.com/articles/s10038-024-01237-6)).

**Risk factors**
- *Genetic:* a heterozygous PAX6 variant (missense or splice-region variants in particular; see §4), and a family history of PAX6-related eye disease.
- *Environmental:* none established for the PAX6 form. Not retrieved: teratogen associations (e.g., fetal alcohol) with Peters anomaly generally.

**Protective factors / gene–environment interactions:** none reported. CTD and GxE searches were not productive.

---

## 3. Phenotypes

Frequencies specific to PAX6 carriers are **not available**. The figures below come from Peters anomaly series of mixed genetic cause.

| Phenotype | HPO | Onset | Severity / course | Frequency (source) |
|---|---|---|---|---|
| Peters anomaly (central corneal opacity with posterior stromal / Descemet / endothelial defect) | HP:0000659 | Congenital | Type 1 mild–moderate; type 2 dense | Defining |
| Central corneal opacity | HP:0011493 | Congenital | Variable | Defining ([MedlinePlus](https://medlineplus.gov/genetics/condition/peters-anomaly)) |
| Iridocorneal adhesions (type 1) | HP:0007840 (Abnormal iris morphology; a better term may exist) | Congenital | — | Common ([Medscape](https://img.medscape.com/pi/iphone/medscapeapp/html/A1200372-business.html)) |
| Keratolenticular adhesion / cataract (type 2) | HP:0000518 (Cataract) | Congenital | Severe, often bilateral | ([EyeWiki](https://eyewiki.aao.org/Peters_Anomaly)) |
| Glaucoma (congenital or secondary) | HP:0001087 / HP:0000501 | Infancy to childhood | Progressive | About 50% in reviews; up to 90% in some series. 93% of type 1 and 100% of type 2 eyes in one 21-eye series ([PMC8219306](https://pmc.ncbi.nlm.nih.gov/articles/PMC8219306)). By stage: stage 1 0%, stage 2 52%, stage 3 75% |
| Axenfeld anomaly | HP:0000656 (Posterior embryotoxon) | Congenital | Mild | Reported in PAX6 families (PMID 10441571) |
| Rieger anomaly | HP:0000586 (Shallow anterior chamber) / iris hypoplasia HP:0007676 | Congenital | Variable | Hanson family (PMID 8162071) |
| Congenital cataract | HP:0000519 | Congenital | — | V54D families (PMID 10441571) |
| Foveal hypoplasia | HP:0007750 | Congenital | Stable | V54D families (PMID 10441571) |
| Reduced visual acuity / amblyopia / nystagmus | HP:0007663 / HP:0000646 / HP:0000639 | Infancy | Often severe | Mean logMAR 1.45 ([PMC8219306](https://pmc.ncbi.nlm.nih.gov/articles/PMC8219306)) |

**Quality of life:** No EQ-5D, SF-36 or other disease-specific quality-of-life data were found. The impact is mainly early-onset low vision and repeated surgery.

**Systemic features:** The PAX6 form is typically ocular. Systemic associations are much more common in bilateral Peters anomaly (71.8%) than unilateral (36.8%) in mixed-cause series ([EyeWiki](https://eyewiki.aao.org/Peters_Anomaly)).

---

## 4. Genetic and molecular information

**Gene:** PAX6 (HGNC:8620; Entrez 5080; MIM 607108; 11p13). It encodes a transcription factor with a paired domain and a homeodomain; the gene has 14 exons, the first three non-coding ([GeneCards](https://www.genecards.org/card/PAX6); [PMC6947179](https://pmc.ncbi.nlm.nih.gov/articles/PMC6947179)).

**Variants reported with an ASGD5 phenotype**

| Variant | Type | Phenotype | Evidence |
|---|---|---|---|
| Heterozygous deletion of PAX6 | Structural (CNV) | Peters anomaly | PMID 8162071 |
| p.Arg26Gly (R26G), paired domain | Missense | Peters and Rieger anomaly, dominant family | PMID 8162071 |
| c.155G>A p.(Cys52Tyr), paired domain | Missense, de novo | Peters anomaly | [PMC4395516](https://pmc.ncbi.nlm.nih.gov/articles/PMC4395516) |
| Exon 5a c.20T>A, Val7Asp of the alternative region (V54D in the PAX6(5a) isoform) | Missense | Peters anomaly, congenital cataract, Axenfeld anomaly, foveal hypoplasia (4 pedigrees) | PMID [10441571](https://pubmed.ncbi.nlm.nih.gov/10441571/) |

For the exon 5a variant, functional work found it "slightly increased NTS binding and decreased CTS transactivation activity to almost half" (PMID 10441571). The authors propose that exon 5a "appears to function as a molecular switch that specifies target genes."

**Genotype–phenotype rule:**
- "Mutations that introduce a premature termination codon … are predominantly associated with aniridia; in contrast, non-aniridia phenotypes are typically associated with missense mutations" (PMID [15918896](https://pubmed.ncbi.nlm.nih.gov/15918896/)).
- Paired-domain missense variants give "atypical phenotypes ranging from mild iris hypoplasia to Peters anomaly and microphthalmia" ([Genes 2019 review, MDPI](https://mdpi.com/2073-4425/10/12/1050)).
- In an 86-patient cohort, the missense subgroup had the mildest phenotype ([JCI Insight 2021, PMC8410060](https://pmc.ncbi.nlm.nih.gov/articles/PMC8410060)).
- **Inferred:** missense ASGD5 variants are hypomorphic or altered-specificity alleles rather than null alleles. Whole-gene deletion (PMID 8162071) shows haploinsufficiency can also produce Peters anomaly.

**Not retrieved:**
- ACMG classifications in ClinVar for these specific variants.
- gnomAD frequencies for these variants and PAX6 constraint scores.

**Origin:** germline, either inherited or de novo. There is no somatic role.

**Modifier genes, epigenetics, chromosomal abnormalities:**
- No modifier genes have been established.
- No epigenetic data.
- 11p13 deletions that include PAX6 (and WT1, giving WAGR) are relevant to the differential diagnosis and to Wilms tumour risk ([PMC6947179](https://pmc.ncbi.nlm.nih.gov/articles/PMC6947179)).

---

## 5. Environmental information

Not applicable or not reported. No toxin, lifestyle or infectious cause is known for PAX6-related ASGD5.

---

## 6. Mechanism and pathophysiology

**Causal chain**
1. A heterozygous PAX6 variant (deletion, or a paired-domain or exon-5a missense) **leads to** reduced or qualitatively altered PAX6 transcriptional activity in the surface ectoderm and optic cup. This is demonstrated for the V54D variant in vitro (PMID 10441571) and for the deletion in humans (PMID 8162071).
2. Reduced Pax6 dosage in the presumptive lens ectoderm **results in** delayed lens placode formation and a lens with about 50% fewer cells. This is shown in the mouse: "The consequence of reduced gene dosage of Pax6 in heterozygous lenses is first evident as a delay in lens placode formation" ([Development 127:5439, 2000](https://cob.silverchair.com/dev/article-pdf/2840674/develop_127_24_5439.pdf)). Complete loss of Pax6 in the surface ectoderm abolishes the lens placode (Ashery-Padan et al. 2000, [Genes Dev 14:2701](https://genesdev.cshlp.org/content/14/21/2701.abstract); PMID [11069887](https://pubmed.ncbi.nlm.nih.gov/11069887/)).
3. Abnormal lens vesicle development **leads to** incomplete separation of the lens vesicle from the overlying surface ectoderm. A persistent epithelial plug stays between lens and cornea, which is the keratolenticular adhesion of type 2 Peters anomaly. This is shown in Sey/+ mice: "a large plug of persistent epithelial cells remains attached between the lens and the cornea" ([PMC55513](https://pmc.ncbi.nlm.nih.gov/articles/PMC55513/)).
4. The primary lens defect **leads to** secondary maldevelopment of the periocular neural-crest mesenchyme: corneal endothelium/Descemet, stroma, iris and trabecular meshwork. Chimera data: "Primary defects in the lens underlie complex anterior segment abnormalities of the Pax6 heterozygous eye," and the phenotype was rescued when the lens epithelium was wild type even with up to 80% Pax6+/− cells ([PNAS, PMC55513](https://pmc.ncbi.nlm.nih.gov/articles/PMC55513/)).
5. The posterior corneal (endothelial / Descemet) defect **results in** stromal oedema and scarring, i.e. central corneal opacity. This is the established histological link, not shown specifically for PAX6.
6. Branch (a): iridocorneal and angle dysgenesis **leads to** impaired aqueous outflow, raised intraocular pressure and glaucoma ([PMC8219306](https://pmc.ncbi.nlm.nih.gov/articles/PMC8219306)).
   Branch (b): the corneal opacity and cataract in infancy **lead to** form-deprivation amblyopia and nystagmus.
   Branch (c): PAX6 hypofunction in the retina **leads to** foveal hypoplasia in some families (PMID 10441571).
7. Together these **result in** permanent visual impairment, and are worsened by graft failure and glaucoma (§11).

**Pathways and processes:**
- Upstream regulation: Six3 activates Pax6 in the lens preplacodal ectoderm (PMID [17066077](https://pubmed.ncbi.nlm.nih.gov/17066077/)).
- Downstream: Pax6 is required for Sox2 maintenance and lens progression (Genes Dev 14:2701).
- Foxe3 haploinsufficiency gives a similar Peters-like mouse phenotype, with about 40% of Foxe3(dyl)/+ mice showing corneal and lens defects (PMID [11980846](https://pubmed.ncbi.nlm.nih.gov/11980846/)). Whether Foxe3 lies downstream of Pax6 was not verified in this session.

**Suggested GO terms:**
- GO:0043010 camera-type eye development
- GO:0002088 lens development in camera-type eye
- GO:0043049 otic placode formation (not appropriate) → use GO:0001744? (not verified); prefer GO:0060235 lens induction in camera-type eye
- GO:0061303 cornea development in camera-type eye
- GO:0006357 regulation of transcription by RNA polymerase II
- GO:0014032 neural crest cell development

**Suggested CL terms:**
- CL:0002224 lens epithelial cell
- CL:0000132 corneal endothelial cell
- CL:0000575 corneal epithelial cell
- CL:0000333 neural crest cell (periocular mesenchyme)

**Protein dysfunction:**
- Loss of function or haploinsufficiency (deletion).
- Altered DNA-binding or transactivation (V54D; R26G and C52Y in the paired domain, mechanism inferred).

**Not applicable or not found:** metabolic, immune, epigenetic, omics, single-cell, spatial and CRISPR-screen data specific to ASGD5.

---

## 7. Anatomical structures

- **Organ:** eye (UBERON:0000970), anterior segment (UBERON:0001766).
- **Body system:** visual system. Secondary effect: low vision.
- **Tissues:**
  - cornea (UBERON:0000964), with corneal endothelium (UBERON:0001985) and Descemet's membrane (UBERON:0004367)
  - iris (UBERON:0001769)
  - lens (UBERON:0000965)
  - iridocorneal angle and trabecular meshwork (UBERON:0005969)
  - fovea (UBERON:0001786), in some families
- **Subcellular:** nucleus (GO:0005634) and the transcription regulator complex, where PAX6 acts.
- **Laterality:** Type 2 tends to be bilateral ([EyeWiki](https://eyewiki.aao.org/Peters_Anomaly)). PAX6-specific laterality data were not retrieved; inherited cases would be expected to be bilateral (inferred).

---

## 8. Temporal development

- **Onset:** congenital, with the malformation forming at the lens placode and vesicle stage of embryogenesis (mouse data above).
- **Course:**
  - The structural malformation itself is stable.
  - Glaucoma and graft failure progress over time; "Peters anomaly eyes steadily decline over time" (Dolezal et al. 2019, via [Review of Optometry](https://www.reviewofoptometry.com/news/article/peters-anomaly-eyes-steadily-decline-over-time); primary paper not verified).
  - The condition is lifelong, with no remission.
- **Critical period:** the amblyopia window in infancy. A clear visual axis is needed early (keratoplasty or optical iridectomy; [EyeWiki](https://eyewiki.aao.org/Peters_Anomaly)).

---

## 9. Inheritance and population

- **Inheritance:** autosomal dominant. There is a dominant family with variable expression (PMID 8162071) and de novo cases ([PMC4395516](https://pmc.ncbi.nlm.nih.gov/articles/PMC4395516)).
- **Penetrance and expressivity:**
  - Expressivity is variable: Peters, Rieger and Axenfeld anomalies, cataract and foveal hypoplasia occur within the same families (PMIDs 8162071, 10441571).
  - Penetrance is not quantified. In the mouse model it is incomplete: "a proportion" of Sey/+ mice are affected.
- **Not reported:** anticipation, germline mosaicism, founder effects, carrier frequency.
- **Epidemiology (all Peters anomaly, not PAX6-specific):**
  - Peters anomaly is about **1.5 per 100,000** in New York State data (1992–1997), within vision-affecting congenital corneal opacity of 2.2 per 100,000 (Kurilec & Zaidman, Cornea 2014; [QxMD 24977984](https://www.qxmd.com/r/24977984), probably the PMID).
  - About 1 infant keratoplasty per 24,000 live births in the same study.
  - Congenital corneal opacities overall affect 3–6 per 100,000 ([MedlinePlus](https://medlineplus.gov/genetics/condition/peters-anomaly)).
  - The PAX6-attributable fraction is small (§2).
- **Not retrieved:** sex ratio and geographic distribution.

---

## 10. Diagnostics

**Clinical examination:**
- Slit lamp exam under anaesthesia, intraocular pressure and corneal diameter.
- Anterior segment OCT or high-frequency ultrasound biomicroscopy to show iridocorneal and keratolenticular adhesions. This is standard practice per [EyeWiki](https://eyewiki.aao.org/Peters_Anomaly); specific studies were not retrieved.
- Fundus and foveal assessment once the media allow it.

**Genetic testing:**
- An anterior segment dysgenesis / congenital corneal opacity gene panel or exome that includes PAX6, FOXC1, PITX2, CYP1B1, B3GLCT and FOXE3, plus CNV analysis or chromosomal microarray for 11p13 deletions (the deletion mechanism is shown in PMID 8162071).
- Exome-based anterior segment dysgenesis cohorts give a yield of about 25% in Peters anomaly ([J Hum Genet 2024](https://www.nature.com/articles/s10038-024-01237-6)).
- If the deletion includes WT1, assess WAGR / Wilms tumour risk.

**Not applicable:** biomarkers, laboratory tests and omics diagnostics.

**Differential diagnosis:**
- Peters anomaly from FOXC1, PITX2 or CYP1B1 variants.
- Peters plus syndrome (biallelic B3GLCT; short stature, cleft lip, developmental delay; [GeneReviews NBK1464](https://www.ncbi.nlm.nih.gov/books/NBK1464/)).
- PAX6 aniridia.
- Sclerocornea, congenital hereditary endothelial dystrophy (CHED), birth-trauma Descemet tears, congenital glaucoma, mucopolysaccharidoses, dermoid — the "STUMPED" differential ([EyeWiki](https://eyewiki.aao.org/Peters_Anomaly); [Iowa EyeRounds](https://webeye.ophth.uiowa.edu/eyeforum/cases/187-Peters-Anomaly.htm)).

**Screening:** no newborn screening programme. Cascade examination and testing of relatives is reasonable given dominant inheritance (inferred).

---

## 11. Outcome and prognosis

- **Survival:** Life expectancy is not known to be reduced for the isolated eye form (not formally studied).
- **Vision:**
  - Mean logMAR 1.45±0.89 in a pediatric series ([PMC8219306](https://pmc.ncbi.nlm.nih.gov/articles/PMC8219306)).
  - In Chang et al. (Eye 2012), "approximately half of the eyes with mild disease had visual acuity of 20/100 or better, whereas more than half of eyes with severe disease … finger-counting or worse" ([eye2012128](https://www.nature.com/articles/eye2012128)).
  - After penetrating keratoplasty, fewer than one third of eyes reach 20/400 or better ([Stanford record](https://stanfordhealthcare.org/publications/419/419516.html)).
- **Graft survival:**
  - About 35% long-term probability of a clear graft (144 keratoplasties in 72 eyes, median 11.1 years; [Stanford](https://stanfordhealthcare.org/publications/419/419558.html)).
  - Success rates across series range from 22% to 83% ([Medscape](https://img.medscape.com/pi/iphone/medscapeapp/html/A1200372-business.html)).
  - 53% in a literature review (Bhandari et al., Cornea 2011; DOI 10.1097/ICO.0b013e31820156a9).
- **Complications:** glaucoma, graft rejection or failure, retinal detachment (31%) and phthisis (15%) in a German series (via [EyeWiki](https://eyewiki.aao.org/Peters_Anomaly) and search snippet; primary source not verified).
- **Poor prognostic factors:** stromal vessels, total limbal opacification, preoperative glaucoma, type 2 disease and large grafts (Stanford records above; Medscape).
- **Genetic prognosis:** PAX6 missense carriers tend to be milder ([PMC8410060](https://pmc.ncbi.nlm.nih.gov/articles/PMC8410060)).

---

## 12. Treatment

There are no PAX6-targeted approved therapies. Management is surgical and supportive.

| Intervention | Suggested NCIT | Notes / evidence |
|---|---|---|
| Penetrating keratoplasty | Corneal transplantation (NCIT code not verified) | See §11. Type 1 has better clear-graft rates than type 2 (Medscape). Half of type 1 eyes needed glaucoma treatment (PMID [17601429](https://pubmed.ncbi.nlm.nih.gov/17601429/)) |
| Optical iridectomy | Iridectomy | An alternative for a clear peripheral cornea ([EyeWiki](https://eyewiki.aao.org/Peters_Anomaly)) |
| Lensectomy / cataract surgery | Cataract extraction | Type 2 disease |
| Topical IOP-lowering drugs (β-blockers, carbonic anhydrase inhibitors, prostaglandin analogues) | Antiglaucoma agent | First line for glaucoma |
| Glaucoma drainage device | Aqueous shunt implantation | "often the initial surgery of choice" after corneal surgery ([Iowa](https://webeye.ophth.uiowa.edu/eyeforum/cases/187-Peters-Anomaly.htm)) |
| Amblyopia therapy, refractive correction, low-vision rehabilitation | Visual rehabilitation | Supportive |

**Experimental:**
- Ataluren (nonsense-readthrough drug) was tested in **nonsense-mutation PAX6 aniridia**, NCT02647359 (phase 2, primary endpoint MNREAD reading speed; results posted 2022). Efficacy results were not retrieved ([ClinicalTrials.gov](https://clinicaltrials.gov/study/NCT02647359)).
- In Pax6 mice, topical ataluren "reversed ocular malformations" ([JCI 70462](https://www.jci.org/articles/view/70462)).
- This is **not applicable to most ASGD5 variants**, which are missense or deletions.
- No gene, cell or RNA therapy trials for ASGD5 were found.

**Pharmacogenomics:** none.

---

## 13. Prevention

- **Primary:** none possible beyond reproductive options. Genetic counseling covers the 50% recurrence risk for offspring of a carrier and the possibility of de novo cases. Prenatal or preimplantation testing is possible once the familial variant is known (standard practice; no ASGD5-specific guideline retrieved).
- **Secondary:** red-reflex and eye examination at birth to detect corneal opacity early, followed by early referral.
- **Tertiary:** lifelong intraocular pressure monitoring ("close monitoring of IOP … is crucial", [PMC8219306](https://pmc.ncbi.nlm.nih.gov/articles/PMC8219306)), graft-rejection surveillance and amblyopia management.
- **Not applicable:** vaccines and public-health measures.

---

## 14. Other species and natural disease

- **Orthologs:** mouse Pax6 (Small eye; MGI allele pages at [MGI](https://www.informatics.jax.org/allele/allgenoviews/MGI:1859364)). Orthologs are listed through the [Alliance](https://alliancegenome.org/gene/HGNC:8620). Ortholog Gene IDs were not verified in this session.
- **Naturally occurring Peters anomaly** in domestic animals: no OMIA entry was retrieved.
- **Conservation:** PAX6 is a highly conserved master regulator of eye development ([MedlinePlus gene](https://medlineplus.gov/genetics/gene/pax6)).
- **Zoonotic potential:** not applicable.

---

## 15. Model organisms

| Model | Phenotype recapitulation | Source |
|---|---|---|
| Sey/+ (Small eye) mouse, Pax6 nonsense heterozygote | Some animals have a Peters-like phenotype with lens–cornea adhesion (persistent epithelial plug) and microphthalmia | PMID 8162071; [PMC55513](https://pmc.ncbi.nlm.nih.gov/articles/PMC55513/) |
| Pax6+/− ↔ wild-type chimeras | Show that the lens is the primary defective tissue | [PMC55513](https://pmc.ncbi.nlm.nih.gov/articles/PMC55513/) |
| Surface-ectoderm conditional Pax6 deletion (Le-Cre) | Lens placode lost; optic cup forms | PMID 11069887 |
| Foxe3(dyl)/+ mouse | About 40% have Peters-like corneal and lens defects (non-PAX6 comparator) | PMID 11980846 |
| Patient iPSC-derived ocular cells (PAX6 nonsense) | Readthrough studies | [PMC7216799](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC7216799/) |

**Limitations:**
- The mouse is a heterozygous null, which recapitulates the deletion cases rather than the missense alleles.
- Penetrance of the Peters-like phenotype in mice is incomplete.
- No knock-in model of R26G, C52Y or V54D was found.

**Resources:** MGI, IMSR, ZFIN. Zebrafish has duplicated pax6a/b; models were not reviewed here.

---

### Key sources
- [PMID 8162071](https://pubmed.ncbi.nlm.nih.gov/8162071/) (Hanson 1994)
- [PMID 9683959](https://pubmed.ncbi.nlm.nih.gov/9683959/) (Churchill 1998)
- [PMID 10441571](https://pubmed.ncbi.nlm.nih.gov/10441571/) (Azuma 1999)
- [PMID 15918896](https://pubmed.ncbi.nlm.nih.gov/15918896/) (PAX6 genotype–phenotype)
- [PMID 11069887](https://pubmed.ncbi.nlm.nih.gov/11069887/) (Ashery-Padan 2000)
- [PMID 17066077](https://pubmed.ncbi.nlm.nih.gov/17066077/) (Six3–Pax6)
- [PMID 11980846](https://pubmed.ncbi.nlm.nih.gov/11980846/) (Foxe3)
- [PMID 17601429](https://pubmed.ncbi.nlm.nih.gov/17601429/) (keratoplasty in Peters type I)
- [PMC4395516](https://pmc.ncbi.nlm.nih.gov/articles/PMC4395516) (exome study of Peters anomaly)
- [PMC55513](https://pmc.ncbi.nlm.nih.gov/articles/PMC55513/) (chimera study)
- [PMC8219306](https://pmc.ncbi.nlm.nih.gov/articles/PMC8219306) (pediatric visual outcomes)
- [PMC8410060](https://pmc.ncbi.nlm.nih.gov/articles/PMC8410060) (86-patient PAX6 cohort)
- [Development 127:5439](https://cob.silverchair.com/dev/article-pdf/2840674/develop_127_24_5439.pdf)
- [Eye 2012](https://www.nature.com/articles/eye2012128)
- [J Hum Genet 2024](https://www.nature.com/articles/s10038-024-01237-6)
- [MedlinePlus](https://medlineplus.gov/genetics/condition/peters-anomaly)
- [EyeWiki](https://eyewiki.aao.org/Peters_Anomaly)
- [NCT02647359](https://clinicaltrials.gov/study/NCT02647359)
- [LOVD](https://databases.lovd.nl/shared/diseases/02487)
- [MeSH C537884](https://meshb.nlm.nih.gov/record/ui?ui=C537884)
- [Disease Ontology](https://disease-ontology.org/term/DOID:0060673)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 43 |
| Resolved | 38 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 5 |
| Terms whose name was checked | 16 |
| Terms named correctly | 4 |
| Terms named as a **different** term | 6 |
| Terms whose name is worth a second look | 6 |

### Terms the report names something else

These identifiers resolve, so nothing about them looks wrong, and the ontology calls them something unrelated to what the report calls them. That usually means the identifier is not the one the sentence needs:

- `MONDO:0011414` (3 mentions) - the report calls it "if available", "MONDO"; MONDO calls it **Peters anomaly**
- `DOID:0060673` (5 mentions) - the report calls it "Disease Ontology"; DOID calls it **Peters anomaly**
- `HP:0000659` (1 mention) - the report calls it "Peters anomaly (central corneal opacity with posterior stromal / Descemet / endothelial defect)"; HP calls it **Peters anomaly**
- `HP:0011493` (1 mention) - the report calls it "Central corneal opacity"; HP calls it **Central opacification of the cornea**
- `HP:0007840` (1 mention) - the report calls it "Abnormal iris morphology; a better term may exist"; HP calls it **Long upper eyelashes**
- `HP:0000656` (1 mention) - the report calls it "Posterior embryotoxon"; HP calls it **Ectropion**

### Terms whose name is worth a second look

The report's name for these is recognisably related to the term's own name without being one of them. A loose paraphrase reads the same way as a citation of the wrong sibling term - and so does a *related* synonym, which the ontology records precisely because it names something adjacent rather than the same thing - so these are listed rather than judged:

- `HP:0000519` (1 mention) - the report calls it "Congenital cataract"; HP calls it **Developmental cataract**, and lists "Cataract, congenital" among its other names
- `HP:0007750` (1 mention) - the report calls it "Foveal hypoplasia"; HP calls it **Hypoplasia of the fovea**, and lists "Foveal hypoplasia" among its other names
- `UBERON:0000970` (1 mention) - the report calls it "Organ:** eye"; UBERON calls it **eye**
- `UBERON:0005969` (1 mention) - the report calls it "iridocorneal angle and trabecular meshwork"; UBERON calls it **eye trabecular meshwork**
- `UBERON:0001786` (1 mention) - the report calls it "fovea"; UBERON calls it **fovea centralis**, and lists "fovea" among its other names
- `GO:0005634` (1 mention) - the report calls it "Subcellular:** nucleus"; GO calls it **nucleus**, and lists "cell nucleus" among its other names

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `MONDO:0011414` - called "if available", "MONDO"

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `OMIM`, `ORPHA`, `MIM`, `MGI`.
