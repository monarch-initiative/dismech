# iter8: Build claim_scores.csv with BH correction across all tested claims

import pandas as pd, numpy as np
from statsmodels.stats.multitest import multipletests

CF_DS='1ab4ebbc-18d6-4838-89c2-cdc5b10accfb'; UC_DS='19053a82-9c89-4fb8-bd19-d7b1800b0b7b'; PS_DS='b796f27e-e191-4f2d-b40c-e6ac58163b4e (Discover, NOT in Census)'
rows = [
 dict(claim_id='UC1', verdict='not supported', dataset_ids=UC_DS, donors_disease=3, donors_normal=9,
      effect='goblet share of colonic epithelium 21.8% vs 13.6%, fold change 1.60 (opposite to the claimed direction)', p=0.4824,
      note='Census dataset with both arms, colonic epithelium-enriched samples. Claim says depleted; UC inflamed samples are higher, not lower. Paired within subject, the inflamed sample is below its own healthy control in only 1 of 3 subjects (A 4.0% vs 16.0%; B 25.5% vs 16.8%; C 21.8% vs 13.6%), Wilcoxon p=1.0. The 3 UC non-inflamed samples are each slightly below their paired healthy control (13.1 vs 16.0, 12.5 vs 16.8, 10.7 vs 13.6). Goblet depletion in UC is a histological, mucin-content phenotype; transcriptome clustering still calls these cells goblet.'),
 dict(claim_id='UC2', verdict='partially supported', dataset_ids=UC_DS, donors_disease=3, donors_normal=6,
      effect='HMGCS2 12.5 vs 269.8 CPM, log2FC -4.44; ACADS log2FC -1.25; SLC16A1 log2FC -2.21; CPT1A log2FC -0.09', p=0.0238,
      note='p shown is for HMGCS2 (Mann-Whitney, 3 UC inflamed vs 6 normal-labelled colonocyte samples, 300 colonocytes per sample). ACADS p=0.095 and SLC16A1 p=0.095 fall in the claimed direction without reaching significance; CPT1A p=0.90 does not move, so the claim fails for one of its four genes. See OWN1: the HMGCS2 loss is specific to inflamed mucosa.'),
 dict(claim_id='UC3', verdict='not supported', dataset_ids=UC_DS, donors_disease=5, donors_normal=6,
      effect='P2RY14 whole-mucosa pseudobulk 8.36 vs 8.07 CPM, log2FC +0.05', p=0.79,
      note='Assay-matched 10x 3prime v2 whole-mucosa arm, composition-reweighted. Within expressing cell types the effect is null or negative: pericyte +0.44 (p=0.63), macrophage -0.84 (p=1.00), fibroblast -0.88 (p=0.33), myofibroblast -1.01 (p=0.10). The eosinophil half of the claim is NOT TESTABLE: the whole human Census annotates 502 eosinophils (CL:0000771), 406 in bone marrow, 10 in gut, none in UC. Dominant colonic sources of P2RY14 are stromal (pericyte, myofibroblast, fibroblast) and myeloid/mast, not epithelial.'),
 dict(claim_id='CF1', verdict='not testable', dataset_ids=CF_DS, donors_disease=3, donors_normal=9,
      effect='0 neutrophils (CL:0000775) annotated in the only Census dataset holding both CF and normal airway donors', p=np.nan,
      note='The denominator (immune cells) exists but the numerator is structurally absent. Droplet scRNA-seq of dissociated tissue does not recover neutrophils: they are short-lived, low-RNA and lost in QC filters. Absence here is a protocol artefact, not evidence against neutrophilic inflammation in CF.'),
 dict(claim_id='CF2', verdict='not supported', dataset_ids=CF_DS, donors_disease=3, donors_normal=9,
      effect='epithelial compartment SCNN1A log2FC +0.83, SCNN1B -0.01, SCNN1G -0.15', p=0.0091,
      note='p shown is for SCNN1A and sits exactly at the two-sided Mann-Whitney floor for 3 vs 9 donors (2/C(12,3)=0.0091), so it encodes only perfect donor separation. Two controls remove the signal: EPCAM rises by the same factor (log2FC +0.84) and the SCNN1A/EPCAM ratio is flat (+0.24, p=0.48), while SCNN1B/EPCAM and SCNN1G/EPCAM fall. Within matched cell types all three subunits rise but CFTR rises more (basal +2.00 vs SCNN1A +1.43), which is biologically backwards for CF and points to a global transcript-detection difference (CF arm 10x v3-like depth vs normal arm) rather than ENaC upregulation. The two arms also have near-disjoint epithelial composition (multiciliated 80.1% vs 5.4%; basal 5.1% vs 62.6%). mRNA is in any case not channel activity.'),
 dict(claim_id='PS1', verdict='not testable in Census; supported (weak) out of Census', dataset_ids=PS_DS, donors_disease=3, donors_normal=3,
      effect='SEMA4A in keratinocytes 109.7 vs 180.6 CPM, log2FC -0.72', p=0.10,
      note='Census holds 0 psoriasis cells. Tested in the one Discover dataset. Direction matches the claim; effect is modest at compartment level and concentrated in spinous (log2FC -1.36) and granular (-1.56) strata. Only lesional skin is sampled, so the non-lesional half of the claim is untested. p=0.10 is the 3 vs 3 Mann-Whitney floor.'),
 dict(claim_id='PS2', verdict='not testable in Census; supported out of Census', dataset_ids=PS_DS, donors_disease=3, donors_normal=3,
      effect='IL36G in keratinocytes 45.40 vs 2.41 CPM, log2FC +4.18; positive in 20.1% vs 1.5% of keratinocytes; IL36RN log2FC +2.06', p=0.10,
      note='Largest and cleanest effect in the benchmark, with perfect donor separation and lesional controls behaving as expected (S100A7 log2FC +7.81, DEFB4A 0 to 184 CPM, ACTB flat). IL36A is absent from the dataset gene list so that half cannot be tested. IL36B does not move (log2FC -0.37).'),
 dict(claim_id='PS3', verdict='not testable in Census; partially supported out of Census', dataset_ids=PS_DS, donors_disease=3, donors_normal=3,
      effect='IL17F in T cells 28.83 vs 0.00 CPM (1.34% vs 0.00% of T cells); IL23A in dendritic cells 21.2 vs 100.2 CPM, log2FC -2.23', p=0.0765,
      note='Split verdict. The IL17F half holds (undetectable in all 3 healthy donors, present in all 3 psoriasis donors) although only 1.3% of T cells carry a transcript, the expected dropout for IL17A/F. IL17A is absent from the dataset gene list. The IL23A-in-dendritic-cells half is not supported and trends the wrong way on 55-133 dendritic cells per donor; the IL23A that rises in lesions is keratinocyte-derived (log2FC +1.59). T cell share of all cells is flat (6.17% vs 6.44%, p=1.0), so the claimed increase is in the IL17F program, not in T cell number.'),
 dict(claim_id='PS4', verdict='not testable in Census; supported out of Census', dataset_ids=PS_DS, donors_disease=3, donors_normal=3,
      effect='MKI67-positive keratinocyte share 9.44% vs 1.75%, 5.4-fold; TOP2A log2FC +1.87', p=0.10,
      note='Perfect donor separation (psoriasis 8.0, 16.9, 9.4%; normal 1.75, 1.60, 3.06%) and a second proliferation marker agrees. p=0.10 is the 3 vs 3 floor.'),
 dict(claim_id='AS1', verdict='not testable', dataset_ids='none', donors_disease=0, donors_normal=0,
      effect='0 asthma cells in Census (162,025,130 human cells, 261 disease terms) and 0 asthma-labelled datasets in all 2,306 CELLxGENE Discover datasets', p=np.nan,
      note='Claim concerns SCGB1A1 and club cell share in asthma. No asthma data exist anywhere in CELLxGENE. The nearest airway diseases present (COPD 221,138 cells; chronic rhinitis 29,137) are different diseases and would be weak surrogate evidence at best.'),
 dict(claim_id='AS2', verdict='not testable', dataset_ids='none', donors_disease=0, donors_normal=0,
      effect='same as AS1: no asthma-labelled cells in Census or Discover', p=np.nan,
      note='Claim concerns goblet share and MUC5AC/MUC5B in asthmatic airway epithelium. Untestable for the same coverage reason.'),
 dict(claim_id='AS3', verdict='not testable', dataset_ids='none', donors_disease=0, donors_normal=0,
      effect='same as AS1: no asthma-labelled cells in Census or Discover', p=np.nan,
      note='Claim concerns mast cells and type 2 markers in asthma. Untestable for the same coverage reason. Mast cells are annotated in Census airway data (13,885 in the HLCA), so this claim would become testable the moment an asthma dataset is ingested.'),
 dict(claim_id='OWN1', verdict='supported', dataset_ids=UC_DS, donors_disease=3, donors_normal=3,
      effect='HMGCS2 in colonocytes, paired within subject: healthy 331.4, UC non-inflamed 208.3, UC inflamed 12.5 CPM; log2FC inflamed vs paired non-inflamed -4.05; lowest in inflamed in 3 of 3 subjects', p=0.097,
      note='Own claim derived from UC2. Friedman test, 3 subjects by 3 conditions, p=0.097 is the attainable floor. ACADS and SLC16A1 are already reduced in uninflamed UC mucosa (log2FC -1.08 and -1.79), so those deficits are partly a field effect. The proposed glycolytic compensation is weak (SLC16A3 only 1.2-fold above healthy) and OXCT1 moves opposite to HMGCS2. This is the only test in the benchmark where donor, lab and chemistry are controlled within subject.'),
 dict(claim_id='OWN2', verdict='refuted as stated, graded version supported', dataset_ids=PS_DS, donors_disease=3, donors_normal=3,
      effect='IL36G rises in every stratum (suprabasal log2FC +5.75, spinous +5.85, granular +3.45); absolute level and positive fraction scale with differentiation (granular 176 CPM, 55.2% positive vs suprabasal 19 CPM, 7.5%)', p=0.10,
      note='Own claim derived from PS2. IL-36 induction is a whole-epidermis event, not confined to differentiated strata. The stratification explains the diluted PS1 effect, since SEMA4A loss sits in spinous and granular cells. KRT14 rises in suprabasal strata (spinous +4.05, granular +6.03), the expected loss of orderly differentiation.'),
]
df = pd.DataFrame(rows)
mask = df.p.notna()
q = np.full(len(df), np.nan)
q[mask.values] = multipletests(df.loc[mask,'p'].values, method='fdr_bh')[1]
df['q'] = np.round(q,4)
df = df[['claim_id','verdict','dataset_ids','donors_disease','donors_normal','effect','p','q','note']]
df.to_csv('claim_scores.csv', index=False)
print(df[['claim_id','verdict','donors_disease','donors_normal','p','q']].to_string())
print('\nBH family size:', int(mask.sum()))
