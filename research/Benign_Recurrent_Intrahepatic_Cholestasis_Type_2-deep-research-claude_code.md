---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-28T06:02:10.416714'
end_time: '2026-12-28T06:06:30.987578'
duration_seconds: 260.57
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Benign Recurrent Intrahepatic Cholestasis Type 2
  mondo_id: MONDO:0011559
  category: Mendelian
  causal_genes: ABCB11
  omim_id: OMIM:605479
  synonyms: BRIC2; Bric type 2; cholestasis, benign recurrent intrahepatic, type 2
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
  num_turns: 25
  total_cost_usd: 1.179817285
  session_id: 09c9a785-d950-4b5f-84ed-2af10a478b41
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 88
  retrieval_calls: 85
  assistant_text_blocks: 2
citation_count: 30
reference_validation:
  total_references: 21
  verified: 21
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 21
  on_topic: 17
  validator_version: 0.8.0
term_validation:
  total_terms: 55
  verified: 52
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  labels_checked: 29
  labels_matching: 29
  not_configured: 2
  not_configured_terms:
  - ORPHA:99961
  - ORPHA:65682
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Benign Recurrent Intrahepatic Cholestasis Type 2
- **MONDO ID:** MONDO:0011559 (if available)
- **Causal gene(s):** ABCB11
- **OMIM:** OMIM:605479
- **Synonyms:** BRIC2; Bric type 2; cholestasis, benign recurrent intrahepatic, type 2
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Benign Recurrent Intrahepatic Cholestasis Type 2** covering all of the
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

Gathering the primary literature now (PubMed records, treatment, models), then I'll look up ontology IDs.

**Benign Recurrent Intrahepatic Cholestasis Type 2 (BRIC2): research report**

*Scope:* This report covers BRIC2 as defined by MONDO:0011559 (benign recurrent intrahepatic cholestasis type 2) and OMIM 605479. The causal gene is **ABCB11** (HGNC:42), which encodes the bile salt export pump (BSEP). It is not about BRIC1, which is caused by ATP8B1.

*Method:* I could not query PubMed, ClinVar or gnomAD directly in this session; those requests were not permitted. Claims rest on web searches that returned PubMed, PMC and NIH records, and on ontology IDs looked up in EBI OLS4. Where a PMID came only from a secondary index, I say so. Quotes are abstract or text excerpts as the search tools returned them, and they should be checked against the source before entry into the knowledge base.

---

## 1. Disease information

**Overview.** BRIC2 is an autosomal recessive disorder. People with it have repeated episodes of intrahepatic cholestasis: jaundice, intense itching, fat malabsorption and weight loss. Between episodes the liver biochemistry returns completely to normal. It is caused by variants in ABCB11 that reduce BSEP function. MedlinePlus puts it this way: *"Mutations in the ABCB11 gene result in a reduction of BSEP function. This reduction leads to a decrease of bile salt secretion, which causes the features of BRIC2"* ([MedlinePlus BRIC](https://medlineplus.gov/genetics/condition/benign-recurrent-intrahepatic-cholestasis)).

The entity was defined by van Mil et al. (2004): *"Mutations in ABCB11 are associated with BRIC, and consistent with the genetic classification of PFIC into 2 subtypes, we propose that this disorder be named BRIC type 2"* (PMID 15300568; [record](https://gastroenterology.ucsf.edu/node/6901)).

BRIC2 sits at the mild end of a spectrum of BSEP deficiency. PFIC2 (MONDO:0011156, progressive familial intrahepatic cholestasis type 2) is the severe end, with intermediate forms in between ([PMC11045280](https://pmc.ncbi.nlm.nih.gov/articles/PMC11045280)).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0011559 (benign recurrent intrahepatic cholestasis type 2) | OLS4 |
| Parent MONDO | MONDO:0019008 (benign recurrent intrahepatic cholestasis) | OLS4 |
| OMIM | 605479 | given in the task |
| Orphanet | ORPHA:99961 (BRIC2); ORPHA:65682 (BRIC group) | search result ([Phenodis mirror](https://iegext02.helmholtz-munich.de/phenodis/disease/show/8512)) |
| MedGen (UMLS) | C2608083 | [MedGen](https://ncbi.nlm.nih.gov/medgen/C2608083) |
| ICD-10 / ICD-11 / MeSH | not retrieved in this session | — |

**Synonyms:** BRIC2; BRIC type 2; cholestasis, benign recurrent intrahepatic, type 2. Some literature also calls it "mild BSEP deficiency" or "ABCB11-related BRIC."

**Evidence source:** Most knowledge comes from small case series and case reports, which is patient-level data. The largest series are van Mil 2004 (11 patients) and Kato 2023 (3 BRIC2 patients). Resources such as Orphanet and MedlinePlus are aggregated summaries of these.

## 2. Etiology

**Primary cause.** Biallelic ABCB11 variants that are hypomorphic, meaning they reduce BSEP function rather than abolish it. In the original cohort, the researchers *"identified 8 different mutations in 11 patients from 8 families: one homozygous missense mutation (E297G) previously described in PFIC2 patients, 6 novel missense mutations, and one putative splice site mutation"* (PMID 15300568).

Monoallelic (heterozygous) cases are also reported:
- In the Japanese cohort, *"two BRIC-2 patients showed compound heterozygosity in ABCB11 and one was heterozygous"* (PMID 37762919; [PMC10532077](https://pmc.ncbi.nlm.nih.gov/articles/PMC10532077)).
- An adult with a BRIC2 phenotype attributed to ABCB11 heterozygosity is described in [PMC7310871](https://pmc.ncbi.nlm.nih.gov/articles/PMC7310871).

In these heterozygous cases a second variant may have been missed, or there may be digenic or other contributors.

**Genetic risk and susceptibility**
- **ABCB11 p.V444A (c.1331T>C)** is a common polymorphism. It is associated with intrahepatic cholestasis of pregnancy (MONDO:0100429): *"OR 1.7 (95% CI 1.4 to 2.1, p<0.001)"* (PMID 18987030).
- The same c.1331T>C variant *"may be a susceptibility factor for the development of estrogen-induced cholestasis"* (PMID 18176959).
- These variants are risk modifiers within the ABCB11 cholestasis spectrum. They are not established BRIC2 causal alleles.

**Environmental and episode triggers**
- A review of 35 patients with triggered BRIC (both types combined) found *infection in about 54%, hormonal triggers in about 30% and drugs in about 10%*, with a female predominance of 62.9% ([Halawi, Acta Gastroenterol Belg 2021](https://www.ageb.be/Articles/Volume%2084%20(2021)/Fasc3/12-Halawi.pdf)).
- Pregnancy and oral contraceptives are recognized triggers. In one case, jaundice and severe itching began two weeks after a woman heterozygous for an ABCB11 mutation started hormonal contraception; she had previously had intrahepatic cholestasis of pregnancy (PMID 27612221).
- One BRIC2 case report argues that pregnancy *"may act as a catalyst for the progression of BRIC2 to progressive familial cholestasis type II (PFIC2)"* ([BJCMR](https://journals.rsu.lv/index.php/BJCMR/article/download/30/35/443)).
- In many patients, MedlinePlus notes, the triggers are unknown.

**Protective factors:** None established. No protective variants or protective environmental exposures were found.

**Gene–environment interaction:** The working model is that hypomorphic BSEP becomes rate-limiting when hepatocytes face a further insult. Candidate insults are estrogen or pregnancy hormones, infection, and BSEP-inhibiting drugs. This model is inferred from trigger data and from the estrogen and pregnancy associations above. It has not been formally demonstrated in BRIC2.

## 3. Phenotypes

| Phenotype | HPO | Type | Frequency / notes | Source |
|---|---|---|---|---|
| Intrahepatic cholestasis (episodic) | HP:0001406 (Intrahepatic cholestasis); course HP:0025303 (Episodic) | sign / laboratory | Defining feature, 100% | PMID 15300568 |
| Jaundice | HP:0000952 (Jaundice) | sign | Typical during episodes | MedlinePlus |
| Pruritus | HP:0000989 (Pruritus) | symptom | Typical and often severe; can be refractory | Holz 2018 ([HEP4](https://publikationen.sulb.uni-saarland.de/bitstream/20.500.11880/39479/2/HEP4-2-152.pdf)) |
| Cholelithiasis | HP:0001081 (Cholelithiasis) | sign | **7 of 11 (64%)** in the original cohort; not described in BRIC1 | PMID 15300568 |
| Hepatosplenomegaly | HP:0001433 (Hepatosplenomegaly) | sign | Among the most frequent features in the original cohort (secondary summary) | Phenodis summary of PMID 15300568 |
| Weight loss | HP:0001824 (Weight loss) | sign | Common during episodes, from malabsorption and poor appetite | MedlinePlus |
| Steatorrhea | HP:0002570 (Steatorrhea) | sign | Fat malabsorption during episodes | MedlinePlus |
| Anorexia | HP:0002039 (Anorexia) | symptom | During episodes | MedlinePlus |
| Fatigue | HP:0012378 (Fatigue) | symptom | Frequency not quantified | — |
| Dark urine / acholic stools | HP:0040319 (Dark urine); HP:0011985 (Acholic stools) | sign | Expected with cholestatic jaundice; not quantified in the retrieved sources | — |
| Increased serum bile acids | HP:0012202 (Increased serum bile acid concentration) | laboratory | Expected during episodes | inferred from mechanism |
| Conjugated hyperbilirubinemia | HP:0002908 (Conjugated hyperbilirubinemia) | laboratory | During episodes | — |
| Elevated transaminases | HP:0002910 (Elevated circulating hepatic transaminase concentration) | laboratory | Variable | — |
| Normal or low GGT despite cholestasis | No "normal GGT" HPO term exists; parent term HP:0034444 (Abnormal gamma-glutamyltransferase level) | laboratory | Characteristic of BSEP deficiency. Not retrieved from a BRIC2-specific source in this session. | — |
| Prolonged prothrombin time / vitamin K deficiency | HP:0008151 (Prolonged prothrombin time); HP:0011892 (Decreased circulating vitamin K concentration) | laboratory | Possible from fat-soluble vitamin malabsorption; frequency unknown | — |
| Hepatic fibrosis | HP:0001395 (Hepatic fibrosis) | histology | None to mild in van Mil 2004; *"none to moderate"* in Kato 2023 | PMID 15300568; PMID 37762919 |

**Negative phenotype:** Pancreatitis distinguishes BRIC1 from BRIC2. It *"is a known extrahepatic symptom in BRIC caused by ATP8B1 mutations, but was not present in BRIC patients with mutations in ABCB11"* (PMID 15300568).

**Onset, severity and course:** Onset is infantile to adult. The median age at onset of BRIC2 was **1 month** in the Japanese series, versus 12 years for BRIC1 (PMID 37762919). Patients had *"one to eight"* attacks over a median 11 years of follow-up. Severity ranges from mild to severe during episodes, with full remission between them.

**Quality of life:** No EQ-5D, SF-36 or other quality-of-life data were found. Itching is the main burden in case reports; refractory pruritus has prompted plasma separation and extracorporeal therapy (Holz 2018; [Z Gastroenterol 2016](https://thieme-connect.de/products/ejournals/html/10.1055/s-0036-1597398)).

## 4. Genetic and molecular information

**Gene:** ABCB11, HGNC:42 (ABCB11). It encodes BSEP, an ABC transporter in the hepatocyte canalicular membrane. The gene was first linked to PFIC2 by Strautnieks et al. 1998: *"A gene encoding a liver-specific ABC transporter is mutated in progressive familial intrahepatic cholestasis"* (PMID 9806540).

**Variants in BRIC2**
- Mostly **missense** variants, plus splice-site variants (PMID 15300568). E297G occurs in both BRIC2 and PFIC2.
- Reported examples include:
  - c.3491delT together with c.3826C>T (compound heterozygous; [Z Gastroenterol 2016](https://thieme-connect.de/products/ejournals/html/10.1055/s-0036-1597398))
  - c.3083_3084delCAinsTG ([PMC8114600](https://pmc.ncbi.nlm.nih.gov/articles/PMC8114600))
  - novel variants in Korean siblings (PMID 30899697; [PMC6416387](https://pmc.ncbi.nlm.nih.gov/articles/PMC6416387))
- Across the whole ABCB11 spectrum, a 2025 registry found *"476 nonbenign ABCB11 variants in published patients with cholestatic disease, of which 240 were associated with PFIC2"* ([PMC12273561](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12273561/)).
- In severe BSEP deficiency (PFIC2), *"E297G and/or D482G were present in 58% of European families (52/89)"* (PMID 18395098). The common Japanese variant p.C129Y causes PFIC2, and *"about 200 missense mutations in ABCB11 have been reported. However, the phenotype-genotype correlation has not been clarified"* (PMID 29507376).

**Functional consequence:** BRIC2 variants are partial loss of function. Several lines of evidence support this:
- A review states that *"residual transport function of mutant BSEP proteins correlates with the phenotypic differences between these 2 diseases"* ([PMC3142602](https://pmc.ncbi.nlm.nih.gov/articles/PMC3142602)).
- A study of mutant proteins in transfected cells is titled *"Levels of plasma membrane expression in progressive and benign mutations of the bile salt export pump (Bsep/Abcb11) correlate with severity of cholestatic diseases"* (PMID 17855769; Am J Physiol Cell Physiol 2007). In it, mutant proteins reached the plasma membrane at lower levels than wild type, with D482G lowest.
- On liver biopsy, BSEP protein was still detectable at the canalicular membrane in BRIC2 (secondary summary of PMID 15300568).

**ACMG classification and allele frequencies:** Not retrieved, because ClinVar and gnomAD were not accessible in this session.

**Origin:** Germline.

**Modifiers, epigenetics, chromosomal abnormalities:** No BRIC2-specific data found.

## 5. Environmental information

- **Hormonal triggers:** pregnancy and estrogen-containing contraceptives (CHEBI:4903, 17alpha-ethynylestradiol), from PMID 27612221 and PMID 18176959.
- **Infections:** non-specific infections are the most common reported trigger of BRIC episodes overall (Halawi 2021). No specific pathogen has been implicated.
- **Drugs:** about 10% of triggered episodes in the same review.
- **Lifestyle factors:** none established.

## 6. Mechanism and pathophysiology

**Causal chain**

1. Biallelic, mostly missense, hypomorphic ABCB11 variants (germline) **lead to** BSEP protein that misfolds, traffics poorly, or transports less well. Some protein still reaches the canalicular membrane. *Demonstrated in vitro* (PMID 17855769) and *in patient liver tissue* (PMID 15300568).
2. Reduced BSEP activity **results in** less ATP-dependent export of bile salts from hepatocytes into the bile canaliculus. This involves GO:0015722 (canalicular bile acid transport), GO:0015432 (ABC-type bile acid transporter activity) and GO:0032782 (bile acid secretion). Supported by MedlinePlus and PMC3142602.
3. At baseline, residual BSEP function is enough to keep bile flow normal, so patients are biochemically normal between attacks. This is *inferred* from complete remission between episodes plus the residual-function data.
4. A trigger such as estrogen, pregnancy, infection or drugs **further lowers** BSEP capacity below a critical threshold. *Inferred*; the mechanism of the trigger is not demonstrated in BRIC2.
5. Bile salts then **accumulate** within hepatocytes and in serum, leading to cholestasis. The episode resolves spontaneously, or with treatment.
6. The process then branches:
   - **6a.** Less bile salt reaches the intestine, which **leads to** fat and fat-soluble vitamin malabsorption, steatorrhea and weight loss, with a possible tendency to vitamin K-related coagulopathy.
   - **6b.** Retained pruritogens **lead to** severe itching. The mediators are not characterized in BRIC2.
   - **6c.** Bile becomes relatively low in bile salts, which **predisposes to** gallstones (7/11 patients; PMID 15300568). This mechanism is *inferred*. The Abcb11-knockout mouse shows increased biliary cholesterol and phospholipid secretion ([PMC29373](https://pmc.ncbi.nlm.nih.gov/articles/PMC29373)).
   - **6d.** Repeated or prolonged episodes may cause fibrosis (none to moderate) and, in some patients, progression toward PFIC2. This is suggested by the spectrum literature and MedlinePlus; the direction of progression is not established in a documented cohort.

**Cell types and processes:** The primary cell is CL:0000182 (hepatocyte). Key cellular components are GO:0016324 (apical plasma membrane) and the canalicular membrane, meaning the canaliculus itself, UBERON:0001283 (bile canaliculus). Inflammation in BRIC2 biopsies is "absent or mild" (PMID 37762919).

**Pharmacological correction (in vitro and in rat):** 4-phenylbutyrate *"enhances the cell surface expression and the transport capacity of WT, E297G, and D482G BSEP in MDCK II cells,"* by prolonging the half-life of BSEP at the cell surface (Hayashi and Sugiyama, Hepatology 2007; 45:1506–16; PMID not retrieved).

**Omics, single-cell and functional screens:** No BRIC2-specific data found.

## 7. Anatomical structures affected

- **Primary organ:** UBERON:0002107 (liver). Within it, the hepatocyte canalicular membrane and UBERON:0001283 (bile canaliculus).
- **Secondary sites:**
  - UBERON:0002110 (gallbladder), because of gallstones.
  - UBERON:0002108 (small intestine), because of malabsorption.
  - Spleen, because of splenomegaly (UBERON term not looked up).
- **Body system:** digestive and hepatobiliary.
- **Subcellular:** GO:0016324 (apical plasma membrane).
- **Lateralization:** not applicable.

## 8. Temporal development

- **Onset:** HP:0003593 (Infantile onset) to HP:0011463 (Childhood onset), and adult onset is also possible. The median onset of BRIC2 was 1 month in Japan (PMID 37762919). An adult case with onset at 27 years is reported ([PMC7310871](https://pmc.ncbi.nlm.nih.gov/articles/PMC7310871)).
- **Course:** episodic and relapsing–remitting. *"BRIC is characterized by a benign course, with recurrent episodes of cholestasis and complete normalization of liver biochemistry between each episode"* ([PMC3142602](https://pmc.ncbi.nlm.nih.gov/articles/PMC3142602)).
- **Duration:** lifelong predisposition. Episodes last weeks to months.
- **Remission:** spontaneous, or induced by treatment. Nasobiliary drainage can induce long-lasting remission (Stapelbroek, Hepatology 2006;43:51–53; PMID 16374853 from a secondary index).
- **Critical periods:** pregnancy and hormonal contraception.

## 9. Inheritance and population

- **Inheritance:** HP:0000007 (Autosomal recessive inheritance). Some patients with apparently monoallelic variants are reported (PMID 37762919; PMC7310871).
- **Prevalence:** Unknown. Orphanet (via a mirror) gives *"No data available."* MedlinePlus says BRIC is less common than PFIC, which affects about 1 in 50,000–100,000 people.
- **Penetrance and expressivity:** Expressivity is variable. The same variants, such as E297G, occur in both BRIC2 and PFIC2. Penetrance has not been quantified.
- **Anticipation and mosaicism:** not reported.
- **Founder and population patterns:** E297G and D482G are common in European BSEP deficiency. C129Y is common in Japan, and the European variants are rare in Asians (PMID 29507376; PMID 18395098).
- **Sex ratio:** The 2023 Japanese series had 4 males and 3 females, but that covers BRIC1 and BRIC2 together. Triggered BRIC overall shows a female predominance of 62.9%.
- **Carrier frequency:** not retrieved.

## 10. Diagnostics

- **Laboratory tests:** During attacks, expect raised serum bile acids, conjugated hyperbilirubinemia, and raised transaminases. GGT is typically low or normal in BSEP disease, though this was not retrieved from a BRIC2-specific source. Between attacks, values normalize.
- **Imaging:** Ultrasound is used to exclude extrahepatic obstruction and to detect gallstones.
- **Liver biopsy:** Cholestasis without fibrosis, or with mild fibrosis. BSEP is often preserved on immunohistochemistry (PMID 15300568). Fibrosis ranges from none to moderate (PMID 37762919).
- **Genetic testing:** A cholestasis gene panel or exome that includes ATP8B1, ABCB11, ABCB4, TJP2 and NR1H4 is the practical approach. BRIC2 is confirmed by finding biallelic ABCB11 variants. Chromosomal microarray, karyotype, FISH, mitochondrial DNA and repeat-expansion testing are not relevant.
- **Clinical criteria:** No formal society criteria were retrieved. The classic BRIC criteria are recurrent cholestatic episodes, symptom-free intervals, and the exclusion of other causes.
- **Differential diagnosis:**

| Condition | Distinguishing feature |
|---|---|
| BRIC1 (ATP8B1) | Pancreatitis present; gallstones absent |
| PFIC2 | Persistent, progressive disease |
| Intrahepatic cholestasis of pregnancy | Occurs in pregnancy only |
| Drug-induced cholestasis | Linked to a drug exposure |
| Obstructive or other cholestasis | Excluded by imaging and work-up |

- **Screening:** No newborn screening. Cascade testing of siblings is feasible; for example, affected Korean siblings were reported (PMID 30899697).

## 11. Outcome and prognosis

- **Survival:** Generally normal. *"No patient developed cirrhosis; most had normal growth and development"* (PMID 37762919; n=7, descriptive only).
- **Risks:** Possible progression to a PFIC2-like phenotype, with pregnancy suggested as a precipitant (BJCMR case report). Gallstones are common.
- **Cancer:** In *severe* BSEP deficiency, hepatocellular carcinoma or cholangiocarcinoma developed in **15% (19/128)**, rising to 38% with two truncating mutations (PMID 18395098). This is not established for BRIC2, but the variant overlap justifies some vigilance.
- **Morbidity:** Recurrent disabling itching, weight loss, and time lost to episodes.
- **Prognostic factors:** Variant severity, i.e. residual BSEP function (PMID 17855769; PMC3142602). Severe loss-of-function variants may predict failure of nasobiliary drainage (Holz 2018).

## 12. Treatment

There are no randomized trials in BRIC2; the evidence is case reports and series.

| Intervention | NCIT / CHEBI | Evidence |
|---|---|---|
| Rifampicin | NCIT:C811 (Rifampin); CHEBI:28077 (rifampicin) | *"Rifampicin administered to three patients for cholestatic attacks was effective in all"* (PMID 37762919). Not effective in one refractory case (Z Gastroenterol 2016). |
| Cholestyramine | NCIT:C28929 (Cholestyramine); CHEBI:749501 (cholestyramine) | Effective in 2 of 3 patients (PMID 37762919) |
| Ursodeoxycholic acid | NCIT:C1818 (Ursodiol); CHEBI:9907 (ursodeoxycholic acid) | Used; no sustained benefit in one refractory case (Z Gastroenterol 2016) |
| Nasobiliary drainage | no NCIT term found | Long-lasting remission in BRIC (PMID 16374853). May fail with severe loss-of-function ABCB11 variants: *"nasobiliary drainage might be an ineffective approach in carriers of severe loss-of-function mutations of the bile salt export pump ABCB11"* (Holz 2018). |
| Plasma separation and anion absorption / extracorporeal purification | NCIT:C15304 (Plasmapheresis) | Rescue for refractory pruritus (Holz 2018; Z Gastroenterol 2016) |
| IBAT inhibitors: odevixibat, maralixibat | NCIT:C166598 (Odevixibat), NCIT:C170148 (Maralixibat); CHEBI:757063 (odevixibat), CHEBI:748720 (maralixibat) | Approved and studied in PFIC (MARCH-PFIC, NCT03905330; INDIGO, NCT02057718). No BRIC-specific trial found, and one odevixibat PFIC trial listed BRIC as an exclusion. Efficacy in the E297G knockin mouse supports the rationale ([PMC12273561](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12273561/)). |
| 4-Phenylbutyrate | NCIT:C1440 (Sodium Phenylbutyrate); CHEBI:75317 (4-phenylbutyrate) | Preclinical (Hayashi and Sugiyama 2007). Clinical BRIC2 data not retrieved. |
| Liver transplantation | NCIT:C15271 (Liver Transplantation) | Not typically required. No BRIC2 transplant data retrieved. |

- **Supportive care:** fat-soluble vitamin supplementation and nutritional support during episodes.
- **Pharmacogenomics:** No PharmGKB or CPIC data were retrieved. BSEP-inhibiting drugs are a plausible risk.
- **Gene, cell and RNA therapies:** none reported.

## 13. Prevention

- **Primary prevention:** none. Genetic counseling (NCIT:C15240, Genetic Counseling) for the autosomal recessive recurrence risk of 25% for siblings.
- **Secondary prevention:** testing siblings; early treatment of episodes.
- **Tertiary prevention:** avoid or monitor estrogen-containing contraceptives; manage pregnancy closely given the suggested risk of progression; monitor for gallstones and for progression. Liver cancer surveillance is advised for severe BSEP deficiency (PMID 18395098); whether it is needed in BRIC2 is not established.
- **Vaccines and prophylactic drugs:** none established.

## 14. Other species and natural disease

- No naturally occurring BRIC2-like disease was found in animals; OMIA was not searched successfully.
- The mouse ortholog Abcb11 (Bsep/Spgp) is used experimentally (NCBITaxon:10090, Mus musculus). Its NCBI Gene ID was not retrieved.
- Not zoonotic.

## 15. Model organisms

- **Abcb11 (spgp) knockout mouse** on a mixed background (Wang et al., PNAS 2001; [PMC29373](https://pmc.ncbi.nlm.nih.gov/articles/PMC29373)):
  - It shows *"nonprogressive but persistent intrahepatic cholestasis"*, which is milder than PFIC2. This is arguably closer to the BRIC2 end of the spectrum.
  - Compensation occurs through tetrahydroxylated bile acids and alternative canalicular transport. A 2005 Biochemistry follow-up attributes the alternative transport to Mdr1 upregulation.
  - The PMID was not verified in this session.
- **Abcb11 knockout on C57BL/6J** (Zhang et al., "Abcb11 deficiency induces cholestasis coupled to impaired β-fatty acid oxidation in mice"; PMID and year not verified): this model *"recapitulate[s] human deficiency"* and shows that genetic background strongly influences severity.
- **Bsep E297G knockin mouse** (Bell et al., J Lipid Res 2025; [PMC12273561](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12273561/)): homozygotes *"recapitulate the core molecular and pathophysiological aspects of PFIC2, including perturbed Bsep processing and membrane trafficking, cholestasis, and hepatotoxicity,"* and respond to IBAT inhibition. It models a variant shared by BRIC2 and PFIC2.
- **Cellular models:** HEK293 and MDCK II cells expressing mutant BSEP, used for trafficking and transport assays (PMID 17855769; Hayashi and Sugiyama 2007). SD rats were used for 4-phenylbutyrate in vivo work (NCBITaxon for rat not looked up).
- **Limitations:**
  - No model reproduces the episodic, trigger-dependent course.
  - Mice detoxify bile acids by hydroxylation, which human patients cannot do to the same extent.
- **Model databases:** MGI and IMPC entries were not retrieved.

---

**Gaps to fill from direct database access:**
- ICD-10, ICD-11 and MeSH codes
- ClinVar classifications and gnomAD frequencies for E297G, D482G and V444A
- PMIDs for Wang 2001, Hayashi and Sugiyama 2007, Zhang (Abcb11 C57BL/6J) and Holz 2018
- Confirmation of PMID 16374853
- Quantitative frequencies of jaundice and pruritus in BRIC2 cohorts

### Sources
- van Mil 2004, PMID 15300568: [UCSF record](https://gastroenterology.ucsf.edu/node/6901)
- [MedlinePlus BRIC](https://medlineplus.gov/genetics/condition/benign-recurrent-intrahepatic-cholestasis)
- [Phenodis BRIC2 (Orphanet mirror)](https://iegext02.helmholtz-munich.de/phenodis/disease/show/8512)
- [MedGen C2608083](https://ncbi.nlm.nih.gov/medgen/C2608083)
- Kato 2023, PMID 37762919: [PMC10532077](https://pmc.ncbi.nlm.nih.gov/articles/PMC10532077)
- Korean siblings, PMID 30899697: [PMC6416387](https://pmc.ncbi.nlm.nih.gov/articles/PMC6416387)
- [PMC8114600](https://pmc.ncbi.nlm.nih.gov/articles/PMC8114600)
- Adult heterozygous BRIC2 case: [PMC7310871](https://pmc.ncbi.nlm.nih.gov/articles/PMC7310871)
- Review: [PMC3142602](https://pmc.ncbi.nlm.nih.gov/articles/PMC3142602)
- ABCB11 spectrum review: [PMC11045280](https://pmc.ncbi.nlm.nih.gov/articles/PMC11045280)
- Lam 2007, [PMID 17855769](https://pubmed.ncbi.nlm.nih.gov/17855769/)
- Strautnieks 2008, [PMID 18395098](https://pubmed.ncbi.nlm.nih.gov/18395098/)
- Strautnieks 1998, [PMID 9806540](https://pubmed.ncbi.nlm.nih.gov/9806540/)
- C129Y in PFIC2, [PMID 29507376](https://pubmed.ncbi.nlm.nih.gov/29507376/)
- V444A in ICP, [PMID 18987030](https://pubmed.ncbi.nlm.nih.gov/18987030/)
- c.1331T>C and estrogen-induced cholestasis, [PMID 18176959](https://pubmed.ncbi.nlm.nih.gov/18176959/)
- Contraceptive-triggered case, [PMID 27612221](https://pubmed.ncbi.nlm.nih.gov/27612221)
- [Halawi 2021](https://www.ageb.be/Articles/Volume%2084%20(2021)/Fasc3/12-Halawi.pdf)
- [BJCMR BRIC2 case](https://journals.rsu.lv/index.php/BJCMR/article/download/30/35/443)
- [Holz 2018, Hepatology Communications](https://publikationen.sulb.uni-saarland.de/bitstream/20.500.11880/39479/2/HEP4-2-152.pdf)
- [Z Gastroenterol 2016](https://thieme-connect.de/products/ejournals/html/10.1055/s-0036-1597398)
- Stapelbroek 2006 nasobiliary drainage: [index record](https://cpi.vm.uni-freiburg.de/cpril/article_relationships_table_per_entity/pmid=16374853pid=3633)
- [Hayashi and Sugiyama 2007](https://zendy.io/title/10.1002/hep.21630)
- [Wang 2001 PNAS, PMC29373](https://pmc.ncbi.nlm.nih.gov/articles/PMC29373)
- [Zhang, Abcb11 C57BL/6J](https://pure.psu.edu/en/publications/abcb11-deficiency-induces-cholestasis-coupled-to-impaired-%CE%B2-fatty/)
- [Bell 2025, PMC12273561](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12273561/)
- IBAT trials: [PMC10338319](https://pmc.ncbi.nlm.nih.gov/articles/PMC10338319), [PMC9426380](https://pmc.ncbi.nlm.nih.gov/articles/PMC9426380), [A4250 PFIC trial](https://ctv.veeva.com/study/this-study-will-investigate-the-efficacy-and-safety-of-a4250-in-children-with-pfic-types-1-or2)
- Ontology IDs: [EBI OLS4](https://www.ebi.ac.uk/ols4/)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 21 |
| Resolved | 21 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 21 |
| On topic | 17 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 55 |
| Resolved | 52 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |
| Not in the configured ontologies | 2 |
| Terms whose name was checked | 29 |
| Terms named correctly | 29 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `ORPHA:99961` (1 mention)
- `ORPHA:65682` (1 mention)

52 of 55 terms resolved to a current term; the rest could not be looked up either way.