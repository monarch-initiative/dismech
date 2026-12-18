# Pemphigus vulgaris (MONDO:0008219, OMIM:169610)

## Summary

Pemphigus vulgaris (PV) is an IgG autoantibody-mediated blistering disease of stratified squamous epithelium. **The causal molecular target is DSG3 (desmoglein 3, HGNC:3050, 18q12.1, UniProt P32926, NCBI Gene 1830), with DSG1 (HGNC:3048, UniProt Q02413, NCBI Gene 1828) co-targeted in mucocutaneous disease.** DSG3 is not a mutated gene in PV. There is no Mendelian causal gene, no pathogenic DSG3 variant, and no ClinVar entry that causes the disease. OMIM:169610 is an entry for a susceptibility phenotype, and the heritable component sits in HLA class II (DRB1\*04:02 and DQB1\*05:03) plus the single replicated non-HLA locus ST18 (HGNC:18695, 8q11.23). Anyone searching for "the gene for pemphigus vulgaris" should record DSG3 as the autoantigen and HLA-DRB1/HLA-DQB1 plus ST18 as the susceptibility loci.

The disease is rare (incidence 2 to 7 per million person-years), affects women more than men in every published cohort, begins in the fourth to sixth decade, and was almost uniformly fatal before corticosteroids. First-line rituximab plus short prednisone now produces complete remission off therapy in 89% of patients at month 24 against 28% with prednisone alone.

---

## 1. Disease information

**What it is.** PV is an autoimmune intraepithelial blistering disease in which circulating IgG binds desmoglein 3 (and desmoglein 1 when skin is involved) on keratinocytes, breaking desmosomal adhesion and producing suprabasal acantholysis. Clinically this gives painful, non-healing erosions of the oral mucosa, often followed months later by flaccid skin blisters that rupture quickly.

> "Pemphigus vulgaris (PV) is an intraepidermal autoimmune bullous disease (AIBD) characterized by autoantibodies against desmosomal adhesion proteins, most commonly desmoglein (Dsg)3, leading to the suprabasal cleft formation and acantholysis." (PMID 34162306, human clinical review)

**Identifiers.**

| Resource | Identifier |
|---|---|
| MONDO | MONDO:0008219 |
| OMIM | 169610 (pemphigus vulgaris, susceptibility phenotype) |
| Orphanet | ORPHA:704 |
| ICD-10 | L10.0 |
| ICD-11 | EB40.0 |
| MeSH | D010392 |
| SNOMED CT | 396325007 |

**Synonyms.** Pemphigus vulgaris; PV; mucosal-dominant pemphigus vulgaris; mucocutaneous pemphigus vulgaris. Pemphigus vegetans (ICD-10 L10.1) is a clinical variant of PV. Pemphigus foliaceus (MONDO:0015597), paraneoplastic pemphigus and IgA pemphigus are separate diseases in the pemphigus group and should not be merged with MONDO:0008219.

**Source of information.** This report is built from aggregated disease-level resources: population registry studies (UK THIN, Taiwan NHI, Korea NHI), randomised controlled trials, systematic reviews and meta-analyses, plus mechanistic studies in human tissue, mouse models and keratinocyte culture. No individual-patient EHR data were used. No data files were supplied for this job; all quantitative claims come from published counts, several of which I recomputed into effect sizes.

---

## 2. Etiology

### Disease causal factors

The proximate cause is pathogenic IgG against the DSG3 ectodomain. Passive transfer of patient IgG or of the monoclonal anti-Dsg3 antibody AK23 into neonatal mice reproduces the blisters, which establishes the autoantibody as sufficient rather than merely associated. The disease is polygenic and multifactorial: HLA class II genotype sets the capacity to present Dsg3 peptides, an environmental trigger (in a minority of cases an identifiable drug) initiates or unmasks the response, and loss of thymic and peripheral tolerance to Dsg3 allows autoreactive T and B cells to persist.

### Genetic risk factors

- **HLA-DRB1\*04:02 and HLA-DQB1\*05:03** are the dominant susceptibility alleles. In a cohort of 293 patients, 81% carried one of the two. Carriage reaches 86% for DRB1\*04:02 in Ashkenazi Jewish patients and about 42% in non-Jewish Caucasians; DQB1\*05:03 predominates in Southeast Asian and Mediterranean patients. These alleles encode peptide-binding grooves that accommodate the Dsg3 epitopes DG3(96-112) and DG3(250-266).
- **ST18** (8q11.23) is the only replicated non-HLA locus. A promoter variant is p53/p63-responsive and raises expression; the association is population-specific (strong in Egyptian and Jewish cohorts, absent in German) with OR about 2.0.
- Other loci reported from GWAS and candidate studies have not replicated consistently and should be treated as unconfirmed.

### Environmental risk factors

- **Drugs.** Thiol-containing agents dominate drug-induced pemphigus: penicillamine 33.1%, captopril 7.7%, bucillamine 6.5% of 170 reported cases, with a mean latency of 154 days (PMID 33418246). Non-thiol and phenol drugs account for the remainder.
- **Age and sex.** Peak onset in the fourth to sixth decade; female predominance in every cohort (female:male 1.40 to 2.88).
- **Family history.** Familial clustering is reported but uncommon; it reflects shared HLA haplotypes.
- **Geography and residence.** Incidence was higher in rural than urban residents of Podlaskie Province, Poland (4.96 vs 2.70 per million, p<0.05; PMID 29873080). This is one region and needs replication.
- **Diet and infection.** Allium vegetables, tannins and phenol-rich foods are proposed triggers on biochemical grounds; the human evidence is anecdotal. Herpesvirus involvement rests on case-level PCR evidence (HSV-1 detected in a corticosteroid-refractory PV lesion that cleared with aciclovir; PMID 21537760), which supports herpesvirus as a cause of treatment failure in established disease rather than as an established initiator.

### Protective factors

- **HLA-DR3, DQ2** is protective in Sardinian populations.
- No dietary, lifestyle or pharmacological protective factor has been established. Not available.

### Gene-environment interactions

The best-supported interaction is HLA genotype shaping the response to a chemical trigger: thiol drugs modify desmoglein disulfide chemistry and the plasminogen activator/PAI-1 balance, but whether a sustained autoantibody response follows depends on whether the individual can present the modified Dsg3 peptides on DRB1\*04:02 or DQB1\*05:03. HLA genotype also shapes the phenotype once disease starts, influencing antibody titre and lesion distribution. A second interaction is epigenetic: PV blood shows global DNA hypermethylation with histone hypoacetylation, a state that is environmentally modifiable and that precedes or accompanies the Th17 over Treg shift.

---

## 3. Phenotypes

| Phenotype | Type | HPO term | Frequency | Onset | Severity | Course |
|---|---|---|---|---|---|---|
| Oral erosions and ulceration | Clinical sign | HP:0000155 (oral ulcer) | 71 to 90% | First manifestation in 50 to 70% | Moderate to severe | Chronic, relapsing |
| Flaccid cutaneous blisters | Clinical sign | HP:0008066 (abnormal blistering of the skin) | 56 to 80% (mucocutaneous type) | Weeks to months after mucosal onset | Variable | Relapsing |
| Skin erosions with crusting | Clinical sign | HP:0200041 (skin erosion) | Near all with skin disease | Follows blister rupture | Moderate to severe | Relapsing |
| Positive Nikolsky sign | Clinical sign | HP:0001028 (haemangioma) is not applicable; no exact HPO term, suggest new child of HP:0011368 (epidermal acanthosis) or annotate as clinical finding | Present in active disease; specificity 78.3% in one series | At presentation | n/a | Fluctuates with activity |
| Oral pain and odynophagia | Symptom | HP:0031246 (oral pain) | Common with oral disease | With erosions | Severe | Fluctuating |
| Anal and perianal involvement | Clinical sign | HP:0100883 (anal fissure) approximates | 27.9% | Variable | Moderate | Relapsing |
| Genital erosions | Clinical sign | HP:0200066 (genital ulcers) | About 25% | Variable | Moderate | Relapsing |
| Nasal involvement | Clinical sign | HP:0000421 (epistaxis) approximates | About 25% | Variable | Mild to moderate | Relapsing |
| Ocular and conjunctival involvement | Clinical sign | HP:0000509 (conjunctivitis) approximates | About 15% | Variable | Mild to moderate | Relapsing |
| Oesophageal involvement | Clinical sign | HP:0002031 (abnormal oesophagus morphology) | About 20% | Variable | Moderate | Relapsing |
| Weight loss from impaired feeding | Clinical sign | HP:0001824 (weight loss) | Common with severe oral disease | Secondary | Moderate | Reversible with control |
| Circulating anti-Dsg3 IgG | Laboratory abnormality | HP:0002960 (autoimmunity) | 81.6 to 85.4% sensitivity | At diagnosis | n/a | Tracks activity |
| Circulating anti-Dsg1 IgG | Laboratory abnormality | HP:0002960 | Present in mucocutaneous disease | At skin involvement | n/a | Tracks activity |
| Suprabasal acantholysis on biopsy | Laboratory/pathology | HP:0001028 not applicable; annotate as histological finding | Diagnostic | At diagnosis | n/a | Resolves in remission |
| Autoimmune thyroid disease | Comorbid phenotype | HP:0002926 (abnormal thyroid hormone level) | About 16% | Any time | Variable | Chronic |
| Secondary cutaneous infection | Complication | HP:0002718 (recurrent bacterial infections) | Frequent in severe disease | During flares | Potentially fatal | Episodic |

**Onset.** Adult-onset disease. Mean age at onset 54.7 +/- 12.6 years (Poland), 44.2 +/- 21.5 years (Northeast China), 48 years (Turkey). Paediatric PV exists but is rare. Neonatal PV occurs by transplacental IgG transfer and resolves as maternal antibody clears, which is itself direct evidence that antibody alone causes the disease.

**Progression.** Onset is subacute and insidious: persistent oral erosions precede skin involvement by weeks to months in most patients, which is why PV is often mistaken for aphthous stomatitis or lichen planus for months before diagnosis. Untreated disease is progressive. Treated disease is relapsing-remitting.

**Quality of life.** Mean DLQI about 13.2 (moderate to very large effect on life). EQ-5D utility about 0.86. Social appearance anxiety is markedly higher than in controls (my recomputation from published means: t=31.4, Cohen d=3.62, a very large effect). The EADV task forces recommend DLQI plus the disease-specific ABQOL and TABQOL, and OHIP-14 or COMDQ when oral involvement is severe (PMID 40690334).

---

## 4. Genetic and molecular information

### Causal genes

**None.** PV has no Mendelian causal gene and is not caused by a germline mutation. This is the single most important point for a knowledge base entry, because OMIM:169610 can be misread as a monogenic entry.

- **Autoantigen (the molecular target, not a mutated gene):** DSG3, HGNC:3050, OMIM:169615, 18q12.1, UniProt P32926. A type 1 transmembrane cadherin with five extracellular cadherin domains (EC1 to EC5), a transmembrane segment and a cytoplasmic tail that binds plakoglobin and plakophilin.
- **Second autoantigen:** DSG1, HGNC:3048, OMIM:125670, 18q12.1, UniProt Q02413.
- **Minor and non-desmoglein antigens:** DSC3 (desmocollin 3) in 21.2% of sera; CHRM3 and CHRNA9 (muscarinic and nicotinic acetylcholine receptors); E-cadherin. These contribute to epitope spreading.

### Pathogenic variants

Not applicable in the Mendelian sense. There are no ACMG/AMP pathogenic or likely pathogenic DSG3 variants that cause PV, no disease-causing missense, frameshift, nonsense, splice or structural variants, and no somatic variant mechanism. ClinVar, HGMD and COSMIC contain no PV-causing DSG3 entries. Biallelic DSG3 loss of function in humans causes a separate phenotype (hypotrichosis with recurrent skin vesicles), not PV.

### Susceptibility variants

| Locus | Gene | Variant | Effect | Population |
|---|---|---|---|---|
| 6p21.32 | HLA-DRB1 | \*04:02 allele | Presents DG3(96-112) and DG3(250-266) | 86% carriage in Ashkenazi Jewish patients, about 42% in non-Jewish Caucasians |
| 6p21.32 | HLA-DQB1 | \*05:03 allele | Presents Dsg3 peptides | About 78% in Southeast Asian patients |
| 6p21.32 | HLA-DRB1/DQB1 | DR3, DQ2 haplotype | Protective | Sardinian |
| 8q11.23 | ST18 | Promoter variant, p53/p63-responsive | Raises ST18 expression, pro-apoptotic | OR about 2.0; replicated in Egyptian and Jewish, not German cohorts |

Allele frequencies for HLA-DRB1\*04:02 and DQB1\*05:03 vary by ancestry and are available from the Allele Frequency Net Database rather than gnomAD, because gnomAD does not resolve classical HLA alleles reliably. ST18 variant allele frequencies are available in gnomAD and 1000 Genomes but are common variants of small individual effect.

### Modifier genes

- **FCGRT** (FcRn) determines IgG half-life and is required for full pathogenicity of anti-Dsg3 antibodies in keratinocytes, which is the rationale for efgartigimod.
- **AIRE** governs thymic expression of Dsg3 and therefore the size of the autoreactive repertoire (demonstrated in mouse).
- **ST18** modifies apoptotic susceptibility of keratinocytes downstream of antibody binding.
- HLA genotype acts as a modifier as well as a susceptibility factor, shaping antibody titre and lesion site.

### Epigenetic information

In PBMCs from 24 PV patients vs 20 controls (PMID 22512277):

> "Genomic DNA methylation in PBMCs of patients with PV was increased relative to controls. DNMT1 expression levels were significantly higher in PV PBMCs than in controls."

> "Global histone H3/H4 acetylation and H3K4/H3K27 methylation levels were significantly decreased in patient PBMCs compared with healthy controls"

HDAC1, HDAC2 and SUV39H2 were raised; SUV39H1 and EZH2 were lowered; MBD3 was repressed. An integrated methylome, transcriptome and proteome study of PV blood (PMID 39593117) found differentially methylated regions across promoter, exon, intron and downstream regions with KEGG enrichment for platelet activation, focal adhesion and tight junction, and dysregulation of FGA, VWF and ACTG1. A lncRNA, LINC01588, has been proposed as an epigenetic regulator of the Th17/Treg balance through PPAR signalling (PMID 35449056).

### Chromosomal abnormalities

None associated. Not applicable. Skewed X chromosome inactivation has been tested in endemic Tunisian pemphigus foliaceus and was not significantly different from controls in that disease (PMID 36349750); no equivalent positive finding exists for PV.

---

## 5. Environmental information

**Chemical and drug exposures.** Thiol drugs with a free sulfhydryl group (penicillamine CHEBI:7959, captopril CHEBI:3380, bucillamine, thiopronine) are the best-documented triggers. Two mechanisms operate. The biochemical one is antibody-independent:

> "The results have shown progressively decreasing amounts of PAI-1 in penicillamine, thiopronine and captopril-cultured tissue extracts, respectively. This suggests that the acantholytic potential of thiol drugs is directly correlated to their capability of reducing PAI-1 in the epidermal cells leading to increased PA activity" (PMID 8428039, in vitro explant culture)

The immunological one produces genuine anti-Dsg autoantibodies, with anti-Dsg1 in 72.7% and anti-Dsg3 in 34.9% of drug-induced cases, which is why drug-induced disease is usually foliaceus-like. Non-thiol triggers reported include piperacillin-tazobactam, linezolid, quinolones, leucogen and sulfasalazine. Withdrawal of the drug resolves many cases.

**Lifestyle factors.** Diet (allium vegetables, tannins, phenols) is proposed on biochemical grounds without controlled human data. Smoking, alcohol and exercise have no established association with PV risk. Not available at evidence-grade.

**Occupational and physical exposures.** Burns, ultraviolet radiation, ionising radiation and surgery are reported as local triggers of lesions in established disease through the Koebner phenomenon. No occupational cohort evidence exists.

**Infectious agents.** Herpesviridae (NCBI Taxon 10292; HSV-1 NCBI Taxon 10298) are the most-studied candidate. The evidence is case-level: HSV-1 DNA was recovered from a corticosteroid-refractory PV lesion that cleared after aciclovir and did not relapse (PMID 21537760). Endemic pemphigus foliaceus in Brazil (fogo selvagem) is linked to black fly bites and salivary antigens, which is a separate disease from PV. No infectious agent is established as causing PV.

---

## 6. Mechanism and pathophysiology

### Ordered causal chain

1. Inheritance of **HLA-DRB1\*04:02 or HLA-DQB1\*05:03** produces MHC class II molecules whose peptide-binding grooves accommodate the desmoglein 3 epitopes DG3(96-112) and DG3(250-266), which **leads to** the capacity to present Dsg3 peptides to CD4+ T cells. *Demonstrated: HLA association in 293 patients, 81% carriage; peptide elution and T cell proliferation studies.*
2. Incomplete thymic deletion of Dsg3-reactive T cells (AIRE-dependent thymic Dsg3 expression) together with a peripheral shift toward Th17 and away from Treg (RORgammat raised, FOXP3 lowered, IL-17A and CCL20 raised, p<0.001) **results in** a surviving pool of autoreactive CD4+ T cells. *Demonstrated in human flow cytometry (PMID 26093920) and in Aire-deficient mouse (PMID 20201956).*
3. An environmental trigger, in a minority of cases an identifiable thiol or phenol drug, chemically modifies desmoglein disulfide bonds or otherwise exposes cryptic epitopes, which **leads to** presentation of neo-epitopes. *Partly inferred: the biochemical effect of thiols on skin explants is demonstrated (PMID 8428039), but the step from modified Dsg3 to initiation of a T cell response in humans is inferred, and in most sporadic PV no trigger is identified.*
4. Autoreactive Th2 and T follicular helper cells license Dsg3-specific B cells, which **results in** class switching to pathogenic IgG4 anti-Dsg3 and clonal expansion. *Demonstrated: IgG4 subclass dominance in active disease; CXCL13+ CD4+ T cell enrichment in lesional tertiary lymphoid structures (PMID 40419016).*
   - **Branch at this point:** antibody production occurs both in secondary lymphoid organs and in situ. scRNA-seq shows ectopic lymphoid-like structures in lesional skin containing IL1B-expressing macrophages derived from classical monocytes and recruited by keratinocyte IL-34 (PMID 40203120), together with clonally expanded CD8+ Trm (PMID 38631594). This **leads to** local autoantibody synthesis that is relatively protected from systemic B cell depletion, which **results in** some rituximab-refractory disease.
5. Circulating IgG binds the **EC1 adhesive interface of Dsg3** (anti-EC1 in 86% of ELISA-positive sera, PMID 39416775), and FcRn (FCGRT) recycling sustains antibody concentration and is required for full pathogenicity, which **leads to** antibody occupancy of the trans-adhesive surface. *Demonstrated: domain-resolved ELISA in 59 patients; FcRn requirement in keratinocyte culture.*
6. Antibody binding acts through two parallel arms:
   - **6a. Steric blockade** of Dsg3 trans-interaction directly **reduces** adhesive bond formation. *Demonstrated by atomic force microscopy and by the pathogenicity of the EC1-directed monoclonal AK23.*
   - **6b. Outside-in signalling** through p38MAPK, phospholipase C, Src, EGFR and mTOR is **triggered by** antibody binding. *Demonstrated: p38MAPK inhibition blocks blistering in the passive-transfer mouse (PMID 17101502, 19270308).*
7. Signalling **causes** serine phosphorylation of Dsg3, dissociation of Dsg3 from plakoglobin, depletion of Dsg3 from the desmosomal plaque, and retraction of the keratin intermediate filament cytoskeleton, which **results in** desmosome destabilisation and splitting. *Demonstrated in keratinocyte culture and human skin organ culture.*
8. Loss of desmosomal adhesion between basal and immediately suprabasal keratinocytes **produces** suprabasal acantholysis with the classic "row of tombstones" basal layer. Keratinocyte apoptosis follows as a downstream event (the "apoptolysis" concept), **not** as the initiating step. *Demonstrated: biphasic p38MAPK activation precedes caspase activation (PMID 19555352, 35330080).*
9. Acantholysis **produces** an intraepithelial blister, a positive Nikolsky sign, and, because the blister roof is thin, rapid rupture into painful erosions with loss of barrier function.
10. **Branch A, mucosal-dominant PV:** in mucosa Dsg3 is expressed through the full epithelial thickness with little Dsg1, so anti-Dsg3 alone **produces** mucosal disease; in skin, Dsg1 in the superficial layers compensates for blocked Dsg3, which **prevents** cutaneous blistering. *Demonstrated: desmoglein compensation hypothesis holds in 37.5% of mucosal PV cases in my recomputation, so the model is directionally correct and quantitatively incomplete.*
11. **Branch B, mucocutaneous PV:** acquisition of anti-Dsg1 (or anti-desmocollin-3, present in 21.2% of sera, or an antibody of higher pathogenic strength) **removes** the Dsg1 compensation, which **leads to** cutaneous blistering in addition to mucosal disease. *Demonstrated: compensation concordance 74.7% in mucocutaneous vs 37.5% in mucosal PV, Fisher OR 4.91, p=0.0068 (my recomputation).*
12. Extensive erosions **cause** fluid and protein loss and bacterial colonisation, which **leads to** sepsis and pneumonia. These are the main causes of excess death: all-cause SMR 2.36 (95% CI 1.92-2.91), septicemia SMR 11.57 (2.95-45.34), pneumonia SMR 3.64 (1.30-10.21).

### Molecular pathways

p38MAPK (KEGG hsa04010, GO:0038066 p38MAPK cascade), phospholipase C signalling, Src family kinases, EGFR signalling (GO:0007173), mTOR (GO:0031929), RhoA GTPase regulation of the cytoskeleton, apoptotic caspase cascade (GO:0097190), plus the cell adhesion molecule pathway (KEGG hsa04514) and the Reactome desmosome assembly module. Antibody effector pathways: FcRn-mediated IgG recycling, complement C3 deposition (seen on DIF, dispensable for blistering).

### Cellular processes

Cell-cell adhesion loss (GO:0098609 cell-cell adhesion, GO:0002934 desmosome organization), protein internalisation and lysosomal degradation of Dsg3 (GO:0006897 endocytosis), intermediate filament reorganisation (GO:0045103), apoptosis (GO:0006915), autophagy (reported in PV keratinocytes), inflammation (GO:0006954), germinal centre and ectopic lymphoid formation (GO:0002467).

### Protein dysfunction

Dsg3 is a structurally normal protein that is functionally disabled by antibody occupancy, then phosphorylated, depleted and degraded. This is loss of adhesive function by an extrinsic mechanism. There is no misfolding, no aggregation, no gain-of-function variant and no dominant-negative allele. Structures: Dsg3 EC1-EC2 crystal structures and AK23-Dsg3 complex structures are in the PDB; AlphaFold model AF-P32926-F1 covers the full chain.

### Metabolic changes

No established metabolic or metabolomic signature. Not available. The multi-omic study (PMID 39593117) found enrichment for platelet activation and coagulation genes (FGA, VWF, ACTG1) rather than a metabolic pathway.

### Immune system involvement

Organ-specific IgG4-predominant autoimmunity with HLA class II restriction, Th2 and Tfh help, Th17 expansion with Treg deficiency, ectopic lymphoid structures in lesional skin, IL-1beta macrophages, IL-34 from keratinocytes, and clonally expanded CD8+ Trm whose functional contribution is not yet defined.

### Tissue damage mechanisms

Mechanical failure of adhesion followed by apoptosis, then barrier loss, fluid and protein exudation, and secondary bacterial infection. There is no fibrosis, no ischaemia and no scarring in uncomplicated PV, which separates it from mucous membrane pemphigoid.

### Biochemical abnormalities

No enzyme deficiency, no channelopathy. The documented biochemical abnormality in drug-induced disease is the plasminogen activator / PAI-1 imbalance produced by thiol drugs.

### Molecular profiling

- **Transcriptomics.** Lesion-infiltrating mononuclear cells show IL-17 signalling over-representation without type I interferon activation, naive NK cell abundance correlating with B cell abundance, and plasma cells correlating with M1 macrophages (PMID 35449056, microarray).
- **Single-cell.** PV lesions show expanded NK/T, macrophage/dendritic, B and mast cell fractions, CD8+ Trm expansion with the highest ratio of hyperexpanded TCR clones, and IL1B macrophages as the dominant myeloid population (PMID 38631594, 40203120). Tertiary lymphoid structures contain clonally expanded dual-TCR CXCL13+ CD4+ T cells with reduced dual-TCR Tregs (PMID 40419016).
- **Proteomics and multi-omics.** PMID 39593117 integrates methylome, transcriptome and proteome from PV peripheral blood.
- **Metabolomics and lipidomics.** Not available for PV.
- **Spatial transcriptomics and CRISPR screens.** Not available for PV. Reviews identify spatial resolution as the main technical gap (PMID 40846690).

---

## 7. Anatomical structures affected

**Organ level.**

| Structure | UBERON | Involvement |
|---|---|---|
| Oral mucosa | UBERON:0003729 (mouth mucosa) | Primary, 71 to 90% |
| Buccal mucosa, palate, gingiva, tongue | UBERON:0006795, UBERON:0001716, UBERON:0001828, UBERON:0001723 | Primary |
| Skin of body | UBERON:0002097 | Primary in mucocutaneous type |
| Scalp | UBERON:0000403 | Common skin site |
| Oesophagus | UBERON:0001043 | About 20% |
| Nasal cavity mucosa | UBERON:0001707 | About 25% |
| Conjunctiva | UBERON:0001811 | About 15% |
| Larynx and pharynx | UBERON:0001737, UBERON:0001042 | Occasional, causes hoarseness |
| Genital mucosa (vulva, vagina, penis) | UBERON:0000996, UBERON:0000995, UBERON:0000989 | About 25% |
| Anal canal | UBERON:0000159 | 27.9% |

**Body systems.** Integumentary and digestive (upper) systems primarily. Secondary involvement of the immune system (infection), cardiovascular system (cardiovascular mortality SMR 2.69), musculoskeletal system (steroid-induced osteoporosis) and endocrine system (autoimmune thyroid comorbidity about 16%, and steroid-induced diabetes).

**Tissue and cell level.** Stratified squamous epithelium, both keratinised (UBERON:0002025 epidermis) and non-keratinised (mucosa). Target cell: keratinocyte, CL:0000312, specifically the basal keratinocyte CL:0000646 and the suprabasal keratinocyte. Effector and accessory cells: CL:0000786 plasma cell, CL:0000236 B cell, CL:0000624 CD4+ T cell, CL:0000899 Th17 cell, CL:0000815 regulatory T cell, CL:0002393 CD8+ tissue-resident memory T cell, CL:0000235 macrophage, CL:0000451 dendritic cell, CL:0000097 mast cell.

**Subcellular level.** Desmosome GO:0030057, specifically the desmosomal plaque; plasma membrane GO:0005886; keratin filament GO:0045095; intermediate filament cytoskeleton GO:0045111; adherens junction GO:0005912 (E-cadherin as a minor antigen); lysosome GO:0005764 (Dsg3 degradation).

**Localisation and lateralisation.** Bilateral and symmetric in distribution, with predilection for the oral cavity, scalp, face, upper trunk, axillae and groin. Lesions are not lateralised. Koebnerisation occurs at sites of friction and pressure.

---

## 8. Temporal development

**Onset.** Adult-onset, mean fifth decade. Subacute and insidious. The typical sequence is persistent oral erosions for weeks to months, then flaccid skin blisters. Diagnostic delay of several months is common because the oral phase is mistaken for aphthous ulceration, lichen planus or candidiasis.

**Stages.** There is no formal staging system; the field uses activity states defined by consensus:
- **Early or pre-clinical:** circulating anti-Dsg3 can precede lesions.
- **Active disease:** new lesions forming, measured by PDAI or ABSIS.
- **Disease control:** no new lesions, established lesions healing (median 8.5 days to control with high initial methylprednisolone).
- **Complete remission on therapy:** no lesions on minimal therapy.
- **Complete remission off therapy:** no lesions, no systemic therapy for at least two months.
- **Relapse:** three or more new lesions per month that do not heal spontaneously.

**Progression rate and course.** Variable. Untreated PV progresses over months to extensive erosions and was fatal in 60 to 90% of cases before corticosteroids. Treated PV is relapsing-remitting and lifelong in most patients, although durable drug-free remission is achievable.

**Remission patterns.** Remission in PV is treatment-induced; spontaneous remission is rare. The relapse rate depends on the induction regimen rather than on how quickly control was achieved:

> "Remission occurred equally quickly in both groups, but patients treated with cyclophosphamide suffered from significantly fewer relapses: 27% of cyclophosphamide patients had ≥ 1 relapse vs. 80.6% with azathioprine (p < 0.001). 70% of cyclophosphamide patients remained relapse-free and were off therapy for an average of 7 years." (PMID 42108713, human clinical cohort, n=91)

My recomputation from those counts: Fisher exact OR 11.8, p=2.44e-07, absolute risk difference 54.3 percentage points, NNT 1.8. After rituximab, 74.1% (95% CI 64.8-82.0) reach remission at a median of 5.5 months and 48.8% (37.4-60.2) relapse at a median of 18 months, which matches B cell repopulation timing (PMID 33567432).

**Critical periods.** The window between mucosal onset and skin involvement is the opportunity for early intervention, because first-line rituximab given at diagnosis produces far better remission than rituximab used as rescue. The month 12 and month 18 maintenance infusions address the relapse peak.

---

## 9. Inheritance and population

**Incidence.** 2 to 7 new cases per million person-years: 7.0 per million (UK THIN 1996-2006, PMID 18614511), 4.7 per million (Taiwan NHI 2002-2009, PMID 21850023), 2.06 per million (Korea NHI 2006-2015, PMID 30320467), 6.03 per million (Thailand 2015-2024), 3.67 +/- 2.19 per million for PV and PF combined in Poland (PMID 29873080). In per-100,000 units this is 0.2 to 0.7 per 100,000 per year.

**Prevalence.** Not reliably established across populations; Orphanet classes PV as under 1 per 10,000 (ORPHA:704). Given incidence of about 5 per million per year and a chronic course, point prevalence is in the order of 5 to 50 per 100,000 depending on population and survival.

**Inheritance pattern.** Multifactorial and polygenic, not Mendelian. PV is not transmitted as an autosomal dominant, autosomal recessive, X-linked or mitochondrial trait.

**Penetrance and expressivity.** Not applicable in the Mendelian sense. HLA-DRB1\*04:02 is common in healthy Ashkenazi Jewish individuals and only a small fraction develop PV, so the susceptibility allele has very low penetrance. Expressivity, expressed as the mucosal versus mucocutaneous phenotype, is determined by the autoantibody profile rather than by genotype alone.

**Genetic anticipation.** Not applicable, no repeat expansion.

**Germline mosaicism, carrier frequency, consanguinity.** Not applicable. There is no causal mutation to be mosaic for or to carry, and consanguinity has no established role.

**Founder effects.** No founder mutation. There is a founder-like HLA haplotype effect: the DRB1\*04:02 haplotype is enriched in Ashkenazi Jewish populations, which produces the long-recognised Jewish excess of PV.

**Population demographics.**
- Ancestry: highest risk in Ashkenazi Jewish populations; elevated in Mediterranean, Middle Eastern, Indian and Southeast Asian populations; lower in Northern European populations.
- Geography: no endemic focus for PV. (Pemphigus foliaceus has endemic foci in Brazil and Tunisia; this does not apply to PV.)
- Sex ratio: female predominance in all cohorts examined, female:male 2.88 (Poland), 1.58 (Slovakia, rising to 2.8 in severe PV), 1.40 (NE China), 1.64 (Turkey). Incidence 5.34 per million in Polish women vs 1.90 in men (p<0.05).
- Age distribution: peak in the fourth to sixth decade; onset mean 44 to 55 years.

---

## 10. Diagnostics

### Clinical tests

**Histopathology (biopsy of an early intact blister or lesional edge).** Suprabasal acantholysis with an intact basal layer in a "row of tombstones" pattern. SNOMED CT 25723000 (acantholysis).

**Direct immunofluorescence (perilesional, non-lesional mucosa or skin).** The reference standard. Intercellular IgG with or without C3 in a fishnet or chicken-wire pattern. DIF intensity graded 0 to 3+ correlates with PDAI score by Spearman rank correlation in 60 prospectively studied patients (PMID 42569049), making it a severity marker as well as a diagnostic test.

**Indirect immunofluorescence (monkey oesophagus substrate, or BIOCHIP mosaic).** Sensitivity 82.3%, specificity 95.6% for PV in meta-analysis.

**Desmoglein ELISA.** The meta-analysis of 5 PV studies found no significant difference from IIF:

> "The five included studies on PV did not demonstrate significant differences between IIF and DSG3-ELISA (sensitivity 82.3% vs. 81.6%, p = 0.9284; specificity 95.6% vs. 93.9%, p = 0.5318; diagnostic odds ratio [DOR] 101.60 vs. 67.760, p = 0.6206)" (PMID 32335537)

In a 105-patient prospective cohort with DIF plus histology as reference (PMID 41792058), my recomputation gives anti-Dsg3 sensitivity 85.4% (95% CI 75.8-92.2) and specificity 78.3% (56.3-92.5), against anti-Dsg1 specificity of only 56.5% (34.5-76.8), because pemphigus foliaceus and some bullous pemphigoid sera are anti-Dsg1 positive. Fisher exact test of anti-Dsg3 positivity against the reference diagnosis: OR 21.0, p=1.77e-08. Anti-Dsg3 ELISA reached sensitivity 75% and specificity 100% in oral pemphigus (PMID 33721369). LOINC codes exist for desmoglein 1 and 3 IgG antibody assays.

**Newer serology.** A fully automated chemiluminescent immunoassay quantifying anti-Dsg1, anti-Dsg3, anti-BP180 and anti-BP230 reached AUC 0.92 for the desmogleins, above ELISA at 0.73 (PMID 40661962). Domain-resolved ELISA panels show anti-EC1 IgG in 86% of full-ectodomain-positive sera (PMID 39416775).

**Tzanck smear.** Shows acantholytic cells. Low specificity; a bedside adjunct only.

**Imaging, functional tests, electrophysiology.** Not applicable to diagnosis. Endoscopy is used when oesophageal involvement is suspected. Bone densitometry and ophthalmological review belong to treatment monitoring rather than diagnosis.

### Genetic testing

**No genetic test diagnoses PV.** WGS, WES, gene panels, single-gene DSG3 testing, chromosomal microarray, karyotyping, FISH, mitochondrial DNA testing and repeat expansion testing have no diagnostic role. HLA typing has research and risk-stratification value, not diagnostic value, because HLA-DRB1\*04:02 is common in unaffected individuals. Clearly indicate in the knowledge base that genetic testing is **not applicable** for diagnosis.

### Omics-based diagnostics

RNA sequencing, proteomics, metabolomics, epigenomics and liquid biopsy are all research tools in PV with no validated diagnostic application. Protein microarrays have been used to map non-Dsg antigens (PMID 34162306).

### Clinical criteria

Diagnosis requires compatible clinical features (flaccid blisters and erosions of mucosa and skin, positive Nikolsky sign) plus at least two of: suprabasal acantholysis on histology, intercellular IgG or C3 on DIF, and circulating anti-Dsg3 (with or without anti-Dsg1) by ELISA or IIF. DIF is the single most important confirmatory test. Severity is scored with PDAI or ABSIS (PMID 41044847).

### Differential diagnosis

| Condition | Distinguishing features |
|---|---|
| Pemphigus foliaceus (MONDO:0015597) | Subcorneal split, anti-Dsg1 only, no mucosal involvement |
| Paraneoplastic pemphigus | Severe stomatitis plus lichenoid lesions, anti-envoplakin and anti-periplakin, underlying neoplasm (often Castleman disease or lymphoma) |
| Bullous pemphigoid (MONDO:0006559) | Tense blisters, subepidermal split, linear IgG/C3 at the basement membrane, anti-BP180 and anti-BP230, elderly, pruritic |
| Mucous membrane pemphigoid | Scarring, ocular involvement with symblepharon, subepithelial split |
| Erosive oral lichen planus | Wickham striae, band-like lymphocytic infiltrate, shaggy fibrinogen on DIF |
| Recurrent aphthous stomatitis | Self-limiting, punched-out ulcers, DIF negative |
| Erythema multiforme and Stevens-Johnson syndrome | Acute onset, targetoid lesions, drug or infection trigger, full-thickness epidermal necrosis |
| Herpetic stomatitis | Vesicles on an erythematous base, PCR positive, responds to aciclovir |
| Hailey-Hailey disease | Flexural, acantholysis without immune deposits, ATP2C1 mutation |

### Screening

No population screening programme exists and none is justified: PV is rare, sporadic, has no presymptomatic treatment and no validated screening test. Carrier screening, newborn screening, prenatal testing and cascade testing are **not applicable**. The one practical early-detection measure is biopsy and DIF of any oral erosion persisting beyond a few weeks.

---

## 11. Outcome and prognosis

**Mortality.** Pre-corticosteroid mortality was 60 to 90%. Current all-cause standardised mortality ratio is 2.36 (95% CI 1.92-2.91). Cause-specific SMRs: septicemia 11.57 (2.95-45.34), peptic ulcer 8.44 (1.22-58.21), pneumonia 3.64 (1.30-10.21), cardiovascular 2.69 (1.18-6.12). Deaths are now driven by treatment complications rather than by the blistering itself:

> "mortality persists elevated, since long-term use of high dose corticosteroids and adjuvant steroid-sparing immunosuppressants portend a high risk of serious adverse events, especially infections" (PMID 31293582)

**Survival and life expectancy.** With modern treatment most patients have a near-normal life expectancy, offset by the roughly 2.4-fold excess mortality concentrated in older patients and those on prolonged high-dose immunosuppression. Formal 5-year and 10-year survival estimates vary by registry and are not uniformly reported.

**Morbidity and disability.** Pain from oral erosions impairs eating and speech and causes weight loss. Disability is episodic and tied to flares rather than permanent. Uncomplicated PV does not scar.

**Quality of life.** DLQI about 13.2 (moderate to very large impairment), EQ-5D about 0.86, and social appearance anxiety far above controls (Cohen d 3.62 in my recomputation). The EADV recommends DLQI, ABQOL, TABQOL, and OHIP-14 or COMDQ for severe oral disease (PMID 40690334).

**Complications.** Secondary bacterial and candidal infection, sepsis, dehydration and protein loss, oesophageal stricture (rare), and the full set of corticosteroid harms (osteoporosis, diabetes, hypertension, cataract, avascular necrosis, adrenal suppression) plus immunosuppressant harms (cytopenias, hepatotoxicity, infection, cyclophosphamide infertility and bladder toxicity).

**Prognostic factors.**
- Severe mucocutaneous phenotype and multiple mucosal sites predict relapse (p=0.001; PMID 26394602).
- Male sex predicts shorter remission survival (p=0.003).
- Older age predicts fatal infection.
- Persistently high or rising anti-Dsg3 titre predicts relapse; anti-Dsg3 correlates with PDAI and with Oral Disease Severity Score.
- DIF intensity correlates with PDAI.
- Early first-line rituximab predicts durable remission.

**Prognostic biomarkers.** Anti-Dsg3 ELISA titre is the established one. Candidate markers with single-study support only: serum prolactin (correlated with PDAI, r=0.52, p=0.008; PMID 42301678) and the domain-resolved anti-EC1 profile.

---

## 12. Treatment

### Pharmacotherapy

| Agent | Class and mechanism | Role | Ontology |
|---|---|---|---|
| Rituximab | Chimeric anti-CD20 monoclonal, depletes B cells | First-line with short prednisone; FDA approved for moderate to severe PV | NCIT:C1704, CHEBI:64357 |
| Prednisone / prednisolone | Systemic glucocorticoid | Induction, tapered | NCIT:C198, CHEBI:8382 |
| Methylprednisolone | Systemic glucocorticoid, IV pulse | Rapid control of severe disease | NCIT:C629 |
| Azathioprine | Purine antimetabolite | Steroid-sparing adjuvant | NCIT:C405, CHEBI:2948 |
| Mycophenolate mofetil | IMPDH inhibitor | Steroid-sparing adjuvant | NCIT:C1198 |
| Cyclophosphamide | Alkylating agent | Durable remission in refractory disease, limited by toxicity | CHEBI:4027 |
| Intravenous immunoglobulin | Saturates FcRn, accelerates IgG catabolism | Adjunct in refractory disease | NCIT:C579 |
| Dapsone | Anti-inflammatory sulfone | Maintenance adjunct, limited evidence | CHEBI:4325 |
| Topical and intralesional corticosteroids | Local glucocorticoid | Localised oral disease | NCIT:C575 |

**Dose strategy.** In 46 patients with moderate PV, high initial methylprednisolone (1.21 to 2.0 mg/kg/day) gave the shortest median time to control (8.5 days) and shortest hospital stay (27.5 days), with initial dose inversely correlated with time to control (r=-0.319, p=0.031), while cumulative steroid dose and steroid-related adverse events matched the moderate-dose group (PMID 33660847).

**Rituximab dosing.** The lymphoma protocol (4 x 375 mg/m2 weekly) and the rheumatoid arthritis protocol (2 x 1000 mg, 15 days apart) are both effective; the RA protocol gives a higher response rate and higher relapse rate (PMID 23205339). Low-dose rituximab (2 x 500 mg) produced complete remission in 35% to 82% across 9 studies and 180 patients (PMID 34287098), which matters where cost or infection risk is limiting.

**Pharmacogenomics.** TPMT and NUDT15 genotyping before azathioprine (CPIC guideline) to avoid severe myelosuppression. This is the one established pharmacogenomic action point in PV management. No PV-specific pharmacogenomic markers exist for rituximab or corticosteroids.

### Advanced therapeutics

- **Cell therapy: Dsg3 CAAR-T.** Autologous T cells expressing a chimeric autoantibody receptor made of the Dsg3 ectodomain fused to CD137-CD3zeta, which kills only anti-Dsg3 B cells and spares the rest of the B cell compartment. This is antigen-specific immunotherapy and is the main route toward a cure rather than suppression. In trials (DSG3-CAART, NCT04422912).
- **FcRn blockade: efgartigimod.** Blocks IgG recycling and lowers total IgG including anti-Dsg3. Trialled in pemphigus (NCT03334058 and successors).
- **BTK inhibition: rilzabrutinib.** Blocks B cell receptor and Fc receptor signalling (PEGASUS, NCT03762265).
- **Complement and cytokine targeting**, anti-CD19 (inebilizumab-class) and anti-BAFF approaches are at earlier stages.
- **Gene therapy, RNA-based therapy (ASO, siRNA, mRNA).** Not applicable, because the disease is not caused by a gene defect.

### Surgical and interventional

Not applicable as disease-modifying treatment. Surgery is used only for complications (oesophageal stricture dilatation, debridement of infected erosions). Plasmapheresis and immunoadsorption remove circulating IgG and are used as rescue in severe refractory disease.

### Supportive and rehabilitative

Wound care for erosions, topical anaesthetics and antiseptic mouthwash for oral pain, soft diet and nutritional support, dental hygiene review, analgesia, and treatment of secondary infection. Physical and occupational therapy are not standard. Psychological support is appropriate given the quality-of-life data.

### Treatment outcomes

The Ritux 3 trial (first-line rituximab plus short prednisone vs prednisone alone) is the defining result: 34/38 (89%) vs 10/36 (28%) in complete remission off therapy at month 24. My recomputation: Fisher exact p=6.07e-08, OR 22.1, risk difference 0.62 (95% CI 0.44 to 0.79), NNT 1.6. Benefit was sustained to 7 years. Real-life rituximab gives 74.1% remission after one cycle at a median of 5.5 months, with 48.8% relapse at a median of 18 months and remission rising to 88% after a third cycle.

**Adverse events.** 77 infectious events in 68 pemphigus patients after rituximab, most commonly viral with bacterial infections the most fatal (PMID 34907628). Two deaths from infection in a 117-patient real-life cohort. Infusion reactions, hypogammaglobulinaemia and late-onset neutropenia also occur.

### Treatment algorithm

1. Confirm diagnosis with histology plus DIF plus Dsg ELISA. Score severity with PDAI or ABSIS.
2. Screen before immunosuppression: hepatitis B and C, HIV, tuberculosis, full blood count, liver and renal function, TPMT/NUDT15 if azathioprine is planned. Vaccinate with inactivated vaccines before rituximab.
3. Moderate to severe PV: rituximab 1000 mg on days 0 and 14, with maintenance 500 mg at months 12 and 18, plus prednisone 0.5 to 1.0 mg/kg/day tapered over 3 to 6 months.
4. Mild or localised disease: prednisone with a steroid-sparing agent (azathioprine or mycophenolate mofetil), or topical corticosteroid for isolated oral lesions.
5. Monitor anti-Dsg3 titre and PDAI. Rising titre before clinical relapse prompts earlier re-treatment.
6. Relapse: repeat rituximab cycle (remission rises to 75% after the second and 88% after the third).
7. Refractory disease: IVIg, immunoadsorption or plasmapheresis, cyclophosphamide, or trial enrolment for CAAR-T, FcRn blockade or BTK inhibition.
8. Throughout: bone protection, infection prophylaxis, glycaemic and blood pressure monitoring.

### Personalised medicine

Genotype-guided treatment in PV currently means TPMT/NUDT15 before azathioprine. Antibody-profile-guided treatment is further developed: anti-Dsg3 only predicts mucosal disease, added anti-Dsg1 predicts skin involvement, and anti-desmocollin-3 (21.2% of sera) marks patients whose phenotype does not follow the desmoglein compensation model.

---

## 13. Prevention

**Primary prevention.** Essentially none available. PV is rare, sporadic and has no modifiable exposure of established attributable risk, apart from avoiding thiol and phenol drugs (penicillamine, captopril, bucillamine, thiopronine) in people with a personal or family history of pemphigus. Vaccination has no primary preventive role against PV itself.

**Secondary prevention.** Biopsy plus DIF of any oral erosion persisting more than a few weeks, which shortens diagnostic delay and allows treatment before skin involvement. Earlier first-line rituximab produces higher remission rates than delayed use. There is no population screening test and no justification for one.

**Tertiary prevention.** This is where measurable gain sits, because infection from immunosuppression drives the residual mortality (septicemia SMR 11.57; 77 infectious events after rituximab in 68 patients).
- Pre-treatment screening for hepatitis B, hepatitis C, HIV and latent tuberculosis.
- Inactivated vaccines (influenza, pneumococcal, SARS-CoV-2, recombinant zoster) given before rituximab, when the response is still intact. Live vaccines are contraindicated during immunosuppression.
- *Pneumocystis jirovecii* prophylaxis with co-trimoxazole for patients on prolonged high-dose corticosteroids plus a second immunosuppressant.
- Bone protection with calcium, vitamin D and bisphosphonates for patients on corticosteroids beyond three months; baseline and follow-up DXA.
- Glycaemic, blood pressure and ophthalmic monitoring during steroid therapy.
- Steroid-sparing by early rituximab, which lowers cumulative corticosteroid exposure.
- Shorter time-to-control with a higher initial corticosteroid dose, which reduces total exposure time without raising cumulative dose.
- Dental and oral hygiene care, and prompt treatment of secondary bacterial and candidal infection.

**Immunisation.** Applies to prevention of treatment complications, not to prevention of PV. See above.

**Genetic screening and counselling.** Carrier screening, preimplantation genetic diagnosis and prenatal testing are **not applicable**. Counselling is limited to explaining that PV is multifactorial, that first-degree relatives have a modestly raised risk through shared HLA haplotypes, and that no predictive genetic test is clinically useful. One point worth counselling in pregnancy: maternal IgG crosses the placenta and can cause transient neonatal pemphigus, which resolves as the antibody clears.

**Risk stratification.** HLA-DRB1\*04:02 and DQB1\*05:03 typing identifies higher-risk individuals but has no actionable consequence, because no preventive intervention exists. ST18 genotyping is research-only.

**Public health and environmental interventions.** Not applicable. PV is not communicable, not vector-borne and not linked to sanitation or pollution.

---

## 14. Other species and natural disease

**Taxonomy.**

| Species | NCBI Taxon | Natural disease |
|---|---|---|
| *Canis lupus familiaris* (dog) | 9615 | Spontaneous PV occurs; pemphigus foliaceus is far more common in dogs |
| *Felis catus* (cat) | 9685 | Pemphigus foliaceus common; PV rare |
| *Equus caballus* (horse) | 9796 | Pemphigus foliaceus reported; PV rare |
| *Mus musculus* (mouse) | 10090 | No spontaneous disease; used as an induced model |
| *Homo sapiens* | 9606 | The disease as described here |

**Breed.** No breed-specific PV association is established with VBO-level confidence. Canine pemphigus foliaceus shows breed predisposition (Akita, Chow Chow, Dachshund); for canine PV the data are too sparse to assign breeds. Record as not available.

**Orthologous genes.**

| Species | Gene | NCBI Gene ID | Identity to human DSG3 |
|---|---|---|---|
| Human | DSG3 | 1830 | reference |
| Dog | DSG3 | 489552 | 81.2% protein identity |
| Mouse | Dsg3 | 13512 | high, but the mouse Dsg3 ectodomain differs enough that human autoantibodies bind variably, which motivated humanised hDSG3 mice |

**Natural disease and veterinary relevance.** Canine PV is a spontaneous autoimmune disease with the same target (Dsg3), the same suprabasal acantholysis and the same mucocutaneous distribution, which makes the dog the only naturally occurring large-animal model. Canine Dsg3 shares 81.2% identity with human Dsg3, and canine PV sera recognise the Dsg3 ectodomain. Veterinary management uses the same drug classes (corticosteroids, azathioprine in dogs, chlorambucil in cats, and increasingly rituximab-analogues are not available so ciclosporin is used). OMIA holds entries for pemphigus in the dog.

**Comparative pathology.** Shared: suprabasal split, intercellular IgG on DIF, Dsg3 as target, response to immunosuppression. Different: dogs and cats develop pemphigus foliaceus far more often than PV, the reverse of the human ratio; mucosal involvement is less prominent in canine PV than in human PV; the HLA-equivalent DLA association in dogs is not characterised to the resolution of the human HLA data.

**Evolutionary conservation.** The desmosomal cadherin family and the desmosome itself are conserved across vertebrates, which is why the disease mechanism transfers between species. The specific EC1 adhesive interface targeted in human PV is conserved in dog Dsg3.

**Zoonotic potential and cross-species transmission.** None. PV is an autoimmune disease and is not transmissible between individuals or species. The only "transfer" is experimental or transplacental passive IgG transfer.

---

## 15. Model organisms

### Model types and systems

| Model | Type | What it reproduces | Limitations |
|---|---|---|---|
| Neonatal mouse passive transfer (patient IgG or AK23 monoclonal) | Mammalian, induced | Suprabasal acantholysis, blisters, Nikolsky sign within hours | Models the effector phase only, not loss of tolerance; neonatal skin differs from adult |
| *Dsg3*-null mouse (Dsg3<sup>-/-</sup>) | Mammalian, knockout | Oral erosions, weight loss, telogen hair loss, mimicking mucosal PV | Reproduces the consequence of absent Dsg3, not antibody-mediated disease |
| Dsg3<sup>-/-</sup> splenocyte adoptive transfer into Rag2<sup>-/-</sup> recipients | Mammalian, active model | Sustained anti-Dsg3 production with mucosal lesions, models the afferent immune limb | Immunodeficient recipient, so the regulatory arm is absent |
| K5-Dsg1 transgenic rescue | Mammalian, transgenic | Tests the desmoglein compensation hypothesis directly: forced epidermal Dsg1 rescues the Dsg3-null skin phenotype | Artificial expression pattern |
| Humanised hDSG3 knock-in mouse | Mammalian, knock-in | Allows human anti-Dsg3 antibodies and human T cell epitopes to be studied in vivo | Mouse immune context around a human antigen |
| *Aire*<sup>-/-</sup> mouse | Mammalian, knockout | Shows thymic Dsg3 expression is required for tolerance | Broad multi-organ autoimmunity, not PV-specific |
| Human keratinocyte culture (HaCaT, primary NHEK) | In vitro | Dsg3 depletion, keratin retraction, p38MAPK activation, FcRn dependence | No immune system, no tissue architecture |
| Human skin and mucosa organ culture | Ex vivo human | Acantholysis in native architecture | Short viability, no circulating immunity |
| Spontaneous canine PV | Natural large-animal | Full disease with spontaneous loss of tolerance | Rare, no genetic manipulation, limited reagents |

No zebrafish, *Drosophila*, *C. elegans*, yeast, organoid or iPSC model of PV is established. Record as not available.

### Phenotype recapitulation

Passive transfer models reproduce the blistering phenotype faithfully and were the experiments that proved autoantibody sufficiency. They do not reproduce the chronic relapsing course, the HLA restriction, the Th17/Treg imbalance or the ectopic lymphoid structures. The Dsg3<sup>-/-</sup> adoptive transfer model captures the afferent limb including sustained autoantibody production, which passive transfer cannot. The humanised hDSG3 mouse closes the species gap at the antigen level. The combination of models, rather than any single one, covers the human disease.

### Model limitations

- Mouse skin has a thinner epidermis and a different hair cycle, which changes lesion distribution.
- No model reproduces the human HLA class II restriction, since the peptide-binding grooves differ. HLA-transgenic approaches partly address this.
- The chronic relapsing course and the 18-month post-rituximab relapse peak have no model counterpart.
- Ectopic lymphoid structures with IL1B macrophages and CD8+ Trm, described in human lesions by scRNA-seq, are not characterised in any model.

### Applications

Epitope mapping of the Dsg3 ectodomain, testing of signalling inhibitors (p38MAPK, Src, EGFR), preclinical validation of Dsg3 CAAR-T and FcRn blockade, dissection of thymic versus peripheral tolerance, and testing of the desmoglein compensation hypothesis.

### Resources

MGI (Dsg3 alleles and phenotypes), IMSR and MMRRC for strain availability, IMPC for standardised Dsg3 phenotyping, Alliance of Genome Resources for orthology, Cellosaurus and ATCC for keratinocyte lines (HaCaT), OMIA for canine and feline pemphigus, GEO for the PV single-cell and transcriptomic datasets.

---

## Evidence source types

| Claim category | Evidence type | Examples |
|---|---|---|
| Autoantibody causality | Human clinical plus model organism | Neonatal PV from transplacental IgG; AK23 passive transfer in mouse |
| HLA association | Human genetic association | 293-patient cohort, 81% carriage of DRB1\*04:02 or DQB1\*05:03 |
| ST18 | Human GWAS plus in vitro promoter assay | OR about 2.0, p53/p63-responsive promoter |
| Signalling mechanism | In vitro plus model organism | p38MAPK inhibition blocks blistering in mouse |
| Epigenetics | Human clinical (PBMC) | 24 patients vs 20 controls |
| Single-cell profiling | Human clinical (lesional tissue) | scRNA-seq plus VDJ and TCR sequencing |
| Diagnostic accuracy | Human clinical, meta-analysis | 5 PV studies, IIF vs DSG3-ELISA |
| Treatment efficacy | Human clinical, randomised trial | Ritux 3, 74 patients |
| Epidemiology | Population registry | UK THIN, Taiwan NHI, Korea NHI, Polish bicentric |
| Comparative disease | Veterinary clinical | Spontaneous canine PV, 81.2% Dsg3 identity |

---

## Supported and refuted hypotheses

**Supported.**
1. PV is caused by IgG against DSG3, with DSG1 co-targeted in mucocutaneous disease, and the EC1 adhesive interface is the dominant epitope (86% of sera).
2. Genetic susceptibility sits in HLA class II (DRB1\*04:02, DQB1\*05:03; 81% carriage) plus ST18, not in a Mendelian causal gene.
3. Acantholysis requires both steric blockade and p38MAPK-dependent outside-in signalling, with apoptosis downstream of signalling rather than upstream of it.
4. First-line rituximab is superior to prednisone alone with a very large effect (OR 22.1, NNT 1.6).
5. Relapse risk is determined by the depth of the induction regimen, not by how quickly initial control is reached (Fisher OR 11.8 between azathioprine and cyclophosphamide at 10 years).
6. Anti-Dsg3 ELISA matches IIF for diagnosis; anti-Dsg1 alone is a poor discriminator (specificity 56.5%).
7. Residual mortality is driven by infection from immunosuppression (septicemia SMR 11.57), which makes tertiary prevention the actionable prevention level.

**Refuted or qualified.**
1. *The desmoglein compensation hypothesis fully explains lesion distribution.* Refuted as a complete account: concordance is 74.7% in mucocutaneous but only 37.5% in mucosal PV (Fisher OR 4.91, p=0.0068). The modifiers are antibody pathogenic strength and anti-desmocollin-3 (21.2% of sera).
2. *Keratinocyte apoptosis initiates acantholysis.* Refuted by the biphasic p38MAPK kinetics: signalling precedes caspase activation.
3. *A herpesvirus causes PV.* Not supported at cohort level. HSV-1 is documented in corticosteroid-refractory lesions, which supports it as a cause of treatment failure, not of disease initiation.
4. *PV has a causal gene in the Mendelian sense.* Refuted. No pathogenic DSG3 variant causes PV, and OMIM:169610 denotes susceptibility.

---

## Limitations

- No primary data were supplied for this job. Every quantitative result is a recomputation from published counts, so my effect sizes inherit any error in the source reports. Where I recomputed from percentages rather than raw counts (the azathioprine and cyclophosphamide relapse arms), rounding to whole patients introduces a small error in the odds ratio.
- Several frequency figures for mucosal sites (genital, nasal, ocular, oesophageal) come from narrative review rather than from a single counted cohort and are marked as approximate.
- Prolactin as an activity biomarker rests on 32 patients in one case-control study.
- The rural-urban incidence difference in Poland is a single-region finding.
- HPO coverage for PV is incomplete: there is no exact term for the Nikolsky sign or for suprabasal acantholysis, and several mucosal sites are only approximated by neighbouring terms. These are candidates for new HPO term requests.
- No metabolomic or lipidomic data exist for PV, and no spatial transcriptomic or CRISPR screen data exist, so those sections of the template are genuinely empty rather than merely unsearched.

## Future directions

- Replicate the anti-desmocollin-3 and antibody-pathogenic-strength modifiers in a prospective cohort, which would convert the desmoglein compensation model from a qualitative rule to a predictive one.
- Determine whether ectopic lymphoid structures in lesional skin predict rituximab failure, which is directly testable with lesional scRNA-seq before treatment.
- Read out the Dsg3 CAAR-T trials (NCT04422912); antigen-specific B cell depletion is the only approach that could remove the autoreactive clone without general immunosuppression.
- Test whether treat-to-target on anti-Dsg3 titre, re-treating on titre rise before clinical relapse, lowers the 48.8% relapse rate after rituximab.
- Map the HLA-DRB1\*04:02-restricted Dsg3 peptidome at sufficient depth to support tolerogenic peptide therapy.
