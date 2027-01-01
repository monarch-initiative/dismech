---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-06-04T10:33:22.825845'
end_time: '2026-06-04T11:04:39.557651'
duration_seconds: 1876.73
template_file: templates/disease_pathophysiology_research.md
template_variables:
  disease_name: Temtamy Syndrome
  mondo_id: ''
  category: Mendelian
provider_config:
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
citation_count: 42
artifact_count: 4
artifact_sources:
  edison_answer_artifacts: 3
  edison_message_content: 1
artifacts:
- filename: artifact-00.md
  path: Temtamy_Syndrome-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: artifact-01.md
  path: Temtamy_Syndrome-deep-research-falcon_artifacts/artifact-01.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-01
- filename: artifact-02.md
  path: Temtamy_Syndrome-deep-research-falcon_artifacts/artifact-02.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-02
- filename: image-1.png
  path: Temtamy_Syndrome-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: '## Context ID: pqac-00000026 Table I, split into two parts for clarity,
    summarizes the frequencies of clinical features and C12orf57 variants from a literature '
---
## Question
# Disease Characteristics Research Template
## Target Disease
- **MONDO ID:**  (if available)
## Research Objectives
### 1. Disease Information
> **Search first:** OMIM, Orphanet, ICD-10/ICD-11, MeSH, PubMed
- What are the key identifiers? (OMIM, Orphanet, ICD-10/ICD-11, MeSH, Mondo)
### 2. Etiology
### 3. Phenotypes
> **Search first:** HPO (Human Phenotype Ontology), OMIM, Orphanet, PubMed, clinicaltrials.gov, MedDRA, SNOMED CT, DECIPHER, LOINC
  > For symptoms/signs: HPO, OMIM, Orphanet, PubMed
  > **Search first:** OMIM, Orphanet, HPO, PubMed
### 4. Genetic/Molecular Information
- **Causal Genes**: Gene mutations or chromosomal abnormalities responsible for disease (gene symbols, OMIM IDs)
  > **Search first:** OMIM, ClinVar, HGMD, Ensembl, NCBI Gene
  - Affected genes (gene symbols, HGNC IDs)
    > **Search first:** OMIM, NCBI Gene, Ensembl, HGNC, UniProt, GeneCards
### 5. Environmental Information
### 6. Mechanism / Pathophysiology
  > **Search first:** BRENDA, UniProt, KEGG, OMIM, PubMed
### 7. Anatomical Structures Affected
  > **Search first:** Uberon, FMA (Foundational Model of Anatomy), OMIM, HPO, ICD-11, MeSH, SNOMED CT
### 8. Temporal Development
  > **Search first:** OMIM, Orphanet, HPO, PubMed
  > **Search first:** Disease registries, longitudinal cohort databases, natural history studies, PubMed, Orphanet, OMIM
### 9. Inheritance and Population
    > **Search first:** OMIM, Orphanet, ClinVar, GTR (Genetic Testing Registry)
    > **Search first:** ClinVar, OMIM, PubMed, ClinGen
    > **Search first:** OMIM, ClinVar, PubMed
    > **Search first:** OMIM, PubMed (especially for repeat expansion disorders)
    > **Search first:** ClinVar, OMIM, genetic counseling literature, PubMed
    > **Search first:** OMIM, population studies, genetic counseling resources
    > **Search first:** Disease registries, OMIM, PubMed, epidemiological databases
### 10. Diagnostics
    > **Search first:** GTR, ClinVar, OMIM, GeneMatcher
    > **Search first:** GTR, ClinVar, OMIM, GeneReviews
### 11. Outcome/Prognosis
### 12. Treatment
### 13. Prevention
### 14. Other Species / Natural Disease
### 15. Model Organisms
## Citation Requirements
## Output Format
- Ontology term suggestions (HPO, GO, CL, UBERON, CHEBI, MAXO, MONDO) where applicable
- Gene/protein annotations (HGNC, GO terms)
## Output
# Disease Characteristics Research Template
## Target Disease
- **MONDO ID:**  (if available)
## Research Objectives
### 1. Disease Information
> **Search first:** OMIM, Orphanet, ICD-10/ICD-11, MeSH, PubMed
- What are the key identifiers? (OMIM, Orphanet, ICD-10/ICD-11, MeSH, Mondo)
### 2. Etiology
### 3. Phenotypes
> **Search first:** HPO (Human Phenotype Ontology), OMIM, Orphanet, PubMed, clinicaltrials.gov, MedDRA, SNOMED CT, DECIPHER, LOINC
  > For symptoms/signs: HPO, OMIM, Orphanet, PubMed
  > **Search first:** OMIM, Orphanet, HPO, PubMed
### 4. Genetic/Molecular Information
- **Causal Genes**: Gene mutations or chromosomal abnormalities responsible for disease (gene symbols, OMIM IDs)
  > **Search first:** OMIM, ClinVar, HGMD, Ensembl, NCBI Gene
  - Affected genes (gene symbols, HGNC IDs)
    > **Search first:** OMIM, NCBI Gene, Ensembl, HGNC, UniProt, GeneCards
### 5. Environmental Information
### 6. Mechanism / Pathophysiology
  > **Search first:** BRENDA, UniProt, KEGG, OMIM, PubMed
### 7. Anatomical Structures Affected
  > **Search first:** Uberon, FMA (Foundational Model of Anatomy), OMIM, HPO, ICD-11, MeSH, SNOMED CT
### 8. Temporal Development
  > **Search first:** OMIM, Orphanet, HPO, PubMed
  > **Search first:** Disease registries, longitudinal cohort databases, natural history studies, PubMed, Orphanet, OMIM
### 9. Inheritance and Population
    > **Search first:** OMIM, Orphanet, ClinVar, GTR (Genetic Testing Registry)
    > **Search first:** ClinVar, OMIM, PubMed, ClinGen
    > **Search first:** OMIM, ClinVar, PubMed
    > **Search first:** OMIM, PubMed (especially for repeat expansion disorders)
    > **Search first:** ClinVar, OMIM, genetic counseling literature, PubMed
    > **Search first:** OMIM, population studies, genetic counseling resources
    > **Search first:** Disease registries, OMIM, PubMed, epidemiological databases
### 10. Diagnostics
    > **Search first:** GTR, ClinVar, OMIM, GeneMatcher
    > **Search first:** GTR, ClinVar, OMIM, GeneReviews
### 11. Outcome/Prognosis
### 12. Treatment
### 13. Prevention
### 14. Other Species / Natural Disease
### 15. Model Organisms
## Citation Requirements
## Output Format
- Ontology term suggestions (HPO, GO, CL, UBERON, CHEBI, MAXO, MONDO) where applicable
- Gene/protein annotations (HGNC, GO terms)
# Temtamy Syndrome — Disease Characteristics Research Report (Mendelian)
## Scope note / disambiguation
The label **“Temtamy syndrome”** is used in the literature for *at least two distinct Mendelian entities* with different causal genes and phenotypes: (1) **C12orf57-related Temtamy syndrome (MIM 218340)** with neurodevelopmental/brain and ocular abnormalities, and (2) **Temtamy preaxial brachydactyly syndrome (TPBS; MIM 605282)** due to **CHSY1**, a limb/digit malformation syndrome. Because the user request names only “Temtamy Syndrome” (without specifying which), this report covers **both**, while treating **C12orf57-related Temtamy syndrome (MIM 218340)** as the primary entity because it is explicitly called “Temtamy syndrome” in modern genetic case-series literature. (wang2020temtamysyndromecaused pages 1-2, li2010temtamypreaxialbrachydactyly pages 1-2)
| Temtamy syndrome (MIM 218340) | C12orf57-related Temtamy syndrome; Temtamy syndrome of corpus callosum and ocular abnormalities; autosomal recessive syndromic developmental encephalopathy/intellectual disability with callosal and ocular anomalies | **C12orf57** | Autosomal recessive; recurrent founder-like start-codon variant reported in multiple Arab families; compound heterozygous cases also described (akizu2013wholeexomesequencingidentifies pages 2-4, platzer2014exomesequencingidentifies pages 3-5) | Global developmental delay/intellectual disability, epilepsy/seizures (often early-onset, sometimes refractory), corpus callosum hypoplasia/agenesis, autistic features, hypotonia, ocular anomalies including optic/chorioretinal coloboma or microphthalmia, dysmorphic facial features (akizu2013wholeexomesequencingidentifies pages 2-4, akizu2013wholeexomesequencingidentifies pages 5-7, platzer2014exomesequencingidentifies pages 3-5, wang2020temtamysyndromecaused pages 4-6) | Akizu et al., 2013, *Am J Hum Genet* (akizu2013wholeexomesequencingidentifies pages 2-4, akizu2013wholeexomesequencingidentifies pages 5-7); Platzer et al., 2014, *Am J Med Genet A* (platzer2014exomesequencingidentifies pages 3-5, platzer2014exomesequencingidentifies pages 2-3); Wang et al., 2020, *Exp Ther Med* (wang2020temtamysyndromecaused pages 1-2, wang2020temtamysyndromecaused pages 4-6, wang2020temtamysyndromecaused pages 2-4) | https://doi.org/10.1016/j.ajhg.2013.02.004; https://doi.org/10.1002/ajmg.a.36592; https://doi.org/10.3892/etm.2019.8183 | 2013-03; 2014-08; 2020-11 |
| Temtamy preaxial brachydactyly syndrome (TPBS; MIM 605282) | Temtamy preaxial brachydactyly syndrome; autosomal recessive syndromic brachydactyly distinct from C12orf57-related Temtamy syndrome; characterized by bilateral symmetric preaxial digital anomalies | **CHSY1** | Autosomal recessive, typically in consanguineous families (li2010temtamypreaxialbrachydactyly pages 1-2, li2010temtamypreaxialbrachydactyly pages 2-4, li2010temtamypreaxialbrachydactyly pages 4-5) | Bilateral symmetric preaxial brachydactyly, hyperphalangism/symphalangism, duplicated phalanges or metatarsals, short/deviated thumbs and halluces, syndactyly, facial dysmorphism, dental anomalies, sensorineural hearing loss, growth retardation/short stature; additional skeletal anomalies such as radio-ulnar synostosis and carpal/tarsal fusions (li2010temtamypreaxialbrachydactyly pages 1-2, li2010temtamypreaxialbrachydactyly pages 5-7, li2010temtamypreaxialbrachydactyly pages 2-4, sher2014anovelchsy1 pages 2-4, li2010temtamypreaxialbrachydactyly pages 4-5) | Li et al., 2010, *Am J Hum Genet* (li2010temtamypreaxialbrachydactyly pages 1-2, li2010temtamypreaxialbrachydactyly pages 5-7, li2010temtamypreaxialbrachydactyly pages 2-4, li2010temtamypreaxialbrachydactyly pages 4-5); Tian et al., 2010, *Am J Hum Genet* (tian2010lossofchsy1 pages 9-10); Sher & Naeem, 2014, *Eur J Med Genet* (sher2014anovelchsy1 pages 4-4, sher2014anovelchsy1 pages 2-4) | https://doi.org/10.1016/j.ajhg.2010.10.003; https://doi.org/10.1016/j.ajhg.2010.11.005; https://doi.org/10.1016/j.ejmg.2013.11.001 | 2010-12; 2010-12; 2014-01 |
## Target Disease
- **MONDO ID:** Not available from the retrieved sources in this run.
## 1. Disease Information
### 1.1 Concise overview
**C12orf57-related Temtamy syndrome (MIM 218340)** is an **extremely rare autosomal recessive** syndromic neurodevelopmental disorder characterized by **global developmental delay / intellectual disability**, **epilepsy**, frequent **corpus callosum hypoplasia/agenesis**, and variable **ocular anomalies including coloboma**, often with **autistic features**, hypotonia, and dysmorphic facial features. (wang2020temtamysyndromecaused pages 1-2, akizu2013wholeexomesequencingidentifies pages 2-4, platzer2014exomesequencingidentifies pages 3-5)
**Temtamy preaxial brachydactyly syndrome (TPBS; MIM 605282)** is an **autosomal recessive** multiple-congenital-anomaly syndrome with hallmark **bilateral symmetric preaxial brachydactyly and hyperphalangism**, frequently accompanied by hearing loss, dental anomalies, craniofacial dysmorphism, and growth retardation; it is caused by **loss-of-function mutations in CHSY1**. (li2010temtamypreaxialbrachydactyly pages 1-2, li2010temtamypreaxialbrachydactyly pages 5-7, li2010temtamypreaxialbrachydactyly pages 4-5)
### 1.2 Key identifiers and synonyms (from retrieved sources)
- **C12orf57-related Temtamy syndrome:** reported as **“Temtamy syndrome (MIM 218340)”** in case-series literature. (wang2020temtamysyndromecaused pages 1-2, alfiya2022c12orf57pathogenicvariants pages 1-3)
- **TPBS:** **“Temtamy preaxial brachydactyly syndrome (MIM 605282)”**. (li2010temtamypreaxialbrachydactyly pages 1-2)
- “Syndromic form of intellectual disability characterized by agenesis/hypoplasia of the corpus callosum, optic/chorioretinal coloboma, and intractable seizures” (used to describe C12orf57-related disease). (platzer2014exomesequencingidentifies pages 1-2)
### 1.3 Evidence types
- **Individual case reports** (e.g., a Chinese patient with a novel C12orf57 start-codon variant) (wang2020temtamysyndromecaused pages 1-2)
## 2. Etiology
### 2.1 Disease causal factors
#### A) C12orf57-related Temtamy syndrome (MIM 218340)
- **Cause:** biallelic pathogenic variants in **C12orf57**, frequently affecting the **translation initiation codon** (start-loss). (wang2020temtamysyndromecaused pages 1-2, akizu2013wholeexomesequencingidentifies pages 2-4)
#### B) TPBS (MIM 605282)
- **Cause:** biallelic loss-of-function variants in **CHSY1**, encoding chondroitin synthase 1. (li2010temtamypreaxialbrachydactyly pages 1-2, li2010temtamypreaxialbrachydactyly pages 5-7)
### 2.2 Risk factors
- **Consanguinity / endogamy** is repeatedly observed in reported C12orf57 cases; in a compiled review of 56 patients, **49/56 (87.7%)** were from consanguineous families. (wang2020temtamysyndromecaused pages 2-4)
### 2.3 Protective factors / gene–environment interactions
## 3. Phenotypes
### 3.1 C12orf57-related Temtamy syndrome: phenotype spectrum (with frequencies)
*Table: This table summarizes the main reported phenotypes of C12orf57-related Temtamy syndrome using frequencies from Wang 2020 and Platzer 2014, with related HPO suggestions. It is useful for structured phenotype annotation and for comparing feature prevalence across published case series.*
### 3.2 Age of onset, progression, severity
- C12orf57-related disease is typically **early onset**. In the Platzer aggregated series, where specified, seizure onset occurred by **≤3 years** (9/9). (platzer2014exomesequencingidentifies pages 3-5)
### 3.3 TPBS: phenotype spectrum (qualitative)
### 3.4 Quality-of-life impact
No standardized QoL instruments (e.g., EQ-5D, PROMIS) were identified in retrieved sources. However, the high rates of **absent speech**, **severe ID**, and **refractory seizures** indicate substantial functional impact in C12orf57-related disease. (wang2020temtamysyndromecaused pages 2-4, platzer2014exomesequencingidentifies pages 3-5)
## 4. Genetic / Molecular Information
### 4.1 Causal genes
- **C12orf57** (Temtamy syndrome; MIM 218340). (wang2020temtamysyndromecaused pages 1-2, akizu2013wholeexomesequencingidentifies pages 2-4)
- **CHSY1** (TPBS; MIM 605282). (li2010temtamypreaxialbrachydactyly pages 1-2)
### 4.2 Pathogenic variants (examples with evidence)
| Temtamy syndrome (C12orf57-related) | C12orf57 | c.1A>G; p.Met1? / p.M1V | Start-loss / initiator codon variant | Homozygous in multiple consanguineous Arab families; segregated with disease under AR inheritance; absent from >1,400 exomes and ethnically matched controls in Akizu; recurrent in Arab patients and suggested founder effect; functional data show AUG→GUG can still initiate translation but with markedly reduced protein levels; 2024 ASD study again found the homozygous variant in affected brothers (akizu2013wholeexomesequencingidentifies pages 2-4, akizu2013wholeexomesequencingidentifies pages 5-7, alsarraj2024thegeneticlandscape pages 10-11, platzer2014exomesequencingidentifies pages 3-5, alfiya2022c12orf57pathogenicvariants pages 3-4) | Akizu et al., 2013; Platzer et al., 2014; Al-Sarraj et al., 2024; Alfiya et al., 2022 | https://doi.org/10.1016/j.ajhg.2013.02.004; https://doi.org/10.1002/ajmg.a.36592; https://doi.org/10.3389/fgene.2024.1363849; https://doi.org/10.1007/s12041-022-01371-0 |
| Temtamy syndrome (C12orf57-related) | C12orf57 | c.3G>C; p.Met1Ile | Start-loss / start-codon variant | Novel homozygous variant in a Chinese boy; segregated with AR inheritance and full penetrance in pedigree; predicted to abolish translation / cause loss of function; expanded ethnic spectrum beyond predominantly Middle Eastern cases (wang2020temtamysyndromecaused pages 1-2, wang2020temtamysyndromecaused pages 4-6, wang2020temtamysyndromecaused pages 2-4) | Wang et al., 2020 | https://doi.org/10.3892/etm.2019.8183 |
| Temtamy syndrome (C12orf57-related) | C12orf57 | c.184C>T; p.Gln62* | Nonsense / stop-gain | Novel nonsense allele reported in trans with c.1A>G in two siblings from nonconsanguineous German parents; compound heterozygous loss-of-function genotype confirmed by parental studies; associated with severe ID, callosal hypoplasia, chorioretinal coloboma, and intractable seizures (platzer2014exomesequencingidentifies pages 3-5, platzer2014exomesequencingidentifies pages 1-2, platzer2014exomesequencingidentifies pages 2-3) | Platzer et al., 2014 | https://doi.org/10.1002/ajmg.a.36592 |
| Temtamy syndrome (C12orf57-related) | C12orf57 | c.C43T; p.Q15X | Nonsense / stop-gain | Premature stop codon; reported as compound heterozygous with c.1A>G in a South Indian child; Sanger-confirmed in proband and parents; interpreted as truncating loss-of-function under ACMG framework (alfiya2022c12orf57pathogenicvariants pages 3-4, alfiya2022c12orf57pathogenicvariants pages 4-5) | Alfiya et al., 2022 | https://doi.org/10.1007/s12041-022-01371-0 |
| Temtamy preaxial brachydactyly syndrome (TPBS) | CHSY1 | c.14delG; p.G5AfsX30 | Frameshift | Homozygous LOF allele in TPBS families; cosegregated with autosomal recessive disease; predicted truncation / nonfunctional protein (li2010temtamypreaxialbrachydactyly pages 5-7, li2010temtamypreaxialbrachydactyly pages 4-5) | Li et al., 2010 | https://doi.org/10.1016/j.ajhg.2010.10.003 |
| Temtamy preaxial brachydactyly syndrome (TPBS) | CHSY1 | c.55-84del30; p.G19_L28del | In-frame deletion | Reported exon 1 pathogenic deletion in TPBS; part of recurrent CHSY1 loss-of-function spectrum in consanguineous families; absent from controls in original study (li2010temtamypreaxialbrachydactyly pages 1-2, li2010temtamypreaxialbrachydactyly pages 2-4, li2010temtamypreaxialbrachydactyly pages 4-5) | Li et al., 2010 | https://doi.org/10.1016/j.ajhg.2010.10.003 |
| Temtamy preaxial brachydactyly syndrome (TPBS) | CHSY1 | c.205C>T; p.Q69X | Nonsense | Protein-truncating LOF allele identified in TPBS families with AR segregation; supports CHSY1 haploinsufficiency is not mechanism, but biallelic loss is pathogenic (li2010temtamypreaxialbrachydactyly pages 1-2, li2010temtamypreaxialbrachydactyly pages 5-7, li2010temtamypreaxialbrachydactyly pages 4-5) | Li et al., 2010 | https://doi.org/10.1016/j.ajhg.2010.10.003 |
| Temtamy preaxial brachydactyly syndrome (TPBS) | CHSY1 | c.321-3C>G | Splice-site | Acceptor splice variant causing exon 2 skipping, frameshift and premature truncation; strong functional evidence for loss of function (li2010temtamypreaxialbrachydactyly pages 5-7) | Li et al., 2010 | https://doi.org/10.1016/j.ajhg.2010.10.003 |
| Temtamy preaxial brachydactyly syndrome (TPBS) | CHSY1 | c.1616C>G; p.P539R | Missense | Affects highly conserved residue in CHSY1; interpreted as deleterious and disruptive of protein function; part of pathogenic CHSY1 spectrum in TPBS (li2010temtamypreaxialbrachydactyly pages 5-7, sher2014anovelchsy1 pages 2-4) | Li et al., 2010 | https://doi.org/10.1016/j.ajhg.2010.10.003 |
| Temtamy preaxial brachydactyly syndrome (TPBS) | CHSY1 | c.1897G>A; p.D633N | Missense | Homozygous in Pakistani family; parents heterozygous carriers; absent in 100 matched controls; alters conserved Asp633 within DXD motif required for glycosyltransferase activity, supporting enzymatic loss of function (sher2014anovelchsy1 pages 4-4, sher2014anovelchsy1 pages 2-4) | Sher & Naeem, 2014 | https://doi.org/10.1016/j.ejmg.2013.11.001 |
*Table: This table summarizes key pathogenic variants reported for the two distinct entities often called Temtamy syndrome: C12orf57-related Temtamy syndrome and CHSY1-related Temtamy preaxial brachydactyly syndrome. It highlights variant class, segregation, founder evidence, and functional support using only the gathered evidence snippets.*
**Notable quantitative variant statistics (C12orf57-related):**
- For C12orf57 start-codon variant **c.1A>G**, Akizu showed the mutant AUG→GUG start can still initiate translation but produces **markedly reduced protein levels**, consistent with a loss-of-function/hypomorphic mechanism. (akizu2013wholeexomesequencingidentifies pages 5-7)
### 4.3 Modifier genes / epigenetic information
### 4.4 Chromosomal abnormalities (Temtamy-like)
## 5. Environmental Information
## 6. Mechanism / Pathophysiology
### 6.1 C12orf57-related Temtamy syndrome (proposed mechanism; limited mechanistic detail available)
1. **Biallelic C12orf57 variants** (often start-loss) →
2. **Reduced C12orf57 protein levels** (experimental evidence for c.1A>G) and cytoplasmic localization of the protein →
- A 2024 cerebral organoid/ribosome study (preprint) described C12orf57 as “an important factor for early brain development” and noted that its mRNA contains a **TOP-like element**, making its translation sensitive to ribosome availability and global translation state; this is a mechanistic clue at the level of translational regulation rather than disease-specific causation. (ni2024aninappropriatedecline pages 13-17)
### 6.2 TPBS (CHSY1) mechanism: chondroitin sulfate biosynthesis with BMP/NOTCH crosstalk
1. **Biallelic CHSY1 loss-of-function** →
2. Impaired **chondroitin sulfate biosynthesis** (CHSY1 provides enzymatic activities needed to build CS repeating disaccharides) →
- **BMP signaling:** CHSY1/chsy1 is described as a “potential target of BMP signaling,” with zebrafish data indicating BMP signaling negatively regulates chsy1 expression and BMP pathway perturbations phenocopy chsy1 knockdown. (li2010temtamypreaxialbrachydactyly pages 5-7, li2010temtamypreaxialbrachydactyly pages 1-2)
- **NOTCH signaling:** A separate 2010 study proposed that CHSY1 inhibits NOTCH extracellularly via a Fringe domain and that loss leads to **increased Notch signaling** (e.g., jag2 upregulation; lim1 silencing) contributing to abnormal ossification/patterning. (tian2010lossofchsy1 pages 9-10, tian2010lossofchsy1 pages 8-9)
## 7. Anatomical Structures Affected
### C12orf57-related Temtamy syndrome
### TPBS (CHSY1)
## 8. Temporal Development
### C12orf57-related Temtamy syndrome
### TPBS
## 9. Inheritance and Population
### C12orf57-related Temtamy syndrome
  - Wang 2020 summarized **56** reported patients with C12orf57 pathogenic variants at that time. (wang2020temtamysyndromecaused pages 2-4)
### TPBS
## 10. Diagnostics
### 10.1 Clinical evaluation (C12orf57-related)
### 10.2 Genetic testing
- **Whole-exome sequencing (WES)** is repeatedly used to identify causal C12orf57 variants in affected children and families, with segregation analysis by Sanger sequencing. (wang2020temtamysyndromecaused pages 2-4, akizu2013wholeexomesequencingidentifies pages 2-4)
### 10.3 Differential diagnosis
## 11. Outcome / Prognosis
### C12orf57-related Temtamy syndrome
## 12. Treatment
### 12.1 Pharmacotherapy
- **Antiseizure medications** are the primary disease-directed therapy described. In a single C12orf57-related case report, oxcarbazepine dosing was escalated and the child was reported “seizure-free for 1 month” during follow-up; this illustrates symptomatic management rather than disease modification. (wang2020temtamysyndromecaused pages 1-2)
### 12.2 Supportive/rehabilitative care
### 12.3 Clinical trials / advanced therapeutics
## 13. Prevention
## 14. Other Species / Natural Disease
## 15. Model Organisms
### C12orf57-related Temtamy syndrome
- A 2024 **human cerebral organoid** study (preprint) provides mechanistic context regarding translation sensitivity of TOP-like transcripts including C12orf57, but is not a Temtamy syndrome disease model per se. (ni2024aninappropriatedecline pages 13-17)
### TPBS (CHSY1)
## Recent developments (prioritized 2023–2024)
2. **Variant recurrence in modern cohorts (2024):** A Frontiers in Genetics ASD cohort reports segregation of a homozygous C12orf57 start-codon variant (c.A1G/p.M1V; CADD 21.9) in affected siblings and notes prior reporting in consanguineous Saudi/Kuwaiti patients with global developmental delay, autism, and epilepsy—demonstrating continuing clinical relevance of this recurrent allele in Middle Eastern populations. (alsarraj2024thegeneticlandscape pages 10-11)
3. **Systems-level translational regulation (2024 preprint):** A bioRxiv study suggests C12orf57 is among transcripts with TOP-like motifs whose translation is sensitive to ribosome availability during early neurodevelopment in cerebral organoids. This provides a plausible mechanistic clue for why reduced C12orf57 dosage might be impactful in neurodevelopment, but it does not establish a Temtamy-specific pathway. (ni2024aninappropriatedecline pages 13-17)
4. **High-throughput 5′UTR functional screening (2023 preprint):** A medRxiv study included C12orf57 among genes screened for 5′UTR variant effects on translation, but the authors report they could not validate endogenous protein changes for C12orf57 due to antibody limitations (no correct-sized band), so it does not provide definitive new functional findings for C12orf57. (plassmeyer2023amassivelyparallel pages 21-23, plassmeyer2023amassivelyparallel pages 32-35)
## Real-world applications / implementations
- **Population genetics / founder mutation programs:** The 2024 founder-mutation perspective and the continued observation of recurrent C12orf57 start-codon variants in Middle Eastern pedigrees support the utility of region-specific carrier screening and counseling strategies (conceptual; implementation details not provided in retrieved sources). (marafi2024foundermutationsand pages 4-5, platzer2014exomesequencingidentifies pages 3-5)
## Data gaps / limitations of this report
- MONDO/Orphanet/ICD/MeSH identifiers and prevalence/incidence were not available from the retrieved texts in this run.
- Mechanistic understanding of C12orf57 remains limited; available evidence primarily supports **loss-of-function via reduced protein dosage**, with emerging hints about translation regulation sensitivity. (akizu2013wholeexomesequencingidentifies pages 5-7, ni2024aninappropriatedecline pages 13-17)
## Appendix: Key quoted statements from abstracts / key excerpts (as requested)
- C12orf57 start-codon functional effect: the mutant allele “**was able to produce some protein, although less efficiently than the wild-type**” and “**Cells transduced with the mutant construct show notably reduced protein levels**.” (akizu2013wholeexomesequencingidentifies pages 5-7)
- Founder effect statement (C12orf57 c.1A>G): recurrent observation “**strongly suggests a founder effect within the Arab population**.” (platzer2014exomesequencingidentifies pages 3-5)
## Retrieved figure/table evidence
15. (alfiya2022c12orf57pathogenicvariants pages 1-3): F. Alfiya, Manna Jose, Soumya V. Chandrasekharan, Soumya Sundaram, Madhusoodanan Urulangodi, Bejoy Thomas, Ashalatha Radhakrishnan, Moinak Banerjee, and Ramshekhar N. Menon. C12orf57 pathogenic variants: a unique cause of developmental encephalopathy in a south indian child. Journal of Genetics, Jun 2022. URL: https://doi.org/10.1007/s12041-022-01371-0, doi:10.1007/s12041-022-01371-0. This article has 5 citations and is from a peer-reviewed journal.
19. (alfiya2022c12orf57pathogenicvariants pages 3-4): F. Alfiya, Manna Jose, Soumya V. Chandrasekharan, Soumya Sundaram, Madhusoodanan Urulangodi, Bejoy Thomas, Ashalatha Radhakrishnan, Moinak Banerjee, and Ramshekhar N. Menon. C12orf57 pathogenic variants: a unique cause of developmental encephalopathy in a south indian child. Journal of Genetics, Jun 2022. URL: https://doi.org/10.1007/s12041-022-01371-0, doi:10.1007/s12041-022-01371-0. This article has 5 citations and is from a peer-reviewed journal.
20. (alfiya2022c12orf57pathogenicvariants pages 4-5): F. Alfiya, Manna Jose, Soumya V. Chandrasekharan, Soumya Sundaram, Madhusoodanan Urulangodi, Bejoy Thomas, Ashalatha Radhakrishnan, Moinak Banerjee, and Ramshekhar N. Menon. C12orf57 pathogenic variants: a unique cause of developmental encephalopathy in a south indian child. Journal of Genetics, Jun 2022. URL: https://doi.org/10.1007/s12041-022-01371-0, doi:10.1007/s12041-022-01371-0. This article has 5 citations and is from a peer-reviewed journal.
## Artifacts
![## Context ID: pqac-00000026 Table I, split into two parts for clarity, summarizes the frequencies of clinical features and C12orf57 variants from a literature ](Temtamy_Syndrome-deep-research-falcon_artifacts/image-1.png)
