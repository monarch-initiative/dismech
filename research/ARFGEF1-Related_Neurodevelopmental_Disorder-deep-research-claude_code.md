---
provider: claude_code
model: claude-haiku-5-5, claude-opus-4-8
cached: false
start_time: '2026-12-24T08:33:22.863259'
end_time: '2026-12-24T08:40:24.486361'
duration_seconds: 421.62
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: ARFGEF1-Related Neurodevelopmental Disorder
  mondo_id: MONDO:0859263
  category: Mendelian
  causal_genes: ARFGEF1
  omim_id: OMIM:619964
  synonyms: DDISBA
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
  - claude-opus-4-8
  web_search_requests: 4
  num_turns: 16
  total_cost_usd: 1.33865404
  session_id: a1578688-1ead-4b4e-882a-8776306791b8
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  - Read
  tool_calls: 33
  retrieval_calls: 31
  assistant_text_blocks: 9
citation_count: 0
reference_validation:
  total_references: 13
  verified: 12
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.077
  quotes_checked: 1
  quotes_valid: 0
  quotes_unsupported: 1
  unsupported_quote_references:
  - PMID:35782386
  relevance_assessed: 12
  on_topic: 8
  unresolved_references:
  - DOI:10.1002/pd.70297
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
  - OMIM:619964
  needs_review: true
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** ARFGEF1-Related Neurodevelopmental Disorder
- **MONDO ID:** MONDO:0859263 (if available)
- **Causal gene(s):** ARFGEF1
- **OMIM:** OMIM:619964
- **Synonyms:** DDISBA
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **ARFGEF1-Related Neurodevelopmental Disorder** covering all of the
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

I'll research this disease thoroughly, retrieving sources before writing. Let me start with the core identifiers and primary literature.

Let me run several independent searches in parallel.

Let me retrieve the primary papers and key database entries in detail.

The agents hit captchas. Let me check the proxy README for the recommended approach, and try NCBI E-utilities directly.

Let me use the web-fetch agent for the E-utilities endpoints (not captcha-protected) and Europe PMC.

I have the core references. Let me retrieve the remaining key abstracts (Xu 2022 full detail, the mouse model, the biallelic prenatal case, and gnomAD constraint).

Let me get the Xu 2022 patient-level clinical detail (full text) and the gnomAD constraint value.

Let me retrieve the gnomAD constraint values from GeneBe (a plain page).

I have enough well-sourced material to write the report. A few resources (OMIM full entry, gnomAD/GeneBe constraint numbers, GTR) were blocked by captchas/proxy and I'll flag those gaps rather than fill them from memory. Writing the report now.

---

# Research Report: ARFGEF1-Related Neurodevelopmental Disorder

**Interpretation note / disambiguation:** This report covers the disorder defined by **MONDO:0859263**, **OMIM:619964**, caused by the gene **ARFGEF1** (ARF guanine nucleotide exchange factor 1; also known as **BIG1**, brefeldin A-inhibited guanine nucleotide-exchange protein 1; NCBI Gene ID 10565; gene OMIM 604141; locus 8q13.2). The template lists the synonym "DDISBA," but every authoritative source I retrieved (NCBI MedGen C5575272) uses the acronym **DEDISB** — "**De**velopmental **d**elay, **i**mpaired **s**peech, and **b**ehavioral abnormalities, with or without seizures." I treat DEDISB and "ARFGEF1-related neurodevelopmental disorder" as the same entity and note the "DDISBA" label could not be verified against any database. All identifiers below point to the ARFGEF1 entity, not to similarly named serial disorders.

**Evidence base at a glance.** The disease concept rests on a small number of primary reports: a defining international cohort of 13 individuals (Thomas et al., *Genet Med* 2021; PMID 34113008), a Chinese cohort of 5 probands (Xu et al., *Front Mol Neurosci* 2022; PMID 35782386), an earlier single Lennox-Gastaut patient plus a mouse model (Teoh et al., *Neurobiol Dis* 2020; PMID 31678406), and zebrafish functional support (LaCoursiere et al., *iScience* 2024; PMID 39021799). Evidence is therefore limited; the Xu authors explicitly state that "given the clinical heterogeneity and low-penetrance mutations… the robustness of the gene–disease association requires additional evidence" (PMID 35782386).

---

## 1. Disease Information

**Overview.** ARFGEF1-related neurodevelopmental disorder (DEDISB) is a rare, autosomal dominant neurodevelopmental disorder characterized by variably impaired skill acquisition from infancy or early childhood, with **predominant language/speech delay**, mild fine and gross motor deficits (most affected individuals are ambulatory by ~3 years), mildly-to-moderately impaired intellectual development, behavioral abnormalities (aggression, hyperactivity, autism spectrum disorder), and **seizures in about half** of individuals, which may be refractory. Variable features include dysmorphic facial features, mild ocular anomalies, and nonspecific brain imaging findings (NCBI MedGen C5575272, attributed to Thomas et al. 2021). The underlying mechanism is **haploinsufficiency** of ARFGEF1 (PMID 34113008).

**Key identifiers (retrieved this session):**
- **OMIM:** 619964 (phenotype); 604141 (ARFGEF1 gene)
- **MONDO:** MONDO:0859263 *(Developmental delay, impaired speech, and behavioral abnormalities, with or without seizures)*
- **MedGen:** C5575272 (UID 1811329); semantic type "Disease or Syndrome"; classed under Genetic disease
- **Gene:** ARFGEF1, NCBI Gene ID 10565, locus 8q13.2
- **ICD-10 / ICD-11 / MeSH / Orphanet:** *Not retrieved* — no dedicated ICD or Orphanet code was located in this session; these are likely absent or mapped to generic neurodevelopmental/epilepsy categories. Not stated from memory.

**Synonyms / alternative names (from MedGen):**
- Developmental delay, impaired speech, and behavioral abnormalities, with or without seizures (official OMIM title)
- **DEDISB** (acronym)
- ARFGEF1-related neurodevelopmental disorder (literature usage, PMID 35782386)
- ("DDISBA" — per template; could not be verified)

**Data provenance.** Information is derived from **aggregated, disease-level and gene-level resources** (OMIM/MedGen/MONDO) that in turn summarize **individual-patient data** reported in small published cohorts and case reports (not EHR-derived population data).

---

## 2. Etiology

**Primary cause — genetic.** The disorder is caused by **heterozygous loss-of-function variants in ARFGEF1**, acting through **haploinsufficiency** with autosomal dominant transmission and **variable expressivity** (Thomas et al., PMID 34113008: the authors identified 13 individuals with heterozygous likely pathogenic ARFGEF1 variants and concluded that in silico and in vitro data support haploinsufficiency). There is no environmental or infectious cause for the Mendelian disorder.

**Genetic risk factors.**
- Causal variants: protein-truncating (frameshift, nonsense), canonical splice-site, and a subset of missense variants in ARFGEF1 (see §4).
- The gene is the single determinant; no established susceptibility loci or modifier genes are reported for DEDISB specifically. One Xu-cohort proband (P3) co-carried a likely pathogenic *MECP2* variant, raising the possibility of oligogenic/additive contributions in individual cases, but this was not generalized (PMID 35782386).

**Environmental risk factors.** None established. As a monogenic disorder, standard environmental/lifestyle/occupational exposures are not implicated. *Not applicable / no data.*

**Protective factors (genetic or environmental).** None identified in the retrieved literature. *No data.*

**Gene–environment interactions.** None reported. The incomplete penetrance and variable expressivity observed (mildly affected transmitting parents) are attributed to genetic/stochastic factors rather than a defined gene–environment interaction (PMID 34113008). *No specific GxE data.*

---

## 3. Phenotypes

Phenotype frequencies are drawn chiefly from the two cohorts (combined n≈18) and the MedGen clinical summary. The OMIM clinical synopsis with precise per-feature frequencies could not be retrieved (OMIM returned HTTP 403). HPO term **labels** below are those enumerated on the MedGen page; I did **not** retrieve their numeric HP IDs this session, so I give labels only and mark IDs as unverified rather than guess them.

| Phenotype | Type | Onset | Severity / course | Frequency | Suggested HPO label |
|---|---|---|---|---|---|
| Global developmental delay | clinical sign | infancy/early childhood | variable; non-progressive | Very frequent (5/5 in Xu; core in Thomas) | Global developmental delay |
| Speech/language delay (predominant) | clinical sign | early childhood | often the leading feature | Very frequent | Absent speech / delayed speech and language development |
| Intellectual disability | clinical sign | childhood | mild→severe; stable | Very frequent (5/5 Xu; most in Thomas) | Intellectual disability |
| Seizures / epilepsy | clinical sign | childhood | variable; sometimes refractory | ~50% (Thomas); 5/5 in Xu cohort | Seizure (subtypes below) |
| Tonic, atonic, tonic-clonic, myoclonic seizures; infantile spasms | clinical sign | childhood | multiple types; can be drug-resistant | subset of those with epilepsy | Tonic/Atonic/Bilateral tonic-clonic/Myoclonic seizure; Infantile spasms |
| Behavioral abnormalities (aggression, hyperactivity) | behavioral | childhood | variable | Frequent | Aggressive behavior / Hyperactivity |
| Autism spectrum disorder | behavioral | childhood | variable | Subset (e.g., Xu P3) | Autistic behavior |
| Axial hypotonia | clinical sign | infancy | variable | Reported | Axial hypotonia |
| Abnormal brain MRI (nonspecific) | imaging/lab | — | nonspecific | ~subset (Thomas; Xu P5) | Abnormality of brain morphology |
| EEG abnormalities (hypsarrhythmia, multifocal epileptiform discharges) | lab | childhood | — | subset | Hypsarrhythmia / Multifocal epileptiform discharges |
| Dysmorphic facial features | physical | congenital | mild, variable; absent in Xu cohort | Variable/inconsistent | Facial dysmorphism |
| Mild ocular anomalies (e.g., strabismus) | physical/sign | childhood | mild | Variable (Xu P4 strabismus) | Strabismus |
| Microcephaly | physical sign | — | — | rare (Xu P3) | Microcephaly |

Cohort-specific detail (Xu et al., PMID 35782386, Table 1; all trio-sequenced, ages at referral 7 months–3 years): developmental delay, intellectual disability, and epilepsy were present in **5/5** patients; severity of delay ranged mild (P2) → moderate (P4) → moderately severe (P3) → severe (P5); P3 had microcephaly and ASD and a mildly affected mother; P4 had strabismus, "poor painful feeling," and poor hand–eye coordination (noted by authors as possibly coincidental and not previously described); the cohort showed **no facial dysmorphism**. In Thomas et al. (PMID 34113008) the shared features were developmental delay, behavioral problems, abnormal brain MRI, and epilepsy in almost half.

**Quality-of-life impact.** No formal QoL instrument data (EQ-5D/SF-36/PROMIS) were retrieved. Impact is inferred from intellectual disability, language impairment, behavioral difficulties, and refractory seizures in a subset, which affect communication, learning, and independence. *No per-phenotype QoL metrics available.*

---

## 4. Genetic/Molecular Information

**Causal gene.** **ARFGEF1** (HGNC symbol ARFGEF1; NCBI Gene 10565; OMIM 604141; locus 8q13.2). Encodes a ~209-kDa protein, BIG1 (brefeldin A-inhibited guanine nucleotide-exchange protein 1), containing a **Sec7 domain** responsible for guanine-nucleotide exchange activity and brefeldin A sensitivity (Xu et al., PMID 35782386, Background: "ARFGEF1 encodes a 209-kDa protein that participates in the ADP-ribosylation factors (ARFs) activation by accelerating the replacement of bound GDP with GTP"). *(HGNC numeric ID not retrieved this session; not stated from memory.)*

**Pathogenic variants (reference transcript NM_006421.4; coordinates reported on GRCh37 in Xu et al.):**

From **Xu et al. 2022** (PMID 35782386), five novel variants, each absent from gnomAD v2.1.1, dbSNP v153, and ESP6500:
| cDNA | Protein | Type | Origin | ACMG class (as stated) |
|---|---|---|---|---|
| c.2850+2T>A | — | canonical splice-site | de novo | Pathogenic (PVS1+PS2+PM2) |
| c.4951delG | p.Ala1651Glnfs*24 | frameshift | de novo | Pathogenic (PVS1+PS2+PM2) |
| c.917-1G>T | — | canonical splice-site | maternally inherited (mildly affected mother) | Likely pathogenic (PVS1+PM2) |
| c.3539T>G | p.Ile1180Arg | missense | de novo | Likely pathogenic (PS2+PM2+PP3) |
| c.2923_2924delCT | p.Leu975Profs*41 | frameshift | de novo | Pathogenic (PVS1+PS2+PM2) |

From **Thomas et al. 2021** (PMID 34113008): 13 individuals with heterozygous likely pathogenic variants; **~half de novo, ≥40% inherited from mildly affected parents** (re-evaluated by reverse phenotyping). Two missense variants were highlighted as **low-penetrance**: **c.4033C>T** and **c.3697C>T** (as cited by Xu et al.). From **Teoh et al.** (originating report): a **nonsense/loss-of-function** variant in a patient with Lennox-Gastaut syndrome modeled as haploinsufficiency (PMID 31678406).

- **Variant classes represented:** frameshift, nonsense, canonical splice-site (loss-of-function), and missense.
- **Allele frequency:** reported variants are **absent from population databases** (gnomAD v2.1.1, ESP6500, dbSNP153) (PMID 35782386), consistent with rare, highly penetrant/deleterious alleles; low-penetrance missense alleles may be present at very low frequency.
- **Somatic vs germline:** **germline** (de novo or inherited). No somatic involvement.
- **Functional consequence:** **loss of function / haploinsufficiency** (PMID 34113008). Missense variants presumably reduce or abolish GEF activity; splice/frameshift variants truncate the protein or trigger nonsense-mediated decay.

**gnomAD constraint (pLI/LOEUF/mis_z).** *Could not be retrieved this session* — the gnomAD browser, GeneBe, and GeneCards constraint fields were blocked by the proxy/captcha. The published mechanism (haploinsufficiency; de novo truncating variants) is consistent with a loss-of-function-constrained gene, but I do not state a specific pLI/LOEUF value I did not retrieve.

**Modifier genes.** None established. Possible modifying/additive genetic contribution in individual cases (e.g., co-occurring *MECP2* variant in one Xu proband) but not generalizable (PMID 35782386).

**Epigenetic information.** No DEDISB-specific DNA methylation/histone/episignature data were retrieved. *No data.*

**Chromosomal abnormalities.** DEDISB is caused by intragenic single-nucleotide/indel variants, not recurrent large structural rearrangements; no characteristic CNV was retrieved. Note: a **biallelic** (recessive) ARFGEF1 presentation with skeletal/growth/brain anomalies is reported separately (Gross et al. 2026, PMID 43024944 — see §8/§14), distinct from the dominant DEDISB entity.

Suggested term: **HGNC gene** ARFGEF1 (symbol retrieved; numeric CURIE not verified). **MONDO:0859263** for the disease.

---

## 5. Environmental Information

**Environmental factors / lifestyle factors / infectious agents:** **Not applicable.** DEDISB is a monogenic germline disorder; no toxic, occupational, lifestyle, or infectious contributors were identified in the retrieved literature. No data suggest environmental triggers modify onset or severity.

---

## 6. Mechanism / Pathophysiology

**Ordered causal chain (initiating lesion → clinical manifestation).** Steps marked *[inferred]* are supported by model systems or molecular reasoning rather than direct human demonstration.

1. A **heterozygous loss-of-function ARFGEF1 variant** (frameshift, nonsense, splice, or deleterious missense) **leads to** reduced functional BIG1 protein (**haploinsufficiency**) (PMID 34113008). *[human + in vitro: minigene, western blot, RNA-seq]*
2. Reduced BIG1 **results in** diminished **Sec7-domain-mediated guanine-nucleotide exchange on class I ARFs (ARF1/ARF3)** at the trans-Golgi (BIG1 "accelerat[es] the replacement of bound GDP with GTP," PMID 35782386). *[inferred from protein biochemistry]*
3. Impaired ARF activation **leads to** compromised **Golgi integrity/membrane trafficking**, defective **integrin β1 glycosylation**, and impaired **neurite development** (PMID 35782386 Background). *[inferred/cell biology]*
4. In neurons, BIG1 haploinsufficiency **alters endosomal composition** — shifting the balance of recycling endosomes (Arf6⁺:Rab11⁺:TrfR⁺) and increasing GABA_A-receptor-containing **lysosomes** in dendrites/soma **→ results in** reduced **surface and synaptic GABA_A receptors** without changing total GABA_A receptor levels (Teoh et al., PMID 31678406). *[mouse model + primary culture]*
5. Branch (inhibitory tone): fewer surface/synaptic GABA_A receptors **→ leads to** reduced inhibitory neurotransmission and a **lowered seizure threshold** (mouse: lowered induced-seizure threshold, no spontaneous seizures; PMID 31678406). In zebrafish, *arfgef1* LoF **→** fewer inhibitory interneurons in the optic tectum and **seizure-like behavior** with convergent transcriptional abnormalities (LaCoursiere et al., PMID 39021799). *[model organism]*
6. Branch (structural): BIG1 deficiency **→** disrupted apical lining of the **dentate gyrus** and **altered dendritic spine morphology** in deep-layer cortical neurons (mouse; PMID 31678406) **→** abnormal circuit development. *[mouse model]*
7. Combined excitation/inhibition imbalance and abnormal neuronal/circuit development **→ manifest as** developmental delay, intellectual disability, language impairment, behavioral abnormalities (ASD/aggression/hyperactivity), and **epilepsy** (PMIDs 34113008, 31678406, 39021799). *[human + model]*

**Molecular pathways.** ARF GTPase activation cycle / vesicular (Golgi) membrane trafficking; endosomal recycling (Arf6, Rab11); GABAergic synaptic signaling. *(KEGG/Reactome pathway IDs not retrieved this session.)*

**Cellular processes.** Membrane/vesicle trafficking, endosome-to-surface receptor recycling, lysosomal degradation of receptors, neurite outgrowth, interneuron development, dendritic spine morphogenesis (PMID 31678406; 39021799).

**Protein dysfunction.** Loss of function of BIG1 (Sec7-domain GEF); truncation (NMD) or reduced catalytic activity. Not a gain-of-function or aggregation mechanism (PMID 34113008).

**Metabolic / immune / biochemical.** No specific metabolic or immune mechanism reported; the core biochemical defect is **reduced ARF-GEF catalytic activity**. *No metabolomic/immune data.*

**Epigenetic changes.** None reported. *No data.*

**Molecular profiling.** Transcriptomics: RNA sequencing supported splice-variant consequences in patients (PMID 34113008) and revealed convergent transcriptional dysregulation in zebrafish mutants (PMID 39021799). Proteomics/metabolomics/lipidomics/single-cell/spatial/multi-omics: *no DEDISB-specific data retrieved.* Functional genomics: zebrafish stable LoF lines and a mouse frameshift allele are the key functional screens (PMIDs 39021799, 31678406).

Suggested ontology **labels** (numeric GO/CL IDs not retrieved this session, so given as labels only): biological process — *ARF protein signal transduction / Golgi vesicle transport / regulation of GABAergic synaptic transmission*; cell types — *GABAergic interneuron, hippocampal dentate gyrus granule cell, cortical pyramidal neuron*; cellular component — *Golgi apparatus, trans-Golgi network, recycling endosome, lysosome, postsynaptic membrane*.

---

## 7. Anatomical Structures Affected

- **Organ level — primary:** brain (central nervous system). Body system: **nervous system**.
- **Secondary / variable:** eye (mild ocular anomalies, strabismus); craniofacial (variable dysmorphism).
- **Brain regions implicated (from models):** **hippocampus (dentate gyrus)**, **cerebral cortex (deep-layer neurons)**, and **optic tectum** (zebrafish) with reduced inhibitory interneurons (PMIDs 31678406, 39021799). Human brain MRI findings are described as **nonspecific/abnormal** without a consistent lesion (MedGen; PMID 35782386 P5).
- **Tissue/cell level:** neurons — specifically **GABAergic inhibitory interneurons**, dentate granule cells, and deep-layer cortical neurons; dendritic spines affected.
- **Subcellular level:** **Golgi apparatus / trans-Golgi network, recycling endosomes, lysosomes, postsynaptic membrane** (GABA_A receptor trafficking) (PMID 31678406).
- **Lateralization:** CNS involvement is **bilateral/generalized**; seizures include generalized types. No consistent lateralization.

Suggested UBERON/CL **labels** (IDs not retrieved): *brain, hippocampal formation, dentate gyrus, cerebral cortex, optic tectum; GABAergic interneuron, glutamatergic neuron.*

---

## 8. Temporal Development

- **Onset:** infancy to early childhood; developmental delay and language delay are recognized early; seizures (when present) begin in childhood (MedGen; PMID 35782386, referral ages 7 months–3 years).
- **Onset pattern:** insidious/chronic (developmental); seizures episodic.
- **Progression:** developmental/intellectual features are **largely stable/non-progressive**; motor milestones improve (most ambulatory by ~3 years). Epilepsy course is variable and **can be refractory** in some (MedGen).
- **Disease course:** chronic, lifelong.
- **Severity range:** mild to severe (Xu cohort spanned mild → severe), consistent with **variable expressivity** and incomplete penetrance (mildly affected transmitting parents) (PMIDs 34113008, 35782386).
- **Critical periods / remission:** developmental windows of early childhood are relevant for intervention (therapies); no data on spontaneous remission. Seizure control depends on treatment response.
- **Distinct recessive/prenatal course:** biallelic ARFGEF1 variants have been reported with a **prenatal syndromic presentation** (congenital skeletal defects, growth restriction, brain anomalies) (Gross et al. 2026, PMID 43024944) — a separate, more severe presentation from the dominant childhood-onset DEDISB (abstract text was not available; title-level only).

---

## 9. Inheritance and Population

- **Inheritance pattern:** **Autosomal dominant**, via **haploinsufficiency**, with **variable expressivity** (PMID 34113008). A separate **autosomal recessive/biallelic** presentation is reported (PMID 43024944).
- **Penetrance:** **incomplete** — "at least 40%" of variants in the Thomas cohort were inherited from **mildly affected parents**; some missense alleles (c.4033C>T, c.3697C>T) are described as **low-penetrance** (PMIDs 34113008, 35782386).
- **Expressivity:** **variable** (mild → severe within and between families).
- **De novo occurrence:** roughly half of cases (Thomas cohort; most Xu probands de novo) (PMIDs 34113008, 35782386).
- **Genetic anticipation / germline mosaicism / founder effect / consanguinity / carrier frequency:** no data retrieved; anticipation not expected (not a repeat-expansion disorder). *No data.*
- **Epidemiology:** **ultra-rare.** No prevalence or incidence figures exist; the condition is defined from a handful of published cases (13 + 5 + isolated reports; a 2025 case report cited ~21 published cases total per web summary). No population registry data were retrieved.
- **Demographics / geography / sex ratio / ethnicity:** reported patients are from international cohorts (Thomas) and China (Xu); no ethnic predilection or sex bias is established. The Xu cohort was 4 males/1 female (too small to infer a ratio). *No population-level demographic data.*

---

## 10. Diagnostics

- **Primary diagnostic modality — genetic testing.** Diagnosis is established by identifying a heterozygous pathogenic/likely pathogenic ARFGEF1 variant. In practice this is via **exome (WES) or genome (WGS) sequencing**, typically **trio-based** (all Xu probands were trio-sequenced), or a **neurodevelopmental/epilepsy gene panel** that includes ARFGEF1 (PMID 35782386). Variant interpretation follows **ACMG/AMP** criteria (PVS1, PS2, PM2, PP3 combinations were applied in Xu et al.).
- **Supporting molecular studies:** **RNA sequencing / minigene assays** to confirm splice-variant consequences; **Western blot** to demonstrate reduced protein (used as functional evidence in Thomas et al., PMID 34113008).
- **Reverse phenotyping:** re-evaluation of mildly affected parents was important to establish inheritance (PMID 34113008).
- **Imaging:** brain **MRI** — findings nonspecific/variable; used to characterize phenotype, not diagnostic per se.
- **Electrophysiology:** **EEG** for seizures/epileptiform activity (abnormalities including hypsarrhythmia, multifocal epileptiform discharges reported; MedGen).
- **CMA/karyotype/FISH/mtDNA/repeat-expansion testing:** not specifically indicated for this single-gene, SNV/indel disorder, though CMA is often part of the general NDD workup.
- **Laboratory biomarkers:** **none** specific; no validated biochemical or circulating biomarker.
- **Clinical criteria:** no disease-specific consensus diagnostic criteria; diagnosis is molecular plus compatible neurodevelopmental phenotype.
- **Differential diagnosis:** other genetic causes of developmental delay/ID with epilepsy and ASD (e.g., *MECP2*-related disorders — relevant given co-occurrence in one case; other developmental and epileptic encephalopathy genes). Distinction is molecular.
- **Screening:** no newborn/population screening; **cascade testing** of relatives is relevant given dominant inheritance and the frequency of mildly affected transmitting parents.

Suggested NCIT/term labels not retrieved as CURIEs this session.

---

## 11. Outcome/Prognosis

- **Survival/mortality:** DEDISB is **not reported as a life-limiting disorder** in the retrieved literature; no survival, life-expectancy, or mortality figures were reported. No disease-specific mortality data. *No data.*
- **Morbidity/function:** chronic morbidity from **intellectual disability, speech/language impairment, behavioral difficulties (ASD, aggression, hyperactivity)**, and **epilepsy** (sometimes refractory). Motor outcome is relatively favorable (most ambulatory by ~3 years).
- **Disease course/complications:** refractory epilepsy in a subset is the main complication; behavioral and learning difficulties affect education and independence.
- **Recovery potential:** developmental features are stable rather than regressive; early intervention/therapy can improve functional outcomes (inferred). No formal recovery data.
- **Prognostic factors:** severity appears linked to variant type and penetrance (de novo truncating variants in more severely affected probands vs mildly affected inherited carriers), though the cohorts are too small to be definitive (PMIDs 34113008, 35782386). No validated prognostic biomarkers.
- **QoL measures:** none formally reported. *No data.*

---

## 12. Treatment

There is **no disease-specific or disease-modifying therapy**; management is **symptomatic and supportive** (no ARFGEF1-targeted therapy was identified in the retrieved literature).

- **Pharmacotherapy — antiseizure medications** (as used in reported patients): **levetiracetam** (Xu P1, P5), **oxcarbazepine** and **valproate/"depakin"** (Xu P2) (PMID 35782386, Table 1). These are standard antiseizure drugs chosen per seizure type; no genotype-specific drug efficacy is established. Some patients have **refractory** seizures (MedGen).
- **Supportive/nutritional:** B vitamins and L-carnitine were given to one patient (Xu P3); these are supportive, not disease-specific (PMID 35782386).
- **Rehabilitative:** speech/language therapy, occupational therapy, physical therapy, and behavioral/educational support are indicated given the language-predominant delay, ID, and ASD/behavioral features (standard of care; inferred).
- **Advanced therapeutics (gene/cell/RNA/targeted/immuno):** **none** available or in trials that were retrieved. *Not applicable at present.*
- **Surgical/interventional:** none specific.
- **Experimental / clinical trials:** no DEDISB-specific trials (NCT identifiers) were retrieved.
- **Pharmacogenomics:** no ARFGEF1-specific pharmacogenomic guidance retrieved.
- **Treatment strategy:** individualized — seizure management by type, developmental/behavioral therapies, genetic counseling.

NCIT intervention term labels (e.g., *Levetiracetam, Oxcarbazepine, Valproic Acid, Physical Therapy, Speech Therapy*) are suggested; numeric NCIT CURIEs were not retrieved this session.

---

## 13. Prevention

- **Primary prevention:** none possible for a germline disorder beyond reproductive counseling. **Genetic counseling** is central given autosomal dominant inheritance with **incomplete penetrance and frequent mildly affected transmitting parents** — recurrence risk counseling is nuanced (PMID 34113008).
- **Secondary prevention / early detection:** early developmental surveillance and EEG/seizure monitoring in known carriers; **cascade genetic testing** of at-risk relatives.
- **Reproductive options:** prenatal diagnosis and preimplantation genetic testing are theoretically available once a familial variant is known (standard for monogenic disorders; inferred). The existence of a severe **prenatal biallelic** presentation (PMID 43024944) is relevant to counseling in consanguineous or carrier-couple settings.
- **Immunization / public health / environmental interventions:** **not applicable.**
- **Tertiary prevention:** optimize seizure control and developmental/behavioral support to prevent complications.

---

## 14. Other Species / Natural Disease

- **Taxonomy / orthologs:** ARFGEF1 is conserved; functional orthologs studied include **mouse** (*Arfgef1*, NCBITaxon *Mus musculus*) and **zebrafish** (*arfgef1*, *Danio rerio*) (PMIDs 31678406, 39021799). *(NCBI Gene IDs for orthologs and NCBITaxon numeric CURIEs not retrieved this session.)*
- **Natural/veterinary disease:** no naturally occurring ARFGEF1 disease in companion animals or wildlife was retrieved (no OMIA entry located this session). *No data.*
- **Comparative biology / evolutionary conservation:** BIG1/ARF-GEF function (Golgi trafficking, GEF activity on class I ARFs) is deeply conserved; the seizure/hyperexcitability phenotype of loss of function is recapitulated across mouse and zebrafish, supporting conserved neurodevelopmental mechanisms (PMIDs 31678406, 39021799).
- **Zoonotic potential / cross-species transmission:** **not applicable** (non-infectious genetic disorder).

---

## 15. Model Organisms

**Mouse — *Arfgef1^fs/+* (frameshift allele; haploinsufficiency model)** (Teoh et al. 2020, *Neurobiol Dis* 134:104632; PMID 31678406):
- Model type: genetic, germline frameshift allele modeling the human Lennox-Gastaut patient's haploinsufficiency.
- Phenotype recapitulation: **developmental delay** in heterozygous pups; **lowered threshold for induced seizures** (no spontaneous seizures); histology showed **disrupted apical lining of the dentate gyrus** and **altered dendritic spine morphology** in deep-layer neurons; primary hippocampal cultures showed **reduced surface/synaptic GABA_A receptors**, altered recycling-endosome composition (Arf6⁺:Rab11⁺:TrfR⁺), and increased GABA_A-receptor-containing lysosomes.
- Applications: dissecting the **GABAergic/endosomal trafficking** mechanism of seizure susceptibility.
- Limitation: no spontaneous seizures (seizure susceptibility only), so it models threshold rather than overt epilepsy.

**Zebrafish — *arfgef1* stable loss-of-function line** (LaCoursiere et al. 2024, *iScience* 27(7):110172; PMID 39021799):
- Model type: stable CRISPR/LoF knockout among 48 candidate epilepsy genes screened.
- Phenotype recapitulation: **seizure-like behavior**; **reduced inhibitory interneurons in the optic tectum**; convergent transcriptional abnormalities by RNA-seq. The authors concluded these models give "the strongest experimental support so far" for ARFGEF1 (among ARFGEF1, KCND2, WNT8B) in human epilepsy.
- Applications: validating candidate epilepsy genes and hyperexcitability mechanisms.

**Model resources:** MGI (mouse), ZFIN (zebrafish) would hold the alleles; specific accession IDs were not retrieved this session. No iPSC/organoid or invertebrate DEDISB models were retrieved.

---

## Summary of Evidence Gaps (not retrievable this session)
- OMIM full clinical synopsis with exact per-feature frequencies (OMIM 403); GTR lab/panel listing (captcha).
- gnomAD/GeneBe/GeneCards numeric constraint values (pLI, LOEUF, mis_z) — proxy-blocked; not stated from memory.
- ICD-10/ICD-11, Orphanet, MeSH codes; prevalence/incidence figures; QoL and survival data — none located (likely nonexistent for this ultra-rare disorder).
- Full abstract of the biallelic/recessive prenatal report (PMID 43024944) — title-level only.
- Numeric HP/GO/CL/UBERON/NCIT/CHEBI/NCBITaxon/HGNC CURIEs were not individually resolved this session, so ontology terms are given as **labels** (plus the verified **MONDO:0859263**) rather than guessed identifiers.

## Key References (retrieved this session)
- Thomas Q, Gautier T, Marafi D, … Faivre L, Vitobello A. **Haploinsufficiency of ARFGEF1 is associated with developmental delay, intellectual disability, and epilepsy with variable expressivity.** *Genet Med.* 2021 Oct;23(10):1901–1911. PMID **34113008**; DOI 10.1038/s41436-021-01218-6.
- Xu L, Zhou Y, Ren X, … Sun D, Gao F. **Expanding the Phenotypic and Genotypic Spectrum of ARFGEF1-Related Neurodevelopmental Disorder.** *Front Mol Neurosci.* 2022 Jun 17;15:862096. PMID **35782386**; PMCID PMC9248374; DOI 10.3389/fnmol.2022.862096.
- Teoh J, Subramanian N, Pero ME, … Haut SR, Frankel WN. **Arfgef1 haploinsufficiency in mice alters neuronal endosome composition and decreases membrane surface postsynaptic GABA_A receptors.** *Neurobiol Dis.* 2020 Feb;134:104632. PMID **31678406**; PMCID PMC6980672; DOI 10.1016/j.nbd.2019.104632.
- LaCoursiere CM, Ullmann JFP, Koh HY, … McGraw CM, Poduri AH. **Zebrafish models of candidate human epilepsy-associated genes provide evidence of hyperexcitability.** *iScience.* 2024 Jun 5;27(7):110172. PMID **39021799**; PMCID PMC11253282; DOI 10.1016/j.isci.2024.110172.
- Gross B, Tsai G, Towne M, … VanNoy GE. **Prenatal Syndromic Presentation of Novel Biallelic ARFGEF1 Variants Involves Congenital Skeletal Defects, Growth Restriction, and Brain Anomalies.** *Prenat Diagn.* 2026 Dec;46(13):2170–2173. PMID **43024944**; DOI 10.1002/pd.70297 (title/abstract-level only).
- NCBI MedGen **C5575272** (DEDISB; MONDO:0859263; OMIM 619964; ARFGEF1 8q13.2). Reviewed 2026-12-24.

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 13 |
| Resolved | 12 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 0 |
| Quoted claims **not** found in source | 1 |
| References weighed for topical relevance | 12 |
| On topic | 8 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1002/pd.70297` (1 mention) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

- `PMID:35782386`: "given the clinical heterogeneity and low-penetrance mutations… the robustness of the gene–disease association requires additional evidence"
  - closest text in source: "However, given the clinical heterogeneity and low-penetrance mutations of ARFGEF1-related neurodevelopmental disorder, the robustness of the gene-disease association requires additional evidence"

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

- `OMIM:619964` (1 mention)

1 of 2 terms resolved to a current term; the rest could not be looked up either way.