---
provider: elicit
model: Elicit Research Report
cached: false
start_time: '2026-12-12T20:53:55.942961'
end_time: '2026-12-12T21:01:53.161224'
duration_seconds: 477.22
template_file: templates/disease_pathophysiology_research_elicit.md
template_sha: "bee10c0c4ca1a09cafc1fa7e9b94cd1af45dd93e"
template_variables:
  disease_name: Psoriatic Arthritis
  mondo_id: MONDO:0011849
  category: Complex
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: arthritis psoriatica; arthropathic psoriasis
provider_config:
  timeout: null
  max_retries: 3
  parameters:
    allowed_domains: []
    max_search_papers: 500
    max_extract_papers: 40
    map_pubmed_ids: true
    poll_interval: 30
    max_results: 20
    corpus: elicit
    search_mode: semantic
    type_tags: []
provider_instance_url: https://elicit.com/api/v2
provider_job_id: 5acd6e08-5ba5-44b5-80e2-7f0cd7ebbb9d
provider_job_url: https://elicit.com/review/5acd6e08-5ba5-44b5-80e2-7f0cd7ebbb9d
run_metadata:
  session_id: 5acd6e08-5ba5-44b5-80e2-7f0cd7ebbb9d
  title: Psoriatic Arthritis Mechanisms
  max_search_papers: 500
  max_extract_papers: 40
  reference_count: 40
  references_with_doi: 40
  references_with_pmid: 38
citation_count: 40
reference_validation:
  total_references: 95
  verified: 95
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 95
  on_topic: 58
  validator_version: 0.8.0
---

## Question

What are the pathophysiological mechanisms of Psoriatic Arthritis (MONDO:0011849)? Cover the causal genes or triggers (recorded causal genes: not recorded), the molecular and cellular pathways, the cell types and tissues involved, how these mechanisms produce the major clinical phenotypes and complications, and which mechanisms current or experimental treatments target.


## Output

# Psoriatic Arthritis Mechanisms

Psoriatic arthritis (PsA) arises from the interaction of genetic susceptibility, environmental triggers, and dysregulated immune responses across multiple tissue compartments. The strongest genetic associations map to HLA class I alleles (particularly HLA-Cw6 and HLA-B27) and non-HLA loci in the IL-23/IL-17 pathway, including IL23R, IL12B, TRAF3IP2, and TYK2, though these account for only a fraction of disease heritability[D. O’Rielly & P. Rahman, 2014; M. Vecellio et al., 2021; Jingjing Chen et al., 2020]. Environmental triggers—biomechanical stress (mechanoinflammation), microbial dysbiosis, and impaired innate immune responses to bacteria—initiate inflammation in genetically predisposed individuals[G. Schett et al., 2022; M. Wenink et al., 2011; F. Caso et al., 2019]. The IL-23/IL-17/TNF cytokine axis is the dominant effector pathway: IL-23 drives Th17 differentiation, IL-17A/F amplifies inflammation in synovium, entheses, and skin, and TNF mediates downstream tissue damage including osteoclast-driven bone erosion via RANK–RANKL signaling[G. Schett et al., 2022; A. Blauvelt & A. Chiricozzi, 2018; A. Anandarajah & C. Ritchlin, 2004]. Additional pathways—including IL-36 dysregulation[M. Boutet et al., 2019], CXCL10/CD14-mediated skin-to-joint crosstalk[Fan Xu et al., 2025], CXCR6/CXCL16 chemokine axes[Briana J. Mullins et al., 2026], and immunoproteasome upregulation in treatment-resistant myeloid cells[R. Tzemach et al., 2025]—contribute to disease heterogeneity and may explain variable treatment responses.

Key cellular mediators include clonally expanded CD8+ tissue-resident memory T cells (particularly type 17-like subsets enriched in PsA versus RA)[F. Penkava et al., 2020; Giovanni A. M. Povoleri et al., 2023], polyfunctional Th1/Th17/exTh17 CD4+ T cells whose frequencies correlate with disease activity[S. Wade et al., 2019], IL-17A-producing Foxp3-intermediate regulatory T cells associated with loss of peripheral tolerance and ADAMTSL5 autoantibodies[J. Pouw et al., 2022], and expanded intermediate monocytes particularly in patients with enthesitis[A. Grivas et al., 2021]. PsA occupies a position between autoinflammation and autoimmunity, with mechanoinflammation and innate immunity driving entheseal disease while HLA class I associations, clonal T-cell expansion, and autoantibodies point to adaptive immune dysregulation[R. Scrivo et al., 2022]. Current therapies target the IL-23/IL-17/TNF axis—anti-TNF agents, IL-17A/F inhibitors (secukinumab, ixekizumab, bimekizumab), IL-23 inhibitors (guselkumab, risankizumab), and ustekinumab (anti-IL-12/23 p40)—with skin responses generally stronger than joint responses to IL-23 blockade[G. Fragoulis & S. Siebert, 2022; M. Vecellio et al., 2021]. Experimental targets include the immunoproteasome for refractory disease[R. Tzemach et al., 2025], the CXCL10/CD14 axis[Fan Xu et al., 2025], JAK inhibitors[V. Chandran et al., 2023], PD-1/Treg modulation[T. McTaggart et al., 2024], and IL6ST[Zhao-Peng Fan et al., 2026], reflecting an expanding understanding of the multiple mechanisms underlying PsA's heterogeneous clinical phenotypes.

# Results

## Characteristics of Included Studies

The 40 sources span from 2004 to 2026 and include narrative and systematic reviews, primary observational and translational studies, single-cell sequencing investigations, genetic analyses, and preclinical experimental work. The majority are reviews synthesizing existing literature on PsA pathogenesis, with a subset of primary studies contributing novel cellular, molecular, or genetic data.

| Study | Full text retrieved? | Study Type | Focus |
|----|----|----|----|
| G. Schett et al., 2022 | No | Narrative review | Genetic, biomechanical, metabolic, and microbial drivers of PsA; cytokine targets |
| M. Vecellio et al., 2021 | Yes | Review | IL-23/IL-17 axis genetic contribution and pathophysiology |
| A. Anandarajah & C. Ritchlin, 2004 | Yes | Review | Genetic factors, immune pathways, angiogenesis, enthesitis, bone resorption |
| Lucy E. Durham et al., 2015 | No | Review | IL-17 pathway in psoriasis and PsA |
| E. Lubrano & F. Perrotta, 2016 | No | Review | New pathways and emerging treatments beyond TNF inhibitors |
| D. O'Rielly & P. Rahman, 2014 | No | Review | PsA genetics and Th-17 pathway genes |
| F. Penkava et al., 2020 | Yes | Observational, single-cell sequencing | Clonal CD8 T-cell expansions in PsA joints |
| J. Pouw et al., 2022 | Yes | Observational cohort | Treg phenotype and autoantibodies in PsA |
| A. Mitra et al., 2014 | No | Review | IL-17 and IL-17R in psoriatic disease |
| U. Fiocco et al., 2014 | No | Observational ex vivo study | JAK/STAT/PKCδ signaling and Th17 expansion in PsA SF |
| Isobel Dobbin-Sears et al., 2018 | Yes | Review | Ustekinumab in PsA and related phenotypes |
| Giovanni A. M. Povoleri et al., 2023 | Yes | Observational, single-cell profiling | CD8+ tissue-resident memory T-cell subsets in PsA vs. RA |
| M. Dolcino et al., 2015 | Yes | Observational gene-expression study | Transcriptomic profiling of PBC and synovium in PsA |
| E. Lubrano et al., 2018 | No | Review (PubMed/EMBASE search) | Abatacept and immune co-stimulation in PsA |
| S. Wade et al., 2019 | Yes | Observational with ex vivo experiment | Polyfunctional T cells in PsA synovium and DAPSA association |
| R. Tzemach et al., 2025 | No | scRNA-seq with functional experiments | Immune landscape and immunoproteasome in treatment-resistant PsA |
| V. Chandran et al., 2023 | Yes | Post hoc analysis of phase II RCT (EQUATOR) | Pharmacodynamic biomarkers of filgotinib in PsA |
| F. Caso et al., 2025 | Yes | Comprehensive literature review | IL-17A mechanistic insights and therapeutic strategies |
| Fan Xu et al., 2025 | Yes | Preclinical experimental (mouse model) | SPRY1/CXCL10/CD14 macrophage axis in skin-to-joint inflammation |
| Briana J. Mullins et al., 2026 | No | Multimodal single-cell sequencing | CXCL16+ DCs and GZMK+ CD4 T cells in PsA joints |
| M. R. Nielsen et al., 2025 | Yes | Translational observational cohort, scRNA-seq | PBMC transcriptomic heterogeneity in PsA phenotypes |
| L. La Barbera et al., 2024 | Yes | Single-center comparative study with in vitro assay | GITR/GITRL interaction and Th9/Th17 expansion |
| Zhao-Peng Fan et al., 2026 | No | Mendelian randomization study | Adaptive immune gene targets, IL6ST |
| M. Chimenti et al., 2019 | No | Systematic review (PRISMA) | PsA pathogenesis update and therapeutic targets |
| F. Caso et al., 2019 | No | Review | Genetic, environmental, and immunological pathogenesis of PsA |
| A. Blauvelt & A. Chiricozzi, 2018 | Yes | Narrative review | Immunologic role of IL-17 in psoriasis and PsA |
| Jingjing Chen et al., 2020 | No | Literature review | Non-HLA genes and signaling pathways in PsA |
| R. Scrivo et al., 2022 | No | Comprehensive review | PsA at the midpoint of autoinflammation and autoimmunity |
| S. Maeda et al., 2012 | No | Review | Th17/IL-23 axis and natural immunity in PsA |
| P. Mease, 2015 | No | Review | IL-17, IL-23, and TH17 pathway inhibition in PsA |
| G. Fragoulis & S. Siebert, 2022 | Yes | Narrative review | IL-23 inhibitors in PsA |
| M. Boutet et al., 2019 | Yes | Longitudinal observational cohort with in vitro experiments | IL-36 family dysregulation in PsA synovium |
| Qin-Yi Su et al., 2024 | No | Review with literature/trial search | IL-23 immunologic role and inhibitors in PsA |
| A. Grivas et al., 2022 | Yes | Prospective longitudinal single-center study | Blood and skin fibroblast transcriptomics in PsA |
| S. Raychaudhuri & S. Raychaudhuri, 2015 | Yes | Review | IL-17 and its receptor system as PsA target |
| M. Wenink et al., 2011 | No | Comparative in vitro laboratory study | Dendritic cell cytokine response in PsA |
| T. McTaggart et al., 2024 | No | Single-cell analysis with in vitro assays | Treg deep phenotyping and checkpoint receptors in PsA |
| A. Grivas et al., 2021 | No | Controlled observational study | Peripheral blood immune profiling in PsA |
| M. Frleta et al., 2014 | No | Review | IL-17 pathway disease pathogenesis and treatment |
| A. Sukhov et al., 2016 | Yes | Review | Immune system interactions with skin and bone in PsA |

The included literature is dominated by reviews (24 of 40 sources), with the remainder comprising primary translational or experimental studies. Full texts were available for 19 sources. Primary studies range from single-cell RNA sequencing and mass cytometry of synovial fluid to gene-expression profiling, Mendelian randomization, and preclinical mouse models. Only one source (Chandran et al., 2023) derives from a randomized controlled trial, and that analysis was post hoc. The breadth of study designs allows integration of genetic, cellular, molecular, and therapeutic perspectives on PsA pathophysiology.

## Thematic Analysis

### Genetic Susceptibility

PsA has a substantial heritable component. The strongest genetic signal maps to the MHC region on chromosome 6p21.3, accounting for approximately one-third of the genetic contribution to both psoriasis and PsA[D. O’Rielly & P. Rahman, 2014]. HLA class I alleles are consistently implicated: HLA-Cw6 is associated with early-onset psoriasis and PsA[A. Anandarajah & C. Ritchlin, 2004], HLA-B27 with axial phenotypes[F. Caso et al., 2019], and broader HLA-B/C associations have been identified in genome-wide studies[D. O’Rielly & P. Rahman, 2014]. Non-HLA genetic loci identified by GWAS largely overlap between psoriasis and PsA and include IL23R, IL12B, IL23A, TRAF3IP2, TNIP1, TNFAIP3, TYK2, ERAP1, FBXL19, and REL[D. O’Rielly & P. Rahman, 2014; M. Vecellio et al., 2021; Jingjing Chen et al., 2020]. Chen et al. (2020) catalogued 50 susceptibility non-HLA genes for PsA from 37 articles[Jingjing Chen et al., 2020]. However, genome-wide significant loci account for only about 22% of psoriasis heritability[D. O’Rielly & P. Rahman, 2014], and PsA-specific loci are under-represented due to smaller cohort sizes and greater clinical heterogeneity[D. O’Rielly & P. Rahman, 2014].

Epigenetic regulation adds further complexity. DNA methylation, genomic imprinting, epigenetic-modifying enzyme activity, and microRNA-mediated RNA interference have been implicated in PsA gene-expression regulation[F. Caso et al., 2019]. Genetic susceptibility converges on pathways involving barrier integrity, innate immunity, and adaptive immunity—particularly Th17 and Th1 signaling[D. O’Rielly & P. Rahman, 2014; Jingjing Chen et al., 2020]. Clinical variability across PsA presentations is partly attributable to differing HLA types and other genetic loci, compounded by geographic and ethnic factors[A. Sukhov et al., 2016].

A Mendelian randomization study identified IL6ST as a genetically prioritized candidate therapeutic target, with higher genetically predicted IL6ST expression associated with increased PsA risk; this finding was supported by colocalization and reverse MR analyses, and IL6ST's interacting proteins were embedded in immune and inflammatory pathways relevant to PsA[Zhao-Peng Fan et al., 2026].

### Environmental and Microbial Triggers

Environmental triggers include trauma, mechanical stress, and smoking, which may initiate disease in genetically predisposed individuals[F. Caso et al., 2019]. Microbial dysbiosis and alteration of microbiota-produced metabolic factors precede PsA onset and are associated with epithelial barrier dysfunction, precipitating inflammation[G. Schett et al., 2022]. Microbial infection has been recognized as a trigger of psoriasis and PsA[S. Maeda et al., 2012], and genetic associations with innate immune mediators—including CARD15 mutations on chromosome 16—support a model in which innate immune responses to microbial products contribute to disease susceptibility[A. Anandarajah & C. Ritchlin, 2004].

PsA dendritic cells show impaired proinflammatory cytokine secretion in response to mycobacteria and TLR-2 ligands, alongside elevated expression of intracellular TLR inhibitors SOCS3 and A20[M. Wenink et al., 2011]. This disordered innate immune response may compromise bacterial clearance and set the stage for chronic inflammation in joints, entheses, skin, and gut[M. Wenink et al., 2011].

### Mechanoinflammation and Biomechanical Stress

Mechanoinflammation—inflammatory responses triggered by biomechanical stress—is considered pathognomonic for psoriatic skin and musculoskeletal disease[G. Schett et al., 2022]. Biomechanical loading at entheseal sites promotes enthesitis and bony spur (enthesophyte) formation[G. Schett et al., 2022]. This feature links PsA to its hallmark entheseal involvement and positions mechanical factors alongside genetic and immunological drivers as disease initiators[R. Scrivo et al., 2022; P. Mease, 2015].

### The IL-23/IL-17 Axis: Central Molecular Pathway

The IL-23/IL-17 axis is the most extensively characterized molecular pathway in PsA and is highlighted across nearly all included sources. IL-23 functions as an inducer cytokine, driving the differentiation and activation of Th17 cells and other IL-17-producing populations[G. Schett et al., 2022; M. Vecellio et al., 2021; Isobel Dobbin-Sears et al., 2018]. IL-17 (particularly IL-17A and IL-17F) serves as an enhancer and effector, amplifying inflammation in synovial, entheseal, and cutaneous tissues[F. Caso et al., 2025; A. Blauvelt & A. Chiricozzi, 2018]. TNF acts as a downstream effector cytokine, mediating inflammation in the synovium, enthesis, and bone[A. Anandarajah & C. Ritchlin, 2004; G. Schett et al., 2022].

The signaling cascade is initiated in genetically predisposed individuals by environmental or internal stimuli, leading to increased IL-23, which stimulates TH17 and other innate immune cells and triggers chronic inflammation[P. Mease, 2015]. IL-17A acts on keratinocytes, neutrophils, endothelial cells, fibroblasts, osteoclasts, chondrocytes, and osteoblasts to drive production of antimicrobial peptides, chemokines, and proinflammatory cytokines[A. Blauvelt & A. Chiricozzi, 2018]. In the joint, IL-17 stimulates inflammatory mediators in synovial fibroblasts and promotes bone erosion via RANKL[S. Raychaudhuri & S. Raychaudhuri, 2015].

Downstream signaling in synovial fluid T cells involves enhanced activation of JAK1, STAT3, STAT1, and PKCδ phosphoproteins, which may drive local inflammation[U. Fiocco et al., 2014]. Additional signaling pathways implicated in PsA include NF-κB, JAK-STAT, and MAPK[Jingjing Chen et al., 2020].

### Additional Cytokine and Molecular Pathways

Beyond the IL-23/IL-17/TNF triad, several other molecular axes contribute to PsA pathogenesis:

- **IL-36 family**: PsA synovium demonstrates reduced IL-36 antagonists and elevated neutrophil proteases, favoring greater IL-36 agonist pathway activation. IL-36α levels are higher in patients who do not respond to conventional DMARDs, and in vitro, methotrexate and sulfapyridine paradoxically increase IL-36 expression in PsA fibroblasts[M. Boutet et al., 2019].
- **GITR/GITRL**: GITR agonism promotes expansion of Th9 and Th17 cells, with increased GITR/GITRL expression found in PsA peripheral blood, synovial fluid, synovium, and ileum[L. La Barbera et al., 2024].
- **CXCL10/CD14 axis**: In a mouse model, epidermal SPRY1 deficiency led to enhanced JAK1/2/STAT1 signaling and excessive CXCL10 secretion by keratinocytes. CXCL10 bound CD14 (rather than CXCR3) on periarticular macrophages, activating PI3K/AKT and NF-κB pathways and promoting TNF-α production, thereby linking skin to joint inflammation[Fan Xu et al., 2025].
- **CXCR3/CXCL9/CXCL10 and CXCR6/CXCL16**: CXCR3 is upregulated on expanded synovial CD8 T cells, and its ligands CXCL9 and CXCL10 are elevated in PsA synovial fluid, suggesting a chemokine-mediated trafficking pathway[F. Penkava et al., 2020]. CXCL16-expressing dendritic cells and the CXCR6–CXCL16 axis are additionally implicated in T-cell recruitment and retention in PsA joints[Briana J. Mullins et al., 2026].
- **Type I interferon**: Synovial transcriptomic profiling revealed a type I IFN gene signature alongside Th17 activity, a co-occurrence considered typical of autoimmunity[M. Dolcino et al., 2015].
- **Immunoproteasome/MHC class I**: In refractory PsA, elevated immunoproteasome- and MHC class I-related gene expression in myeloid programs was identified as a distinguishing feature, with a selective immunoproteasome inhibitor attenuating myeloid activation and disease manifestations experimentally[R. Tzemach et al., 2025].
- **IL6ST (gp130)**: Mendelian randomization identified IL6ST as a genetically supported candidate therapeutic target[Zhao-Peng Fan et al., 2026].

Active PsA blood also shows TNF- and IFN-driven inflammation, lipid-metabolism abnormalities, and expansion of pro-inflammatory non-classical monocytes[A. Grivas et al., 2022]. A PsA-specific extracellular-matrix remodeling signature and activated skin fibroblast–immune cell communication via WNT, PDGF, NOTCH, and immune-related semaphorins have been described[A. Grivas et al., 2022].

### Cell Types and Tissues Involved

**T lymphocytes** are central effectors. PsA joints show an approximately threefold expansion of memory CD8 T cells with proliferative, activated, tissue-homing, and tissue-resident features[F. Penkava et al., 2020]. Shared TCR specificity groups across patients support antigen-driven clonal expansion[F. Penkava et al., 2020]. Type 17-like CD8+ tissue-resident memory (TRM) cells producing IL-17A, TNFα, and IFNγ are specifically enriched in PsA compared with RA[Giovanni A. M. Povoleri et al., 2023]. In contrast, GZMK+ CD8 T cells in PsA joints show transcriptional signatures of functional exhaustion[Briana J. Mullins et al., 2026]. Clonally expanded GZMK+ CD4 T cells exhibit cytotoxic, antigen-responsive features and are implicated in joint inflammation[Briana J. Mullins et al., 2026]. PsA synovium is enriched for polyfunctional triple-positive (GM-CSF/TNF/IL-17 or IFNγ) Th1, Th17, and exTh17 subsets, and these correlate with clinical disease activity (DAPSA)[S. Wade et al., 2019]. CD4+IL-17+ memory T cells (CD45RO+CD45RA−CD11a+) are abundant in synovial fluid[A. Mitra et al., 2014], and IL-17A-F+ and IL-23R+ CD4 T cells are expanded locally in PsA joints[U. Fiocco et al., 2014].

**Regulatory T cells (Tregs)** in PsA joints display a distinct phenotype: increased ICOS, CTLA-4, TIGIT, CD161, and RORγt, with Foxp3-intermediate Tregs producing IL-17A and associating with ADAMTSL5 autoantibodies[J. Pouw et al., 2022]. PsA Tregs show increased checkpoint receptor expression (CTLA4, TIGIT, PD-1, GITR) but reduced TIM3; PD-1+ Tregs have an increased type 1 phenotype and express asparaginyl endopeptidase[T. McTaggart et al., 2024]. Treg crosstalk with circulating osteoclast precursors is diminished through the CD244–CD48 pathway[T. McTaggart et al., 2024]. Circulating regulatory T cells are decreased in PsA peripheral blood, likely due to migration to inflammation sites[A. Grivas et al., 2021].

**Myeloid cells** contribute prominently. PsA synovial fluid shows profound myeloid-compartment alterations, especially in type 2 conventional dendritic cells and monocytes[R. Tzemach et al., 2025]. Peripheral blood shows significant expansion of intermediate monocytes (CD14+CD16+), more pronounced in patients with enthesitis[A. Grivas et al., 2021], and expansion of non-classical monocytes[A. Grivas et al., 2022]. CXCL16-expressing dendritic cells are enriched in synovial fluid[Briana J. Mullins et al., 2026]. Distinct gene-expression perturbations center on CD14+ monocytes in PsA-only patients and on CD4+ T cells in PsA patients with cutaneous psoriasis[M. R. Nielsen et al., 2025].

**Innate lymphoid cells, mast cells, and γδ T cells** are identified as additional IL-17A sources in skin and synovial fluid[A. Blauvelt & A. Chiricozzi, 2018].

**Tissue compartments** include the synovium, entheses, skin, bone, and gut. Ninety genes were similarly modulated in peripheral blood and synovium, suggesting blood profiles may partly mirror synovial inflammation[M. Dolcino et al., 2015]. GITR/GITRL expression was increased in synovial fluid, synovium, and ileum, with higher α4β7 integrin expression on GITR+ T cells suggesting gut-to-joint trafficking[L. La Barbera et al., 2024]. An activated, proliferating skin fibroblast phenotype and fibroblast–immune cell interactions via WNT, PDGF, and semaphorins link the cutaneous and systemic compartments[A. Grivas et al., 2022].

### How Mechanisms Produce Clinical Phenotypes and Complications

**Synovitis and peripheral arthritis** result from IL-17/IL-23/TNF-driven inflammation in the synovial membrane, with recruitment and clonal expansion of T cells, activation of fibroblast-like synoviocytes, and production of matrix-degrading enzymes[A. Blauvelt & A. Chiricozzi, 2018; S. Wade et al., 2019; S. Raychaudhuri & S. Raychaudhuri, 2015]. Polyfunctional T-cell subsets in the synovium correlate directly with disease activity[S. Wade et al., 2019].

**Enthesitis** is driven by mechanoinflammation at tendon and ligament insertions, where biomechanical stress triggers exaggerated inflammatory responses, leading to enthesophyte formation[G. Schett et al., 2022]. Intermediate monocyte expansion is more pronounced in patients with clinical enthesitis[A. Grivas et al., 2021].

**Bone remodeling** in PsA includes both erosive and new bone formation. Chronic synovitis promotes osteoclast activation via RANK–RANKL signaling potentiated by TNF-α, leading to bone erosions[A. Anandarajah & C. Ritchlin, 2004; G. Schett et al., 2022]. IL-17 stimulates RANKL expression and osteoclastogenesis[S. Raychaudhuri & S. Raychaudhuri, 2015; F. Caso et al., 2025]. Enthesophytes are triggered by periosteal responses[G. Schett et al., 2022]. Enriched osteoclast-differentiation pathways have been detected in PsA patient PBMCs[M. R. Nielsen et al., 2025].

**Skin disease (psoriasis)** shares the IL-23/IL-17 axis with joint disease[Lucy E. Durham et al., 2015; A. Blauvelt & A. Chiricozzi, 2018]. Keratinocyte-derived CXCL10 provides a mechanistic bridge: in SPRY1-deficient mice, epidermal CXCL10 activates periarticular CD14hi macrophages and TNF-α production, sufficient to drive both skin and joint inflammation[Fan Xu et al., 2025]. Blocking CXCL10 or CD14 attenuated enthesitis, cartilage damage, and bone erosions[Fan Xu et al., 2025].

**Dactylitis, axial disease, and extra-articular manifestations** are referenced as components of the broader PsA phenotype[R. Scrivo et al., 2022; E. Lubrano & F. Perrotta, 2016]. Cardiovascular risk is increased in PsA owing to inflammation-driven metabolic alterations, including changes in free fatty acid levels and obesity[G. Schett et al., 2022].

**Autoimmunity**: PsA sits at the intersection of autoinflammation and autoimmunity[R. Scrivo et al., 2022]. Autoimmune features include HLA class I associations, the presence of serum autoantibodies (including anti-ADAMTSL5)[J. Pouw et al., 2022; R. Scrivo et al., 2022], and antigen-driven clonal T-cell expansion[F. Penkava et al., 2020]. Co-expression of Th17 and type I IFN signatures in the synovium also supports an autoimmune contribution[M. Dolcino et al., 2015].

### Therapeutic Targets and Mechanisms of Current and Experimental Treatments

| Therapeutic Target | Agents | Mechanism of Action | Key Evidence |
|----|----|----|----|
| TNF-α | Etanercept, infliximab, adalimumab | Block TNF-mediated synovial, entheseal, and bone inflammation | Reduced symptoms, signs, and radiographic progression; reduced bone marrow edema |
| IL-12/23 p40 | Ustekinumab | Blocks shared p40 subunit of IL-12 and IL-23, inhibiting downstream Th17 signaling | PSUMMIT-1 and PSUMMIT-2 trials met articular and periarticular endpoints; skin response generally stronger than joint response |
| IL-23 p19 | Guselkumab, risankizumab, tildrakizumab | Selectively block IL-23 p19, suppressing downstream IL-17 and other effector cytokines | Effective and safe across multiple PsA domains, especially skin |
| IL-17A | Secukinumab, ixekizumab | Neutralize IL-17A, reducing synovial, entheseal, and cutaneous inflammation | Improve peripheral and axial disease, enthesitis, dactylitis, skin involvement |
| IL-17A and IL-17F | Bimekizumab | Simultaneously neutralize IL-17A and IL-17F | Efficacy in PsA with two-year results reported |
| IL-17RA | Brodalumab | Inhibit IL-17 receptor A, blocking signaling of multiple IL-17 family members | Efficacious strategy for psoriasis; PsA data emerging |
| JAK1 (preferential) | Filgotinib | JAK1-preferential inhibition; reduces proinflammatory cytokines, adhesion molecules, and matrix remodeling markers | Phase II EQUATOR trial showed transcriptional downregulation of immune genes and clinical improvement |
| JAK/STAT pathway | JAK inhibitors (general) | Inhibit intracellular JAK-STAT signaling downstream of multiple cytokine receptors | Promising efficacy and safety |
| T-cell co-stimulation (CD80/86–CD28) | Abatacept (CTLA4-Ig) | Inhibits co-stimulation between antigen-presenting cells and T cells | May be effective in peripheral joint involvement with mild psoriasis |
| PDE4 | Apremilast; rolipram (ex vivo) | Inhibits PDE4, reducing polyfunctional cytokine-producing T cells | Ex vivo PDE4 inhibition reduced triple-positive T-cell polyfunctionality in PsA synovial suspensions |
| Immunoproteasome | Selective immunoproteasome inhibitor (experimental) | Attenuates activated myeloid compartment | Reduced disease manifestations in in vivo and in vitro experiments for refractory PsA |
| CXCL10/CD14 axis | Anti-CXCL10, anti-CD14 (atibuclimab) (preclinical) | Block keratinocyte–macrophage crosstalk linking skin to joint inflammation | Alleviated PsA-like inflammation, enthesitis, cartilage damage, and bone erosions in mice |
| IL-36 antagonist replacement | Exogenous IL-36 antagonists (proposed) | Restore IL-36 agonist–antagonist balance in PsA synovium | Proposed as novel target based on IL-36 dysregulation and DMARD-resistance association |
| IL6ST (gp130) | Not yet developed | Genetically supported target in immune/inflammatory pathways | Identified by Mendelian randomization as candidate target |
| PD-1 pathway / AEP | Experimental modulators | Enhance Treg suppressor function | In vitro enhancement of PsA Treg function by PD-1 modulation and asparaginyl endopeptidase inhibition |

The therapeutic landscape reflects the centrality of the IL-23/IL-17/TNF axis. Anti-TNF agents were the first biologics to demonstrate efficacy in PsA, reducing symptoms, signs, and radiographic progression[E. Lubrano & F. Perrotta, 2016; A. Anandarajah & C. Ritchlin, 2004]. However, non-response or loss of response to anti-TNF therapy prompted exploration of alternative targets[E. Lubrano & F. Perrotta, 2016]. IL-17A inhibitors (secukinumab, ixekizumab) and the dual IL-17A/F inhibitor bimekizumab address multiple PsA domains[F. Caso et al., 2025]. IL-23 p19 inhibitors (guselkumab, risankizumab, tildrakizumab) show particular strength in skin disease[G. Fragoulis & S. Siebert, 2022], while ustekinumab (anti-IL-12/23 p40) demonstrated lower joint responses in anti-TNF-experienced patients[Isobel Dobbin-Sears et al., 2018]. The differential response between skin and joint domains with IL-23 blockade[M. Vecellio et al., 2021; G. Fragoulis & S. Siebert, 2022] raises the possibility that joint inflammation may be sustained by IL-23-independent pathways or that tissue-specific cell populations (such as synovial TRM cells or myeloid subsets) differ in their dependence on IL-23 signaling.

Filgotinib's pharmacodynamic analysis illustrates JAK1-mediated effects: treatment reduced inflammatory cytokines and adhesion molecules, increased circulating B cells and mature B cells, and potentially improved skin disease through reduction of IL-23 p19 and IL-12 p40[V. Chandran et al., 2023]. In treatment-resistant PsA, immunoproteasome upregulation in myeloid cells represents a distinct mechanism that may require targeted approaches beyond current cytokine blockade[R. Tzemach et al., 2025]. Experimental work on the CXCL10/CD14 axis[Fan Xu et al., 2025] and CXCR6/CXCL16-mediated T-cell recruitment[Briana J. Mullins et al., 2026] points to chemokine-directed therapies as future possibilities.

Treatment resistance is associated with persistent TGFβ signaling, angiogenesis, and non-classical monocyte expansion[A. Grivas et al., 2022], while early treatment response may be predicted by platelet-activation and Hippo-signaling gene expression[A. Grivas et al., 2022].

## Synthesis

The pathophysiology of PsA emerges from these sources as a multi-layered process in which genetic susceptibility (HLA class I and IL-23/IL-17 pathway variants) interacts with environmental triggers (biomechanical stress, microbial dysbiosis) to initiate and perpetuate chronic inflammation across skin, joints, entheses, bone, and gut. The IL-23/IL-17/TNF cytokine cascade is the dominant effector pathway, confirmed both by mechanistic studies and by therapeutic efficacy of agents targeting each node.

However, heterogeneity exists in how different disease domains respond to pathway blockade. Skin disease shows particularly strong responses to IL-23 inhibition[G. Fragoulis & S. Siebert, 2022; M. Vecellio et al., 2021], while joint disease may require additional or alternative targeting—consistent with the enrichment of tissue-resident, antigen-driven CD8 T-cell clones in the synovium[F. Penkava et al., 2020; Giovanni A. M. Povoleri et al., 2023] that may be less dependent on continuous IL-23 signaling. The identification of IL-36 pathway dysregulation[M. Boutet et al., 2019], immunoproteasome upregulation in refractory myeloid programs[R. Tzemach et al., 2025], and chemokine axes (CXCL10/CD14, CXCR6/CXCL16)[Fan Xu et al., 2025; Briana J. Mullins et al., 2026] expands the mechanistic landscape and may explain treatment resistance in some patients.

The dual nature of PsA—combining autoinflammatory features (mechanoinflammation, innate immune activation, entheseal targeting) with autoimmune characteristics (HLA class I associations, clonal T-cell expansion, autoantibodies)[R. Scrivo et al., 2022]—may underpin the clinical heterogeneity of the disease and the variable therapeutic responses observed across its different manifestations. Studies finding expanded intermediate monocytes particularly in patients with enthesitis[A. Grivas et al., 2021], and those linking Treg dysfunction to autoantibodies[J. Pouw et al., 2022], further suggest that individual disease domains may be driven by overlapping but partially distinct immunological mechanisms. This framework supports a precision-medicine approach in which treatment selection accounts for the dominant clinical phenotype and its underlying mechanistic drivers.

## References

1. PMID:35513599 G. Schett, P. Rahman, C. Ritchlin, I. Mcinnes, D. Elewaut, & J. Scher. (2022). Psoriatic arthritis from a mechanistic perspective. Nature Reviews Rheumatology. https://doi.org/10.1038/s41584-022-00776-6
2. PMID:33574815 M. Vecellio, Vivien Xanath Hake, Connor Davidson, M. Carena, B. Wordsworth, & C. Selmi. (2021). The IL-17/IL-23 Axis and Its Genetic Contribution to Psoriatic Arthritis. Frontiers in Immunology. https://doi.org/10.3389/fimmu.2020.596086 PMCID:PMC7871349
3. PMID:15201594 A. Anandarajah, & C. Ritchlin. (2004). Pathogenesis of psoriatic arthritis. Current Opinion in Rheumatology. https://doi.org/10.1097/01.bor.0000129718.13939.81%3C
4. PMID:26209291 Lucy E. Durham, Bruce W. Kirkham, & L. Taams. (2015). Contribution of the IL-17 Pathway to Psoriasis and Psoriatic Arthritis. Current Rheumatology Reports. https://doi.org/10.1007/s11926-015-0529-9
5. PMID:26957495 E. Lubrano, & F. Perrotta. (2016). Beyond TNF Inhibitors: New Pathways and Emerging Treatments for Psoriatic Arthritis. Drugs. https://doi.org/10.1007/s40265-016-0557-4
6. PMID:25488777 D. O’Rielly, & P. Rahman. (2014). Genetics of psoriatic arthritis.. Baillière's Best Practice & Research : Clinical Rheumatology. https://doi.org/10.1016/j.berh.2014.10.010
7. PMID:32958743 F. Penkava, M. del Castillo Velasco-Herrera, Matthew D. Young, N. Yager, L. Nwosu, A. Pratt, Alicia Lledó Lara, Charlotte Guzzo, A. Maroof, L. Mamanova, S. Cole, M. Efremova, D. Simone, A. Filer, Chrysothemis C. Brown, A. Croxford, J. Isaacs, S. Teichmann, P. Bowness, S. Behjati, & M. Al-Mossawi. (2020). Single-cell sequencing reveals clonal expansions of pro-inflammatory synovial CD8 T cells expressing tissue-homing receptors in psoriatic arthritis. Nature Communications. https://doi.org/10.1038/s41467-020-18513-6 PMCID:PMC7505844
8. PMID:36450783 J. Pouw, M. Olde Nordkamp, T. V. van Kempen, A. Concepcion, J. V. van Laar, F. van Wijk, J. Spierings, E. Leijten, & M. Boes. (2022). Regulatory T cells in psoriatic arthritis: an IL-17A-producing, Foxp3intCD161 + RORγt + ICOS + phenotype, that associates with the presence of ADAMTSL5 autoantibodies. Scientific Reports. https://doi.org/10.1038/s41598-022-24924-w PMCID:PMC9712434
9. PMID:25398489 A. Mitra, S. Raychaudhuri, & S. Raychaudhuri. (2014). IL-17 and IL-17R: an auspicious therapeutic target for psoriatic disease.. Actas Dermo-Sifiliográficas. https://doi.org/10.1016/S0001-7310(14)70015-8
10. PMID:24385089 U. Fiocco, B. Accordi, V. Martini, F. Oliviero, M. Facco, A. Cabrelle, Lucia Piva, B. Molena, F. Caso, L. Costa, A. Scanu, E. Pagnin, M. Atteno, R. Scarpa, G. Basso, G. Semenzato, L. Punzi, A. Doria, & J. Dayer. (2014). JAK/STAT/PKCδ molecular pathways in synovial fluid T lymphocytes reflect the in vivo T helper-17 expansion in psoriatic arthritis. Immunologic research. https://doi.org/10.1007/s12026-013-8481-0
11. PMID:30263103 Isobel Dobbin-Sears, Janet Roberts, D. O'Rielly, & P. Rahman. (2018). Ustekinumab in psoriatic arthritis and related phenotypes. Therapeutic Advances in Chronic Disease. https://doi.org/10.1177/2040622318781760 PMCID:PMC6151900
12. PMID:37195862 Giovanni A. M. Povoleri, Lucy E. Durham, E. Gray, S. Lalnunhlimi, S. Kannambath, M. Pitcher, P. Dhami, T. Leeuw, S. Ryan, K. Steel, B. Kirkham, & L. Taams. (2023). Psoriatic and rheumatoid arthritis joints differ in the composition of CD8+ tissue-resident memory T cell subsets. Cell Reports. https://doi.org/10.1016/j.celrep.2023.112514 PMCID:PMC10790246
13. PMID:26086874 M. Dolcino, A. Ottria, A. Barbieri, Giuseppe Patuzzo, E. Tinazzi, Giuseppe Argentino, R. Beri, C. Lunardi, & A. Puccetti. (2015). Gene Expression Profiling in Peripheral Blood Cells and Synovial Membranes of Patients with Psoriatic Arthritis. PLoS ONE. https://doi.org/10.1371/journal.pone.0128262 PMCID:PMC4473102
14. PMID:30246575 E. Lubrano, S. Scriffignano, & F. Perrotta. (2018). Abatacept for the treatment of psoriatic arthritis. Expert Review of Clinical Immunology. https://doi.org/10.1080/1744666X.2018.1527218
15. PMID:30626658 S. Wade, M. Canavan, T. Mcgarry, C. Low, S. Wade, R. Mullan, D. Veale, & U. Fearon. (2019). Association of synovial tissue polyfunctional T-cells with DAPSA in psoriatic arthritis. Annals of the Rheumatic Diseases. https://doi.org/10.1136/annrheumdis-2018-214138 PMCID:PMC6390025
16. PMID:40478933 R. Tzemach, C. Gur, Truong San Phan, E. David, M. Zada, Merav D. Shmueli, Kfir Mazuz, Fadi Sheban, A. Kurilovich, Maya Ben Yehuda, V. Furer, A. Polachek, S. Gertel, N. Snir, T. Eviatar, S. Nevo, Y. Merbl, D. Paran, Shuang-Yin Wang, O. Elkayam, & I. Amit. (2025). Dissection of the immune landscape in psoriatic arthritis defines immunoproteasome up-regulation in treatment resistance.. Science immunology. https://doi.org/10.1126/sciimmunol.adu0284
17. PMID:37945284 V. Chandran, V. Malkov, Kaori L Ito, Yi-Hua Liu, L. Vestergaard, O. Yoon, Jinfeng Liu, M. Trivedi, A. Hertz, & D. Gladman. (2023). Pharmacodynamic effects of filgotinib treatment driving clinical improvement in patients with active psoriatic arthritis enrolled in the EQUATOR trial. RMD Open. https://doi.org/10.1136/rmdopen-2023-003550 PMCID:PMC10649911
18. PMID:40534201 F. Caso, A. Saviano, N. Marigliano, G. Casillo, M. Peluso, Miriam Ciccone, S. Serao Creazzola, Teresa D'Agostino, A. Mansour, M. Tasso, M. Cascone, M. Megna, A. Iqbal, R. Scarpa, Luisa Costa, & F. Maione. (2025). IL-17A in psoriatic arthritis: mechanistic insights, clinical implications, and advances in therapeutic strategies. Expert Review of Clinical Immunology. https://doi.org/10.1080/1744666X.2025.2522950
19. PMID:40471688 Fan Xu, Ying-Zhe Cui, Xing-Yu Yang, Yu-Xin Zheng, Xi-Bei Chen, Hao Zhou, Zhao-Yuan Wang, Yuan Zhou, Yi Lu, Ying-Ying Li, L. Ye, N. Fu, Si-Qi Chen, Xue-Yan Chen, M. Zheng, Yong Yang, & X. Man. (2025). CXCL10 secreted by SPRY1-deficient epidermal keratinocytes fuels joint inflammation in psoriatic arthritis via CD14 signaling. Journal of Clinical Investigation. https://doi.org/10.1172/JCI186135 PMCID:PMC12321389
20. PMID:42901778 Briana J. Mullins, J. Shwetar, A. Herrera, Anthony Youzhi Cheng, Katharine Lu Yang, Anthony Jimenez Hernandez, Katie Tumang, Eleni P. Mimitou, A. Sahimi, Luz Alvarado, Rhina Medina, R. Haberman, P. Girija, Thomas Boehringer, E. Ivanova, Timothy C. Borbet, Stephanie L. Eichman, Ian Cunningham, Kirsty Hillier, Sofia Bajwa, Celiane Cardoso Carvalho, S. Schwab, M. Attur, K. Ruggles, J. Scher, & S. Koralov. (2026). Single-cell analysis reveals CXCL16+ dendritic cells and clonally expanded GZMK+ CD4 T cells driving joint inflammation in psoriatic arthritis.. Arthritis & Rheumatology. https://doi.org/10.1002/art.70371
21. PMID:40084238 M. R. Nielsen, M. Skougaard, C. Drachmann, Z. Stisen, S. Ditlev, L. Jessen, & L. Kristensen. (2025). Single-cell RNA sequencing highlights the influence of innate and adaptive immune response mechanisms in psoriatic arthritis. Frontiers in Immunology. https://doi.org/10.3389/fimmu.2024.1490051 PMCID:PMC11904337
22. PMID:41004325 L. La Barbera, C. Rizzo, M. Lo Pizzo, D. Di Liberto, M. La Manna, L. Mohammadnezhad, F. Camarda, G. Sireci, F. Ciccia, & G. Guggino. (2024). GITR/GITRL interaction promotes the expansion of T helper 9 and T helper 17 in psoriatic arthritis.. Clinical and Experimental Rheumatology. https://doi.org/10.55563/clinexprheumatol/31hjvf
23. PMID:42517881 Zhao-Peng Fan, Qi Dong, Le Ding, Lin-Tao Zhang, Xue Yun, & Hua Guo. (2026). Multi-omics Mendelian randomization identified adaptive immune response-related drug targets in psoriatic arthritis.. Naunyn-Schmiedeberg's Archives of Pharmacology. https://doi.org/10.1007/s00210-026-05713-y
24. PMID:31177868 M. Chimenti, P. Triggianese, E. De Martino, P. Conigliaro, Giulia Lavinia Fonti, F. Sunzini, F. Caso, C. Perricone, L. Costa, & R. Perricone. (2019). An update on pathogenesis of psoriatic arthritis and potential therapeutic targets. Expert Review of Clinical Immunology. https://doi.org/10.1080/1744666X.2019.1627876
25. PMID:32422017 F. Caso, L. Costa, M. Chimenti, L. Navarini, & L. Punzi. (2019). Pathogenesis of Psoriatic Arthritis.. Critical Reviews in Immunology. https://doi.org/10.1615/critrevimmunol.2020033243
26. PMID:30109481 A. Blauvelt, & A. Chiricozzi. (2018). The Immunologic Role of IL-17 in Psoriasis and Psoriatic Arthritis Pathogenesis. Clinical reviews in allergy and immunology. https://doi.org/10.1007/s12016-018-8702-3 PMCID:PMC6244934
27. PMID:32761870 Jingjing Chen, Feng Yuan, Xing Fan, & Yahua Wang. (2020). Psoriatic arthritis: A systematic review of non‐HLA genetic studies and important signaling pathways. International Journal of Rheumatic Diseases. https://doi.org/10.1111/1756-185X.13879
28. PMID:35040085 R. Scrivo, S. d'Angelo, A. Carriero, C. Castellani, F. Perrotta, F. Conti, M. Vecellio, C. Selmi, & E. Lubrano. (2022). The Conundrum of Psoriatic Arthritis: a Pathogenetic and Clinical Pattern at the Midpoint of Autoinflammation and Autoimmunity. Clinical reviews in allergy and immunology. https://doi.org/10.1007/s12016-021-08914-w
29. PMID:22545055 S. Maeda, Yoshihito Hayami, T. Naniwa, & R. Ueda. (2012). The Th17/IL-23 Axis and Natural Immunity in Psoriatic Arthritis. International Journal of Rheumatology. https://doi.org/10.1155/2012/539683 PMCID:PMC3321531
30. PMID:25599143 P. Mease. (2015). Inhibition of interleukin-17, interleukin-23 and the TH17 cell pathway in the treatment of psoriatic arthritis and psoriasis. Current Opinion in Rheumatology. https://doi.org/10.1097/BOR.0000000000000147
31. PMID:36069174 G. Fragoulis, & S. Siebert. (2022). The role of IL‐23 and the use of IL‐23 inhibitors in psoriatic arthritis. Musculoskeletal Care. https://doi.org/10.1002/msc.1694 PMCID:PMC9825973
32. PMID:31504934 M. Boutet, A. Nerviani, G. Lliso-Ribera, D. Lucchesi, E. Prediletto, G. Ghirardi, K. Goldmann, M. Lewis, & C. Pitzalis. (2019). Interleukin-36 family dysregulation drives joint inflammation and therapy response in psoriatic arthritis. Rheumatology. https://doi.org/10.1093/rheumatology/kez358 PMCID:PMC7188345
33. PMID:39230202 Qin-Yi Su, Heng-Yan Gao, Yue Duan, Jing Luo, Wei-Ze Wang, Xi Qiao, & Sheng-Xiao Zhang. (2024). The immunologic role of IL-23 in psoriatic arthritis: a potential therapeutic target. Expert Opinion on Biological Therapy. https://doi.org/10.1080/14712598.2024.2401148
34. PMID:36159832 A. Grivas, M. Grigoriou, N. Malissovas, G. Sentis, A. Filia, S. Flouda, P. Katsimpri, P. Verginis, & D. Boumpas. (2022). Combined – whole blood and skin fibroblasts- transcriptomic analysis in Psoriatic Arthritis reveals molecular signatures of activity, resistance and early response to treatment. Frontiers in Immunology. https://doi.org/10.3389/fimmu.2022.964274 PMCID:PMC9493103
35. S. Raychaudhuri, & S. Raychaudhuri. (2015). IL-17 and Its Receptor System: a New Target for Psoriatic Arthritis. Current Treatment Options in Rheumatology. https://doi.org/10.1007/s40674-015-0019-2
36. PMID:21811995 M. Wenink, K. Santegoets, J. Butcher, L. van Bon, F. Lamers-Karnebeek, W. van den Berg, P. van Riel, I. Mcinnes, & T. Radstake. (2011). Impaired dendritic cell proinflammatory cytokine production in psoriatic arthritis.. Arthritis & Rheumatism. https://doi.org/10.1002/art.30577
37. PMID:39662827 T. McTaggart, Jing-Xuan Lim, Katie J. Smith, Bronagh Heaney, David McDonald, G. Hulme, R. Hussain, J. Coxhead, A. Degnan, J. Isaacs, Arthur G. Pratt, & S. Amarnath. (2024). Deep phenotyping of T regulatory cells in psoriatic arthritis highlights targetable mechanisms of disease. Journal of Biological Chemistry. https://doi.org/10.1016/j.jbc.2024.108059 PMCID:PMC11750473
38. A. Grivas, M. Grigoriou, P. Katsimpri, P. Verginis, & D. Boumpas. (2021). POS0413 COMPREHENSIVE IMMUNE PROFILING OF PERIPHERAL BLOOD IN PSORIATIC ARTHRITIS (PsA) PATIENTS: EXPANSION OF INTERMEDIATE MONOCYTES AND DECREASED T REG AND CD8 T CELLS. Annals of the Rheumatic Diseases. https://doi.org/10.1136/ANNRHEUMDIS-2021-EULAR.3540
39. PMID:24570394 M. Frleta, S. Siebert, & I. McInnes. (2014). The Interleukin-17 Pathway in Psoriasis and Psoriatic Arthritis: Disease Pathogenesis and Possibilities of Treatment. Current Rheumatology Reports. https://doi.org/10.1007/s11926-014-0414-y
40. PMID:26780035 A. Sukhov, I. Adamopoulos, & E. Maverakis. (2016). Interactions of the immune system with skin and bone tissue in psoriatic arthritis: A Comprehensive Review.. Clinical reviews in allergy and immunology. https://doi.org/10.1007/s12016-016-8529-8 PMCID:PMC6080719


## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 95 |
| Resolved | 95 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 95 |
| On topic | 58 |
| Off topic | 0 |

All extracted references resolved successfully.
