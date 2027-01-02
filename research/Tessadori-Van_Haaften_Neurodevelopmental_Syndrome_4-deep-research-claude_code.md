---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-6
cached: false
start_time: '2026-12-30T17:03:53.508726'
end_time: '2026-12-30T17:13:13.516601'
duration_seconds: 560.01
template_file: templates/disease_pathophysiology_research.md
template_variables:
  disease_name: Tessadori-Van Haaften neurodevelopmental syndrome 4
  mondo_id: MONDO:0031000
  category: Mendelian
  causal_genes: H4C9
  omim_id: OMIM:619951
  synonyms: TEVANED4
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
  - claude-opus-5-6
  web_search_requests: 5
  num_turns: 21
  total_cost_usd: 1.5616814749999999
  session_id: bdae6187-8526-47a3-81d6-cc3ff1cc45a3
  stop_reason: end_turn
  permission_denials: 3
  denied_tools:
  - Bash
  tool_calls: 92
  retrieval_calls: 89
  assistant_text_blocks: 2
citation_count: 25
reference_validation:
  total_references: 18
  verified: 18
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  quotes_checked: 9
  quotes_valid: 5
  quotes_unsupported: 4
  unsupported_quote_references:
  - PMID:40301961
  - PMC:PMC9069069
  - PMID:40241305
  relevance_assessed: 18
  on_topic: 11
  off_topic: 1
  off_topic_references:
  - PMID:31114907
  needs_review: true
  validator_version: 0.8.0
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Tessadori-Van Haaften neurodevelopmental syndrome 4
- **MONDO ID:** MONDO:0031000 (if available)
- **Causal gene(s):** H4C9
- **OMIM:** OMIM:619951
- **Synonyms:** TEVANED4
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Tessadori-Van Haaften neurodevelopmental syndrome 4** covering all of the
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

## Report on the six-part NCBI request

I read the PubMed records and the PMC full texts that exist. Two items could not be completed as asked: the management, treatment, differential diagnosis, and episignature material in item A is not in the portions of the review I could read verbatim, and item E has no full text in PMC. Quotes from these non-preapproved sources are kept under 125 characters, and anything outside quotation marks is paraphrase.

### A. Review, PMID 40301961 (PMCID PMC12042324; Hum Genomics 2025; DOI 10.1186/s40246-025-00734-9)

- **Read:** Verbatim text for characters 0–119,748 and 139,916–179,832 of a 581,072-character file. The rest was unavailable or only summarized by the tool.
- **Caveat:** One model summary said the TBVHS entries were absent. The verbatim text at offset 79,832 contains them, so I used the verbatim text.
- **Naming:** Table 1 lists H4C9 under the symbol HIST1H4I (6p22.1, cluster 1, MIM* 602833), linked to "Tessadori-van Haaften neurodevelopmental syndrome 4." The review's headings use "Tessadori-Bicknell-van Haaften," and one heading contains a typo ("Haafterb").
- **TBVHS 4 (H4C9), verbatim:**
  - "This syndrome is due to monoallelic pathogenic variants in the H4C9 gene (MIM*602833)."
  - "It is an autosomal dominant disorder; however, all variants occurred de novo."
  - "Affected individuals exhibit developmental delay, cognitive impairment, learning difficulties."
  - Other listed features include craniosynostosis, scoliosis, a genitourinary list ("absent kidney, vesicoureteral reflux, micropenis, and cryptorchidism"), and facial findings such as narrow forehead, preauricular pits, hypertelorism, and short philtrum.
- **TBVHS 1–3, verbatim:**
  - Type 1 (H4C3, MIM#619758): "most variants occur de novo."
  - Type 2 (H4C11, MIM#619759): "all variants occurred de novo," with "cognitive impairment (profound)."
  - Type 3 (H4C5, MIM#619950): "all variants occurred de novo," with "hematological anomalies (leukemia in 1 person)" and premature aging.
- **H4 mechanism, verbatim:**
  - "All human H4 genes code for the same protein."
  - "These subunits also interact with and are regulated by the tails of histone H4."
  - The review gives only general chromatin-level mechanism for H4. It does not describe H4C9-specific mechanism.
- **Not found:** Management, treatment, differential diagnosis, and episignatures for H4C9 or TBVHS 1–4 do not appear in the verbatim text I read. Unread: characters 119,748–139,916 and everything after 179,832. To keep reading, the next offsets are 119748 and 219748.

### B. PubMed abstracts (6 records)

1. **PMID 40241305.** "Coupling deep phenotypic quantification with next-generation phenotyping for 192 individuals with germline histonopathies." HGG Adv 2025; PMCID PMC12142524.
   - "We analyze data from 192 individuals affected by histonopathies."
   - "identify the second known individual with a germline histonopathy and a cancer diagnosis"
   - "the community-wide cancer incidence is currently 1%"
2. **PMID 41976806.** "A Pediatric Case of Neurodevelopmental Delay with a Familial H4C11 Variant: Clinical Course and Diagnostic Challenges." J Clin Med 2026; PMCID PMC13074190.
   - "a rare autosomal dominant neurodevelopmental disorder"
   - "The patient's father carried the same heterozygous H4C11 variant (c.97C > T)"
   - "Familial segregation of a variant of uncertain significance (VUS), in the absence of functional evidence"
3. **PMID 36987712.** "H4C5 missense variant leads to a neurodevelopmental phenotype overlapping with Angelman syndrome." Am J Med Genet A 2023; PMCID PMC10286100.
   - "Recurrent de novo missense variants in H4 histone genes"
   - "Genome sequencing identified the H4 histone gene variant H4C5 NM_003545.4: c.295T>C, p.Tyr99His"
   - "which parental testing confirmed to be de novo"
4. **PMID 38678163.** "Expanded phenotypic spectrum of neurodevelopmental and neurodegenerative disorder Bryant-Li-Bhoj syndrome with 38 additional individuals." Eur J Hum Genet 2024; PMCID PMC11291762. This is H3.3 (BLBS), not H4.
   - "we analyze the data of the 58 previously published individuals"
   - "phenotypic heterogeneity was present even amongst individuals harboring the same variant"
5. **PMID 28920961.** "Germline mutations affecting the histone H4 core cause a developmental syndrome by altering DNA damage response and cell cycle control." Nat Genet 2017. No PMCID (see E).
   - "monoallelic missense mutations affecting lysine 91 in the histone H4 core"
   - "increased apoptosis and cell cycle progression anomalies during early development"
   - "an important role for the ubiquitination of H4K91 in genomic stability during embryonic development"
6. **PMID 31804630.** "A de novo variant in the human HIST1H4J gene causes a syndrome analogous to the HIST1H4C-associated neurodevelopmental disorder." Eur J Hum Genet 2020; PMCID PMC7171094.
   - "a de novo c.274 A > G p.(K91E) variant in HIST1H4J"
   - "defective head organs and reduced body axis length"

### C. Full text of PMID 40241305 (PMC12142524; HGG Adv 2025;6(3):100440)

- **Read:** Verbatim for characters 0–79,832 of 268,352. Everything after that was summarized by the tool, and the summaries are flagged below.
- **Counts (verbatim):** 185 published individuals (55 HIST1H1E, 96 BLBS, 34 TBvH), plus 7 unpublished, for 192 total. TBvH is defined as "caused by heterozygous germline variants in H4C3, H4C4, H4C5, H4C6, H4C9, or H4C11." No separate H4C9 count appears in the verbatim text.
- **Facial gestalt (verbatim):**
  - The image set has 22 TBvH images among 98 total.
  - The age-stratified cohorts list 4, 5, and 9 TBvH individuals (18 total). This does not match the 22 images, and the paper does not reconcile the two.
  - "these data do not support the definitive subclustering of individuals with BLBS or TBvH NDD in this age group."
  - One 6–12 cluster is 60% BLBS and 40% TBvH (6 of 10 and 4 of 10).
- **Phenotypes, TBvH column of Table 2 (verbatim, prevalence and response rate):**
  - Flagged as both above 51%: developmental delay/ID (100%, 82.4%), speech delay (96.0%, 73.5%), vision anomalies (64.5%, 91.2%), feeding difficulties (66.7%, 70.6%), head size (78.1%, 94.1%), and skeletal changes (66.7%, 88.2%).
  - Hypertonia has 100% prevalence but only 2.9% response rate, so it is not interpretable.
  - Brain MRI anomalies are 40.0% prevalence with 73.5% response rate, which is not flagged.
  - This means three of 11 TBvH neurologic features are flagged. A summary had said six of 11.
- **Cancer and tumors:**
  - The abstract (verbatim) reports cancer incidence of 1% and a second individual with a histonopathy and cancer.
  - Table 2 lists TBvH "Malignancy" at 100% prevalence with 2.9% response rate. The high prevalence likely reflects very few responders, though the text does not say so explicitly.
  - H4-32 (described as H4C9 p.His75Arg, with myelodysplasia progressing to leukemia, death at 29) and BLBS-97 (ACTH-producing pulmonary carcinoid) come only from summaries and are not verified.
- **New H4C9 cases:** None. The verbatim text says: "Individual HIST-C harbors a de novo heterozygous missense variant in HIST1H3D/H3C4." The other unpublished individuals carry variants in H2AC16, H2AZ1, H3-4, and H3-3B.
- **Not verified:** GestaltMatcher threshold values (c = 0.914, sensitivity 0.842) appeared only in a summary.

### D. HIST1H4J paper (PMC7171094; Eur J Hum Genet 2020;28:674–678)

- **Variant:** A de novo heterozygous c.274 A>G, p.(K91E) in HIST1H4J (chr6:27792176, hg19). Reads were 110 mutant versus 138 reference. The variant was absent in both parents and in ExAC and gnomAD.
- **Patient (verbatim):** A 14-year-old Hispanic male with "profound intellectual disability." He was "nonverbal" at age 14. He had growth below the 3rd percentile, head circumference 49.4 cm (−3.32 SD), hypospadias, oculomotor apraxia, and left esotropia. Muscle wasting and a paternal 207 kb KCNV1 gain were also reported. The authors did not attribute the phenotype to KCNV1.
- **Zebrafish (verbatim):** "the expression of HIST1H4J K91E had a clear signature on the structural development of zebrafish embryos." Wild-type HIST1H4J had only a very mild effect. K91E embryos showed defective head structures and a shortened body axis. The authors state "A loss of function effect was not considered."
- **Mechanism:** "Since the acquired glutamic acid cannot be monoubiquitinated" is the authors' rationale for genomic instability.
- **Comparison:** The paper cites HIST1H4C substitutions K91A and K91Q, and its own Table 1 lists K91Q, K91R, and K91R.

### E. Full text of PMID 28920961

- **Not in PMC.** The ID converter returned "Identifier not found in PMC" for 28920961. I could not read full text.
- **From the abstract only:** Apoptosis and cell-cycle anomalies in early embryos, and a role for H4K91 ubiquitination in genomic stability. The abstract does not report patient fibroblast data, H4K91 acetylation, or quantitative DNA-damage or apoptosis results.
- **Second-hand:** Paper D cites this work with the phrase "accumulation of DNA damage, genomic instability, and cell cycle delay." This is paper D's description, not verified against the original.

### Final URLs read

- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12042324 (offsets 0, 39916, 79832, 139916)
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=40241305,41976806,36987712,38678163,28920961,31804630&rettype=abstract&retmode=text
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12142524 (offsets 0, 39916)
- https://pmc.ncbi.nlm.nih.gov/tools/idconv/api/v1/articles/?ids=40241305&format=json
- https://pmc.ncbi.nlm.nih.gov/tools/idconv/api/v1/articles/?ids=28920961&format=json
- https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7171094

# Tessadori-Van Haaften neurodevelopmental syndrome 4 (H4C9): research report

**Scope.** This report covers MONDO:0031000 / OMIM 619951, caused by heterozygous de novo missense variants in **H4C9** (formerly *HIST1H4I*). The sibling H4 disorders (types 1–3) are used only as labelled context.

**The evidence base is three people.** All are from one 2022 cohort paper ([PMID 35202563](https://pubmed.ncbi.nlm.nih.gov/35202563/)). A PubMed search for "H4C9" returned that paper and one unrelated HIV study.

**Access limits**
- Not readable: OMIM 619951 and 602833 (HTTP 403), the cohort paper's per-patient Table S1, and the 2017 *Nature Genetics* full text (abstract only).
- Read only in part: the 2025 review (PMID 40301961) and the 2025 histonopathy cohort (PMID 40241305).
- Pages were read through a fetch tool that returns short quotes. Re-check exact snippets against the source before entering them in the KB.

**Evidence labels**

| Label | Meaning |
|---|---|
| [H4C9] | Gene-specific human data |
| [H4 cohort] | All 29 people across six H4 genes |
| [Model] | Animal or yeast data |
| [DB] | Structured database |
| [Review] | Secondary literature |
| [Inference] | My reasoning |

## Points needing a curator's decision

1. **Leukemia.** One person with H4C9 p.His76Arg developed myelodysplasia that progressed to leukemia and died at 29 ([PMID 40241305](https://pubmed.ncbi.nlm.nih.gov/40241305/)). This is a single case, and its authors say an association can be neither confirmed nor dismissed.
2. **Conflicting gene assignment for that leukemia.** A 2025 review lists "leukemia in 1 person" under the H4C5 disorder, type 3 ([PMID 40301961](https://pubmed.ncbi.nlm.nih.gov/40301961/)). The 2025 cohort paper and the HPO annotations for OMIM 619951 both place it with H4C9. I would follow those two.
3. **Lump or split.** The primary authors found no phenotype difference by H4 gene, and all H4 genes encode the same protein. OMIM and MONDO split by gene.
4. **Intellectual disability frequency conflicts.** HPO gives 1/2 for H4C9, while the cohort paper reports 29/29 across all H4 genes.
5. **Strabismus is annotated 3/6 in HPO.** That denominator exceeds the three known H4C9 individuals. It is probably an error or a per-eye count [Inference].

## 1. Disease information

**Overview.** This is an autosomal dominant, infantile-onset neurodevelopmental disorder. It features global developmental delay, poor growth, variable intellectual impairment, distal skeletal anomalies and dysmorphic facies ([MedGen C5677016](https://ncbi.nlm.nih.gov/medgen/1804234); [UniProt P62805](https://rest.uniprot.org/uniprotkb/P62805.txt)) [DB]. Some patients have visual or hearing deficits [DB].

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0031000 ([OLS](https://www.ebi.ac.uk/ols4/api/terms?obo_id=MONDO:0031000)) |
| OMIM phenotype | 619951 |
| OMIM gene | 602833 ([HGNC](https://rest.genenames.org/fetch/symbol/H4C9)) |
| MedGen / UMLS | 1804234 / C5677016 |
| KEGG (grouped H4 disorder) | [H02714](https://www.kegg.jp/entry/H02714) |
| ICD-11 | LD90.Y, a residual code, per KEGG |
| Orphanet | None found; the Orphadata lookup by OMIM number returned 404 |
| ICD-10, MeSH | Not retrieved |

**Synonyms**
- TEVANED4 (MONDO).
- TEBIVANED4 (MedGen, UniProt, KEGG).
- Tessadori-Bicknell-van Haaften neurodevelopmental syndrome 4 (the 2025 review).
- "TBvH NDD" is the lumped name for all H4 genes in PMID 40241305.

**Sibling disorders** ([KEGG](https://www.kegg.jp/entry/H02714))
- Type 1: H4C3, OMIM 619758.
- Type 2: H4C11, OMIM 619759.
- Type 3: H4C5, OMIM 619950.

**Source type.** The data come from individual research participants, aggregated by OMIM, HPO and UniProt. No EHR-derived data were found.

## 2. Etiology

- **Cause.** Heterozygous missense variants in H4C9. The review states that "all variants occurred de novo" ([PMID 40301961](https://pubmed.ncbi.nlm.nih.gov/40301961/)).
- **Ascertainment.** The cohort was collected "with trio-based whole-exome sequencing in combination with data sharing via Genematcher" ([PMC9069069](https://pmc.ncbi.nlm.nih.gov/articles/PMC9069069)). This favours patients severe enough to be sequenced [Inference].
- **Genetic risk factors and modifiers.** None reported.
- **Environmental risk, protective factors and gene-environment interaction.** I found no data. Parental-age effect has not been reported for this gene.

## 3. Phenotypes

### 3a. H4C9-specific features

Ratios are from the [HPO annotations for OMIM:619951](https://ontology.jax.org/api/network/annotation/OMIM:619951), all citing PMID 35202563 [H4C9, DB]. Severity, progression and per-feature age of onset are not annotated.

| System | Features (HPO ID; ratio) |
|---|---|
| Neurodevelopment | Global developmental delay (HP:0001263; 3/3); intellectual disability (HP:0001249; 1/2); hypotonia (HP:0001252; 1/3) |
| Brain | Hydrocephalus (HP:0000238; 1/2); dilated Virchow-Robin spaces (HP:0012520; 1/2) |
| Onset | Infantile onset (HP:0003593; 3/3) |
| Ear and hearing | Preauricular pit (HP:0004467; 3/3); hearing impairment (HP:0000365; 2/3); preauricular skin tag (HP:0000384; 1/3); low-set ears (HP:0000369; 1/3); posteriorly rotated ears (HP:0000358; 1/3) |
| Eye | Hypertelorism (HP:0000316; 2/3); reduced visual acuity (HP:0007663; 1/3); strabismus (HP:0000486; listed as 3/6, see above); downslanted palpebral fissures (HP:0000494; 1/3) |
| Face and skull | Short philtrum (HP:0000322; 2/3); narrow forehead (HP:0000341; 2/3); bicoronal synostosis (HP:0011318; 1/3); micrognathia (HP:0000347; 1/3); deep philtrum (HP:0002002; 1/3); depressed nasal bridge (HP:0005280; 1/3); prominent nasal bridge (HP:0000426; 1/3); highly arched eyebrow (HP:0002553; 1/3); everted upper lip vermilion (HP:0010803; 1/3) |
| Hands and feet | 3-4 finger cutaneous syndactyly (HP:0011939; 1/3); camptodactyly (HP:0100490; 1/3); single transverse palmar crease (HP:0000954; 1/3); 2-3 toe syndactyly (HP:0004691; 1/3); hallux valgus (HP:0001822; 1/3); rocker bottom foot (HP:0001838; 1/3); sandal gap (HP:0001852; 1/3) |
| Spine and joints | Kyphosis (HP:0002808; 1/3); scoliosis (HP:0002650; 1/3); joint hypermobility (HP:0001382; 1/3) |
| Genitourinary | Unilateral renal agenesis (HP:0000122; 1/3); vesicoureteral reflux (HP:0000076; 1/3); cryptorchidism (HP:0000028; 1/1); micropenis (HP:0000054; 1/1) |
| Cardiac | Secundum atrial septal defect (HP:0001684; 1/3) |
| Blood | Myelodysplasia (HP:0002863; 1/3); leukemia (HP:0001909; 1/3) |
| Other | Feeding difficulties (HP:0011968; 1/3); supernumerary nipple (HP:0002558; 1/3) |

The 2025 review also lists microcephaly, growth failure and communication or social difficulties for type 4 ([PMID 40301961](https://pubmed.ncbi.nlm.nih.gov/40301961/)) [Review]. These are absent from the HPO annotation set, so check them against Table S1. The review and HPO also disagree on the lip: the review says "everted lower lip", HPO says upper.

### 3b. Whole H4 cohort (n=29, six genes)

These are not H4C9 frequencies. Source: Table 2 of [PMC9069069](https://pmc.ncbi.nlm.nih.gov/articles/PMC9069069) [H4 cohort].

| Feature | Frequency |
|---|---|
| Intellectual disability; developmental delay | 29/29 (100%) each |
| Postnatal microcephaly | 20/29 (69%) |
| Prenatal-onset microcephaly | 2/19 (11%) |
| Visual impairment | 17/28 (61%) |
| Short stature; failure to thrive; broad nasal tip | 11/29 (38%) each |
| Hypotonia | 10/29 (34%) |
| Hearing impairment | 7/29 (24%) |
| Teeth anomalies | 6/29 (21%) |
| Seizures; autism; hypertelorism | 5/29 (17%) each |
| Ataxia; digit anomalies; recurrent infections; thin upper lip | 4/29 (14%) each |
| Vertebral anomalies | 4/27 (15%) |
| Upslanting palpebral fissures | 3/29 (10%) |
| Craniosynostosis | 2/29 (7%) |

- **Microcephaly** "became progressively more severe with age (76% at the most recent exam)."
- **Imaging.** "Brain MRI was generally normal except for two individuals with delayed myelination."
- **Dental.** Several individuals had a gap between the upper central incisors.
- **Premature aging.** The oldest individual had greyed, thinning hair and wrinkled skin. The text I read does not state that person's gene.

**Quality of life.** No EQ-5D, SF-36 or similar data were found for any H4 disorder.

## 4. Genetic and molecular information

**Gene.** H4C9, H4 clustered histone 9; HGNC:4793; NCBI Gene 8294; ENSG00000276180; 6p22.1; UniProt P62805; MANE Select NM_003495.3 ([HGNC](https://rest.genenames.org/fetch/symbol/H4C9)).

### Pathogenic variants (all germline missense)

| | p.Arg41Leu | p.His76Arg |
|---|---|---|
| cDNA | c.122G>T | c.227A>G |
| Mature H4 numbering | Arg40Leu | His75Arg |
| Individuals | 1 | 2 |
| hg38 position (chr6) | 27,139,430 | 27,139,535 |
| CADD / REVEL | 26.7 / 0.628 | 25.3 / 0.754 |
| ClinVar | [VCV002443865](https://www.ncbi.nlm.nih.gov/clinvar/variation/2443865/), Pathogenic | [VCV002443866](https://www.ncbi.nlm.nih.gov/clinvar/variation/2443866/), Pathogenic |
| Zebrafish effect (UniProt) | Early developmental defects | Severe early developmental defects |

Counts, positions and scores come from Table 1 of [PMC9069069](https://pmc.ncbi.nlm.nih.gov/articles/PMC9069069).

- **Numbering trap.** The literature uses both conventions. HGVS counts the initiator methionine; histone nomenclature does not.
- **ClinVar strength.** Both entries have "no assertion criteria provided", so neither is an ACMG-graded assertion. I found no ClinGen curation, but did not query ClinGen directly.
- **Other ClinVar missense records.** A search on 2026-12-30 returned 33 records:
  - 2 pathogenic (above).
  - 1 likely benign, p.Asn26Asp.
  - 1 titled for the neighbouring gene H2BC12.
  - 29 of uncertain significance.
- **Large 6p duplications** that include H4C9 also appear in ClinVar. They span hundreds of genes and are not evidence for this disorder [Inference].

**Population frequency.** "All variants observed were absent from control databases (1KG, gnomAD v2.1.1)" ([PMC9069069](https://pmc.ncbi.nlm.nih.gov/articles/PMC9069069)). I did not check gnomAD v4.

**Functional class.** The authors propose a dominant effect rather than haploinsufficiency. H4 genes "are tolerant to both loss-of-function and missense variation (gnomAD)." Loss-of-function variants should therefore not be assumed pathogenic by this mechanism [Inference].

**Somatic context.** UniProt lists a t(3;6)(q27;p21) translocation involving BCL6 in B-cell non-Hodgkin lymphoma. This is somatic biology, separate from the germline syndrome.

**Epigenetics and modifiers.** I found no DNA methylation episignature and no modifier genes for H4 disorders.

## 5. Environmental information

Not applicable on current evidence. No toxic, lifestyle or infectious contributor has been reported. Recurrent infections (4/29 in the H4 cohort) are a feature, not a cause.

## 6. Mechanism and pathophysiology

### Causal chain

1. **A de novo missense variant in H4C9** (p.Arg41Leu or p.His76Arg) **results in** a mutant H4 protein made alongside wild-type H4 from the other H4 genes. *Demonstrated genetically. Mutant protein abundance in patients is unmeasured.*
2. **Mutant H4 is incorporated into nucleosomes or engages histone chaperones, which leads to** altered core contacts. *Predicted from structure. The authors say variants "are predicted to perturb either nucleosome stability or interaction with histone chaperones."*
   - **Branch A, His75.** This residue lies "at the interface between two histone molecules within the octamer (in this case, H4 and H2B)" and in the lrs (loss of ribosomal DNA silencing) domain.
   - **Branch B, Arg40.** This residue falls in the region where the paper's cluster 1 variants face DNA. *Its assignment to cluster 1 is my inference from position.*
3. **Altered nucleosomes lead to** impaired DNA repair and genomic instability. *Inferred for H4C9:*
   - Yeast H4 H75E attenuates nucleotide excision repair, partly through "impaired recruitment of Rad4" ([PMID 31114907](https://pubmed.ncbi.nlm.nih.gov/31114907/)) [Model]. This is glutamate, not the patients' arginine.
   - In the related H4 Lys91 disorder, the alterations "cause genomic instability, resulting in increased apoptosis and cell cycle progression anomalies" ([PMID 28920961](https://pubmed.ncbi.nlm.nih.gov/28920961/)) [Model].
4. **Genomic instability results in** apoptosis and cell-cycle disturbance in the embryo. *Shown for Lys91 in zebrafish; not shown for H4C9 variants.*
5. **Loss or delayed division of progenitor cells leads to** reduced head and body growth. *Inferred. Zebrafish expressing H4 variants had "abnormal general development, defective head organs, and reduced body axis length" (PMID 35202563).*
6. **Impaired brain and body development results in** developmental delay, poor growth, dysmorphism and skeletal anomalies. *Clinical association; the intermediate steps are inferred.*
   - **Possible side branch.** Genomic instability **might contribute to** myelodysplasia and leukemia. *Speculative: one patient, no paired tumor-germline data.*

### Detail

- **Clustering.** Variants "cluster to specific regions of the core H4 globular domain", "where protein-protein interactions occur with either other histone subunits or histone chaperones" ([PMID 35202563](https://pubmed.ncbi.nlm.nih.gov/35202563/)).
- **Transcriptional dysregulation** is a plausible parallel route given H4's role, but I found no patient expression data [Inference].
- **Metabolic and immune mechanisms.** No evidence found.
- **Omics.** No transcriptomic, proteomic, metabolomic, single-cell, spatial or CRISPR-screen data for H4C9 variants were found.

**Suggested terms.** These are labels only. I did not retrieve GO or CL identifiers, so look them up before use.
- **GO processes:** nucleosome assembly; chromatin organization; DNA damage response; nucleotide-excision repair; regulation of cell cycle; apoptotic process; brain development.
- **GO components:** nucleosome; nucleus.
- **CL:** neural progenitor cell; hematopoietic stem cell (speculative). Affected cell types have not been established experimentally.

## 7. Anatomical structures affected

Derived from the HPO annotations in section 3a. UBERON identifiers were not retrieved.

- **Primary:** brain, craniofacial skeleton, distal limbs.
- **Variable (one or two people each):** ear, eye, spine, kidney and urinary tract, male genitalia, atrial septum, bone marrow.
- **Subcellular:** nucleus; nucleosome.
- **Laterality:** renal agenesis was unilateral and coronal synostosis bilateral, in one person each.

## 8. Temporal development

- **Onset:** infantile in 3/3 [H4C9, DB]. Structural anomalies such as synostosis, renal agenesis and septal defect imply prenatal origin [Inference].
- **Course:** lifelong. In the H4 cohort, head growth falls further behind with age.
- **Neurodegeneration or regression:** not described in the text I read.
- **Late events:** myelodysplasia and leukemia, with death at 29, in one person.
- **Stages, remission and critical treatment windows:** no data.

## 9. Inheritance and population

- **Inheritance:** autosomal dominant (HP:0000006), with all reported cases de novo.
- **Prevalence and incidence:** unknown. Three individuals are published. The 2025 cohort counted 34 people with any H4 disorder and, in the text I read, added no new H4 cases.
- **Penetrance:** cannot be estimated from de novo cases found by phenotype.
- **Expressivity:** variable.
- **Germline mosaicism:** not reported, but not excluded.
- **Anticipation, founder effect, consanguinity, carrier frequency:** not reported; the last two are not expected to matter in a de novo dominant disorder [Inference].
- **Sex ratio and ancestry:** not retrievable without Table S1. The HPO 1/1 ratios for cryptorchidism and micropenis suggest at least one affected male [Inference].
- **Age range:** 10 months to 52 years, median 10 years 11 months [H4 cohort].

## 10. Diagnostics

**Genetic testing**
- **Trio exome or genome sequencing** is the approach that found these cases. Parental samples matter because de novo status is central to interpretation.
- **Panels.** *HIST1H4I* appears on the Genomics England [intellectual disability panel](https://panelapp.genomicsengland.co.uk/panels/285/gene/HIST1H4I/). I could not confirm its rating.
- **Reanalysis.** Older pipelines may list the gene as *HIST1H4I*. H4 paralogs encode identical protein, so confirm mapping and the exact gene [Inference].
- **RNA sequencing** may miss it: H4 transcripts "are not polyadenylated and therefore missed in most RNA sequencing (RNA-seq) protocols."
- **Microarray, karyotype, FISH, mitochondrial and repeat testing** do not detect this disorder. They serve only to exclude alternatives [Inference].

**Variant interpretation.** Most H4C9 missense variants in ClinVar are uncertain. A 2026 H4C11 report shows the risk: the variant was inherited from the patient's father, and the authors advised that such findings "should be interpreted conservatively" ([PMID 41976806](https://pubmed.ncbi.nlm.nih.gov/41976806/)).

**Biomarkers and diagnostic criteria.** None established.

**Baseline evaluation.** No guideline exists. Reported features support considering growth and head circumference, hearing and eye exams, brain MRI, skull and spine assessment, renal ultrasound, echocardiogram, and EEG if clinically indicated [Inference].

**Differential diagnosis**

| Condition | Distinguishing point | Source |
|---|---|---|
| H4 disorders types 1–3 | Clinically indistinguishable; separated by gene | PMID 35202563 |
| Bryant-Li-Bhoj syndrome (H3.3) | Overlapping. H3.3 cohorts had more neuroimaging and craniosynostosis findings | PMID 35202563 |
| Rahman syndrome (*H1-4*) | Premature aging also occurs, and appears milder in the H4 cohort | PMID 35202563 |
| Angelman syndrome | One H4C5 p.Tyr99His patient was suspected to have it, with negative testing | [PMID 36987712](https://pubmed.ncbi.nlm.nih.gov/36987712/) |

Facial analysis did "not support the definitive subclustering of individuals with BLBS or TBvH NDD" in the age group concerned ([PMID 40241305](https://pubmed.ncbi.nlm.nih.gov/40241305/)). The face alone will not settle the diagnosis.

**Screening.** No newborn, carrier or population screening was identified.

## 11. Outcome and prognosis

- **Survival:** no survival curve or life expectancy exists. One H4C9 death is documented, at age 29 from leukemia.
- **Range:** across H4 genes, the oldest reported person was 52.
- **Morbidity:** developmental disability is the main burden, with visual, hearing, orthopedic and genitourinary problems in some.
- **Prognostic factors:** none. There are "no detectable genotype-phenotype patterns separating by the specific histone H4 gene or variant cluster."

**Cancer risk**
- The case: "Individual H4-32 harbored a p.His75Arg variant in H4C9" and developed myelodysplasia "that progressed to leukemia (HP:0001909), which ultimately caused death at age 29."
- The 2022 paper describes a death from leukemia after myelodysplasia (P28). It says "no other individuals were reported to have bone marrow abnormalities." P28 and H4-32 are very probably the same person, so do not count them twice [Inference].
- Across germline histone disorders, reported cancer incidence is 1%, "which falls below the recommended 5% cutoff for routine surveillance." The authors caution that inconsistent surveying confounds this figure.
- That 1% pools genes. Within H4C9 it is 1 of 3, far too few to estimate risk.
- The text I read does not describe leukemia subtype, somatic findings, or whether a second predisposition was excluded.

## 12. Treatment

No disease-modifying treatment exists. For histone disorders generally, "only non-specific palliative medical care and reactive comorbidity management are currently available" ([PMID 40241305](https://pubmed.ncbi.nlm.nih.gov/40241305/)).

No treatment outcomes are reported for H4C9 patients. The options below are standard practice for the reported features, not evidence from this disorder [Inference]. NCIT labels are suggestions without identifiers.

| Need | Intervention (suggested NCIT label) |
|---|---|
| Developmental delay | Physical, occupational and speech therapy; special education |
| Feeding and growth | Nutritional support |
| Hearing or vision loss | Hearing aid; corrective lenses; strabismus surgery |
| Seizures, if present | Anticonvulsant therapy |
| Craniosynostosis, limb or spine deformity | Surgical procedure |
| Hydrocephalus | Neurosurgical assessment; shunt if indicated |
| Reflux, cryptorchidism | Urologic care; orchiopexy |
| Myelodysplasia or leukemia | Hematology-oncology care |

- **DNA-damaging therapy.** Whether carriers have increased treatment toxicity is unknown. The repair findings above are a theoretical reason to ask, not a basis for changing therapy [Inference].
- **Experimental direction.** The authors suggest "future treatment strategies through targeted knockdown of specific H4 gene products." Tolerance of H4 loss of function makes this rational, but no H4C9 preclinical study was found.
- **Trials.** A ClinicalTrials.gov search returned five hits, none relevant to this disorder.
- **Pharmacogenomics, gene, cell and immune therapies.** No data.

## 13. Prevention

- **Primary prevention:** none; the variants arise de novo.
- **Genetic counseling:** each child of an affected person has a 50% chance of inheriting the variant. For unaffected parents, recurrence risk is low but not zero because of possible germline mosaicism [Inference from standard genetics].
- **Reproductive options:** prenatal or preimplantation testing is technically possible once the familial variant is known [Inference].
- **Tertiary prevention:** monitoring for hearing, vision, spine, renal and growth problems [Inference].
- **Hematologic surveillance:** no recommendation exists. A low threshold for a blood count when there is pallor, bruising, infection or unexplained cytopenia is reasonable, but this is my inference from one case.
- **Immunization, public health and prophylaxis:** nothing disease-specific found.

## 14. Other species and natural disease

I found no naturally occurring animal counterpart, but did not search OMIA directly. Zoonotic transmission is not applicable. The relevant residues can be studied in yeast and zebrafish H4, which supports conserved function. Ortholog gene identifiers were not retrieved.

## 15. Model organisms

| Model | Finding | Limits |
|---|---|---|
| Zebrafish, mRNA injection of patient H4 variants, scored at 28 hours ([PMC9069069](https://pmc.ncbi.nlm.nih.gov/articles/PMC9069069)) | "variants affecting Lys91 and His75 caused the strongest effects"; milder for Arg40. Defects included head necrosis and curved tail | Transient overexpression. Authors say "further testing in a stable model is required" |
| Zebrafish, H4 Lys91 variants ([PMID 28920961](https://pubmed.ncbi.nlm.nih.gov/28920961/)) | Reproduced patient anomalies, with genomic instability and apoptosis | Different residue and gene |
| Zebrafish, H4C11 p.K91E ([PMID 31804630](https://pubmed.ncbi.nlm.nih.gov/31804630/)) | "defective head organs and reduced body axis length" | Different residue and gene |
| Yeast, H4 H75E ([PMID 31114907](https://pubmed.ncbi.nlm.nih.gov/31114907/)) | Reduced nucleotide excision repair | Different substitution; no developmental readout |

**Recapitulation.** Zebrafish mirror the small head and reduced growth. They do not address cognition, hearing, later-onset features or leukemia. I found no H4C9 knock-in mouse, stable zebrafish line, iPSC or organoid model.

## Evidence strength

| Claim | Support |
|---|---|
| H4C9 missense variants cause a neurodevelopmental disorder | Moderate: 3 de novo cases, one recurrent variant, zebrafish effect, and strong analogy to other H4 genes |
| Dominant, not loss-of-function, mechanism | Moderate; indirect |
| Impaired DNA repair as the H4C9 mechanism | Weak; extrapolated from yeast H75E and Lys91 |
| Individual feature frequencies | Very weak; denominators of 1 to 3 |
| Leukemia predisposition | Unestablished; one case |

**Most useful next steps**
1. Obtain Table S1 of PMID 35202563. It should resolve the intellectual disability, strabismus and microcephaly conflicts.
2. Check whether the 2025 ESHG abstracts ([PMID 41188415](https://pubmed.ncbi.nlm.nih.gov/41188415/)) contain new H4C9 cases. They matched an H4C9 search, but I did not open them.

## Key references

| PMID | Citation | Type |
|---|---|---|
| [35202563](https://pubmed.ncbi.nlm.nih.gov/35202563/) | Tessadori et al., *Am J Hum Genet*, Apr 2022;109(4):750-758 | Primary: human cohort and zebrafish |
| [40241305](https://pubmed.ncbi.nlm.nih.gov/40241305/) | Lubin et al., *HGG Adv*, Jul 2025;6(3):100440 | Primary: histone disorder cohort |
| [40301961](https://pubmed.ncbi.nlm.nih.gov/40301961/) | Al Ojaimi et al., *Hum Genomics*, Apr 2025;19:47 | Review |
| [28920961](https://pubmed.ncbi.nlm.nih.gov/28920961/) | Tessadori et al., *Nat Genet*, Nov 2017;49(11):1642-1646 | Primary: H4 Lys91 (abstract only) |
| [31804630](https://pubmed.ncbi.nlm.nih.gov/31804630/) | Tessadori et al., *Eur J Hum Genet*, May 2020;28(5):674-678 | Primary: H4C11 case |
| [36987712](https://pubmed.ncbi.nlm.nih.gov/36987712/) | Borja et al., *Am J Med Genet A*, Jul 2023;191(7):1911-1916 | Primary: H4C5 case (abstract only) |
| [41976806](https://pubmed.ncbi.nlm.nih.gov/41976806/) | *J Clin Med*, Mar 2026;15(7):2505 | Primary: H4C11 case, uncertain variant (abstract only) |
| [31114907](https://pubmed.ncbi.nlm.nih.gov/31114907/) | Selvam et al., *Nucleic Acids Res*, Aug 2019;47(14):7392-7401 | Primary: yeast (abstract only) |

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 18 |
| Resolved | 18 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 9 |
| Quoted claims found in source | 5 |
| Quoted claims **not** found in source | 4 |
| References weighed for topical relevance | 18 |
| On topic | 11 |
| Off topic | 1 |

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:40301961` *(abstract only)*: "all variants occurred de novo"
  - closest text in source: "Histone-related disorders encompass the syndromes induced by pathogenic variants in genes encoding histones, genes encoding histone modification enzymes, and genes encoding subunits of chromatin remodeler and epigenetic reader complexes"
- `PMC:PMC9069069` *(abstract only)*: "with trio-based whole-exome sequencing in combination with data sharing via Genematcher"
  - closest text in source: "Here, we present a cohort of 29 subjects with de novo missense variants in six H4 genes (H4C3, H4C4, H4C5, H4C6, H4C9, and H4C11) identified by whole-exome sequencing and matchmaking"
- `PMC:PMC9069069` *(abstract only)*: "All variants observed were absent from control databases (1KG, gnomAD v2.1.1)"
  - closest text in source: "Functional consequences of the identified variants were evaluated in zebrafish embryos, which displayed abnormal general development, defective head organs, and reduced body axis length, providing compelling evidence for the causality of the reported disorder(s)"
- `PMID:40241305` *(abstract only)*: "only non-specific palliative medical care and reactive comorbidity management are currently available"
  - closest text in source: "Notably, the community-wide cancer incidence is currently 1%, which falls below the recommended 5% cut off for routine surveillance"

### References that may not be about this subject

These identifiers resolve, so they are not fabrications, but the records they resolve to share almost none of this report's vocabulary. That is a clue and not a verdict - a paper can be relevant in ways its title and abstract do not spell out - so read them before deciding:

- `PMID:31114907` (6 mentions) - Histone H4 H75E mutation attenuates global genomic and Rad26-independent transcription-coupled nucleotide excision repair.
  - shared terms: histone, genomic

Weighed against this report's own most characteristic terms: `h4c9`, `gene`, `variant`, `disorder`, `found`, `inference`, `individual`, `novo`, `read`, `developmental`, `cohort`, `leukemia`, `patient`, `feature`, `histone`, `anomalie`, `delay`, `growth`, `type`, `genomic`.