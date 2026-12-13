---
provider: elicit
model: Elicit Research Report
cached: false
start_time: '2026-12-12T20:54:14.843232'
end_time: '2026-12-12T21:03:50.160219'
duration_seconds: 575.32
template_file: templates/disease_pathophysiology_research_elicit.md
template_sha: "bee10c0c4ca1a09cafc1fa7e9b94cd1af45dd93e"
template_variables:
  disease_name: Achondroplasia
  mondo_id: MONDO:0007037
  category: Mendelian
  causal_genes: FGFR3
  omim_id: OMIM:100800
  synonyms: ACH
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
provider_job_id: 5a45ef65-37dd-4ed3-98ff-742854a84260
provider_job_url: https://elicit.com/review/5a45ef65-37dd-4ed3-98ff-742854a84260
run_metadata:
  session_id: 5a45ef65-37dd-4ed3-98ff-742854a84260
  title: Achondroplasia pathophysiology
  max_search_papers: 500
  max_extract_papers: 40
  reference_count: 40
  references_with_doi: 38
  references_with_pmid: 38
citation_count: 40
reference_validation:
  total_references: 92
  verified: 92
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 92
  on_topic: 59
  validator_version: 0.8.0
---

## Question

What are the pathophysiological mechanisms of Achondroplasia (MONDO:0007037)? Cover the causal genes or triggers (recorded causal genes: FGFR3), the molecular and cellular pathways, the cell types and tissues involved, how these mechanisms produce the major clinical phenotypes and complications, and which mechanisms current or experimental treatments target.


## Output

# Achondroplasia pathophysiology

Achondroplasia is caused by gain-of-function mutations in FGFR3, with the p.Gly380Arg substitution in the transmembrane domain accounting for over 97% of cases[D. Ornitz & L. Legeai-Mallet, 2017; F. Rousseau et al., 1994]. Rather than producing purely constitutive, ligand-independent activation, the G380R mutation primarily impairs receptor internalization and down-regulation, prolonging ligand-dependent signaling at the cell surface[E. Monsonego-Ornan et al., 2000; D. Gonçalvès et al., 2020]. This amplified signaling engages multiple downstream pathways with distinct cellular consequences: the MAPK/ERK pathway suppresses chondrocyte hypertrophic differentiation and matrix production[D. Ornitz & L. Legeai-Mallet, 2017; S. Murakami et al., 2004], STAT1 inhibits chondrocyte proliferation via p21Waf1/Cip1[S. Murakami et al., 2004; A. Parafioriti et al., 2009], and CREB signaling disrupts resting-zone chondrocyte stem-cell properties, causing resting-zone expansion[Nanao Horike et al., 2026]. These effects converge on a reduced and disorganized growth plate—with an expanded resting zone, diminished proliferative and hypertrophic zones, and decreased extracellular matrix[Lin Chen et al., 1999; Nanao Horike et al., 2026; L. Legeai-Mallet et al., 2004]—producing the characteristic short-limbed dwarfism. Beyond long bones, FGFR3 hyperactivation drives premature skull-base synchondrosis closure (causing midface hypoplasia and foramen magnum stenosis)[S. Yamanaka et al., 2017; G. Rignol et al., 2021], premature cranial suture fusion (affecting membranous ossification)[Yi-Ching Lee et al., 2017; F. di Rocco et al., 2014], vertebral abnormalities contributing to spinal stenosis[T. Matsushita et al., 2008; D. Komla-Ebri et al., 2016], and mandibular hypoplasia through Dkk1-mediated Wnt/β-catenin suppression in condylar cartilage[Briantana Raveendranathan et al., 2026].

Current and experimental therapies target different nodes in this multi-pathway axis. Vosoritide, the first approved disease-modifying therapy, antagonizes MAPK signaling through the CNP/NPR2/cGMP pathway[D. Ornitz & L. Legeai-Mallet, 2017; F. Lorget et al., 2012] but does not address STAT1-mediated proliferation inhibition[A. Yasoda et al., 2004] or CREB-driven resting-zone pathology[Nanao Horike et al., 2026]. Complementary preclinical approaches include CDK8 inhibitors targeting STAT1 Ser727 phosphorylation[Koki Sadamori et al., 2024], CREB inhibitors for the resting zone[Nanao Horike et al., 2026], soluble FGFR3 decoys and RNA aptamers that sequester FGF ligands extracellularly[G. Rignol et al., 2021; T. Kimura et al., 2021], and pan-FGFR tyrosine kinase inhibitors that suppress all downstream branches simultaneously but face toxicity and selectivity challenges[I. Gudernova et al., 2016; D. Komla-Ebri et al., 2016]. A critical translational finding is that cranial-base synchondroses close very early postnatally, so treatment initiated immediately after birth rescues both cranial and long-bone defects, whereas later initiation primarily benefits long-bone growth alone[Gustavo A. Rico-Llanos et al., 2024]. This timing dependence, together with the multi-pathway nature of the disease, suggests that optimal management may ultimately require early-initiated, combination-targeted approaches.

# Results

## Characteristics of Included Studies

The 40 sources span original mechanistic studies (in vitro, ex vivo, and in vivo animal models), human genetic and histological analyses, and narrative reviews/syntheses. The majority employ mouse models carrying various Fgfr3 gain-of-function mutations, with several also including human tissue analysis. The table below summarizes each source.

| Study | Full text retrieved? | Study Type | Model System(s) | FGFR3 Mutation Modeled |
|----|----|----|----|----|
| M. Biosse Duplan et al., 2016 | No | Primary study (human imaging + animal + ex vivo) | CT imaging of ACH children; Fgfr3Y367C/+ mice; ex vivo cartilage | Fgfr3 Y367C/+ |
| Aurélie Jonquoy et al., 2012 | No | Primary study (cell + animal + ex vivo) | Human/mouse mutant FGFR3 cells; Fgfr3(Y367C/+) mice; embryonic femur culture | Fgfr3 Y367C/+ |
| Lin Chen et al., 1999 | Yes | Primary study (in vitro + animal) | 293T cells; Fgfr3 Gly369Cys knock-in mice (het/homo) | Gly369Cys (mouse equivalent of human Gly375Cys) |
| Nanao Horike et al., 2026 | Yes | Primary study (animal + in vitro) | Fgfr3Ach knock-in mice (p.Gly374Arg); primary chondrocytes; RCS cells | p.Gly374Arg (mouse ortholog of human p.Gly380Arg) |
| T. Matsushita et al., 2008 | Yes | Primary study (human specimens + animal + in vitro) | Human homozygous ACH and TD specimens; Fgfr3 G374R mice; MEK1-transgenic mice; primary chondrocytes | G380R (human); G374R (mouse) |
| A. Yasoda et al., 2004 | No | Primary study (animal) | Mice with activated FGFR3 in cartilage crossed with CNP-overexpressing mice | Activated FGFR3 (specific mutation not stated) |
| Stéphanie Garcia et al., 2013 | No | Primary study (animal) | Fgfr3ach/+ mice treated with soluble FGFR3 | FGFR3 point mutation (not specified) |
| F. Lorget et al., 2012 | No | Primary study (human cells + animal) | ACH human growth-plate chondrocytes; Fgfr3(Y367C/+) mice | Fgfr3 Y367C/+ |
| O. Segev et al., 2000 | No | Primary study (transgenic animal) | Transgenic mice expressing human FGFR3 G380R | G380R |
| Gustavo A. Rico-Llanos et al., 2024 | No | Primary study (animal) | Mouse model of ACH treated with infigratinib from PND1 vs PND4 | Not specified |
| S. Pannier et al., 2010 | No | Primary study (human cohort + animal) | Large ACH patient cohort; Fgfr3(Y367C/+) mice | Fgfr3 Y367C/+ |
| I. Stoilov et al., 1995 | No | Primary study (human genetic) | 19 ACH families; 8 hypochondroplasia chromosomes | G380R (21/23 ACH chromosomes) |
| Koki Sadamori et al., 2024 | No | Primary study (animal + in vitro) | Fgfr3Ach mice; isolated chondrocytes | Fgfr3Ach (not further specified) |
| M. Matsushita et al., 2013 | Yes | Primary study (in vitro + ex vivo) | RCS, HCS-2/8, ATDC5 cells; embryonic tibia explants | G380R, K650E, K650M (lentiviral expression) |
| S. Yamanaka et al., 2017 | No | Primary study (animal) | Fgfr3ach mice crossed with SAP-Nppc-Tg (liver CNP) | Fgfr3ach (cartilage-specific FGFR3 activation) |
| G. Rignol et al., 2021 | Yes | Primary study (animal) | FVB Fgfr3ach/+ mice (human G380R); treated with Recifercept | G380R |
| D. Ornitz & L. Legeai-Mallet, 2017 | Yes | Narrative review/synthesis | Multiple mouse models and human evidence reviewed | p.Gly380Arg (\>97% ACH); other variants reviewed |
| D. Aviezer et al., 2003 | No | Review | FGFR3 knockout mice discussed | G380R (97% of patients) |
| Rebecca-Cristiana Șerban et al., 2026 | No | Narrative review | Literature review (2010–2026) | p.Gly380Arg (most cases) |
| P. Richette et al., 2008 | No | Review | Biochemical studies and knockout mice | FGFR3 mutation (not specified) |
| R. Savarirayan, 2022 | No | Review/synthesis | Transgenic and knock-in mouse models reviewed | FGFR3 transmembrane domain mutation |
| Ludovic Martin et al., 2018 | No | Primary study (cells/cartilage) | Human ACH/TD chondrocytes; mouse Fgfr3Y367C/+ cartilage | Fgfr3 Y367C/+ and human ACH/TD |
| L. Legeai-Mallet, 2016 | No | Review/synthesis | Fgfr3Y367C/+ mice; phase 2 BMN111 trial referenced | Fgfr3 Y367C/+ (preclinical); ACH patients (clinical) |
| D. Komla-Ebri et al., 2016 | Yes | Primary study (in vitro + ex vivo + animal) | Fgfr3Y367C/+ mice (C57BL/6); human ACH chondrocytes; embryonic femur/calvaria cultures | p.Gly380Arg (human cells); Fgfr3 Y367C/+ (mice) |
| S. Murakami et al., 2004 | No | Primary study (animal) | MEK1-transgenic mice; Fgfr3-deficient mice; ACH-Fgfr3-mutant mice | Achondroplasia mutant of Fgfr3 (not specified) |
| F. Rousseau et al., 1994 | No | Primary study (human genetic) | 17 sporadic and 6 familial ACH cases | G380R in transmembrane domain (23/23 cases) |
| A. Parafioriti et al., 2009 | Yes | Primary study (human histology) | 13 ACH children (ages 6–8); cartilage biopsies | G380R (12/13); one mutation-negative |
| T. Kimura et al., 2021 | Yes | Primary study (cells + ex vivo + animal + iPSC xenografts) | Cultured cells; embryonic tibias; ACH iPSC cartilage xenografts; ACH mouse model | FGFR3 G380R |
| L. Legeai-Mallet et al., 2004 | No | Primary study (human fetal tissue) | 14 ACH and 26 TD fetal specimens; primary chondrocytes and growth plates | FGFR3 mutations (not individually specified) |
| Briantana Raveendranathan et al., 2026 | No | Primary study (animal + in vitro + ex vivo) | Fgfr3Y367C/+ mice (E16.5); primary chondrocytes; mandible organ culture | Fgfr3 Y367C/+ |
| F. di Rocco et al., 2014 | No | Primary study (animal + human imaging) | Fgfr3(Y367C/+) mice; ACH and craniosynostosis patients | Fgfr3 Y367C/+ |
| Daisuke Harada et al., 2007 | No | Primary study (in vitro) | ATDC5 chondrogenic cells expressing mutant FGFR3 | ACH, TDI, TDII, SADDAN mutant FGFR3 |
| M. Naski et al., 1998 | No | Primary study (transgenic animal) | Mice with collagen II–driven activated FGFR3 | Activated FGFR3 (not specified) |
| Qing Wang et al., 2001 | No | Primary study (transgenic animal) | Activated FGFR1 vs FGFR3 transgenic mice | Activated FGFR3 (not specified) |
| S. Garofalo et al., 1999 | No | Primary study (transgenic animal) | Mice with cartilage-targeted FGF9 overexpression | Endogenous FGFR3 activation via FGF9 |
| D. Gonçalvès et al., 2020 | Yes | Primary study (in vitro + animal) | BaF3 cells with FGFR3 IIIc G380R; RCS cells; FVB Fgfr3ach/+ mice | G380R |
| I. Gudernova et al., 2016 | No | Primary study (in vitro + animal) | Cultured chondrocytes; limb rudiments; newborn mice | FGFR activation (not specified) |
| Yi-Ching Lee et al., 2017 | Yes | Primary study (knock-in animal) | Knock-in mice replacing mouse Fgfr3 with human FGFR3 G380R (het/homo) | Human FGFR3 G380R |
| E. Monsonego-Ornan et al., 2000 | Yes | Primary study (in vitro + transgenic animal) | RCJ 3.1C5.18 cells; transgenic mice expressing human G380R FGFR3 | G380R |
| J. Henderson et al., 2000 | No | Primary study (in vitro) | CFK2 chondrocytic cells expressing FGFR3Ach | G380R |

The corpus includes 7 reviews or narrative syntheses and 33 primary studies. Full texts were available for 11 sources; the remainder were analyzed from abstracts only. The predominant experimental platform is the mouse, with at least five distinct Fgfr3 gain-of-function alleles represented (Y367C, G369C, G374R/G380R knock-in, Col2a1-driven transgenic expression, and cartilage-specific activation models). Human data derive from genetic screening of families[I. Stoilov et al., 1995; F. Rousseau et al., 1994], fetal cartilage histology[L. Legeai-Mallet et al., 2004], pediatric surgical biopsies[A. Parafioriti et al., 2009], and clinical imaging[M. Biosse Duplan et al., 2016].

------------------------------------------------------------------------

## FGFR3 Mutation and Receptor Activation Mechanisms

### The Predominant Mutation

Achondroplasia displays remarkable molecular homogeneity. The recurrent p.Gly380Arg (G380R) missense substitution in the FGFR3 transmembrane domain accounts for over 97% of cases[D. Ornitz & L. Legeai-Mallet, 2017; Nanao Horike et al., 2026; D. Aviezer et al., 2003; E. Monsonego-Ornan et al., 2000]. In a seminal series, Rousseau et al. identified G380R in all 23 examined ACH chromosomes[F. Rousseau et al., 1994], and Stoilov et al. confirmed it in 21 of 23 ACH chromosomes across 19 ethnically diverse families[I. Stoilov et al., 1995]. Less common ACH-associated FGFR3 substitutions include p.Ser217Cys, p.Ser279Cys, p.Ser344Cys, and p.Gly375Cys[Nanao Horike et al., 2026; D. Ornitz & L. Legeai-Mallet, 2017; A. Parafioriti et al., 2009]. ACH is autosomal dominant with complete penetrance; approximately 80% of cases arise de novo, nearly all on the paternal chromosome, correlating with advanced paternal age[D. Ornitz & L. Legeai-Mallet, 2017; R. Savarirayan, 2022; F. Rousseau et al., 1994].

### Mechanisms of Receptor Gain-of-Function

Multiple mechanisms converge to amplify FGFR3 signaling in ACH:

- **Impaired receptor down-regulation and stabilization.** Monsonego-Ornan et al. demonstrated that G380R uncouples ligand-mediated receptor activation from internalization and down-regulation: mutant receptor protein accumulates at the cell surface, is resistant to ligand-mediated endocytosis even at saturating concentrations, and shows selective overexpression of the mature glycoprotein[E. Monsonego-Ornan et al., 2000]. This produces prolonged ligand-dependent signaling rather than purely constitutive, ligand-independent activation[E. Monsonego-Ornan et al., 2000; D. Gonçalvès et al., 2020].

- **Enhanced dimerization and kinase activation.** The rarer Gly375Cys substitution induces ligand-independent receptor dimerization and constitutive phosphorylation[Lin Chen et al., 1999]. For G380R specifically, Kimura et al. reported increased dimerization and phosphorylation of mutant FGFR3 dimers, with a 43–44% increase in basal activity and a 17–60% increase in FGF2-induced activity depending on the cell model[T. Kimura et al., 2021]. The Șerban et al. review summarizes these mechanisms as including partial ligand independence, enhanced receptor dimerization and kinase activation, increased receptor stability, and reduced degradation[Rebecca-Cristiana Șerban et al., 2026].

- **Sustained phosphorylation.** Harada et al. showed that ACH-FGFR3 and TDI-FGFR3 peak phosphorylation persisted for 30 minutes after FGF-1 stimulation, with TDI-FGFR3 phosphorylation lasting more than 8 hours[Daisuke Harada et al., 2007]. The duration of phosphorylation and the proportion of mutant FGFR3 localized to the endoplasmic reticulum were proposed as determinants of phenotypic severity across the FGFR3-related chondrodysplasia spectrum[Daisuke Harada et al., 2007].

### Related FGFR3-Spectrum Conditions

The broader FGFR3 chondrodysplasia spectrum provides mechanistic context. Hypochondroplasia is most commonly caused by p.Asn540Lys in tyrosine kinase domain I (~60% of cases)[D. Ornitz & L. Legeai-Mallet, 2017; E. Monsonego-Ornan et al., 2000]. Thanatophoric dysplasia type I involves extracellular cysteine substitutions that promote disulfide-linked dimers, while TDII involves p.Lys650Glu in the kinase activation loop, producing ligand-independent constitutive phosphorylation[E. Monsonego-Ornan et al., 2000; D. Ornitz & L. Legeai-Mallet, 2017]. SADDAN shares p.Lys650Met with TDI[D. Ornitz & L. Legeai-Mallet, 2017]. ACH mutations were absent from hypochondroplasia chromosomes in genetic studies[I. Stoilov et al., 1995], and in some families, hypochondroplasia showed discordant linkage with the FGFR3 locus[I. Stoilov et al., 1995].

------------------------------------------------------------------------

## Downstream Signaling Pathways

FGFR3 gain-of-function activates multiple intracellular signaling cascades, each contributing distinct aspects of growth-plate dysfunction. The table below summarizes the major pathways and their cellular roles.

| Pathway | Direction in ACH | Key Effectors | Chondrocyte Function Affected | Evidence Sources |
|----|----|----|----|----|
| MAPK/ERK1/2 | Activated/constitutively active | RAF1, MEK1/2, ERK1/2 | Differentiation, hypertrophy, matrix production | Genetic (MEK1 transgenic), biochemical, pharmacological (CNP, TKI) |
| STAT1 | Activated/upregulated | p21Waf1/Cip1, p107/p130 | Proliferation (cell-cycle arrest) | Genetic (Stat1 knockout), immunohistochemistry |
| STAT5 | Upregulated | Not specified | Proliferation | Immunohistochemistry |
| PLCgamma | Activated | STAT1 (via PLCgamma) | Apoptosis | Dominant-negative PLCgamma experiments |
| CREB | Activated in resting zone | CBP, Spon1 | Resting-zone stem cell properties | Pathway analysis, IHC, inhibitor 666-15 |
| Ihh/Hedgehog | Downregulated | Patched | Proliferation and differentiation coordination | Genetic mouse model |
| BMP | Context-dependent | BMP2, BMP4, BMP7; Noggin, Chordin, Gremlin | Osteoblast differentiation, hypertrophy | Primary chondrocytes + MAPK inhibitor |
| SOX9 | Persistent/elevated | (Regulated by ERK1/2) | Terminal hypertrophic differentiation blocked | IHC in growth plates |
| CNP/NPR2/cGMP | Counter-regulatory | cGKII, p38/MAPK14 antagonizing RAF1-MEK | Promotes hypertrophy, matrix production | Human chondrocytes, mouse models |
| Wnt/beta-catenin | Downregulated (mandibular cartilage) | Dkk1 overexpression | Proliferation and hypertrophic differentiation | Transcriptomics, organ culture |
| Primary cilium/mTOR | Cilium length perturbed | IFT20 | Growth-plate function | PD173074 and rapamycin rescue |
| PI3K/AKT | Named as FGFR3 downstream | Not specified | Not specified | Not experimentally detailed in these studies |

A critical mechanistic insight is the functional separation of MAPK and STAT pathways. The MAPK/ERK pathway primarily controls chondrocyte differentiation and matrix production[D. Ornitz & L. Legeai-Mallet, 2017; A. Yasoda et al., 2004], while STAT1 primarily controls proliferation[D. Ornitz & L. Legeai-Mallet, 2017; S. Murakami et al., 2004]. Murakami et al. showed that constitutively active MEK1 in chondrocytes produced an achondroplasia-like dwarf phenotype with incomplete hypertrophy but unaffected proliferation, and that Stat1 loss restored proliferation in FGFR3-mutant mice without rescuing the hypertrophic zone or overall dwarfism[S. Murakami et al., 2004]. This dissociation explains why therapies targeting only one branch—such as CNP, which inhibits MAPK but not STAT1[A. Yasoda et al., 2004]—produce only partial correction.

A newly identified pathway involves CREB signaling in resting-zone chondrocytes. Horike et al. found that excess FGFR3 signaling activates CREB independently of ERK in the resting zone, disrupting stem cell-like properties and contributing to resting-zone expansion[Nanao Horike et al., 2026]. This pathway represents a distinct compartment of FGFR3-driven pathology not addressed by existing MAPK-targeting therapies[Nanao Horike et al., 2026].

The SNAIL1 transcription factor acts downstream of FGFR3 and is essential for regulation of both chondrocyte proliferation and differentiation; its activation is associated with nuclear STAT1 and increased phosphorylated ERK1/2 in a proposed feed-forward loop[D. Ornitz & L. Legeai-Mallet, 2017].

------------------------------------------------------------------------

## Affected Cell Types and Tissues

### Growth-Plate Chondrocytes

FGFR3 is preferentially expressed in proliferating and prehypertrophic growth-plate chondrocytes[D. Ornitz & L. Legeai-Mallet, 2017; T. Matsushita et al., 2008; D. Komla-Ebri et al., 2016], with weak expression in resting-zone chondrocytes[T. Matsushita et al., 2008]. In ACH, all three major growth-plate zones are affected:

- **Resting zone:** Dramatically expanded in multiple mouse models[Lin Chen et al., 1999; Nanao Horike et al., 2026]. Horike et al. demonstrated that resting-zone chondrocytes lose CD73 expression and stem cell-like properties under FGFR3 gain-of-function; their progeny accumulate rather than migrating into the proliferative zone[Nanao Horike et al., 2026].

- **Proliferative zone:** Reduced in height with fewer and scattered proliferating cells[Lin Chen et al., 1999; Yi-Ching Lee et al., 2017]. Parafioriti et al. confirmed reduced chondrocyte numbers in human ACH biopsies (16.35 ± 2.34 vs 21.75 ± 2.55 per field; P \< 0.05)[A. Parafioriti et al., 2009].

- **Hypertrophic zone:** Consistently reduced across studies[Lin Chen et al., 1999; Nanao Horike et al., 2026; L. Legeai-Mallet et al., 2004; Yi-Ching Lee et al., 2017]. The collagen X-positive zone is diminished in a severity-dependent manner[L. Legeai-Mallet et al., 2004], and SOX9 persists abnormally in prehypertrophic chondrocytes, blocking terminal differentiation[D. Komla-Ebri et al., 2016; S. Murakami et al., 2004].

### Cranial and Axial Structures

Multiple skeletal structures formed through endochondral ossification are affected:

- **Skull-base synchondroses** (intersphenoid, spheno-occipital, anterior intraoccipital): Premature closure and ossification have been documented in mouse models[Lin Chen et al., 1999; T. Matsushita et al., 2008; G. Rignol et al., 2021; S. Yamanaka et al., 2017] and human cases[T. Matsushita et al., 2008; F. di Rocco et al., 2014]. Rignol et al. showed bony bridges in Fgfr3ach/+ synchondroses as early as postnatal day 3[G. Rignol et al., 2021].

- **Vertebral synchondroses:** Premature neurocentral synchondrosis closure was observed in the cervical, thoracic, and lumbar spine[T. Matsushita et al., 2008].

- **Intervertebral discs:** FGFR3 is expressed in IVDs, and ACH mice showed abnormalities of the nucleus pulposus, annulus fibrosus, and cartilage endplate[D. Komla-Ebri et al., 2016].

- **Foramen magnum:** Reduced in size, contributing to cervicomedullary compression[G. Rignol et al., 2021; D. Komla-Ebri et al., 2016; D. Ornitz & L. Legeai-Mallet, 2017].

- **Mandibular cartilages:** Meckel's and condylar cartilages are structurally abnormal, producing mandibular hypoplasia[M. Biosse Duplan et al., 2016; Briantana Raveendranathan et al., 2026].

### Membranous Ossification and Cranial Sutures

FGFR3 mutations also affect membranous ossification, contrary to earlier assumptions. Di Rocco et al. reported partial premature coronal suture fusion and non-ossified frontal bone gaps in both Fgfr3Y367C/+ mice and ACH patients[F. di Rocco et al., 2014; F. di Rocco et al., 2014]. Lee et al. documented premature jugum limitans absence and metopic suture fusion in FGFR3 ACH knock-in mice[Yi-Ching Lee et al., 2017; Yi-Ching Lee et al., 2017].

### Bone Cells and Remodeling

FGFR3 is also expressed in mature osteoblasts[D. Ornitz & L. Legeai-Mallet, 2017]. Chen et al. found increased osteoclast activity and upregulated osteopontin, osteonectin, and osteocalcin in mutant mouse trabeculae[Lin Chen et al., 1999]. Lee et al. observed fewer osteoblasts and osteoclasts in ACH mouse femurs at 1 year, suggesting altered bone turnover[Yi-Ching Lee et al., 2017]. Matsushita et al. showed that chondrocyte FGFR3 signaling promotes adjacent osteoblast differentiation paracrinally through BMP signaling[T. Matsushita et al., 2008; T. Matsushita et al., 2008].

------------------------------------------------------------------------

## Cellular and Growth-Plate Effects

| Effect | Findings | Key Sources |
|----|----|----|
| Proliferation rate | Reduced; fewer and scattered BrdU/thymidine-positive cells; virtual absence of incorporation in homozygotes by ~6 weeks | Chen et al.; Lee et al.; Parafioriti et al. |
| Cell-cycle regulation | Premature cell-cycle exit; upregulated p21, p16, p19, cyclin D1; increased STAT1/STAT5 nuclear localization | Multiple |
| Hypertrophic differentiation | Incomplete; reduced hypertrophic zone (58.4% smaller in mutant explants vs WT); persistent SOX9 expression blocks terminal differentiation | Komla-Ebri et al.; Murakami et al. |
| Resting-zone expansion | Expanded resting zone with impaired stem cell-like behavior; CREB-dependent mechanism | Horike et al.; Chen et al. |
| Extracellular matrix | Decreased ECM synthesis (corrected by CNP via MAPK inhibition); FGF2 treatment eliminates proteoglycans through inhibited production and MMP-mediated degradation; limited proteoglycan and weak collagen II in expanded resting zone | Yasoda et al.; Matsushita et al. |
| Growth-plate architecture | Progressive disorganization with age; loss of columnar arrangement; reduced overall height | Lee et al.; Ornitz & Legeai-Mallet |
| Trabecular bone | Reduced BV/TV at both newborn and 1-year stages; reduced spongy bone and primary lamellae; overall reduced bone density | Lee et al.; Chen et al. |
| Endochondral ossification | Impaired; premature synchondrosis closure with accelerated bone formation around synchondroses; delayed secondary ossification center formation | Matsushita et al.; Rignol et al. |
| Membranous ossification | Premature cranial suture fusion; calvarial ossification delay | Lee et al.; di Rocco et al. |

A temporal dimension to FGFR3 effects on proliferation has been described. Pannier et al. found that pathological growth plates had significantly high proliferative cells at birth, then a transient decrease, followed by a subsequent rise—suggesting that FGFR3 constitutive activation disrupts the normal temporal program of chondrocyte proliferation[S. Pannier et al., 2010]. This dual effect has led to the conclusion that FGFR3 acts as both a negative and positive regulator of endochondral ossification depending on spatial and temporal context[S. Pannier et al., 2010].

------------------------------------------------------------------------

## Phenotype–Mechanism Links

### Short Stature and Rhizomelic Limb Shortening

The fundamental cellular basis for short stature is the combined suppression of chondrocyte proliferation (via STAT1–p21) and differentiation (via MAPK/ERK–SOX9) in the growth plate[D. Ornitz & L. Legeai-Mallet, 2017; S. Murakami et al., 2004]. FGFR3 activation reduces hypertrophic zone height, decreases matrix production, and limits endochondral bone elongation[D. Ornitz & L. Legeai-Mallet, 2017; D. Komla-Ebri et al., 2016]. Rhizomelic (proximal) shortening reflects the particular sensitivity of rapidly growing proximal long-bone growth plates to FGFR3-mediated growth suppression[O. Segev et al., 2000; D. Ornitz & L. Legeai-Mallet, 2017]. The dose-dependent effect is evident from homozygous mouse models, in which femurs measured 60% and humeri 56% of wild-type lengths[Lin Chen et al., 1999], and from knock-in mice showing phenotypic severity proportional to FGFR3 G380R copy number[Yi-Ching Lee et al., 2017].

### Craniofacial Abnormalities

Midface hypoplasia arises primarily from impaired endochondral ossification in craniofacial cartilage and premature closure of the spheno-occipital synchondrosis[S. Yamanaka et al., 2017; G. Rignol et al., 2021; D. Ornitz & L. Legeai-Mallet, 2017]. The skull base, nasal septum, and most midface bones form endochondrally, and their growth depends on patent synchondroses[G. Rignol et al., 2021]. Mandibular hypoplasia results from disrupted Meckel's and condylar cartilages, with Dkk1 overexpression and reduced Wnt/β-catenin signaling identified as key mediators[M. Biosse Duplan et al., 2016; Briantana Raveendranathan et al., 2026]. Premature cranial suture fusion—affecting the jugum limitans, metopic, and coronal sutures—indicates that membranous ossification is also affected[Yi-Ching Lee et al., 2017; F. di Rocco et al., 2014; D. Ornitz & L. Legeai-Mallet, 2017].

### Foramen Magnum Stenosis

Premature ossification and closure of the skull-base synchondroses surrounding the foramen magnum shortens the cranial base and narrows the foramen[T. Matsushita et al., 2008; G. Rignol et al., 2021; S. Yamanaka et al., 2017]. Rico-Llanos et al. showed that this premature fusion occurs immediately after birth in a mouse model, and that early FGFR3-inhibitor treatment (from day 1) significantly rescued the phenotype while late treatment (from day 4, equivalent to ~5 months in humans) provided weak to no rescue[Gustavo A. Rico-Llanos et al., 2024]. This timing-dependent response has implications for clinical therapy initiation.

### Spinal Stenosis

Premature vertebral neurocentral synchondrosis closure has been observed in ACH mouse models[T. Matsushita et al., 2008] and is proposed to contribute to spinal canal stenosis[T. Matsushita et al., 2008; D. Ornitz & L. Legeai-Mallet, 2017]. ACH mice show reduced lumbar vertebral body and pedicle dimensions and intervertebral disc abnormalities[D. Komla-Ebri et al., 2016]. These structural changes can cause myelopathy, radiculopathy, and neurogenic claudication[T. Matsushita et al., 2008; D. Ornitz & L. Legeai-Mallet, 2017].

### Other Complications

Insufficient cranial-base growth and midface hypoplasia are linked to obstructive sleep apnea, otitis media, and dental malocclusion[T. Matsushita et al., 2008]. Recurrent otitis media can lead to conductive hearing loss, and restrictive respiratory insufficiency is attributed to small chest size[D. Ornitz & L. Legeai-Mallet, 2017]. Acanthosis nigricans is primarily associated with SADDAN and the p.Lys650Met mutation rather than typical ACH[D. Ornitz & L. Legeai-Mallet, 2017].

------------------------------------------------------------------------

## Treatment Mechanisms and Targets

The table below summarizes all current and experimental therapies discussed across the sources, organized by their position in the FGFR3 signaling axis.

| Treatment | Signaling-Axis Target | Mechanism of Action | Efficacy Evidence | Development Stage | Key Limitations |
|----|----|----|----|----|----|
| Vosoritide / BMN-111 (CNP analog) | Downstream: MAPK at RAF1 via NPR2/cGMP/cGKII | Inhibits ERK1/2 phosphorylation; promotes hypertrophy and matrix production | Recovered bone growth in Fgfr3Y367C/+ mice; improved axial/appendicular lengths; reduced ERK1/2 phosphorylation in human chondrocytes; sustained growth velocity in phase 2 children | Phase 2/3 clinical trial; approved for clinical use | Does not activate STAT1 pathway; no effect on STAT1-mediated proliferation inhibition; uncertain durability due to possible natriuretic-peptide resistance; no skull development changes reported |
| Recifercept (soluble FGFR3 decoy) | Extracellular: ligand sequestration | Sequesters FGF ligands, preventing binding to mutant FGFR3 | Prevented premature synchondrosis ossification; improved skull shape, foramen magnum area; restored body weight and long-bone growth in mice; decreased mortality from \>60% to 12% | Phase 2 clinical trial | Cannot distinguish decoy effect from possible inhibitory heterodimer formation; early treatment may be required |
| NVP-BGJ398 / infigratinib (pan-FGFR TKI) | Receptor kinase | Inhibits FGFR3 phosphorylation; suppresses MAPK, STAT1, SOX9, PLCgamma | Improved growth plate, long bones, skull base, foramen magnum, synchondroses, IVDs in mice; corrected mandibular cartilage defects; early treatment rescued cranial phenotype | Preclinical | 100 nM effective but 1 μM caused overgrowth; short treatment may be insufficient; toxicity concerns for pan-FGFR inhibition |
| A31 (TKI) | Receptor kinase | Inhibits constitutive FGFR3 phosphorylation | Restored embryonic dwarf femur size ex vivo (2.6× greater increase than WT); restored cell-cycle regulators and chondrocyte differentiation | Preclinical | In vivo efficacy not reported |
| KY-065 (CDK8 inhibitor) | Downstream: CDK8-STAT1 Ser727 | Represses STAT1 Ser727 phosphorylation; restores chondrogenic differentiation without affecting MAPK | Elongated long bones and improved growth-plate cytoarchitecture in Fgfr3Ach mice at 10 mg/kg daily | Preclinical | Does not target MAPK pathway; clinical safety unknown |
| CREB inhibitor 666-15 | Downstream: CREB in resting zone | Inhibits CREB-dependent disruption of resting-zone chondrocyte properties | Partially restored bone growth, growth-plate structure, and zone heights in Fgfr3Ach mice | Preclinical | CREB has multi-organ roles; cartilage-directed delivery proposed but not tested |
| RBM-007 (FGF2-binding RNA aptamer) | Extracellular: ligand trap | Neutralizes FGF2 to prevent FGFR3 activation | Rescued proliferation, matrix, senescence, and differentiation in culture; restored bone growth in ACH mice | ACH clinical trial program initiated | Activation by other FGF ligands not blocked; axial structures not assessed |
| Meclozine | Downstream: ERK phosphorylation | Downregulates ERK1/2 phosphorylation (possibly via phosphatase activation or MEK–ERK uncoupling) | Rescued proliferation in mutant FGFR3 cells; attenuated FGF2-mediated tibia growth inhibition; did not enlarge foramen magnum or spinal canal in mice | Preclinical; FDA-approved for motion sickness | Patient effectiveness unestablished; limited craniofacial benefit |
| Dkk1 inhibition | Downstream: Wnt/beta-catenin | Blocks Dkk1-mediated Wnt suppression; restores canonical Wnt signaling | Increased mandible size and condylar cartilage elongation; partial correction of differentiation defects in organ culture | Preclinical ex vivo | In vivo efficacy and safety unknown |
| CNP (endogenous/transgenic) | Downstream: MAPK | GC-B-mediated inhibition of MAPK; corrects ECM synthesis | Counteracted dwarfism in ACH mice; rescued midfacial hypoplasia and foramen magnum stenosis when expressed as circulating CNP; partially rescued synchondrosis closure | Preclinical genetic models | No effect on STAT-1 pathway; short half-life requiring continuous delivery for native CNP |
| Rapamycin (mTOR inhibitor) | Downstream: mTOR | Rescues primary cilium length and IFT20 trafficking | Cilium and IFT20 rescue in chondrocyte models | Preclinical in vitro | Bone-length effects not reported |
| PTH(1-34) / teriparatide | Growth-plate regulation | Promotes chondrocyte proliferation and differentiation | Rescued retarded skeletal development in Fgfr3 K544E/+ mice | Preclinical | Human use limited to 2 years for osteoporosis; long-term ACH safety unknown |
| Statins | Uncertain mechanism | Proposed chondrogenesis improvement | Rescued ACH iPSC chondrogenesis and corrected skeletal phenotype in mice; conflicting results in other studies | Preclinical | Mechanism unresolved; some studies show impaired cartilage |
| Growth hormone | Non-FGFR3-specific anabolic | Pro-anabolic stimulation of cartilage | Modest short-term height-velocity increase; uncertain long-term benefit | Clinical (not routinely recommended) | Unknown body-proportion effects; no sustained long-term benefit |
| Surgical limb lengthening | Mechanical (no molecular target) | Osteotomy, fixation, and distraction | Average ~20.5 cm gain; improved function and quality of life | Clinical | Painful; infection, contracture, fracture risks; controversial |
| FGFR TKIs (SU5402, PD173074, AZD1480, AZD4547) | Receptor kinase | Inhibit FGFR activation broadly | Relieved FGFR-mediated proliferation and maturation inhibition in culture and limb rudiments; no skeletal improvement in newborn mice | Preclinical; failed in vivo | Lethal toxicity (liver, lungs, kidneys); no FGFR3 selectivity; extensive off-target kinase activity |

The therapeutic landscape reflects the multi-pathway nature of ACH pathophysiology. Vosoritide, the first approved disease-modifying therapy, targets the MAPK arm through CNP/NPR2 signaling[D. Ornitz & L. Legeai-Mallet, 2017; F. Lorget et al., 2012], but it does not address STAT1-mediated proliferation inhibition[A. Yasoda et al., 2004; D. Gonçalvès et al., 2020] or CREB-driven resting-zone pathology[Nanao Horike et al., 2026]. This mechanistic gap motivates combination approaches. Horike et al. proposed combining vosoritide (targeting MAPK in proliferative/hypertrophic zones) with CREB inhibitor 666-15 (targeting the resting zone), though this combination has not been tested[Nanao Horike et al., 2026]. KY-065 targets STAT1 Ser727 phosphorylation without affecting MAPK[Koki Sadamori et al., 2024], representing another complementary approach. Approaches targeting the receptor itself (TKIs, decoy receptors, aptamers) have the theoretical advantage of inhibiting all downstream branches simultaneously[D. Komla-Ebri et al., 2016; G. Rignol et al., 2021; T. Kimura et al., 2021], but face challenges of selectivity and toxicity[I. Gudernova et al., 2016].

A critical translational finding is the importance of treatment timing. Rico-Llanos et al. demonstrated that early postnatal treatment (from day 1) was essential for cranial-base rescue, while late treatment (from day 4, ~5 months human equivalent) improved only long-bone growth[Gustavo A. Rico-Llanos et al., 2024]. This aligns with the observation that skull-base synchondrosis closure occurs very early postnatally[G. Rignol et al., 2021; Gustavo A. Rico-Llanos et al., 2024], and has led to arguments for prenatal therapy development[Gustavo A. Rico-Llanos et al., 2024].

------------------------------------------------------------------------

## Synthesis

The evidence converges on a coherent pathophysiological model: the FGFR3 G380R mutation, present in \>97% of ACH cases[D. Ornitz & L. Legeai-Mallet, 2017; F. Rousseau et al., 1994], produces receptor gain-of-function through impaired down-regulation and prolonged signaling rather than purely constitutive activation[E. Monsonego-Ornan et al., 2000; D. Gonçalvès et al., 2020]. This activates at least three major downstream branches with distinct growth-plate zone contributions: MAPK/ERK controls differentiation and matrix production[D. Ornitz & L. Legeai-Mallet, 2017; S. Murakami et al., 2004], STAT1 controls proliferation[S. Murakami et al., 2004; A. Parafioriti et al., 2009], and CREB disrupts resting-zone chondrocyte stem-cell properties[Nanao Horike et al., 2026]. The parallel engagement of these pathways explains why single-pathway therapies achieve partial but incomplete correction.

However, apparent discrepancies exist regarding the precise nature of FGFR3 activation. Some studies report predominantly ligand-dependent activation for G380R at moderate expression levels[E. Monsonego-Ornan et al., 2000; T. Kimura et al., 2021], while others describe ligand-independent phosphorylation[L. Legeai-Mallet et al., 2004; Lin Chen et al., 1999]. This discrepancy likely reflects expression-level and mutation-specific differences: at physiological expression, G380R activation remains largely ligand-dependent with impaired receptor clearance[E. Monsonego-Ornan et al., 2000], whereas overexpression systems may artifactually show ligand-independent activity[T. Kimura et al., 2021]. The rarer cysteine-substitution mutations (e.g., Gly375Cys) genuinely promote ligand-independent dimerization through unpaired cysteine bonds[Lin Chen et al., 1999; E. Monsonego-Ornan et al., 2000].

The impact on membranous ossification represents an important area of evolving understanding. While ACH was historically considered a disorder of endochondral ossification alone, multiple studies now document premature cranial suture fusion[Yi-Ching Lee et al., 2017; F. di Rocco et al., 2014] and calvarial abnormalities[D. Komla-Ebri et al., 2016], establishing that membranous ossification is also affected. This has direct therapeutic implications: interventions aimed solely at growth-plate cartilage may not fully address craniofacial complications.

The timing-dependent treatment response deserves emphasis as a reconciling observation for apparently conflicting therapy results. Studies showing robust cranial-base rescue used very early postnatal treatment[Gustavo A. Rico-Llanos et al., 2024; D. Komla-Ebri et al., 2016], while those with more limited craniofacial effects initiated therapy later or used agents with restricted tissue access[D. Ornitz & L. Legeai-Mallet, 2017]. The critical window is dictated by the rapid postnatal onset of synchondrosis closure: bony bridges appear as early as postnatal day 3 in mice[G. Rignol et al., 2021], and once fused, synchondroses cannot be reopened by pharmacological means[T. Matsushita et al., 2008; Gustavo A. Rico-Llanos et al., 2024]. For long bones, whose growth plates remain active throughout childhood, treatment timing is less critical[Gustavo A. Rico-Llanos et al., 2024]. This compartmental timing difference means that early-initiated therapy can address both cranial and appendicular skeletal defects[Gustavo A. Rico-Llanos et al., 2024], while later-initiated therapy (including the current clinical standard beginning at age 2 years[Gustavo A. Rico-Llanos et al., 2024]) primarily benefits long-bone growth, leaving cranial abnormalities largely unaddressed. This evidence provides a mechanistic rationale for earlier treatment initiation and potentially prenatal intervention[Gustavo A. Rico-Llanos et al., 2024].

## References

1. PMID:27260401 M. Biosse Duplan, D. Komla-Ebri, Y. Heuzé, Valentin Estibals, Emilie Gaudas, N. Kaci, C. Benoist-Lasselin, M. Zérah, I. Kramer, M. Kneissel, Diana Grauss Porta, F. di Rocco, & L. Legeai-Mallet. (2016). Meckel’s and condylar cartilages anomalies in achondroplasia result in defective development and growth of the mandible. Human Molecular Genetics. https://doi.org/10.1093/hmg/ddw153 PMCID:PMC5181594
2. PMID:22072392 Aurélie Jonquoy, Emilie Mugniery, C. Benoist-Lasselin, N. Kaci, L. Le Corre, F. Barbault, A. Girard, Y. Le Merrer, P. Busca, L. Schibler, A. Munnich, & L. Legeai-Mallet. (2012). A novel tyrosine kinase inhibitor restores chondrocyte differentiation and promotes bone growth in a gain-of-function Fgfr3 mouse model.. Human Molecular Genetics. https://doi.org/10.1093/hmg/ddr514
3. PMID:10587515 Lin Chen, R. Adar, X. Yang, E. Monsonego, Cui-ling Li, P. Hauschka, A. Yayon, & C. Deng. (1999). Gly369Cys mutation in mouse FGFR3 causes achondroplasia by affecting both chondrogenesis and osteogenesis.. Journal of Clinical Investigation. https://doi.org/10.1172/JCI6690 PMCID:PMC409856
4. PMID:41748604 Nanao Horike, Seiya Oura, Saeko Koyamatsu, N. Tanaka, Yuki Iimori, K. Fujita, T. Nemoto, M. Ikawa, & N. Tsumaki. (2026). Excess FGFR3 signaling in achondroplasia disrupts turnover of resting zone chondrocytes via CREB signaling. Nature Communications. https://doi.org/10.1038/s41467-026-69507-9 PMCID:PMC12946275
5. PMID:18923003 T. Matsushita, W. Wilcox, Yuk-Yu Chan, Aya Kawanami, H. Bukulmez, Gener C. Balmes, P. Krejčı́, P. Mekikian, K. Otani, I. Yamaura, M. Warman, D. Givol, & S. Murakami. (2008). FGFR3 promotes synchondrosis closure and fusion of ossification centers through the MAPK pathway.. Human Molecular Genetics. https://doi.org/10.1093/hmg/ddn339 PMCID:PMC2638772
6. PMID:14702637 A. Yasoda, Y. Komatsu, H. Chusho, T. Miyazawa, A. Ozasa, M. Miura, T. Kurihara, T. Rogi, Shoji Tanaka, M. Suda, N. Tamura, Y. Ogawa, & K. Nakao. (2004). Overexpression of CNP in chondrocytes rescues achondroplasia through a MAPK-dependent pathway. Nature Medicine. https://doi.org/10.1038/nm971
7. PMID:24048522 Stéphanie Garcia, B. Dirat, Thomas Tognacci, N. Rochet, Xavier Mouska, S. Bonnafous, S. Patouraux, A. Tran, P. Gual, Y. le Marchand-Brustel, I. Gennero, & E. Gouze. (2013). Postnatal Soluble FGFR3 Therapy Rescues Achondroplasia Symptoms and Restores Bone Growth in Mice. Science Translational Medicine. https://doi.org/10.1126/scitranslmed.3006247
8. PMID:23200862 F. Lorget, N. Kaci, Jeff W. Peng, C. Benoist-Lasselin, E. Mugniery, Todd Oppeneer, D. Wendt, S. Bell, S. Bullens, S. Bunting, L. Tsuruda, C. O’Neill, F. Di Rocco, A. Munnich, & L. Legeai-Mallet. (2012). Evaluation of the therapeutic potential of a CNP analog in a Fgfr3 mouse model recapitulating achondroplasia.. American Journal of Human Genetics. https://doi.org/10.1016/j.ajhg.2012.10.014 PMCID:PMC3516592
9. PMID:10607835 O. Segev, Irina Chumakov, Z. Nevo, D. Givol, L. Madar-Shapiro, Y. Sheinin, M. Weinreb, & A. Yayon. (2000). Restrained chondrocyte proliferation and maturation with abnormal growth plate vascularization and ossification in human FGFR-3(G380R) transgenic mice.. Human Molecular Genetics. https://doi.org/10.1093/HMG/9.2.249
10. PMID:39423254 Gustavo A. Rico-Llanos, František Špoutil, Eva Blahova, Adolf Koudelka, M. Procházková, A. Czyrek, B. Fafilek, J. Procházka, M. Gonzalez Lopez, J. Křivánek, R. Sedláček, D. Krakow, Y. Nonaka, Yoshikazu Nakamura, & P. Krejčı́. (2024). Achondroplasia: aligning mouse model with human clinical studies shows crucial importance of immediate postnatal start of the therapy. Journal of Bone and Mineral Research. https://doi.org/10.1093/jbmr/zjae173 PMCID:PMC11638852
11. PMID:20673820 S. Pannier, E. Mugniery, Aurélie Jonquoy, C. Benoist-Lasselin, T. Odent, J. Jais, A. Munnich, & L. Legeai-Mallet. (2010). Delayed bone age due to a dual effect of FGFR3 mutation in Achondroplasia.. Bone. https://doi.org/10.1016/j.bone.2010.07.020
12. PMID:7702086 I. Stoilov, M. Kilpatrick, & P. Tsipouras. (1995). A common FGFR3 gene mutation is present in achondroplasia but not in hypochondroplasia.. American journal of medical genetics. https://doi.org/10.1002/AJMG.1320550132
13. PMID:39674288 Koki Sadamori, Takuya Kubo, Tomoki Yoshida, Megumi Yamamoto, Yui Shibata, Kazuya Fukasawa, Kazuya Tokumura, Tetsuhiro Horie, Takuya Kadota, R. Yamakawa, H. Hojo, N. Tanaka, Tatsuya Kitao, H. Shirahase, & E. Hinoi. (2024). CDK8 inhibitor KY-065 rescues skeletal abnormalities in achondroplasia model mice.. Biochimica et Biophysica Acta - Molecular Basis of Disease. https://doi.org/10.1016/j.bbadis.2024.167626
14. PMID:24324705 M. Matsushita, H. Kitoh, B. Ohkawara, Kenichi Mishima, Hiroshi Kaneko, M. Ito, A. Masuda, N. Ishiguro, & K. Ohno. (2013). Meclozine Facilitates Proliferation and Differentiation of Chondrocytes by Attenuating Abnormally Activated FGFR3 Signaling in Achondroplasia. PLoS ONE. https://doi.org/10.1371/journal.pone.0081569 PMCID:PMC3852501
15. PMID:28644737 S. Yamanaka, K. Nakao, N. Koyama, Yu Isobe, Yoriko Ueda, Yugo Kanai, Eri Kondo, Toshihito Fujii, M. Miura, A. Yasoda, K. Nakao, & K. Bessho. (2017). Circulatory CNP Rescues Craniofacial Hypoplasia in Achondroplasia. Journal of dentistry research. https://doi.org/10.1177/0022034517716437
16. PMID:35229060 G. Rignol, Stéphanie Garcia, Florence Authier, Kaamula Smith, Lionel Tosello, R. Marsault, P. Dellugat, D. Gonçalvès, Marlene Brouillard, J. Stavenhagen, L. Santarelli, C. Czech, & E. Gouze. (2021). Longitudinal Imaging of the Skull Base Synchondroses Demonstrate Prevention of a Premature Ossification After Recifercept Treatment in Mouse Model of Achondroplasia. JBMR Plus. https://doi.org/10.1002/jbm4.10568 PMCID:PMC8861980
17. PMID:27987249 D. Ornitz, & L. Legeai-Mallet. (2017). Achondroplasia: Development, Pathogenesis, and Therapy. Developmental Dynamics. https://doi.org/10.1002/dvdy.24479 PMCID:PMC5354942
18. PMID:12816345 D. Aviezer, M. Golembo, & A. Yayon. (2003). Fibroblast growth factor receptor-3 as a therapeutic target for Achondroplasia--genetic short limbed dwarfism.. Current Drug Targets. https://doi.org/10.2174/1389450033490993
19. PMID:42650460 Rebecca-Cristiana Șerban, Andreea-Mădălina Mituț-Velișcu, Alexandra-Aurora Dumitra, Liana Marica, C. Popescu, Andrei C. Costache, Șerban Teona, A. Riza, Rodica Dîrnu, R. Văruţ, & I. Streață. (2026). From FGFR3 Hyperactivation to Disease-Modifying Therapy in Pediatric Achondroplasia: Molecular Mechanisms, Clinical Evidence, and Emerging Treatments. Children. https://doi.org/10.3390/children13081121 PMCID:PMC13511201
20. PMID:17950653 P. Richette, T. Bardin, & C. Stheneur. (2008). Achondroplasia: from genotype to phenotype.. Joint, bone, spine : revue du rhumatisme. https://doi.org/10.1016/J.JBSPIN.2007.06.007
21. PMID:35546069 R. Savarirayan. (2022). Emerging drug targets for achondroplasia. Expert opinion on therapeutic targets. https://doi.org/10.1080/14728222.2022.2077722
22. PMID:29040558 Ludovic Martin, N. Kaci, Valentin Estibals, N. Goudin, M. Garfa-Traoré, C. Benoist-Lasselin, E. Dambroise, & L. Legeai-Mallet. (2018). Constitutively-active FGFR3 disrupts primary cilium length and IFT20 trafficking in various chondrocyte models of achondroplasia. Human Molecular Genetics. https://doi.org/10.1093/hmg/ddx374
23. PMID:26684019 L. Legeai-Mallet. (2016). C-Type Natriuretic Peptide Analog as Therapy for Achondroplasia.. Endocrine Development. https://doi.org/10.1159/000439334
24. PMID:27064282 D. Komla-Ebri, E. Dambroise, I. Kramer, C. Benoist-Lasselin, N. Kaci, C. Le Gall, Ludovic Martin, P. Busca, F. Barbault, D. Graus-Porta, A. Munnich, M. Kneissel, F. di Rocco, M. Biosse Duplan, & L. Legeai-Mallet. (2016). Tyrosine kinase inhibitor NVP-BGJ398 functionally improves FGFR3-related dwarfism in mouse model.. Journal of Clinical Investigation. https://doi.org/10.1172/JCI83926 PMCID:PMC4855917
25. PMID:14871928 S. Murakami, Gener C. Balmes, Sandra McKinney, Zhao-Ping Zhang, D. Givol, & B. De Crombrugghe. (2004). Constitutive activation of MEK1 in chondrocytes causes Stat1-independent achondroplasia-like dwarfism and rescues the Fgfr3-deficient mouse phenotype.. Genes & Development. https://doi.org/10.1101/GAD.1179104 PMCID:PMC338282
26. PMID:8078586 F. Rousseau, J. Bonaventure, L. Legeai-Mallet, A. Pelet, J. Rozet, P. Maroteaux, M. Merrer, & A. Munnich. (1994). Mutations in the gene encoding fibroblast growth factor receptor-3 in achondroplasia. Nature. https://doi.org/10.1038/371252A0
27. PMID:19802676 A. Parafioriti, S. Bianco, D. Barisani, E. Armiraglio, G. Peretti, & W. Albisetti. (2009). Increased p21 expression in chondrocytes of achondroplasic children independently from the presence of the G380R FGFR3 mutation. Journal of Orthopaedic Science. https://doi.org/10.1007/s00776-009-1355-6
28. PMID:33952673 T. Kimura, M. Bosáková, Y. Nonaka, E. Hrubá, K. Yasuda, Satoshi Futakawa, T. Kubota, B. Fafilek, Tomas Gregor, Sara P. Abraham, Regina Gomolkova, Silvie Belaskova, M. Pešl, F. Csukasi, I. Durán, M. Fujiwara, M. Kavková, T. Zikmund, Josef Kaiser, M. Buchtová, D. Krakow, Yoshikazu Nakamura, K. Ozono, & P. Krejčı́. (2021). An RNA aptamer restores defective bone growth in FGFR3-related skeletal dysplasia in mice. Science Translational Medicine. https://doi.org/10.1126/scitranslmed.aba4226
29. PMID:14751560 L. Legeai-Mallet, C. Benoist-Lasselin, Arnold Munnich, & Jacky Bonaventure. (2004). Overexpression of FGFR3, Stat1, Stat5 and p21Cip1 correlates with phenotypic severity and defective chondrocyte differentiation in FGFR3-related chondrodysplasias.. Bone. https://doi.org/10.1016/J.BONE.2003.09.002
30. PMID:41954527 Briantana Raveendranathan, Valentin Estibals, Eric Pulido, Clara Lemoine, N. Kaci, Rachel Pereur, M. Zarhrate, Sébastien Dupichaud, E. Dambroise, L. Legeai-Mallet, & M. Biosse Duplan. (2026). Dkk1 inhibition restores mandibular growth in an achondroplasia mouse model. Biology Open. https://doi.org/10.1242/bio.062540 PMCID:PMC13094333
31. PMID:24419316 F. di Rocco, M. Biosse Duplan, Y. Heuzé, N. Kaci, D. Komla-Ebri, A. Munnich, Emilie Mugniery, C. Benoist-Lasselin, & L. Legeai-Mallet. (2014). FGFR3 mutation causes abnormal membranous ossification in achondroplasia.. Human Molecular Genetics. https://doi.org/10.1093/hmg/ddu004
32. PMID:17561467 Daisuke Harada, Y. Yamanaka, Koso Ueda, R. Nishimura, T. Morishima, Y. Seino, & Hiroyuki Tanaka. (2007). Sustained phosphorylation of mutated FGFR3 is a crucial feature of genetic dwarfism and induces apoptosis in the ATDC5 chondrogenic cell line via PLCgamma-activated STAT1.. Bone. https://doi.org/10.1016/J.BONE.2006.11.030
33. M. Naski, Jennifer S. Colvin, J. Coffin, & D. Ornitz. (1998). Repression of hedgehog signaling and BMP4 expression in growth plate cartilage by fibroblast growth factor receptor 3.. Development
34. Qing Wang, R. P. Green, Guo-Yan Zhao, & D. Ornitz. (2001). Differential regulation of endochondral bone growth and joint development by FGFR1 and FGFR3 tyrosine kinase domains.. Development
35. PMID:10571691 S. Garofalo, Michal Kliger-Spatz, Jeremy L. Cooke, Orit Wolstin, G. P. Lunstrum, Sharon M. Moshkovitz, W. Horton, & A. Yayon. (1999). Skeletal Dysplasia and Defective Chondrocyte Differentiation by Targeted Overexpression of Fibroblast Growth Factor 9 in Transgenic Mice. Journal of Bone and Mineral Research. https://doi.org/10.1359/jbmr.1999.14.11.1909
36. PMID:33370388 D. Gonçalvès, G. Rignol, P. Dellugat, Guido Hartmann, Stephanie Sarrazy Garcia, J. Stavenhagen, L. Santarelli, E. Gouze, & C. Czech. (2020). In vitro and in vivo characterization of Recifercept, a soluble fibroblast growth factor receptor 3, as treatment for achondroplasia. PLoS ONE. https://doi.org/10.1371/journal.pone.0244368 PMCID:PMC7769458
37. PMID:26494904 I. Gudernova, I. Veselá, L. Balek, M. Buchtová, Hana Dosedělová, M. Kunova, J. Pivnička, I. Jelínková, L. Roubalová, A. Kozubı́k, & P. Krejčı́. (2016). Multikinase activity of fibroblast growth factor receptor (FGFR) inhibitors SU5402, PD173074, AZD1480, AZD4547 and BGJ398 compromises the use of small chemicals targeting FGFR catalytic activity for therapy of short-stature syndromes.. Human Molecular Genetics. https://doi.org/10.1093/hmg/ddv441
38. PMID:28230213 Yi-Ching Lee, I-Wen Song, Ya-Ju Pai, Sheng Chen, & Yuan-Tsong Chen. (2017). Knock-in human FGFR3 achondroplasia mutation as a mouse model for human skeletal dysplasia. Scientific Reports. https://doi.org/10.1038/srep43220 PMCID:PMC5322349
39. PMID:10611230 E. Monsonego-Ornan, R. Adar, T. Feferman, O. Segev, & A. Yayon. (2000). The Transmembrane Mutation G380R in Fibroblast Growth Factor Receptor 3 Uncouples Ligand-Mediated Receptor Activation from Down-Regulation. Molecular and Cellular Biology. https://doi.org/10.1128/MCB.20.2.516-522.2000 PMCID:PMC85119
40. PMID:10646125 J. Henderson, M. Naski, M. Aarts, Da-Shen Wang, Li Cheng, D. Goltzman, & D. Ornitz. (2000). Expression of FGFR3 with the G380R Achondroplasia Mutation Inhibits Proliferation and Maturation of CFK2 Chondrocytic Cells. Journal of Bone and Mineral Research. https://doi.org/10.1359/jbmr.2000.15.1.155


## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 92 |
| Resolved | 92 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 92 |
| On topic | 59 |
| Off topic | 0 |

All extracted references resolved successfully.
