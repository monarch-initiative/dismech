---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-30T20:26:25.740029'
end_time: '2026-12-30T20:34:45.742985'
duration_seconds: 500.0
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: NLRC4-Related Infantile Enterocolitis-Autoinflammatory Syndrome
  mondo_id: MONDO:0014472
  category: Mendelian
  causal_genes: NLRC4
  omim_id: OMIM:616050
  synonyms: Autoinflammation with Infantile Enterocolitis; NLRC4-related MAS; NLRC4-related
    autoinflammatory syndrome with MAS; NLRC4-related autoinflammatory syndrome with
    macrophage activation syndrome; NLRC4-related macrophage activation syndrome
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
  web_search_requests: 6
  num_turns: 18
  total_cost_usd: 1.278365715
  session_id: ee413d5d-f275-48a0-b94f-c44345d84ab5
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 122
  retrieval_calls: 120
  assistant_text_blocks: 3
citation_count: 10
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** NLRC4-Related Infantile Enterocolitis-Autoinflammatory Syndrome
- **MONDO ID:** MONDO:0014472 (if available)
- **Causal gene(s):** NLRC4
- **OMIM:** OMIM:616050
- **Synonyms:** Autoinflammation with Infantile Enterocolitis; NLRC4-related MAS; NLRC4-related autoinflammatory syndrome with MAS; NLRC4-related autoinflammatory syndrome with macrophage activation syndrome; NLRC4-related macrophage activation syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **NLRC4-Related Infantile Enterocolitis-Autoinflammatory Syndrome** covering all of the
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

I'm collecting abstracts for the key NLRC4 papers next, then I'll check ontology IDs.

Quotes below are copied from the two fetched outputs, with line breaks joined into single lines. The abstracts give no numeric IL-18 levels, so none are quoted.

**PMID 25217960** (Romberg N, Nat Genet 2014)
- "the disease is caused by a de novo gain-of-function mutation in NLRC4"
- "Mutant NLRC4 causes constitutive IL1FC production and macrophage cell death."

**PMID 25217959** (Canna SW, Nat Genet 2014)
- "a de novo missense mutation (c.1009A > T, encoding p.Thr337Ser)"
- "caused constitutive caspase-1 cleavage in cells transduced with mutant NLRC4"

**PMID 25385754** (Kitamura A, J Exp Med 2014)
- "We have identified a missense mutation in the NLRC4 gene in patients with FCAS."
- "Transgenic mice that expressed mutant Nlrc4 under the invariant chain promoter developed dermatitis and arthritis."

**PMID 27876626** (Canna SW, J Allergy Clin Immunol 2017)
- "a critically ill infant with severe, refractory NLRC4-MAS"
- "showed sustained response to treatment with experimental IL-18 inhibition."

**PMID 29326099** (Weiss ES, Blood 2018)
- "a dramatic correlation of MAS risk with chronic (sometimes lifelong) elevation of mature IL-18"
- "we observed inflammasome-dependent, chronic IL-18 elevation"

**PMID 28403691** (Liang J, Pediatr Dev Pathol 2017)
- "a former 28-week preterm infant with congenital anemia, ascites"
- "died at 2 months of age"
- "a novel mosaic heterozygous NLRC4 512 C> T (p.Ser171Phe) de novo mutation"

**PMID 27788288** (Kawasaki Y, Arthritis Rheumatol 2017)
- "revealed a novel heterozygous NLRC4 mutation, p.T177A (c.529A>G)"
- "in a mutant iPSC clone abrogated the pathogenic phenotype."

**PMID 29778503** (Moghaddas F, J Allergy Clin Immunol 2018)
- "We studied 2 unrelated patients with early-onset macrophage activation syndrome"
- "The p.W655C NLRC4 mutation caused increased ASC speck formation,"

**PMID 30319625** (Barsalou J, Front Immunol 2018)
- "rapamycin reduces both IL-1β and IL-18 secretion by the patient's phagocytic cells"
- "presenting with neonatal MAS efficiently treated with a combination of anakinra and rapamycin"

**PMID 34640385** (Bardet J, J Clin Med 2021)
- "we describe two new patients with NLRC4 mutations"
- "We identified two NLRC4 mutations, on exon 4"
- "Vasoplegic shock was only reported in patients with mutation in the NBD."

**PMID 34672126** (Ionescu D, Arthritis Rheumatol 2022)
- "We studied a 57-year-old woman who at the age of 47 years began to have"
- "an allele fraction (2-4%) compatible with gene mosaicism"

**PMID 35428651** (Wang J, Ann Rheum Dis 2022)
- "a somatic mutation in NLRC4 (p.His443Gln) with the highest mosaicism ratio in the patient's monocytes (5.69%)"
- "We reported a case of a late-onset autoinflammatory disease caused by a somatic NLRC4 mutation"

**PMID 34783940** (Steiner A, J Clin Immunol 2022)
- "A 60-year-old Brazilian female patient was evaluated"
- "identified a homozygous mutation in NLRC4 (A160T), inherited in a recessive fashion"
- "OR 2.546 (95% 1.778-3.644), P = 0.01305"

**PMID 38090573** (Eeckhout E, Front Immunol 2023)
- "NLRC4V341A expression in mice recapitulated increased circulating IL-18 levels as observed in AIFEC patients."
- "NLRC4V341A expression did not alter susceptibility to the NLRC4-activating gastrointestinal pathogens"

**PMID 40627075** (Diab F, J Clin Immunol 2025)
- "in a 28-year-old patient with recurrent episodes of systemic inflammation without MAS"
- "patients with high levels of mosaicism had earlier and more severe symptoms than those with lower mosaicism levels"

**PMID 43070644** (Diab F, Rheumatology (Oxford) 2026)
- "We performed the largest systematic functional characterization of NLRC4 variants to date"
- "whereas only 10 of the 22 germline variants displayed increased functional activity"
- "Overall, 15 activating variants were identified in 37 patients from 20 unrelated families"

**PMID 41116055** (Wang Y, Cell Mol Immunol 2025)
- "conditional conversion to NLRC4-V341A in adulthood caused systemic autoinflammation with only mild enterocolitis"
- "mortality within 10 days post-natally"

**PMID 42444142** (Willemsen M, Rheumatology (Oxford) 2026)
- "in five germline p.S445P and one somatic p.V341L NLRC4-AID patients without MAS"
- "Our findings indicate that IL-18 is necessary but not sufficient to drive MAS"

**PMID 33178225** (Sasaki Y, Front Immunol 2020)
- "mice deficient in Il18 showed no bone marrow hyperplasia"
- "but Il1b deficiency completely abolished bone deformity."

**PMID 31870725** (Chear CT, Clin Immunol 2020)
- "We report a twelve-year-old Malay girl with recurrent fever, skin erythema, and inflammatory arthritis."
- "Cytokine analysis showed extremely high serum IL-18 and IL-18/CXCL9 ratio"

**PMID 29496273** (Rodrigues F, Rev Med Interne 2018)
- "the phenotype 1 (30 %), severe, is dominated by a multisystemic inflammation"
- "the mortality of this phenotype is high (25 %)"
- "The phenotype 2 (70 %), mild, usually starts after the age of 3"
- "Anti-interleukin-1 inhibitors are effective in most cases (83 %)."

**PMID 37178069**: excluded as requested. Its efetch record has no abstract.

# NLRC4-Related Infantile Enterocolitis-Autoinflammatory Syndrome (AIFEC): research report

**Scope.** This report covers MONDO:0014472 (periodic fever-infantile enterocolitis-autoinflammatory syndrome), OMIM:616050. The causal gene is **NLRC4**, HGNC:16412 (NLRC4). Disease-causing variants are gain-of-function (GOF) changes in this gene.

The allelic NLRC4 disorder familial cold autoinflammatory syndrome 4 (MONDO:0014498) is a separate entry. It appears here only for comparison, because the two form one disease spectrum.

**How the sources were accessed:**
- **Abstracts:** retrieved through NCBI E-utilities. Quotes are capped at 125 characters by the fetch tool, so all quotes are short verbatim excerpts.
- **Full text:** read for two open-access papers, Romberg 2014 (PMC4177367) and Wang 2025 (PMC12660311).
- **Ontology IDs:** checked against EBI OLS4 and HGNC.
- **Gaps:** I could not reach GeneReviews, ClinVar, gnomAD, MGI or OMIA in this run. Where that matters, the section says so.

---

## 1. Disease information

**Overview.** AIFEC is an autosomal dominant inflammasomopathy. Gain-of-function NLRC4 variants cause the NLRC4 inflammasome to activate constitutively. The results are:
- chronically very high IL-18
- recurrent fever flares
- neonatal or infantile enterocolitis
- recurrent macrophage activation syndrome (MAS), which can be fatal

The disease was defined in 2014 by two companion papers:
- Romberg et al. (PMID 25217960): *"the disease is caused by a de novo gain-of-function mutation in NLRC4"*.
- Canna et al. (PMID 25217959): *"a de novo missense mutation (c.1009A > T, encoding p.Thr337Ser)"*, in a child with early-onset fever flares and MAS.

The two groups named it differently: SCAN4 (syndrome of enterocolitis and autoinflammation associated with mutation of NLRC4) and NLRC4-MAS. OMIM later designated it AIFEC ([PMC6070355](https://pmc.ncbi.nlm.nih.gov/articles/PMC6070355)).

**Identifiers** (MONDO cross-references, retrieved from OLS4):

| Resource | ID |
|---|---|
| MONDO | MONDO:0014472 (periodic fever-infantile enterocolitis-autoinflammatory syndrome) |
| OMIM | 616050 |
| Orphanet | ORPHA:436166 |
| UMLS | C4015067 |
| MedGen | 863504 |
| GARD | 0017725 |
| NORD | 1939 |
| MeSH / ICD-10 / ICD-11 | None is listed in MONDO, and I could not retrieve a specific code. A generic autoinflammatory-syndrome code would probably apply, but that is not verified. |

**Synonyms** (from MONDO): autoinflammation with infantile enterocolitis; AIFEC; NLRC4-related MAS; NLRC4-related autoinflammatory syndrome with MAS / with macrophage activation syndrome; NLRC4-related infantile enterocolitis-autoinflammatory syndrome; NLRC4-related macrophage activation syndrome. The literature also uses SCAN4, NLRC4-MAS and NLRC4-AID (NLRC4-associated autoinflammatory disease).

**Source of the information.** The evidence is case reports and small series of individual patients, plus a few aggregated reviews:
- a systematic review (Rodrigues 2018, PMID 29496273)
- a functional cohort of 37 patients (Diab 2026, PMID 43070644)

There are no registry or EHR-scale data.

Orphanet, as carried by GARD, describes the disease as having *"neonatal or infantile onset of enterocolitis"*, with flares that can progress to coagulopathy, organ failure and death if untreated ([GARD](https://rarediseases.info.nih.gov/assets/singles/17725.json); [MedGen](https://https.ncbi.nlm.nih.gov/medgen/863504)).

## 2. Etiology

**Causal factors.** The disease is caused by heterozygous GOF missense variants in NLRC4 (chromosome 2p22.3), either germline or somatic (mosaic). They mainly affect the NBD/HD1/WHD core and the LRR domain:

| Variant | Where in NLRC4 | Source |
|---|---|---|
| p.Thr337Ser | NBD | Canna 2014, PMID 25217959 |
| p.Val341Ala | HD1 | Romberg 2014, PMID 25217960 |
| p.Ser171Phe | — | Liang 2017, PMID 28403691 |
| p.Trp655Cys | LRR | Moghaddas 2018, PMID 29778503 |
| c.1970A>T | LRR | Chear 2020, PMID 31870725 |
| p.His443Pro | NBD; FCAS4 phenotype | Kitamura 2014, PMID 25385754 |

**Genetic risk factors:**
- **Germline de novo or inherited dominant GOF variants.**
- **Somatic mosaicism.** Mosaic GOF variants cause disease whose severity scales with the variant allele fraction: *"patients with high levels of mosaicism had earlier and more severe symptoms than those with lower mosaicism levels"* (Diab 2025, PMID 40627075).
- **Recessive form.** One homozygous p.A160T patient has been reported, a 60-year-old woman (Steiner 2022, PMID 34783940).
- **Pathogenicity is not automatic.** In the largest functional study, *"only 10 of the 22 germline variants displayed increased functional activity"*, whereas all mosaic variants were activating (Diab 2026, PMID 43070644). Many rare germline NLRC4 variants are therefore probably benign.

**Environmental risk factors.** No toxin, lifestyle or occupational factor has been established. Flares are reported to be triggered by infection or stress, but I did not retrieve a primary source for this.

**Age.** Enterocolitis appears to be confined to infancy. A 2025 review states *"All reported cases of NLRC4-mediated colitis have occurred in infancy"* ([PMC12660311](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12660311/)).

**Protective factors.** None established. No protective variants are known, and gnomAD was not queried.

**Gene–environment interaction.** In mice, the V341A variant raises IL-18 independently of the microbiota: *"increases microbiota-independent IL-18 production"* (Eeckhout 2023, PMID 38090573). Despite this, a patient was treated with fecal microbiota transplant (Bracaglia 2023, PMID 37178069; no abstract available, so the outcome was not retrieved). Whether the gut microbiota acts as a modifier is unresolved.

Separately, heterozygous carriers of p.A160T had an increased risk of ulcerative colitis: *"OR 2.546 (95% 1.778-3.644)"* (PMID 34783940).

## 3. Phenotypes

The main frequency data come from Rodrigues 2018 (PMID 29496273):
- **Phenotype 1** (30%): *"the phenotype 1 (30 %), severe, is dominated by a multisystemic inflammation"*, meaning early-onset IBD/enterocolitis and MAS. *"the mortality of this phenotype is high (25 %)"*.
- **Phenotype 2** (70%): *"The phenotype 2 (70 %), mild, usually starts after the age of 3"*, with cold urticaria and arthralgia. This is the FCAS4-like end of the spectrum.

Per-phenotype frequencies are not otherwise systematically available. The qualitative labels in the table below are inferred from the case series cited.

| Phenotype | HPO term | Type | Onset / course | Frequency / evidence |
|---|---|---|---|---|
| Enterocolitis (secretory diarrhea, villous blunting) | HP:0004387 (Enterocolitis); HP:0002014 (Diarrhea) | Sign | Neonatal; resolves by about age 1 | Defines phenotype 1. *"the marked enterocolitis of each surviving SCAN4 patient resolved by one year of age"* (PMC4177367) |
| Recurrent fever | HP:0001954 (Recurrent fever) | Symptom | Neonatal onset, lifelong, episodic | Nearly universal. Romberg family: fevers from day 3 of life |
| MAS / hemophagocytosis | HP:0012156 (Hemophagocytosis) | Sign / lab | Episodic, can recur | Phenotype 1. Father's marrow showed *"erythro- and myelophagocytosis"* (PMC4177367). Recurrent MAS: PMID 25217959, 29778503 |
| Hyperferritinemia | HP:0003281 (Increased circulating ferritin concentration) | Lab | During flares | Ferritin 4,840 ng/ml (index case) and 29,200 ng/ml (father) (PMC4177367) |
| Splenomegaly / hepatosplenomegaly | HP:0001744 (Splenomegaly); HP:0002240 (Hepatomegaly) | Sign | Flares; can be perinatal | PMC4177367; PMID 28403691 |
| Cytopenias / anemia | HP:0001873 (Thrombocytopenia); HP:0001903 (Anemia) | Lab | Flares; congenital anemia possible | Father had pancytopenia; congenital anemia in PMID 28403691 |
| Coagulopathy / DIC | HP:0003256 (Abnormality of the coagulation cascade); HP:0011900 (Hypofibrinogenemia) | Lab | Flares | Father had DIC (PMC4177367) |
| Hypotension / vasoplegic shock | HP:0002615 (Hypotension) | Sign | Flares | *"Vasoplegic shock was only reported in patients with mutation in the NBD."* (PMID 34640385) |
| Elevated CRP | HP:0011227 (Elevated circulating C-reactive protein concentration) | Lab | Flares | Inferred as a general feature of the inflammation |
| Hydrops / ascites, fetal thrombotic vasculopathy | HP:0001789 (Hydrops fetalis) | Sign | Prenatal / perinatal | Single case: *"congenital anemia, ascites"*, died at 2 months (PMID 28403691) |
| Urticaria / cold urticaria / rash | HP:0001025 (Urticaria); HP:0410135 (Cold urticaria); HP:0000988 (Skin rash) | Sign | Childhood onset | Phenotype 2 (70%). PMID 25385754, 29496273 |
| Arthralgia / arthritis | HP:0002829 (Arthralgia); HP:0001369 (Arthritis) | Symptom / sign | Childhood or adult | Phenotype 2. Inflammatory arthritis in PMID 31870725 |
| Panniculitis | HP:0012490 (Panniculitis) | Sign | Early onset | p.Ser445Pro case report (PMID 36797819; title only) |
| Failure to thrive / short stature | HP:0001508 (Failure to thrive) | Sign | Infancy | Short stature in III.2 (PMC4177367) |
| Lung involvement (ARDS, alveolar hemorrhage) | — | Sign | Severe flares | Index case died of *"diffuse alveolar hemorrhage"*; father had ARDS (PMC4177367) |

**Onset terms:** HP:0003623 (Neonatal onset) and HP:0003593 (Infantile onset).

**Quality of life.** No EQ-5D, SF-36 or other validated QoL data were found. The likely burden includes repeated ICU admissions, prolonged hospitalization (the father was in hospital 9 weeks), parenteral nutrition in infancy, and lifelong flares; this is inferred.

## 4. Genetic and molecular information

**Causal gene:** NLRC4, HGNC:16412 (NLRC4). NLRC4 is a NOD-like receptor with a CARD domain, an NBD (with HD1 and WHD) and an LRR domain. Related genes:
- NAIP, HGNC:7634 (NAIP): the upstream sensor
- PYCARD, HGNC:16608 (PYCARD), which encodes ASC
- CASP1, HGNC:1499 (CASP1)
- IL18, HGNC:5986 (IL18)
- IL18BP, HGNC:5987 (IL18BP): the natural IL-18 inhibitor and therapeutic template

**Variant types.** Essentially all disease variants are missense. One report describes an NLRC4 gene deletion extending FCAS features (Jeskey 2020, PMID 32537258; title only, not verified).

**Classification.** ClinVar was not accessed. Diab 2026 (PMID 43070644) proposes refined ACMG classification based on functional assays. They report *"15 activating variants were identified in 37 patients from 20 unrelated families"*.

**Origin:**
- **Germline:** de novo or inherited dominant.
- **Somatic / postzygotic:** examples include
  - p.T177A: *"revealed a novel heterozygous NLRC4 mutation, p.T177A (c.529A>G)"*, in a patient with a NOMID phenotype who had no NLRP3 variant (Kawasaki 2017, PMID 27788288)
  - p.Ser171Phe at *"an allele fraction (2-4%)"*, onset at age 47 (Ionescu 2022, PMID 34672126)
  - p.His443Gln *"(5.69%)"* in monocytes (Wang 2022, PMID 35428651)
  - p.Thr133Ile at 5% (PMID 40627075)

**Functional consequence:** gain of function. The variants cause spontaneous oligomerization and remove the need for a ligand ("signal 2"):
- Romberg: *"NLRC4V341A is gain-of-function, eliminating the requirement for 'signal 2'"*. They found *"4-fold increased spontaneous production of caspase-1 p35"* (PMC4177367).
- Canna: the variant *"caused constitutive caspase-1 cleavage in cells transduced with mutant NLRC4"* (PMID 25217959).
- Moghaddas: *"The p.W655C NLRC4 mutation caused increased ASC speck formation"*. The variant revealed an LRR–LRR oligomerization interface (PMID 29778503).

**Allele frequency:** not retrieved (gnomAD not accessed).

**Modifier genes:** none established. Willemsen 2026 states *"IL-18 is necessary but not sufficient to drive MAS"*, which implies further modifiers, genetic or environmental (PMID 42444142).

**Epigenetics:** no data found.

**Chromosomal abnormalities:** not applicable.

## 5. Environmental information

- **Environmental and lifestyle factors:** none established.
- **Cold:** cold exposure triggers the FCAS4 end of the spectrum (PMID 25385754). HSC70 has been proposed as a low-temperature sensor for cold-triggered NLRC4 activation (Raghawan 2019, PMID 31597739; title only).
- **Infectious agents:** none causal. The physiological NLRC4 ligands are bacterial (flagellin and type III secretion system components, sensed through NAIP). The relevant GO term is GO:0016045 (detection of bacterium).
- **Infection challenge in patients and mice:** patient macrophages infected with T3SS-positive bacteria made *"significantly less IL1FCs"* but showed more cell death (PMC4177367). V341A mice showed no change in susceptibility to *Salmonella* or *Citrobacter* (PMID 38090573).
- **COVID-19:** one case report describes COVID-19 in a patient with NLRC4 inflammasomopathy (PMID 34377730; title only).

## 6. Mechanism and pathophysiology

### Causal chain

1. A heterozygous GOF missense variant in NLRC4 (germline, or somatic mosaic in hematopoietic cells) **destabilizes the autoinhibited conformation** of the NBD/HD1/WHD or LRR domains. Demonstrated: PMID 25217960, 25217959, 29778503.
2. Loss of autoinhibition **leads to ligand-independent NLRC4 oligomerization** and ASC speck formation, so NAIP and bacterial ligands are no longer needed. Demonstrated in vitro: PMID 29778503, 25385754.
3. Oligomerization **results in constitutive caspase-1 activation**. Demonstrated: PMID 25217959; PMC4177367.
4. Active caspase-1 **leads to two outputs, which branch here**:
   - **4a.** Constitutive processing and secretion of IL-18 and IL-1β. Patient macrophages secreted *"IL-1β (76 pg/ml) and IL-18 (212 pg/ml)"* without stimulation (PMC4177367).
   - **4b.** Inflammatory cell death (pyroptosis) of macrophages and, in mice, of intestinal epithelium. In patient cells, increased LDH release was not blocked by Z-YVAD, so this death may be partly caspase-1-independent (PMC4177367). Mice showed pyroptosis in the gut epithelium (PMC12660311).
5. **4a leads to a chronic, very high free IL-18 level,** often lifelong (father: IL-18 11,934 pg/ml; normal 69–503; PMC4177367). Weiss 2018 found *"a dramatic correlation of MAS risk with chronic (sometimes lifelong) elevation of mature IL-18"*. In mice, the intestinal epithelium was a major IL-18 source (PMID 29326099).
6. High IL-18 **primes NK cells and T cells to produce IFN-γ** (partly inferred). It is accompanied by NK-cell dysfunction (III.2; PMC4177367). This leads to macrophage hyperactivation and hemophagocytosis, i.e. MAS/HLH, with hyperferritinemia, cytopenias and coagulopathy. The step from IL-18 to MAS is supported by human correlation and mouse models (PMID 29326099). It is not sufficient on its own: patients with high free IL-18 but no MAS exist (PMID 42444142).
7. **Branch (gut):** in infancy, inflammasome activity in the epithelium and myeloid cells, together with pyroptosis, **leads to villous blunting**, loss of goblet and Paneth cells, barrier defects (lower ZO-1) and secretory enterocolitis. Evidence: mouse V341A model (PMC12660311) and human histology, *"villous blunting and intraepithelial lymphocytes"* (PMC4177367). Why this is limited to infancy is not explained. Adult-induced mutant mice developed *"systemic autoinflammation with only mild enterocolitis"* (PMID 41116055).
8. **Branch (IL-1β, skin and bone):** IL-1β drives fever, urticarial rash, arthritis and bone lesions. In H443P mice, *"Il1b deficiency completely abolished bone deformity"*, whereas *"mice deficient in Il18 showed no bone marrow hyperplasia"* (PMID 33178225). In Kitamura's mice, IL-1β drove IL-17A from neutrophils, which caused dermatitis and arthritis (PMID 25385754).
9. **Systemic consequences:** cytokine storm leads to vasoplegic shock, ARDS or alveolar hemorrhage, multi-organ failure and death if untreated. In neonatal mice, hypoglycemia accompanied lethality: *"blood glucose levels were markedly reduced in NLRC4 KI mice"* (PMC12660311). In the same model TNF contributed, because blocking IL-18 or TNF ameliorated disease.

### Mechanism checklist

- **Pathways:** NAIP–NLRC4 inflammasome leading to caspase-1, then IL-1β, IL-18 and gasdermin D. Wang 2022 found that targeting gasdermin D suppressed cytokine production (PMID 35428651). Downstream is IL-18 → IFN-γ signaling.
- **GO terms (verified):**
  - GO:0061702 (canonical inflammasome complex)
  - GO:0140632 (canonical inflammasome complex assembly)
  - GO:0070269 (pyroptotic inflammatory response)
  - GO:0005829 (cytosol)
  - GO:0016045 (detection of bacterium)
  - No exact GO term was retrieved for "interleukin-18 production", "interleukin-1 beta production" or "NLRC4 inflammasome complex", so they are left unannotated.
- **Cell types:**
  - CL:0000235 (macrophage)
  - CL:0000576 (monocyte): the somatic mosaic fraction was highest here (PMID 35428651)
  - CL:0002563 (intestinal epithelial cell)
  - CL:0000775 (neutrophil)
  - CL:0000623 (natural killer cell)
  - CL:0000084 (T cell)
  - Single-cell RNA-seq showed enhanced myeloid inflammatory responses (PMID 35428651).
- **Metabolic changes:** hypoglycemia in neonatal mice, rescued in part by glucose (PMC12660311). Human data are lacking.
- **Omics:**
  - one single-cell study (PMID 35428651)
  - inflammasome gene-expression data in sJIA (PMID 41165588; title only)
  - no proteomics, metabolomics or spatial data specific to AIFEC
- **Epigenetics:** none reported.

## 7. Anatomical structures affected

**Organs:**
- **Primary:** intestine, both UBERON:0002108 (small intestine) and UBERON:0001155 (colon), with UBERON:0001242 (intestinal mucosa); and the hematopoietic and immune system, UBERON:0002371 (bone marrow) and UBERON:0002106 (spleen).
- **Secondary:** UBERON:0002107 (liver); lung (ARDS, hemorrhage); kidney (acute renal failure in III.2); CNS (CD163+ macrophage infiltrates at autopsy) (PMC4177367); UBERON:0002097 (skin of body); joints.
- **Prenatal:** UBERON:0001987 (placenta), because of fetal thrombotic vasculopathy (PMID 28403691).

**Body systems:** digestive, hematologic/immune, integumentary, musculoskeletal, respiratory and vascular.

**Subcellular:** the inflammasome assembles in the cytosol (GO:0005829 (cytosol); GO:0061702 (canonical inflammasome complex)).

**Lateralization:** systemic; not applicable.

## 8. Temporal development

**Onset:**
- **Severe form:** neonatal or even prenatal. The index case presented *"at one week of life with secretory diarrhea and fever"* (PMC4177367). A preterm infant was affected in utero (PMID 28403691).
- **Mild form:** usually after age 3 (PMID 29496273).
- **Somatic mosaic cases:** can begin in adulthood (age 47; PMID 34672126).

**Course:**
- **Flares:** episodic flares are superimposed on chronic subclinical inflammation, with persistently high IL-18 between flares (PMC4177367).
- **Enterocolitis:** self-limited, resolving by about age 1 in survivors.
- **Fevers and MAS risk:** lifelong.

**Critical period:** the neonatal and infant window carries the highest mortality and is the period of enterocolitis. No formal staging exists.

## 9. Inheritance and population

- **Inheritance:** autosomal dominant (HP:0000006 (Autosomal dominant inheritance)), frequently de novo. Somatic mosaicism also occurs (HP:0001442 (Typified by somatic mosaicism)). One recessive case has been reported (PMID 34783940).
- **Penetrance:** reported as co-segregating in families (PMC4177367), but formal estimates are lacking. Many rare germline variants are functionally inert (PMID 43070644).
- **Expressivity:** highly variable, from lethal neonatal MAS to adult cold urticaria. It correlates with variant domain (vasoplegic shock with NBD variants; PMID 34640385) and with mosaic fraction (PMID 40627075).
- **Prevalence and incidence:** unknown. The disease is ultra-rare: 37 functionally confirmed patients from 20 families in the largest series (PMID 43070644).
- **Other features:** no anticipation, founder effects or consanguinity role has been reported. Consanguinity has been studied for monogenic autoinflammatory diseases generally (PMID 40739506; title only).
- **Demographics:** cases have been reported across many populations, including Japanese, Malay, Brazilian, European and North American patients (sources as cited). No sex bias has been reported, and carrier frequency is unknown.

## 10. Diagnostics

**Laboratory tests:**
- **Serum IL-18** (total and, ideally, free) is the key biomarker. It is extremely and persistently elevated; the Malay patient had *"extremely high serum IL-18 and IL-18/CXCL9 ratio"* (PMID 31870725). Bardet 2021 recommends plasma IL-18 plus genetic testing (PMID 34640385). IL-18 also separates MAS-prone from other hyperferritinemic states (PMID 29326099).
- **MAS work-up during flares:** ferritin, CBC, fibrinogen, triglycerides, transaminases, D-dimer, soluble CD25, and bone marrow for hemophagocytosis.

**Pathology.** Intestinal biopsy shows villous blunting with intraepithelial lymphocytes (PMC4177367). Placental pathology may show fetal thrombotic vasculopathy (PMID 28403691).

**Genetic testing.** Recommended approaches are an autoinflammatory or HLH gene panel that includes NLRC4, or exome/genome sequencing. Two points matter:
- **Use deep sequencing when mosaicism is suspected.** Low-level variants (2–6%) are missed by standard Sanger sequencing (PMID 34672126, 35428651). Kawasaki used an iPSC-based approach to identify a somatic variant (PMID 27788288).
- **Confirm novel germline variants functionally.** This is needed because of the high rate of non-activating rare germline variants (PMID 43070644).

CMA, karyotype, FISH, mtDNA and repeat-expansion testing are not applicable.

**Differential diagnosis:**
- XIAP deficiency (also an IL-18-high disease, co-studied in the tadekinig trials)
- familial HLH
- systemic JIA / Still disease with MAS
- NLRP3-associated autoinflammatory disease (CAPS/NOMID): no early enterocolitis, and lower IL-18
- very-early-onset IBD, including IL-10 or IL-10R defects
- PSTPIP1-associated disease (serum IL-18 also high; PMID 34492165)
- neonatal sepsis

**Screening.** No newborn screening exists. Cascade testing of relatives is reasonable when a familial variant is known (inference).

## 11. Outcome and prognosis

- **Mortality:** the severe phenotype has about 25% mortality (PMID 29496273). Reported deaths:
  - Romberg index case, day 23 (PMC4177367)
  - Liang case, at 2 months (PMID 28403691)
  - neonatal lethality in mice (PMID 41116055)
- **Survival statistics:** no 5- or 10-year data.
- **Morbidity:** recurrent MAS needing intensive care, ARDS, renal failure, growth failure, later psoriatic arthritis (the father), and drug toxicity from long-term immunosuppression.
- **Recovery:** enterocolitis resolves in infancy, whereas systemic disease persists ([PMC12660311](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12660311/); PMC4177367). Survivors of severe flares can recover fully; the father's ferritin normalized while his IL-18 *"remained markedly elevated"*.
- **Prognostic factors:**
  - neonatal onset
  - MAS
  - NBD-domain variants (vasoplegic shock; PMID 34640385)
  - high mosaic fraction (PMID 40627075)
  - chronically high free IL-18 (PMID 29326099), with the caveat that it is not sufficient on its own (PMID 42444142)

## 12. Treatment

| Intervention | NCIT term | Evidence |
|---|---|---|
| IL-18 inhibition with recombinant IL-18BP | NCIT:C152488 (Tadekinig Alfa) | A critically ill infant *"showed sustained response to treatment with experimental IL-18 inhibition."* (Canna 2017, PMID 27876626) |
| IL-1 blockade | NCIT:C38717 (Anakinra); NCIT:C80971 (Canakinumab) | *"Anti-interleukin-1 inhibitors are effective in most cases (83 %)."* (PMID 29496273) |
| mTOR inhibition as adjunct | NCIT:C1212 (Sirolimus); CHEBI:9168 (sirolimus) | Neonatal MAS *"efficiently treated with a combination of anakinra and rapamycin"*. Rapamycin lowered IL-1β and IL-18 in vitro (PMID 30319625) |
| IFN-γ blockade | NCIT:C127123 (Emapalumab) | IFN-γ inhibitors were reported effective in severe cases (PMID 29496273, abstract summary); no individual primary report was retrieved |
| Glucocorticoids, IVIG, calcineurin inhibitor for MAS | NCIT:C422 (Dexamethasone); NCIT:C647 (Methylprednisolone); NCIT:C121331 (Intravenous Immunoglobulin Therapy); NCIT:C406 (Cyclosporine) | Father treated with *"high-dose intravenous immunoglobulin, dexamethasone and cyclosporine"* (PMC4177367) |
| Fecal microbiota transplant | NCIT:C118643 (Fecal Microbiota Transplantation) | Single case (PMID 37178069); outcome not retrieved |
| Nutritional support in infant enterocolitis | NCIT:C29484 (Total Parenteral Nutrition) | Supportive; inferred. Glucose (CHEBI:17234 (glucose)) rescued neonatal mice (PMC12660311) |
| Hematopoietic cell transplantation | NCIT:C15431 (Hematopoietic Cell Transplantation) | No AIFEC-specific primary report was retrieved, so it is a consideration only |
| JAK inhibition | NCIT:C77888 (Ruxolitinib) | No AIFEC-specific primary evidence retrieved |

**Clinical trials:**
- **NCT03113760** ("Therapeutic Use of Tadekinig Alfa in NLRC4 Mutation and XIAP Deficiency"). Phase 3, sponsor AB2 Bio, completed November 2023, 15 enrolled; results posted July 2025.
  - **18-week open-label phase** (n = 14): 1 complete response, 10 partial responses, 3 with disease improvement, 0 non-responders.
  - **Randomized withdrawal:** median time to flare on placebo was 2.71 weeks; it was not estimable on tadekinig alfa because few patients flared ([ClinicalTrials.gov](https://classic.clinicaltrials.gov/ct2/show/NCT03512314)).
- **NCT03512314**: open-label extension, 11 enrolled, completed May 2024; no results posted.

**Preclinical.** In the mouse model, IL-18BP, anti-TNF and glucose supplementation each improved survival (PMID 41116055).

**Strategy (synthesized from the sources above; there is no formal guideline):**
- acute MAS: glucocorticoids ± cyclosporine, plus IL-1 blockade
- refractory or IL-18-high disease: add IL-18 blockade
- maintenance: IL-1 blockade, with IL-18BP where available
- choose the cytokine blocker by organ involvement (PMID 33178225)

**Not applicable or not available:** pharmacogenomics, gene therapy and RNA therapy.

## 13. Prevention

- **Primary prevention:** not applicable beyond reproductive options. These include genetic counseling (50% recurrence risk for a germline heterozygote) and prenatal or preimplantation testing when a familial variant is known. Most cases are de novo.
- **Secondary prevention:** early IL-18 and genetic testing in infants with enterocolitis plus fever or hyperferritinemia (PMID 34640385).
- **Tertiary prevention:** maintenance cytokine blockade to prevent MAS recurrence (tadekinig withdrawal data above), plus early recognition of flares.
- **Not applicable:** vaccines and public-health measures.

## 14. Other species and natural disease

- No naturally occurring NLRC4 autoinflammatory disease in animals was found; OMIA was not accessed.
- Orthologs exist, for example in mouse (NCBITaxon:10090 (Mus musculus)) and zebrafish (NCBITaxon:7955 (Danio rerio)). NCBI Gene IDs were not retrieved.
- The NAIP–NLRC4 axis is conserved in mammals. Murine NAIP paralogs give ligand specificity (general knowledge; no source retrieved in this run).
- No zoonotic relevance.

## 15. Model organisms

| Model | Description | How well it recapitulates human disease |
|---|---|---|
| Conditional NLRC4-V341A knock-in, germline activation with E2a-Cre (Wang 2025, PMID 41116055) | Endogenous-locus, Cre-dependent | Best model. *"symptoms closely mirroring those of human AIFEC"*: villous blunting, barrier defect, *"mortality within 10 days post-natally"*, hypoglycemia, high IL-18 and IL-1β. Adult induction gives systemic inflammation with only mild colitis |
| Nlrc4-V341A knock-in (Eeckhout 2023, PMID 38090573) | Constitutive knock-in | Partial. *"recapitulated increased circulating IL-18 levels"*, but no intestinal pathology even on an Il18bp-deficient background, and normal infection responses |
| Nlrc4-T337S knock-in (Weiss 2018, PMID 29326099) | Knock-in | Chronic, inflammasome-dependent IL-18 elevation with epithelial origin. Free IL-18 promoted more severe experimental MAS |
| Nlrc4-H443P transgenic, invariant-chain promoter (Kitamura 2014, PMID 25385754; Sasaki 2020, PMID 33178225) | Transgenic (FCAS4 allele) | Dermatitis, arthritis and bone deformity driven by IL-1β; bone-marrow hyperplasia driven by IL-18 |
| Patient iPSC-derived macrophages (PMID 27788288) | Cellular, with CRISPR correction | Correcting the mutant allele *"abrogated the pathogenic phenotype"* |
| HEK293 reconstitution and patient macrophages (PMID 25217960, 29778503) | In vitro | Spontaneous caspase-1 activation, ASC specks, pyroptosis |

**Limitations:**
- Mouse phenotypes vary by allele and construct.
- MAS does not develop spontaneously in most models.
- The infancy restriction of colitis is only partly modelled.

**Repositories:** MGI and IMSR records were not retrieved.

---

### Key sources (PMIDs)

**Primary papers:** 25217960 · 25217959 · 25385754 · 27876626 · 29326099 · 28403691 · 27788288 · 29778503 · 30319625 · 31870725 · 33178225 · 34640385 · 34672126 · 35428651 · 34783940 · 37178069 · 38090573 · 40627075 · 41116055 · 42444142 · 43070644

**Systematic review:** 29496273

**Trials:** NCT03113760 · NCT03512314

**Web sources:**
- [PMC4177367](https://pmc.ncbi.nlm.nih.gov/articles/PMC4177367)
- [PMC12660311](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12660311/)
- [PMC6070355](https://pmc.ncbi.nlm.nih.gov/articles/PMC6070355)
- [GARD 17725](https://rarediseases.info.nih.gov/assets/singles/17725.json)
- [MedGen 863504](https://https.ncbi.nlm.nih.gov/medgen/863504)
- [Kitamura JEM](https://pmc.ncbi.nlm.nih.gov/articles/PMC4235634)
- [Tadekinig OLE record](https://classic.clinicaltrials.gov/ct2/show/NCT03512314)
- [Frontiers Eeckhout 2023](https://www.doi.org/10.3389/fimmu.2023.1272639)
- [Nature Genetics ng.3066](https://link.springer.com/article/10.1038/ng.3066)
- [Nature Genetics ng.3089](https://link.springer.com/article/10.1038/ng.3089)