---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-26T19:35:52.477420'
end_time: '2026-12-26T19:40:52.097185'
duration_seconds: 299.62
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: OGDH Deficiency
  mondo_id: MONDO:0008759
  category: Metabolic Disorder
  causal_genes: OGDH
  omim_id: OMIM:203740
  synonyms: Alpha-ketoglutarate dehydrogenase deficiency; oxoglutarate dehydrogenase
    deficiency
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
  web_search_requests: 7
  num_turns: 16
  total_cost_usd: 1.0399605900000002
  session_id: 1e1d7ae6-3f9e-4a6b-8e66-163f3ae1561b
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 87
  retrieval_calls: 85
  assistant_text_blocks: 2
citation_count: 10
reference_validation:
  total_references: 13
  verified: 13
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 4
  quotes_valid: 4
  relevance_assessed: 13
  on_topic: 7
  validator_version: 0.8.0
term_validation:
  total_terms: 63
  verified: 39
  not_found: 0
  obsolete: 0
  unverifiable: 18
  confabulation_rate: 0.0
  labels_checked: 36
  labels_matching: 36
  not_configured: 6
  not_configured_terms:
  - OMIM:203740
  - ORPHA:31
  - ORDO:31
  - DOID:0081326
  - MGI:1098267
  - MGI:4939737
  service_unreachable: 17
  obsolescence_unchecked: 12
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** OGDH Deficiency
- **MONDO ID:** MONDO:0008759 (if available)
- **Causal gene(s):** OGDH
- **OMIM:** OMIM:203740
- **Synonyms:** Alpha-ketoglutarate dehydrogenase deficiency; oxoglutarate dehydrogenase deficiency
- **Category:** Metabolic Disorder

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **OGDH Deficiency** covering all of the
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

I'm checking ontology IDs and the mouse model data now. After that I'll write the report.

# OGDH Deficiency (α-Ketoglutarate / Oxoglutarate Dehydrogenase Deficiency; MONDO:0008759) — Research Report

**How I scoped this report:** It covers the disease tied to MONDO:0008759 / OMIM:203740, caused by biallelic variants in **OGDH**. OGDH encodes the E1 subunit (oxoglutarate dehydrogenase) of the 2‑oxoglutarate dehydrogenase complex (OGDHC). Two related conditions are kept separate and mentioned only for contrast:
- α‑KGDH deficiency caused by **DLD**, which encodes the shared E3 subunit (OMIM 246900).
- The **OGDHL**‑related "Yoon‑Bellen neurodevelopmental syndrome."

**Source limits:**
- Pages from PubMed E‑utilities, Orphanet and NCBI GTR could not be fetched; they returned bot‑check pages.
- Abstract quotes are verbatim fragments taken from PMC full texts.
- Some details of Whittle et al. 2023 Individuals 3–4 came from a model‑extracted summary of the page rather than verbatim text. They are marked "(summary‑derived)".

---

## 1. Disease Information

**Overview.** OGDH deficiency is a very rare autosomal recessive neurometabolic disorder of the tricarboxylic acid (TCA) cycle. It is caused by biallelic loss‑of‑function variants in **OGDH**, HGNC:8124 (OGDH), on 7p13. OMIM 203740, as quoted in Whittle et al. 2023 and MedLink, describes α‑KGDH deficiency as "a recessive neurometabolic disorder defined by cognitive impairment, movement disorder, lactic acidosis, and increased urine alpha-ketoglutarate concentration" ([MedLink, Lanska, updated 2025‑12‑01](https://medlink.com/articles/alpha-ketoglutarate-dehydrogenase-deficiency)).

KEGG describes it this way: "The alpha-ketoglutarate dehydrogenase complex (KGDHC) deficiency is a rare autosomal recessive disorder, most often presenting with severe encephalopathy and hyperlactatemia with neonatal onset" ([KEGG H02006](https://www.kegg.jp/entry/H02006)).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0008759 (oxoglutaricaciduria); "oxoglutarate dehydrogenase deficiency" is an exact synonym | EBI OLS |
| OMIM | 203740 | KEGG, MGI |
| Orphanet | ORPHA:31 | MGI alt IDs (ORDO:31); Whittle 2023 |
| ICD‑11 | 5C53.1 | [KEGG H02006](https://www.kegg.jp/entry/H02006) |
| MeSH | C536582 (supplementary concept) | KEGG |
| Disease Ontology | DOID:0081326 | [MGI](https://www.informatics.jax.org/disease/OMIM:203740) |
| KEGG Disease | H02006 | KEGG |
| ICD‑10 | Not retrieved (Orphanet page inaccessible) | — |

**Synonyms:** α‑ketoglutarate dehydrogenase deficiency; oxoglutarate dehydrogenase deficiency; 2‑ketoglutarate dehydrogenase deficiency; oxoglutaric aciduria / oxoglutaricaciduria; OGDH deficiency.

**Disease Ontology definition** ([MGI](https://www.informatics.jax.org/disease/OMIM:203740)): "An amino acid metabolic disorder that is characterized by infantile and pediatric onset basal ganglia-associated movement disorders, hypotonia, developmental delays, ataxia, and seizures and that has_material_basis_in homozygous mutation in the oxoglutarate dehydrogenase gene (OGDH) on chromosome 7p13."

**Type of evidence:** All of it comes from individual patient case reports and small case series. There are no registries or EHR cohorts.

---

## 2. Etiology

**Causal factors**
- **Genetic, monogenic.** The cause is homozygous loss‑of‑function variants in OGDH.
- Yap et al. 2020 reported the first genetically confirmed cases. Their abstract says: "Our study establishes in the first time a genetic link" between OGDH variants and disease ([PMID 32383294](https://pmc.ncbi.nlm.nih.gov/articles/PMC7647956/)).
- Whittle et al. 2023 confirmed the link: "We established that biallelic variants in OGDH cause a neurodevelopmental disorder… with metabolic and movement abnormalities" ([PMID 36520152](https://pmc.ncbi.nlm.nih.gov/articles/PMC9905285/)).

**Historical cases**
- Enzymatically defined α‑KGDH deficiency was reported in 1982–2000 by Kohlschütter 1982, Bonnefont 1992, Guffon 1993 ([PMID 8295396](https://www.kegg.jp/entry/H02006)) and Dunckelmann 2000.
- These cases had no genotyping. Yap et al. call them "implied, but not confirmed" OGDH cases.
- Historically, most α‑KGDH deficiency has been due to **DLD** variants (MedLink; Odièvre 2005, PMID 15712224, a DLD variant causing an atypical α‑KGDH deficiency, via KEGG).

**Genetic risk factors**
- Parental consanguinity was present in all 5 families with confirmed variants: 4 consanguineous families in Whittle 2023, and first‑cousin Syrian parents in Yap 2020.
- No susceptibility loci, GWAS signals or modifier genes have been reported.

**Environmental risk factors (triggers rather than causes)**
- Intercurrent infection triggers decompensation. Whittle Individual 1 had "acidotic decompensation and hyperammonemia… during infections."
- Anesthesia may also trigger decompensation. In Guffon 1993, a patient died at age 10 after anesthesia‑related acidosis (as tabulated by Yap 2020).
- Per the MedLink summary (summary‑derived), other triggers include dietary change, surgery and minor stress.

**Protective factors:** None identified, genetic or environmental.

**Gene–environment interactions:** Catabolic stress, such as infection or fasting, unmasks limited OGDHC capacity and leads to lactic acidosis and hyperammonemia. This is inferred from case descriptions; no formal GxE studies exist. The CTD was not queried.

---

## 3. Phenotypes

The cohort is 6 genetically confirmed individuals: Whittle Individuals 1–4 plus Yap's 2 siblings. Frequencies below are from Whittle 2023 Table 1 (n = 6 unless noted), [PMID 36520152](https://pmc.ncbi.nlm.nih.gov/articles/PMC9905285/).

| Phenotype | HPO term | Frequency | Type / notes |
|---|---|---|---|
| Global developmental delay | HP:0001263 (Global developmental delay) | 6/6 | Sign; onset from 6 weeks to 9 months; severe |
| Hypotonia | HP:0001252 (Hypotonia) | 6/6 | Sign; infantile onset; may evolve to rigidity or spasticity |
| Dystonia | HP:0001332 (Dystonia) | 5/6 | Movement disorder |
| Ataxia | HP:0001251 (Ataxia) | 3/6 | Broad‑based gait, dysmetria (Yap Pt 1) |
| Seizures | HP:0001250 (Seizure) | 3/6 | Myoclonic seizures (ACTH‑responsive), tonic seizures, epileptic spasms, GTC |
| Infantile/epileptic spasms | HP:0012469 (Infantile spasms) | 1/6 | Whittle Ind 2 |
| Microcephaly | HP:0000252 (Microcephaly) | 3/4 | Acquired; severe in Ind 2 (<0.1 percentile) |
| Abnormal nasal bridge | HP:0000422 (Abnormal nasal bridge morphology) | 3/6 | Dysmorphic feature |
| Ventriculomegaly | HP:0002119 (Ventriculomegaly) | 3/6 | MRI |
| Cerebral atrophy | HP:0002059 (Cerebral atrophy) | 3/6 | Fronto‑temporal and perisylvian |
| Corpus callosum agenesis | HP:0001274 (Agenesis of corpus callosum) | 2/6 | MRI |
| Basal ganglia abnormality | HP:0002134 (Abnormal basal ganglia morphology) | 2/6 | Cystic change, FLAIR hyperintensity in lentiform nuclei (Yap Pt 2) |
| Pontine hypoplasia | HP:0012110 (Hypoplasia of the pons) | 1/6 | Ind 3 (summary‑derived) |
| Metabolic acidosis | HP:0001942 (Metabolic acidosis) | 4/4 tested | Laboratory finding; episodic |
| Elevated lactate / lactic acidosis | HP:0002151 (Increased circulating lactate concentration); HP:0003128 (Lactic acidosis) | 6/6 | Laboratory finding; e.g., 6.8–7.2 mmol/L (Yap Pt 2) |
| Hyperglutaminemia | HP:0003217 (Hyperglutaminemia) | 3/4 tested | Laboratory finding |
| Hyperammonemia | HP:0001987 (Hyperammonemia) | 3/6 | Laboratory finding; episodic with infection |
| Elevated urinary α‑ketoglutarate | no HPO term found in OLS ("Oxoglutaric aciduria" not found) | 2/4 tested | Can be normal despite severe deficiency (Yap) |
| Developmental regression | HP:0002376 (Developmental regression) | Yap Pt 2; historical Guffon cases | Loss of sitting and crawling after ~8 months |
| Absent speech | HP:0001344 (Absent speech) | Yap Pt 2; Whittle Inds 1–2 babbling only | |
| Autism | HP:0000717 (Autism) | 1/6 (Whittle Ind 2, ASD) | Behavioral |
| Spasticity | HP:0001257 (Spasticity) | Yap Pt 2 at 17.5 y | Late |
| Opisthotonus | HP:0002179 (Opisthotonus) | Historical case (Dunckelmann 2000) | Not genotyped |
| Inheritance | HP:0000007 (Autosomal recessive inheritance) | — | |

- **Onset:** Neonatal to infancy (6 weeks to 9 months). One milder case (Yap Pt 1) came to attention at age 3 with gait unsteadiness.
- **Severity:** Severe in most; Yap Pt 1 was milder.
- **Course:** Chronic neurodevelopmental impairment with episodic metabolic crises.
- **Quality of life:** No formal QoL instruments have been used. Functional data:
  - Whittle Ind 1 walked 2–3 steps with support at age 4.
  - Yap Pt 2 was wheelchair‑bound and mute.

---

## 4. Genetic / Molecular Information

**Gene**
- OGDH, HGNC:8124 (OGDH); NCBI Gene 4967; Ensembl ENSG00000105953; UniProt Q02218; 7p13 ([Human Protein Atlas](https://proteinatlas.org/ENSG00000105953-OGDH/summary/gene)).
- OGDH encodes the E1 (TPP‑dependent decarboxylase) component of OGDHC (E1 OGDH, E2 DLST, E3 DLD) ([KEGG H02006](https://www.kegg.jp/entry/H02006)).

**Reported pathogenic variants** (all homozygous and germline; transcript NM_002541.3)

| Variant | Type | Patients | Evidence |
|---|---|---|---|
| c.959A>G, p.(Asn320Ser) | Missense, exon 8, TPP‑binding domain | 2 Syrian siblings | Absent from gnomAD/ExAC. Fibroblast OGDHC activity about 50% of control, with reduced OGDH protein. Fails to rescue lethality of the *Drosophila* null ([PMID 32383294](https://pmc.ncbi.nlm.nih.gov/articles/PMC7647956/)) |
| c.890C>A, p.(Ser297Tyr) | Missense | 2 unrelated Iranian individuals | Faster OGDH protein degradation in fibroblasts. Lower levels in HEK293. Fly homolog S301Y fails to rescue ([PMID 36520152](https://pmc.ncbi.nlm.nih.gov/articles/PMC9905285/)) |
| c.566C>T, p.(Pro189Leu) | Missense | 1 individual | Lower protein in HEK293. Fly homolog P193L fails to rescue developmental lethality (PMID 36520152) |
| c.935G>A, p.(Arg312Lys)/p.(Phe264_Arg312del) | Exonic splice variant (exon 7 skipping in mini‑gene assay) | 1 individual (died at 12 months) | Predicted by SpliceAI; mini‑gene assay "found to affect splicing and cause a deletion" (PMID 36520152) |

- **ACMG classification:** p.Asn320Ser was reported as a VUS in the original clinical report (Yap 2020). ClinVar classifications were not retrieved.
- **Mechanism:** Loss of function through reduced protein stability or splicing. No gain‑of‑function or dominant‑negative effect has been described.
- **Somatic:** OGDH is discussed in cancer biology (gastric cancer, HIF1α), but this is not relevant to the germline disease.
- **Modifier genes, epigenetics, chromosomal abnormalities:** None reported. Microarray in the Yap siblings showed no CNVs.
- **Paralog note:** The paralog OGDHL causes a distinct disorder with epilepsy, hearing loss and ataxia (9 individuals from 8 families; Genomics 2021, PMID 34800363 per search result).

---

## 5. Environmental Information

- No environmental, lifestyle or infectious cause is known.
- Infections act only as triggers for decompensation (see §2).
- MedLink notes that KGDHC activity is reduced in neurodegenerative disease; KEGG cites Gibson et al. 2000, PMID 10676873. This is acquired KGDHC dysfunction, not OGDH deficiency.
- Thiamine deficiency affects the same TPP‑dependent enzyme (GeneCards lists it as associated). This is a biochemical phenocopy consideration, not a cause.

---

## 6. Mechanism / Pathophysiology

**Causal chain**
1. Biallelic OGDH loss‑of‑function variants (missense or splice) **lead to** an unstable or truncated E1 protein. This is demonstrated by faster degradation of Ser297Tyr in fibroblasts, low steady‑state protein for Pro189Leu, Ser297Tyr and Asn320Ser, and exon skipping for c.935G>A (PMIDs 36520152, 32383294).
2. Reduced E1 **results in** decreased OGDHC activity, which is rate‑limiting for the conversion of 2‑oxoglutarate to succinyl‑CoA. This is demonstrated: about 50% residual activity in Yap fibroblasts, and 5–25% in historical enzymatic cases.
3. Decreased OGDHC flux **leads to** two branches:
   - **3a.** Upstream accumulation of 2‑oxoglutarate, which spills into the urine. This is variably demonstrated (2/4 tested). It also shifts 2‑oxoglutarate toward glutamate/glutamine through transamination and glutamate dehydrogenase, which produces hyperglutaminemia (3/4 tested). The routing is inferred.
   - **3b.** Impaired TCA flux and lower NADH supply to the respiratory chain, which **lead to** reduced oxidative ATP production. The cell compensates with glycolysis, causing lactic acidosis (6/6). The energy deficit is inferred; the lactate is demonstrated.
4. Elevated 2‑oxoglutarate **activates** mTORC1 and **suppresses** autophagy. This was demonstrated in *Drosophila* and mammalian cells for OGDH/NRD1 loss ([Yoon et al. 2017, PMID 28017472](https://pmc.ncbi.nlm.nih.gov/articles/PMC5242142)). Its role in human OGDH patients is inferred.
5. High‑energy‑demand neurons, together with the energy deficit and impaired autophagy, **lead to** neurodevelopmental failure and neurodegeneration. Neuronal knockdown in *Drosophila* causes climbing defects (Yap 2020). The human imaging correlates are atrophy, ventriculomegaly, basal‑ganglia and dentate lesions, and corpus callosum agenesis, which suggests a developmental component.
6. **Clinical result:** global developmental delay, hypotonia, dystonia and ataxia, and seizures. Catabolic stress (infection) amplifies steps 3a and 3b into acute metabolic acidosis and hyperammonemia crises, which can be fatal (Whittle Ind 4 died at 12 months after pneumonia).

**Pathways and processes**
- GO:0006099 (tricarboxylic acid cycle)
- GO:0006103 (2-oxoglutarate metabolic process)
- GO:0004591 (oxoglutarate dehydrogenase (succinyl-transferring) activity)
- GO:0030976 (thiamine pyrophosphate binding)
- KEGG hsa00020 (Citrate cycle)

**Cell types:** CL:0000540 (neuron) is the primary target. CL:0000057 (fibroblast) is the diagnostic and experimental cell. CL:0000127 (astrocyte) could plausibly be involved through glutamate/glutamine cycling, but this is speculative and not demonstrated.

**Chemicals**
- CHEBI:16810 (2-oxoglutarate(2-))
- CHEBI:15380 (succinyl-CoA)
- CHEBI:24996 (lactate)
- CHEBI:18050 (L-glutamine)
- CHEBI:16134 (ammonia)
- CHEBI:9532 (thiamine(1+) diphosphate), the E1 cofactor

**Not available:** immune involvement, epigenetic changes, transcriptomic, proteomic, single‑cell or CRISPR‑screen data specific to this disease.

---

## 7. Anatomical Structures Affected

- **Primary organ:** UBERON:0000955 (brain).
  - UBERON:0000956 (cerebral cortex): fronto‑temporal atrophy.
  - UBERON:0010011 (collection of basal ganglia): lentiform nucleus lesions.
  - UBERON:0002336 (corpus callosum): agenesis.
  - Pons (hypoplasia) and dentate nuclei (T2 hyperintensity, summary‑derived).
- **Secondary involvement:** Systemic metabolism (acid–base balance, ammonia). Skeletal muscle (UBERON:0001134 (skeletal muscle tissue)) showed 7.5% residual activity in a historical case (Guffon 1993, per Yap). Cardiomyopathy was not reported.
- **Subcellular:** GO:0005759 (mitochondrial matrix); GO:0045252 (oxoglutarate dehydrogenase complex).
- **Laterality:** MRI lesions are bilateral and symmetric (Yap Pt 2; bilateral dentate lesions in Ind 4).

---

## 8. Temporal Development

- **Onset:** Infantile, typically 6 weeks to 9 months. MedLink states that infants "appear normal at birth but develop hypotonia with mild motor delay in the first year of life and later become progressively hypertonic." KEGG notes neonatal onset is common.
- **Course:** Chronic and lifelong. Developmental delay is static or slowly progressive, with episodic metabolic crises. Regression after about 8 months occurred in Yap Pt 2.
- **Critical period:** Infancy and early childhood, when crises triggered by infection carry the highest mortality.
- **Remission:** None reported.
- **Disease staging:** None defined.

---

## 9. Inheritance and Population

- **Inheritance:** Autosomal recessive. Heterozygous parents and siblings were unaffected (Yap 2020).
- **Prevalence:** Unknown; extremely rare.
  - 6 genetically confirmed individuals from 5 families (2020–2023).
  - MedLink (summary‑derived) counts about 9 isolated‑deficiency cases in 5 sibships, including historical enzymatic cases.
- **Penetrance and expressivity:** Penetrance appears complete in homozygotes. Expressivity is variable, from ambulant with ataxia (Yap Pt 1) to death at 12 months.
- **Anticipation, mosaicism:** Not reported.
- **Consanguinity:** Present in all genotyped families.
- **Recurrent variant:** p.Ser297Tyr was found in 2 unrelated Iranian families, which raises the possibility of a founder allele (not formally tested).
- **Ethnic origins:**
  - Iranian and Syrian.
  - Possibly Ashkenazi Jewish and Syrian for Whittle Inds 3–4 (summary‑derived).
  - Tunisian sibships in Kohlschütter's historical report (MedLink).
- **Sex ratio:** 2 males and 4 females among genotyped cases; too few to interpret.
- **Carrier frequency:** Not established. The reported variants are absent from gnomAD (Yap).

---

## 10. Diagnostics

**Biochemical workup**
- Plasma lactate, which is elevated in all cases.
- Blood gases for metabolic acidosis.
- Plasma ammonia.
- Plasma amino acids: elevated glutamine; methionine and alanine/proline in some cases.
- Urine organic acids for 2‑oxoglutarate. Caveat: urine 2‑oxoglutarate "can be normal or elevated even with severe OGDH reduction" (Yap 2020 discussion). Whittle Ind 3 had 754 mmol/mol creatinine during illness (summary‑derived).

**Enzyme assay:** OGDHC activity in cultured fibroblasts or muscle. Values range from about 50% (Yap) to 5–25% (historical cases). Immunoblot for OGDH E1 protein can be done alongside.

**Imaging (brain MRI):** Ventriculomegaly, cerebral atrophy, corpus callosum agenesis, basal ganglia and dentate signal change, and pontine hypoplasia. These are "Leigh‑like" TCA‑cycle patterns (Yap).

**EEG:** Used for seizures and spasms. No specific EEG pattern has been described.

**Genetic testing**
- Exome sequencing (NCIT:C101295 (Whole Exome Sequencing)) made the diagnosis in all genotyped cases.
- Important: OGDH was **absent from a 406‑gene mitochondrial panel** that came back negative in the Yap siblings. Panels must be checked for OGDH coverage.
- WGS and RNA studies can help with splice variants (c.935G>A was confirmed by a mini‑gene assay).
- mtDNA sequencing and CMA are useful only to exclude other causes.
- Karyotype, FISH and repeat‑expansion testing are not relevant.

**Differential diagnosis**
- DLD (E3) deficiency: also affects PDH and BCKDH, with elevated branched‑chain amino acids.
- Pyruvate dehydrogenase deficiency.
- Other TCA‑cycle defects: SDH, fumarase, DLST.
- OGDHL‑related disorder.
- Thiamine‑metabolism defects.
- Mitochondrial respiratory chain disease and Leigh syndrome.

**Diagnostic criteria:** No standardized criteria exist.

**Screening:** Not on newborn screening panels. Cascade carrier testing is possible once familial variants are known.

---

## 11. Outcome / Prognosis

- **Mortality:** High in early childhood.
  - Whittle Ind 4 died at 12 months after pneumonia.
  - Bonnefont 1992: 2 of 3 children died before age 3.
  - Guffon 1993: one patient died at age 10 after anesthesia‑related acidosis (historical cases tabulated by Yap 2020).
- **Long survival:** Yap Pt 2 was alive at 17.5 years, mute and spastic but stable. The authors note this greatly exceeds survival in earlier reports.
- **Morbidity:** Severe intellectual and motor disability, epilepsy and dependence. Formal survival rates, life expectancy or QoL scores have not been reported.
- **Prognostic factors (inferred):** Residual enzyme activity, the specific variant (P193L behaved as a hypomorph in flies, summary‑derived), and how well crises are controlled.
- **Prognostic biomarkers:** None validated.

---

## 12. Treatment

There is no disease‑specific or evidence‑based therapy. The evidence consists of anecdotes.

| Intervention | NCIT | Evidence |
|---|---|---|
| Thiamine (TPP precursor; E1 cofactor) | NCIT:C874 (Thiamine) | Given at 100 mg twice daily to Whittle Ind 3, with high‑dose thiamine suggested (summary‑derived). Listed in MedLink as anecdotal |
| L‑carnitine | NCIT:C26657 (Levocarnitine) | 50 mg/kg/day for Whittle Ind 3 (summary‑derived) |
| ACTH | NCIT:C2282 (Corticotropin) | Myoclonic seizures in Whittle Ind 1 "were controlled after adrenocorticotropic hormone treatment" (PMID 36520152) |
| Phenobarbital | NCIT:C739 (Phenobarbital) | Yap Pt 2 was seizure‑free for 3 years (PMID 32383294) |
| Bicarbonate for acidosis | NCIT:C29457 (Sodium Bicarbonate) | MedLink (anecdotal) |
| Dichloroacetate, riboflavin, lipoic acid, low‑carbohydrate diet | NCIT:C73591 (Sodium Dichloroacetate) | MedLink: mixed or unclear results (summary‑derived) |
| Physical, occupational and speech therapy | NCIT:C15302 (Physical Therapy) | Supportive standard care |

- **Experimental:** Rapamycin and mTOR inhibition delayed neurodegeneration in *Drosophila* NRD1 mutants with secondary OGDH loss (PMID 28017472). This is preclinical and has not been tested in OGDH patients.
- **Not available:** Gene, cell or RNA therapies, clinical trials (no NCT identifiers found) and pharmacogenomics data.

---

## 13. Prevention

- **Primary prevention:** Genetic counseling (NCIT:C15240 (Genetic Counseling)) for consanguineous families. Carrier testing, prenatal diagnosis or PGT once the familial variants are known. Recurrence risk is 25% per pregnancy.
- **Secondary prevention:** No newborn screening exists. Early exome sequencing is advised for infants with hypotonia and lactic acidosis.
- **Tertiary prevention:**
  - Emergency protocols for intercurrent illness, inferred from infection‑triggered crises.
  - Avoiding prolonged fasting.
  - Anesthesia precautions, given the anesthesia‑related death.
- **Vaccination:** No disease‑specific vaccine. Routine immunization is reasonable to reduce infectious triggers (inferred).

---

## 14. Other Species / Natural Disease

- No naturally occurring OGDH deficiency in animals was found. OMIA was not queried successfully, so this is not definitive.
- OGDH is highly conserved. The fly ortholog *dOgdh* (NCBITaxon:7227 (Drosophila melanogaster)) can be functionally rescued by human wild‑type OGDH (Yap 2020).
- Mouse Ogdh is MGI:1098267 (NCBITaxon:10090 (Mus musculus)).
- OGDH and OGDHL arose by duplication of an ancestral gene.
- There is no zoonotic relevance.

---

## 15. Model Organisms

| Model | Genotype | Phenotype / recapitulation | Source |
|---|---|---|---|
| *Drosophila* dOgdh null | Homozygous loss | Embryonic/developmental lethal. Rescued by human WT OGDH but not by N320S (fly N324S), P193L or S301Y. P193L partially rescued with climbing defects and shorter lifespan (summary‑derived) | PMIDs 32383294, 36520152 |
| *Drosophila* neuronal knockdown/CRISPR (elav‑Cas9) | Neuron‑specific loss | Climbing defects, rescued by WT but not mutant, which models the neurological phenotype | Same |
| *Drosophila* dNrd1 mutants | Loss of OGDH co‑chaperone | Reduced OGDH, raised α‑KG, mTORC1 activation, neurodegeneration; rapamycin‑responsive | PMID 28017472 |
| Mouse Ogdh^tm1e(KOMP)Wtsi^ (MGI:4939737) | Homozygous | "Preweaning lethality, complete penetrance" | [MGI](https://www.informatics.jax.org/marker/phenotypes/MGI:1098267) |
| Same | Heterozygous | Decreased body fat, increased lean mass and grip strength, decreased RBC/hematocrit/hemoglobin. No neurological phenotype, so it does not recapitulate the human disease | MGI; [IMPC](https://mousephenotype.org/data/genes/MGI:1098267) |
| Rat (Sprague Dawley, TALEN) | OGDH+/− | No −/− rats recovered, so the null appears lethal. Heterozygotes have no abnormal behaviour, higher body weight, and liver dysfunction on a high‑fat diet | [RSC Adv 2018, PMC9080337](https://pmc.ncbi.nlm.nih.gov/articles/PMC9080337) |
| Patient fibroblasts, HEK293 overexpression, mini‑gene assay | In vitro | Protein stability, enzyme activity, splicing | PMIDs 32383294, 36520152 |

- **Limitations:** Mammalian nulls are lethal and heterozygotes are metabolically mild. No hypomorphic knock‑in mouse carrying a patient variant has been reported, and no iPSC or neuronal model was found.
- **Resources:** MGI, IMPC, FlyBase.

---

## Key References
- Yap ZY et al. "A biallelic pathogenic variant in the OGDH gene results in a neurological disorder with features of a mitochondrial disease." *J Inherit Metab Dis* 2021;44(2):388–400. PMID 32383294; DOI 10.1002/jimd.12248. https://pmc.ncbi.nlm.nih.gov/articles/PMC7647956/
- Whittle EF et al. "Biallelic variants in OGDH… lead to a neurodevelopmental disorder characterized by global developmental delay, movement disorder, and metabolic abnormalities." *Genet Med* 2023;25(2):100332. PMID 36520152; DOI 10.1016/j.gim.2022.11.001. https://pmc.ncbi.nlm.nih.gov/articles/PMC9905285/
- Yoon WH et al. "Loss of Nardilysin, a Mitochondrial Co-chaperone for α-Ketoglutarate Dehydrogenase, Promotes mTORC1 Activation and Neurodegeneration." *Neuron* 2017;93:115–131. PMID 28017472. https://pmc.ncbi.nlm.nih.gov/articles/PMC5242142
- Guffon N et al. "2-Ketoglutarate dehydrogenase deficiency, a rare cause of primary hyperlactataemia." *J Inherit Metab Dis* 1993;16:821–30. PMID 8295396 (via KEGG).
- Odièvre MH et al. *Hum Mutat* 2005;25:323–4. PMID 15712224 (DLD‑related; via KEGG).
- Gibson GE et al. *Neurochem Int* 2000;36:97–112. PMID 10676873 (via KEGG).
- Historical enzymatic reports, PMIDs not retrieved: Kohlschütter 1982 (*Eur J Pediatr* 138:32–37); Bonnefont 1992 (*J Pediatr* 121:255–258); Dunckelmann 2000 (*Neuropediatrics* 31:35–38).
- KEGG H02006: https://www.kegg.jp/entry/H02006
- MGI disease page (DOID:0081326): https://www.informatics.jax.org/disease/OMIM:203740
- MGI Ogdh phenotypes: https://www.informatics.jax.org/marker/phenotypes/MGI:1098267
- IMPC Ogdh: https://mousephenotype.org/data/genes/MGI:1098267
- Lanska DJ. MedLink Neurology, "Alpha-ketoglutarate dehydrogenase deficiency," updated 2025‑12‑01: https://medlink.com/articles/alpha-ketoglutarate-dehydrogenase-deficiency
- OGDH knockout rat (RSC Adv 2018): https://pmc.ncbi.nlm.nih.gov/articles/PMC9080337
- Human Protein Atlas, OGDH: https://proteinatlas.org/ENSG00000105953-OGDH/summary/gene

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 13 |
| Resolved | 13 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 4 |
| Quoted claims found in source | 4 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 13 |
| On topic | 7 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 63 |
| Resolved | 39 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 18 |
| Not in the configured ontologies | 6 |
| Terms whose name was checked | 36 |
| Terms named correctly | 36 |
| Terms named as a **different** term | 0 |

### Terms named inconsistently

The report gives these identifiers more than one name of its own:

- `DOID:0081326` - called "Disease Ontology", "MGI disease page"

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `OMIM:203740` (5 mentions)
- `ORPHA:31` (1 mention), reported as "Orphanet"
- `ORDO:31` (1 mention), reported as "MGI alt IDs"
- `DOID:0081326` (2 mentions), reported as "Disease Ontology", "MGI disease page"
- `MGI:1098267` (7 mentions)
- `MGI:4939737` (1 mention)

### Terms the ontology service could not be reached for

17 term(s) could not be checked because the ontology service was unreachable (a timeout, 5xx, 408 or 429), not because anything looks wrong with them. Re-run when the service is reachable -- the label cache resumes, so only the unresolved terms are retried:

- `HP:0001252` (1 mention)
- `HP:0000252` (1 mention)
- `HP:0002134` (1 mention)
- `HP:0001942` (1 mention)
- `HP:0002151` (1 mention)
- `HP:0001257` (1 mention)
- `CHEBI:24996` (1 mention)
- `CHEBI:16134` (1 mention)
- `CHEBI:9532` (1 mention)
- `UBERON:0000956` (1 mention)
- `NCIT:C101295` (1 mention)
- `NCIT:C26657` (1 mention)
- `NCIT:C2282` (1 mention)
- `NCIT:C739` (1 mention)
- `NCIT:C15302` (1 mention)
- `NCIT:C15240` (1 mention)
- `NCBITaxon:10090` (1 mention)

### Terms whose obsolescence could not be checked

12 term(s) resolved, so they exist, but the ontology service was unreachable for the deprecation check -- treat their obsolescence as unknown rather than clean, and re-run to confirm:

- `HP:0002119` (1 mention)
- `HP:0002059` (1 mention)
- `HP:0002376` (1 mention)
- `HP:0000717` (1 mention)
- `HP:0002179` (1 mention)
- `CL:0000540` (1 mention)
- `CHEBI:16810` (1 mention)
- `CHEBI:15380` (1 mention)
- `UBERON:0010011` (1 mention)
- `UBERON:0002336` (1 mention)
- `GO:0005759` (1 mention)
- `GO:0045252` (1 mention)

39 of 63 terms resolved to a current term; the rest could not be looked up either way.