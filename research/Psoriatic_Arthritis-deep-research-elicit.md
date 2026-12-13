---
provider: elicit
model: Elicit Research Report
cached: false
start_time: '2026-12-12T19:01:43.086025'
end_time: '2026-12-12T19:08:19.867514'
duration_seconds: 396.78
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
    max_search_papers: 50
    max_extract_papers: 10
    poll_interval: 30
    max_results: 20
    corpus: elicit
    search_mode: semantic
    type_tags: []
provider_instance_url: https://elicit.com/api/v2
provider_job_id: 5a179464-e905-4ff5-a123-71079618136d
provider_job_url: https://elicit.com/review/5a179464-e905-4ff5-a123-71079618136d
run_metadata:
  session_id: 5a179464-e905-4ff5-a123-71079618136d
  title: Psoriatic Arthritis Mechanisms
  max_search_papers: 50
  max_extract_papers: 10
citation_count: 10
reference_validation:
  total_references: 10
  verified: 9
  not_found: 1
  unverifiable: 0
  confabulation_rate: 0.1
  relevance_assessed: 9
  on_topic: 1
  unresolved_references:
  - DOI:10.1097/01.bor.0000129718.13939.81%3C
  needs_review: true
  validator_version: 0.8.0
---

## Question

What are the pathophysiological mechanisms of Psoriatic Arthritis (MONDO:0011849)? Cover the causal genes or triggers (recorded causal genes: not recorded), the molecular and cellular pathways, the cell types and tissues involved, how these mechanisms produce the major clinical phenotypes and complications, and which mechanisms current or experimental treatments target.


## Output

# Psoriatic Arthritis Mechanisms

Psoriatic arthritis (PsA) arises from a polygenic genetic background — prominently HLA-B\*27 for joint/axial disease and variants in IL23R, TRAF3IP2, ERAP1, CARD14, and NOS2[M. Vecellio et al., 2021; A. Sukhov et al., 2016] — acted upon by environmental triggers including mechanical stress at entheses[G. Schett et al., 2022; M. Chimenti et al., 2013], microbial dysbiosis preceding disease onset[G. Schett et al., 2022], and metabolic factors such as obesity[G. Schett et al., 2022]. The IL-23/IL-17 axis and TNF signaling are the central inflammatory pathways[M. Vecellio et al., 2021; G. Schett et al., 2022]. IL-23 drives Th17 differentiation via JAK2/TYK2–STAT3–RORγT signaling[M. Vecellio et al., 2021], and downstream IL-17 and TNF activate osteoclasts, macrophages, synovial fibroblasts, and keratinocytes[M. Vecellio et al., 2021; A. Sukhov et al., 2016]. Key participating cell types include Th17 cells predominating in joints, IL-17/IL-22-producing CD4+ cells in skin[M. Vecellio et al., 2021], CD8+ T cells showing oligoclonal expansion in synovium[M. Chimenti et al., 2013], and monocyte/macrophages producing S100A8/A9 alarmins linking entheseal and synovial inflammation[M. Chimenti et al., 2013]. The primary tissue compartments are entheses — proposed as the initial disease site where mechanoinflammation triggers immune activation[M. Chimenti et al., 2013] — synovium showing lining hyperplasia, immune infiltration, and angiogenesis[M. Chimenti et al., 2013], and skin with IL-23/IL-17-driven epidermal hyperplasia[M. Vecellio et al., 2021]. Bone erosion is driven by RANKL/RANK-mediated osteoclastogenesis potentiated by TNF[A. Anandarajah & C. Ritchlin, 2004; A. Sukhov et al., 2016], while new bone formation involves IL-22 and osteoblast activation through BMP/WNT pathways[M. Vecellio et al., 2021; A. Sukhov et al., 2016].

These mechanisms map differentially onto clinical phenotypes: TNF inhibition benefits all PsA domains comparably[Arlene B. Bravo & A. Kavanaugh, 2019], whereas IL-12/IL-23 inhibition is effective for skin and peripheral arthritis but not axial disease[Arlene B. Bravo & A. Kavanaugh, 2019], and IL-17A blockade shows stronger skin than joint responses[M. Vecellio et al., 2021]. This domain-specific treatment efficacy indicates that pathway dominance varies by tissue compartment, with axial disease appearing more TNF-dependent and potentially linked to HLA-B\*27-mediated mechanisms[M. Vecellio et al., 2021; A. Sukhov et al., 2016]. Current biologics target TNF (etanercept, adalimumab), IL-12/23 p40 (ustekinumab), IL-23 p19 (guselkumab), IL-17A (secukinumab, ixekizumab), and IL-17RA (brodalumab)[M. Vecellio et al., 2021; A. Sukhov et al., 2016], with JAK inhibitors and PDE4 inhibitors as additional options[M. Vecellio et al., 2021]. GM-CSF has been identified as an emerging therapeutic target based on increased GM-CSF-producing cells in PsA blood and synovium[M. Vecellio et al., 2021]. The specific mechanism driving transition from cutaneous psoriasis to PsA — which occurs in only 20–30% of psoriasis patients[A. Sukhov et al., 2016] — remains unestablished despite genetic and immunological distinctions between the two conditions.

# Results

## Characteristics of Included Studies

All ten sources are reviews or syntheses of existing literature rather than primary experimental studies. No source reported a single original cohort, experimental model, or clinical trial as its own methodology. The evidence base drawn upon across these reviews includes genome-wide association studies (GWAS), animal models, in vitro and ex vivo human tissue studies, histological analyses, and clinical trial data.

| Study | Full text retrieved? | Study Type | Evidence Base Summarized | Key Tissues/Samples Discussed |
|----|----|----|----|----|
| G. Schett et al., 2022 | No | Narrative review | Genetic, biomechanical, metabolic, microbial, and cytokine mechanisms | Skin, entheses, joints, gut epithelium, adipose tissue |
| M. Vecellio et al., 2021 | Yes | Narrative review synthesizing GWAS, patient-sample, and animal-model studies | IL-23/IL-17 axis genetics, immunopathogenesis, and therapeutics | Peripheral blood, lesional skin, synovium, synovial fluid |
| A. Anandarajah & C. Ritchlin, 2004 | Yes | Narrative review | Genetic associations, immune pathways, angiogenesis, enthesitis, bone resorption | Synovium, blood, synovial vasculature, bone |
| Lucy E. Durham et al., 2015 | No | Review synthesizing GWAS, murine models, and in vitro studies | IL-17 pathway in psoriasis and PsA | Patients' cells or tissue biopsies (not further specified) |
| M. Chimenti et al., 2019 | No | Systematic review (PRISMA; PubMed, 1970–2019) | Innate immunity, autoimmunity, bone remodeling, therapeutic targets | Not specified in abstract |
| F. Caso et al., 2019 | No | Review (methodology not specified) | Genetic, environmental, immunological, and epigenetic factors | Not specified in abstract |
| M. Frleta et al., 2014 | No | Review of IL-17 family, IL-23 pathway, and clinical trials | IL-17/IL-23 pathways and treatment outcomes | Not specified in abstract |
| A. Sukhov et al., 2016 | Yes | Comprehensive narrative review synthesizing GWAS, animal models, and molecular studies | Genetic, cellular, ethnic, and geographic mediators of psoriasis and PsA | Human synovium, synovial fluid, psoriatic skin, murine models |
| Arlene B. Bravo & A. Kavanaugh, 2019 | No | Review of targeted-therapy data using clinical-trial outcomes to infer mechanisms | Biologic and targeted synthetic therapies in PsA | Human clinical-trial populations (tissue/sample not specified) |
| M. Chimenti et al., 2013 | No | Review summarizing histological, biomarker, and treatment evidence | Synovial immunomodulation, S100A8/A9, complement, anti-TNF effects | Synovium, skin, plasma |

Because all ten sources are reviews, the mechanistic claims they report are drawn from underlying primary studies of varying designs and quality. Three sources had full texts available (Vecellio et al., 2021; Anandarajah & Ritchlin, 2004; Sukhov et al., 2016), permitting more detailed extraction; for the remaining seven, findings were limited to abstract-level reporting.

## Causal and Susceptibility Factors

### Genetic Susceptibility

PsA is a polygenic disease with susceptibility loci partially overlapping those of psoriasis vulgaris (PsV)[G. Schett et al., 2022; M. Vecellio et al., 2021]. Genetics alone is insufficient to cause PsA, as demonstrated by incomplete concordance in monozygotic twins[M. Vecellio et al., 2021].

| Factor Category | Specific Factors | Proposed Mechanism or Association | Sources |
|----|----|----|----|
| HLA class I — joint/axial | HLA-B\*27 | Strongest PsA risk allele; associated with axial disease and sacroiliitis; near-contemporaneous skin and musculoskeletal onset with less extensive skin disease | Vecellio 2021, Sukhov 2016, Caso 2019 |
| HLA class I — joint | HLA-B*08, HLA-B*38, HLA-B\*39 | Consistently associated with PsA | Vecellio 2021 |
| HLA class I — skin predominant | HLA-Cw\*0602 (Cw6) | Strongly associated with PsV but only weakly with PsA; also associated with early-onset psoriasis and PsA | Vecellio 2021, Sukhov 2016, Anandarajah 2004 |
| HLA class I — oligoarthritis | HLA-B17/Cw6 | Mostly associated with oligoarthritis | Vecellio 2021 |
| IL-23/IL-17 axis genes | IL23R (rs11209026, rs12044149), IL23A, IL12B, TYK2, STAT3, STAT4 | Variants at IL23R are associated with PsA susceptibility and disease severity; rs11209026 is protective in a Canadian cohort; IL12B is GWAS-significant | Vecellio 2021, Sukhov 2016 |
| NF-κB and signaling | TRAF3IP2 (rs33980500), TNIP1, TNFAIP3, NFKBIA | TRAF3IP2 rs33980500 alters TRAF6 binding; TNFAIP3 may be PsA-enriched; TNIP1 and NFKBIA are listed susceptibility loci | Vecellio 2021, Sukhov 2016 |
| Antigen processing | ERAP1, ERAP2 | ERAP1 processes peptides for HLA presentation; associated with the ankylosing-spondylitis-like PsA subtype | Vecellio 2021, Sukhov 2016 |
| Innate immunity | CARD14 (CARD15 locus), TLR4, NOS2 | CARD14 activates NF-κB, upregulating keratinocyte chemokines and inducing early osteoclast differentiation; CARD15 mutations on chromosome 16 support an innate immune model; NOS2 SNP strongly associated with PsA, with iNOS overexpressed in synovium; TLR4 associated with PsA | Vecellio 2021, Sukhov 2016, Anandarajah 2004 |
| Skin barrier | LCE3 (LCE3B/LCE3C deletions) | Impaired skin-barrier function may enable cross-reactive skin/joint immune responses | Sukhov 2016 |
| Other loci | CSF2, RUNX3, PSMA6, IL12RB2 | CSF2 associated with PsA; RUNX3 linked to CD8+ T-cell differentiation; IL12RB2 GWAS-significant | Vecellio 2021, Sukhov 2016 |

The divergence in HLA associations between PsV and PsA — particularly the strong PsV link to HLA-Cw*0602 versus the strong PsA link to HLA-B*27[M. Vecellio et al., 2021; A. Sukhov et al., 2016] — is one of the principal genetic distinctions between these conditions. Within PsA itself, different HLA alleles are associated with different clinical phenotypes: HLA-B\*27 with axial disease[M. Vecellio et al., 2021; F. Caso et al., 2019; A. Sukhov et al., 2016] and HLA-B17/Cw6 with oligoarthritis[M. Vecellio et al., 2021].

### Epigenetic Mechanisms

Epigenetic regulation of gene expression in PsA includes DNA methylation, genomic imprinting, expression or activity of epigenetic-modifying enzymes, and miRNA-mediated RNA interference[F. Caso et al., 2019]. However, specific targets, patterns, or functional consequences of these mechanisms were not detailed in the available sources.

### Environmental and Mechanical Triggers

Trauma, mechanical stress, and smoking have been cited as possible triggers in genetically predisposed individuals[F. Caso et al., 2019]. Mechanoinflammation — an exaggerated inflammatory response to mechanical loading — is described as pathognomonic for psoriatic skin and musculoskeletal disease, leading to enthesitis and bony spur formation[G. Schett et al., 2022]. Mechanical stress at entheses is proposed to link enthesal tissue with immunologically active synovium[M. Chimenti et al., 2013]. Microbial dysbiosis and alteration of microbiota-produced metabolic factors precede PsA onset and are associated with epithelial barrier changes precipitating inflammation[G. Schett et al., 2022]. A permissive microbiome is described as one of the factors necessary for enthesitis[M. Vecellio et al., 2021]. Metabolic changes related to PsA, including obesity and altered free fatty acid levels, contribute to disease and increase cardiovascular risk[G. Schett et al., 2022].

## Molecular and Cytokine Pathways

### The IL-23/IL-17 Axis

The IL-23/IL-17 axis is the most extensively described pathway across the reviewed sources[M. Vecellio et al., 2021; Lucy E. Durham et al., 2015; M. Frleta et al., 2014; A. Sukhov et al., 2016]. IL-23 binding to IL-23R recruits JAK2 and TYK2, phosphorylates STAT3, induces RORγT, and promotes Th17 differentiation, survival, and expansion[M. Vecellio et al., 2021]. IL-17A and IL-17F can form heterodimers that bind IL-17RA/IL-17RC[M. Vecellio et al., 2021]. Downstream, IL-17 signaling engages Act1–TRAF6, NF-κB, AP-1, and C/EBP pathways[M. Vecellio et al., 2021]. This axis is classified functionally with IL-23 as an inducer cytokine, IL-17 as an enhancer, and TNF as an effector[G. Schett et al., 2022].

In skin, IL-23 and IL-17 promote keratinocyte proliferation, epidermal hyperplasia, and neutrophil recruitment via chemokines including IL-8/CXCL8, CXCL3, and CXCL5[M. Vecellio et al., 2021; A. Sukhov et al., 2016]. IL-22, also produced by Th17 cells, promotes epidermal hyperplasia and reduced keratinocyte differentiation[A. Sukhov et al., 2016]. In joints, IL-23-driven Th17 cells produce RANKL and IL-17, and both IL-23 and IL-17 can independently induce myeloid-cell osteoclast formation[A. Sukhov et al., 2016]. IL-23 overexpression models show enthesitis, pannus, and bone erosion[A. Sukhov et al., 2016].

### TNF Signaling

TNF is a central pro-inflammatory cytokine across all PsA disease domains[Arlene B. Bravo & A. Kavanaugh, 2019]. It mediates inflammation in the synovium, enthesis, and bone[A. Anandarajah & C. Ritchlin, 2004], promotes osteoclastogenesis, induces IL-1 and prostaglandin E2, and upregulates endothelial adhesion molecules[A. Sukhov et al., 2016]. TNF potentiates RANK–RANKL signaling in osteoclast-mediated bone resorption[A. Anandarajah & C. Ritchlin, 2004].

### Bone Remodeling Pathways

Bone erosion is attributed principally to osteoclast activation through RANKL–RANK signaling, which recruits adaptors and activates NF-κB and mitogen-activated kinases; downstream effectors include TRAP, MMP9, and cathepsin K[A. Sukhov et al., 2016]. RANKL expression has been attributed to synovial fibroblasts and B cells in cell-specific deletion studies[M. Vecellio et al., 2021]. New bone formation, including enthesophytes and syndesmophytes, involves aberrant osteoblast activity with BMP and WNT signaling, DKK1, and sclerostin[M. Vecellio et al., 2021]. IL-22 promotes entheseal and periosteal bone formation[A. Sukhov et al., 2016].

### Additional Pathways

Th17 differentiation can proceed through IL-6/TGF-β, IL-21/TGF-β, or IL-1β/IL-6/IL-23 routes[M. Vecellio et al., 2021]. IL-12 shares the p40 subunit and IL-12RB1 receptor with IL-23 and promotes Th1 differentiation and IFN-γ production; paradoxically, IL-12 is described as potentially protective in joints, since its absence increases IL-1β, IL-6, IL-17, and TNF[A. Sukhov et al., 2016]. CCL20/CCR6-mediated chemotaxis recruits Th17 and memory T cells and dendritic cells; synovial-fluid and serum CCL20 correlate with disease activity[A. Sukhov et al., 2016]. Innate alarmin signaling through monocyte-derived S100A8/A9 contributes to inflammatory propagation involving the enthesal complex[M. Chimenti et al., 2013]. Complement activation, reflected in elevated plasma C3 and C4 in PsA patients, is reversed by anti-TNF therapy[M. Chimenti et al., 2013]. Angiogenesis markers VEGF and angiopoietin 2 are elevated in PsA synovial vasculature and may explain the characteristic tortuous vessel morphology[A. Anandarajah & C. Ritchlin, 2004].

## Cell Types and Their Roles

| Cell Type | Functional Role in PsA | Evidence of Dysregulation | Immune Arm |
|----|----|----|----|
| Th17 cells | Produce IL-17, GM-CSF, IL-22; stimulate osteoclasts, macrophages, synovial fibroblasts; produce RANKL contributing to erosive bone disease | IL-23/IL-17-producing CD4+ cells more prevalent in joints; elevated in PsA synovial fluid | Adaptive |
| CD8+ T cells | Antigen-driven immune response in synovium and blood; IL-17-producing CD8+ T cells proposed to contribute to inflammation and disease persistence | Increased IL-17+ CD8+ T cells with CXCR6-high Th17-like profile in synovium; oligoclonal expansions in skin and synovium | Adaptive |
| γδ T cells | IL-17 production | Increased IL-17/GM-CSF double-positive γδ cells | Both innate and adaptive features |
| Macrophages | Targets of Th17 effector molecules; infiltrate psoriatic dermis; activated monocyte/macrophage system linked to enthesal-complex inflammation | Present in synovial infiltrate; S100A8/A9-producing activated monocytes | Innate |
| Dendritic cells | Present in synovial infiltrate; CCL20-mediated recruitment; overexpress iNOS in PsA synovium | Infiltrating synovial dendritic cells | Innate |
| Neutrophils | Recruited by IL-17/IL-22 signaling; contribute to epidermal microabscesses | Proliferation in synovial infiltrate | Innate |
| B cells | Source of RANKL in bone erosion; present in synovial infiltrate | Not specified beyond synovial presence | Adaptive |
| Osteoclasts | Bone resorption via RANKL–RANK signaling potentiated by TNF; activated by IL-23 and IL-17 | Increased in PsA synovium | Innate myeloid lineage |
| Fibroblast-like synoviocytes | Express RANKL; respond to Th17 effector molecules; iNOS overexpression; IL-22-induced proliferation enhanced by TNF | Synovial iNOS overexpression in PsA | Stromal |
| Osteoblasts | Aberrant proliferation and activity contributing to new bone formation | Implicated in BMP/WNT-driven bone deposition | Stromal |
| Keratinocytes | IL-23-driven proliferation and hyperplasia; IL-17/IL-22-induced chemokine and cytokine production | Epidermal hyperplasia and microabscesses in lesional skin | Epithelial/barrier |
| Endothelial cells | IL-17 promotes endothelial migration; respond to inflammatory cytokines; TNF promotes adhesion-molecule expression | Neoangiogenesis prominent in PsA synovium; tortuous vessels with elevated VEGF and angiopoietin 2 | Stromal/vascular |

The synovial infiltrate in PsA is histologically characterized by lining-layer hyperplasia, diffuse infiltration of B cells, T cells, macrophages, and dendritic cells, neutrophil proliferation, and angiogenesis[M. Chimenti et al., 2013]. Oligoclonal T-cell expansions have been demonstrated in both skin and synovium, suggesting antigen-driven clonal selection[M. Chimenti et al., 2013]. A notable finding is the differential tissue distribution of inflammatory T-cell subsets: IL-23/IL-17-producing CD4+ cells are more prevalent in joints while IL-17/IL-22-producing CD4+ cells predominate in skin and circulation[M. Vecellio et al., 2021].

## Tissues and Compartments

### Entheses and the Enthesal-Synovial Complex

PsA has been framed as fundamentally an enthesal disease, with mechanical stress at entheses linking to immunologically active synovium[M. Chimenti et al., 2013]. Enthesitis involves IL-17-producing T cells and IL-23R-expressing resident entheseal cells, with biomechanical stress, HLA-B27, and a permissive microbiome described as necessary factors[M. Vecellio et al., 2021]. Mechanoinflammation leads to enthesitis and bony spur formation at entheseal sites[G. Schett et al., 2022]. The activated monocyte/macrophage system involving S100A8/A9 extends from the skin to the enthesal complex[M. Chimenti et al., 2013].

### Synovium

Chronic synovitis features lining-layer hyperplasia, immune-cell infiltration, angiogenesis with characteristic tortuous vessels[M. Chimenti et al., 2013; A. Anandarajah & C. Ritchlin, 2004], and elevated iNOS in synovial fibroblasts and infiltrating dendritic cells[A. Sukhov et al., 2016]. PsA synovium has a gene-expression signature closer to PsA skin than to rheumatoid synovium[M. Vecellio et al., 2021], suggesting shared pathogenic programs between skin and joint.

### Skin

Psoriatic skin exhibits epidermal and stratum-corneum hyperplasia, neutrophilic epidermal microabscesses, and dermal infiltrates of T cells, dendritic cells, and macrophages[M. Vecellio et al., 2021]. IL-23/IL-17 activity promotes keratinocyte proliferation and inflammatory-cell recruitment[M. Vecellio et al., 2021].

### Bone

Structural changes include both erosive and proliferative bone disease, sometimes at the same anatomical site[M. Vecellio et al., 2021]. Periosteal responses trigger enthesophyte formation, while chronic synovitis and osteoclast activation produce bone erosions[G. Schett et al., 2022]. IL-22 promotes entheseal and periosteal bone formation[A. Sukhov et al., 2016].

### Gut

Microbial dysbiosis and altered microbiota-produced metabolic factors precede PsA onset and associate with epithelial-barrier changes precipitating inflammation[G. Schett et al., 2022]. Gastrointestinal inflammation and increased inflammatory bowel disease risk are noted, though a detailed gut-joint mechanism has not been established[M. Vecellio et al., 2021].

## Phenotype-Mechanism Links

| Clinical Domain | Key Pathways/Mechanisms | Key Genetic Associations |
|----|----|----|
| Peripheral arthritis | IL-23/IL-17-producing CD4+ T cells more prevalent in joints; Th17 effectors activate osteoclasts, macrophages, fibroblasts; TNF confers benefit across all domains | PsA synovium gene signature resembles PsA skin |
| Axial spondyloarthritis | HLA-B\*27 strongly associated; ERAP1 linked to AS-like PsA subtype; IL-12/IL-23 inhibition ineffective | HLA-B\*27; bilateral sacroiliitis more HLA-B27-associated |
| Enthesitis | Mechanoinflammation; IL-17-producing T cells and IL-23R+ resident cells; S100A8/A9 and monocyte/macrophage system | HLA-B\*27 increases risk |
| Dactylitis | May accompany erosion or new bone formation; ustekinumab improves symptoms | HLA-B\*27 increases risk |
| Skin psoriasis | IL-23/IL-17 promote keratinocyte proliferation and neutrophil recruitment; IL-12/IL-23 inhibition has greater skin efficacy than TNF inhibition | HLA-Cw\*0602 strongly associated with PsV |
| Bone erosion | RANKL-driven osteoclast differentiation; TNF potentiation; CARD14-NF-κB-mediated early osteoclast differentiation | — |
| New bone formation | Osteoblast activity via BMP/WNT; DKK1, sclerostin; IL-22-promoted entheseal/periosteal bone formation | — |
| Cardiovascular/metabolic | Inflammation and metabolic alterations, including obesity and altered free fatty acids | — |

The differential efficacy of targeted therapies across clinical domains provides important mechanistic insights. TNF inhibition confers substantial and comparable benefit across all PsA domains, supporting TNF as a universally central cytokine[Arlene B. Bravo & A. Kavanaugh, 2019]. In contrast, IL-12/IL-23 inhibition shows greater efficacy for skin psoriasis, comparable efficacy for peripheral arthritis, but ineffectiveness in axial spondyloarthritis[Arlene B. Bravo & A. Kavanaugh, 2019]. IL-17A blockade is effective for skin, dactylitis, and enthesitis but shows comparatively lesser joint effects[M. Vecellio et al., 2021]. These differential responses indicate that the relative contribution of each cytokine pathway varies across tissue compartments and clinical domains.

Regarding PsA versus PsV, the distinction between the two conditions is supported by divergent HLA associations (HLA-B*27 for PsA versus HLA-Cw*0602 for PsV)[M. Vecellio et al., 2021; A. Sukhov et al., 2016], PsA-enriched genetic variants near IL23R and TNFAIP3[M. Vecellio et al., 2021], and the observation that only 20–30% of people with PsV develop joint disease[A. Sukhov et al., 2016]. The transition from psoriasis to PsA is epidemiologically associated with nail involvement, though a specific causal mechanism has not been identified[M. Vecellio et al., 2021].

## Treatment Targets and Mechanistic Insights

| Treatment Class | Named Agents | Mechanistic Target | Domain Efficacy | Mechanistic Insight |
|----|----|----|----|----|
| TNF inhibitors | Etanercept, infliximab, adalimumab, golimumab, certolizumab | TNF | Substantial, comparable benefit across all PsA domains; clinical improvement in ~70% of patients | TNF is central across diverse disease involvement; reduced bone marrow edema, reversed complement (C3/C4) abnormalities, reduced synovial vascularity and immune cells |
| IL-12/23 (p40) inhibitor | Ustekinumab | Shared IL-12/IL-23 p40 subunit | Greater skin efficacy than TNF inhibition; comparable peripheral arthritis efficacy; marginal/uncertain axial efficacy; improved dactylitis and enthesitis | Blocking IL-23 reduces Th17 differentiation/survival and IL-17; axial ineffectiveness suggests different pathway dominance in spine |
| IL-23 (p19) inhibitor | Guselkumab | IL-23 p19 subunit | Reductions in serum IL-17A, IL-17F, CRP; PASI75 achieved; axial outcomes uncertain | Selective IL-23 blockade reduces downstream IL-17 without affecting IL-12/Th1 |
| IL-17A inhibitors | Secukinumab, ixekizumab | IL-17A | Effective for skin, dactylitis, enthesitis, and nail; comparatively lesser joint effects; secukinumab superior to ustekinumab for PASI 100 (44.3% vs 28.4%); ixekizumab reduces radiologic progression | IL-17A is a key effector especially in skin; joint response less robust than skin |
| IL-17 receptor inhibitor | Brodalumab | IL-17RA (blocks IL-17A, IL-17F, IL-25) | Effective in PsV; PsA assessment reported | Broader IL-17 family blockade via receptor |
| PDE4 inhibitor | Apremilast | PDE4 | ACR20 responses reported | Oral small molecule targeting intracellular signaling |
| JAK inhibitors | Tofacitinib | JAK-1/3 | ACR20 responses reported | Targets intracellular cytokine signaling |
| Other agents | ABT 122, CF101 (A3 adenosine receptor agonist), abatacept (CTLA4-Ig) | Various | Described as promising for efficacy and safety | Diverse mechanistic approaches |

The concept of "bedside-to-bench" inference — using differential treatment responses to illuminate pathophysiology — is particularly informative in PsA[Arlene B. Bravo & A. Kavanaugh, 2019]. The finding that TNF inhibition benefits all domains comparably while IL-12/IL-23 inhibition fails in axial disease[Arlene B. Bravo & A. Kavanaugh, 2019] suggests that axial spondyloarthritis may be driven predominantly by TNF-dependent mechanisms rather than the IL-23/IL-17 axis. The overall pattern of better skin than joint response to IL-23/IL-17-axis blockade[M. Vecellio et al., 2021] suggests that while these cytokines are important across compartments, their relative contribution to joint inflammation may be less dominant than in skin.

An emerging therapeutic target is GM-CSF, based on increased GM-CSF-producing cells in blood and synovium, IL-17/GM-CSF double-positive cells, and a genetic association with the CSF2 locus[M. Vecellio et al., 2021]. Additionally, pharmacogenetic stratification using IL-23/IL-17-associated SNPs may help identify patients more likely to respond to specific biologics, with HLA-C\*06 proposed as a marker for ustekinumab response[M. Vecellio et al., 2021].

## Synthesis

The reviewed sources converge on a model in which PsA arises from a genetically susceptible background (HLA and non-HLA variants) acted upon by environmental triggers (mechanical stress, microbial dysbiosis, metabolic factors), with the IL-23/IL-17 axis and TNF signaling as central inflammatory mediators. However, several dimensions of heterogeneity emerge across the literature.

The apparent paradox that IL-23/IL-17 blockade performs better in skin than joints, while TNF inhibition is uniformly effective, can be explained by compartment-specific pathway dominance. In skin, IL-23/IL-17 signaling directly drives keratinocyte proliferation and neutrophil recruitment[M. Vecellio et al., 2021; A. Sukhov et al., 2016], making this axis the dominant pathogenic program. In joints, TNF-mediated inflammation operates through broader mechanisms — osteoclastogenesis, adhesion-molecule upregulation, and synovial cytokine amplification[A. Anandarajah & C. Ritchlin, 2004; A. Sukhov et al., 2016] — that are less dependent on a single upstream inducer. In axial disease, the complete failure of IL-12/IL-23 inhibition[Arlene B. Bravo & A. Kavanaugh, 2019] alongside robust TNF-inhibitor efficacy suggests a fundamentally different cytokine hierarchy in the spine, potentially related to the strong HLA-B\*27 genetic background that characterizes axial PsA[M. Vecellio et al., 2021; A. Sukhov et al., 2016].

The coexistence of bone erosion and new bone formation — sometimes at the same site[M. Vecellio et al., 2021] — reflects two distinct pathophysiological programs operating simultaneously. Erosion is driven by RANKL/RANK-mediated osteoclast activation, amplified by TNF and IL-17[M. Vecellio et al., 2021; A. Anandarajah & C. Ritchlin, 2004; A. Sukhov et al., 2016], while new bone formation involves IL-22-mediated entheseal/periosteal bone deposition and osteoblast activation through BMP/WNT pathways[M. Vecellio et al., 2021; A. Sukhov et al., 2016]. These two programs may be differentially sensitive to therapy, potentially explaining why anti-TNF and anti-IL-17 agents reduce erosion progression while new bone formation may continue.

The temporal relationship between psoriasis and PsA — with PsV preceding arthritis in most cases but only 20–30% of PsV patients developing PsA[A. Sukhov et al., 2016] — remains mechanistically unexplained. The genetic distinctions (HLA-B*27 versus HLA-Cw*0602)[M. Vecellio et al., 2021; A. Sukhov et al., 2016], PsA-specific variants near IL23R and TNFAIP3[M. Vecellio et al., 2021], and the LCE3 skin-barrier hypothesis[A. Sukhov et al., 2016] offer partial explanations, but no specific mechanism for transition from cutaneous to articular disease has been established. The association of nail involvement with PsA development[M. Vecellio et al., 2021] is intriguing given the anatomical continuity between nail entheses and the distal interphalangeal joint, but remains correlative.

A limitation of this synthesis is that all ten sources are reviews rather than primary studies, meaning that the mechanistic claims are themselves syntheses of underlying evidence of varying quality. The three full-text sources (Vecellio et al., 2021; Anandarajah & Ritchlin, 2004; Sukhov et al., 2016) provide substantially more detail than the abstract-only sources. The earlier review (Anandarajah & Ritchlin, 2004) predates the elucidation of the IL-23/IL-17 axis and consequently emphasizes TNF and CD8+ T-cell mechanisms[A. Anandarajah & C. Ritchlin, 2004], while later reviews (2013–2022) incorporate the now-dominant IL-23/IL-17 framework[M. Vecellio et al., 2021; A. Sukhov et al., 2016]. This temporal evolution in emphasis reflects genuine advances in understanding rather than contradictory findings.

## References

1. G. Schett, P. Rahman, C. Ritchlin, I. Mcinnes, D. Elewaut, & J. Scher. (2022). Psoriatic arthritis from a mechanistic perspective. Nature Reviews Rheumatology. https://doi.org/10.1038/s41584-022-00776-6
2. M. Vecellio, Vivien Xanath Hake, Connor Davidson, M. Carena, B. Wordsworth, & C. Selmi. (2021). The IL-17/IL-23 Axis and Its Genetic Contribution to Psoriatic Arthritis. Frontiers in Immunology. https://doi.org/10.3389/fimmu.2020.596086
3. A. Anandarajah, & C. Ritchlin. (2004). Pathogenesis of psoriatic arthritis. Current Opinion in Rheumatology. https://doi.org/10.1097/01.bor.0000129718.13939.81%3C
4. Lucy E. Durham, Bruce W. Kirkham, & L. Taams. (2015). Contribution of the IL-17 Pathway to Psoriasis and Psoriatic Arthritis. Current Rheumatology Reports. https://doi.org/10.1007/s11926-015-0529-9
5. M. Chimenti, P. Triggianese, E. De Martino, P. Conigliaro, Giulia Lavinia Fonti, F. Sunzini, F. Caso, C. Perricone, L. Costa, & R. Perricone. (2019). An update on pathogenesis of psoriatic arthritis and potential therapeutic targets. Expert Review of Clinical Immunology. https://doi.org/10.1080/1744666X.2019.1627876
6. F. Caso, L. Costa, M. Chimenti, L. Navarini, & L. Punzi. (2019). Pathogenesis of Psoriatic Arthritis.. Critical Reviews in Immunology. https://doi.org/10.1615/critrevimmunol.2020033243
7. M. Frleta, S. Siebert, & I. McInnes. (2014). The Interleukin-17 Pathway in Psoriasis and Psoriatic Arthritis: Disease Pathogenesis and Possibilities of Treatment. Current Rheumatology Reports. https://doi.org/10.1007/s11926-014-0414-y
8. A. Sukhov, I. Adamopoulos, & E. Maverakis. (2016). Interactions of the immune system with skin and bone tissue in psoriatic arthritis: A Comprehensive Review.. Clinical reviews in allergy and immunology. https://doi.org/10.1007/s12016-016-8529-8
9. Arlene B. Bravo, & A. Kavanaugh. (2019). Bedside to bench: defining the immunopathogenesis of psoriatic arthritis. Nature Reviews Rheumatology. https://doi.org/10.1038/s41584-019-0285-8
10. M. Chimenti, E. Ballanti, C. Perricone, P. Cipriani, R. Giacomelli, & R. Perricone. (2013). Immunomodulation in psoriatic arthritis: focus on cellular and molecular pathways.. Autoimmunity Reviews. https://doi.org/10.1016/j.autrev.2012.10.002


## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 10 |
| Resolved | 9 |
| Unresolved (possible confabulation) | 1 |
| Unverifiable | 0 |
| References weighed for topical relevance | 9 |
| On topic | 1 |
| Off topic | 0 |

### Unresolved references

These identifiers did not resolve to a record and may be fabricated. A lookup that failed for transport reasons is indistinguishable from one that failed because the record does not exist, so spot-check before acting on them:

- `DOI:10.1097/01.bor.0000129718.13939.81%3C` (2 mentions) - Identifier did not resolve to a record
