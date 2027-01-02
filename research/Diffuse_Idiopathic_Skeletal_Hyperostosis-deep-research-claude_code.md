---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2027-01-02T00:25:12.119524'
end_time: '2027-01-02T00:28:33.936051'
duration_seconds: 201.82
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Diffuse Idiopathic Skeletal Hyperostosis
  mondo_id: MONDO:0007127
  category: Complex
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: DISH; Forestier's disease; ankylosing vertebral hyperostosis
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
  web_search_requests: 17
  num_turns: 22
  total_cost_usd: 1.0726742949999999
  session_id: 1a8d1e6d-c42e-4a7c-9753-6d5aa1f6babe
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 59
  retrieval_calls: 57
  assistant_text_blocks: 2
citation_count: 22
reference_validation:
  total_references: 26
  verified: 26
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 4
  quotes_valid: 3
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:37156767
  quotes_not_checkable: 1
  relevance_assessed: 26
  on_topic: 14
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 26
  verified: 25
  not_found: 0
  obsolete: 0
  unverifiable: 0
  confabulation_rate: 0.0
  labels_checked: 24
  labels_matching: 24
  not_configured: 1
  not_configured_terms:
  - DOID:6652
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Diffuse Idiopathic Skeletal Hyperostosis
- **MONDO ID:** MONDO:0007127 (if available)
- **Causal gene(s):** not recorded
- **OMIM:** not recorded
- **Synonyms:** DISH; Forestier's disease; ankylosing vertebral hyperostosis
- **Category:** Complex

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Diffuse Idiopathic Skeletal Hyperostosis** covering all of the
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

Still gathering sources: next I'm looking up animal models, treatment and epidemiology papers, and checking the ontology term IDs.

**Scope and interpretation:** This report covers diffuse idiopathic skeletal hyperostosis (DISH), MONDO:0007127 (diffuse idiopathic skeletal hyperostosis). **No causal gene is recorded, and none has been established.** DISH is a complex, multifactorial disorder, and no single gene causes it. The strongest genetic evidence is a 2023 UK Biobank GWAS that found 10 susceptibility loci, including *RUNX2*, *IL11*, *GDF5*, *CCDC91*, *NOG* and *ROR2* (Sethi et al., PMID 37156767).

**Caveat on identifiers:** The OLS/MONDO record for MONDO:0007127 carries a text definition, "ankylosing vertebral hyperostosis with hyperkeratosis of the soles and palms". That describes a different, OMIM-derived syndrome (the MGI disease page 106400 appears in search results). It does not describe common DISH. Curators should check this mapping.

**Limitations of the retrieval:**
- PubMed pages could not be fetched directly. PMIDs below come from indexed search results (PubMed URLs or PubMed search listings).
- Where only a DOI or PMC ID could be found, that is what I give.
- Verbatim abstract quotes are kept to text I actually retrieved. Some are search-result snippets and should be checked against PubMed.

---

## 1. Disease information

- **Overview:** DISH is a non-inflammatory condition, mostly of older men. New bone forms at entheses and spinal ligaments, especially the anterior longitudinal ligament. This produces "flowing" bony bridges across contiguous vertebrae, typically on the right side of the thoracic spine, while the disc spaces and sacroiliac joints are preserved.
  - MeSH describes it as a condition of older men with large osteophytes that bridge vertebrae and ossification of ligaments and tendon insertions ([MeSH D004057](https://meshb.nlm.nih.gov/record/ui?ui=D004057)).
  - Eshed (2023, PMID 36766667): "The pathogenesis of DISH is not well understood, and it is currently considered a non-inflammatory condition with an underlying metabolic derangement."
- **History of the name:** Forestier and Rotés-Querol first described it systematically in 1950. Resnick introduced the name "DISH" in the mid-1970s ([Revmakompendium](https://pressbooks.pub/revmakompendium1/chapter/diffus-idiopatisk-skjelett-hyperostose-dish-forestier-rotes-querol-sykdom)).

**Identifiers**

| Resource | Identifier |
|---|---|
| Mondo | MONDO:0007127 (diffuse idiopathic skeletal hyperostosis) |
| MeSH | D004057, "Hyperostosis, Diffuse Idiopathic Skeletal"; trees C05.116.540.410 and C05.116.900.815.651 ([MeSH](https://meshb.nlm.nih.gov/record/ui?ui=D004057)) |
| ICD-10(-CM) | M48.1, ankylosing hyperostosis [Forestier] (via Disease Ontology DOID:6652, [DocCheck](https://flexikon.doccheck.com/de/Spondylosis_hyperostotica)) |
| OMIM / Orphanet / ICD-11 | Not retrieved. Common DISH has no OMIM phenotype entry, and OMIM 106400 appears to be a distinct tylosis-associated syndrome. |

- **Synonyms:** DISH; Forestier disease; Forestier's disease; Forestier–Rotés-Querol disease; vertebral ankylosing hyperostosis; ankylosing hyperostosis; spondylosis hyperostotica (MeSH entry terms; [DocCheck](https://flexikon.doccheck.com/de/Spondylosis_hyperostotica)).
- **Source of information:** Aggregated disease-level resources and population imaging cohorts (CT, radiograph and DXA studies). These are not individual EHR records.

## 2. Etiology

**Causal factors.** The cause is unknown. Kuperus et al. (2020, PMID 32456997) state that "the pathogenesis of DISH is currently unknown" and propose that local fibroblasts, chondrocytes, collagen fibres and calcified matrix at entheseal sites are acted on by genetic, vascular, metabolic and mechanical factors.

**Genetic risk factors**
- **GWAS (human, computational):** Sethi et al. (Nat Commun 2023, PMID 37156767; [PMC10167361](https://pmc.ncbi.nlm.nih.gov/articles/PMC10167361)) used machine learning to score about 40,000 UK Biobank lateral DXA scans.
  - They found 10 loci, "including multiple genes involved in bone remodeling (RUNX2, IL11, GDF5, CCDC91, NOG, and ROR2)".
  - They report "strong phenotypic and genetic association of DISH with increased bone mineral density and content throughout the entire skeletal system".
  - They conclude that "overactive osteogenesis" is "a key driver of the pathology".
- ***COL6A1*:** SNP associations have been reported only in Japanese DISH/OPLL cohorts and have not been replicated ([PMC8074005](https://pmc.ncbi.nlm.nih.gov/articles/PMC8074005), PMID 33923907).
- **Azorean families with DISH and chondrocalcinosis:**
  - Twelve families on Terceira Island showed transmission "compatible with an autosomal-dominant monogenic disease" (PMID 16575860).
  - Linkage and identity-by-descent analysis pointed to *LEMD3* and *RSPO4*. However, "none of the genetic variants in RSPO4 or LEMD3 segregated within the studied families" (Couto et al. 2017, [Hum Genome Var, doi:10.1038/hgv.2017.41](https://www.nature.com/articles/hgv201741)).
- ***ENPP1*:** Evidence is indirect. It comes from the *ttw* mouse and from a variant seen in a DISH patient (see Section 15).

**Environmental and host risk factors**
- Older age, male sex, obesity, hypertension, atherosclerosis and diabetes (PMID 32456997).
- Metabolic syndrome: OR 2.12 (95% CI 1.69–2.64) in AGES-Reykjavik. The insulin resistance and BMI components showed the strongest individual associations (PMID 33682605).
- Metabolic syndrome: OR 2.0 (95% CI 1.0–3.7) in a Japanese cohort ([PMC8021843](https://pmc.ncbi.nlm.nih.gov/articles/PMC8021843)).
- Abdominal obesity, type 2 diabetes, glucose intolerance and hyperinsulinaemia (Pillai & Littlejohn 2014, PMID 25598855).
- A 2023 review notes that a causal relationship with these metabolic conditions has not been established ([EMD 2023](https://journal.hep.com.cn/emd/EN/10.37349/emd.2023.00024)).

**Protective factors.** None established, genetic or environmental. One small study found that vitamin K antagonist anticoagulants were associated with less heterotopic ossification after hip arthroplasty in DISH patients ([Acta Orthop Scand 1995](https://informahealthcare.com/doi/abs/10.3109/17453679508995504)). This is a single hypothesis-generating finding.

**Gene–environment interactions.** No formal G×E studies were retrieved. The hypothesis that metabolic factors such as hyperinsulinaemia amplify a genetically driven tendency to form bone is inferred, not demonstrated.

## 3. Phenotypes

Many people with DISH have no symptoms, and the pathology is "severely under-diagnosed" (PMID 37156767).

| Phenotype | HPO term | Type | Frequency and notes |
|---|---|---|---|
| Flowing anterolateral bridging of ≥4 contiguous vertebrae (defining feature) | HP:0002948 (Vertebral fusion) | Radiographic sign | 100% by definition (Resnick criteria) |
| Progressive spinal stiffness | HP:0003306 (Spinal rigidity) | Sign/symptom | Common; no reliable frequency retrieved |
| Back pain | HP:0003418 (Back pain) | Symptom | Variable; often absent |
| Neck pain | HP:0030833 (Neck pain) | Symptom | Variable |
| Peripheral enthesopathy ("whiskering", calcaneal and olecranon spurs) | HP:0100686 (Enthesitis) | Sign | Common. The HPO term implies inflammation, so it is an imperfect match (DISH is non-inflammatory). |
| Dysphagia from anterior cervical osteophytes | HP:0002015 (Dysphagia) | Symptom | Uncommon. 419 cases in the 2010–2021 literature; mean age 67.3; 85.4% male (Harlianto 2022, PMID 35283294) |
| Airway obstruction / stridor | HP:0010307 (Stridor) | Sign | Rare (PMID 35283294; PMID 22015236) |
| Obstructive sleep apnoea (cervical DISH) | HP:0002870 (Obstructive sleep apnea) | Sign | Reported in case literature; frequency not retrieved |
| Heterotopic ossification after arthroplasty | HP:0011986 (Ectopic ossification) | Complication | About 5-fold higher risk than without DISH (1995 study) |
| Co-morbid obesity | HP:0001513 (Obesity) | Associated trait | Enriched (PMID 25598855) |
| Co-morbid type 2 diabetes | HP:0005978 (Type II diabetes mellitus) | Associated trait | Enriched (PMID 25598855) |
| Hyperuricaemia | HP:0002149 (Hyperuricemia) | Laboratory finding | Reported in Japanese case-control data (secondary source) |

- **Onset and progression:** Onset is in adulthood, usually after 50. The disease is insidious and slowly progressive (Section 8).
- **Quality of life:** Dysphagia, airway compromise, stiffness and fracture carry the largest burden. No DISH-specific EQ-5D or SF-36 data were retrieved.

## 4. Genetic and molecular information

- **Causal genes:** None. There are no ClinVar pathogenic variants for DISH.
- **Susceptibility loci:**
  - GWAS loci near *RUNX2*, *IL11*, *GDF5*, *CCDC91*, *NOG* and *ROR2* (PMID 37156767). The remaining four loci were not retrieved.
  - *COL6A1* SNPs in Japanese cohorts only (PMID 33923907).
- **Rare variants:** *ENPP1* p.Y433C, found in a DISH patient, reduces enzyme activity by about 50%. Knock-in mice carrying it showed no phenotype at 3, 5 or 10 months ([Front Endocrinol 2025](https://www.frontiersin.org/articles/10.3389/fendo.2025.1566392/full)). The authors say pathogenicity in humans is unclear.
- **Not retrieved:** Allele frequencies, variant classifications, and data on epigenetics, chromosomal abnormalities or modifier genes.
- **Pathways:** A cervical-DISH review highlights TGF-β and FGF/FGFR signalling (PMID 33923907).

## 5. Environmental information

- No specific toxin, occupational or infectious cause has been identified.
- Lifestyle factors act through metabolic syndrome: obesity, insulin resistance and diabetes (PMID 33682605; PMID 25598855).
- Retinoid exposure has been discussed in older literature, but it was not retrieved in this session.
- No infectious agents are implicated.

## 6. Mechanism and pathophysiology

**Causal chain.** Most of this chain is inferred; only step 1 has genetic support.

1. Polygenic predisposition to high bone formation: common variants in bone-remodelling genes (*RUNX2*, *NOG*, *GDF5*, *ROR2*, *IL11*) **lead to** a skeleton-wide "overactive osteogenesis" phenotype with higher BMD. *Supported by human genetic association (PMID 37156767).*
2. Metabolic milieu: obesity, insulin resistance, hyperinsulinaemia and type 2 diabetes **are proposed to add** growth-factor-like (anabolic) stimulation of mesenchymal cells at entheses. *Inferred from epidemiological association (PMID 33682605; PMID 25598855).*
3. Local factors at ligament and enthesis sites (mechanical load, vascular factors, TGF-β and FGF/FGFR signalling) **result in** fibroblasts and chondrocytes differentiating toward bone-forming cells, producing calcified matrix. *Proposed mechanism (PMID 32456997; PMID 33923907).*
   - **Branch:** impaired pyrophosphate-mediated inhibition of mineralisation (ENPP1) may contribute in some patients. *Evidence from animal models only.*
4. Ossification of the anterior longitudinal ligament and of entheses **leads to** flowing bridging osteophytes that grow over years. The new bone becomes more flowing and spreads around the vertebrae. *Demonstrated in longitudinal CT (Kuperus 2018, [J Rheumatol doi:10.3899/jrheum.171091](https://www.jrheum.org/content/45/8/1116)).*
5. The branches that follow are:
   - **(a)** Stiff spine → low-energy hyperextension fractures with long lever arms, instability and spinal cord injury.
   - **(b)** Anterior cervical mass → dysphagia, airway obstruction and sleep apnoea.
   - **(c)** Peripheral enthesopathy → pain and heterotopic ossification after surgery.

**Detail by category**
- **Pathways:** TGF-β, FGF/FGFR, BMP/noggin (*NOG*, *GDF5*), Wnt/planar cell polarity (*ROR2*), and RUNX2-driven osteoblast programmes.
- **Inflammation:** DISH is considered non-inflammatory (PMID 36766667).
- **Not retrieved:** omics, single-cell, spatial or CRISPR data specific to DISH.

**Suggested terms**
- GO: GO:0001503 (ossification), GO:0001649 (osteoblast differentiation), GO:0001958 (endochondral ossification).
- CL: CL:0000062 (osteoblast), CL:0000138 (chondrocyte), CL:0000057 (fibroblast).

## 7. Anatomical structures affected

- **Primary site:** the spine, especially the thoracic spine, UBERON:0006073 (thoracic region of vertebral column).
  - Bridging is classically on the right side; this laterality is from classical descriptions and was not re-retrieved.
  - Dysphagia cases most often involve C3–C5 (Verlaan 2011 review, PMID 22015236).
- **Tissues:**
  - UBERON:0035419 (anterior longitudinal ligament).
  - UBERON:0035845 (enthesis), including peripheral sites such as the heel, pelvis and elbow.
- **Secondary involvement:**
  - Oesophagus and airway (cervical DISH).
  - Spinal cord (after fracture).
  - Cardiovascular system, by association: coronary and aortic calcification, and myocardial infarction ([J Clin Med 2023](https://doaj.org/article/70737beece10421f9a5522646fb2f61d)).
- **Subcellular level:** extracellular matrix mineralisation. No specific GO cellular-component term was retrieved.

## 8. Temporal development

- **Onset:** adult or late adult, typically after 50. Onset is insidious and chronic.
- **Progression:**
  - Over about 5 years of CT follow-up in men, complete bridges increased from 11.3% to 31.0% in the pre-DISH group and from 45.0% to 55.8% in the definite-DISH group. The authors describe "an ongoing and measurable bone-forming process that continues to progress, also in established cases" (Kuperus 2018, doi:10.3899/jrheum.171091).
  - There is a "pre-DISH" stage (early bridging that does not yet meet the criteria) before definite DISH.
- **Remission:** none. The disease lasts for life.

## 9. Inheritance and population

- **Inheritance:** multifactorial and polygenic (PMID 37156767). The Azorean familial form with chondrocalcinosis looks autosomal dominant (PMID 16575860). No data on penetrance or anticipation apply.
- **Prevalence:** ranges from 2.9% to 39% depending on imaging method and criteria ([Radiol Med 2022](https://link.springer.com/article/10.1007/s11547-022-01545-x)).
  - Global meta-analysis: about 14.3% (95% CI 10.1–19.1%) in clinical populations, higher in males and in people aged 50 and over (Weng 2025, PMID 40444238).
  - US Midwest: 25% of men and 15% of women over 50. Less common in Black, Native American and Asian populations (PMID 9151370).
  - Japan, whole-spine CT of 1,479 people: 19.5% overall; 21.1% in males vs 16.0% in females ([PMC5977547](https://pmc.ncbi.nlm.nih.gov/articles/PMC5977547)).
  - Italy: 12.8% (16.8% of males, 10.3% of females) (cited in the 2022 Italian study).
  - AGES-Reykjavik: CT of 5,321 adults aged 68–96. No rise in prevalence with age within that range.
  - Average about 10% in people over 50 (Mader et al. 2017, [RMD Open, PMC5604607](https://pmc.ncbi.nlm.nih.gov/articles/PMC5604607)).
- **Sex ratio:** male predominance, about 2:1 or higher; 85% of dysphagia cases are male (PMID 35283294).
- **Incidence:** not retrieved.

## 10. Diagnostics

- **Classification criteria:** Resnick and Niwayama (1976):
  - flowing calcification or ossification bridging at least 4 contiguous vertebrae;
  - relative preservation of disc height;
  - no sacroiliac fusion or erosion and no apophyseal joint ankylosis ([Radiol Med 2022](https://link.springer.com/article/10.1007/s11547-022-01545-x)).
  - New classification criteria are being developed by the Mader and Verlaan group ([UMC Utrecht](https://researchinformation.umcutrecht.nl/en/publications/developing-new-classification-criteria-for-diffuse-idiopathic-ske/)).
- **Imaging:**
  - Lateral spine radiographs.
  - CT, which is more sensitive and gives higher prevalence estimates.
  - Automated DXA-based scoring (PMID 37156767).
  - MRI can help distinguish DISH from axial spondyloarthritis.
  - Imaging review: PMID 36766667.
- **Cervical DISH workup:** contrast swallow or endoscopy to assess dysphagia.
- **Laboratory tests:** no diagnostic biomarker. Inflammatory markers are typically normal (inferred from the non-inflammatory classification). Metabolic screening (glucose, lipids, urate) is reasonable given the associations.
- **Genetic testing:** not indicated. No single-gene, panel, exome or genome sequencing, microarray, karyotype or other genetic test has diagnostic utility.
- **Differential diagnosis:**
  - Ankylosing spondylitis / axial spondyloarthritis: sacroiliitis, syndesmophytes, inflammatory markers.
  - Degenerative spondylosis: disc-space narrowing and non-flowing osteophytes.
  - OPLL, which may coexist with DISH.
  - Fluorosis.
  - Retinoid hyperostosis.
  - The familial DISH–chondrocalcinosis phenotype.
- **Screening:** none recommended. One study advised screening for DISH before hip arthroplasty (1995 study).

## 11. Outcome and prognosis

- **Life expectancy:** DISH itself is not known to shorten life. Its serious risks come from complications.
- **Spinal fractures:**
  - Often follow low-energy hyperextension trauma and are highly unstable.
  - In 65 patients with AS or DISH and spine fractures: delayed diagnosis 32%, reoperation 13%, 1-year mortality 23%, complications 57% ([PMC7645086](https://pmc.ncbi.nlm.nih.gov/articles/PMC7645086)).
  - Mortality within 3 months of injury: about 20.0% in DISH vs 17.7% in AS (systematic review literature; Westerveld 2009, PMID 18791749, reports that "solid data on clinical outcome are rare").
  - DISH and older age predict mortality after spinal fracture in people over 50 (2014 report).
- **Cardiovascular:**
  - DISH was found in 31.4% of cardiovascular patients vs 16.5% of others.
  - Over 10 years, myocardial infarction was more frequent in people with DISH ([J Clin Med 2023](https://doaj.org/article/70737beece10421f9a5522646fb2f61d)).
  - These are observational findings.
- **Other morbidity:** dysphagia, aspiration, airway compromise, and heterotopic ossification after arthroplasty.
- **Prognostic biomarkers:** none.

## 12. Treatment

There is no disease-modifying therapy. Management targets symptoms.

**Conservative care (first line)**
- Activity modification.
- Physical therapy, NCIT term not retrieved.
- NSAIDs for pain, with a speculative role in limiting bone formation.
- Bracing.
- Sources: [Curr Treat Options Rheumatol 2025](https://escholarship.org/content/qt65j2t6fk/qt65j2t6fk.pdf); [BMJ Best Practice](https://bestpractice.bmj.com/topics/en-gb/3000374).
- Bisphosphonates, e.g. CHEBI:4907 (etidronic acid), have been proposed to limit osteophyte formation, but the support is preclinical only.
- No DISH-specific randomised controlled trials were found.

**Surgery**
- **Anterior cervical osteophytectomy** for dysphagia or airway obstruction. Harlianto 2022 (PMID 35283294) concluded that surgery is effective with low rates of major complications. The authors note that randomised studies and recurrence-prevention guidelines are lacking.
  - Osteophytes can regrow and symptoms can recur, for example 5 years after surgery ([Yonsei Med J](https://pmc.ncbi.nlm.nih.gov/articles/PMC6698526)).
- **Fracture management:** usually long-segment posterior fixation, because the ankylosed spine behaves like a long bone. Details were not retrieved.

**Preventing heterotopic ossification after arthroplasty**
- NSAID or radiotherapy prophylaxis is standard practice for heterotopic ossification in general. No DISH-specific trials were retrieved.

**Other therapies**
- Pharmacogenomics, gene or cell therapy, and targeted therapies: not applicable or not available.
- No NCT-registered DISH trials were retrieved.

## 13. Prevention

- **Primary:** No proven prevention. Controlling metabolic risk factors (weight, insulin resistance, diabetes) is plausible but untested (inferred from PMID 33682605).
- **Secondary:** Recognise DISH on imaging. Automated DXA/CT scoring could help find people who have not been diagnosed (PMID 37156767).
- **Tertiary:**
  - After even minor trauma in a patient with DISH, keep a low threshold for CT or MRI.
  - Screen for DISH before hip arthroplasty.
  - Assess cardiovascular risk.
- **Other measures:** Vaccination and genetic counselling do not apply.

## 14. Other species

- **Dog:** NCBITaxon:9615 (Canis lupus familiaris).
  - DISH prevalence was 3.8% (78/2041) in skeletally mature dogs.
  - In Boxers it was 40.6% (28/69; 95% CI 29.0–52.2), alongside 55.1% spondylosis.
  - Males were more affected and prevalence rose with age.
  - The authors propose "the Boxer breed may serve as an animal model for DISH in humans" (Kranenburg et al. 2010, PMID 20127259).
  - Canine DISH is easily mistaken for severe spondylosis deformans ([Univ. Bern](https://genetics.unibe.ch/research/dog___documents/diffuse_idiopathic_skeletal_hyperostosis_dish_in_dogs/index_eng.html)).
  - No OMIA entry, breed identifier or causal gene was retrieved.
- **Zoonotic potential:** none.

## 15. Model organisms

**Mouse (NCBITaxon:10090, Mus musculus)**
- **Tip-toe walking (*ttw*) mouse:** a spontaneous loss-of-function *Enpp1* mutant. It shows "progressive ankylosing intervertebral and peripheral joint hyperostosis" with arterial and cartilage calcification. It is mainly a model of OPLL and general ectopic mineralisation ([PMC6215426](https://pmc.ncbi.nlm.nih.gov/articles/PMC6215426)).
- ***Enpp1*^-/-^ and *asj* mice:** show ectopic mineralisation. *asj* mice need a high-phosphate diet.
- ***Enpp1*^Y433C^ knock-in:** modelled on a DISH patient's variant. It showed no phenotype up to 10 months ([Front Endocrinol 2025](https://www.frontiersin.org/articles/10.3389/fendo.2025.1566392/full)).
- **Limitations:**
  - These are monogenic models of a polygenic disease.
  - They lack the metabolic-syndrome context.
  - Their hyperostosis overlaps with OPLL and generalised arterial calcification.
- **Not found:** a Zucker rat model, or models based on the GWAS genes (*Runx2*, *Nog*, *Gdf5*, *Ror2*).

**Dog:** Boxers are a proposed natural large-animal model (PMID 20127259).

---

### Key references
- PMID 37156767: Sethi et al., *Nat Commun* 2023 (GWAS)
- PMID 32456997: Kuperus et al., *Best Pract Res Clin Rheumatol* 2020
- PMID 33682605: AGES-Reykjavik, metabolic syndrome
- PMID 25598855: Pillai & Littlejohn 2014
- PMID 36766667: Eshed 2023, imaging review
- PMID 33923907: cervical DISH review, 2021
- PMID 35283294: Harlianto 2022, dysphagia systematic review
- PMID 22015236: Verlaan 2011, dysphagia systematic review
- PMID 18791749: Westerveld 2009, fractures systematic review
- PMID 40444238: Weng 2025, prevalence meta-analysis
- PMID 9151370: US Midwest prevalence
- PMID 16575860: Azorean DISH–chondrocalcinosis families
- PMID 20127259: Kranenburg 2010, canine DISH
- Kuperus 2018, *J Rheumatol*, doi:10.3899/jrheum.171091
- Couto 2017, *Hum Genome Var*, doi:10.1038/hgv.2017.41
- Mader, Verlaan & Buskila, *Nat Rev Rheumatol* 2013;9(12):741–50 (PMID not retrieved)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 26 |
| Resolved | 26 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 3 |
| Quoted claims **not** found in source | 1 |
| Quoted claims with nothing to check against | 1 |
| References weighed for topical relevance | 26 |
| On topic | 14 |
| Off topic | 0 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:37156767` *(abstract only)*: "severely under-diagnosed"
  - Text part not found as substring: 'severely under-diagnosed' (note: only abstract available for PMID:37156767, full text may contain this excerpt)

### Quotes that could not be checked

There was no text to compare these against, so they are neither confirmed nor contradicted:

- `DOI:10.1038/hgv.2017.41`: "none of the genetic variants in RSPO4 or LEMD3 segregated within the studied families"
  - Reference resolved but exposes no abstract or full text to search

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 26 |
| Resolved | 25 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 1 |
| Terms whose name was checked | 24 |
| Terms named correctly | 24 |
| Terms named as a **different** term | 0 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `DOID:6652` (1 mention)

25 of 26 terms resolved to a current term; the rest could not be looked up either way.