---
provider: falcon
model: Edison Scientific Literature
cached: false
start_time: '2026-06-04T17:57:10.016607'
end_time: '2026-06-04T18:29:52.932050'
duration_seconds: 1962.92
template_file: templates/disease_pathophysiology_research.md
template_variables:
  disease_name: Lichtenstein-Knorr Syndrome
  mondo_id: ''
  category: Mendelian
provider_config:
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    temperature: 0.1
    max_embedded_images: 8
citation_count: 36
artifact_count: 4
artifact_sources:
  edison_answer_artifacts: 3
  edison_message_content: 1
artifacts:
- filename: artifact-00.md
  path: Lichtenstein-Knorr_Syndrome-deep-research-falcon_artifacts/artifact-00.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-00
- filename: artifact-01.md
  path: Lichtenstein-Knorr_Syndrome-deep-research-falcon_artifacts/artifact-01.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-01
- filename: artifact-02.md
  path: Lichtenstein-Knorr_Syndrome-deep-research-falcon_artifacts/artifact-02.md
  media_type: text/markdown
  source: edison_answer_artifacts
  data_storage_id: null
  description: Edison artifact artifact-02
- filename: image-1.png
  path: Lichtenstein-Knorr_Syndrome-deep-research-falcon_artifacts/image-1.png
  media_type: image/png
  source: edison_message_content
  data_storage_id: null
  description: "## Context ID: pqac-00000020 Figure 1 presents phenotype photographs\
    \ (A\u2013H) and brain MRI scans (I\u2013L and I'\u2013L') of affected individuals.\
    \ Panels I\u2013K and I'\u2013K' sho"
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
## Comprehensive Research Report: Lichtenstein–Knorr Syndrome (SNX14-related SCAR20)
### Executive summary
Lichtenstein–Knorr syndrome is now commonly operationalized in the contemporary genetics literature as **SNX14-related autosomal recessive spinocerebellar ataxia 20 (SCAR20; OMIM 616354)**, a childhood-onset syndromic neurodevelopmental/neurodegenerative disorder with progressive cerebellar atrophy/ataxia, severe global developmental delay/intellectual disability, absent or markedly impaired speech, and a distinctive coarse facial gestalt, variably accompanied by seizures, autism-like features, hearing loss, and skeletal anomalies. (thomas2015mutationsinsnx14 pages 1-3, akizu2015biallelicmutationsin pages 21-23, akizu2015biallelicmutationsin pages 3-4)
| Preferred name | Synonyms/alternate names | OMIM disease number | Gene (HGNC symbol) | Inheritance | Key defining features (1 line) | Key references (with DOI/URL and year) |
| Lichtenstein-Knorr syndrome | Spinocerebellar ataxia, autosomal recessive 20; SCAR20; SNX14-related cerebellar ataxia and intellectual disability syndrome; distinctive autosomal-recessive cerebellar ataxia and intellectual disability syndrome (thomas2015mutationsinsnx14 pages 1-3, bryant2018snx14mutationsaffect pages 1-2, maia2020twocompoundheterozygous pages 1-2, levchenko2023homozygousdeepintronic pages 1-2) | OMIM 616354 (maia2020twocompoundheterozygous pages 1-2, levchenko2023homozygousdeepintronic pages 1-2, shao2024compoundheterozygousmutation pages 1-2) | SNX14 (HGNC symbol: SNX14) (thomas2015mutationsinsnx14 pages 1-3, shao2024compoundheterozygousmutation pages 1-2) | Autosomal recessive (thomas2015mutationsinsnx14 pages 1-3, bryant2018snx14mutationsaffect pages 1-2, shao2024compoundheterozygousmutation pages 1-2) | Early-onset progressive cerebellar ataxia/atrophy with severe intellectual disability or developmental delay, absent or markedly impaired speech, relative macrocephaly, coarse facial features, and frequent additional findings such as hypotonia, hearing loss, skeletal anomalies, autism, or seizures (thomas2015mutationsinsnx14 pages 1-3, bryant2018snx14mutationsaffect pages 1-2, maia2020twocompoundheterozygous pages 1-2, levchenko2023homozygousdeepintronic pages 1-2, shao2024compoundheterozygousmutation pages 1-2) | Thomas et al., 2014, AJHG, doi:10.1016/j.ajhg.2014.10.007, https://doi.org/10.1016/j.ajhg.2015.05.010 (reported in retrieved source) (thomas2015mutationsinsnx14 pages 1-3); Bryant et al., 2018, Hum Mol Genet, doi:10.1093/hmg/ddy101, https://doi.org/10.1093/hmg/ddy101 (bryant2018snx14mutationsaffect pages 1-2); Maia et al., 2020, Front Genet, doi:10.3389/fgene.2020.01038, https://doi.org/10.3389/fgene.2020.01038 (maia2020twocompoundheterozygous pages 1-2); Levchenko et al., 2023, Front Genet, doi:10.3389/fgene.2023.1197681, https://doi.org/10.3389/fgene.2023.1197681 (levchenko2023homozygousdeepintronic pages 1-2); Shao et al., 2024, Front Genet, doi:10.3389/fgene.2024.1379366, https://doi.org/10.3389/fgene.2024.1379366 (shao2024compoundheterozygousmutation pages 1-2) |
| MONDO / MeSH / ICD identifiers | not found in retrieved sources (levchenko2023homozygousdeepintronic pages 1-2, thomas2015mutationsinsnx14 pages 1-3) | not found in retrieved sources (levchenko2023homozygousdeepintronic pages 1-2, thomas2015mutationsinsnx14 pages 1-3) | not applicable | not applicable | Cross-ontology identifiers beyond OMIM were not reported in the retrieved evidence set (levchenko2023homozygousdeepintronic pages 1-2, thomas2015mutationsinsnx14 pages 1-3) | Evidence base searched here did not yield MONDO, MeSH, ICD-10, or ICD-11 identifiers in retrieved sources (levchenko2023homozygousdeepintronic pages 1-2, thomas2015mutationsinsnx14 pages 1-3) |
*Table: This table summarizes the main disease names, aliases, OMIM identifier, causal gene, inheritance, and defining clinical features for Lichtenstein-Knorr syndrome / SNX14-related SCAR20. It is useful as a compact reference for disease knowledge-base normalization and synonym mapping.*
## 1. Disease information
### 1.1 Definition and current understanding
Foundational case series established **biallelic SNX14 loss-of-function** as the cause of a distinctive, recognizable recessive syndrome with combined **cerebellar atrophy/ataxia and severe neurodevelopmental impairment**. (thomas2015mutationsinsnx14 pages 1-3, akizu2015biallelicmutationsin pages 21-23)
**Direct abstract quote (foundational genetics)**: Akizu et al. (Nature Genetics, Apr 2015) state: “**Pediatric-onset ataxias often present clinically as developmental delay and intellectual disability, with prominent cerebellar atrophy as a key neuroradiographic finding. Here we describe a new clinically distinguishable recessive syndrome in 12 families with cerebellar atrophy together with ataxia, coarsened facial features and intellectual disability, due to truncating mutations in the sorting nexin gene SNX14** …” and “**Our results characterize a unique ataxia syndrome due to biallelic SNX14 mutations leading to lysosome-autophagosome dysfunction.**” (https://doi.org/10.1038/ng.3256; publication date Apr 2015). (akizu2015biallelicmutationsin pages 1-3)
### 1.2 Key identifiers and nomenclature
* **OMIM disease**: **SCAR20 / Spinocerebellar ataxia, autosomal recessive 20**: **OMIM 616354**. (levchenko2023homozygousdeepintronic pages 1-2, maia2020twocompoundheterozygous pages 1-2)
* **Gene**: **SNX14** (Sorting nexin 14). (thomas2015mutationsinsnx14 pages 1-3)
* **Synonyms in retrieved sources**: “SCAR20,” “autosomal recessive spinocerebellar ataxia 20,” “distinctive autosomal-recessive cerebellar ataxia and intellectual disability syndrome,” and “SNX14-related cerebellar ataxia and intellectual disability syndrome.” (thomas2015mutationsinsnx14 pages 1-3, bryant2018snx14mutationsaffect pages 1-2, levchenko2023homozygousdeepintronic pages 1-2)
**Not found in retrieved sources**: MONDO, MeSH, ICD-10/ICD-11 codes (not captured in the retrieved texts for this run). (levchenko2023homozygousdeepintronic pages 1-2, thomas2015mutationsinsnx14 pages 1-3)
### 1.3 Evidence source type
## 2. Etiology
### 2.1 Primary causal factors
**Genetic etiology (Mendelian)**: biallelic pathogenic variants in **SNX14** cause the disorder, typically via **loss-of-function** (nonsense/frameshift/splice, deletions/rearrangements, and deep intronic pseudo-exon activation). (thomas2015mutationsinsnx14 pages 3-5, akizu2015biallelicmutationsin pages 3-4, levchenko2023homozygousdeepintronic pages 1-2)
### 2.2 Risk factors
* **Founder effect**: In a 96-family childhood-onset recessive cerebellar atrophy cohort, **three families shared SNX14 p.Arg378\*** on a shared haplotype, consistent with a founder allele. (akizu2015biallelicmutationsin pages 3-4)
### 2.3 Protective factors / gene–environment interactions
## 3. Phenotypes
### 3.1 Core phenotype spectrum (with frequencies where available)
### 3.2 Onset and progression
### 3.3 Quality-of-life / functional impact
### 3.4 Suggested HPO terms
*Table: This table maps core phenotypes of SNX14-related SCAR20/Lichtenstein-Knorr syndrome to suggested HPO terms and summarizes frequencies from the Akizu 2015 and Thomas 2014 cohorts where available. It is useful for phenotype curation, ontology annotation, and comparing syndrome-defining features across the two foundational cohorts.*
## 4. Genetic / molecular information
### 4.1 Causal gene and inheritance
* **Causal gene**: **SNX14**. (thomas2015mutationsinsnx14 pages 1-3)
### 4.2 Pathogenic variant classes and examples
**Example population frequency**: SNX14 c.2746-2A>G reported with gnomAD allele frequency **1/245460**. (kim2021twokoreansiblings pages 3-4)
| Akizu et al. (2015) | not in retrieved text | Initial cohort of 96 families with childhood-onset recessive cerebellar atrophy; 81 consanguineous families; identified 16 patients from 8 families with truncating SNX14 variants; later summary table covered 22 affected individuals from 12 families (akizu2015biallelicmutationsin pages 3-4, akizu2015biallelicmutationsin pages 21-23, akizu2015biallelicmutationsin pages 1-3) | Specific family-level HGVS not fully enumerated in retrieved text; study summary reports truncating / loss-of-function biallelic SNX14 variants including recurrent founder p.Arg378* allele in 3 families (akizu2015biallelicmutationsin pages 3-4) | Truncating loss-of-function variants (nonsense/frameshift/splice not individually resolved in retrieved text) (akizu2015biallelicmutationsin pages 3-4, akizu2015biallelicmutationsin pages 1-3) | Biallelic; predominantly homozygous in consanguineous families (akizu2015biallelicmutationsin pages 3-4) | Not stated in retrieved text | Distinct syndromic cerebellar atrophy with coarse facies in all, onset birth-1 year, hypotonia, seizures in ~50% by age 2, hearing loss in ~1/3; patient cells showed engorged lysosomes and slower autophagosome clearance (akizu2015biallelicmutationsin pages 3-4, akizu2015biallelicmutationsin pages 13-21, akizu2015biallelicmutationsin pages 21-23) | Founder allele p.Arg378* on a 1.5 Mb haplotype in 3 families; SNX14 accounted for ~10% of families in this cohort (akizu2015biallelicmutationsin pages 3-4) |
| Levchenko et al. (2023) | not in retrieved text | 2 sisters from a consanguineous family (levchenko2023homozygousdeepintronic pages 1-2) | c.462-589A>G causing pseudo-exon inclusion; protein consequence p.Asp155Valfs*8 (levchenko2023homozygousdeepintronic pages 1-2) | Deep intronic splice-altering variant causing frameshift / premature stop (levchenko2023homozygousdeepintronic pages 1-2) | Homozygous (levchenko2023homozygousdeepintronic pages 1-2) | Not stated in retrieved text | First deep intronic SNX14 case; diagnosis required trio WGS after extensive diagnostic workup and expanded SCAR20 mutational spectrum beyond coding/canonical splice variants (levchenko2023homozygousdeepintronic pages 1-2) | Retrieved text notes 28 pathogenic/likely pathogenic SNX14 variants in ClinVar and >36 patients from 19 families, but no variant-specific population AF (levchenko2023homozygousdeepintronic pages 1-2) |
| Shao et al. (2024) | not in retrieved text | Family with 2 affected children (siblings) and unaffected carrier parents; prenatal ultrasound abnormalities prompted evaluation (shao2024compoundheterozygousmutation pages 1-2) | c.712A>T, p.Arg238Ter and c.2744A>T, p.Gln915Leu (shao2024compoundheterozygousmutation pages 1-2) | Nonsense + missense (shao2024compoundheterozygousmutation pages 1-2) | Compound heterozygous (shao2024compoundheterozygousmutation pages 1-2) | p.Arg238Ter: pathogenic; p.Gln915Leu: VUS (ACMG, as stated) (shao2024compoundheterozygousmutation pages 1-2) | In vitro experiments showed both variants reduced SNX14 expression; phenotype included prenatal skeletal/craniofacial abnormalities, postnatal developmental delay and hypotonia (shao2024compoundheterozygousmutation pages 1-2) | Not stated in retrieved text |
*Table: This table summarizes reported SNX14 disease-causing variants and key genetic evidence for Lichtenstein-Knorr syndrome/SCAR20 from the retrieved literature. It highlights variant class, zygosity, family structure, and notable genotype-phenotype or population observations useful for curation.*
### 4.3 Functional consequence (current consensus)
Most disease-associated alleles are interpreted as producing **loss of normal SNX14 function**, either by truncation, splicing disruption, deletion/rearrangement, or markedly reduced expression. (akizu2015biallelicmutationsin pages 3-4, levchenko2023homozygousdeepintronic pages 1-2, shao2024compoundheterozygousmutation pages 1-2)
### 4.4 Modifier genes / epigenetics
## 5. Environmental information
## 6. Mechanism / pathophysiology
SNX14-related disease has converging evidence for a multi-step mechanism linking organelle homeostasis defects to **selective Purkinje cell vulnerability**.
### 6.1 Lysosome–autophagosome dysfunction (human cells and zebrafish)
Akizu et al. report SNX14 localization to lysosomal compartments and cellular evidence of **engorged lysosomes** and **slower autophagosome clearance** upon starvation, with zebrafish knockdown showing cerebellar tissue loss and autophagosome accumulation. (akizu2015biallelicmutationsin pages 1-3, akizu2015biallelicmutationsin pages 13-21, akizu2015biallelicmutationsin pages 21-23)
### 6.2 ER–lipid droplet contact biology and lipid homeostasis (cell biology)
Mechanistic studies place SNX14 at the intersection of ER and lipid droplet (LD) biology:
* SNX14 is described as an **ER-localized/anchored protein** implicated in ER-associated neutral lipid metabolism and lipid droplet association. (bryant2018snx14mutationsaffect pages 1-2, bryant2018snx14mutationsaffect pages 10-10)
* Proximity labeling work indicates SNX14 promotes LD biogenesis during fatty acid flux and functionally interacts with the fatty acid desaturase **SCD1**; SCD1 overexpression rescues specific lipotoxic phenotypes. (datta2020snx14proximitylabeling pages 1-2)
### 6.3 Selective cerebellar vulnerability and lipidomic signatures (2024 JCI Insight)
**Direct abstract quote (recent 2024 primary research)**: Zhou et al. (JCI Insight; accepted Apr 5, 2024; published Apr 16, 2024; https://doi.org/10.1172/jci.insight.168594) report: “**Here, we show that cerebellar neurodegeneration caused by Sorting Nexin 14 (SNX14) deficiency is associated with lipid homeostasis defects** …” and “**predegenerating SNX14-deficient cerebella show a unique accumulation of acylcarnitines and depletion of triglycerides** …” while “**cerebellar Purkinje cells (PCs) are selectively vulnerable to SNX14 deficiency while forebrain regions preserve their neuronal content.**” (zhou2024alteredlipidhomeostasis pages 1-2)
### 6.4 Axonal microtubule organization and mitochondrial transport; pharmacologic rescue (2021 mouse models)
**Direct abstract quote (therapeutic-direction mechanistic model)**: Zhang et al. (National Science Review; advance access 10 Feb 2021; https://doi.org/10.1093/nsr/nwab024) report that SNX14 deficiency “**disrupted microtubule organization and mitochondrial transport in axons**” and that “**The antiepileptic drug valproate ameliorated motor deficits and cerebellar degeneration in Snx14-deficient mice via the restoration of mitochondrial transport and function in Purkinje cells.**” (zhang2021snx14deficiencyinduceddefective pages 1-2)
### 6.5 Causal chain (integrated view)
1) **Biallelic SNX14 loss-of-function** → 2) disturbed **lysosome–autophagy** and/or **ER–LD lipid handling** (cholesterol/neutral lipid imbalance; saturated FA lipotoxicity) → 3) tissue-specific lipid dysregulation (e.g., cerebellar acylcarnitine accumulation and triglyceride depletion) and organelle stress (lysosome enlargement, ER enlargement) → 4) disruption of axonal processes (microtubule/mitochondrial transport) and impaired energetic homeostasis → 5) **selective Purkinje cell degeneration** → 6) progressive cerebellar atrophy and clinical ataxia with severe neurodevelopmental disability. (akizu2015biallelicmutationsin pages 13-21, datta2020snx14proximitylabeling pages 1-2, zhou2024alteredlipidhomeostasis pages 1-2, zhang2021snx14deficiencyinduceddefective pages 1-2)
### 6.6 Ontology suggestions (mechanism annotation)
## 7. Anatomical structures affected
### 7.1 Primary organs/systems
### 7.2 Neuroimaging corroboration (with figure evidence)
## 8. Temporal development (natural history)
### 8.1 Onset
### 8.2 Progression
## 9. Inheritance and population
### 9.1 Epidemiology
### 9.2 Consanguinity and founder effects
In a 96-family cohort with childhood-onset recessive cerebellar atrophy, parental consanguinity was common and **SNX14 explained ~10% of families**; a **p.Arg378\*** founder haplotype was observed in three families. (akizu2015biallelicmutationsin pages 3-4)
## 10. Diagnostics
### 10.1 Clinical suspicion and imaging
### 10.2 Genetic testing strategy and real-world implementation
### 10.3 Differential diagnosis considerations
## 11. Outcome / prognosis
## 12. Treatment
### 12.1 Current standard of care (evidence in retrieved sources)
### 12.2 Experimental / emerging therapy signals
### 12.3 Suggested MAXO terms (management annotation; suggested)
## 13. Prevention
## 14. Other species / natural disease
A naturally occurring **canine** disorder in the Hungarian Vizsla associated with an SNX14 splice donor variant is cited as producing progressive ataxia and Purkinje degeneration, supporting cross-species relevance of SNX14 in cerebellar integrity. (bryant2018snx14mutationsaffect pages 1-2, kim2021twokoreansiblings pages 4-5)
## 15. Model organisms
### 15.1 Zebrafish
Zebrafish snx14 knockdown recapitulates key disease-relevant features including cerebellar/hindbrain pathology, autophagosome accumulation, and apoptosis, with rescue by human SNX14 mRNA in reported experiments. (akizu2015biallelicmutationsin pages 21-23)
### 15.2 Mouse
### 15.3 Comparative mechanism conservation
Across species and model systems, SNX14 function converges on **organelle homeostasis** (lysosome/autophagy and ER–LD lipid handling) and **Purkinje cell vulnerability**. (akizu2015biallelicmutationsin pages 13-21, datta2020snx14proximitylabeling pages 1-2, zhou2024alteredlipidhomeostasis pages 1-2)
## Recent developments (prioritizing 2023–2024)
## Limitations of this report (due to retrieved-source constraints)
* Cross-ontology identifiers (MONDO/MeSH/ICD) were not captured in the retrieved evidence set.
## Key primary references (URLs; dates)
* Akizu et al. Nature Genetics. “Biallelic mutations in SNX14 cause a syndromic form of cerebellar atrophy and lysosome-autophagosome dysfunction.” **Apr 2015**. https://doi.org/10.1038/ng.3256 (akizu2015biallelicmutationsin pages 1-3)
* Thomas et al. American Journal of Human Genetics. “Mutations in SNX14 Cause a Distinctive Autosomal-Recessive Cerebellar Ataxia and Intellectual Disability Syndrome.” (PMID **25439728**; table/figure evidence in retrieved text). (akizu2015biallelicmutationsin pages 11-13, thomas2015mutationsinsnx14 pages 1-3)
* Zhang et al. National Science Review. “SNX14 deficiency-induced defective axonal mitochondrial transport in Purkinje cells … reversed by valproate.” **Advance access 10 Feb 2021**. https://doi.org/10.1093/nsr/nwab024 (zhang2021snx14deficiencyinduceddefective pages 1-2)
* Zhou et al. JCI Insight. “Altered lipid homeostasis is associated with cerebellar neurodegeneration in SNX14 deficiency.” **Published 16 Apr 2024**. https://doi.org/10.1172/jci.insight.168594 (zhou2024alteredlipidhomeostasis pages 1-2)
## Artifacts
