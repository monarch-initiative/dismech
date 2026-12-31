---
provider: elicit
model: Elicit Research Report
cached: false
start_time: '2026-12-12T20:54:35.267504'
end_time: '2026-12-12T21:02:43.857915'
duration_seconds: 488.59
template_file: templates/disease_pathophysiology_research_elicit.md
template_sha: "bee10c0c4ca1a09cafc1fa7e9b94cd1af45dd93e"
template_variables:
  disease_name: Alcohol-Associated Liver Disease
  mondo_id: MONDO:0043693
  category: Complex
  causal_genes: not recorded
  omim_id: not recorded
  synonyms: alcoholic liver diseases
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
provider_job_id: 5acd4955-e373-4c2b-8a37-52af826c5b1a
provider_job_url: https://elicit.com/review/5acd4955-e373-4c2b-8a37-52af826c5b1a
run_metadata:
  session_id: 5acd4955-e373-4c2b-8a37-52af826c5b1a
  title: Alcohol-Associated Liver Disease Mechanisms
  max_search_papers: 500
  max_extract_papers: 40
  reference_count: 40
  references_with_doi: 38
  references_with_pmid: 36
citation_count: 40
reference_validation:
  total_references: 102
  verified: 102
  not_found: 0
  unverifiable: 0
  confabulation_rate: 0.0
  relevance_assessed: 102
  on_topic: 76
  validator_version: 0.8.0
---

## Question

What are the pathophysiological mechanisms of Alcohol-Associated Liver Disease (MONDO:0043693)? Cover the causal genes or triggers (recorded causal genes: not recorded), the molecular and cellular pathways, the cell types and tissues involved, how these mechanisms produce the major clinical phenotypes and complications, and which mechanisms current or experimental treatments target.


## Output

# Alcohol-Associated Liver Disease Mechanisms

Alcohol-associated liver disease (ALD) arises from interconnected pathophysiological mechanisms spanning ethanol metabolism, lipid dysregulation, immune activation, epigenetic reprogramming, and multi-organ crosstalk. Ethanol oxidation by ADH and CYP2E1 generates toxic acetaldehyde and reactive oxygen species, while shifting the hepatic NAD+/NADH ratio to suppress SIRT1 and AMPK, thereby activating lipogenic programs including SREBP-1 and PPARγ–MGAT1[M. You & D. Crabb, 2004; J. Yu et al., 2016]. Steatosis is further driven by impaired PPARα-mediated fatty acid oxidation[Heng-Hong Li et al., 2014], brain insulin resistance increasing sympathetic-mediated adipose lipolysis[Chunxue Zhou et al., 2023], and gut-derived ammonia synergizing with ethanol to promote ATF4-dependent de novo lipogenesis[Qing Song et al., 2023]. Gut-derived LPS activates Kupffer cells via TLR4–NF-κB signaling to release proinflammatory cytokines[M. Neuman et al., 2015; K. Nagata et al., 2007], while infiltrating monocyte-derived macrophages are proinflammatory and profibrotic[Kyo Sasaki et al., 2024; Ao Ren et al., 2023], and genetically validated causal risk proteins TREML2 and MMP12 localize to these myeloid populations[Qing-Yi Zhou et al., 2025]. Adaptive immune changes include enrichment of tissue-resident GZMK+ CD4+ T cells in fibrotic zones[Chao Gao et al., 2024] and expansion of cholinergic T cells with an anergy-like phenotype[Alexander J. Knights et al., 2026]. Alcohol broadly remodels the epigenome through altered histone modifications, DNA methylation, and miRNA expression, with TGFβ1-driven HNF4α dysfunction impairing hepatocellular synthetic and metabolic capacity in alcoholic hepatitis[J. Argemí et al., 2019; N. Osna, 2018]. Cellular senescence increases with disease progression and is partially reversed upon resolution[Daniel Rodrigo-Torres et al., 2025], with the activin A–ActRII–p21 axis identified as a druggable senescence pathway neutralized by FSTL3[G. Álvarez-Sola et al., 2026]. Genetic susceptibility involves polymorphisms in ALDH2, ADH1B, PNPLA3, TM6SF2, CYP2E1, and other loci[R. Balakrishnan et al., 2022]. Hepatic stellate cells drive fibrosis through TGF-β signaling and ethanol-induced epigenomic remodeling[A. Page et al., 2014; M. Neuman et al., 2015].

Despite extensive mechanistic understanding, no targeted pharmacotherapy has reached clinical approval; standard treatment remains abstinence, nutritional support, and corticosteroids for severe disease[B. Gao & R. Bataller, 2011; B. Gao & R. Bataller, 2011]. Promising preclinical targets include ALDH2 activation[Wei Zhong et al., 2014], ALOX15 inhibition[Wen-Lian Zhang et al., 2017], ACSL4 inhibition via dronedarone[Ran Duan et al., 2026], ASK1 blockade[Miaomiao Wu et al., 2022], SIRT7 inhibition[Zhiqiang Wang et al., 2024], MAP3K1 inhibition[Sukanta Das et al., 2021], nicotinamide for senescence suppression[Naheemat Modupeola Gold et al., 2025], and repurposing of clinical-stage activin A–ActRII pathway therapeutics such as garetosmab, sotatercept, and bimagrumab[G. Álvarez-Sola et al., 2026]. The convergence of multiple pathways on steatosis and inflammation, the context-dependent roles of immune cell subsets, and the contribution of gut-liver and adipose-liver axes collectively explain why single-target interventions have shown limited clinical efficacy and support the rationale for combination therapeutic strategies[Ming-Jiang Xu et al., 2017].

# Results

## Characteristics of Included Studies

Forty sources were included in this review, encompassing narrative and systematic reviews, preclinical animal and in vitro studies, translational studies combining human samples with experimental models, computational modeling, and multi-omics analyses. The table below summarizes their key characteristics.

| Study | Full text retrieved? | Study Type | Focus Area |
|----|----|----|----|
| B. Gao & R. Bataller, 2011 | Yes | Narrative review | ALD pathogenesis overview and therapeutic targets |
| N. Osna, 2018 | No | Review | Epigenetic regulation in ALD |
| Daniel Rodrigo-Torres et al., 2025 | No | Longitudinal clinical trial biopsy analysis with in vitro model | Cellular senescence in alcohol-associated hepatitis |
| Wei Zhong et al., 2014 | No | Preclinical mouse and cell study | ALDH2 activation by Alda-1 in ALD |
| J. Argemí et al., 2019 | Yes | Human translational study with in vitro and animal experiments | HNF4α-dependent gene expression and TGFβ1 in AH |
| M. You & D. Crabb, 2004 | No | Experimental mechanistic study (cells and mice) | SREBP-1 and AMPK in alcoholic fatty liver |
| Kyo Sasaki et al., 2024 | No | Experimental mouse study with scRNA-seq and KC ablation | Kupffer cell diversity and hepatocyte differentiation in ALD |
| Wen-Lian Zhang et al., 2017 | Yes | Preclinical mouse and cell study | ALOX15/13-HODE pathway in ALD |
| G. Álvarez-Sola et al., 2026 | No | Integrative translational study (human proteomics, mouse models, organoids) | FSTL3–activin A–ActRII axis in ALD |
| Ran Duan et al., 2026 | Yes | Preclinical experimental study with public dataset analysis | ACSL4 and γ-GC–PTP4A1–MAPK–NF-κB in ALD |
| Jing Ma et al., 2022 | Yes | Translational study (human liver samples and mouse model) | Neutrophil phenotypes and NCF1-dependent ROS in SAH |
| Heng-Hong Li et al., 2014 | Yes | Controlled animal feeding experiment | PPARα and mitochondrial metabolism in ALD |
| Chao Gao et al., 2024 | No | Comparative observational human scRNA-seq study | Intrahepatic immune cell profiling in ALD |
| J. Colmenero et al., 2007 | No | Comparative observational study | Candidate gene expression and disease severity in AH |
| J. Yu et al., 2016 | Yes | Controlled animal and cell experiments | SIRT1–PPARγ–MGAT1 axis in alcoholic steatosis |
| A. Page et al., 2014 | No | Experimental mechanistic laboratory study | Epigenetic modifications in hepatic stellate cells |
| Zhiqiang Wang et al., 2024 | No | Preclinical experimental study (knockout mice and cells) | SIRT7–NF-κB–CCL2 in myeloid cells in ALD |
| Sukanta Das et al., 2021 | No | Preclinical experimental mouse study | Multiomics of ALD injury and resolution; Map3k1 |
| Miaomiao Wu et al., 2022 | Yes | Preclinical study with human sample comparison | CREG1 and ASK1–JNK/p38 in ALD |
| Chunxue Zhou et al., 2023 | No | Experimental animal study (multiple rodent models) | Brain–SNS–adipose tissue axis in alcoholic steatosis |
| Qing Song et al., 2023 | No | Preclinical mouse and cell study with human blood samples | Gut-derived ammonia and ATF4-dependent lipogenesis |
| Ligang Cao et al., 2023 | Yes | Randomized, controlled animal experiment with scRNA-seq | Single-cell transcriptome profiling of short-term ALD |
| Alexander J. Knights et al., 2026 | Yes | Controlled in vivo mouse experiment with scRNA-seq | Cholinergic T cell signaling in alcohol-induced liver stress |
| Qing-Yi Zhou et al., 2025 | Yes | Multi-stage MR, scRNA-seq, and mouse validation study | Causal protein drivers of ALD (TREML2, MMP12, PLA2R1, MAX) |
| Ao Ren et al., 2023 | Yes | Single-center observational scRNA-seq study | Innate cell dysregulation in alcoholic liver cirrhosis |
| Kai-Xuan Zhou et al., 2026 | Yes | Review of preclinical studies | Natural products targeting ALD pathways |
| M. Neuman et al., 2015 | Yes | Narrative review | Cytokines and immune signaling in ALD |
| R. Balakrishnan et al., 2022 | Yes | Systematic review | Genetic mutations associated with ALD |
| Naheemat Modupeola Gold et al., 2025 | No | Preclinical mouse intervention study | Cellular senescence and senolytic/senomorphic therapy in ALD |
| L. Ciuclan et al., 2008 | No | Experimental laboratory and transgenic mouse study | TGF-β effects on alcohol metabolism and hepatocyte injury |
| P. Ramadori et al., 2023 | No | Controlled experimental mouse study | Cyclin E1 and alcohol metabolism |
| Jichen Li et al., 2025 | No | Preclinical experimental study (mice and cells) | CCL11 in ALD pathogenesis |
| Leila Shafaghati et al., 2017 | No | Computational modeling study | Systems biology of ALD: TLR4, NF-κB, MAPK, apoptosis |
| L. Nagy et al., 2016 | Yes | Narrative review | ALD mechanisms and treatment implications |
| Min You & D. Crabb, 2004 | No | Review (minireview) | Molecular mechanisms of alcoholic fatty liver |
| Ming-Jiang Xu et al., 2017 | Yes | Narrative review | Inflammation-targeting therapies in ALD |
| K. Nagata et al., 2007 | Yes | Narrative review | Innate immunity and oxidative stress in steatohepatitis |
| P. Mandrekar, 2011 | Yes | Concise review | Epigenetic regulation in ALD |
| Hui Gao et al., 2024 | Yes | Comprehensive review | Cell-to-cell and organ-to-organ crosstalk in ALD |
| Hideto Kawaratani et al., 2017 | Yes | Narrative review | Inflammation and fibrosis in ALD: therapeutic strategies |

Of the 40 sources, 20 had full texts retrieved and 20 were available as abstracts only. Thirteen sources are narrative or systematic reviews synthesizing existing evidence on ALD pathogenesis and treatment. The remaining 27 are primary research or translational studies, the majority of which are preclinical (mouse models and cell-based experiments), with several incorporating human tissue analyses or multi-omics approaches. Only one source explicitly describes randomization in its animal protocol[Ligang Cao et al., 2023]. Study designs range from single-cell RNA sequencing and Mendelian randomization to computational network modeling and longitudinal clinical trial biopsy analyses.

## Thematic Analysis

### Ethanol Metabolism, Aldehyde Toxicity, and Redox Perturbation

A foundational mechanism of ALD is the metabolic processing of ethanol and the resulting generation of toxic intermediates and redox imbalance. Ethanol is oxidized primarily by alcohol dehydrogenase (ADH) and cytochrome P450 2E1 (CYP2E1) to acetaldehyde, which is further metabolized by aldehyde dehydrogenase (ALDH)[B. Gao & R. Bataller, 2011]. Chronic alcohol exposure leads to CYP2E1 induction, promoting reactive oxygen species (ROS) generation and oxidative stress[K. Nagata et al., 2007]. In a mouse model, 8 weeks of alcohol feeding caused hepatic ALDH2 dysfunction and aldehyde accumulation, while pharmacological activation of ALDH2 by Alda-1 accelerated acetaldehyde clearance, reversed steatosis, and attenuated ER stress and apoptosis[Wei Zhong et al., 2014]. Acetaldehyde and 4-hydroxynonenal directly inactivated transcription factors and induced ER stress and apoptosis in liver cells[Wei Zhong et al., 2014].

Ethanol metabolism lowers the hepatic NAD+/NADH ratio, which traditionally was understood to inhibit fatty acid oxidation and tricarboxylic acid (TCA) cycle reactions[Min You & D. Crabb, 2004]. This redox perturbation also suppresses sirtuin family members, particularly SIRT1, increasing PPARγ acetylation and transcriptional activity, which drives lipogenic gene expression including MGAT1[J. Yu et al., 2016]. SIRT1-transgenic mice were protected from alcoholic steatosis, and hepatic MGAT1 knockdown reduced liver triglycerides by 42%[J. Yu et al., 2016]. In parallel, ethanol inhibits AMP-activated protein kinase (AMPK) activity and protein levels, contributing to SREBP-1 activation and increased lipogenic gene expression[M. You & D. Crabb, 2004; Min You & D. Crabb, 2004].

TGF-β further modulates ethanol metabolism by downregulating ADH1 expression through the ALK5/Smad pathway, potentially increasing the body burden of ethanol and favoring oxidative-stress-generating metabolic routes such as MEOS[L. Ciuclan et al., 2008]. CYP2E1 was found to be downregulated in AH livers[J. Colmenero et al., 2007], while Cyp21A1 (involved in glucocorticoid production and oxidative stress) was induced by TGF-β[L. Ciuclan et al., 2008].

Cyclin E1, traditionally viewed as a cell-cycle regulator, was found to have an unexpected role in hepatocyte alcohol metabolism: its deficiency worsened ethanol-induced steatosis and liver damage and altered ADH and ALDH1/2 expression, independent of Cdk2 function[P. Ramadori et al., 2023]. This discovery broadens the set of genes implicated in alcohol-metabolism capacity beyond classic metabolic enzymes.

Genetic polymorphisms in ALDH2, ADH1B, CYP2E1, and other metabolic genes have been identified as candidate risk factors for ALD susceptibility[R. Balakrishnan et al., 2022], underscoring that inter-individual variation in ethanol metabolism influences disease development.

### Lipid Metabolism Dysregulation and Steatosis

Hepatic steatosis is the earliest and most common response to heavy alcohol use[Min You & D. Crabb, 2004] and is considered a key initiating event in ALD pathogenesis[Chunxue Zhou et al., 2023]. Multiple converging mechanisms drive fat accumulation.

Ethanol activates SREBP-1 and induces lipogenic enzymes, increasing hepatic triglyceride content[M. You & D. Crabb, 2004]. AMPK inhibition mediates at least part of this SREBP-regulated lipogenesis[M. You & D. Crabb, 2004; Jing Ma et al., 2022]. PPARα plays a protective role by enhancing mitochondrial fatty acid β-oxidation, TCA cycle function, and electron transport chain activity in response to alcohol; Ppara-null mice showed markedly worse steatosis, triglyceride and bile acid accumulation, and fibrogenesis[Heng-Hong Li et al., 2014]. PPARα agonism reversed fatty liver even during continued ethanol consumption[Min You & D. Crabb, 2004].

A novel extra-hepatic axis contributes to steatosis: alcohol-induced brain insulin resistance through PTP1b upregulation increases sympathetic outflow and adipose tissue lipolysis, driving increased lipid flux to the liver[Chunxue Zhou et al., 2023]. Inhibiting PTP1b centrally, reducing sympathetic outflow, or blocking adipose lipolysis ameliorated steatosis, while β3-adrenergic stimulation or restraint stress worsened it[Chunxue Zhou et al., 2023].

Gut-derived ammonia further promotes steatosis by enhancing ethanol catabolism and acetyl-CoA formation, synergizing with ethanol to increase hepatocyte fat accumulation through ER stress- and GCN2-dependent ATF4 activation of de novo lipogenesis[Qing Song et al., 2023]. Rifaximin ameliorated these pathological changes in mice[Qing Song et al., 2023].

The ALOX15/13-HODE circuit represents another lipotoxic pathway: chronic alcohol feeding upregulated ALOX15 through linoleic acid, increasing hepatic 13-HODE, which induced oxidative stress, ER stress, disrupted lipid metabolism, and apoptosis; ALOX15 knockout and pharmacological inhibition alleviated injury[Wen-Lian Zhang et al., 2017]. ACSL4 was identified as a pathogenic driver in alcohol consumption; hepatocyte Acsl4 ablation mitigated lipid accumulation and inflammation via elevated γ-GC-mediated antioxidant defense and suppression of PTP4A1–MAPK–NF-κB signaling[Ran Duan et al., 2026].

Single-cell transcriptomic profiling confirmed that hepatocytes are among the most affected cell types in short-term alcohol exposure, with prominent changes in lipid metabolism, oxidative stress, and energy metabolism[Ligang Cao et al., 2023].

### Innate Immunity, Inflammation, and the Gut-Liver Axis

Inflammation is a central driver of ALD progression from steatosis to steatohepatitis, fibrosis, and cirrhosis[Ming-Jiang Xu et al., 2017]. The gut-liver axis is a well-established upstream trigger: alcohol increases gut permeability, promoting translocation of bacterial lipopolysaccharide (LPS) and other microbial products into the portal circulation[M. Neuman et al., 2015; K. Nagata et al., 2007; Hui Gao et al., 2024]. LPS activates Kupffer cells through TLR4–MyD88–NF-κB signaling, promoting release of proinflammatory cytokines including TNF-α[M. Neuman et al., 2015; K. Nagata et al., 2007; Hideto Kawaratani et al., 2017]. Computational network modeling identified TLR4, NF-κB, MAPK, and apoptosis as four major crosstalking signaling pathways in ALD[Leila Shafaghati et al., 2017].

Kupffer cells exhibit functional heterogeneity. In a Western diet alcohol mouse model, Kupffer cells were predicted to be largely noninflammatory and antifibrotic, while infiltrating monocytes/macrophages were proinflammatory and profibrotic[Kyo Sasaki et al., 2024]. Selective Kupffer cell ablation during alcohol exposure produced a liver failure phenotype with loss of hepatocyte differentiation markers, underscoring their role in maintaining hepatocyte function[Kyo Sasaki et al., 2024]. In alcoholic cirrhosis, a fibrosis-associated M1 macrophage population differentiating from circulating monocytes was identified, alongside expanded mucosal-associated invariant T (MAIT) cells within the fibrotic niche[Ao Ren et al., 2023]. Expanded APOE+ macrophage and FCGR3B+ monocyte subsets were also observed in ALD[Chao Gao et al., 2024].

Neutrophils are implicated in severe alcoholic hepatitis (SAH), but their role is nuanced. SAH livers displayed two immune-infiltration phenotypes: a neutrophil-high, CD8-low pattern associated with higher MELD scores and ALT but less fibrosis, and an inverse pattern[Jing Ma et al., 2022]. Myeloid-specific deletion of Ncf1, which controls neutrophilic ROS production, abolished ethanol-induced hepatic inflammation and steatosis by releasing inhibition of AMPK and miR-223[Jing Ma et al., 2022]. Inflammatory pathways can synergize, but inflammation also supports liver regeneration and antimicrobial defense; neutrophils can damage hepatocytes while simultaneously aiding repair, so broad suppression may be counterproductive[Ming-Jiang Xu et al., 2017].

Several specific chemokines and cytokines have been implicated. SIRT7 promotes macrophage CCL2 secretion through NF-κB p65 activation, mediating monocyte recruitment; myeloid Sirt7 knockout or SIRT7 inhibition reduced alcohol-induced injury and inflammation[Zhiqiang Wang et al., 2024]. CCL11 was upregulated by ethanol in hepatocytes, and its knockout or receptor antagonism attenuated ALD[Jichen Li et al., 2025]. IL-6 and IL-10 are described as hepatoprotective cytokines, with IL-6 activating STAT3 and inducing protective gene expression[Hideto Kawaratani et al., 2017]. Higher levels of multiple inflammatory markers were associated with more advanced disease and distinguished compensated from decompensated cirrhosis[M. Neuman et al., 2015].

Mendelian randomization and multi-omics validation identified TREML2 and MMP12, sourced principally from hepatic macrophages and monocytes, as causal risk-increasing proteins, while PLA2R1 (hepatocyte-derived) and MAX were protective; in ethanol-fed mice, hepatic expression changes recapitulated these predicted directions[Qing-Yi Zhou et al., 2025].

### Adaptive Immune Responses

ALD livers showed a significant accumulation of CD4+ T cells, exceeding CD8+ T-cell prevalence, in contrast to metabolic dysfunction-associated steatotic liver disease and healthy livers; NK and γδT cell infiltration was reduced[Chao Gao et al., 2024]. A tissue-resident, terminal-effector GZMK+ CD4+ T cell subset was enriched in ALD livers, confirmed in an independent cohort, and found mainly within fibrotic zones, suggesting a potential role in disease progression[Chao Gao et al., 2024].

Alcohol feeding also expanded hepatic cholinergic immune cells, with T cells constituting a substantial fraction[Alexander J. Knights et al., 2026]. Cholinergic T cells showed increased acetylcholine signaling and an anergy-like transcriptional state; CD4 T cells specifically suppressed cholesterol biosynthesis in part through reduced Srebf2, while CD8 T cells adopted a cytotoxic activation program[Alexander J. Knights et al., 2026]. This cholinergic T cell response has been proposed as an adaptive mechanism restraining liver injury, though its protective role remains to be established[Alexander J. Knights et al., 2026].

### Epigenetic Mechanisms

Epigenetic dysregulation is increasingly recognized as a major contributor to ALD pathogenesis. Alcohol alters histone acetylation, phosphorylation, and methylation; DNA methylation; and miRNA expression[N. Osna, 2018; P. Mandrekar, 2011]. These modifications are induced in part by alcohol-generated oxidative stress and result in altered transcriptional machinery recruitment and abnormal gene expression[N. Osna, 2018; P. Mandrekar, 2011]. Chromatin and miRNA alterations contribute to immune cell dysfunction and inflammatory cytokine production, including NF-κB-dependent miRNA-155 induction, which increases TNF-α mRNA stability[P. Mandrekar, 2011; N. Osna, 2018].

AH livers exhibit profound changes in DNA methylation and chromatin remodeling, particularly affecting HNF4α-dependent gene expression[J. Argemí et al., 2019]. TGFβ1 drives HNF4α P2 promoter use, resulting in defective metabolic and synthetic hepatocyte functions[J. Argemí et al., 2019]. Ethanol directly stimulates global chromatin changes in hepatic stellate cells (HSCs), inducing MLL1 (a H3K4 methyltransferase) and its active-chromatin mark H3K4me3 at profibrogenic gene promoters, with 41 gene loci showing enrichment of both MLL1 and H3K4me3[A. Page et al., 2014].

Enzymes mediating histone acetylation (histone acetyltransferases, HDACs, and sirtuins) and DNA methylation (DNMTs) are themselves dysregulated by alcohol, amplifying the epigenetic cascade[N. Osna, 2018; P. Mandrekar, 2011].

### Cellular Senescence

Cellular senescence has emerged as a novel pathogenic mechanism in ALD. Senescence markers and pathways were increasingly expressed in hepatocytes as ALD progressed toward alcoholic hepatitis (AH); this was partially reversed following AH resolution[Daniel Rodrigo-Torres et al., 2025]. Two senescence-associated protein complexes — cytochrome c oxidase and the proteasome — were identified as potential senescence-induction mechanisms[Daniel Rodrigo-Torres et al., 2025]. Ethanol directly induced senescence in a metabolism-dependent manner in vitro[Daniel Rodrigo-Torres et al., 2025].

Alcohol and its metabolite acetaldehyde induce senescence and the senescence-associated secretory phenotype (SASP), contributing to liver injury[Naheemat Modupeola Gold et al., 2025]. In ALD mice, the senomorphic NAD+ precursor nicotinamide (NAM) suppressed senescence and SASP and protected against injury, while the senolytic ABT263 cleared senescent cells and reduced liver triglyceride but raised plasma ALT and triglyceride[Naheemat Modupeola Gold et al., 2025]. NAM upregulated Sirt1 and downregulated DNA damage markers, potentially offering a safer therapeutic approach than senolytic clearance[Naheemat Modupeola Gold et al., 2025].

The FSTL3–activin A–ActRII axis intersects with senescence: ethanol-stimulated hepatocyte activin A signals through ActRII to induce p21 (a senescence effector), and this pathway is neutralized by FSTL3 secreted from activated stellate cells[G. Álvarez-Sola et al., 2026].

### Hepatocellular Dysfunction and Cell Death

Hepatocyte injury and death are hallmarks of ALD. Ethanol damages hepatocytes through oxidative stress, ER stress, and mitochondrial dysfunction; the balance among autophagy, apoptosis, and necroptosis determines the extent of injury[L. Nagy et al., 2016]. ER stress and apoptosis are downstream consequences of aldehyde accumulation[Wei Zhong et al., 2014] and ALOX15/13-HODE pathway activation[Wen-Lian Zhang et al., 2017].

Stress kinase signaling is a central mediator: CREG1 protects against ALD by inhibiting the ASK1–JNK/p38 pathway, and its hepatocyte-specific deletion exacerbated ethanol-induced injury, apoptosis, steatosis, and inflammation; ASK1 inhibition reversed these effects[Miaomiao Wu et al., 2022]. MAP3K1 was identified by multiomics integration as a key gene driving ALD pathogenesis; its inhibition protected mice from ALD[Sukanta Das et al., 2021].

TGFβ1-driven use of the fetal HNF4α P2 promoter impairs hepatocellular metabolic and synthetic functions, contributing to the hepatocellular failure characteristic of AH[J. Argemí et al., 2019]. AH patients exhibited profound hepatocellular dysfunction, advanced fibrosis, and severe portal hypertension[J. Colmenero et al., 2007]. Genes encoding fibrogenesis mediators, inflammatory cytokines, apoptosis regulators, and NADPH oxidase components were upregulated in AH, with TIMP-1, growth-related oncogene alpha, and dual oxidases 1 and 2 correlating with histologic severity[J. Colmenero et al., 2007].

### Fibrosis, Cirrhosis, and Hepatic Stellate Cell Activation

Hepatic stellate cells (HSCs) are the primary source of fibrotic extracellular matrix (ECM) in ALD[M. Neuman et al., 2015; Hideto Kawaratani et al., 2017]. TGF-β from activated Kupffer and stellate cells drives stellate-cell activation and collagen deposition[M. Neuman et al., 2015]. Ethanol directly stimulated HSC transdifferentiation and increased expression of profibrogenic and ECM genes including elastin, through global epigenomic remodeling[A. Page et al., 2014]. Infiltrating monocytes/macrophages were predicted to be more profibrotic than resident Kupffer cells[Kyo Sasaki et al., 2024], and a fibrosis-associated M1 macrophage population expanding from circulating monocytes was identified in alcoholic cirrhosis[Ao Ren et al., 2023].

HSC activation also intersects with angiogenesis: HSCs contribute to angiogenesis in fibrosis, and anti-angiogenic therapy was described as potentially effective in preventing fibrosis progression[Hideto Kawaratani et al., 2017].

Activated HSCs were identified as the cellular source of FSTL3, which serves a protective, anti-senescence function by neutralizing the activin A–ActRII–p21 axis[G. Álvarez-Sola et al., 2026]. This highlights the dual role of stellate cells — as both fibrogenic effectors and sources of protective counterregulatory signals.

### Organ-to-Organ Crosstalk

Beyond the well-characterized gut-liver axis involving microbial LPS translocation[M. Neuman et al., 2015; K. Nagata et al., 2007; Hui Gao et al., 2024], additional inter-organ communication pathways have been identified. Gut dysbiosis and increased intestinal permeability promote microbial translocation, exacerbating hepatic inflammation[Hui Gao et al., 2024]. Gut-derived ammonia overproduction synergizes with ethanol to promote hepatic lipogenesis via the ATF4 pathway[Qing Song et al., 2023]. The bacterial genus Alistipes and the metabolite glycyl-L-leucine increased at peak ALD injury and decreased during resolution[Sukanta Das et al., 2021].

The adipose-liver axis is also relevant: adipokines and free fatty acids from adipose tissue exacerbate hepatic steatosis and inflammation in the context of alcohol consumption[Hui Gao et al., 2024]. Brain insulin resistance driving sympathetic-mediated adipose lipolysis represents a brain–SNS–adipose tissue–liver axis contributing to steatosis[Chunxue Zhou et al., 2023].

Extracellular vesicles (EVs) serve as mediators of intercellular communication both within and beyond the liver, transferring microRNAs and proteins that modulate immune responses, fibrogenesis, and lipid metabolism[Hui Gao et al., 2024].

### Genetic Susceptibility

A systematic review of candidate genetic variants identified polymorphisms in RASGRF2, ALDH2, NFE2L2, ADH1B, PNPLA3, DRD2, MTHFR, TM6SF2, IL1B, CYP2E1, and MBOAT7 as associated with ALD[R. Balakrishnan et al., 2022]. These genes implicate alcohol and acetaldehyde metabolism, antioxidant and inflammatory responses, and lipid handling in disease progression through steatosis, steatohepatitis, fibrosis, and cirrhosis[R. Balakrishnan et al., 2022]. Notably, polymorphisms in liver-enriched transcription factors including HNF4α were not associated with AH development, suggesting that epigenetic rather than genetic variation drives transcription-factor dysfunction in AH[J. Argemí et al., 2019].

Mendelian randomization identified four genetically validated causal proteins: TREML2 and MMP12 as risk factors, and PLA2R1 and MAX as protective factors, with myeloid-cell inflammation and matrix remodeling balanced against hepatocyte homeostatic functions[Qing-Yi Zhou et al., 2025].

### Therapeutic Targets and Experimental Interventions

The table below summarizes molecular targets and experimental interventions identified across studies, organized by the pathophysiological mechanism they address.

| Mechanism Targeted | Target / Intervention | Key Finding | Model |
|----|----|----|----|
| Aldehyde toxicity | ALDH2 activation (Alda-1) | Reversed steatosis, ER stress, and apoptosis | Mouse (8-week feeding) |
| Lipogenesis (SREBP-1/AMPK) | AMPK pathway | Ethanol inhibited AMPK, activating SREBP-1 and lipogenic genes | Mouse and cells |
| Lipogenesis (PPARγ/MGAT1) | MGAT1 knockdown | 42% reduction in liver triglycerides | Mouse (adenoviral) |
| Lipogenesis (PPARγ/SIRT1) | SIRT1 overexpression | Protection from alcoholic steatosis | Transgenic mouse |
| Fatty acid oxidation | PPARα agonism | Reversed fatty liver despite continued ethanol | Mouse |
| Mitochondrial metabolism | PPARα | Induced β-oxidation, TCA, and ETC; Ppara-null mice had worse steatosis and fibrosis | Mouse (up to 6 months) |
| Lipotoxicity (ALOX15) | ALOX15 KO / PD146176 | Prevented oxidative stress, ER stress, and liver damage | Mouse; inhibitor 10 mg/kg/day |
| Lipid metabolism (ACSL4) | Hepatocyte Acsl4 ablation / dronedarone | Mitigated lipid accumulation and inflammation via γ-GC | Mouse (Gao-Binge); dronedarone 50–100 mg/kg |
| Gut-derived ammonia | Rifaximin | Blunted ER stress, ATF4 activation, and lipogenesis | Mouse (5 weeks) |
| Brain–SNS–adipose axis | PTP1b inhibitor (intracerebral) | Ameliorated steatosis | Rat |
| Inflammation (NF-κB/CCL2) | Myeloid SIRT7 KO / inhibitor 40569 | Reduced liver injury and inflammation | Mouse |
| Inflammation (CCL11) | CCL11 KO / CCR3 inhibitor | Attenuated ALD | Mouse |
| Inflammation (NCF1-ROS) | Myeloid Ncf1 deletion | Abolished ethanol-induced inflammation and steatosis | Mouse (chronic-plus-binge) |
| Stress kinases (ASK1) | ASK1 inhibitor (GS-4997) | Reversed exacerbated injury in CREG1-deficient mice | Mouse (Gao-binge); 3 mg/kg/day IP |
| MAP3K1 signaling | MAP3K1 inhibition | Protected mice from ALD | Mouse |
| Activin A–ActRII–p21 | FSTL3 / garetosmab / sotatercept / bimagrumab | Each phenocopied FSTL3's protective effect | Mouse and human organoids |
| Cellular senescence | Nicotinamide (NAM) | Suppressed senescence and SASP; protected liver | Mouse |
| Cellular senescence | ABT263 (senolytic) | Cleared senescent cells; reduced liver TG but raised plasma ALT | Mouse |
| Causal proteins (MR-validated) | TREML2, MMP12 (risk); PLA2R1, MAX (protective) | Genetically validated with concordant mouse expression | Human genetics + mouse |
| Multiple pathways | Natural products (quercetin, berberine, glycyrrhizic acid, others) | Preclinical efficacy targeting oxidative stress, inflammation, lipid metabolism, autophagy, gut microbiota | In vitro and in vivo (review) |
| Inflammation (clinical) | Corticosteroids, pentoxifylline, anakinra, IL-22-Fc, G-CSF, FMT, antibiotics, others | Various clinical trials with survival endpoints | Human clinical trials |

The most striking finding across these studies is that despite the identification of numerous promising preclinical targets, no targeted pharmacotherapy for ALD has reached clinical approval[B. Gao & R. Bataller, 2011; Ran Duan et al., 2026]. Current standard of care remains abstinence, nutritional support, and corticosteroids for severe AH[B. Gao & R. Bataller, 2011]. Anti-TNF agents were studied but are not recommended due to adverse effects[B. Gao & R. Bataller, 2011; L. Nagy et al., 2016], and single-cytokine blockade has generally not proved effective[L. Nagy et al., 2016]. Clinical trials testing G-CSF, IL-22-Fc, rilonacept, anakinra with pentoxifylline and zinc, FMT, and antibiotics have been registered or conducted, with primary endpoints including MELD score change, survival at various time points, and safety[Ming-Jiang Xu et al., 2017].

The FSTL3–activin A–ActRII axis is notable for its potential for drug repurposing, as three clinical-stage therapeutics (garetosmab, sotatercept, bimagrumab) each reproduced FSTL3's protective effects[G. Álvarez-Sola et al., 2026]. Dronedarone was identified as a novel ACSL4-targeting compound with efficacy in the Gao-Binge model[Ran Duan et al., 2026].

## Synthesis

The pathophysiology of ALD is characterized by remarkable mechanistic complexity and multi-level interactions. Several apparent tensions in the literature can be resolved by recognizing context-dependent roles of specific cell types and pathways.

A key example is the dual role of macrophage populations. Resident Kupffer cells are largely anti-inflammatory and critical for maintaining hepatocyte differentiation; their ablation paradoxically worsened liver function during alcohol exposure[Kyo Sasaki et al., 2024]. In contrast, infiltrating monocyte-derived macrophages are proinflammatory and profibrotic[Kyo Sasaki et al., 2024; Ao Ren et al., 2023], and myeloid-derived TREML2 and MMP12 were genetically validated as causal risk factors[Qing-Yi Zhou et al., 2025]. This distinction has direct therapeutic implications: targeting infiltrating monocytes/macrophages rather than indiscriminately suppressing all macrophage function may be necessary. Similarly, neutrophilic inflammation can be pathogenic through NCF1-dependent ROS[Jing Ma et al., 2022], yet neutrophils also support antimicrobial defense and regeneration[Ming-Jiang Xu et al., 2017], which explains why broad anti-inflammatory strategies have shown limited clinical success.

The convergence of multiple pathways on common nodes helps explain why single-target interventions have not translated effectively. Steatosis, for instance, arises from SREBP-1 activation via AMPK inhibition[M. You & D. Crabb, 2004], PPARγ-driven MGAT1 induction[J. Yu et al., 2016], impaired PPARα-mediated fat oxidation[Heng-Hong Li et al., 2014], adipose lipolysis driven by brain–SNS signaling[Chunxue Zhou et al., 2023], and gut-derived ammonia enhancing de novo lipogenesis[Qing Song et al., 2023]. Addressing only one of these inputs may be insufficient if the others remain active, supporting the rationale for combination treatment approaches in severe ALD[Ming-Jiang Xu et al., 2017].

Epigenetic mechanisms provide a unifying layer: alcohol-induced chromatin remodeling, histone modifications, DNA methylation changes, and miRNA dysregulation globally alter gene expression across hepatocytes, stellate cells, and immune cells[N. Osna, 2018; J. Argemí et al., 2019; A. Page et al., 2014; P. Mandrekar, 2011]. The finding that HNF4α dysfunction in AH is epigenetically rather than genetically driven[J. Argemí et al., 2019] suggests that epigenetic interventions could potentially restore hepatocellular function. Nicotinamide, through Sirt1 upregulation, represents one such approach bridging epigenetic regulation and senescence suppression[Naheemat Modupeola Gold et al., 2025].

The temporal dimension of disease progression also reconciles apparently discrepant findings. Cellular senescence markers increase as ALD progresses toward AH and partially reverse upon resolution[Daniel Rodrigo-Torres et al., 2025], while inflammatory and senescence pathways decline and hepatocyte-marker expression increases following AH resolution[Daniel Rodrigo-Torres et al., 2025]. This temporal pattern indicates that early intervention targeting senescence may limit AH severity[Daniel Rodrigo-Torres et al., 2025], whereas at later stages, fibrosis-associated macrophage and MAIT cell expansion dominate[Ao Ren et al., 2023], requiring different therapeutic approaches.

The gut-liver and adipose-liver axes introduce systemic contributors that can modulate hepatic injury regardless of local hepatic interventions. Gut-derived ammonia[Qing Song et al., 2023], LPS[M. Neuman et al., 2015; K. Nagata et al., 2007], and dysbiosis-associated metabolites[Sukanta Das et al., 2021] represent upstream amplifiers, while adipose-derived lipids and adipokines exacerbate steatosis and inflammation[Hui Gao et al., 2024; Chunxue Zhou et al., 2023]. This multi-organ involvement helps explain why liver-directed monotherapies have been insufficient and why interventions such as rifaximin[Qing Song et al., 2023], probiotics, or FMT[Ming-Jiang Xu et al., 2017] that modulate the gut-liver axis are under investigation.

In sum, ALD pathophysiology operates through interacting tiers: ethanol metabolism and redox perturbation generate proximal hepatocyte injury; lipid metabolism dysregulation produces steatosis through multiple convergent pathways; innate and adaptive immune responses amplify inflammation and can either protect or damage depending on context; epigenetic reprogramming globally alters gene expression; cellular senescence contributes to hepatocellular failure; and organ-to-organ crosstalk sustains and exacerbates hepatic injury. The most promising therapeutic directions appear to involve targets at pathway convergence points (such as FSTL3–activin A–ActRII[G. Álvarez-Sola et al., 2026], ASK1[Miaomiao Wu et al., 2022], or ACSL4[Ran Duan et al., 2026]), combination approaches addressing multiple mechanistic tiers simultaneously[Ming-Jiang Xu et al., 2017], and drug repurposing of clinical-stage agents[G. Álvarez-Sola et al., 2026].

## References

1. PMID:21920463 B. Gao, & R. Bataller. (2011). Alcoholic Liver Disease: Pathogenesis and New Therapeutic Targets. Gastroenterology. https://doi.org/10.1053/j.gastro.2011.09.002 PMCID:PMC3214974
2. N. Osna. (2018). Epigenetic regulation in alcoholic liver disease.
3. PMID:40122595 Daniel Rodrigo-Torres, A. M. Kilpatrick, Sofía Ferreira-González, R. Aird, Stephen R. Atkinson, Victoria L. Gadd, Tak Y. Man, L. Tyson, G. Dhondalay, N. Vergis, G. Arteel, M. Thursz, L. Martínez-Gili, & S. Forbes. (2025). Longitudinal paired liver biopsies and transcriptome profiling in alcohol-associated hepatitis reveal dynamic changes in cellular senescence. Gut. https://doi.org/10.1136/gutjnl-2024-334094 PMCID:PMC12331437
4. PMID:25543082 Wei Zhong, Wen-Lian Zhang, Qiong Li, G. Xie, Qian Sun, Xiu-Hua Sun, Xiaobing Tan, Xin-Guo Sun, Wei Jia, & Zhan-Xiang Zhou. (2014). Pharmacological activation of aldehyde dehydrogenase 2 reverses alcohol-induced hepatic steatosis and cell death in mice. Journal of Hepatology. https://doi.org/10.1016/j.jhep.2014.12.022 PMCID:PMC7949737
5. PMID:31311938 J. Argemí, M. Latasa, Stephen R. Atkinson, I. Blokhin, Veronica L. Massey, Joel P. Gue, J. Cabezas, J. Lozano, D. V. Van Booven, Aaron W. Bell, Sheng Cao, Lawrence A. Vernetti, J. Arab, M. Ventura-Cots, L. Edmunds, C. Fondevila, P. Stärkel, L. Dubuquoy, A. Louvet, Gemma Òdena, J. L. Gomez, T. Aragón, J. Altamirano, J. Caballería, M. Jurczak, D. Taylor, C. Berasain, C. Wahlestedt, S. Monga, M. Morgan, P. Sancho-Bru, P. Mathurin, S. Furuya, C. Lackner, I. Rusyn, Vijay H. Shah, M. Thursz, J. Mann, M. Ávila, & R. Bataller. (2019). Defective HNF4alpha-dependent gene expression as a driver of hepatocellular failure in alcoholic hepatitis. Nature Communications. https://doi.org/10.1038/s41467-019-11004-3 PMCID:PMC6635373
6. PMID:15670664 M. You, & D. Crabb. (2004). Molecular mechanisms of alcoholic fatty liver: role of sterol regulatory element-binding proteins.. Alcohol. https://doi.org/10.1016/J.ALCOHOL.2004.07.004
7. PMID:38687563 Kyo Sasaki, S. Rooge, S. Gunewardena, Janice Averilla Hintz, Priyanka Ghosh, Isabel Aranzazu Pulido Ruiz, Kyle M. Yuquimpo, Michael Schonfeld, Heer Meta, H. Stevenson, O. Saldarriaga, E. Arroyave, Irina Tikhanovich, Ann L. Wozniak, & S. Weinman. (2024). Kupffer cell diversity maintains liver function in alcohol-associated liver disease. Hepatology. https://doi.org/10.1097/HEP.0000000000000918 PMCID:PMC11616785
8. PMID:28827690 Wen-Lian Zhang, Wei Zhong, Qian Sun, Xin-Guo Sun, & Zhan-Xiang Zhou. (2017). Hepatic overproduction of 13-HODE due to ALOX15 upregulation contributes to alcohol-induced liver injury in mice. Scientific Reports. https://doi.org/10.1038/s41598-017-02759-0 PMCID:PMC5567196
9. PMID:43020651 G. Álvarez-Sola, N. Arghiani, Kai-Hua Liu, Angela R. Shih, Emma Butler, J. Luther, Esperance A. K. Schaefer, Melissa L. Brown, Wei Zhang, Zhao-Li Sun, A. Cameron, R. Chung, Sudha B. Biddinger, A. Mullen, & R. Goodman. (2026). The Alcohol-Induced Hepatic Secretome Identifies the FSTL3-Activin A-ActRII Axis as a Therapeutic Target in Alcohol-Related Liver Disease. Gut. https://doi.org/10.1136/gutjnl-2026-340224 PMCID:PMC13794085
10. PMID:42072080 Ran Duan, Xin-Yi Wang, Xue Zhou, Jing Ding, Zhi-Sen Yang, Zhilin Li, Yue-Yue Wang, Jia-Xin Yu, & Jing-Jing Duan. (2026). Hepatic ACSL4 Loss Boosts Endogenous Gamma-Glutamylcysteine to Alleviate Alcoholic Liver Disease. Antioxidants. https://doi.org/10.3390/antiox15040438 PMCID:PMC13113857
11. PMID:35838051 Jing Ma, A. Guillot, Zhi-Hong Yang, B. Mackowiak, Seonghwan Hwang, Ogyi Park, Brandon J. Peiffer, A. Ahmadi, Luma Melo, Praveen Kusumanchi, N. Huda, R. Saxena, Yong He, Yukun Guan, D. Feng, P. Sancho-Bru, Meng-Wei Zang, A. Cameron, R. Bataller, F. Tacke, Zhao-Li Sun, S. Liangpunsakul, & Bin Gao. (2022). Distinct histopathological phenotypes of severe alcoholic hepatitis suggest different mechanisms driving liver injury and failure. Journal of Clinical Investigation. https://doi.org/10.1172/JCI157780 PMCID:PMC9282929
12. PMID:24773203 Heng-Hong Li, John B. Tyburski, Yi-Wen Wang, S. Strawn, Bo-Hyun Moon, B. Kallakury, F. Gonzalez, & A. Fornace. (2014). Modulation of fatty acid and bile acid metabolism by PPARα protects against alcoholic liver disease. Alcoholism: Clinical and Experimental Research. https://doi.org/10.1111/acer.12424 PMCID:PMC4047177
13. PMID:39349248 Chao Gao, Shiguan Wang, Xiaoyu Xie, P. Ramadori, Xin-Ying Li, Xiao-Yu Liu, Xu Ding, Jin-Yuan Liang, Bowen Xu, Yawei Feng, Xueying Tan, Haoran Wang, Yan Zhang, Hai-Yan Zhang, Ting-Guo Zhang, Ping Mi, Shiyang Li, Cui-Juan Zhang, De-Tian Yuan, M. Heikenwalder, & Peng Zhang. (2024). Single-cell Profiling of Intrahepatic Immune Cells Reveals an Expansion of Tissue-resident Cytotoxic CD4+ T Lymphocyte Subset Associated With Pathogenesis of Alcoholic-associated Liver Diseases. Cellular and Molecular Gastroenterology and Hepatology. https://doi.org/10.1016/j.jcmgh.2024.101411 PMCID:PMC11719870
14. PMID:17258719 J. Colmenero, R. Bataller, P. Sancho-Bru, P. Bellot, R. Miquel, M. Moreno, P. Jares, J. Bosch, V. Arroyo, J. Caballería, & P. Ginés. (2007). Hepatic expression of candidate genes in patients with alcoholic hepatitis: correlation with disease severity.. Gastroenterology. https://doi.org/10.1053/J.GASTRO.2006.12.036
15. PMID:27404390 J. Yu, Su-Jin Song, A. Kim, Yoonjeong Choi, Jo Woon Seok, H. Kim, Y. Lee, K. Lee, & Jae-woo Kim. (2016). Suppression of PPARγ-mediated monoacylglycerol O-acyltransferase 1 expression ameliorates alcoholic hepatic steatosis. Scientific Reports. https://doi.org/10.1038/srep29352 PMCID:PMC4941543
16. PMID:25457206 A. Page, Pier P. Paoli, S. Hill, R. Howarth, Raymond P. Wu, S. Kweon, J. French, S. White, H. Tsukamoto, D. Mann, & J. Mann. (2014). Alcohol Directly Stimulates Epigenetic Modifications in Hepatic Stellate Cells. Journal of Hepatology. https://doi.org/10.1016/j.jhep.2014.09.033 PMCID:PMC4629846
17. PMID:39746506 Zhiqiang Wang, Gao-Shuang Liang, Jinying Peng, Yiying Gu, Xiangwen Zhang, Cong Ding, Tingzi Yu, & Zhuan Li. (2024). SIRT7 Promotes Alcohol Associated Liver Injury via Modulating Myeloid Cell CCL2 Secretion through NF-κB Signaling Pathway.. American Journal of Pathology. https://doi.org/10.1016/j.ajpath.2024.12.006
18. PMID:34558855 Sukanta Das, Xiaodong Ge, Hui Han, Romain Désert, Zhuo-Lun Song, Dipti Athavale, Wei Chen, H. Gaskell, D. Lantvit, G. Guzman, & N. Nieto. (2021). The Integrated “Multiomics” Landscape at Peak Injury and Resolution From Alcohol‐Associated Liver Disease. Hepatology Communications. https://doi.org/10.1002/hep4.1793 PMCID:PMC8710802
19. PMID:35280676 Miaomiao Wu, Fan Yin, Xiaoli Wei, Rui-Xue Ren, Chong-qing Chen, Meng-Min Liu, Ruyu Wang, Liu Yang, Ruiqian Xie, Shan-Yue Jiang, Ziming Wang, R. Liu, Wentao Xu, Xuefu Wang, Jing Li, & Hua Wang. (2022). Hepatocyte-specific deletion of cellular repressor of E1A-stimulated genes 1 exacerbates alcohol-induced liver injury by activating stress kinases. International Journal on Biological Sciences. https://doi.org/10.7150/ijbs.67852 PMCID:PMC8898367
20. PMID:37777008 Chunxue Zhou, Henry H. Ruiz, Li Ling, Giulia Maurizi, Kenichi Sakamoto, Claudia G. Liberini, Ling Wang, Adrien T. Stanley, H. E. Eğritağ, Sofia M. Sanz, Claudia Lindtner, Mary A. Butera, & C. Buettner. (2023). Sympathetic overdrive and unrestrained adipose lipolysis drive alcohol-induced hepatic steatosis in rodents. Molecular Metabolism. https://doi.org/10.1016/j.molmet.2023.101813 PMCID:PMC10590866
21. PMID:37995805 Qing Song, Chueh-Lung Hwang, Yanhui Li, Jun Wang, Jooman Park, S. M. Lee, Zhao-Li Sun, Jun Sun, Ying-Lin Xia, N. Nieto, J. Córdoba-Chacón, Yu-Wei Jiang, Xiao-Bing Dou, & Zhenyuan Song. (2023). Gut-derived ammonia contributes to alcohol-related fatty liver development via facilitating ethanol metabolism and provoking ATF4-dependent de novo lipogenesis activation. Metabolism: Clinical and Experimental. https://doi.org/10.1016/j.metabol.2023.155740 PMCID:PMC11905506
22. PMID:36901774 Ligang Cao, Di Wu, Lin Qin, Dao-Peng Tan, Qingjie Fan, Xiaohuan Jia, Mengting Yang, Ting-Ting Zhou, Cheng-Cheng Feng, Yan-Liu Lu, & Yu-Qi He. (2023). Single-Cell RNA Transcriptome Profiling of Liver Cells of Short-Term Alcoholic Liver Injury in Mice. International Journal of Molecular Sciences. https://doi.org/10.3390/ijms24054344 PMCID:PMC10002329
23. PMID:42817970 Alexander J. Knights, Shan-Shan Liu, Evan J. Kim, & Jun Wu. (2026). Hepatic cholinergic T cell signaling mediates an adaptive response to alcohol-induced liver stress. bioRxiv. https://doi.org/10.64898/2026.09.18.752097 PMCID:PMC13622091
24. PMID:41497980 Qing-Yi Zhou, Xuan Ma, Qian-Qian Cui, Lei Zhang, Chao Yao, Zilu Zhang, Xiaoli Wang, & Liang Chu. (2025). A multi-omics approach combining causal inference and in vivo validation identifies key protein drivers of alcohol-associated liver disease. Frontiers in Immunology. https://doi.org/10.3389/fimmu.2025.1714502 PMCID:PMC12767219
25. PMID:36845083 Ao Ren, Wen-Xing He, Jia-Wei Rao, D. Ye, Peng-Rui Cheng, Qian Jian, Zong-Li Fu, Xuzhi Zhang, R. Deng, Yifang Gao, & Yiying Ma. (2023). Dysregulation of innate cell types in the hepatic immune microenvironment of alcoholic liver cirrhosis. Frontiers in Immunology. https://doi.org/10.3389/fimmu.2023.1034356 PMCID:PMC9947838
26. PMID:41900894 Kai-Xuan Zhou, Jincai Li, Menghua Wang, Ming-Jun Yu, & Jing Wang. (2026). Molecular Mechanistic Pathways Targeted by Natural Products in the Prevention and Treatment of Alcoholic Liver Disease. Life. https://doi.org/10.3390/life16030375 PMCID:PMC13027629
27. PMID:26343741 M. Neuman, Yaakov Maor, R. Nanau, E. Melzer, H. Mell, Mihai Opris, L. Cohen, & S. Malnick. (2015). Alcoholic Liver Disease: Role of Cytokines. Biomolecules. https://doi.org/10.3390/biom5032023 PMCID:PMC4598786
28. R. Balakrishnan, Vajagathali Mohammed, & R. Veerabathiran. (2022). The role of genetic mutation in alcoholic liver disease. Egyptian Liver Journal. https://doi.org/10.1186/s43066-022-00175-2
29. PMID:39931736 Naheemat Modupeola Gold, Qin-Chao Ding, Yang Yang, Shaoyan Pu, Wenjing Cao, Xin-Xuan Ge, Pengyun Yang, M. N. Okeke, A. Nisar, Yongzhang Pan, Qiu-Ni Luo, Xia-Yan Wang, Han Xu, Rui Tian, Mei-Ting Zi, Xing-Jie Zhang, Song-Tao Li, & Yong-Han He. (2025). Therapeutic potential of nicotinamide and ABT263 in alcohol‐associated liver disease through targeting cellular senescence. MedComm. https://doi.org/10.1002/mco2.70086 PMCID:PMC11808045
30. L. Ciuclan, S. Ehnert, C. Stump, H. Weng, H. Gaitantzi, E. Ueberham, H. Gaitanzi, K. Breitkopf, & S. Dooley. (2008). Mechanisms of alcohol-induced hepatic injury: implications of TGF-β. Zeitschrift Fur Gastroenterologie. https://doi.org/10.1055/S-2008-1037475
31. PMID:36736843 P. Ramadori, M. Woitok, Olga Estévez-Vázquez, Raquel Benedé-Ubieto, Héctor Leal-Lassalle, A. Lamas-Paz, Fei-Fei Guo, Jeanne Fabre, Julia Otto, Anna Verwaayen, J. Reißing, T. Bruns, S. Erschfeld, Ute Haas, Daniela Paffen, L. J. Nelson, J. Vaquero, R. Bañares, C. Trautwein, F. Cubero, C. Liedtke, & Y. Nevzorova. (2023). Lack of Cyclin E1 in hepatocytes aggravates ethanol-induced liver injury and hepatic steatosis in experimental murine model of acute and chronic alcohol-associated liver disease.. Biochimica et Biophysica Acta - Molecular Basis of Disease. https://doi.org/10.1016/j.bbadis.2023.166646
32. PMID:39842510 Jichen Li, Ben Wang, Shun-Jie Wang, Jie-Guo Wang, Anqi Zhou, Shan-Wen Gong, Yu Wang, Xiu-Lian Miao, Yan Guo, Hao Wang, & Hailong Ge. (2025). The CC motif chemokine ligand 11 contributes to alcoholic liver disease.. Life Science. https://doi.org/10.1016/j.lfs.2025.123409
33. PMID:28849551 Leila Shafaghati, Zahra Razaghi-Moghadam, & J. Mohammadnejad. (2017). A Systems Biology Approach to Understanding Alcoholic Liver Disease Molecular Mechanism: The Development of Static and Dynamic Models. Bulletin of Mathematical Biology. https://doi.org/10.1007/s11538-017-0336-8
34. PMID:26919968 L. Nagy, Wen-Xing Ding, G. Cresci, Paramananda Saikia, & V. Shah. (2016). Linking Pathogenic Mechanisms of Alcoholic Liver Disease With Clinical Phenotypes. Gastroenterology. https://doi.org/10.1053/j.gastro.2016.02.035 PMCID:PMC4887335
35. Min You, & D. Crabb. (2004). Recent Advances in Alcoholic Liver Disease.
36. PMID:28642119 Ming-Jiang Xu, Zhou Zhou, R. Parker, & B. Gao. (2017). Targeting inflammation for the treatment of alcoholic liver disease,. Pharmacology and Therapeutics. https://doi.org/10.1016/j.pharmthera.2017.06.007 PMCID:PMC5677537
37. PMID:18198478 K. Nagata, Hiroyuki Suzuki, & S. Sakaguchi. (2007). Common pathogenic mechanism in development progression of liver injury caused by non-alcoholic or alcoholic steatohepatitis.. Journal of Toxicological Sciences. https://doi.org/10.2131/JTS.32.453
38. PMID:21633650 P. Mandrekar. (2011). Epigenetic regulation in alcoholic liver disease.. World Journal of Gastroenterology. https://doi.org/10.3748/wjg.v17.i20.2456 PMCID:PMC3103803
39. PMID:39735421 Hui Gao, Yanchao Jiang, G. Zeng, Nazmul Huda, T. Thoudam, Zhi-Hong Yang, S. Liangpunsakul, & Jing Ma. (2024). Cell-to-cell and organ-to-organ crosstalk in the pathogenesis of alcohol-associated liver disease. eGastroenterology. https://doi.org/10.1136/egastro-2024-100104 PMCID:PMC11674000
40. PMID:28627645 Hideto Kawaratani, K. Moriya, T. Namisaki, Masakazu Uejima, M. Kitade, Kousuke Takeda, Yasushi Okura, K. Kaji, Hiroaki Takaya, N. Nishimura, Shinya Sato, Yasuhiko Sawada, Kenichiro Seki, T. Kubo, A. Mitoro, Junichi Yamao, & H. Yoshiji. (2017). Therapeutic strategies for alcoholic liver disease: Focusing on inflammation and fibrosis (Review).. International Journal of Molecular Medicine. https://doi.org/10.3892/ijmm.2017.3015


## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 102 |
| Resolved | 102 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| References weighed for topical relevance | 102 |
| On topic | 76 |
| Off topic | 0 |

All extracted references resolved successfully.
