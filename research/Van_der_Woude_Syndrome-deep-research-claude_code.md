---
provider: claude_code
model: claude-haiku-5-5, claude-opus-5-5
cached: false
start_time: '2026-12-04T04:38:44.540710'
end_time: '2026-12-04T04:42:56.393410'
duration_seconds: 251.85
template_file: templates/disease_pathophysiology_research.md
template_sha: "f452f0a9c7e3536175154b9683c45663f686f283"
template_variables:
  disease_name: Van der Woude Syndrome
  mondo_id: MONDO:0019508
  category: Mendelian
  causal_genes: IRF6, GRHL3
  omim_id: not recorded
  synonyms: VWS; cleft lip/palate with mucous cysts of lower lip; lip-pit syndrome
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
  web_search_requests: 25
  num_turns: 31
  total_cost_usd: 1.35978216
  session_id: f5324780-a635-499c-b026-c0c12f30ce1f
  stop_reason: end_turn
  permission_denials: 2
  denied_tools:
  - Bash
  tool_calls: 42
  retrieval_calls: 40
  assistant_text_blocks: 2
citation_count: 30
reference_validation:
  total_references: 29
  verified: 28
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.034
  quotes_checked: 11
  quotes_valid: 6
  quotes_unsupported: 5
  unsupported_quote_references:
  - PMID:12219090
  - PMID:19282774
  - PMC:PMC2789395
  - PMC:PMC4755791
  - PMC:PMC8514984
  relevance_assessed: 28
  on_topic: 22
  unresolved_references:
  - PMID:31058728
  needs_review: true
  validator_version: 0.8.0
term_validation:
  total_terms: 4
  verified: 3
  not_found: 0
  obsolete: 0
  unverifiable: 1
  confabulation_rate: 0.0
  unresolvable_prefixes:
  - ORPHA
  adapter: 'ols:'
  validator_version: 0.4.5
---

## Question

# Disease Characteristics Research Template

## Target Disease
- **Disease Name:** Van der Woude Syndrome
- **MONDO ID:** MONDO:0019508 (if available)
- **Causal gene(s):** IRF6, GRHL3
- **OMIM:** not recorded
- **Synonyms:** VWS; cleft lip/palate with mucous cysts of lower lip; lip-pit syndrome
- **Category:** Mendelian

Many disease names are serial numbers ("... autosomal dominant 64", "... 26") that
do not say which gene the disease is about, and a similarly named disease with a
different gene is easy to research by mistake. Research the disease with the MONDO
ID and causal gene given above, and name its causal gene in your first paragraph.
If the name seems to point to a different gene or OMIM entry, follow the
identifiers above.

## Research Objectives

Please provide a comprehensive research report on **Van der Woude Syndrome** covering all of the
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

Progress note: OMIM and NCBI pages are blocked, so I'm using MedGen/MedlinePlus and PubMed searches instead. Next I'll pin down PMIDs for the mechanism, model-organism, and genotype-phenotype papers.

# Van der Woude Syndrome (MONDO:0019508): Disease Characteristics Report

**How this report was built.** The disease covered here is Van der Woude syndrome (VWS; MONDO:0019508), which includes VWS1 (caused by **IRF6**) and VWS2 (caused by **GRHL3**). A third gene, **PRKCI**, was reported in 2025 and is noted where it matters.

Some sources could not be read directly:
- **OMIM** returned HTTP 403 for all four entries.
- **NCBI Bookshelf (GeneReviews) and NCBI Gene** returned a reCAPTCHA page instead of content.
- **PubMed E-utilities** could not be queried from this environment.

Identifiers and facts were therefore taken from NCBI MedGen, MedlinePlus, PMC and publisher abstracts, and indexed abstracts surfaced by web search. The OMIM numbers are cross-references shown on MedGen and MedlinePlus; OMIM itself did not confirm them. Ontology term **labels** are suggested throughout. HPO, GO, CL, UBERON and NCIT **numeric IDs are left out on purpose**, because none were retrieved in this session and they should be resolved against the ontologies before loading. Where a section lacks retrieved evidence, it says so.

---

## 1. Disease Information

**Overview.** VWS is an autosomal dominant orofacial clefting syndrome. Its features are paramedian pits (or mounds) of the lower lip, together with cleft lip, cleft lip and palate, isolated cleft palate, or submucous cleft palate. Hypodontia sometimes occurs. MedlinePlus calls it "the most common cause of cleft lip and palate resulting from genetic variations" ([MedlinePlus](https://medlineplus.gov/genetics/condition/van-der-woude-syndrome/)). A review estimates that VWS accounts for about 2% of all cleft lip and palate cases ([PMC4755791](https://pmc.ncbi.nlm.nih.gov/articles/PMC4755791)).

The landmark gene discovery started with a monozygotic twin pair who were discordant for VWS. A nonsense IRF6 variant was found in the affected twin, and IRF6 mutations were then identified in "45 additional unrelated families affected with VWS and 13 families with PPS" (Kondo et al., 2002, PMID 12219090, [PubMed](https://pubmed.ncbi.nlm.nih.gov/12219090/)).

**Identifiers**

| Resource | ID | Source |
|---|---|---|
| MONDO | MONDO:0019508 (VWS); MONDO:0007333 (VWS1); MONDO:0011712 (VWS2) | [MedGen C0175697](https://www.ncbi.nlm.nih.gov/medgen/C0175697) |
| OMIM (via MedGen/MedlinePlus cross-reference) | 119300 VWS1; 606713 VWS2; phenotypic series PS119300 | [MedlinePlus](https://medlineplus.gov/genetics/condition/van-der-woude-syndrome/), [MedGen 338272](https://www.ncbi.nlm.nih.gov/medgen/338272) |
| Gene OMIM | IRF6 607199; GRHL3 608317 | same |
| Orphanet | ORPHA:888 | [MedGen](https://www.ncbi.nlm.nih.gov/medgen/C0175697); [PhenoDis](https://iegext02.helmholtz-munich.de/phenodis/disease/show/6984) |
| ICD-10 | Q38.0 (congenital malformations of lips) | [PhenoDis/Orphanet mirror](https://iegext02.helmholtz-munich.de/phenodis/disease/show/6984) |
| SNOMED CT | 79261008 | [MedGen](https://www.ncbi.nlm.nih.gov/medgen/C0175697) |
| MedGen | C0175697 (VWS); C4551864 (VWS1); C1847604 (VWS2) | MedGen |
| NCBI Gene | IRF6 3664; GRHL3 57822 | MedGen |
| MeSH, ICD-11 | Not retrieved in this session | — |

**Synonyms:** VWS; lip pit syndrome; lip-pit syndrome; LPS; "cleft lip/palate with mucous cysts of lower lip" ([MedGen](https://www.ncbi.nlm.nih.gov/medgen/C0175697)).

**Allelic and related entities:**
- Popliteal pterygium syndrome (PPS) is allelic with VWS1.
- GeneReviews groups VWS, PPS, IRF6-related orofacial cleft and IRF6-related neural tube defect together as "IRF6-Related Disorders" (PMID 20301581, [NBK1407](https://www.ncbi.nlm.nih.gov/books/NBK1407/)).
- Orofacial cleft 6 (OFC6, OMIM 608864) is the IRF6 susceptibility locus for non-syndromic clefting ([MedlinePlus IRF6](https://medlineplus.gov/genetics/gene/irf6/)).

**Data provenance:** The resources used here aggregate data at the disease level (OMIM, Orphanet, GeneReviews, MedGen) and come from family and cohort studies. No EHR-derived data were found.

---

## 2. Etiology

**Primary cause.** VWS is a monogenic disorder caused by heterozygous germline variants:
- **IRF6** (1q32.2): VWS1, the majority of cases.
- **GRHL3** (1p36.11): VWS2. MedlinePlus says "in about five percent of cases, van der Woude syndrome is caused by variants in the GRHL3 gene" ([MedlinePlus](https://medlineplus.gov/genetics/condition/van-der-woude-syndrome/)).
- **PRKCI**: newly reported in 2025. The published paper reports 7 de novo and 11 rare variants in 18 individuals and places PRKCI upstream of IRF6 (PMID 40902599, [PubMed](https://pubmed.ncbi.nlm.nih.gov/40902599/); AJHG 2025;112(10):2422–2439). An Emory summary estimates PRKCI explains about 2–3% of VWS and notes that "~10% of families with Van der Woude syndrome lack a molecular diagnosis" ([Emory news](https://med.emory.edu/departments/human-genetics/news/elc_van_der_woude.html)).

**IRF6 diagnostic yield.** In 307 VWS and 37 PPS families, "Mutations were identified in IRF6 exons in 68% of families in both VWS collections and in 97% of families with PPS" (de Lima et al., 2009, PMID 19282774, [PMC2789395](https://pmc.ncbi.nlm.nih.gov/articles/PMC2789395)).

**GRHL3 yield.** "In 8 of 45 VWS-affected families lacking a mutation in IRF6, we found coding mutations in grainyhead-like 3 (GRHL3)" (Peyrard-Janvid et al., 2014, PMID 24360809, AJHG 94:23–32, [PMC/eScholarship](https://escholarship.org/uc/item/45g0p0vb)).

**Non-coding IRF6 regulatory variants.** Some families with no exonic variant carry a cause in an IRF6 enhancer. In a Brazilian family, a single-nucleotide duplication in the MCS9.7 enhancer (350dupA) "abrogated the binding of p63 and E47 transcription factors" and created a Lef1 site. The authors concluded that "350dupA variant is an etiologic mutation in VWS patients" acting through loss- and gain-of-function (Fakhouri et al., 2014, Hum Mol Genet 23:2711–2720, [PMC3990169](https://pmc.ncbi.nlm.nih.gov/articles/PMC3990169); PMID not retrieved).

**Genetic risk and modifier factors**
- **Candidate modifiers.** A study of common variants as modifiers of IRF6 found no formally significant association. It reported borderline signals at **FOXE1, TGFB3 and TFAP2A** (Leslie et al., 2013, PMID 23949966, [Univ. Iowa record](https://iro.uiowa.edu/esploro/outputs/journalArticle/Search-for-genetic-modifiers-of-IRF6/9984025364202771)).
- **Non-syndromic clefting at the same loci** (context for the knowledge base, not VWS causation):
  - IRF6 V274I (rs2235371) is associated with non-syndromic CL/P (Zucchero et al., NEJM 2004;351:769–780, DOI 10.1056/NEJMoa032909; PMID not retrieved).
  - The IRF6 enhancer SNP rs642961 has an A allele that is "significantly overtransmitted (P=1×10−11) in families with NSCL/P, in particular with cleft lip (CL) but not cleft palate." That allele disrupts an AP-2α binding site, with relative risk 1.68 for AG and 2.40 for AA (Rahimov et al., 2008, PMID 18836445, [PMC2691688](https://pmc.ncbi.nlm.nih.gov/articles/PMC2691688)).
  - GRHL3 p.Thr454Met (rs41268753) is associated with non-syndromic cleft palate only (MAF 0.099 in cases vs 0.049 in controls). Rare truncating GRHL3 variants were found in nsCPO (Mangold et al., 2016, PMID 27018475, [PMC4833214](https://pmc.ncbi.nlm.nih.gov/articles/PMC4833214)).

**Environmental risk factors.** No VWS-specific environmental risk factor was found. A review notes that "variable expressivity and incomplete penetrance in VWS suggests unidentified genetic and/or environmental modifiers" ([PMC4755791](https://pmc.ncbi.nlm.nih.gov/articles/PMC4755791)).

**Protective factors.** No protective genetic or environmental factors were found in the literature retrieved.

**Gene–environment interactions.** None documented for VWS in the retrieved literature. The CTD was not queried successfully.

---

## 3. Phenotypes

Frequency data are limited and mostly old. GeneReviews feature frequencies could not be read directly (NCBI access was blocked).

| Phenotype | Suggested HPO label | Type | Onset | Frequency / notes | Source |
|---|---|---|---|---|---|
| Lower lip pits (paramedian; also mounds or sinuses) | Lower lip pit | Physical sign | Congenital | About 88% of affected people. Cited secondarily as "~64% have lip pits as the only visible defect" (Wikipedia; treat as low-confidence) | Janku et al. 1980, cited in [PMC4755791](https://pmc.ncbi.nlm.nih.gov/articles/PMC4755791) |
| Cleft lip ± cleft palate | Cleft lip; Cleft lip and palate | Malformation | Congenital | Clefting reported in about 21% (Janku 1980). CL±P is about twice as common as CP alone (GeneReviews excerpt) | [PMC4755791](https://pmc.ncbi.nlm.nih.gov/articles/PMC4755791); [MedGen](https://www.ncbi.nlm.nih.gov/medgen/C0175697) |
| Isolated cleft palate | Cleft palate | Malformation | Congenital | Less common than CL±P. GRHL3-VWS is enriched for cleft palate only | [MedGen](https://www.ncbi.nlm.nih.gov/medgen/C0175697); PMID 27018475 |
| Submucous cleft palate | Submucous cleft hard palate | Malformation | Congenital | Counts as a qualifying cleft in diagnostic criteria | [GeneReviews summary via search](https://www.ncbi.nlm.nih.gov/books/NBK1407/) |
| Hypodontia (especially second premolars, upper lateral incisors) | Hypodontia | Dental anomaly | Childhood (becomes apparent as teeth develop) | Missing teeth are significantly more frequent than in matched non-syndromic cleft controls (15 vs 15). Mandibular second premolar is most often absent. About 20% is quoted in less authoritative sources | Oberoi & Vargervik 2005, PMID 16149825; [MedlinePlus](https://medlineplus.gov/genetics/condition/van-der-woude-syndrome/) |
| Salivary/mucous discharge from lip pits | Abnormal lip morphology (no specific term verified) | Symptom | Congenital | Minor salivary glands drain into the pits | [Lip pit systematic review, PMID 29089202](https://read.qxmd.com/read/29089202/) |
| Velopharyngeal insufficiency / speech disorder (secondary to palatal cleft) | Velopharyngeal insufficiency; Hypernasal speech | Functional | Childhood | VWS patients had "more than twice the rate of secondary procedures for VPD repair" than non-syndromic CP | PMID 31058728 ([QxMD](https://read.qxmd.com/read/31058728/)) |
| Neurodevelopmental features | — | Behavioral | Childhood | Reported in some **PRKCI** cases only. Not typical of IRF6 or GRHL3 VWS | PMID 40902599 |

**Cognition.** Average IQ is not significantly different from the general population ([MedlinePlus](https://medlineplus.gov/genetics/condition/van-der-woude-syndrome/)).

**Severity and progression.** Expressivity is highly variable, even within families: some carriers have only lip pits or no signs at all. The malformations are congenital and structurally static. Functional problems (speech, feeding, dentition) evolve over childhood.

**Quality of life.** No EQ-5D or SF-36 data specific to VWS were found. The quality-of-life burden comes mainly from the cleft (speech, feeding, appearance, multiple surgeries) and from lip pit drainage and appearance.

---

## 4. Genetic / Molecular Information

**Causal genes**
- **IRF6**: interferon regulatory factor 6; NCBI Gene 3664; OMIM 607199; 1q32.2.
- **GRHL3**: grainyhead-like transcription factor 3; NCBI Gene 57822; OMIM 608317; 1p36.11.
- **PRKCI**: protein kinase C iota. Its NCBI Gene and HGNC IDs were not retrieved.

HGNC IDs were not retrieved in this session.

**IRF6 protein structure and where variants fall.** IRF6 has a winged-helix DNA-binding domain (amino acids about 13–113) and a protein-binding SMIR domain (amino acids about 226–394). "35 of 37" missense variants localized to these two domains. In VWS, missense variants are split about evenly between the two domains. In PPS they cluster in the DNA-binding domain (11/13), and **Arg84** is recurrently mutated in PPS (Kondo 2002, PMID 12219090; [Nature PDF](https://www.nature.com/scitable/content/45606/10.1038_ng985.pdf)).

**Variant classes and distribution (de Lima 2009, PMID 19282774)**
- In VWS, variants are split about evenly between protein-truncating (nonsense, frameshift, splice) and missense. PPS variants are mostly missense.
- Exons 3, 4, 7 and 9 account for 80% of variants.
- The study reported 106 novel disease-causing variants.
- Authors' conclusion: "consistent with the hypothesis that VWS is caused by haploinsufficiency of IRF6."
- Rarer variant types include regulatory (enhancer) variants (Fakhouri 2014). MedlinePlus also lists deletions and duplications.

**Functional consequences**

| Gene | Mechanism | Evidence |
|---|---|---|
| IRF6 | Loss of function / haploinsufficiency. Some missense variants (e.g., R84C in PPS) act in a dominant-negative way | Kondo 2002; Richardson 2006 (R84C mouse) |
| GRHL3 | Dominant-negative. Disease variants "abrogated periderm development in a zebrafish assay… consistent with a dominant-negative effect, in contrast to haploinsufficiency seen in most VWS cases caused by IRF6 mutations" | PMID 24360809 |
| PRKCI | Loss of function. p.Arg130His, p.Asn383Ser (a recurrent hotspot) and p.Leu385Phe were confirmed as LOF in zebrafish | PMID 40902599 |

**Other variant attributes**
- **ClinVar classifications and gnomAD frequencies:** not retrieved in this session. Pathogenic VWS alleles are expected to be absent or ultra-rare in gnomAD. Verify there.
- **Somatic vs germline:** VWS variants are germline. No somatic role is known.
- **Modifier genes:** FOXE1, TGFB3 and TFAP2A are borderline candidates (PMID 23949966).
- **Epigenetics:** no VWS-specific methylation or chromatin data were found.
- **Chromosomal abnormalities:** microdeletions involving 1q32 that include IRF6 are reported in the literature. No specific DECIPHER cases were retrieved.

---

## 5. Environmental Information

No environmental, lifestyle or infectious cause of VWS is known. General cleft risk factors such as maternal smoking and folate status were not shown to modify VWS in the sources retrieved, so they are not listed as VWS factors. Infectious agents: not applicable.

---

## 6. Mechanism / Pathophysiology

### Causal chain

1. **A heterozygous germline LOF variant in IRF6** (or a dominant-negative GRHL3 variant, or a LOF PRKCI variant) **leads to** reduced activity of the periderm and epidermal differentiation network (PMID 19282774; PMID 24360809; PMID 40902599).
   - *Upstream branch.* PRKCI acts upstream of IRF6 (PMID 40902599). RIPK4 phosphorylates the IRF6 C-terminus at Ser413/Ser424 and activates it (Kwa et al., [PMC4223312](https://pmc.ncbi.nlm.nih.gov/articles/PMC4223312)). The enhancer MCS9.7 is bound by p63, E47 and AP-2α and **drives** IRF6 transcription (PMC3990169; PMID 18836445).
2. **Reduced IRF6 transcriptional activity results in** lower expression of downstream targets, including **GRHL3** and OVOL1. IRF6 binds a GRHL3 element with enhancer activity: "Irf6 directly stimulates Grhl3 expression" (de la Garza et al. 2013, PMID 22931925, [PMC3541433](https://pmc.ncbi.nlm.nih.gov/articles/PMC3541433); Kwa 2014). Klf17 also acts downstream in zebrafish.
   - *Feedback branch.* IRF6 is a p63 target and promotes ΔNp63 degradation, limiting keratinocyte proliferation (JCI article listed in [search results](https://jci.org/articles/view/40267/citations); PMID not retrieved).
3. **Disrupted network activity leads to** failure of the keratinocyte proliferation-to-differentiation switch and of **periderm** formation and maintenance. In mouse models the epidermis is hyperproliferative and keratinocytes fail to terminally differentiate (Richardson 2006, DOI 10.1038/ng1894; Ingraham 2006, PMID 17041601).
4. **Absent or abnormal oral periderm results in** pathological intra-oral epithelial adhesions (palatal shelf to tongue, palatal shelf to mandible). IRF6 "plays a key role in the formation and maintenance of the oral periderm, spatio-temporal regulation of which is essential for ensuring appropriate palatal adhesion" (Richardson et al. 2009, PMID 19439425, [PMC2701335](https://pmc.ncbi.nlm.nih.gov/articles/PMC2701335)).
   - *Notch branch.* IRF6 and Jagged2 act in convergent pathways. *Irf6+/R84C;Jag2+/ΔDSL* compound heterozygotes show fully penetrant oral adhesions and cleft palate ([PMC5552062](https://pmc.ncbi.nlm.nih.gov/articles/PMC5552062) summary).
5. **Oral adhesions lead to** failure of palatal shelf elevation and fusion, which **results in cleft palate.** Premature adhesions "are believed to hinder palatal shelf elevation during palatogenesis, resulting in orofacial clefts" (review, [PMC8514984](https://pmc.ncbi.nlm.nih.gov/articles/PMC8514984)). This step is demonstrated in mice and inferred in humans.
6. **Abnormal epithelial differentiation of the lip and facial prominences results in** cleft lip, and in lower lip pits (blind sinus tracts lined by epithelium, with minor salivary glands draining into them). This is *inferred*: no direct mechanistic study of lip pit formation was retrieved.
7. **Abnormal differentiation of dental epithelium results in** hypodontia. A dental-epithelium Irf6 conditional knockout shows variable hypodontia (search summary; primary PMID not retrieved). This is partly inferred.

**Note on GRHL3 Branch.** Grhl3-null mice also show spina bifida and an epidermal barrier defect (Ting et al., Nat Med 2003, DOI 10.1038/nm961). GeneReviews lists an "IRF6-related neural tube defect," which suggests the IRF6–GRHL3 axis also acts in neurulation, though this is rare in humans.

### Checklist detail
- **Pathways:** IRF6–GRHL3 periderm gene regulatory network (TP63, TFAP2A, IRF6, GRHL3), as summarized in Kousa & Schutte 2016, Dev Dyn, DOI 10.1002/dvdy.24341. Also RIPK4–IRF6 signaling and Notch/Jagged2.
- **Cellular processes** (suggested GO labels): keratinocyte differentiation; epidermis development; periderm development; negative regulation of keratinocyte proliferation; palate development; secondary palate development; regulation of transcription by RNA polymerase II; establishment of skin barrier.
- **Protein dysfunction:** loss of DNA binding or protein interaction (SMIR) in IRF6; truncated IRF6 is degraded by the proteasome ([PMC4223312](https://pmc.ncbi.nlm.nih.gov/articles/PMC4223312)); dominant-negative GRHL3.
- **Not established for VWS:** metabolic, immune, tissue-damage and epigenetic mechanisms, and proteomic or metabolomic profiles.
- **Transcriptomics:** 573 genes, including 42 of 80 epidermal differentiation markers, were changed in Irf6-null skin (PMID 17041601).
- **Single-cell, spatial and CRISPR screens:** none specific to VWS were retrieved.
- **Cell types** (suggested CL labels): periderm cell; keratinocyte; basal cell of epidermis; oral epithelial cell; medial edge epithelial cell of palate (consider); dental epithelial cell / ameloblast lineage.

---

## 7. Anatomical Structures Affected

- **Primary sites** (suggested UBERON labels): lower lip; upper lip; secondary (hard and soft) palate; primary palate; oral epithelium; dentition (teeth); minor salivary glands of the lip.
- **Secondary involvement:**
  - Velopharynx (speech).
  - Middle ear/Eustachian tube (hearing). This is a general complication of cleft palate; hearing outcomes in VWS were assessed in PMID 31058728.
- **Allelic PPS only:** popliteal fossa, genitalia, digits.
- **Body systems:** craniofacial / stomatognathic system and integument.
- **Tissues:** epithelium (oral periderm, epidermis), and dental epithelium.
- **Subcellular** (suggested GO CC labels): nucleus (IRF6 and GRHL3 are transcription factors); cytoplasm (IRF6 shuttles between the two).
- **Lateralization:**
  - Lip pits are usually bilateral, symmetric and paramedian on the lower vermilion, though unilateral or median pits occur.
  - Clefts may be unilateral or bilateral. In a Finnish national series, lip pits were surgically removed more often in UCLP (84.6%) and BCLP (66.7%) than in CP (8.8%) ([J Plast Surg Hand Surg](https://medicaljournalssweden.se/JPHS/article/view/46485)).

---

## 8. Temporal Development

- **Onset:** congenital. Clefts and lip pits form during embryogenesis, with primary and secondary palate formation roughly in gestational weeks 5–12. That timing is general embryology, not a retrieved VWS-specific source. Hypodontia becomes apparent during tooth development.
- **Course:** stable, lifelong structural malformation with no degeneration. There are no disease stages, no spontaneous remission and no anticipation.
- **Critical periods:**
  - The embryonic window for palatal shelf elevation and fusion.
  - Postnatal surgical windows for lip repair, palate repair (for speech), alveolar bone grafting and lip pit excision.

---

## 9. Inheritance and Population

- **Prevalence:**
  - 1 in 35,000 to 1 in 100,000, based on data from Europe, Asia and Africa ([MedlinePlus](https://medlineplus.gov/genetics/condition/van-der-woude-syndrome/)).
  - Orphanet gives a point prevalence of 1.7 per 100,000 (via the [PhenoDis mirror](https://iegext02.helmholtz-munich.de/phenodis/disease/show/6984)).
  - PPS is about 1 in 300,000 ([NORD](https://rarediseases.org/rare-diseases/irf6-related-disorders/)).
- **Incidence:** no specific value was retrieved. For a lifelong congenital disorder, the birth prevalence above approximates incidence.
- **Inheritance:** autosomal dominant. Most affected people have an affected parent; de novo cases also occur, as in the discordant monozygotic twins and the de novo PRKCI variants.
- **Penetrance:**
  - High but incomplete; the 96.7% figure comes from Janku et al. 1980, cited in [PMC4755791](https://pmc.ncbi.nlm.nih.gov/articles/PMC4755791).
  - MedlinePlus: "Occasionally, an individual who has a copy of the altered gene does not show any signs or symptoms."
- **Expressivity:** highly variable within families (lip pits only, cleft only, both, or neither).
- **Anticipation:** none.
- **Germline mosaicism:** not quantified in the retrieved sources. Parental mosaicism should be considered when recurrence occurs in children of unaffected parents.
- **Founder effects, consanguinity and carrier frequency:** none were described in the retrieved sources. Consanguinity is not relevant for an AD disorder.
- **Geography and ethnicity:** reported worldwide (Europe, Asia, Africa, the Americas).
- **Sex ratio:** no sex bias was reported. Specific data were not retrieved.
- **Age distribution:** congenital, so present at all ages.

---

## 10. Diagnostics

**Clinical criteria (GeneReviews summary).** VWS is suspected when there are:
- lower lip pits together with cleft lip, cleft palate or submucous cleft palate;
- lip pits alone plus a first-degree relative with a cleft; or
- a cleft plus a first-degree relative with lip pits.

The pits must be paramedian on the lower lip (GeneReviews, PMID 20301581, as summarized from [NBK1407](https://www.ncbi.nlm.nih.gov/books/NBK1407/)).

**Genetic testing**
- First tier: IRF6 sequencing, which finds a variant in about 68% of families (PMID 19282774). Deletion/duplication analysis of IRF6 should follow.
- Next: GRHL3, then PRKCI, which is now relevant.
- Multigene orofacial cleft panels typically include IRF6 and GRHL3.
- When panel testing is negative, exome or genome sequencing can find new genes (as with PRKCI) and non-coding IRF6 enhancer variants such as MCS9.7 (PMC3990169). Genome sequencing is the only routine method that covers enhancers.
- CMA can detect 1q32 deletions that include IRF6.
- Karyotype, FISH, mtDNA and repeat-expansion testing are not indicated.

**Other tests**
- Prenatal ultrasound may detect cleft lip.
- No laboratory biomarkers exist.
- Histopathology of excised pits shows epithelium-lined sinus tracts with associated minor salivary glands (PMID 29089202).

**Differential diagnosis:**
- Popliteal pterygium syndrome (IRF6; pterygia, genital and digital anomalies).
- Branchio-oculo-facial syndrome (TFAP2A; can include lip pits) (PMID 18836445).
- Non-syndromic CL/P.
- Ankyloblepharon–ectodermal defects–cleft lip/palate (TP63).
- Kabuki syndrome (lower lip pits occasionally).
- Bartsocas–Papas syndrome (RIPK4).

These differentials are a clinical synthesis. Apart from TFAP2A, they are not each supported by a retrieved source.

**Screening:** no newborn or population screening. Cascade testing of relatives is appropriate once a familial variant is known.

---

## 11. Outcome / Prognosis

- **Survival:** normal life expectancy is expected. No excess mortality was reported in the retrieved sources, and no specific survival data were found.
- **Morbidity:**
  - Cleft-related problems with feeding, speech and hearing, plus multiple surgeries.
  - Compared with non-syndromic CP, VWS patients had more than twice the rate of secondary VPD surgery and more ongoing speech therapy at age 10 (PMID 31058728).
  - Finnish data note poorer wound outcomes in VWS ([J Plast Surg Hand Surg](https://medicaljournalssweden.se/JPHS/article/view/46485)).
- **Complications:**
  - Velopharyngeal dysfunction, otitis media with effusion and dental anomalies.
  - Lip pit drainage, and mucocele or recurrence after simple excision (PMID 29089202).
- **Prognostic factors:**
  - The type of cleft drives the burden.
  - Families with no identified IRF6 variant had less cleft lip, which suggests locus or mutation-class effects (PMID 23949966).
  - There are no prognostic biomarkers.

---

## 12. Treatment

There is no pharmacological, gene, cell or RNA-based therapy, and no VWS-specific clinical trials (NCT) were found. Management is surgical and multidisciplinary.

| Intervention | Suggested NCIT-type label | Notes / evidence |
|---|---|---|
| Cleft lip repair (cheiloplasty) | Cleft lip repair | Standard cleft-team protocols |
| Cleft palate repair (palatoplasty) | Palatoplasty | VWS patients need more secondary VPD surgery (PMID 31058728) |
| Lip pit excision | Excision | A systematic review found better outcomes with "vertical wedge excision, inverted-T lip reduction, Mutaf-Goldstein technique and modified simple excision" than with simple excision. All associated minor salivary glands must be removed to prevent mucocele or recurrence (PMID 29089202) |
| Speech therapy / VPD surgery (pharyngoplasty) | Speech therapy; Pharyngoplasty | PMID 31058728 |
| Orthodontic and prosthodontic care for hypodontia | Orthodontic procedure; Dental prosthesis | PMID 16149825 |
| Audiology / ear tubes | Tympanostomy tube insertion | General cleft care |
| Genetic counseling | Genetic counseling | AD, 50% recurrence risk |

**Pharmacogenomics:** not applicable.

---

## 13. Prevention

- **Primary prevention:** not possible.
- **Reproductive options:** for a known familial variant, genetic counseling (50% recurrence risk, with variable expressivity) and prenatal or preimplantation genetic testing.
- **Secondary prevention:** cascade testing of relatives, including mildly affected parents who have only lip pits. Prenatal ultrasound for clefts.
- **Tertiary prevention:**
  - Timely cleft repair.
  - Complete removal of lip pit glands.
  - Speech and hearing surveillance.
  - Dental monitoring.
- **Not applicable:** vaccines, prophylaxis and public-health measures.

---

## 14. Other Species / Natural Disease

- No naturally occurring VWS in animals was found; OMIA was not queried successfully.
- Orthologs studied: mouse *Irf6*/*Grhl3* (Mus musculus), zebrafish *irf6*/*grhl3* (Danio rerio) and *Xenopus*.
- IRF6's role in periderm is conserved: forced grhl3 expression rescues periderm markers in dnIrf6 zebrafish and Irf6-depleted frogs (PMID 22931925).
- Zoonotic potential: not applicable.
- Orthologous NCBI Gene IDs were not retrieved.

---

## 15. Model Organisms

| Model | Genotype | Phenotype | Recapitulation and limitations | Ref |
|---|---|---|---|---|
| Mouse *Irf6* gene trap null | Irf6−/− | Abnormal skin, limb and craniofacial development including cleft palate. Hyperproliferative epidermis without terminal differentiation. 18% (34/192) of embryos abnormal, all homozygous nulls. Perinatal lethal | Reproduces the cleft and periderm defect. Heterozygotes lack a VWS phenotype, which limits haploinsufficiency modeling | PMID 17041601 ([PMC2082114](https://pmc.ncbi.nlm.nih.gov/articles/PMC2082114)) |
| Mouse *Irf6* R84C knock-in | Irf6^R84C/R84C | "Irf6 is a key determinant of the keratinocyte proliferation-differentiation switch". Genetic interaction with Sfn | Models PPS more than VWS | Richardson 2006, Nat Genet 38:1329, DOI 10.1038/ng1894 |
| Mouse compound *Irf6*/*Jag2* | Irf6+/R84C;Jag2+/ΔDSL | Fully penetrant oral adhesions and cleft palate | Shows convergence of periderm pathways | PMID 19439425 |
| Mouse *Grhl3* null | Grhl3−/− | Fully penetrant spina bifida, skin barrier failure. 17% cleft palate with abnormal oral periderm | Partial cleft recapitulation | DOI 10.1038/nm961; PMID 24360809 |
| Zebrafish dominant-negative Irf6 / maternal-null *irf6* | dnIrf6 RNA; MZ irf6−/− | Periderm loss, epiboly arrest, embryo rupture | Used as a functional assay for GRHL3 and PRKCI variants. Not craniofacial | PMID 22931925; PMID 24360809; PMID 40902599 |
| Dental-epithelium *Irf6* cKO | Irf6 cKO | Variable hypodontia | Models the dental phenotype | search summary; PMID not retrieved |

**Resources:** MGI, ZFIN (e.g., ZDB-PUB-140220-21 for Peyrard-Janvid 2014; ZDB-PUB-250904-8 for the PRKCI study), IMSR.

**Model limitations:**
- Heterozygous IRF6 mice do not show clefts or lip pits.
- Mice have no lip pit equivalent.
- Most models are homozygous, whereas the human disease is heterozygous.

---

## Key gaps
- GeneReviews feature frequencies.
- ClinVar and gnomAD data.
- ICD-11 and MeSH IDs.
- Ontology numeric IDs (deliberately omitted).
- Recent quality-of-life studies specific to VWS.

These could not be retrieved in this session and should be added from NBK1407, ClinVar, gnomAD and the ontology browsers.

### Sources
- [Kondo 2002, PMID 12219090](https://pubmed.ncbi.nlm.nih.gov/12219090/)
- [Peyrard-Janvid 2014, PMID 24360809](https://escholarship.org/uc/item/45g0p0vb)
- [PRKCI 2025, PMID 40902599](https://pubmed.ncbi.nlm.nih.gov/40902599/)
- [de Lima 2009, PMID 19282774 (PMC2789395)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2789395)
- [Leslie 2013, PMID 23949966](https://iro.uiowa.edu/esploro/outputs/journalArticle/Search-for-genetic-modifiers-of-IRF6/9984025364202771)
- [Fakhouri 2014 (PMC3990169)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3990169)
- [Rahimov 2008, PMID 18836445 (PMC2691688)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2691688)
- [Mangold 2016, PMID 27018475 (PMC4833214)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4833214)
- [Ingraham 2006, PMID 17041601 (PMC2082114)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2082114)
- [Richardson 2006 (Nature Genetics)](https://www.nature.com/articles/ng1894)
- [Richardson 2009, PMID 19439425 (PMC2701335)](https://pmc.ncbi.nlm.nih.gov/articles/PMC2701335)
- [de la Garza 2013, PMID 22931925 (PMC3541433)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3541433)
- [Kwa 2014, RIPK4–IRF6 (PMC4223312)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4223312)
- [Lip pit systematic review, PMID 29089202](https://read.qxmd.com/read/29089202/)
- [VWS speech outcomes, PMID 31058728](https://read.qxmd.com/read/31058728/)
- [Finnish VWS cohort](https://medicaljournalssweden.se/JPHS/article/view/46485)
- [MedlinePlus: Van der Woude syndrome](https://medlineplus.gov/genetics/condition/van-der-woude-syndrome/)
- [MedGen C0175697](https://www.ncbi.nlm.nih.gov/medgen/C0175697)
- [GeneReviews NBK1407 (PMID 20301581)](https://www.ncbi.nlm.nih.gov/books/NBK1407/)
- [PhenoDis / Orphanet mirror](https://iegext02.helmholtz-munich.de/phenodis/disease/show/6984)
- [NORD: IRF6-related disorders](https://rarediseases.org/rare-diseases/irf6-related-disorders/)
- [Review on VWS penetrance and expressivity (PMC4755791)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4755791)
- [Review on Irf6 oral adhesions (PMC8514984)](https://pmc.ncbi.nlm.nih.gov/articles/PMC8514984)
- [Irf6/Jag2 compound heterozygote summary (PMC5552062)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5552062)
- [Zucchero 2004 (NEJM)](https://www.ovid.com/journals/nejm/pdf/10.1056/nejmoa032909~interferon-regulatory-factor-6-irf6-gene-variants-and-the)
- [Emory news on PRKCI](https://med.emory.edu/departments/human-genetics/news/elc_van_der_woude.html)

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 29 |
| Resolved | 28 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| Quoted claims checked | 11 |
| Quoted claims found in source | 6 |
| Quoted claims **not** found in source | 5 |
| References weighed for topical relevance | 28 |
| On topic | 22 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `PMID:31058728` (6 mentions) - Identifier did not resolve to a record

### Quotes not found in the cited source

Searched the abstract, any retrieved full text, and the title. A quote drawn from a part of the paper that was not retrieved will appear here too, so check before treating one as invented:

Every one of these was searched against an abstract alone, with no full text retrieved - marked *abstract only* below. Where full text can be fetched, re-running with it will settle them; where the source publishes only a summary to PubMed, as GeneReviews chapters do, it will not, and the quote has to be checked by hand against the chapter itself.

- `PMID:12219090` *(abstract only)*: "45 additional unrelated families affected with VWS and 13 families with PPS"
  - closest text in source: "Subsequently, we identified mutations in IRF6 in 45 additional unrelated families affected with VWS and distinct mutations in 13 families affected with PPS"
- `PMID:19282774` *(abstract only)*: "Mutations were identified in IRF6 exons in 68% of families in both VWS collections and in 97% of families with PPS"
  - closest text in source: "RESULTS: We identified mutations in interferon regulatory factor 6 exons in 68% of families in both Van der Woude collections and in 97% of families with popliteal pterygium syndrome"
- `PMC:PMC2789395` *(abstract only)*: "Mutations were identified in IRF6 exons in 68% of families in both VWS collections and in 97% of families with PPS"
  - closest text in source: "RESULTS: We identified mutations in interferon regulatory factor 6 exons in 68% of families in both Van der Woude collections and in 97% of families with popliteal pterygium syndrome"
- `PMC:PMC4755791` *(abstract only)*: "variable expressivity and incomplete penetrance in VWS suggests unidentified genetic and/or environmental modifiers"
  - closest text in source: "The literature suggests that AP-2alpha, IRF6 and GRHL3 are part of a pathway that is essential for lip and palate development"
- `PMC:PMC8514984` *(abstract only)*: "are believed to hinder palatal shelf elevation during palatogenesis, resulting in orofacial clefts"
  - Text part not found as substring: 'are believed to hinder palatal shelf elevation during palatogenesis, resulting in orofacial clefts' (note: only abstract available for PMID:34660580, full text may contain this excerpt)

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 4 |
| Resolved | 3 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 1 |

### Prefixes with no resolver

Terms carrying these prefixes were not checked either way, because no configured ontology covers them. An unrecognised prefix may name an ontology this run could not reach as easily as one that does not exist, so nothing here is evidence of fabrication: `ORPHA`.

3 of 4 terms resolved to a current term; the rest could not be looked up either way.