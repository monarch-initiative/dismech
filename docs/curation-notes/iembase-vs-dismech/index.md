# IEMbase vs DisMech phenotype comparisons

These notes compare cached IEMbase disease JSON records against the current
local DisMech entries. They are manual curation notes, not evidence sources.
Use them as worklist triage for mapping corrections, phenotype gaps, and
subtype-placement decisions.

Source inputs for these batches:

- IEMbase cache: `data/iembase/disease_index.json` and
  `data/iembase/diseases/*.json`
- Generated crosswalk: `data/iembase/dismech_mapping.tsv`
- DisMech entries: `kb/disorders/*.yaml`
- Review date: 2026-07-07

## Batch 1

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [1](IEMBASE-0001-Phenylalanine_hydroxylase_deficiency-2026-07-07.md) | PAH-related Phenylalanine hydroxylase deficiency | MAPPED | High concordance with `Phenylketonuria.yaml`; minor IEMbase-only lab and clinical detail. |
| [3](IEMBASE-0003-GTPCH_AR_deficiency-2026-07-07.md) | GCH1-related GTP cyclohydrolase I deficiency, autosomal recessive | UNMAPPED | False negative; local subtype coverage exists under BH4 and catecholamine-synthesis umbrellas. |
| [4](IEMBASE-0004-PTPS_deficiency-2026-07-07.md) | PTS-related 6-pyruvoyl-tetrahydropterin synthase deficiency | MAPPED | Correct subtype mapping; local coverage is good at umbrella level but lacks subtype-specific pterin/enzyme detail. |
| [5](IEMBASE-0005-DHPR_deficiency-2026-07-07.md) | QDPR-related dihydropteridine reductase deficiency | MAPPED | Correct subtype mapping; local coverage is good but DHPR-specific imaging/EEG and pterin details are sparse. |
| [6](IEMBASE-0006-PCD_deficiency-2026-07-07.md) | PCBD1-related pterin carbinolamine-4a-dehydratase deficiency | UNMAPPED | False negative; local `PCD Deficiency` subtype exists, with phenotype/biochemical gaps. |
| [7](IEMBASE-0007-GTPCH_AD_Dopa-responsive_dystonia-2026-07-07.md) | GCH1-related GTP cyclohydrolase I deficiency, autosomal dominant | UNMAPPED | False negative; local AD dopa-responsive dystonia entry is the best target. |
| [8](IEMBASE-0008-Sepiapterin_reductase_deficiency-2026-07-07.md) | SPR-related sepiapterin reductase deficiency | AMBIGUOUS | Both local umbrellas are defensible; choose one canonical mapping and keep the other as secondary context. |
| [9](IEMBASE-0009-Primary_carnitine_deficiency-2026-07-07.md) | SLC22A5-related primary carnitine deficiency | MAPPED | High concordance; local DisMech is broader clinically, IEMbase is richer for acylcarnitine panels. |
| [11](IEMBASE-0011-CPS1_deficiency-2026-07-07.md) | CPS1-related carbamoyl phosphate synthetase I deficiency | AMBIGUOUS | Standalone disease is the curation target; umbrella subtype causes duplicate exact match. |
| [12](IEMBASE-0012-NAGS_deficiency-2026-07-07.md) | NAGS-related N-acetylglutamate synthase deficiency | AMBIGUOUS | Standalone disease is the curation target; umbrella subtype causes duplicate exact match. |

## Batch 2

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [13](IEMBASE-0013-OTC_deficiency-2026-07-07.md) | OTC-related ornithine transcarbamylase deficiency | AMBIGUOUS | Standalone OTC deficiency is canonical; umbrella UCD subtype causes duplicate match. |
| [14](IEMBASE-0014-Argininosuccinate_synthetase_deficiency-2026-07-07.md) | ASS1-related argininosuccinate synthetase deficiency | AMBIGUOUS | Standalone citrullinemia type I is canonical; umbrella UCD subtype causes duplicate match. |
| [15](IEMBASE-0015-Argininosuccinate_lyase_deficiency-2026-07-07.md) | ASL-related argininosuccinate lyase deficiency | AMBIGUOUS | Standalone argininosuccinic aciduria is canonical; umbrella UCD subtype causes duplicate match. |
| [16](IEMBASE-0016-Arginase_1_deficiency-2026-07-07.md) | ARG1-related arginase 1 deficiency | MAPPED | Correct mapping; high concordance, with DisMech richer for chronic neurologic sequelae and pegzilarginase. |
| [17](IEMBASE-0017-Mitochondrial_ornithine_transporter_deficiency-2026-07-07.md) | SLC25A15-related mitochondrial ornithine transporter deficiency | MAPPED | Correct HHH mapping; high concordance, with IEMbase adding fibroblast assay, factor, and dialysis detail. |
| [18](IEMBASE-0018-Citrin_deficiency-2026-07-07.md) | SLC25A13-related citrin deficiency | MAPPED | Correct mapping; high concordance, with IEMbase richer for neonatal labs and diet-avoidance details. |
| [19](IEMBASE-0019-Fumarylacetoacetase_deficiency-2026-07-07.md) | FAH-related fumarylacetoacetase deficiency | MAPPED | Correct HT1 mapping; high concordance, with IEMbase adding ocular, renal, and lab-compartment detail. |
| [20](IEMBASE-0020-Tyrosine_aminotransferase_deficiency-2026-07-07.md) | TAT-related tyrosine aminotransferase deficiency | CANDIDATE | False positive to HT1; local standalone tyrosinemia type II/TAT deficiency is missing. |
| [21](IEMBASE-0021-HPD_deficiency-2026-07-07.md) | HPD-related 4-hydroxyphenylpyruvate dioxygenase deficiency | UNMAPPED | Local standalone tyrosinemia type III/HPD deficiency is missing; alkaptonuria candidate is false positive. |
| [22](IEMBASE-0022-Hawkinsinuria-2026-07-07.md) | HPD-related Hawkinsinuria | UNMAPPED | Local standalone Hawkinsinuria is missing; alkaptonuria candidate is false positive. |

## Batch 3

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [23](IEMBASE-0023-Alkaptonuria-2026-07-07.md) | HGD-related homogentisic acid oxidase deficiency | MAPPED | Correct alkaptonuria mapping; high concordance, with DisMech substantially richer overall. |
| [24](IEMBASE-0024-MAT_I_III_deficiency-2026-07-07.md) | MAT1A-related methionine adenosyltransferase I-III deficiency | MAPPED | Correct MAT I/III subtype mapping; IEMbase adds granular neurologic and ratio-marker detail. |
| [25](IEMBASE-0025-GNMT_deficiency-2026-07-07.md) | GNMT-related glycine N-methyltransferase deficiency | UNMAPPED | No valid local target; GAMT deficiency is a false-positive fuzzy candidate. |
| [26](IEMBASE-0026-AHCY_deficiency-2026-07-07.md) | AHCY-related S-adenosylhomocysteine hydrolase deficiency | UNMAPPED | No valid local target; CESD is a false-positive fuzzy candidate. |
| [27](IEMBASE-0027-CBS_deficiency-2026-07-07.md) | CBS-related cystathionine beta-synthase deficiency | MAPPED | Correct homocystinuria mapping; high concordance, with IEMbase adding selected diagnostic markers. |
| [28](IEMBASE-0028-Cystathionine_gamma_lyase_deficiency-2026-07-07.md) | CTH-related cystathionine gamma-lyase deficiency | UNMAPPED | No valid local target; homocystinuria is a misleading pathway-neighbor candidate. |
| [29](IEMBASE-0029-Isolated_sulfite_oxidase_deficiency-2026-07-07.md) | SUOX-related isolated sulfite oxidase deficiency | UNMAPPED | No valid local target; SCO1-related COX deficiency is a false-positive fuzzy candidate. |
| [30](IEMBASE-0030-cblG_Methionine_synthase_deficiency-2026-07-07.md) | MTR-related methionine synthase deficiency | MAPPED | Correct cblG subtype mapping; DisMech covers the umbrella but lacks some cblG-specific labs/imaging. |
| [31](IEMBASE-0031-cblE_Methionine_synthase_reductase_deficiency-2026-07-07.md) | MTRR-related methionine synthase reductase deficiency, cblE | MAPPED | Correct cblE subtype mapping; DisMech covers the umbrella but lacks some cblE-specific labs/imaging. |
| [32](IEMBASE-0032-Nonketotic_hyperglycinemia_GLDC_deficiency-2026-07-07.md) | GLDC-related nonketotic hyperglycinemia | MAPPED | Correct NKH mapping; high concordance, with IEMbase richer for specific EEG and MRI subfeatures. |

## Batch 4

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [33](IEMBASE-0033-PHGDH_3-phosphoglycerate_dehydrogenase_deficiency-2026-07-07.md) | PHGDH-related 3-phosphoglycerate dehydrogenase deficiency | UNMAPPED | No valid local target; missing serine-biosynthesis disorder, not a NKH or PHGDH-cancer-metabolism match. |
| [34](IEMBASE-0034-PSPH_phosphoserine_phosphatase_deficiency-2026-07-07.md) | PSPH-related phosphoserine phosphatase deficiency | UNMAPPED | No valid local target; PDH phosphatase deficiency is a lexical false-positive candidate. |
| [35](IEMBASE-0035-PSAT1_phosphoserine_aminotransferase_deficiency-2026-07-07.md) | PSAT1-related phosphoserine aminotransferase deficiency | UNMAPPED | No valid local target; ornithine aminotransferase deficiency is a false-positive aminotransferase candidate. |
| [36](IEMBASE-0036-GABA_transaminase_deficiency-2026-07-07.md) | ABAT-related GABA transaminase deficiency | UNMAPPED | No valid local target; GEFS+ and SSADH are GABA-related but mechanistically distinct. |
| [37](IEMBASE-0037-Succinic_semialdehyde_dehydrogenase_deficiency-2026-07-07.md) | ALDH5A1-related succinic semialdehyde dehydrogenase deficiency | MAPPED | Correct SSADH mapping; high concordance, with IEMbase adding granular EEG/MRI detail and DisMech adding vigabatrin cautions. |
| [38](IEMBASE-0038-P5CDH_hyperprolinemia_type_2-2026-07-07.md) | ALDH4A1-related pyrroline-5-carboxylate dehydrogenase deficiency | UNMAPPED | No valid local target; PDH deficiency and ALDH18A1 P5CS deficiency are false-positive neighbors. |
| [39](IEMBASE-0039-Iminoglycinuria-2026-07-07.md) | SLC36A2/SLC6A20/SLC6A19-related iminoglycinuria | UNMAPPED | No valid local target; not Hartnup disease despite partial SLC6A19 overlap. |
| [40](IEMBASE-0040-Hyperprolinemia_type_I_PRODH_deficiency-2026-07-07.md) | PRODH-related proline dehydrogenase deficiency | UNMAPPED | No valid local target; benign hyperprolinemia type I should not map to 22q11.2 deletion syndrome. |
| [41](IEMBASE-0041-Glutamine_synthetase_deficiency-2026-07-07.md) | GLUL-related glutamine synthetase deficiency | UNMAPPED | No valid local target; LIAS deficiency is a false-positive synthetase/encephalopathy candidate. |
| [42](IEMBASE-0042-ALDH18A1_SPG9A_P5CS_deficiency-2026-07-07.md) | ALDH18A1-related pyrroline-5-carboxylate synthetase deficiency, SPG9A | AMBIGUOUS | Resolve to `ALDH18A1_De_Barsy_Spectrum.yaml#SPG9A`; parent spectrum remains context. |

## Batch 5

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [43](IEMBASE-0043-AASS_hyperlysinemia_saccharopinuria-2026-07-07.md) | AASS-related alpha-aminoadipic semialdehyde synthase deficiency | UNMAPPED | No valid local target; primary AASS hyperlysinemia/saccharopinuria is not SSADH deficiency or NADK2-related DECR deficiency. |
| [45](IEMBASE-0045-HAL_histidinemia-2026-07-07.md) | HAL-related histidine ammonia-lyase deficiency | UNMAPPED | No valid local target; HMGCL deficiency is a false-positive aciduria/ketone neighbor. |
| [46](IEMBASE-0046-UROC1_urocanic_aciduria-2026-07-07.md) | UROC1-related urocanase deficiency | UNMAPPED | No valid local target; urocanic aciduria should not map to UMPS hereditary orotic aciduria. |
| [47](IEMBASE-0047-FTCD_formiminoglutamic_aciduria-2026-07-07.md) | FTCD-related formimidoyltransferase cyclodeaminase deficiency | UNMAPPED | No valid local target; FIGLU/formiminoglutamic aciduria should not map to hereditary orotic aciduria. |
| [48](IEMBASE-0048-Cystinuria_type_A-2026-07-07.md) | SLC3A1-related cystinuria type A | MAPPED | Correct cystinuria mapping; prefer `Cystinuria.yaml#Cystinuria type A` if subtype anchors are supported. |
| [49](IEMBASE-0049-Dicarboxylic_aminoaciduria-2026-07-07.md) | SLC1A1-related dicarboxylic aminoaciduria | UNMAPPED | No valid local target; distinct from Hartnup neutral aminoaciduria and cystinuria dibasic/cystine transport disease. |
| [50](IEMBASE-0050-Hartnup_disorder-2026-07-07.md) | SLC6A19-related Hartnup disorder | MAPPED | Correct Hartnup mapping; high concordance, with DisMech richer for mechanism, biomarkers, and management. |
| [51](IEMBASE-0051-Lysinuric_protein_intolerance-2026-07-07.md) | SLC7A7-related lysinuric protein intolerance | UNMAPPED | No valid local target; high-priority future curation, and not Hartnup or cystinuria. |
| [52](IEMBASE-0052-Prolidase_deficiency-2026-07-07.md) | PEPD-related prolidase deficiency | UNMAPPED | No valid local target; future standalone PEPD/iminodipeptiduria curation would be clinically rich. |
| [53](IEMBASE-0053-Carnosine_dipeptidase_1_deficiency-2026-07-07.md) | CNDP1-related carnosine dipeptidase 1 deficiency | UNMAPPED | No valid local target; benign/minimal biochemical carnosinemia and homocarnosinosis record. |

## Batch 6

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [55](IEMBASE-0055-BCKDHA_MSUD_type_1A-2026-07-07.md) | BCKDHA-related branched-chain ketoacid dehydrogenase E1-alpha deficiency | UNMAPPED | False negative; resolve to `Maple_Syrup_Urine_Disease.yaml#Type IA` when subtype anchors are supported. |
| [56](IEMBASE-0056-Isovaleric_acidemia-2026-07-07.md) | IVD-related isovaleryl-CoA dehydrogenase deficiency | MAPPED | Correct IVA mapping; high concordance, with IEMbase adding granular lab, MRI, and cytopenia detail. |
| [57](IEMBASE-0057-MCCC1_3-methylcrotonyl-CoA_carboxylase_deficiency-2026-07-07.md) | MCCC1-related 3-methylcrotonyl-CoA carboxylase 1 deficiency | CANDIDATE | Accept candidate as correct file-level mapping to `3-Methylcrotonyl-CoA_Carboxylase_Deficiency.yaml`; local file covers MCCC1/MCCC2 jointly. |
| [58](IEMBASE-0058-AUH_3-methylglutaconic_aciduria_type_I-2026-07-07.md) | AUH-related 3-methylglutaconyl-CoA hydratase deficiency | UNMAPPED | No valid local target; GA1/GCDH is a false-positive fuzzy neighbor for AUH/MGA1. |
| [59](IEMBASE-0059-Barth_syndrome-2026-07-07.md) | TAZ-related Barth syndrome | MAPPED | Correct Barth syndrome mapping; high concordance, with IEMbase adding selected facial, oral-ulcer, sepsis, and clot/stroke detail. |
| [60](IEMBASE-0060-OPA3_Costeff_syndrome-2026-07-07.md) | OPA3-related methylglutaconic aciduria type 3 | UNMAPPED | No valid local target; GA1/GCDH is a false-positive fuzzy neighbor for OPA3/Costeff syndrome. |
| [62](IEMBASE-0062-HMGCL_deficiency-2026-07-07.md) | HMGCL-related 3-hydroxy-3-methylglutaryl-CoA lyase deficiency | MAPPED | Correct HMGCLD mapping; high concordance, with IEMbase adding C6DC, enzyme-assay, and crisis-imaging detail. |
| [63](IEMBASE-0063-ACADSB_2-methylbutyryl-CoA_dehydrogenase_deficiency-2026-07-07.md) | ACADSB-related 2-methylbutyryl-CoA dehydrogenase deficiency | MAPPED | Correct SBCADD mapping; high concordance, with explicit C5-isomer distinction from IVA. |
| [64](IEMBASE-0064-HSD10_mitochondrial_disease-2026-07-07.md) | HSD17B10-related 17-beta-hydroxysteroid dehydrogenase type 10 deficiency | UNMAPPED | False negative; local `HSD10_Mitochondrial_Disease.yaml` is the correct target despite low fuzzy score. |
| [66](IEMBASE-0066-HIBCH_deficiency-2026-07-07.md) | HIBCH-related 3-hydroxyisobutyryl-CoA hydrolase deficiency | MAPPED | Correct HIBCH mapping; high concordance, with IEMbase adding fibroblast assay and granular valine-pathway markers. |

## Batch 7

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [67](IEMBASE-0067-HIBADH_3-hydroxyisobutyrate_dehydrogenase_deficiency-2026-07-07.md) | HIBADH-related 3-hydroxyisobutyrate dehydrogenase deficiency | CANDIDATE | False positive to SSADH deficiency; local standalone HIBADH/3-hydroxyisobutyric aciduria target is missing. |
| [68](IEMBASE-0068-Propionic_acidemia_PCCA-2026-07-07.md) | PCCA-related Propionic acidemia | MAPPED | Correct propionic acidemia mapping; high concordance, with PCCA covered inside the PCCA/PCCB disease entry. |
| [69](IEMBASE-0069-MMUT_methylmalonic_aciduria-2026-07-07.md) | MMUT-related Methylmalonic aciduria due to methylmalonyl-CoA mutase deficiency | MAPPED | Correct MMA mapping; high concordance, with MMUT mut0/mut- coverage inside the isolated MMA entry. |
| [70](IEMBASE-0070-Hereditary_folate_malabsorption_SLC46A1-2026-07-07.md) | SLC46A1-related Proton-coupled folate transporter deficiency | UNMAPPED | No valid local target; primary carnitine deficiency is a false-positive transporter/treatability neighbor. |
| [71](IEMBASE-0071-FOLR1_cerebral_folate_deficiency-2026-07-07.md) | FOLR1-related Folate receptor alpha deficiency | UNMAPPED | No valid local target; PDH deficiency and secondary DHPR cerebral folate deficiency are not primary FOLR1 disease. |
| [72](IEMBASE-0072-MTHFR_deficiency-2026-07-07.md) | MTHFR-related 5,10-methylenetetrahydrofolate reductase deficiency | UNMAPPED | False negative; local MTHFR subtype/branch coverage exists under methionine-cycle disorder and homocystinuria entries. |
| [73](IEMBASE-0073-DHFR_deficiency-2026-07-07.md) | DHFR-related Dihydrofolate reductase deficiency | UNMAPPED | No valid local target; DHPR/QDPR deficiency and antimicrobial DHFR modules are false-positive folate/acronym neighbors. |
| [75](IEMBASE-0075-ALDH7A1_pyridoxine_dependent_epilepsy-2026-07-07.md) | ALDH7A1-related Alpha-amino adipic semialdehyde dehydrogenase deficiency | UNMAPPED | No valid local target; SSADH deficiency is a false-positive semialdehyde dehydrogenase neighbor. |
| [76](IEMBASE-0076-PNPO_deficiency-2026-07-07.md) | PNPO-related Pyridoxamine 5-phosphate oxidase deficiency | UNMAPPED | No valid local target; COA3-related COX deficiency is a false-positive mitochondrial/deficiency neighbor. |
| [77](IEMBASE-0077-MOCS1_molybdenum_cofactor_deficiency_A-2026-07-07.md) | MOCS1-related Molybdenum cofactor deficiency A | UNMAPPED | No valid local target; Fanconi anemia FA-A is a false-positive complementation-group acronym collision. |

## Batch 8

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [78](IEMBASE-0078-MOCS2_molybdopterin_synthase_deficiency-2026-07-07.md) | MOCS2-related Molybdopterin synthase deficiency | UNMAPPED | No valid local target; PTPS/tetrahydrobiopterin deficiency is a false-positive pterin-neighbor candidate. |
| [79](IEMBASE-0079-GPHN_molybdenum_cofactor_deficiency_C-2026-07-07.md) | GPHN-related Molybdenum cofactor deficiency C | UNMAPPED | No valid MoCo-C target; local GPHN hyperekplexia content is a gene collision, not molybdenum cofactor disease. |
| [80](IEMBASE-0080-CBLIF_intrinsic_factor_deficiency-2026-07-07.md) | CBLIF-related Intrinsic factor deficiency | MAPPED | Correct intrinsic factor deficiency mapping; high concordance, with DisMech stronger for mechanism and treatment rationale. |
| [82](IEMBASE-0082-CUBN_Imerslund_Grasbeck_syndrome-2026-07-07.md) | CUBN-related Cubilin deficiency | UNMAPPED | No valid Imerslund-Grasbeck target; hereditary orotic aciduria is a false-positive megaloblastic-anemia neighbor. |
| [83](IEMBASE-0083-AMN_Imerslund_Grasbeck_syndrome-2026-07-07.md) | AMN-related Amnionless deficiency | UNMAPPED | No valid Imerslund-Grasbeck target; hereditary orotic aciduria is a false-positive megaloblastic-anemia neighbor. |
| [84](IEMBASE-0084-TCN1_haptocorrin_deficiency-2026-07-07.md) | TCN1-related Haptocorrin deficiency | UNMAPPED | No valid TCN1/haptocorrin target; PDH E3-binding protein deficiency is a false positive, and disease-entry scope needs review. |
| [85](IEMBASE-0085-TCN2_transcobalamin_II_deficiency-2026-07-07.md) | TCN2-related Transcobalamin 2 deficiency | MAPPED | Correct TCN2 subtype mapping; high concordance, with IEMbase adding chronic diarrhea, apathy, and cyanocobalamin detail. |
| [86](IEMBASE-0086-MMAA_cblA_methylmalonic_aciduria-2026-07-07.md) | MMAA-related Methylmalonic aciduria, cblA type | MAPPED | Correct cblA subtype mapping; use methylmalonic acidemia as secondary phenotype/treatment context. |
| [87](IEMBASE-0087-MMAB_cblB_methylmalonic_aciduria-2026-07-07.md) | MMAB-related Methylmalonic aciduria, cblB type | MAPPED | Correct cblB subtype mapping; use methylmalonic acidemia as secondary phenotype/treatment context. |
| [88](IEMBASE-0088-MMADHC_cblD_MMA-2026-07-07.md) | MMADHC-related Methylmalonic aciduria, cblDv2 type | UNMAPPED | False negative; resolve to the cobalamin umbrella's cblD subtype, with optional future cblD-v2 subtype split. |

## Batch 9

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [89](IEMBASE-0089-MMADHC_cblD_HC-2026-07-07.md) | MMADHC-related Homocystinuria, cblDv1 type | UNMAPPED | False negative; resolve to the cobalamin umbrella's cblD subtype, with optional future cblD-HC subtype split. |
| [90](IEMBASE-0090-MMACHC_cblC_methylmalonic_aciduria_homocystinuria-2026-07-07.md) | MMACHC-related Methylmalonic aciduria and homocystinuria, cblC type | MAPPED | Mapped to the cobalamin umbrella, but the standalone cblC entry is the better canonical target. |
| [91](IEMBASE-0091-LMBRD1_cblF_methylmalonic_aciduria_homocystinuria-2026-07-07.md) | LMBRD1-relasted Methylmalonic aciduria and homocystinuria, cblF type | MAPPED | Correct cblF subtype mapping; high concordance, with IEMbase adding cblF-specific lab-compartment detail. |
| [92](IEMBASE-0092-CD320_transcobalamin_receptor_defect-2026-07-07.md) | CD320-related Transcobalamin receptor defect | UNMAPPED | No valid local target; methylmalonic acidemia is a false-positive fuzzy candidate and the cobalamin umbrella lacks CD320. |
| [93](IEMBASE-0093-BTD_biotinidase_deficiency-2026-07-07.md) | BTD-related Biotinidase deficiency | MAPPED | Correct biotinidase deficiency mapping; high concordance, with IEMbase adding selected oral and mitral-valve clinical rows. |
| [94](IEMBASE-0094-HLCS_holocarboxylase_synthetase_deficiency-2026-07-07.md) | HLCS-related Holocarboxylase synthetase deficiency | MAPPED | Correct HLCS mapping; high concordance, with IEMbase adding ataxia and mitral valvulitis as phenotype review targets. |
| [95](IEMBASE-0095-SLC19A2_thiamine_transporter_1_deficiency-2026-07-07.md) | SLC19A2-related Thiamine transporter 1 deficiency | UNMAPPED | No valid local TRMA/Rogers syndrome target; SLC19A2 appears only as secondary monogenic-diabetes context. |
| [96](IEMBASE-0096-AGXT_primary_hyperoxaluria_type_1-2026-07-07.md) | AGXT-related Alanine-glyoxylate aminotransferase deficiency (peroxisomal) | UNMAPPED | False negative; resolve to `Primary_Hyperoxaluria_Type_1.yaml`, not the ornithine aminotransferase false-positive candidate. |
| [97](IEMBASE-0097-GRHPR_primary_hyperoxaluria_type_2-2026-07-07.md) | GRHPR-related Glyoxylate reductase/hydroxypyruvate reductase deficiency | UNMAPPED | False negative; resolve to `Primary_Hyperoxaluria_Type_2.yaml`, not the pyruvate dehydrogenase false-positive candidate. |
| [99](IEMBASE-0099-TH_tyrosine_hydroxylase_deficiency-2026-07-07.md) | TH-related Tyrosine hydroxylase deficiency | AMBIGUOUS | Resolve to `Autosomal_Recessive_Dopa_Responsive_Dystonia.yaml`; catecholamine synthesis and DRD umbrellas are secondary context. |

## Batch 10

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [100](IEMBASE-0100-DDC_aromatic_L-amino_acid_decarboxylase_deficiency-2026-07-07.md) | DDC-related Aromatic L-amino acid decarboxylase deficiency | AMBIGUOUS | Standalone AADC deficiency is canonical; catecholamine-synthesis umbrella subtype is secondary context. |
| [101](IEMBASE-0101-DBH_dopamine_beta_hydroxylase_deficiency-2026-07-07.md) | DBH-related Dopamine beta-hydroxylase deficiency | UNMAPPED | No valid local target; congenital adrenal hyperplasia 11B-OHD is a beta-hydroxylase lexical false positive. |
| [102](IEMBASE-0102-MAOA_monoamine_oxidase_A_deficiency-2026-07-07.md) | MAOA-related Monoamine oxidase A deficiency | UNMAPPED | No valid local target; needs future MAOA/monoamine catabolism scope, not catecholamine synthesis or chronic granulomatous disease. |
| [103](IEMBASE-0103-SLC6A3_dopamine_transporter_deficiency-2026-07-07.md) | SLC6A3-related Dopamine transporter deficiency | MAPPED | Correct infantile parkinsonism-dystonia mapping; high concordance, with DisMech richer for mechanism and treatment caveats. |
| [104](IEMBASE-0104-GAMT_guanidinoacetate_methyltransferase_deficiency-2026-07-07.md) | GAMT-related Guanidinoacetate methyltransferase deficiency | MAPPED | Correct GAMT mapping; high concordance, with IEMbase adding specimen-compartment detail and osteoporosis as a review target. |
| [105](IEMBASE-0105-GATM_AGAT_deficiency-2026-07-07.md) | GATM-related Arginine:glycine amidinotransferase deficiency | MAPPED | Correct AGAT mapping; high concordance, with IEMbase adding urinary creatine/creatinine ratio and compartment-specific GAA rows. |
| [106](IEMBASE-0106-SLC6A8_creatine_transporter_deficiency-2026-07-07.md) | SLC6A8-related Creatine transporter deficiency | CANDIDATE | Generated AGAT candidate is false; correct target is `Creatine_Transporter_Deficiency.yaml`. |
| [107](IEMBASE-0107-FECH_erythropoietic_protoporphyria-2026-07-07.md) | FECH-related Ferrochelatase deficiency | MAPPED | Correct current target is inherited porphyria's EPP subtype; IEMbase adds FECH-specific iron/ferritin and microcytosis detail. |
| [108](IEMBASE-0108-ALAS2_X-linked_protoporphyria-2026-07-07.md) | ALAS2-related Erythroid 5-aminolevulinate synthase superactivity | UNMAPPED | False negative to inherited porphyria EPP/X-linked protoporphyria branch; future XLP split may be warranted. |
| [109](IEMBASE-0109-PPOX_variegate_porphyria-2026-07-07.md) | PPOX-related Protoporphyrinogen oxidase deficiency | UNMAPPED | False negative; resolve to inherited porphyria's variegate porphyria subtype, with future standalone VP curation possible. |

## Batch 11

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [110](IEMBASE-0110-ALAS2_X-linked_sideroblastic_anemia-2026-07-07.md) | ALAS2-related Erythroid 5-aminolevulinate synthase deficiency | UNMAPPED | True gap; do not conflate ALAS2 deficiency/X-linked sideroblastic anemia with ALAS2 superactivity/X-linked protoporphyria. |
| [111](IEMBASE-0111-UROS_congenital_erythropoietic_porphyria-2026-07-07.md) | UROS-related Uroporphyrinogen III synthase deficiency | MAPPED | Correct CEP subtype mapping; DisMech stronger for mechanism and complications, IEMbase adds type I porphyrin isomers and dental/urine signs. |
| [112](IEMBASE-0112-HMBS_acute_intermittent_porphyria-2026-07-07.md) | HMBS-related Porphobilinogen deaminase deficiency | MAPPED | Correct standalone AIP mapping; high concordance, with IEMbase adding renal, hepatic, cancer-risk, and broader neuropsychiatric review targets. |
| [113](IEMBASE-0113-CPOX_hereditary_coproporphyria-2026-07-07.md) | CPOX-related Coproporphyrinogen oxidase deficiency | MAPPED | Correct HCP subtype mapping; IEMbase adds HCP-specific stool coproporphyrin III and attack-detail granularity. |
| [114](IEMBASE-0114-UROD_porphyria_cutanea_tarda-2026-07-07.md) | UROD-related Hepatic uroporphyrinogen decarboxylase deficiency | UNMAPPED | False negative to UROD-related PCT/HEP subtypes, but the IEMbase label spans multiple UROD-related categories. |
| [115](IEMBASE-0115-ALAD_porphyria-2026-07-07.md) | ALAD-related Delta-aminolevulinate dehydratase deficiency | MAPPED | Correct standalone ADP mapping; high biochemical concordance, with IEMbase adding autonomic/renal/severe-attack details. |
| [116](IEMBASE-0116-STAR_lipoid_congenital_adrenal_hyperplasia-2026-07-07.md) | STAR-related Steroidogenic acute regulatory protein deficiency | UNMAPPED | False negative to `Congenital_Adrenal_Hyperplasia.yaml#Lipoid CAH`; needs STAR-specific biochemical and 46,XY undervirilization detail. |
| [117](IEMBASE-0117-CYP17A1_17-alpha_hydroxylase_deficiency-2026-07-07.md) | CYP17A1-related 17-alpha-Hydroxylase deficiency | MAPPED | Correct `17A-OHD` subtype mapping; IEMbase adds steroid/mineralocorticoid precursor profile granularity. |
| [118](IEMBASE-0118-HSD3B2_3-beta_HSD_deficiency-2026-07-07.md) | HSD3B2-related 3-beta-Hydroxysteroid dehydrogenase deficiency | MAPPED | Correct `3B-HSD` subtype mapping, but local subtype-specific mechanism/biochemical coverage is thin. |
| [119](IEMBASE-0119-CYP21A2_21-hydroxylase_deficiency-2026-07-07.md) | CYP21A2-related 21-Hydroxylase deficiency | MAPPED | Correct CAH/21-OHD mapping with strong local coverage; IEMbase adds granular ACTH/renin/electrolyte/androgen biomarkers. |

## Batch 12

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [120](IEMBASE-0120-CYP11B1_11-beta_hydroxylase_deficiency-2026-07-07.md) | CYP11B1-related 11-beta-Hydroxylase type 1 deficiency | MAPPED | Correct CAH mapping, with subtype resolution to `Congenital_Adrenal_Hyperplasia.yaml#11B-OHD`; IEMbase adds CYP11B1 steroid/electrolyte detail. |
| [122](IEMBASE-0122-CYP11B1_familial_hyperaldosteronism_type_I-2026-07-07.md) | CYP11B1-related 11-beta-Hydroxylase superactivity | MAPPED | Correct standalone familial hyperaldosteronism type I mapping; high concordance for aldosterone, 18-oxocortisol, hypokalemia, and dexamethasone suppression. |
| [123](IEMBASE-0123-HSD11B2_apparent_mineralocorticoid_excess-2026-07-07.md) | HSD11B2-related 11-beta-Hydroxysteroid dehydrogenase 2 deficiency | CANDIDATE | False-positive HSD17B3 DSD candidate; HSD11B2 apparent mineralocorticoid excess is a true local disease gap. |
| [124](IEMBASE-0124-H6PD_cortisone_reductase_deficiency-2026-07-07.md) | H6PD-related Hexose-6-phosphate dehydrogenase deficiency | MAPPED | Correct cortisone reductase deficiency mapping, specifically the H6PD/apparent CRD subtype; IEMbase adds THF/THE-ratio and ACTH/androgen detail. |
| [125](IEMBASE-0125-CYP17A1_17-20_lyase_deficiency-2026-07-07.md) | CYP17A1-related 17,20-Lyase deficiency | UNMAPPED | Partial false negative to the local CYP17A1 CAH branch, but isolated 17,20-lyase deficiency should remain distinct from combined 17A-OHD coverage. |
| [126](IEMBASE-0126-HSD17B3_17-beta_HSD_deficiency-2026-07-07.md) | HSD17B3-related 17-beta-Hydroxysteroid dehydrogenase deficiency | MAPPED | Correct 46,XY HSD17B3 DSD mapping; DisMech is clinically richer and IEMbase adds explicit gonadotropin elevation. |
| [127](IEMBASE-0127-SRD5A2_5-alpha_reductase_2_deficiency-2026-07-07.md) | SRD5A2-related Steroid 5-alpha-reductase type 2 deficiency | CANDIDATE | Accept generated candidate as correct SRD5A2 DSD mapping; IEMbase adds urinary 5-alpha/5-beta metabolite-ratio detail. |
| [128](IEMBASE-0128-CYP19A1_aromatase_deficiency-2026-07-07.md) | CYP19A1-related Aromatase deficiency | MAPPED | Correct aromatase deficiency mapping; DisMech is richer for estrogen deficiency, androgen excess, bone, metabolic, and treatment coverage. |
| [129](IEMBASE-0129-AR_androgen_insensitivity_syndrome-2026-07-07.md) | AR-related Androgen receptor deficiency | MAPPED | Correct current CAIS target, with a broader AIS label-scope caveat; IEMbase adds normal DHT as a useful differentiator. |
| [130](IEMBASE-0130-ESR1_estrogen_resistance-2026-07-07.md) | ESR1-related Estrogen receptor deficiency | UNMAPPED | True local disease gap; do not map estrogen resistance to aromatase deficiency, ESR1 cancer contexts, PMDD, or osteoporosis-risk content. |

## Batch 13

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [131](IEMBASE-0131-PGR_progesterone_receptor_deficiency-2026-07-07.md) | PGR-related Progesterone receptor deficiency | UNMAPPED | True local gap; PGR mentions in tumors/endometriosis are signaling context, not monogenic progesterone receptor deficiency. |
| [132](IEMBASE-0132-NR3C1_glucocorticoid_receptor_deficiency-2026-07-07.md) | NR3C1-related Glucocorticoid receptor deficiency | UNMAPPED | True local gap; do not map glucocorticoid resistance to familial hyperaldosteronism or CSCR glucocorticoid-risk context. |
| [133](IEMBASE-0133-NR3C2_mineralocorticoid_receptor_deficiency-2026-07-07.md) | NR3C2-related Mineralocorticoid receptor deficiency | UNMAPPED | True local gap for pseudohypoaldosteronism type 1; high renin/aldosterone with salt wasting is not familial hyperaldosteronism. |
| [134](IEMBASE-0134-BCAT2_branched_chain_aminotransferase_2_deficiency-2026-07-07.md) | BCAT2-related Branched-chain aminotransferase 2 deficiency | UNMAPPED | True local gap; MSUD is pathway context only and ornithine aminotransferase deficiency is a false lexical candidate. |
| [135](IEMBASE-0135-ACAD8_isobutyryl-CoA_dehydrogenase_deficiency-2026-07-07.md) | ACAD8-related Isobutyryl-CoA dehydrogenase deficiency | MAPPED | Correct IBDD mapping with strong local coverage; IEMbase reinforces C4 acylcarnitine, isobutyrylglycine, free carnitine, asymptomatic course, anemia, and cardiomyopathy. |
| [136](IEMBASE-0136-ALDH6A1_methylmalonate_semialdehyde_dehydrogenase_deficiency-2026-07-07.md) | ALDH6A1-related Methylmalonate semialdehyde dehydrogenase deficiency | UNMAPPED | True local gap; SSADH/ALDH5A1 is a false semialdehyde-dehydrogenase neighbor and HIBCH is only valine-pathway context. |
| [137](IEMBASE-0137-LTC4S_leukotriene_C4_synthase_deficiency-2026-07-07.md) | LTC4S-related Leukotriene C4 synthase deficiency | UNMAPPED | True local gap; generated HMG-CoA synthase neighbor is a synthase lexical false positive, not leukotriene biosynthesis disease. |
| [139](IEMBASE-0139-DPEP1_dipeptidase_deficiency-2026-07-07.md) | DPEP1-related Dipeptidase deficiency | UNMAPPED | True local gap for cystinylglycinuria; do not map to cystinuria or other cystine-transporter disease. |
| [140](IEMBASE-0140-ADSL_adenylosuccinate_lyase_deficiency-2026-07-07.md) | ADSL-related Adenylosuccinate lyase deficiency | MAPPED | Correct ADSL mapping with strong local coverage; IEMbase adds specimen-specific SAICA riboside/succinyladenosine detail and cerebellar hypoplasia wording to review. |
| [141](IEMBASE-0141-ATIC_AICAR_transformylase_IMP_cyclohydrolase_deficiency-2026-07-07.md) | ATIC-related AICAR transformylase-IMP cyclohydrolase deficiency | UNMAPPED | True local gap; ADSL is purine-pathway context only, and the catecholamine-synthesis candidate is false. |

## Batch 14

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [142](IEMBASE-0142-ADA_adenosine_deaminase_deficiency-2026-07-07.md) | ADA-related Adenosine deaminase deficiency | MAPPED | Correct ADA-SCID subtype mapping under severe combined immunodeficiency; IEMbase adds skeletal and compartment-specific biomarker detail. |
| [143](IEMBASE-0143-DGUOK_mitochondrial_deoxyguanosine_kinase_deficiency-2026-07-07.md) | DGUOK-related Mitochondrial deoxyguanosine kinase deficiency | CANDIDATE | False-positive TWNK/MTDPS7 candidate; no valid local DGUOK/MTDPS3 target exists. |
| [144](IEMBASE-0144-AMPD1_myoadenylate_deaminase_deficiency-2026-07-07.md) | AMPD1-related Myoadenylate deaminase deficiency | UNMAPPED | True local gap; ADA deficiency is a false purine-pathway neighbor. |
| [145](IEMBASE-0145-HPRT1_HGPRT_deficiency-2026-07-07.md) | HPRT1-related Hypoxanthine guanine phosphoribosyltransferase deficiency | MAPPED | Correct Lesch-Nyhan/HPRT1 mapping; IEMbase adds granular hypoxanthine, xanthine, and AICA riboside biomarker leads. |
| [146](IEMBASE-0146-APRT_adenine_phosphoribosyltransferase_deficiency-2026-07-07.md) | APRT-related Adenine phosphoribosyl transferase deficiency | MAPPED | Correct APRT deficiency mapping with high concordance for enzyme defect, 2,8-DHA, urolithiasis, and renal injury. |
| [147](IEMBASE-0147-PRPS1_phosphoribosyl_pyrophosphate_synthetase_deficiency-2026-07-07.md) | PRPS1-related Phosphoribosyl pyrophosphate synthetase 1 deficiency | MAPPED | Correct Arts syndrome leaf mapping, with `PRPS1_Deficiency_Spectrum.yaml` as broader context for the CMTX5/DFN continuum. |
| [149](IEMBASE-0149-PNP_purine_nucleoside_phosphorylase_deficiency-2026-07-07.md) | PNP-related Purine nucleoside phosphorylase deficiency | UNMAPPED | True local gap; IKBKG/IMD33 is an immunodeficiency-label false positive. |
| [150](IEMBASE-0150-RRM2B_mitochondrial_DNA_depletion_syndrome_8-2026-07-07.md) | RRM2B-related Mitochondrial ribonucleotide reductase subunit 2 deficiency | UNMAPPED | Partial false negative: local RRM2B MNGIE-like subtype exists, but no canonical MTDPS8A/8B target. |
| [151](IEMBASE-0151-TPMT_thiopurine_S-methyltransferase_deficiency-2026-07-07.md) | TPMT-related Thiopurine S-methyltransferase deficiency | UNMAPPED | Unmapped scope-review item; pharmacogenetic thiopurine intolerance should not map to GAMT deficiency. |
| [152](IEMBASE-0152-UMPS_hereditary_orotic_aciduria-2026-07-07.md) | UMPS-related Uridine monophosphate synthase deficiency | MAPPED | Correct hereditary orotic aciduria mapping; IEMbase adds plasma orotic acid, smear terms, and renal-row review targets. |

## Batch 15

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [154](IEMBASE-0154-NT5C3A_pyrimidine_5_nucleotidase_I_deficiency-2026-07-07.md) | NT5C3A-related Pyrimidine-5'-nucleotidase I deficiency | UNMAPPED | True local gap; hereditary orotic aciduria is a UMPS false neighbor and lead poisoning is acquired mechanism context only. |
| [155](IEMBASE-0155-DHODH_Miller_syndrome-2026-07-07.md) | DHODH-related Dihydroorotate dehydrogenase deficiency | UNMAPPED | True local gap for Miller syndrome/POADS; pyruvate dehydrogenase deficiency is a broad metabolic false candidate. |
| [156](IEMBASE-0156-NT5C3A_pyrimidine_5_nucleotidase_superactivity-2026-07-07.md) | NT5C3A-related Pyrimidine 5'-nucleotidase superactivity | UNMAPPED | True local gap distinct from NT5C3A deficiency; hereditary orotic aciduria does not cover low PRPP/increased UMP hydrolase. |
| [157](IEMBASE-0157-TYMP_MNGIE-2026-07-07.md) | TYMP-related Thymidine phosphorylase deficiency | AMBIGUOUS | Resolve to standalone `Mitochondrial_Neurogastrointestinal_Encephalomyopathy.yaml`; CIPO mitochondrial subtype is secondary context. |
| [158](IEMBASE-0158-TK2_mitochondrial_DNA_depletion_syndrome_2-2026-07-07.md) | TK2-related Mitochondrial thymidine kinase 2 deficiency | CANDIDATE | False-positive MNGIE candidate; no valid local TK2/MTDPS2 target, and local TK2 SCA31 repeat context is unrelated. |
| [159](IEMBASE-0159-DPYD_dihydropyrimidine_dehydrogenase_deficiency-2026-07-07.md) | DPYD-related Dihydropyrimidine dehydrogenase deficiency | UNMAPPED | True local gap with pharmacogenetic overlap; chemotherapy-induced diarrhea covers DPYD toxicity risk, not DPYD deficiency. |
| [160](IEMBASE-0160-UPB1_beta_ureidopropionase_deficiency-2026-07-07.md) | UPB1-related Beta-Ureidopropionase deficiency | UNMAPPED | True local gap; beta-ketothiolase deficiency is an ACAT1 isoleucine/ketolysis false candidate. |
| [163](IEMBASE-0163-GCDH_glutaric_acidemia_type_1-2026-07-07.md) | GCDH-related Glutaryl-CoA dehydrogenase deficiency | MAPPED | Correct GA1 mapping; high concordance, with IEMbase adding glutaconic acid and several rare phenotype review targets. |
| [164](IEMBASE-0164-ASPA_Canavan_disease-2026-07-07.md) | ASPA-related Aspartoacylase deficiency | MAPPED | Correct Canavan mapping; high concordance, with IEMbase adding CSF/plasma NAA and specific MRI/posture review targets. |
| [165](IEMBASE-0165-L2HGDH_L_2_hydroxyglutaric_aciduria-2026-07-07.md) | L2HGDH-related L-2-Hydroxyglutarate dehydrogenase deficiency | MAPPED | Correct L2HGA mapping; high concordance, with IEMbase adding lysine, neonatal ammonia/lactate, CSF protein, and choreoathetosis leads. |

## Batch 16

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [166](IEMBASE-0166-D2HGDH_D_2_hydroxyglutaric_aciduria_type_I-2026-07-07.md) | D2HGDH-related D-2-Hydroxyglutarate dehydrogenase deficiency | MAPPED | Correct D-2-HGA mapping; high concordance for type I D2HGDH disease, with subtype-specific absence of cardiomyopathy noted. |
| [167](IEMBASE-0167-IDH2_D_2_hydroxyglutaric_aciduria_type_II-2026-07-07.md) | IDH2-related mitochondrial NADP+-dependent isocitrate dehydrogenase 2 superactivity | MAPPED | Correct D-2-HGA mapping; high concordance for type II IDH2 disease, including D-2-HG accumulation and cardiomyopathy. |
| [170](IEMBASE-0170-SARDH_sarcosinemia-2026-07-07.md) | SARDH-related sarcosine dehydrogenase deficiency | UNMAPPED | True local gap; isovaleric acidemia is a false pathway-neighbor candidate. |
| [172](IEMBASE-0172-ETHE1_ethylmalonic_encephalopathy-2026-07-07.md) | ETHE1-related mitochondrial sulfur dioxygenase deficiency | UNMAPPED | True local gap; chronic traumatic encephalopathy is a lexical false candidate, not ethylmalonic encephalopathy. |
| [173](IEMBASE-0173-OGDH_2_oxoglutaric_aciduria-2026-07-07.md) | OGDH-related alpha-ketoglutarate dehydrogenase deficiency | UNMAPPED | True local gap; D-2-HGA is an alpha-ketoglutarate pathway-neighbor false candidate. |
| [174](IEMBASE-0174-FH_fumarase_deficiency-2026-07-07.md) | FH-related fumarate hydratase deficiency | MAPPED | Generated mapping to familial hyperaldosteronism type I is false via `FH1`; local fumarase deficiency target is missing. |
| [175](IEMBASE-0175-OXCT1_SCOT_deficiency-2026-07-07.md) | OXCT1-related succinyl-CoA:3-oxoacid CoA transferase deficiency | UNMAPPED | True local gap; lipoyl transferase 1 deficiency is not a SCOT/ketolysis target. |
| [176](IEMBASE-0176-HMGCS2_HMG_CoA_synthase_deficiency-2026-07-07.md) | HMGCS2-related 3-hydroxy-3-methylglutaryl-CoA synthase deficiency | MAPPED | Correct HMGCS2 mapping; high concordance, with IEMbase adding crotonylglycine and differential acylcarnitine details. |
| [177](IEMBASE-0177-MLYCD_malonic_aciduria-2026-07-07.md) | MLYCD-related malonyl-CoA decarboxylase deficiency | MAPPED | Generated mapping to migraine with aura is false via `MA`; local MLYCD/malonic aciduria target is missing. |
| [179](IEMBASE-0179-HSD3B7_bile_acid_synthesis_defect_type_1-2026-07-07.md) | HSD3B7-related 3beta-hydroxy-Delta5-C27-steroid dehydrogenase-isomerase deficiency | UNMAPPED | False negative; resolve to `Inborn_Disorder_of_Bile_Acid_Synthesis.yaml#BASD Type 1`. |

## Batch 17

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [180](IEMBASE-0180-AKR1D1_BASD_type_2-2026-07-07.md) | AKR1D1-related Delta4-3-oxosteroid-5beta-reductase deficiency | CANDIDATE | Accept candidate as correct BASD type 2 subtype; high concordance, with IEMbase adding granular allocholic/3-oxo bile acids and CDCA/UDCA treatment rows. |
| [181](IEMBASE-0181-CYP7B1_BASD_type_3-2026-07-07.md) | CYP7B1-related oxysterol 7alpha-hydroxylase deficiency | CANDIDATE | Accept candidate as correct BASD type 3 subtype; high concordance, with IEMbase adding 27-hydroxycholesterol, glucose/vitamin E, ocular, and MRI detail. |
| [182](IEMBASE-0182-CYP7A1_cholesterol_7alpha_hydroxylase_deficiency-2026-07-07.md) | CYP7A1-related cholesterol 7alpha-hydroxylase deficiency | CANDIDATE | False positive to BASD type 3; CYP7A1 adult dyslipidemia/gallstone disease is a true local gap. |
| [183](IEMBASE-0183-CYP27A1_cerebrotendinous_xanthomatosis-2026-07-07.md) | CYP27A1-related sterol 27-hydroxylase deficiency | MAPPED | Correct CTX mapping; high concordance, with IEMbase adding endocrine, cardiovascular, gallstone, and cholestane pentol glucuronide details. |
| [184](IEMBASE-0184-SLC27A5_bile_acid_CoA_ligase_deficiency-2026-07-07.md) | SLC27A5-related bile acid-CoA ligase deficiency | UNMAPPED | Partial local umbrella coverage, but no valid SLC27A5 subtype; BAAT conjugation defect candidate is related but not equivalent. |
| [185](IEMBASE-0185-ATP8B1_PFIC1-2026-07-07.md) | ATP8B1-related progressive familial intrahepatic cholestasis type 1 | UNMAPPED | True local gap; progressive familial heart block candidate is a lexical false positive. |
| [186](IEMBASE-0186-ABCB11_PFIC2-2026-07-07.md) | ABCB11-related progressive familial intrahepatic cholestasis type 2 | UNMAPPED | True local gap; progressive familial heart block candidate is a lexical false positive. |
| [187](IEMBASE-0187-BAAT_bile_acid_amidation_defect-2026-07-07.md) | BAAT-related bile acid-CoA:aminoacid N-acyltransferase deficiency | UNMAPPED | False negative; resolve to `Inborn_Disorder_of_Bile_Acid_Synthesis.yaml#Bile acid conjugation defect 1`. |
| [188](IEMBASE-0188-AMACR_BASD_type_4-2026-07-07.md) | AMACR-related alpha-methylacyl-CoA racemase deficiency | MAPPED | Correct BASD type 4 mapping; high concordance, with IEMbase adding granular bile acid/fatty acid analytes and neurologic/retinal details. |
| [189](IEMBASE-0189-TALDO1_transaldolase_deficiency-2026-07-07.md) | TALDO1-related transaldolase deficiency | MAPPED | Correct transaldolase deficiency mapping; high concordance, with IEMbase adding erythronic acid, respiratory-chain/ferritin/glucose, and genital/endocrine details. |

## Batch 18

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [190](IEMBASE-0190-RPIA_ribose_5_phosphate_isomerase_deficiency-2026-07-07.md) | RPIA-related ribose-5-phosphate isomerase deficiency | UNMAPPED | True local gap; G6PD deficiency is a pentose-phosphate pathway-neighbor false candidate. |
| [191](IEMBASE-0191-MVK_HIDS_mild_mevalonate_kinase_deficiency-2026-07-07.md) | MVK-related mevalonate kinase deficiency (mild) | MAPPED | Correct HIDS subtype mapping; high concordance, with DisMech much richer for inflammasome mechanism and IL-1-targeted treatment. |
| [192](IEMBASE-0192-DHCR7_Smith_Lemli_Opitz_syndrome-2026-07-07.md) | DHCR7-related Smith-Lemli-Opitz syndrome | MAPPED | Correct SLOS mapping; high concordance, with IEMbase adding 8-DHC, dental/digital-whorl/photosensitivity, and renal/GI/pulmonary detail. |
| [193](IEMBASE-0193-EBP_chondrodysplasia_punctata_2-2026-07-07.md) | EBP-related chondrodysplasia punctata 2 | UNMAPPED | True local gap; RCDP1 and tibial-metacarpal chondrodysplasia punctata are distinct from EBP/CDPX2. |
| [194](IEMBASE-0194-NSDHL_CHILD_syndrome-2026-07-07.md) | NSDHL-related CHILD syndrome | UNMAPPED | True local gap; congenital ichthyosis is only a partial skin-overlap false candidate. |
| [195](IEMBASE-0195-DHCR24_desmosterolosis-2026-07-07.md) | DHCR24-related desmosterolosis | UNMAPPED | True local gap; CAH 3B-HSD is a lexical false candidate driven by 3beta wording. |
| [196](IEMBASE-0196-SC5D_lathosterolosis-2026-07-07.md) | SC5D-related lathosterolosis | UNMAPPED | True local gap; CTX is a sterol/bile-acid pathway neighbor but not SC5D lathosterolosis. |
| [197](IEMBASE-0197-LBR_Greenberg_skeletal_dysplasia-2026-07-07.md) | LBR-related Greenberg skeletal dysplasia | UNMAPPED | True local gap; sepiapterin reductase deficiency is an unrelated false candidate. |
| [198](IEMBASE-0198-POR_cytochrome_P450_oxidoreductase_deficiency-2026-07-07.md) | POR-related cytochrome P450 oxidoreductase deficiency | MAPPED | Generated amniotic band syndrome mapping is false via ABS acronym; local HRS file is only partial Antley-Bixler/POR context. |
| [199](IEMBASE-0199-ATP7A_Menkes_disease-2026-07-07.md) | ATP7A-related Menkes disease | MAPPED | Correct Menkes mapping; high concordance, with IEMbase adding copper-compartment, hypothermia, cytopenia, ocular, and arterial-rupture details. |

## Batch 19

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [200](IEMBASE-0200-ATP7A_occipital_horn_syndrome-2026-07-07.md) | ATP7A-related occipital horn syndrome | MAPPED | Correct OHS subtype mapping under Menkes disease; high concordance, with IEMbase adding diarrhea, orthostatic hypotension, and urinary-infection leads. |
| [201](IEMBASE-0201-ATP7B_Wilson_disease-2026-07-07.md) | ATP7B-related Wilson disease | MAPPED | Correct Wilson disease mapping; high concordance, with IEMbase adding selected granular lab and clinical rows. |
| [202](IEMBASE-0202-SLC39A4_acrodermatitis_enteropathica-2026-07-07.md) | SLC39A4-related acrodermatitis enteropathica | UNMAPPED | True local gap; unrelated zinc-associated entries are not valid SLC39A4 disease targets. |
| [203](IEMBASE-0203-HFE_hereditary_hemochromatosis_type_1-2026-07-07.md) | HFE-related hereditary hemochromatosis type 1 | UNMAPPED | False negative; resolve to `Hemochromatosis.yaml#Type 1`. |
| [204](IEMBASE-0204-HJV_hemojuvelin_deficiency-2026-07-07.md) | HJV-related hemojuvelin deficiency | CANDIDATE | Accept candidate as correct hemochromatosis type 2A subtype coverage. |
| [205](IEMBASE-0205-NOGENE_neonatal_hemochromatosis-2026-07-07.md) | Neonatal hemochromatosis | UNMAPPED | True local gap; do not conflate congenital alloimmune neonatal liver disease with hereditary hemochromatosis. |
| [206](IEMBASE-0206-TF_hereditary_transferrin_deficiency-2026-07-07.md) | TF-related hereditary transferrin deficiency | UNMAPPED | True local gap; atransferrinemia is mechanistically distinct from hepcidin-deficient hemochromatosis. |
| [208](IEMBASE-0208-BCS1L_GRACILE_syndrome-2026-07-07.md) | BCS1L-related GRACILE syndrome | UNMAPPED | True local gap; CALFAN syndrome is a false-positive liver/neurodevelopmental neighbor. |
| [209](IEMBASE-0209-PANK2_pantothenate_kinase_2_deficiency-2026-07-07.md) | PANK2-related pantothenate kinase 2 deficiency | MAPPED | Correct PKAN mapping; high concordance, with IEMbase adding brain-iron, eye-movement, and spiculated-red-cell review leads. |
| [210](IEMBASE-0210-FMO3_trimethylaminuria-2026-07-07.md) | FMO3-related primary trimethylaminuria | UNMAPPED | True local gap; erythromelalgia is a lexical false positive and DMGDH deficiency is only a fish-odor differential. |

## Batch 20

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [211](IEMBASE-0211-DMGDH_dimethylglycine_dehydrogenase_deficiency-2026-07-07.md) | DMGDH-related dimethylglycine dehydrogenase deficiency | MAPPED | Correct DMGDH mapping; high concordance, with an OMIM cross-reference discrepancy noted for later metadata review. |
| [213](IEMBASE-0213-KCNJ11_ATP_sensitive_potassium_channel_deficiency-2026-07-07.md) | KCNJ11-related ATP-sensitive potassium channel pore-forming subunit deficiency | UNMAPPED | False negative; resolve to `Congenital_Isolated_Hyperinsulinism.yaml`, preferably KATP/HHF2 subtype coverage. |
| [214](IEMBASE-0214-GGT1_gamma_glutamyl_transpeptidase_deficiency-2026-07-07.md) | GGT1-related gamma-glutamyl transpeptidase deficiency | UNMAPPED | True local gap; LIPT1 deficiency is a mitochondrial lipoylation false candidate. |
| [215](IEMBASE-0215-OPLAH_5_oxoprolinase_deficiency-2026-07-07.md) | OPLAH-related 5-oxoprolinase deficiency | MAPPED | Correct OPLAH mapping; high concordance, with IEMbase adding renal colic and urolithiasis review leads. |
| [216](IEMBASE-0216-GCLC_gamma_glutamylcysteine_synthetase_deficiency-2026-07-07.md) | GCLC-related gamma-glutamylcysteine synthetase deficiency | UNMAPPED | True local gap; CPS1 deficiency is a synthetase-word false candidate. |
| [217](IEMBASE-0217-GSS_glutathione_synthetase_deficiency_mild-2026-07-07.md) | GSS-related glutathione synthetase deficiency, mild | UNMAPPED | True local gap; hereditary orotic aciduria is a lexical/metabolite-neighbor false candidate and OPLAH is differential context only. |
| [218](IEMBASE-0218-PC_pyruvate_carboxylase_deficiency-2026-07-07.md) | PC-related pyruvate carboxylase deficiency | UNMAPPED | False negative; resolve to `Pyruvate_Carboxylase_Deficiency_Disease.yaml`. |
| [220](IEMBASE-0220-PDHA1_PDH_E1_alpha_deficiency-2026-07-07.md) | PDHA1-related pyruvate dehydrogenase E1 alpha deficiency | MAPPED | Correct PDH mapping, with subtype resolution to `Pyruvate_Dehydrogenase_Deficiency.yaml#E1-alpha deficiency`. |
| [221](IEMBASE-0221-PDHB_PDH_E1_beta_deficiency-2026-07-07.md) | PDHB-related pyruvate dehydrogenase E1 beta deficiency | MAPPED | Correct PDH mapping, with subtype resolution to `Pyruvate_Dehydrogenase_Deficiency.yaml#E1-beta deficiency`. |
| [222](IEMBASE-0222-DLAT_PDH_E2_deficiency-2026-07-07.md) | DLAT-related dihydrolipoyl transacetylase deficiency | MAPPED | Correct subtype-level PDH E2 mapping with high concordance. |

## Batch 21

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [223](IEMBASE-0223-DLD_PDH_E3_deficiency-2026-07-07.md) | DLD-related dihydrolipoyl dehydrogenase deficiency | MAPPED | Correct subtype-level PDH E3 mapping with high concordance. |
| [224](IEMBASE-0224-PDHX_PDH_E3_binding_protein_deficiency-2026-07-07.md) | PDHX-related pyruvate dehydrogenase E3-binding protein deficiency | MAPPED | Correct subtype-level PDH E3-binding protein mapping with high concordance. |
| [225](IEMBASE-0225-PDP1_PDH_phosphatase_deficiency-2026-07-07.md) | PDP1-related pyruvate dehydrogenase phosphatase deficiency | MAPPED | Correct subtype-level PDH phosphatase mapping with high concordance. |
| [228](IEMBASE-0228-CPT1A_carnitine_palmitoyltransferase_1A_deficiency-2026-07-07.md) | CPT1A-related carnitine palmitoyltransferase 1A deficiency | CANDIDATE | Generated CPT II candidate is false; correct local target is `Carnitine_Palmitoyltransferase_1A_Deficiency.yaml`. |
| [229](IEMBASE-0229-SLC25A20_carnitine_acylcarnitine_translocase_deficiency-2026-07-07.md) | SLC25A20-related carnitine acylcarnitine translocase deficiency | MAPPED | Correct CACT mapping with high concordance, including severe cardiac and treatment overlap. |
| [230](IEMBASE-0230-CPT2_carnitine_palmitoyltransferase_2_deficiency-2026-07-07.md) | CPT2-related carnitine palmitoyltransferase 2 deficiency | CANDIDATE | Accept generated candidate as correct CPT II mapping with high concordance. |
| [231](IEMBASE-0231-ACADVL_VLCAD_deficiency-2026-07-07.md) | ACADVL-related very long-chain acyl-CoA dehydrogenase deficiency | MAPPED | Correct VLCAD mapping with high concordance; IEMbase adds C14:1 ratios and bezafibrate prompts. |
| [232](IEMBASE-0232-HADHA_trifunctional_protein_alpha_deficiency-2026-07-07.md) | HADHA-related trifunctional protein subunit alpha deficiency | UNMAPPED | False negative to local MTP/LCHAD coverage, but IEMbase label spans complete MTPD and isolated HADHA/LCHAD scopes. |
| [233](IEMBASE-0233-HADHB_long_chain_3_ketoacyl_CoA_thiolase_deficiency-2026-07-07.md) | HADHB-related isolated deficiency of long-chain 3-ketoacyl-CoA thiolase | UNMAPPED | Partial false negative to MTPD umbrella coverage; exact isolated HADHB/LKAT subtype remains a gap. |
| [234](IEMBASE-0234-ACADM_MCAD_deficiency-2026-07-07.md) | ACADM-related medium-chain acyl-CoA dehydrogenase deficiency | MAPPED | Correct MCAD mapping with high concordance and granular IEMbase biomarker detail. |

## Batch 22

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [235](IEMBASE-0235-ACADS_SCAD_deficiency-2026-07-07.md) | ACADS-related short-chain acyl CoA dehydrogenase deficiency | MAPPED | Generated coronary-artery-dissection mapping is false via SCAD acronym collision; correct local target is `SCAD_Deficiency.yaml`. |
| [236](IEMBASE-0236-HADH_SCHAD_hyperinsulinism-2026-07-07.md) | HADH-related short-chain 3-hydroxyacyl-CoA dehydrogenase deficiency | UNMAPPED | False negative to `Congenital_Isolated_Hyperinsulinism.yaml#SCHAD-HI` subtype coverage. |
| [237](IEMBASE-0237-ETFA_MADD_type_2A-2026-07-07.md) | ETFA-related electron transfer flavoprotein alpha subunit deficiency | CANDIDATE | Accept candidate as correct MADD file-level mapping; subtype is ETFA/MADD type 2A. |
| [239](IEMBASE-0239-ETFDH_MADD_type_2C-2026-07-07.md) | ETFDH-related multiple acyl-CoA dehydrogenase deficiency | MAPPED | Correct MADD mapping with high concordance, especially for ETFDH/riboflavin-responsive MADD context. |
| [241](IEMBASE-0241-IDUA_MPS_I_Hurler_Scheie_spectrum-2026-07-07.md) | IDUA-related alpha-iduronidase deficiency | MAPPED | Correct high-concordance MPS I mapping to `Hurler_syndrome.yaml`, with spectrum scope spanning Hurler-Scheie and Scheie noted. |
| [242](IEMBASE-0242-IDS_Hunter_syndrome-2026-07-07.md) | IDS-related iduronate 2-sulfatase deficiency | MAPPED | Correct Hunter syndrome/MPS II mapping with high concordance. |
| [243](IEMBASE-0243-SGSH_Sanfilippo_A-2026-07-07.md) | SGSH-related heparan N-sulfatase deficiency | MAPPED | Correct subtype-level Sanfilippo A/MPS IIIA mapping. |
| [244](IEMBASE-0244-NAGLU_Sanfilippo_B-2026-07-07.md) | NAGLU-related N-acetylglucosaminidase deficiency | MAPPED | Correct subtype-level Sanfilippo B/MPS IIIB mapping. |
| [245](IEMBASE-0245-HGSNAT_Sanfilippo_C-2026-07-07.md) | HGSNAT-related heparan-alpha-glucosaminide N-acetyltransferase deficiency | MAPPED | Correct subtype-level Sanfilippo C/MPS IIIC mapping, with RP73/attenuated retinal-label nuance noted. |
| [246](IEMBASE-0246-GNS_Sanfilippo_D-2026-07-07.md) | GNS-related N-acetylglucosamine 6-sulfatase deficiency | MAPPED | Correct subtype-level Sanfilippo D/MPS IIID mapping. |

## Batch 23

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [247](IEMBASE-0247-GALNS_Morquio_A-2026-07-07.md) | GALNS-related N-acetylgalactosamine 6-sulfatase deficiency | MAPPED | Correct subtype-level Morquio A/MPS IVA mapping with high concordance. |
| [248](IEMBASE-0248-GLB1_Morquio_B-2026-07-07.md) | GLB1-related beta-galactosidase 1 deficiency, Morquio B | UNMAPPED | False negative; resolve to `Morquio_syndrome.yaml#Type B` with high concordance. |
| [249](IEMBASE-0249-ARSB_Maroteaux_Lamy_syndrome-2026-07-07.md) | ARSB-related N-acetylgalactosamine 4-sulfatase deficiency | MAPPED | Correct Maroteaux-Lamy/MPS VI mapping with high concordance. |
| [250](IEMBASE-0250-GUSB_Sly_syndrome-2026-07-07.md) | GUSB-related beta-glucuronidase deficiency | MAPPED | Correct Sly syndrome/MPS VII mapping with high concordance and treatment-row agreement. |
| [251](IEMBASE-0251-HYAL1_MPS_IX-2026-07-07.md) | HYAL1-related hyaluronidase deficiency | MAPPED | Correct MPS IX/HYAL1 mapping; IEMbase reinforces hyaluronidase, hyaluronic acid, and normal total-GAG rows. |
| [252](IEMBASE-0252-PDSS1_primary_CoQ10_deficiency-2026-07-07.md) | PDSS1-related prenyl diphosphate synthase subunit 1 deficiency | MAPPED | Correct PDSS1 primary CoQ10 subtype mapping, with IEMbase adding granular renal, vascular, skin, optic, and neuropathy detail. |
| [253](IEMBASE-0253-PDSS2_primary_CoQ10_deficiency-2026-07-07.md) | PDSS2-related prenyl diphosphate synthase subunit 2 deficiency | MAPPED | Correct PDSS2 primary CoQ10 subtype mapping with high concordance. |
| [254](IEMBASE-0254-COQ2_primary_CoQ10_deficiency-2026-07-07.md) | COQ2-related coenzyme Q2 polyprenyltranferase deficiency | MAPPED | Correct COQ2 primary CoQ10 subtype mapping with high concordance and IEMbase-only retinal/stroke-like prompts. |
| [255](IEMBASE-0255-COQ9_primary_CoQ10_deficiency-2026-07-07.md) | COQ9-related coenzyme 9 deficiency | MAPPED | Correct COQ9 primary CoQ10 subtype mapping; IEMbase adds human clinical and biomarker detail plus an alternate-label typo to review. |
| [256](IEMBASE-0256-COQ8A_ubiquinone_deficiency_ataxia-2026-07-07.md) | COQ8A-related coenzyme Q8A (ADCK3) deficiency | MAPPED | Correct dedicated COQ8A ubiquinone-deficiency ataxia mapping; the primary CoQ10 umbrella subtype remains secondary context. |

## Batch 24

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [257](IEMBASE-0257-APTX_AOA1-2026-07-07.md) | APTX-related aprataxin deficiency | MAPPED | Correct AOA1 subtype mapping, but IEMbase is sparse and its serum-albumin direction needs review. |
| [258](IEMBASE-0258-AGA_aspartylglucosaminuria-2026-07-07.md) | AGA-related aspartylglucosaminidase deficiency | MAPPED | Correct aspartylglucosaminuria mapping; transplant treatment row needs local lack-of-benefit caveat. |
| [259](IEMBASE-0259-FUCA1_fucosidosis-2026-07-07.md) | FUCA1-related alpha-L-fucosidase deficiency | MAPPED | Correct fucosidosis mapping with high concordance. |
| [260](IEMBASE-0260-MAN2B1_alpha_mannosidosis-2026-07-07.md) | MAN2B1-related alpha-mannosidase B deficiency | MAPPED | Correct alpha-mannosidosis mapping with high concordance. |
| [261](IEMBASE-0261-MANBA_beta_mannosidosis-2026-07-07.md) | MANBA-related beta-mannosidase deficiency | MAPPED | Correct beta-mannosidosis mapping; IEMbase adds granular neurologic, skeletal, ocular, and cellular prompts. |
| [262](IEMBASE-0262-NAGA_Schindler_disease_type_I-2026-07-07.md) | Alpha-N-acetylgalactosaminidase deficiency, Schindler disease type I | MAPPED | Generated type 3 target is wrong; resolve to `Schindler_Disease.yaml`. |
| [263](IEMBASE-0263-NAGA_Kanzaki_disease-2026-07-07.md) | NAGA-related alpha-N-acetylgalactosaminidase deficiency, Kanzaki disease | MAPPED | Correct Kanzaki disease/type II mapping with high concordance. |
| [264](IEMBASE-0264-NAGA_deficiency_type_3-2026-07-07.md) | Alpha-N-acetylgalactosaminidase deficiency, Schindler disease type III | MAPPED | Correct `NAGA_Deficiency_Type_3.yaml` mapping with high concordance. |
| [265](IEMBASE-0265-NEU1_sialidosis_type_1-2026-07-07.md) | NEU1-related alpha-neuraminidase deficiency | MAPPED | Correct sialidosis type 1 mapping, with caution for IEMbase-only systemic rows that may reflect broader sialidosis spectrum. |
| [267](IEMBASE-0267-SLC17A5_infantile_free_sialic_acid_storage_disease-2026-07-07.md) | SLC17A5-related sialin deficiency, severe | AMBIGUOUS | Resolve to `Free_Sialic_Acid_Storage_Disease.yaml#Infantile Free Sialic Acid Storage Disease`; standalone Salla disease is secondary context. |

## Batch 25

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [268](IEMBASE-0268-DPYS_dihydropyrimidinase_deficiency-2026-07-07.md) | DPYS-related dihydropyrimidinase deficiency | UNMAPPED | True local gap; do not conflate with DPYD deficiency or other pyrimidine-metabolism neighbors. |
| [269](IEMBASE-0269-ACAT1_beta_ketothiolase_deficiency-2026-07-07.md) | ACAT1-related mitochondrial acetoacetyl-CoA thiolase deficiency | MAPPED | Correct beta-ketothiolase mapping with high concordance and granular IEMbase crisis-marker detail. |
| [270](IEMBASE-0270-ACAT2_cytosolic_acetoacetyl_CoA_thiolase_deficiency-2026-07-07.md) | ACAT2-related cytosolic acetoacetyl-CoA thiolase deficiency | UNMAPPED | Reject weak beta-ketothiolase candidate; ACAT2/cytosolic thiolase is distinct from ACAT1/T2 disease. |
| [272](IEMBASE-0272-PEX1_peroxin_1_deficiency-2026-07-07.md) | PEX1-related peroxin 1 deficiency | CANDIDATE | Accept candidate as correct file-level `Peroxisome_Biogenesis_Disorder.yaml` coverage, with PEX1-specific enrichment prompts. |
| [273](IEMBASE-0273-ACOX1_peroxisomal_acyl_CoA_oxidase_deficiency-2026-07-07.md) | ACOX1-related peroxisomal acyl-CoA oxidase deficiency | UNMAPPED | False negative; resolve to `Peroxisomal_Acyl-CoA_Oxidase_Deficiency.yaml`, while reviewing generic peroxisomal lab rows before import. |
| [274](IEMBASE-0274-HSD17B4_D_bifunctional_protein_deficiency-2026-07-07.md) | HSD17B4-related D-bifunctional protein deficiency | MAPPED | Correct DBP mapping with high concordance; IEMbase adds ocular, skeletal, renal, and portal-hypertension prompts. |
| [277](IEMBASE-0277-PEX7_RCDP1-2026-07-07.md) | PEX7-related RCDP type 1 | MAPPED | Correct RCDP1 mapping with high concordance; IEMbase adds cervical, infection, hearing, cardiac, and skin prompts. |
| [278](IEMBASE-0278-GNPAT_RCDP2-2026-07-07.md) | GNPAT-related RCDP type 2 | MAPPED | Correct RCDP2 subtype mapping; review IEMbase phytanic-acid directionality before import. |
| [279](IEMBASE-0279-AGPS_RCDP3-2026-07-07.md) | AGPS-related RCDP type 3 | MAPPED | Correct RCDP3 subtype mapping; review IEMbase phytanic-acid directionality before import. |
| [280](IEMBASE-0280-ABCD1_X_linked_adrenoleukodystrophy-2026-07-07.md) | ABCD1-related X-linked adrenoleukodystrophy and adrenomyeloneuropathy | UNMAPPED | False negative; resolve to `adrenoleukodystrophy.yaml` with high concordance. |

## Batch 26

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [281](IEMBASE-0281-PHYH_Refsum_disease-2026-07-07.md) | PHYH-related Phytanoyl-CoA hydroxylase deficiency | MAPPED | Correct Adult Refsum mapping; DisMech is stronger for treatment and mechanism, while IEMbase adds pristanic/pipecolic and craniofacial/renal review prompts. |
| [282](IEMBASE-0282-DNM1L_mitochondrial_peroxisomal_fission_deficiency-2026-07-07.md) | DNM1L-related Dynamin-like protein 1 deficiency | UNMAPPED | True local gap; reject the weak PDH candidate because DNM1L mitochondrial-peroxisomal fission disease is mechanistically distinct. |
| [284](IEMBASE-0284-GLB1_GM1_gangliosidosis-2026-07-07.md) | GLB1-related Beta-galactosidase-1 deficiency, GM1 gangliosidosis | UNMAPPED | False negative to local GLB1 GM1 spectrum coverage; map across GM1 types 1, 2, and 3 rather than only the infantile file. |
| [285](IEMBASE-0285-HEXB_Sandhoff_disease-2026-07-07.md) | HEXB-related Beta-hexosaminidase subunit beta deficiency | UNMAPPED | False negative; resolve to `Sandhoff_Disease.yaml`, with IEMbase adding VEP, urinary incontinence, movement-disorder, LysoGM2, and oligosaccharide prompts. |
| [286](IEMBASE-0286-HEXA_Tay_Sachs_disease-2026-07-07.md) | HEXA-related Beta-hexosaminidase subunit alpha deficiency | MAPPED | Correct Tay-Sachs mapping; high concordance, with IEMbase adding LysoGM2/oligosaccharide prompts and hepatosplenomegaly needing caution. |
| [287](IEMBASE-0287-GM2A_GM2_activator_deficiency-2026-07-07.md) | GM2A-related GM2 activator protein deficiency | MAPPED | Correct AB variant mapping; IEMbase reinforces the preserved Hex A activity distinction and adds sparse spasticity/urinary/psychiatric prompts. |
| [288](IEMBASE-0288-GBA_Gaucher_disease-2026-07-07.md) | GBA-related Glucocerebrosidase deficiency | MAPPED | Correct Gaucher mapping with high concordance; IEMbase adds specific ERT/SRT agents and pulmonary, malignancy, hemophagocytosis, and cirrhosis prompts. |
| [289](IEMBASE-0289-GALC_Krabbe_disease-2026-07-07.md) | GALC-related Beta-galactosylceramidase deficiency | UNMAPPED | False negative; resolve to `Krabbe_Disease.yaml`, with IEMbase adding CSF protein, deafness, fever, and later-onset ataxia prompts. |
| [290](IEMBASE-0290-ARSA_metachromatic_leukodystrophy-2026-07-07.md) | ARSA-related Arylsulfatase A deficiency | MAPPED | Correct MLD mapping; IEMbase OTL-200 aligns with local atidarsagene autotemcel and adds psychiatric/gait/dysarthria/spasticity review prompts. |
| [291](IEMBASE-0291-PSAP_combined_saposin_deficiency-2026-07-07.md) | PSAP-related Combined saposin deficiency | MAPPED | Correct combined saposin deficiency mapping; note the cached IEMbase label has a source typo and treat hydrolase-assay rows as downstream cofactor-loss readouts. |

## Batch 27

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [292](IEMBASE-0292-PSAP_saposin_A_Krabbe_like_disorder-2026-07-07.md) | PSAP-related Krabbe disease-like disorder due to saposin A deficiency | MAPPED | Correct saposin A/Krabbe-like mapping; IEMbase adds sensory, fever, feeding, CSF-protein, and lysogalactosylceramide prompts. |
| [293](IEMBASE-0293-PSAP_saposin_B_MLD_like_disorder-2026-07-07.md) | PSAP-related Metachromatic leukodystrophy-like disorder due to saposin B deficiency | CANDIDATE | Reject saposin C candidate; local MLD file is partial phenotype context, but a saposin B/PSAP-specific target is still missing. |
| [294](IEMBASE-0294-PSAP_saposin_C_Gaucher_like_disorder-2026-07-07.md) | PSAP-related Gaucher disease-like disorder due to saposin C deficiency | MAPPED | Correct saposin C/Gaucher-like mapping; IEMbase reinforces normal beta-D-glucosidase with elevated glucosylsphingosine and chitotriosidase. |
| [296](IEMBASE-0296-GLA_Fabry_disease-2026-07-07.md) | GLA-related Alpha-galactosidase A deficiency | MAPPED | Correct Fabry mapping with high concordance; IEMbase adds agent-specific treatment rows and airway/pulmonary/malignancy/thyroid review prompts. |
| [297](IEMBASE-0297-ASAH1_Farber_disease-2026-07-07.md) | ASAH1-related Acid ceramidase deficiency, inflammatory phenotype | MAPPED | Correct Farber mapping with high concordance; IEMbase adds hepatosplenic, reflex, lung, lymph-node, CSF-protein, and C26-ceramide prompts. |
| [298](IEMBASE-0298-SMPD1_acid_sphingomyelinase_deficiency-2026-07-07.md) | SMPD1-related Acid sphingomyelinase deficiency | CANDIDATE | Generated type A candidate is valid but incomplete; split spectrum record across local Niemann-Pick type A and type B entries. |
| [299](IEMBASE-0299-GNPTAB_mucolipidosis_II-2026-07-07.md) | GNPTAB-related UDP-N-acetylglucosamine-1-phosphotransferase subunit alpha/beta deficiency | MAPPED | Correct mucolipidosis II mapping; IEMbase adds neuroimaging, otitis, hepatosplenic, and compartment-specific enzyme/GAG/oligosaccharide prompts. |
| [300](IEMBASE-0300-GNPTG_mucolipidosis_III_gamma-2026-07-07.md) | GNPTG-related UDP-N-acetylglucosamine-1-phosphotransferase subunit gamma deficiency | UNMAPPED | False negative; resolve to `GNPTG-Mucolipidosis.yaml`, with IEMbase adding serum/leukocyte assay and urinary substrate prompts. |
| [301](IEMBASE-0301-SUMF1_multiple_sulfatase_deficiency-2026-07-07.md) | SUMF1-related Formyl-glycine generating enzyme deficiency | AMBIGUOUS | Resolve generated subtype ambiguity to file-level `Multiple_Sulfatase_Deficiency.yaml`; IEMbase adds selected MRI, cardiopulmonary, gingival, speech, and gait prompts. |
| [302](IEMBASE-0302-LIPA_lysosomal_acid_lipase_deficiency-2026-07-07.md) | LIPA-related Lysosomal acid lipase deficiency | MAPPED | Generated CESD mapping is incomplete; split spectrum record across `Wolman_Disease.yaml` and `Cholesteryl_Ester_Storage_Disease.yaml`. |

## Batch 28

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [303](IEMBASE-0303-NPC1_Niemann_Pick_C1-2026-07-07.md) | NPC1-related Niemann-Pick disease type C1 | MAPPED | Correct NPC1 subtype mapping; local coverage is strong, with IEMbase adding chitotriosidase, cholestane-triol, filipin-test, hemophagocytosis, and rare liver-tumor review prompts. |
| [304](IEMBASE-0304-NPC2_Niemann_Pick_C2-2026-07-07.md) | NPC2-related Niemann-Pick disease type C2 | MAPPED | Correct NPC2 subtype mapping; local coverage is strong, with IEMbase adding diagnostic biomarker rows and no NPC2-specific HPbCD treatment signal. |
| [305](IEMBASE-0305-PPT1_NCL1-2026-07-07.md) | PPT1-related Palmitoyl-protein thioesterase 1 deficiency | MAPPED | Correct NCL1 mapping; local mechanism coverage is strong but lacks PPT1 enzyme assay and granular MRI/electrophysiology/retinal rows. |
| [306](IEMBASE-0306-TPP1_NCL2-2026-07-07.md) | TPP1-related Tripeptidyl-peptidase 1 deficiency | MAPPED | Correct NCL2 mapping; high concordance for phenotype and cerliponase alfa, with IEMbase adding TPP1 assay and granular imaging/electrophysiology prompts. |
| [307](IEMBASE-0307-CLN3_NCL3-2026-07-07.md) | CLN3-related Lysosomal transmembrane protein deficiency | MAPPED | Correct NCL3 mapping; DisMech covers core juvenile Batten disease while IEMbase adds psychiatric, movement, cardiac, cytologic, and electrophysiology review prompts. |
| [308](IEMBASE-0308-CLN6_Kufs_disease-2026-07-07.md) | CLN6-related Kufs disease | MAPPED | Correct adult NCL/Kufs mapping; local CLN6 adult coverage is strong, with IEMbase adding extrapyramidal, behavioral, and spasticity prompts. |
| [309](IEMBASE-0309-DNAJC5_Kufs_disease-2026-07-07.md) | DNAJC5-related Kufs disease | MAPPED | Correct adult NCL/Kufs mapping; DNAJC5 is covered genetically and mechanistically, but future gene-specific CLN4 subtype resolution could improve precision. |
| [310](IEMBASE-0310-CLN5_NCL5-2026-07-07.md) | CLN5-related Lysosomal protein deficiency | UNMAPPED | True missing standalone NCL5 target; broad NCL umbrella provides only partial shared context. |
| [311](IEMBASE-0311-CLN6_late_infantile_NCL-2026-07-07.md) | CLN6-related Lysosomal protein deficiency | UNMAPPED | True missing CLN6 late-infantile target; do not map to adult CLN6 Kufs disease despite shared gene. |
| [312](IEMBASE-0312-MFSD8_CLN7-2026-07-07.md) | MFSD8-related CLN7 Turkish variant | MAPPED | Correct NCL7 mapping with high concordance, including Milasen; IEMbase adds granular MRI, optic, retinal, speech, and electrophysiology prompts. |

## Batch 29

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [313](IEMBASE-0313-CLN8_NCL8-2026-07-07.md) | CLN8-related Lysosomal protein deficiency | UNMAPPED | True missing standalone NCL8/CLN8 target; broad NCL umbrella has CLN8 gene and shared phenotype context only. |
| [315](IEMBASE-0315-CTSD_NCL10-2026-07-07.md) | CTSD-related Cathepsin D deficiency | UNMAPPED | True missing standalone NCL10/CTSD target; broad NCL umbrella has CTSD context but lacks CTSD enzyme-assay and congenital phenotype detail. |
| [316](IEMBASE-0316-MMADHC_cblD_MMA_HC-2026-07-07.md) | MMADHC-related Methylmalonic aciduria and homocystinuria, cblD type | UNMAPPED | False negative; resolve to the cobalamin umbrella's cblD subtype, with combined cblD-MMA/HC biochemical detail as enrichment. |
| [317](IEMBASE-0317-MSMO1_sterol_C4_methyloxidase_deficiency-2026-07-07.md) | MSMO1-related Sterol C4-methyloxidase deficiency | UNMAPPED | True local gap; cerebrotendinous xanthomatosis is a false sterol-pathway neighbor. |
| [318](IEMBASE-0318-CYP51A1_lanosterol_demethylase_deficiency-2026-07-07.md) | CYP51A1-related Lanosterol demethylase deficiency | UNMAPPED | True local gap; COA3-related COX deficiency is a lexical false-positive candidate. |
| [319](IEMBASE-0319-CTSA_galactosialidosis-2026-07-07.md) | CTSA-related Cathepsin A deficiency | MAPPED | Correct galactosialidosis mapping; local coverage is strong but IEMbase adds enzyme, oligosaccharide, renal, cardiac, and cellular review prompts. |
| [320](IEMBASE-0320-SCARB2_AMRF-2026-07-07.md) | SCARB2-related Glucocerebrosidase receptor deficiency | UNMAPPED | True missing SCARB2/AMRF target; reject Gaucher disease despite glucocerebrosidase-adjacent terminology and preserve normal beta-D-glucosidase as differential detail. |
| [321](IEMBASE-0321-PMM2_CDG-2026-07-07.md) | PMM2-related Phosphomannomutase 2 deficiency (CDG) | UNMAPPED | True PMM2-CDG gap; other gene-specific CDG files are context only, not valid targets. |
| [322](IEMBASE-0322-MPI_CDG-2026-07-07.md) | MPI-related Phosphomannose isomerase deficiency (CDG) | UNMAPPED | True MPI-CDG gap with distinctive protein-losing enteropathy, hypoglycemia, liver, thrombosis, and coagulation-marker signals. |
| [323](IEMBASE-0323-ALG6_CDG-2026-07-07.md) | ALG6-related Glucosyltransferase 1 deficiency (CDG) | UNMAPPED | True ALG6-CDG gap; do not map to ALG12/ALG9 or other CDG entries based only on shared type I CDG features. |

## Batch 30

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [324](IEMBASE-0324-ALG3_CDG-2026-07-07.md) | ALG3-related Mannosyltransferase 6 deficiency (CDG) | CANDIDATE | Reject ALG12-CDG candidate; true ALG3-CDG gap with Man5GlcNAc2, hypoglycemia, and coagulation/protein biochemical prompts. |
| [325](IEMBASE-0325-ALG12_CDG-2026-07-07.md) | ALG12-related Mannosyltransferase 8 deficiency (CDG) | MAPPED | Correct ALG12-CDG mapping; IEMbase adds granular imaging, ocular/hearing, GI, endocrine, prenatal, and Man7 review prompts. |
| [326](IEMBASE-0326-ALG8_CDG-2026-07-07.md) | ALG8-related Glucosyltransferase 2 deficiency (CDG) | UNMAPPED | Reject ALG8-related ADPLD gene-collision candidate; true recessive ALG8-CDG gap. |
| [327](IEMBASE-0327-ALG2_CDG-2026-07-07.md) | ALG2-related Mannosyltransferase 2 deficiency (CDG) | CANDIDATE | Reject ALG12-CDG candidate; true ALG2-CDG gap, with local CMS glycosylation context only for the neuromuscular branch. |
| [328](IEMBASE-0328-DPAGT1_CDG-2026-07-07.md) | DPAGT1-related UDP-GlcNAc:Dol-P-GlcNac-P transferase deficiency (CDG) | UNMAPPED | Local CMS covers DPAGT1 neuromuscular context, but canonical multisystem DPAGT1-CDG remains a disease gap. |
| [329](IEMBASE-0329-ALG1_CDG-2026-07-07.md) | ALG1-related Mannosyltransferase 1 deficiency (CDG) | CANDIDATE | Reject ALG12-CDG candidate; true ALG1-CDG gap with early GlcNAc2 lipid-linked and renal/cardiac prompts. |
| [330](IEMBASE-0330-ALG9_CDG-2026-07-07.md) | ALG9-related Mannosyltransferase 7-9 deficiency (CDG) | MAPPED | Correct ALG9-CDG mapping with high concordance, including type I transferrin and Man6/Man8 lipid-linked biochemical signals. |
| [331](IEMBASE-0331-RFT1_CDG-2026-07-07.md) | RFT1-related Flippase of Man5GlcNAc2-PP-Dol deficiency (CDG) | UNMAPPED | Reject X-linked SCID candidate; true RFT1-CDG gap with Man5GlcNAc2, sensory, thrombotic, and coagulation prompts. |
| [332](IEMBASE-0332-MGAT2_CDG-2026-07-07.md) | MGAT2-related N-acetylglucosaminyltransferase 2 deficiency (CDG) | UNMAPPED | False negative; low-score MGAT2-CDG candidate is the correct local target, with IEMbase adding granular dysmorphism, GI, and coagulation prompts. |
| [333](IEMBASE-0333-MOGS_GCS1_CDG-2026-07-07.md) | GCS1-related Glucosidase 1 deficiency (CDG) | UNMAPPED | Reject Gaucher disease lexical candidate; true MOGS/GCS1-CDG gap with tetraglucoside, immunoglobulin, respiratory, and neurologic prompts. |

## Batch 31

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [334](IEMBASE-0334-TUSC3_CDG-2026-07-07.md) | TUSC3-related oligosaccharyltransferase subunit deficiency (CDG) | UNMAPPED | True TUSC3-CDG gap; reject GHIS/IGFALS candidate because short stature is not enough to map across mechanisms. |
| [335](IEMBASE-0335-SRD5A3_CDG-2026-07-07.md) | SRD5A3-related steroid 5-alpha-reductase 3 deficiency (CDG) | CANDIDATE | Reject SRD5A2 46,XY DSD candidate; true SRD5A3-CDG gap with ocular, skin, brain, dolichol, and coagulation prompts. |
| [336](IEMBASE-0336-DPM1_CDG-2026-07-07.md) | DPM1-related GDP-Man:Dol-P mannosyltransferase deficiency (CDG) | UNMAPPED | Dystroglycanopathy has partial DPM1 pathway context, but standalone DPM1-CDG remains a local disease gap. |
| [337](IEMBASE-0337-MPDU1_CDG-2026-07-07.md) | MPDU1-related Dol-P-Man utilization 1 deficiency (CDG) | MAPPED | Correct MPDU1-CDG mapping with high concordance; IEMbase adds growth-hormone, cerebral-atrophy, antithrombin, and Man5/Man9 prompts. |
| [338](IEMBASE-0338-B4GALT1_CDG-2026-07-07.md) | B4GALT1-related beta-1,4-galactosyltransferase 1 deficiency (CDG) | UNMAPPED | Reject GM1 gangliosidosis lexical candidate; true B4GALT1-CDG gap with hypogalactosylated transferrin and coagulation prompts. |
| [339](IEMBASE-0339-GNE_CDG-2026-07-07.md) | GNE-related UDP-GlcNAc epimerase-kinase deficiency (CDG) | UNMAPPED | Reject Galactosemia/epimerase candidate; true GNE myopathy/CDG gap with rimmed-vacuole and N-acetylmannosamine prompts. |
| [340](IEMBASE-0340-SLC35A1_CDG-2026-07-07.md) | SLC35A1-related CMP-sialic acid transporter deficiency (CDG) | UNMAPPED | Reject SLC35A2-CDG family-neighbor candidate; true SLC35A1-CDG gap with macrothrombocytopenia and platelet-sialylation prompts. |
| [341](IEMBASE-0341-SLC35C1_CDG-2026-07-07.md) | SLC35C1-related GDP-fucose transporter deficiency (CDG) | UNMAPPED | Reject SLC35A2 and fucosidosis neighbors; true SLC35C1-CDG/LAD-II gap with neutrophil-rolling and fucose-treatment prompts. |
| [342](IEMBASE-0342-DOLK_DK1_CDG-2026-07-07.md) | DOLK-related dolichol kinase deficiency (CDG) | UNMAPPED | False negative; resolve to `DK1-congenital_disorder_of_glycosylation.yaml`, with IEMbase adding digital-necrosis and delayed-puberty prompts. |
| [343](IEMBASE-0343-COG7_CDG-2026-07-07.md) | COG7-related conserved oligomeric Golgi complex subunit 7 deficiency (CDG) | MAPPED | Correct COG7-CDG mapping with high concordance; IEMbase adds renal/urinary, bilirubin/CK, and detailed glycan-fraction prompts. |

## Batch 32

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [344](IEMBASE-0344-COG1_CDG-2026-07-07.md) | COG1-related conserved oligomeric Golgi complex subunit 1 deficiency (CDG) | MAPPED | Correct COG1-CDG mapping with high concordance; IEMbase adds cardiomyopathy, hearing, hepatic/splenic, platelet, and glycan-fraction prompts. |
| [345](IEMBASE-0345-COG8_CDG-2026-07-07.md) | COG8-related conserved oligomeric Golgi complex subunit 8 deficiency (CDG) | CANDIDATE | Reject COG1-CDG fuzzy candidate; true COG8-CDG gap despite shared COG-complex/type II CDG biology. |
| [346](IEMBASE-0346-ATP6V0A2_CDG_cutis_laxa-2026-07-07.md) | ATP6V0A2-related cutis laxa type IIA (CDG) | UNMAPPED | True ATP6V0A2-CDG/cutis laxa gap; reject Peeling Skin Syndrome and preserve the source spelling variant ATP6VOA2. |
| [347](IEMBASE-0347-EXT1_multiple_cartilaginous_exostoses-2026-07-07.md) | EXT1-related exostosin 1 deficiency (CDG) | UNMAPPED | True EXT1 multiple cartilaginous exostoses gap; reject Multiple Synostoses Syndrome and treat chondrosarcoma as downstream context only. |
| [348](IEMBASE-0348-EXT2_multiple_cartilaginous_exostoses-2026-07-07.md) | EXT2-related exostosin 2 deficiency (CDG) | UNMAPPED | True EXT2 multiple cartilaginous exostoses gap; reject Multiple Synostoses Syndrome and verify sparse neurodevelopmental rows before import. |
| [349](IEMBASE-0349-B4GALT7_spEDS-2026-07-07.md) | B4GALT7-related beta-1,4-galactosyltransferase 7 deficiency (CDG) | UNMAPPED | False negative; resolve to the local spEDS-B4GALT7 subtype under spondylodysplastic Ehlers-Danlos syndrome. |
| [350](IEMBASE-0350-GALNT3_tumoral_calcinosis-2026-07-07.md) | GALNT3-related hyperphosphatemic familial tumoral calcinosis | UNMAPPED | True GALNT3 tumoral calcinosis gap; reject brain-calcification candidate and retain phosphate-lowering treatment prompts. |
| [351](IEMBASE-0351-SLC35D1_Schneckenbecken_dysplasia-2026-07-07.md) | SLC35D1-related UDP-glucuronic acid/UDP-GalNAc transporter deficiency (CDG) | MAPPED | Correct Schneckenbecken dysplasia mapping with high concordance; IEMbase adds CDG framing and normal sialotransferrins. |
| [352](IEMBASE-0352-POMT1_dystroglycanopathy-2026-07-07.md) | POMT1-related O-mannosyltransferase 1 deficiency (CDG) | UNMAPPED | False negative; resolve to the POMT1/MDDG1 context in `Dystroglycanopathy.yaml`. |
| [353](IEMBASE-0353-POMT2_dystroglycanopathy-2026-07-07.md) | POMT2-related O-mannosyltransferase 2 deficiency (CDG) | UNMAPPED | False negative; resolve to the POMT2/MDDG2 context in `Dystroglycanopathy.yaml`. |

## Batch 33

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [354](IEMBASE-0354-POMGNT1_dystroglycanopathy-2026-07-07.md) | POMGNT1-related O-Mannose beta-1,2-N-acetyglucosaminyltransferase deficiency (CDG) | UNMAPPED | False negative; resolve to the POMGNT1/MDDG3 context in `Dystroglycanopathy.yaml`. |
| [358](IEMBASE-0358-LFNG_spondylocostal_dysostosis-2026-07-07.md) | LFNG-rerlated O-Fucose-specific beta-1,3-N-acetylglucosaminyltransferase deficiency (CDG) | UNMAPPED | False negative; resolve to `Spondylocostal_Dysostosis.yaml` LFNG/SCDO3 context and preserve the source-label typo only as source metadata. |
| [359](IEMBASE-0359-B3GLCT_Peters_plus_syndrome-2026-07-07.md) | B3GALTL-related O-Fucose-specific beta-1,3-N-glucosyltransferase deficiency (CDG) | UNMAPPED | True B3GLCT/Peters plus syndrome gap; reject Gaucher disease and phenotype-only anterior-segment neighbors. |
| [360](IEMBASE-0360-ST3GAL5_GM3_synthase_deficiency-2026-07-07.md) | ST3GAL5-related Lactosylceramide alpha-2,3-sialyltransferase deficiency (CDG) | MAPPED | Correct GM3 synthase deficiency mapping with high concordance; review IEMbase ORPHA:370938 versus local ORPHA:370933. |
| [361](IEMBASE-0361-PIGM_GPI_deficiency-2026-07-07.md) | PIGM-related Phosphatidylinositolglycan, class M, deficiency (CDG) | UNMAPPED | True PIGM-CDG/GPI anchor deficiency gap; reject MHC class II deficiency and retain thrombosis/GPI-flow/sodium phenylbutyrate prompts. |
| [362](IEMBASE-0362-PRPS1_superactivity-2026-07-07.md) | PRPS1-related Phosphoribosyl pyrophosphate synthetase 1 superactivity | CANDIDATE | Accept the PRPS1 Superactivity candidate as the correct local target with high concordance. |
| [363](IEMBASE-0363-IMPDH1_retinopathy-2026-07-07.md) | IMPDH1-related Inosine-5'-monophosphate dehydrogenase deficiency | CANDIDATE | Reject GUCY2D retinopathy candidate; true IMPDH1 RP10/LCA11 gap despite shared retinal dystrophy phenotype. |
| [364](IEMBASE-0364-XDH_xanthinuria-2026-07-07.md) | XDH-related Xanthine oxidase deficiency | UNMAPPED | True XDH xanthinuria type I gap; reject chronic granulomatous disease and preserve xanthine/hypoxanthine/uric-acid prompts. |
| [367](IEMBASE-0367-LDLR_familial_hypercholesterolemia-2026-07-07.md) | LDLR-related Familial hypercholesterolemia heterozygous (LDLR) | UNMAPPED | False negative; resolve to `Familial_Hypercholesterolemia.yaml`, heterozygous FH/LDLR branch. |
| [368](IEMBASE-0368-APOB_familial_defective_apolipoprotein_B-2026-07-07.md) | APOB-related Familial defective apolipoprotein B | UNMAPPED | False negative; resolve to `Familial_Hypercholesterolemia.yaml`, APOB-LDLR binding-defect branch, and verify fibrates before import. |

## Batch 34

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [369](IEMBASE-0369-PCSK9_gain_of_function_FH-2026-07-07.md) | PCSK9-related Proprotein convertase superactivity | UNMAPPED | False negative; resolve to `Familial_Hypercholesterolemia.yaml`, PCSK9 gain-of-function branch. |
| [370](IEMBASE-0370-LDLRAP1_ARH-2026-07-07.md) | LDLRAP1-related Autosomal recessive hypercholesterolemia (ARH) | UNMAPPED | False negative; resolve to `Familial_Hypercholesterolemia.yaml`, LDLRAP1-related LDL uptake defect/autosomal recessive FH branch. |
| [371](IEMBASE-0371-MTTP_abetalipoproteinemia-2026-07-07.md) | MTTP-related Microsomal triglyceride transfer protein deficiency | MAPPED | Correct abetalipoproteinemia mapping with high concordance; IEMbase adds biopsy, prothrombin-ratio, HDL, and reflex wording prompts. |
| [372](IEMBASE-0372-APOB_hypobetalipoproteinemia-2026-07-07.md) | APOB-related Apolipoprotein B deficiency | MAPPED | Generated abetalipoproteinemia mapping is over-broad; APOB familial hypobetalipoproteinemia type 1 is a separate local gap. |
| [373](IEMBASE-0373-PCSK9_loss_of_function_low_LDL-2026-07-07.md) | PCSK9-related Proprotein convertase deficiency with low LDL | UNMAPPED | True local gap or scope-review item; do not map opposite-direction PCSK9 loss-of-function disease to FH gain-of-function coverage. |
| [374](IEMBASE-0374-ANGPTL3_combined_hypolipidemia-2026-07-07.md) | ANGPTL3-related Angiopoietin-like 3 deficiency | MAPPED | Generated abetalipoproteinemia mapping is a false positive; ANGPTL3 combined familial hypolipidemia is a separate local gap. |
| [375](IEMBASE-0375-CETP_deficiency-2026-07-07.md) | CETP-related Cholesteryl ester transfer protein deficiency | UNMAPPED | True CETP deficiency gap; reject cholesteryl ester storage disease lexical candidate. |
| [376](IEMBASE-0376-LIPC_hepatic_lipase_deficiency-2026-07-07.md) | LIPC-related Hepatic lipase deficiency | UNMAPPED | True LIPC hepatic lipase deficiency gap; reject hepatic veno-occlusive disease lexical candidate. |
| [377](IEMBASE-0377-SCARB1_deficiency-2026-07-07.md) | SCARB1-related Scavenger receptor B1 deficiency | UNMAPPED | True SCARB1/SR-BI deficiency gap; reject triple-negative breast cancer candidate. |
| [378](IEMBASE-0378-ABCA1_Tangier_disease-2026-07-07.md) | ABCA1-related Tangier disease | MAPPED | Correct Tangier disease mapping with high concordance; IEMbase adds concise orange tonsil, HDL, triglyceride, and ApoA-I prompts. |

## Batch 35

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [379](IEMBASE-0379-APOA1_deficiency-2026-07-07.md) | APOA1-related Apolipoprotein A-I deficiency | UNMAPPED | True APOA1 deficiency gap; do not reuse Tangier disease just because low HDL/ApoA-I vocabulary overlaps. |
| [380](IEMBASE-0380-LCAT_deficiency-2026-07-07.md) | LCAT-related Familial lecithin cholesterol acyl transferase deficiency | UNMAPPED | True LCAT deficiency gap; reject lipoyl transferase 1 as a lexical false-positive candidate. |
| [381](IEMBASE-0381-LPL_familial_chylomicronemia-2026-07-07.md) | LPL-related Lipoprotein lipase deficiency | UNMAPPED | False negative; resolve to `Familial_Chylomicronemia_Syndrome.yaml`, with LPL/familial hyperchylomicronemia as the relevant branch. |
| [382](IEMBASE-0382-CLN8_Northern_epilepsy-2026-07-07.md) | CLN8-related Northern epilepsy variant | UNMAPPED | True CLN8-EPMR subtype gap; broad NCL context is useful but not an exact Northern epilepsy target. |
| [383](IEMBASE-0383-ALG11_CDG-2026-07-07.md) | ALG11-related Mannosyltransferase 4-5 deficiency (CDG) | UNMAPPED | True ALG11-CDG gap; reject ALG12-CDG as a type I CDG family-neighbor candidate. |
| [384](IEMBASE-0384-MAGT1_CDG_XMEN-2026-07-07.md) | MAGT1-related Magnesium transporter 1 deficiency (CDG) | UNMAPPED | True MAGT1/XMEN-CDG gap; reject GSD I/GSD Ib and keep EBV-susceptibility mentions as differential context only. |
| [385](IEMBASE-0385-CHSY1_Temtamy_preaxial_brachydactyly-2026-07-07.md) | CHSY1-related Chondroitin sulfate synthase 1 deficiency (CDG) | MAPPED | Correct Temtamy preaxial brachydactyly mapping with high concordance; preserve the source spelling variant as source metadata. |
| [386](IEMBASE-0386-PIGY_GPI_deficiency-2026-07-07.md) | PIGY-related Phosphatidylinositolglycan, class V, deficiency (CDG) | UNMAPPED | True PIGY GPI-anchor deficiency gap; reject CHIME/PIGL as a pathway-neighbor candidate. |
| [387](IEMBASE-0387-DPM3_dystroglycanopathy-2026-07-07.md) | DPM3-related GDP-Man:Dol-P mannosyltransferase 3 deficiency (CDG) | UNMAPPED | False negative; resolve to `Dystroglycanopathy.yaml#DPM3-related dystroglycanopathy`, with CDG biochemical enrichment prompts. |
| [388](IEMBASE-0388-COG5_CDG-2026-07-07.md) | COG5-related Conserved oligomeric Golgi complex subunit 5 deficiency (CDG) | CANDIDATE | Reject COG1-CDG candidate; true COG5-CDG gap, with COG-complex/type II CDG context only. |

## Batch 36

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [389](IEMBASE-0389-COG6_CDG-2026-07-07.md) | COG6-related Component of COG complex 6 deficiency (CDG) | UNMAPPED | True COG6-CDG gap; reject COX14-related COX deficiency and use COG-complex/type II CDG files only as context. |
| [390](IEMBASE-0390-TRIP11_achondrogenesis_IA-2026-07-07.md) | TRIP11-related Achondrogenesis type IA (CDG) | UNMAPPED | True TRIP11/GMAP210-CDG gap; reject COL2A1 achondrogenesis type II despite lethal skeletal overlap. |
| [391](IEMBASE-0391-SEC23B_CDA_II-2026-07-07.md) | SEC23B-related Congenital dyserythropoietic anemia type 2 (CDG) | CANDIDATE | Accept candidate as correct subtype mapping to `Congenital_Dyserythropoietic_Anemia.yaml#CDA II`. |
| [392](IEMBASE-0392-SLC19A3_thiamine_transporter_2_deficiency-2026-07-07.md) | SLC19A3-related Thiamine transporter 2 deficiency | MAPPED | Correct biotin-thiamine-responsive basal ganglia disease mapping with high concordance. |
| [393](IEMBASE-0393-SLC25A19_thiamine_pyrophosphate_transporter_deficiency-2026-07-07.md) | SLC25A19-related Mitochondrial thiamine pyrophosphate transporter deficiency | UNMAPPED | True SLC25A19 gap; reject GSD I and keep SLC19A3/BTBGD only as thiamine/basal-ganglia context. |
| [395](IEMBASE-0395-ALDH18A1_cutis_laxa_P5CS-2026-07-07.md) | ALDH18A1-related Delta-1-pyrroline-5-carboxylate synthase deficiency, cutis laxa phenotype | MAPPED | Correct ALDH18A1/P5CS spectrum mapping; IEMbase adds ARCL3A-specific skeletal, ocular, vascular, and brain prompts. |
| [397](IEMBASE-0397-Pearson_syndrome-2026-07-07.md) | NOGENE-related Pearson Syndrome | UNMAPPED | False negative; resolve to `Pearson_Syndrome.yaml`, not pancreatic agenesis. |
| [398](IEMBASE-0398-Kearns-Sayre_syndrome-2026-07-07.md) | NOGENE-related Kearns Sayre Syndrome | UNMAPPED | False negative; resolve to `Kearns-Sayre_Syndrome.yaml`. |
| [402](IEMBASE-0402-PRICKLE3_LHON-2026-07-07.md) | PRICKLE3-related Leber Hereditary Optic Neuropathy, LHON | UNMAPPED | True PRICKLE3-LHON gap; reject congenital insensitivity to pain and do not substitute Leber congenital amaurosis files. |
| [406](IEMBASE-0406-MT-TT_tRNA_Thr_deficiency-2026-07-07.md) | MT-TT-related Mitochondrial tRNA(Thr) deficiency | UNMAPPED | True MT-TT/LIMM gap; reject reversible MT-TE infantile COX deficiency as a tRNA-neighbor candidate. |

## Batch 37

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [407](IEMBASE-0407-MT-TE_mitochondrial_myopathy_diabetes-2026-07-07.md) | MT-TE-related Mitochondrial Myopathy with Diabetes Mellitus | UNMAPPED | True MT-TE m.14709T>C diabetes-myopathy gap; reject reversible infantile MT-TE/COX deficiency despite shared gene. |
| [408](IEMBASE-0408-MT-TE_tRNA_Glu_reversible_COX_deficiency-2026-07-07.md) | MT-TE-related Mitochondrial tRNA(Glu) deficiency | UNMAPPED | False negative; resolve to `Reversible_Infantile_Cytochrome_c_Oxidase_Deficiency.yaml`. |
| [411](IEMBASE-0411-POLG_MTDPS4A_Alpers-2026-07-07.md) | POLG-related Mitochondrial DNA polymerase gamma catalytic subunit deficiency 4A | CANDIDATE | True POLG Alpers-Huttenlocher/MTDPS4A gap; reject MNGIE and use SANDO only as POLG-spectrum context. |
| [416](IEMBASE-0416-OPA1_childhood_optic_atrophy-2026-07-07.md) | OPA1-related Childhood-onset optic atrophy type 1 | UNMAPPED | Partial OPA1 context in DOA-plus file, but pure childhood/juvenile OPA1 optic atrophy remains an exact gap or lump/split decision. |
| [420](IEMBASE-0420-POLG_SANDO-2026-07-07.md) | POLG-related Spinocerebellar Ataxia with Epilepsy, included (SCAE, included) | MAPPED | Correct SANDO mapping with high concordance; review inheritance discordance before import. |
| [421](IEMBASE-0421-OPA1_optic_atrophy_deafness-2026-07-07.md) | OPA1-related Optic Atrophy 1 and Deafness | UNMAPPED | False negative; resolve to `Autosomal_Dominant_Optic_Atrophy_Plus.yaml`, with Behr/recessive subtype caveats. |
| [425](IEMBASE-0425-LRPPRC_Leigh_French_Canadian-2026-07-07.md) | LRPPRC-related Leigh Syndrome with French-Canadian Ethnicity | UNMAPPED | False negative; resolve to the French-Canadian LRPPRC subtype in `Leigh_Syndrome.yaml`. |
| [426](IEMBASE-0426-ISCU_hereditary_myopathy_lactic_acidosis-2026-07-07.md) | ISCU-related Hereditary Myopathy with Lactic Acidosis | UNMAPPED | True ISCU/HML Fe-S myopathy gap; reject CMT/HNPP neuropathy candidate. |
| [436](IEMBASE-0436-GFM1_COXPD1-2026-07-07.md) | GFM1-related Mitochondrial elongation factor G1 deficiency | UNMAPPED | True GFM1/COXPD1 mitoribosome/translation gap; reject mitochondrial trifunctional protein deficiency. |
| [437](IEMBASE-0437-MRPS16_COXPD2-2026-07-07.md) | MRPS16-related Mitochondrial ribosomal small subunit 16 deficiency | UNMAPPED | True MRPS16/COXPD2 neonatal combined-OXPHOS gap; reject HMG-CoA synthase deficiency. |

## Batch 38

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [438](IEMBASE-0438-ACAD9_complex_I_deficiency-2026-07-07.md) | ACAD9-related Acyl-CoA Dehydrogenase 9 deficiency | UNMAPPED | False negative; resolve to `ACAD9_Deficiency.yaml` and reject glutaric acidemia type 1. |
| [439](IEMBASE-0439-TSFM_COXPD3-2026-07-07.md) | TSFM-related Mitochondrial elongation factor Ts deficiency | UNMAPPED | True TSFM/COXPD3 local gap; reject beta-ketothiolase deficiency. |
| [440](IEMBASE-0440-TUFM_COXPD4-2026-07-07.md) | TUFM-related Mitochondrial elongation factor Tu deficiency | UNMAPPED | True TUFM/COXPD4 local gap; reject mitochondrial trifunctional protein deficiency. |
| [441](IEMBASE-0441-MRPS22_COXPD5-2026-07-07.md) | MRPS22-related Mitochondrial ribosomal small subunit 22 deficiency | UNMAPPED | True MRPS22/COXPD5 neonatal combined-OXPHOS gap; reject HMG-CoA synthase deficiency. |
| [442](IEMBASE-0442-AIFM1_COXPD6-2026-07-07.md) | AIFM1-related X-Linked Mitochondrial Myopathy | UNMAPPED | True AIFM1 COXPD6 mitochondrial myopathy gap; reject DFNX hearing loss as an exact mapping. |
| [443](IEMBASE-0443-C12ORF65_MTRFR_COXPD7-2026-07-07.md) | C12ORF65-related Mitochondrial release factor deficiency | UNMAPPED | True C12ORF65/MTRFR COXPD7/SPG55 gap; reject ALDH18A1 spastic-paraplegia neighbor. |
| [444](IEMBASE-0444-PUS1_MLASA1-2026-07-07.md) | PUS1-related Pseudouridine synthase 1 deficiency | MAPPED | Correct PUS1/MLASA1 mapping with high concordance; IEMbase adds mtDNA depletion and dysmorphic-feature prompts. |
| [445](IEMBASE-0445-TRMU_transient_infantile_liver_failure-2026-07-07.md) | TRMU-related tRNA 5-methylaminomethyl-2-thiouridylate-methyltransferase deficiency | UNMAPPED | Partial false negative/context case: local RIRCD captures TRMU/cysteine context, but dedicated TRMU transient infantile liver failure remains a gap. |
| [446](IEMBASE-0446-DARS2_LBSL-2026-07-07.md) | DARS2-related Mitochondrial aspartyl-tRNA synthetase deficiency | UNMAPPED | True DARS2/LBSL gap; reject HMG-CoA synthase deficiency and do not substitute EIF2B leukodystrophy. |
| [451](IEMBASE-0451-SDHA_complex_II_deficiency-2026-07-07.md) | SDHA-related Succinate dehydrogenase subunit A deficiency | UNMAPPED | True SDHA/complex II deficiency gap; reject pyruvate dehydrogenase E1-beta and keep Leigh syndrome as phenotype context only. |

## Batch 39

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [463](IEMBASE-0463-SLC25A3_mitochondrial_phosphate_carrier_deficiency-2026-07-07.md) | SLC25A3-related Mitochondrial phosphate carrier deficiency | UNMAPPED | True SLC25A3 mitochondrial phosphate carrier gap; reject HMG-CoA synthase deficiency. |
| [466](IEMBASE-0466-SLC25A38_sideroblastic_anemia_type_2-2026-07-07.md) | SLC25A38-related Mitochondrial glycine transporter deficiency | UNMAPPED | True SLC25A38 sideroblastic anemia type 2 gap; reject primary carnitine deficiency and do not substitute MLASA/Pearson context. |
| [467](IEMBASE-0467-TIMM8A_Mohr-Tranebjaerg_syndrome-2026-07-07.md) | TIMM8A-related Mohr-Tranebjaerg syndrome | UNMAPPED | True TIMM8A/Mohr-Tranebjaerg deafness-dystonia gap; ignore unrelated MTS acronym hits. |
| [468](IEMBASE-0468-UCP1_3_uncoupling_protein_deficiency-2026-07-07.md) | UCP1-3-related Uncoupling protein deficiency | UNMAPPED | True UCP1-3 uncoupling-protein gap or scope-review item; reject PDH E3-binding protein deficiency. |
| [471](IEMBASE-0471-MT-RNR1_aminoglycoside_induced_deafness-2026-07-07.md) | MT-RNR1-related Mitochondrial ribosomal RNA 12S deficiency | UNMAPPED | True MT-RNR1 aminoglycoside-induced deafness gap; reject mitochondrial trifunctional protein deficiency. |
| [473](IEMBASE-0473-GALT_classic_galactosemia-2026-07-07.md) | GALT-related Galactose-1-phosphate uridyltransferase deficiency (CDG) | MAPPED | Correct classic galactosemia/GALT mapping with high concordance; verify several extra urinary, imaging, and liver-tumor prompts before import. |
| [474](IEMBASE-0474-GALK1_galactokinase_deficiency-2026-07-07.md) | GALK1-related Galactokinase deficiency (CDG) | UNMAPPED | False negative; resolve to `Galactosemia.yaml#Galactokinase Deficiency`. |
| [475](IEMBASE-0475-GALE_epimerase_deficiency_galactosemia-2026-07-07.md) | GALE-related Galactose epimerase deficiency (CDG) | UNMAPPED | False negative; resolve to `Galactosemia.yaml#Epimerase Deficiency`. |
| [476](IEMBASE-0476-KHK_essential_fructosuria-2026-07-07.md) | KHK-related Hepatic fructokinase deficiency | UNMAPPED | True KHK essential fructosuria gap or low-priority scope-review item; reject essential thrombocythemia and do not map to ALDOB HFI. |
| [477](IEMBASE-0477-ALDOB_hereditary_fructose_intolerance-2026-07-07.md) | ALDOB-related Aldolase B deficiency (CDG) | MAPPED | Correct hereditary fructose intolerance mapping with high concordance; IEMbase adds glycan, coagulation, electrolyte, lipid, uric-acid, and urinary glycerol prompts. |

## Batch 40

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [478](IEMBASE-0478-LAMP2_Danon_disease-2026-07-07.md) | LAMP2-related Lysosome-associated membrane protein 2 deficiency | MAPPED | Correct Danon disease mapping with high concordance; IEMbase adds Pompe-differentiating normal alpha-glucosidase rows plus EEG/ocular/lymphocyte prompts. |
| [479](IEMBASE-0479-SLC5A2_familial_renal_glucosuria-2026-07-07.md) | SLC5A2-related Sodium-glucose cotransporter 2 deficiency | UNMAPPED | False negative; resolve to `Familial_Renal_Glucosuria.yaml#SLC5A2-Related`, reject GSD I, and preserve the inheritance discrepancy for review. |
| [480](IEMBASE-0480-SLC2A1_GLUT1_deficiency-2026-07-07.md) | SLC2A1-related Glucose transporter 1 deficiency | UNMAPPED | False negative; resolve to `GLUT1_Deficiency_Syndrome.yaml`, reject SLC35A2-CDG, and review triheptanoin/hemolytic-anemia additions. |
| [481](IEMBASE-0481-SLC2A2_Fanconi-Bickel_syndrome-2026-07-07.md) | SLC2A2-related Glucose transporter 2 deficiency | UNMAPPED | False negative; resolve to `Fanconi-Bickel_Syndrome.yaml`, reject SLC35A2-CDG, and review renal/hepatic complication enrichments. |
| [482](IEMBASE-0482-SLC5A1_glucose-galactose_malabsorption-2026-07-07.md) | SLC5A1-related Intestinal sodium-glucose cotransporter 1 deficiency | UNMAPPED | False negative; resolve to `Glucose-Galactose_Malabsorption.yaml` and reject GSD I as a carbohydrate-metabolism neighbor. |
| [483](IEMBASE-0483-FBP1_fructose-1_6-bisphosphatase_deficiency-2026-07-07.md) | FBP1-related Fructose-1,6-bisphosphatase deficiency | UNMAPPED | True FBP1 deficiency gap; reject hereditary fructose intolerance despite fructose/hypoglycemia overlap. |
| [484](IEMBASE-0484-G6PC_GSD_Ia-2026-07-07.md) | G6PC-related Glucose-6-phosphatase deficiency | MAPPED | Correct subtype mapping to `Glycogen_Storage_Disease_Type_I.yaml#GSD Ia (glucose-6-phosphatase deficiency)`. |
| [485](IEMBASE-0485-SLC37A4_GSD_Ib-2026-07-07.md) | SLC37A4-related Glucose-6-phosphate transporter deficiency (CDG) | CANDIDATE | Accept as covered by `Glycogen_Storage_Disease_Type_I.yaml#GSD Ib (glucose-6-phosphate transporter deficiency)` rather than only broad GSD I. |
| [486](IEMBASE-0486-GAA_Pompe_disease-2026-07-07.md) | GAA-related Alpha-glucosidase deficiency | MAPPED | Correct Pompe disease mapping with high concordance; IEMbase adds EEG, orthopnea, taurodontism, and compartment-specific enzyme-assay prompts. |
| [487](IEMBASE-0487-AGL_Cori-Forbes_GSD_III-2026-07-07.md) | AGL-related Amylo-1,6-glucosidase (debrancher) deficiency | UNMAPPED | False negative; resolve to `Cori_Forbes_Disease.yaml` and improve alias matching for GSD III / Cori-Forbes / limit dextrinosis. |

## Batch 41

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [488](IEMBASE-0488-GBE1_GSD_IV-2026-07-07.md) | GBE1-related Glycogen branching enzyme deficiency | MAPPED | Correct GSD IV mapping with high concordance; review compartment-specific enzyme testing, coagulation, diet wording, and ORPHA identifier differences before import. |
| [489](IEMBASE-0489-PYGM_McArdle_GSD_V-2026-07-07.md) | PYGM-related Muscle glycogen phosphorylase deficiency | CANDIDATE | Reject GSD I candidate; true PYGM/McArdle disease / GSD V gap, with exercise-test lactate, second wind, myoglobinuria, creatine, and sucrose prompts. |
| [490](IEMBASE-0490-PYGL_Hers_GSD_VI-2026-07-07.md) | PYGL-related Liver glycogen phosphorylase deficiency | CANDIDATE | Reject GSD I candidate; true PYGL/Hers disease / GSD VI gap, with normal lactate/uric acid and liver phosphorylase prompts. |
| [491](IEMBASE-0491-PFKM_Tarui_GSD_VII-2026-07-07.md) | PFKM-related Muscle phosphofructokinase deficiency | MAPPED | Correct Tarui disease / GSD VII mapping with high concordance; review gallstones, jaundice, second wind, and ammonia-profile wording before import. |
| [492](IEMBASE-0492-PHKA2_GSD_IXa-2026-07-07.md) | PHKA2-related Hepatic phosphorylase kinase alpha-2 subunit deficiency | CANDIDATE | Reject GSD I candidate; true X-linked PHKA2/GSD IXa gap, with liver phosphorylase kinase and normal lactate/uric acid prompts. |
| [493](IEMBASE-0493-PGAM2_GSD_X-2026-07-07.md) | PGAM2-related Muscle phosphoglycerate mutase deficiency | CANDIDATE | Reject GSD I candidate; true PGAM2/DiMauro disease / GSD X gap, with muscle phosphoglycerate mutase, CK, glycogen, and myoglobin prompts. |
| [494](IEMBASE-0494-SLC2A10_arterial_tortuosity_syndrome-2026-07-07.md) | SLC2A10-related L-Dehydroascorbate transporter deficiency | MAPPED | Correct arterial tortuosity syndrome mapping with high concordance; IEMbase adds arachnodactyly, facial stigmata, arterial hypertension, and joint-laxity prompts. |
| [496](IEMBASE-0496-GYG1_GSD_XV-2026-07-07.md) | GYG1-related Muscle glycogenin 1 deficiency | CANDIDATE | Accept as covered by `Glycogen_Storage_Disease_XV.yaml`; consider promoting GYG1/GSD XV aliases from candidate to exact. |
| [497](IEMBASE-0497-GYS2_GSD_0a-2026-07-07.md) | GYS2-related Hepatic glycogen synthase deficiency | CANDIDATE | Reject GSD I candidate; true GYS2/GSD 0a gap, with depleted liver glycogen, absent hepatomegaly, fasting avoidance, and protein-rich diet prompts. |
| [498](IEMBASE-0498-GYS1_GSD_0b-2026-07-07.md) | GYS1-related Muscle glycogen synthase deficiency | CANDIDATE | Reject GSD I candidate; true GYS1/GSD 0b gap, distinct from both GSD I and GYS1-overactivity Lafora disease context. |

## Batch 42

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [499](IEMBASE-0499-LDHA_GSD_XI-2026-07-07.md) | LDHA-related Lactate dehydrogenase A deficiency | CANDIDATE | Reject GSD I candidate; true LDHA/GSD XI gap with LDH activity, exercise-test lactate/ammonia, myoglobinuria, and pregnancy uterine-stiffness prompts. |
| [500](IEMBASE-0500-ALDOA_GSD_XII-2026-07-07.md) | ALDOA-related Aldolase A deficiency | CANDIDATE | Reject GSD I candidate; true ALDOA/GSD XII gap with aldolase activity, hemolytic anemia, bilirubin/reticulocyte, rhabdomyolysis, and dysmorphic-feature prompts. |
| [501](IEMBASE-0501-ENO3_GSD_XIII-2026-07-07.md) | ENO3-related Enolase beta deficiency | CANDIDATE | Reject GSD I candidate; true ENO3/GSD XIII gap with muscle beta-enolase, CK, muscle glycogen, exercise intolerance, cramps, pain, and weakness prompts. |
| [502](IEMBASE-0502-PGK1_phosphoglycerate_kinase_deficiency-2026-07-07.md) | PGK1-related Phosphoglycerate kinase deficiency | UNMAPPED | True PGK1 phosphoglycerate kinase deficiency gap; reject GSD VII neighbor despite shared glycolytic myopathy and hemolysis features. |
| [503](IEMBASE-0503-SUCLA2_MTDPS5-2026-07-07.md) | SUCLA2-related ATP-specific succinyl-CoA synthetase beta subunit deficiency | CANDIDATE | Reject MTDPS7/TWNK candidate; true SUCLA2/MTDPS5 gap with methylmalonic aciduria, succinylcarnitine, lactate, Leigh, deafness, and dystonia prompts. |
| [504](IEMBASE-0504-HOGA1_primary_hyperoxaluria_type_3-2026-07-07.md) | HOGA1-related Mitochondrial 4-hydroxy-2-oxoglutarate aldolase 1 deficiency | UNMAPPED | False negative; resolve to `Primary_Hyperoxaluria_Type_3.yaml`, with systemic oxalosis prompts needing source review before import. |
| [505](IEMBASE-0505-APOC2_deficiency-2026-07-07.md) | APOC2-related Apolipoprotein C-II deficiency | UNMAPPED | False negative; resolve to `Familial_Chylomicronemia_Syndrome.yaml` with APOC2 branch context and review APOC2-specific treatment rows. |
| [506](IEMBASE-0506-USF1_familial_combined_hyperlipidemia-2026-07-07.md) | USF1-related Familial combined hyperlipidemia | MAPPED | Correct FCHL subtype mapping to `Hyperlipidemia.yaml`; DisMech lacks visible USF1/Apo B-specific coverage. |
| [507](IEMBASE-0507-APOE_dysbetalipoproteinemia-2026-07-07.md) | APOE-related Apolipoprotein E deficiency | UNMAPPED | Partial hyperlipidemia and sea-blue histiocyte context only; exact APOE dysbetalipoproteinemia / type III hyperlipoproteinemia remains a local gap. |
| [508](IEMBASE-0508-ABCG5_sitosterolemia-2026-07-07.md) | ABCG5-related Sitosterolemia | UNMAPPED | True ABCG5 sitosterolemia / phytosterolemia gap; do not substitute broad hyperlipidemia for plant-sterol transporter disease. |

## Batch 43

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [509](IEMBASE-0509-LPA_elevated_lipoprotein_a-2026-07-07.md) | LPA-related elevated lipoprotein(a) | UNMAPPED | True LPA/elevated lipoprotein(a) gap; reject Tangier disease and use vascular/lipid entries only as context. |
| [510](IEMBASE-0510-CYP11A1_side-chain_cleavage_deficiency-2026-07-07.md) | CYP11A1-related side-chain cleavage enzyme deficiency | UNMAPPED | True CYP11A1/P450scc steroidogenesis gap; reject nonketotic hyperglycinemia and use CAH/adrenal insufficiency only as context. |
| [512](IEMBASE-0512-GSS_glutathione_synthetase_deficiency_severe-2026-07-07.md) | GSS-related glutathione synthetase deficiency, severe | UNMAPPED | True severe GSS gap; hereditary orotic aciduria is a false metabolite-neighbor candidate and OPLAH is differential context only. |
| [513](IEMBASE-0513-MVK_mevalonic_aciduria-2026-07-07.md) | MVK-related mevalonate kinase deficiency, severe | MAPPED | Correct mevalonic aciduria subtype mapping to `Mevalonate_Kinase_Deficiency.yaml#Mevalonic Aciduria`; IEMbase adds leukotriene E4 and respiratory/cytopenia prompts. |
| [514](IEMBASE-0514-EBP_MEND_syndrome-2026-07-07.md) | EBP-related chondrodysplasia punctata 2, recessive | UNMAPPED | True EBP/MEND syndrome gap; reject PEX7-related RCDP1 despite chondrodysplasia punctata/cataract overlap. |
| [515](IEMBASE-0515-NSDHL_CK_syndrome-2026-07-07.md) | NSDHL-related CK syndrome | UNMAPPED | True NSDHL CK syndrome gap; reject ZC4H2-related Wieacker-Wolff syndrome as a neurodevelopmental false candidate. |
| [521](IEMBASE-0521-SLC1A3_EAAT1_deficiency_EA6-2026-07-07.md) | SLC1A3-related glutamate aspartate transporter deficiency | CANDIDATE | Reject CACNA1A episodic ataxia type 2 as exact; true SLC1A3/EAAT1/EA6 transporter gap. |
| [522](IEMBASE-0522-SLC6A5_hereditary_hyperekplexia-2026-07-07.md) | SLC6A5-related glycine transporter 2 deficiency | MAPPED | Correct hereditary hyperekplexia mapping with SLC6A5/GlyT2 concordance; IEMbase adds head-retraction and SIDS-related prompts. |
| [523](IEMBASE-0523-SLC25A12_aralar_deficiency-2026-07-07.md) | SLC25A12-related mitochondrial aspartate-glutamate carrier deficiency | UNMAPPED | True SLC25A12/Aralar deficiency gap; reject CACNA1A-DEE42 and preserve mitochondrial biomarker/treatment prompts. |
| [524](IEMBASE-0524-SLC25A22_mitochondrial_glutamate_transporter_deficiency-2026-07-07.md) | SLC25A22-related mitochondrial glutamate transporter deficiency | UNMAPPED | True SLC25A22/EIEE3 gap; broad undetermined EOEE is context only, not an exact gene-specific target. |

## Batch 44

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [525](IEMBASE-0525-CTNS_nephropathic_cystinosis-2026-07-07.md) | CTNS-related nephropathic cystinosis | AMBIGUOUS | Correct local `Cystinosis.yaml` target; resolve to nephropathic infantile/juvenile context rather than ocular-only cystinosis. |
| [527](IEMBASE-0527-LDLR_homozygous_familial_hypercholesterolemia-2026-07-07.md) | LDLR-related homozygous familial hypercholesterolemia | UNMAPPED | False negative; resolve to `Familial_Hypercholesterolemia.yaml#Homozygous Familial Hypercholesterolemia`. |
| [528](IEMBASE-0528-LCAT_fish_eye_disease-2026-07-07.md) | LCAT-related fish-eye disease | UNMAPPED | True partial LCAT / fish-eye disease gap; reject carnitine palmitoyltransferase II as a fatty-acid-oxidation false candidate. |
| [529](IEMBASE-0529-SLC52A3_Brown-Vialetto-Van_Laere_syndrome-2026-07-07.md) | SLC52A3-related Brown-Vialetto-Van Laere syndrome | CANDIDATE | Accept candidate; resolve to `Brown-Vialetto-Van_Laere_Syndrome.yaml#SLC52A3/BVVL1`. |
| [530](IEMBASE-0530-SLC52A3_Fazio-Londe_syndrome-2026-07-07.md) | SLC52A3-related Fazio-Londe syndrome | UNMAPPED | False negative; use `Brown-Vialetto-Van_Laere_Syndrome.yaml` as the riboflavin-transporter spectrum target while preserving deafness-absent scope. |
| [531](IEMBASE-0531-COQ6_primary_CoQ10_deficiency_type_6-2026-07-07.md) | COQ6-related coenzyme Q6 monooxygenase deficiency | UNMAPPED | False negative; resolve to `Primary_Coenzyme_Q10_Deficiency.yaml#COQ6` with oto-renal CoQ10 deficiency context. |
| [532](IEMBASE-0532-ETFDH_myopathic_CoQ10_deficiency-2026-07-07.md) | ETFDH-related myopathic form of CoQ10 deficiency | UNMAPPED | False negative; resolve to `Multiple_Acyl-CoA_Dehydrogenase_Deficiency.yaml#ETFDH` rather than a separate primary CoQ10 entry. |
| [533](IEMBASE-0533-ATP7A_SMAX3-2026-07-07.md) | ATP7A-related distal spinal muscular atrophy type 3 | UNMAPPED | False negative at spectrum level; resolve to `Menkes_Disease.yaml#ATP7A-related distal motor neuropathy`, not classic Menkes disease. |
| [537](IEMBASE-0537-SUGCT_glutaric_aciduria_type_3-2026-07-07.md) | SUGCT-related glutaric aciduria type 3 | CANDIDATE | Reject GCDH/GA1 candidate; true SUGCT/GA3 benign-form gap with normal 3-hydroxyglutaric acid. |
| [542](IEMBASE-0542-GK_glycerol_kinase_deficiency-2026-07-07.md) | GK-related isolated glycerol kinase deficiency | UNMAPPED | True GK/hyperglycerolemia gap; reject BCKDK as a lexical kinase-deficiency false candidate. |

## Batch 45

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [544](IEMBASE-0544-MCEE_methylmalonic_aciduria_3-2026-07-07.md) | MCEE-related methylmalonic aciduria due to methylmalonyl-CoA epimerase deficiency | CANDIDATE | Broad MMA context only; do not treat as an exact MCEE mapping until an MMAE subtype or standalone MCEE target exists. |
| [548](IEMBASE-0548-ABCD4_cblJ_MMA_HC-2026-07-07.md) | ABCD4-related methylmalonic aciduria and homocystinuria, cblJ type | MAPPED | Correct cblJ subtype mapping with high concordance; IEMbase adds SAM, renal/HUS, hypersegmented-neutrophil, myelopathy, and ocular prompts. |
| [549](IEMBASE-0549-ADK_adenosine_kinase_deficiency-2026-07-07.md) | ADK-related adenosine kinase deficiency | MAPPED | Correct ADK mapping with high concordance; IEMbase adds adenosine, SAM/SAH, liver, coagulation, glucose, uric-acid, hearing, and neuroimaging prompts. |
| [550](IEMBASE-0550-SLC33A1_Huppke-Brendel_syndrome-2026-07-07.md) | SLC33A1-related acetyl-CoA transporter deficiency | MAPPED | Correct Huppke-Brendel syndrome mapping with high concordance; IEMbase adds cerebral/cerebellar atrophy and axial-hypotonia detail. |
| [551](IEMBASE-0551-MTHFD1_methylene_tetrahydrofolate_dehydrogenase_deficiency-2026-07-07.md) | MTHFD1-related 5,10-methylene-tetrahydrofolate dehydrogenase deficiency | UNMAPPED | True MTHFD1 folate one-carbon metabolism gap; reject CAH 3B-HSD as a dehydrogenase-name false candidate. |
| [552](IEMBASE-0552-ABCB4_PFIC3-2026-07-07.md) | ABCB4-related progressive familial intrahepatic cholestasis type 3 | UNMAPPED | True PFIC3 gap; reject progressive familial heart block and preserve high-GGT cholestasis, bile-acid, fibrosis, and transplant prompts. |
| [553](IEMBASE-0553-SLCO1B1_SLCO1B3_Rotor_syndrome-2026-07-07.md) | SLCO1B1/SLCO1B3-related Rotor syndrome | UNMAPPED | True digenic Rotor syndrome gap; reject Bartter/porphyria context and preserve organic-anion transport and coproporphyrin I prompts. |
| [554](IEMBASE-0554-ABCC2_Dubin-Johnson_syndrome-2026-07-07.md) | ABCC2-related Dubin-Johnson syndrome | UNMAPPED | True ABCC2/Dubin-Johnson gap; reject Stevens-Johnson and porphyria candidates. |
| [555](IEMBASE-0555-AKR1C2_3-alpha_HSD_deficiency-2026-07-07.md) | AKR1C2-related 3-alpha-hydroxysteroid dehydrogenase type 3 deficiency | UNMAPPED | True AKR1C2 backdoor pathway gap; reject HSD3B2 CAH despite steroid/DSD phenotype overlap. |
| [556](IEMBASE-0556-GNPTAB_mucolipidosis_III_alpha_beta-2026-07-07.md) | GNPTAB-related mucolipidosis III alpha/beta | MAPPED | Correct ML III alpha/beta mapping with high concordance; IEMbase adds enzyme-directionality, urinary GAG/oligosaccharide, hernia, hip, and foam-cell prompts. |

## Batch 46

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [557](IEMBASE-0557-GRN_progranulin_deficiency_CLN11-2026-07-07.md) | GRN-related progranulin deficiency | UNMAPPED | False negative for the recessive CLN11/NCL aspect; resolve to `Neuronal_Ceroid_Lipofuscinosis.yaml#GRN`, while dominant GRN-FTLD/TDP-43 remains separate context. |
| [558](IEMBASE-0558-ATP13A2_Kufor-Rakeb_syndrome_CLN12-2026-07-07.md) | ATP13A2-related lysosomal type 5 P-type ATPase deficiency | UNMAPPED | False negative; resolve to `Kufor-Rakeb_syndrome.yaml` with CLN12/PARK9 alias review. |
| [559](IEMBASE-0559-CTSF_CLN13_Kufs_disease-2026-07-07.md) | CTSF-related cathepsin F deficiency | UNMAPPED | False negative; resolve to `Adult_Neuronal_Ceroid_Lipofuscinosis.yaml#CTSF` for CLN13 / Type B Kufs disease. |
| [560](IEMBASE-0560-KCTD7_CLN14_EPM3-2026-07-07.md) | KCTD7-related CLN14 disease | UNMAPPED | Broad PME/NCL group context only; exact KCTD7/CLN14/EPM3 coverage remains a local gap. |
| [561](IEMBASE-0561-ALPL_hypophosphatasia-2026-07-07.md) | ALPL-related tissue-nonspecific alkaline phosphatase deficiency | MAPPED | Correct hypophosphatasia mapping with high concordance; review dental, respiratory, calcium/phosphate, and asfotase alfa scope. |
| [562](IEMBASE-0562-OAT_ornithine_aminotransferase_deficiency-2026-07-07.md) | OAT-related ornithine aminotransferase deficiency | MAPPED | Correct OAT/gyrate atrophy mapping with high concordance; IEMbase adds creatine/GAA, treatment, neuromuscular, imaging, and neuropathy prompts. |
| [563](IEMBASE-0563-PHKA1_GSD_IXd-2026-07-07.md) | PHKA1-related muscle phosphorylase kinase deficiency | CANDIDATE | Reject GSD I candidate; true PHKA1/GSD IXd gap with muscle phosphorylase kinase, exercise-test, second-wind, CK, and myoglobin prompts. |
| [564](IEMBASE-0564-PRKAG2_glycogen_storage_cardiomyopathy-2026-07-07.md) | PRKAG2-related phosphorylase kinase deficiency, AMP-activated | UNMAPPED | Reject MNGIE candidate; true PRKAG2 glycogen-storage cardiomyopathy / AMPK disease gap. |
| [565](IEMBASE-0565-GLYCTK_D-glycerate_kinase_deficiency-2026-07-07.md) | GLYCTK-related D-glycerate kinase deficiency | UNMAPPED | Reject mevalonate kinase candidate; true GLYCTK/D-glyceric acidemia gap with D-glycerate, acidosis, and severe neurodevelopmental prompts. |
| [566](IEMBASE-0566-ABCC8_congenital_hyperinsulinism-2026-07-07.md) | ABCC8-related ATP-sensitive potassium channel regulatory subunit deficiency | UNMAPPED | False negative; resolve to `Congenital_Isolated_Hyperinsulinism.yaml#KATP-HI/ABCC8`. |

## Batch 47

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [567](IEMBASE-0567-GLUD1_HI_HA_syndrome-2026-07-07.md) | GLUD1-related glutamate dehydrogenase superactivity | MAPPED | Correct HI/HA subtype mapping to `Congenital_Isolated_Hyperinsulinism.yaml#HI/HA Syndrome`; IEMbase adds 2-ketoglutaric acid, EEG, and generalized-epilepsy prompts. |
| [568](IEMBASE-0568-GCK_glucokinase_hyperinsulinism-2026-07-07.md) | GCK-related glucokinase superactivity | UNMAPPED | False negative; resolve to `Congenital_Isolated_Hyperinsulinism.yaml#GCK-HI`, while source-reviewing IEMbase MODY/type 2 diabetes wording. |
| [570](IEMBASE-0570-HNF4A_MODY1_hyperinsulinism-2026-07-07.md) | HNF4A-related MODY1 / hyperinsulinism | UNMAPPED | False negative to CHI/monogenic-diabetes context; reject FRTS4 as exact unless renal Fanconi variant-specific phenotype is present. |
| [571](IEMBASE-0571-SLC16A1_HHF7_exercise_induced_hyperinsulinism-2026-07-07.md) | SLC16A1-related monocarboxylate transporter 1 superactivity | UNMAPPED | Broad CHI context only; reject PRPS1 superactivity and treat exact SLC16A1/HHF7 exercise-induced hyperinsulinism as a local gap. |
| [572](IEMBASE-0572-UCP2_hyperinsulinism-2026-07-07.md) | UCP2-related uncoupling protein 2 deficiency | UNMAPPED | Broad CHI context only; reject pyruvate dehydrogenase deficiency and treat exact UCP2-HI as a local gap. |
| [573](IEMBASE-0573-HNF1A_MODY3_hyperinsulinism-2026-07-07.md) | HNF1A-related MODY3 | UNMAPPED | False negative to partial local coverage in `Congenital_Isolated_Hyperinsulinism.yaml#HNF4A/HNF1A-HI` and `Diabetes_Mellitus.yaml#HNF1A`; no standalone HNF1A/MODY3 entry. |
| [574](IEMBASE-0574-SUCLG1_MTDPS9-2026-07-07.md) | SUCLG1-related mitochondrial DNA depletion syndrome type 9 | CANDIDATE | Reject mitochondrial CIPO/MNGIE candidate; true SUCLG1/MTDPS9 gap with methylmalonic acid, lactate, Leigh, deafness, and early-death prompts. |
| [575](IEMBASE-0575-SERAC1_MEGDEL_syndrome-2026-07-07.md) | SERAC1-related MEGDEL syndrome | UNMAPPED | Reject COX8A candidate; true SERAC1/MEGDEL gap with 3-methylglutaconic aciduria, deafness, Leigh-like lesions, regression, and filipin prompts. |
| [576](IEMBASE-0576-TMEM70_complex_V_deficiency-2026-07-07.md) | TMEM70-related complex V deficiency | UNMAPPED | Reject COX11 candidate; true TMEM70 complex V assembly deficiency gap with cardiomyopathy, WPW, acidosis, pulmonary, renal, and neuroimaging prompts. |
| [577](IEMBASE-0577-ACSF3_CMAMMA-2026-07-07.md) | ACSF3-related combined malonic and methylmalonic aciduria | UNMAPPED | False negative; resolve to `Combined_Malonic_and_Methylmalonic_Aciduria.yaml` and reject HMG-CoA synthase candidate. |

## Batch 48

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [578](IEMBASE-0578-AP1S1_MEDNIK_syndrome-2026-07-07.md) | AP1S1-related MEDNIK syndrome | MAPPED | Correct exact mapping to `MEDNIK_syndrome.yaml`; IEMbase adds low serum copper/ceruloplasmin, high ASAT/ALAT and bile-acid, very-long-chain fatty-acid, cerebral-atrophy, hyperkeratosis, and intestinal pseudo-obstruction prompts. |
| [579](IEMBASE-0579-SLC18A2_VMAT2_deficiency-2026-07-07.md) | SLC18A2-related vesicular monoamine transporter 2 deficiency | UNMAPPED | Reject primary carnitine deficiency; true SLC18A2/VMAT2 monoamine-vesicular-transport gap, with no exact local target identified. |
| [580](IEMBASE-0580-MTHFS_deficiency-2026-07-07.md) | MTHFS-related 5,10-methenyltetrahydrofolate synthetase deficiency | UNMAPPED | Reject CPS1 deficiency; true MTHFS / 5-formyltetrahydrofolate cycloligase gap, with only broad folate/remethylation/cerebral-folate context. |
| [581](IEMBASE-0581-HAMP_hemochromatosis_type_2B-2026-07-07.md) | HAMP-related hepcidin deficiency | MAPPED | Correct subtype-level mapping to `Hemochromatosis.yaml#Type 2B`; IEMbase adds concise ferritin, glucose, transferrin-saturation, and liver-iron prompts. |
| [582](IEMBASE-0582-TFR2_hemochromatosis_type_3-2026-07-07.md) | TFR2-related transferrin receptor 2 deficiency | MAPPED | Correct subtype-level mapping to `Hemochromatosis.yaml#Type 3`; IEMbase adds normal-to-high iron-index staging plus abdominal-pain and hyperpigmentation prompts. |
| [583](IEMBASE-0583-INSR_Donohue_syndrome-2026-07-07.md) | INSR-related Donohue syndrome | UNMAPPED | Reject IPEX syndrome; true INSR severe insulin-receptoropathy gap; source-review IEMbase inheritance while preserving hyperinsulinemic hypoglycemia, ketone, and free-fatty-acid prompts. |
| [584](IEMBASE-0584-SMS_Snyder_Robinson_syndrome-2026-07-07.md) | SMS-related Snyder-Robinson syndrome | UNMAPPED | Reject GM3 synthase deficiency; true spermine-synthase/polyamine gap; source-review IEMbase inheritance/OMIM pairing and preserve N-acetylspermidine, epileptic-encephalopathy, and intellectual-disability prompts. |
| [585](IEMBASE-0585-PHEX_X_linked_hypophosphatemia-2026-07-07.md) | PHEX-related X-linked hypophosphatemia | MAPPED | Correct exact mapping to `X-Linked_Hypophosphatemia.yaml`; IEMbase adds alkaline-phosphatase, urinary-phosphate, normal-calcium, tinnitus, muscle-weakness, and waddling-gait prompts. |
| [587](IEMBASE-0587-VPS11_HLD12-2026-07-07.md) | VPS11-related hypomyelinating leukodystrophy type 12 | UNMAPPED | Reject HLD7/POLR3 candidate; true VPS11/HLD12 gap with urinary glycosphingolipid/sulfatide and MRI/sensory/autonomic prompts. |
| [588](IEMBASE-0588-DNAJC12_hyperphenylalaninemia-2026-07-07.md) | DNAJC12-related hyperphenylalaninemia | UNMAPPED | False negative; resolve to `Disorder_of_Catecholamine_Synthesis.yaml#DNAJC12-related monoamine synthesis disorder`, with pterin, CSF HVA/5-HIAA, treatment, autism, and dystonia prompts. |

## Batch 49

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [589](IEMBASE-0589-KCNA4_potassium_channelopathy-2026-07-07.md) | KCNA4-related potassium channelopathy | UNMAPPED | Reject CACNA1A calcium-channel candidate; true KCNA4 potassium-channelopathy gap with striatal-necrosis, cataract, dystonia, microcephaly, growth, and attention prompts. |
| [590](IEMBASE-0590-PPA2_mitochondrial_pyrophosphatase_deficiency-2026-07-07.md) | PPA2-related mitochondrial inorganic pyrophosphatase 2 deficiency | UNMAPPED | Partial PPA2 coverage exists in `Dilated_Cardiomyopathy.yaml`; exact PPA2 mitochondrial pyrophosphatase / infantile sudden cardiac failure remains a local gap. |
| [591](IEMBASE-0591-SAMD9_MIRAGE_syndrome-2026-07-07.md) | SAMD9-related MIRAGE syndrome | UNMAPPED | Reject CHARGE syndrome; true SAMD9/MIRAGE gap with adrenal-axis, myelodysplasia, thrombocytopenia, infection, enteropathy, and genital-phenotype prompts. |
| [592](IEMBASE-0592-NANS_CDG-2026-07-07.md) | NANS-related N-acetylneuraminic acid synthase deficiency | UNMAPPED | Reject AIFM1/Bieganski SEMD candidate; true NANS-CDG / sialic-acid-biosynthesis gap with N-acetyl-D-mannosamine and skeletal/facial/neurodevelopmental prompts. |
| [593](IEMBASE-0593-CCDC115_CDG-2026-07-07.md) | CCDC115-related congenital disorder of glycosylation | CANDIDATE | Reject ALG12-CDG as exact; true CCDC115-CDG / CDG-IIo gap with type 2 glycosylation, liver, lipid, ceruloplasmin, and neurodevelopmental prompts. |
| [594](IEMBASE-0594-TANGO2_MECRCN-2026-07-07.md) | TANGO2-related recurrent metabolic encephalomyopathic crises | UNMAPPED | Reject PKAN candidate; true TANGO2/MECRCN gap with metabolic-crisis, rhabdomyolysis, arrhythmia, hypoglycemia, lactate, CK, and acylcarnitine prompts. |
| [595](IEMBASE-0595-SLC39A8_CDG-2026-07-07.md) | SLC39A8-related congenital disorder of glycosylation | CANDIDATE | Reject ALG12-CDG as exact; true SLC39A8-CDG / manganese-transporter gap with low manganese, zinc, type 2 sialotransferrin, and nutritional-treatment prompts. |
| [596](IEMBASE-0596-SLC25A26_SAM_carrier_deficiency-2026-07-07.md) | SLC25A26-related S-adenosylmethionine carrier deficiency | UNMAPPED | Reject HHH syndrome as an SLC25-family false candidate; true SLC25A26/COXPD28 gap with respiratory-chain, pyruvate, lactic-acidosis, hydrops, and perinatal-failure prompts. |
| [597](IEMBASE-0597-HAO1_glycolate_oxidase_deficiency-2026-07-07.md) | HAO1-related hydroxyacid oxidase 1 deficiency | UNMAPPED | False negative; resolve to `HAO1-Related_Glycolate_Oxidase_Deficiency.yaml` and source-review IEMbase oxalate/nephrolithiasis and achalasia/alacrima prompts before import. |
| [598](IEMBASE-0598-GMPPA_AAMR-2026-07-07.md) | GMPPA-related GDP-mannose pyrophosphorylase B deficiency | UNMAPPED | Reject CHIME syndrome; true GMPPA/AAMR gap with normal sialotransferrins, achalasia, alacrima, postural-hypotension, hearing, swallowing, and facial prompts. |

## Batch 50

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [599](IEMBASE-0599-GMPPB_dystroglycanopathy_CDG-2026-07-07.md) | GMPPB-related muscular dystrophy-dystroglycanopathy | CANDIDATE | Accept `Dystroglycanopathy.yaml#MDDG14 (GMPPB)` as subtype-level coverage, with `Congenital_Myasthenic_Syndrome.yaml#GMPPB` as secondary CMS context; preserve CK, alpha-dystroglycan, cataract, CMS, myoglobinuria, seizure, and neurodevelopmental prompts. |
| [600](IEMBASE-0600-PGM1_CDG_GSD_XIV-2026-07-07.md) | PGM1-related phosphoglucomutase 1 deficiency | CANDIDATE | Reject GSD I as exact; true PGM1-CDG / GSD XIV gap with D-galactose, transferrin, antithrombin, nonketotic hypoglycemia, hyperinsulinism, cardiomyopathy, rhabdomyolysis, hepatopathy, endocrine, clefting, thrombosis, and malignant-hyperthermia prompts. |
| [601](IEMBASE-0601-PGM3_CDG_immunodeficiency_23-2026-07-07.md) | PGM3-related phosphoglucomutase 3 deficiency | CANDIDATE | Reject IKBKG/IMD33 as exact; true PGM3-CDG / immunodeficiency-23 gap with N/O-glycan, normal sialotransferrin, CD19 B-cell, IgE, T-cell immunodeficiency, neutropenia, infection, atopy, skeletal, facial, growth, and neurodevelopmental prompts. |
| [602](IEMBASE-0602-DHDDS_CDG_RP59-2026-07-07.md) | DHDDS-related dehydrodolichyl diphosphate synthase deficiency | CANDIDATE | Reject EYS-related RP as exact; true DHDDS-CDG / RP59 gap with normal sialotransferrins, retinitis pigmentosa, epilepsy, intellectual disability, ataxia, dystonia, hypotonia, micropenis, and acute renal-failure prompts. |
| [603](IEMBASE-0603-NUS1_Nogo-B_receptor_deficiency_CDG-2026-07-07.md) | NUS1-related Nogo-B receptor deficiency | UNMAPPED | Reject GABRD/GEFS+ as a seizure-only false candidate; true NUS1 / NgBR-CDG gap with cortical atrophy, retinitis pigmentosa, epilepsy, microcephaly, axial hypotonia, acral spasticity, scoliosis, developmental delay, and failure-to-thrive prompts. |
| [604](IEMBASE-0604-DPM2_CDG-2026-07-07.md) | DPM2-related dolichol-P-mannose synthase-2 deficiency | UNMAPPED | False negative; resolve to `Dystroglycanopathy.yaml#DPM2-related dystroglycanopathy` while preserving DPM2-CDG biochemical and systemic prompts including type 1 sialotransferrin, dolichol-linked Man5GlcNAc2, hepatomegaly, infections, respiratory, joint, scoliosis, strabismus, cerebral, seizure, and muscular-dystrophy rows. |
| [605](IEMBASE-0605-ALG13_CDG_EIEE36-2026-07-07.md) | ALG13-related UDP-N-acetylglucosamine transferase deficiency | UNMAPPED | Reject generic DEE13 as exact; true ALG13-CDG / EIEE36 gap with transferrin, thromboplastin, refractory epilepsy, regression, extrapyramidal/pyramidal, visual, feeding, microcephaly, hepatomegaly, and facial prompts. |
| [606](IEMBASE-0606-ALG14_CMS15_CDG-2026-07-07.md) | ALG14-related congenital myasthenic syndrome 15 | UNMAPPED | Partial broad context in `Congenital_Myasthenic_Syndrome.yaml#Glycosylation`, but exact ALG14-CDG / CMS15 remains a local gap; preserve normal CK, possible type 1 sialotransferrin, fetal hydrops, contractures, hypotonia, epilepsy, developmental delay, behavioral, and CMS-without-tubular-aggregates prompts. |
| [607](IEMBASE-0607-DDOST_CDG-2026-07-07.md) | DDOST-related congenital disorder of glycosylation | CANDIDATE | Reject ALG12-CDG as exact; true DDOST-CDG / CDG-Ir gap with transferrin, antithrombin, factor XI, protein C/S, neonatal liver, oromotor, strabismus, reflux, constipation, myelination, ear infection, osteopenia, failure-to-thrive, hypotonia, and neurodevelopmental prompts. |
| [608](IEMBASE-0608-STT3A_CDG-2026-07-07.md) | STT3A-related congenital disorder of glycosylation | CANDIDATE | Reject ALG12-CDG as exact; true STT3A-CDG gap with N-glycan, transferrin, factor VIII, von Willebrand factor, seizure, hypotonia, neurodevelopmental, gastrointestinal dysmotility, growth, microcephaly, and cerebellar-atrophy prompts. |

## Batch 51

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [609](IEMBASE-0609-STT3B_CDG-2026-07-07.md) | STT3B-related congenital disorder of glycosylation | CANDIDATE | Reject ALG12-CDG as exact; true STT3B-CDG gap with neonatal transferrin type I pattern, respiratory/hepatic/coagulation, neurodevelopmental, optic-atrophy, and genital-phenotype prompts. |
| [610](IEMBASE-0610-SSR4_CDG-2026-07-07.md) | SSR4-related congenital disorder of glycosylation | CANDIDATE | Reject ALG12-CDG as exact; true X-linked SSR4-CDG gap with transferrin, abnormal fat distribution, neurodevelopmental, dysmorphic, strabismus, skeletal, and genital prompts. |
| [611](IEMBASE-0611-MAN1B1_CDG-2026-07-07.md) | MAN1B1-related mannosyl-oligosaccharide alpha-1,2-mannosidase deficiency | UNMAPPED | True MAN1B1-CDG gap; reject generic DYRK1A/intellectual-disability overlap and preserve transferrin, transaminase, speech, behavior, obesity, hypotonia, seizure, strabismus, and facial prompts. |
| [612](IEMBASE-0612-SLC35A2_CDG_EIEE22-2026-07-07.md) | SLC35A2-related early infantile epileptic encephalopathy-22 / CDG | MAPPED | Correct exact `SLC35A2-CDG.yaml` mapping with high concordance; review IEMbase prompts for infections, visual/retinal findings, limb/hand abnormalities, corpus-callosum/cerebellar imaging, and galactose evidence wording. |
| [613](IEMBASE-0613-TMEM165_CDG-2026-07-07.md) | TMEM165-related congenital disorder of glycosylation | CANDIDATE | Reject ALG12-CDG as exact; true TMEM165-CDG / CDG-IIk gap with type II sialotransferrin, CK/transaminase, growth hormone, skeletal, osteoporosis, hepatomegaly, joint-laxity, and treatability-review prompts. |
| [614](IEMBASE-0614-COG2_CDG-2026-07-07.md) | COG2-related conserved oligomeric Golgi complex deficiency | CANDIDATE | Reject COG1-CDG as exact; true COG2-CDG gap with transferrin, copper/ceruloplasmin, coagulopathy, pituitary, thin-corpus-callosum, spasticity, seizure, hepatic, and neurodevelopmental prompts. |
| [615](IEMBASE-0615-COG4_CDG-2026-07-07.md) | COG4-related conserved oligomeric Golgi complex deficiency | CANDIDATE | Reject COG1-CDG as exact; true COG4-CDG gap with transferrin, apolipoprotein CIII, liver-enzyme, AFP, ammonia, LDL, cerebral-atrophy, developmental-delay, and intellectual-disability prompts. |
| [616](IEMBASE-0616-PLPBP_B6_dependent_epilepsy-2026-07-07.md) | PLPBP-related pyridoxal 5-prime-phosphate binding protein deficiency | UNMAPPED | True treatable PLPBP / vitamin B6-dependent epilepsy gap; reject PDH/E3-binding candidate and source-review vitamin B6 evidence before import. |
| [617](IEMBASE-0617-WDR45_NBIA5-2026-07-07.md) | WDR45-related neurodegeneration with brain iron accumulation 5 | MAPPED | Correct subtype mapping to `Neurodegeneration_With_Brain_Iron_Accumulation.yaml#BPAN`; preserve BPAN-specific dementia, cerebral atrophy, movement disorder, seizure, and age-banded brain-iron prompts. |
| [618](IEMBASE-0618-TDO2_hypertryptophanemia-2026-07-07.md) | TDO2-related hypertryptophanemia | UNMAPPED | True local gap but scope-review needed because IEMbase is biochemical-only; reject alkaptonuria and preserve tryptophan/serotonin biomarker prompts if curated. |

## Batch 52

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [619](IEMBASE-0619-SLC16A1_MCT1_deficiency-2026-07-07.md) | SLC16A1-related monocarboxylate transporter-1 deficiency | UNMAPPED | True MCT1 deficiency gap; reject primary carnitine deficiency and keep distinct from earlier SLC16A1/HHF7 superactivity. |
| [620](IEMBASE-0620-COASY_NBIA6-2026-07-07.md) | COASY-related coenzyme A synthase deficiency | CANDIDATE | Broad NBIA/PKAN differential context only; reject BPAN as exact and curate COASY/NBIA6/CoPAN as its own NBIA subtype or disease if selected. |
| [621](IEMBASE-0621-TPK1_THMD5-2026-07-07.md) | TPK1-related thiamine pyrophosphokinase deficiency | CANDIDATE | Reject SLC19A3 biotin-thiamine-responsive basal ganglia disease as exact; true TPK1/THMD5 gap with thiamine, lactate, 2-ketoglutarate, and globus-pallidus prompts. |
| [622](IEMBASE-0622-PCYT1A_SMDCRD-2026-07-07.md) | PCYT1A-related retinoskeletal phosphocholine cytidylyltransferase deficiency | UNMAPPED | Reject SED congenita; true PCYT1A/SMDCRD gap with hypolipidemia, cone-rod dystrophy, retinopathy, and skeletal prompts. |
| [623](IEMBASE-0623-CAD_CDG_EIEE50-2026-07-07.md) | CAD-related trifunctional protein deficiency | CANDIDATE | Reject mitochondrial trifunctional protein deficiency as a lexical false candidate; true CAD/CAD-CDG/EIEE50 gap with uridine, epilepsy/regression, anemia, and normal biochemical-caveat prompts. |
| [625](IEMBASE-0625-POGLUT1_Dowling_Degos_4-2026-07-07.md) | POGLUT1-related Dowling-Degos disease 4 | UNMAPPED | Reject EBS Dowling-Meara lexical collision; true POGLUT1/DDD4 gap with dermatologic and normal sialotransferrin prompts. |
| [626](IEMBASE-0626-GANAB_PKD3_CDG-2026-07-07.md) | GANAB-related alpha glucosidase II deficiency | AMBIGUOUS | Covered at ADPKD disease-family level via GANAB pathogenic variants; prefer `Autosomal_Dominant_Polycystic_Kidney_Disease.yaml` and preserve GANAB/PKD3 subtype and normal sialotransferrin caveats. |
| [627](IEMBASE-0627-PIGW_HPMRS5-2026-07-07.md) | PIGW-related hyperphosphatasia with mental retardation syndrome 5 | UNMAPPED | Reject PIGL/CHIME as exact; true PIGW/HPMRS5 GPI-anchor gap with alkaline phosphatase, decreased GPI markers, epilepsy, hypotonia, and developmental-delay prompts. |
| [628](IEMBASE-0628-PIGC_CDG-2026-07-07.md) | PIGC-related developmental disability with drug-responsive epilepsy | UNMAPPED | Reject IRX5 craniofacial/ID candidate; true PIGC-CDG gap with decreased GPI markers, seizures, intellectual disability, ataxia, cerebellar, hypotonia, and facial prompts. |
| [629](IEMBASE-0629-PIGG_GPIBD13-2026-07-07.md) | PIGG-related glycosylphosphatidylinositol biosynthesis defect 13 | UNMAPPED | True PIGG/GPIBD13 gap; keep separate from Wolf-Hirschhorn PIGG haploinsufficiency context and preserve normal GPI-marker caveat. |

## Batch 53

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [630](IEMBASE-0630-PGAP1_GPI_deacylase_deficiency-2026-07-07.md) | PGAP1-related GPI deacylase deficiency | UNMAPPED | True PGAP1/GPI-deacylase gap; keep separate from chromosome 2q32-q33 deletion PGAP1 haploinsufficiency context and preserve neurodevelopmental, epilepsy, MRI, hypotonia, movement, apnea, hand, and facial prompts. |
| [631](IEMBASE-0631-PGAP3_HPMRS4-2026-07-07.md) | PGAP3-related hyperphosphatasia with mental retardation syndrome 4 | UNMAPPED | Reject PIGL/CHIME as exact; true PGAP3/HPMRS4 GPI-anchor maturation gap with alkaline phosphatase, decreased GPI markers, hypotonia, epilepsy, intellectual disability, ataxia, cleft-palate, and micrognathia prompts. |
| [632](IEMBASE-0632-TRAPPC11_LGMD2S_CDG-2026-07-07.md) | TRAPPC11-related limb-girdle muscular dystrophy 2S | UNMAPPED | Reject autosomal dominant LGMD as exact; true recessive TRAPPC11/LGMD2S-CDG gap with CK, weakness/myopathy, cholestasis, neurodevelopmental, cerebral atrophy, hip, skeletal, and facial prompts. |
| [633](IEMBASE-0633-VPS13B_Cohen_syndrome-2026-07-07.md) | VPS13B-related Cohen syndrome | UNMAPPED | Reject GM3 synthase deficiency; true VPS13B/Cohen syndrome gap with transferrin glycoforms, myopia, chorioretinal degeneration, neutropenia, obesity, microcephaly, ID, and joint-laxity prompts. |
| [634](IEMBASE-0634-TMEM199_CDG_IIp-2026-07-07.md) | TMEM199-related congenital disorder of glycosylation | CANDIDATE | Reject ALG12-CDG as exact; true TMEM199-CDG/CDG-IIp gap with alkaline phosphatase, transaminase, type 2 sialotransferrin, apolipoprotein CIII, low ceruloplasmin, and hepatomegaly prompts. |
| [635](IEMBASE-0635-ATP6AP1_CDG_immunodeficiency_47-2026-07-07.md) | ATP6AP1-related immunodeficiency 47 and hepatopathy | UNMAPPED | Reject IKBKG immunodeficiency and somatic ATP6AP1 granular-cell-tumor context; true inherited ATP6AP1-CDG gap with glycosylation, copper/ceruloplasmin, immunoglobulin, liver, infection, pancreatic, neurologic, and cutis-laxa prompts. |
| [636](IEMBASE-0636-ATP6V1A_cutis_laxa_IID_CDG-2026-07-07.md) | ATP6V1A-related autosomal recessive cutis laxa type IID | UNMAPPED | Reject EDAR HED and somatic ATP6V1A tumor context; true ATP6V1A cutis-laxa/CDG gap with sialotransferrin, cutis laxa, seizures, hypotonia, cardiovascular, brain MRI, contracture, kyphoscoliosis, ocular, and facial prompts. |
| [637](IEMBASE-0637-ATP6V1E1_cutis_laxa_IIC_CDG-2026-07-07.md) | ATP6V1E1-related autosomal recessive cutis laxa type IIC | UNMAPPED | Reject chronic granulomatous disease; true ATP6V1E1 cutis-laxa/CDG gap with type 2 sialotransferrin, cutis laxa, hypotonia, cardiovascular, skeletal/contracture, cleft-palate, ocular, dental, and facial prompts. |
| [638](IEMBASE-0638-XYLT1_Desbuquois_dysplasia_2-2026-07-07.md) | XYLT1-related Desbuquois dysplasia 2 | UNMAPPED | Reject FBN1-related geleophysic dysplasia 2 and CANT1/Desbuquois mentions as exact; true XYLT1/Desbuquois dysplasia 2 gap with brachydactyly, femoral, patellar, coronal-cleft, joint-laxity, short-stature, craniofacial, and clubfoot prompts. |
| [639](IEMBASE-0639-XYLT2_spondyloocular_syndrome-2026-07-07.md) | XYLT2-related spondyloocular syndrome | UNMAPPED | True XYLT2/spondyloocular syndrome gap; preserve combined bone-density/fracture, vertebral, cataract, retinal-detachment, hearing-loss, cardiac, stature, kyphosis, and ID prompts. |

## Batch 54

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [640](IEMBASE-0640-RXYLT1_MDDG_type_A_CDG-2026-07-07.md) | RXYLT1-related muscular dystrophy-dystroglycanopathy type A | MAPPED | Correct disease-level target is `Dystroglycanopathy.yaml`, not lissencephaly spectrum alone; broadly covered via RXYLT1/MDDG10 and type A dystroglycanopathy, with gonadal and neural-tube prompts still thin. |
| [641](IEMBASE-0641-CRPPA_MDDG_A7_C7_CDG-2026-07-07.md) | CRPPA-related muscular dystrophy-dystroglycanopathy types A7 and C7 | UNMAPPED | Broadly covered by `Dystroglycanopathy.yaml` through CRPPA/MDDG7 and type A/C framework; missing exact A7/C7 cross-product subtype and some eye/brain/limb detail. |
| [642](IEMBASE-0642-FKTN_MDDG_type_A_CDG-2026-07-07.md) | FKTN-related muscular dystrophy-dystroglycanopathy type A | UNMAPPED | Broadly covered by `Dystroglycanopathy.yaml` through FKTN/MDDG4 and type A/Fukuyama continuum; missing exact FKTN type A row and several ocular, regression, contracture, respiratory, and cardiac prompts. |
| [643](IEMBASE-0643-FKTN_MDDG_type_B_CDG-2026-07-07.md) | FKTN-related muscular dystrophy-dystroglycanopathy type B | UNMAPPED | Broadly covered by FKTN and type B dystroglycanopathy; preserve narrow no-intellectual-disability row nuance with CK, normal sialotransferrin, hypotonia, and muscular dystrophy prompts. |
| [644](IEMBASE-0644-FKTN_MDDG_type_C_CDG-2026-07-07.md) | FKTN-related muscular dystrophy-dystroglycanopathy type C | UNMAPPED | Broadly covered by `Dystroglycanopathy.yaml`; not yet represented as an FKTN limb-girdle subtype in AR LGMD, so preserve rigid-spine and cardiomyopathy prompts. |
| [645](IEMBASE-0645-FKRP_MDDG_type_A_CDG-2026-07-07.md) | FKRP-related muscular dystrophy-dystroglycanopathy type A | UNMAPPED | Broadly covered by `Dystroglycanopathy.yaml` through FKRP/MDDG5 and type A framework; missing exact FKRP type A row and detailed Walker-Warburg eye/brain/regression prompts. |
| [646](IEMBASE-0646-FKRP_MDDG_type_B_CDG-2026-07-07.md) | FKRP-related muscular dystrophy-dystroglycanopathy type B | UNMAPPED | Broadly covered by FKRP and type B dystroglycanopathy; missing exact FKRP type B row with nodular heterotopia, cerebellar white-matter, feeding, microcephaly, and spinal prompts. |
| [647](IEMBASE-0647-FKRP_MDDG_type_C_CDG-2026-07-07.md) | FKRP-related muscular dystrophy-dystroglycanopathy type C | UNMAPPED | Covered locally by both `Dystroglycanopathy.yaml` and FKRP/LGMDR9 in AR LGMD; preserve myoglobinuria and tongue-hypertrophy prompts not clearly captured locally. |
| [648](IEMBASE-0648-VPS33A_mucopolysaccharidosis_plus_syndrome-2026-07-07.md) | VPS33A-related mucopolysaccharidosis-plus syndrome | UNMAPPED | Reject Hurler syndrome as exact; true VPS33A MPS-plus gap with GAG/oligosaccharide, hematologic, renal, cardiac, respiratory, infection, neurodevelopmental, and storage-phenotype prompts. |
| [650](IEMBASE-0650-TIMM50_3_methylglutaconic_aciduria_type_9-2026-07-07.md) | TIMM50-related 3-methylglutaconic aciduria type 9 | UNMAPPED | Reject glutaryl-CoA dehydrogenase deficiency as exact; true TIMM50/3-methylglutaconic aciduria type 9 gap with lactate, 3-MGA, epilepsy, hypsarrhythmia, optic atrophy, and brain-imaging prompts. |

## Batch 55

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [651](IEMBASE-0651-HAAO_3-hydroxyanthranilic_acid_dioxygenase_deficiency-2026-07-07.md) | HAAO-related 3-hydroxyanthranilic acid 3,4-dioxygenase deficiency | UNMAPPED | Reject alkaptonuria; true HAAO/VCRL1 gap with 3-hydroxyanthranilic acid, NAD+, cardiac, renal, limb, hearing, stature, and ID prompts. |
| [652](IEMBASE-0652-KYNU_3-hydroxykynureninase_deficiency-2026-07-07.md) | KYNU-related 3-hydroxykynureninase deficiency | UNMAPPED | Reject hereditary orotic aciduria; true KYNU/VCRL2/xanthurenic aciduria gap with kynurenine-pathway metabolites, NAD+, cardiac, renal, limb, stature, and speech prompts. |
| [653](IEMBASE-0653-TPI1_triosephosphate_isomerase_deficiency-2026-07-07.md) | TPI1-related triosephosphate isomerase deficiency | UNMAPPED | Reject intrinsic factor deficiency; true TPI1 glycolytic hemolytic-anemia gap with red-cell TPI/DHAP, infections, neuromuscular, cardiac, seizure, and stroke prompts. |
| [655](IEMBASE-0655-DHTKD1_2-aminoadipic_2-oxoadipic_aciduria-2026-07-07.md) | DHTKD1-related 2-aminoadipic 2-oxoadipic aciduria | UNMAPPED | Reject D-2-hydroxyglutaric aciduria as exact; true DHTKD1/AMOXAD gap with adipic/ketoadipic organic-acid, ketone, acidosis, developmental, and seizure prompts. |
| [656](IEMBASE-0656-CA5A_carbonic_anhydrase_VA_deficiency-2026-07-07.md) | CA5A-related carbonic anhydrase VA deficiency | UNMAPPED | Broad hyperammonemia/UCD context only; true CA5A gap with ammonia, lactate, glucose, amino-acid, organic-acid, acylglycine, encephalopathy, coma, and feeding prompts. |
| [657](IEMBASE-0657-ALDH3A2_Sjogren-Larsson_syndrome-2026-07-07.md) | ALDH3A2-related fatty aldehyde dehydrogenase deficiency | UNMAPPED | Reject Sjogren autoimmune disease as an eponym collision; true ALDH3A2/Sjogren-Larsson gap with enzyme, ichthyosis, spasticity, ID, leukoencephalopathy, and macular prompts. |
| [658](IEMBASE-0658-TTPA_ataxia_with_vitamin_E_deficiency-2026-07-07.md) | TTPA-related alpha-tocopherol transfer protein deficiency | MAPPED | Correct exact AVED mapping to `Familial_Isolated_Vitamin_E_Deficiency.yaml`; IEMbase adds lipid, broad-beta electrophoresis, brain MRI, and xanthoma prompts. |
| [659](IEMBASE-0659-ABCD3_congenital_bile_acid_synthesis_defect-2026-07-07.md) | ABCD3-related congenital bile acid synthesis defect | MAPPED | Broad bile-acid umbrella context only; exact ABCD3/PMP70 subtype gap with THCA/C27 bile acids, normal peroxisomal lipid markers, liver, anemia, and hepatosplenomegaly prompts. |
| [660](IEMBASE-0660-ACOX2_congenital_bile_acid_synthesis_defect-2026-07-07.md) | ACOX2-related congenital bile acid synthesis defect | MAPPED | Broad bile-acid umbrella context only; exact ACOX2/CBAS6 subtype gap with C24/C27 bile-acid directionality, vitamin D, cholesterol, ataxia, cognition, steatorrhea, and fibrosis prompts. |
| [661](IEMBASE-0661-UGT1A1_Crigler_Najjar_Gilbert_spectrum-2026-07-07.md) | UGT1A1-related UDP-glucuronosyltransferase A1 deficiency | MAPPED | Partial Gilbert-only coverage; severe Crigler-Najjar/bilirubin-neurotoxicity scope remains under-covered, including convulsions, abnormal eye movements, hearing, and neonatal instability. |

## Batch 56

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [662](IEMBASE-0662-NR1H4_PFIC5_FXR_deficiency-2026-07-07.md) | NR1H4-related progressive familial intrahepatic cholestasis 5 | UNMAPPED | True NR1H4/FXR/PFIC5 gap; reject progressive familial heart block and use bile-acid/cholestasis files only as broad context for normal-GGT neonatal cholestasis and liver failure. |
| [663](IEMBASE-0663-PPM1K_BCKDH_phosphatase_deficiency-2026-07-07.md) | PPM1K-related branched-chain ketoacid dehydrogenase phosphatase deficiency | UNMAPPED | Partial MSUD pathway coverage in `Maple_Syrup_Urine_Disease.yaml`; no standalone PPM1K mild-variant subtype/file, so preserve the phosphatase mechanism and mild elevated-BCAA signal. |
| [664](IEMBASE-0664-BCKDK_BCKD_kinase_deficiency-2026-07-07.md) | BCKDK-related branched-chain ketoacid dehydrogenase kinase deficiency | MAPPED | Correct exact mapping to `BCKDK_Deficiency.yaml`; IEMbase adds speech and stereotyped-hand-movement prompts on top of the low-BCAA autism/ID/seizure phenotype. |
| [665](IEMBASE-0665-ECHS1_crotonase_deficiency-2026-07-07.md) | ECHS1-related mitochondrial short-chain enoyl-CoA hydratase 1 deficiency | UNMAPPED | False negative from stale mapping; resolve to exact `ECHS1_Deficiency.yaml` and reject beta-ketothiolase deficiency while preserving neonatal metabolite, cardiomyopathy, hearing, optic, and apnea prompts. |
| [666](IEMBASE-0666-UQCRC2_complex_III_deficiency-2026-07-07.md) | UQCRC2-related mitochondrial complex III deficiency, nuclear type 5 | CANDIDATE | Reject COX8A complex IV candidate; true UQCRC2/complex III gap with neonatal lactate, hypoglycemia, hyperammonemia, metabolic acidosis, transaminase, and developmental-delay prompts. |
| [667](IEMBASE-0667-SLC45A1_neuronal_glucose_transporter_deficiency-2026-07-07.md) | SLC45A1-related neuronal glucose transporter deficiency | UNMAPPED | False negative from stale mapping; resolve to exact `SLC45A1-Related_Neuronal_Glucose_Transporter_Deficiency.yaml` and preserve normal CSF/plasma glucose plus dysmorphology prompts. |
| [668](IEMBASE-0668-SI_sucrase_isomaltase_deficiency-2026-07-07.md) | SI-related sucrase-isomaltase deficiency | MAPPED | Correct exact mapping to `Congenital_Sucrase-Isomaltase_Deficiency.yaml`; IEMbase adds sodium, normal reducing-sugar, dehydration, and urolithiasis prompts. |
| [669](IEMBASE-0669-TREH_trehalase_deficiency-2026-07-07.md) | TREH-related trehalase deficiency | UNMAPPED | False negative from stale mapping; resolve to exact `Trehalase_Deficiency.yaml` and reject galactosemia while preserving normal stool reducing sugars and adolescent/adult GI timing. |
| [671](IEMBASE-0671-CRAT_carnitine_acetyltransferase_deficiency-2026-07-07.md) | CRAT-related carnitine acetyltransferase deficiency | UNMAPPED | True CRAT gap; reject CPT2/CPT1A carnitine-shuttle context and preserve childhood ataxia, oculomotor apraxia, consciousness disturbance, hypotonia, and ID prompts. |
| [673](IEMBASE-0673-CPT1C_SPG73-2026-07-07.md) | CPT1C-related autosomal dominant spastic paraplegia type 73 | CANDIDATE | Reject CPT2 deficiency and CPT1A isoform context; true CPT1C/SPG73 gap with adult spastic paraplegia, hyperreflexia, weakness/atrophy, loss of ambulation, and evoked-potential prompts. |

## Batch 57

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [674](IEMBASE-0674-PMVK_porokeratosis_type_1-2026-07-07.md) | PMVK-related phosphomevalonate kinase deficiency | UNMAPPED | True PMVK/POROK1 gap; reject MVK-related mevalonate kinase deficiency and unrelated RNU12 porokeratosis context while preserving adolescent/adult actinic porokeratosis and keratotic lesions. |
| [675](IEMBASE-0675-MVD_porokeratosis_type_7-2026-07-07.md) | MVD-related mevalonate pyrophosphate decarboxylase deficiency | UNMAPPED | True MVD/POROK7 gap; reject hereditary orotic aciduria and use mevalonate-pathway content only as broad context for adolescent/adult porokeratosis. |
| [676](IEMBASE-0676-FDPS_porokeratosis_type_9-2026-07-07.md) | FDPS-related farnesylpyrophosphate synthetase deficiency | UNMAPPED | True FDPS/POROK9 gap; reject CPS1 deficiency and preserve the dominant porokeratosis/keratotic-lesion phenotype. |
| [677](IEMBASE-0677-NDUFAF1_complex_I_assembly_factor_deficiency-2026-07-07.md) | NDUFAF1-related complex I assembly factor 1 deficiency | CANDIDATE | Reject COX20 complex IV candidate; true NDUFAF1/MC1DN11 gap with decreased complex I activity, lactate, cardiomyopathy, failure-to-thrive, hypotonia, lactic-acidosis, and MELAS-like prompts. |
| [678](IEMBASE-0678-NDUFAF2_complex_I_assembly_factor_deficiency-2026-07-07.md) | NDUFAF2-related complex I assembly factor 2 deficiency | CANDIDATE | Reject COX14 complex IV candidate; true NDUFAF2/MC1DN10 gap with renal tubular acidosis, respiratory insufficiency, basal-ganglia, nystagmus, optic-atrophy, ataxia, and encephalopathy prompts. |
| [679](IEMBASE-0679-NDUFAF3_complex_I_assembly_factor_deficiency-2026-07-07.md) | NDUFAF3-related complex I assembly factor 3 deficiency | CANDIDATE | Reject COX6A2 complex IV candidate; true NDUFAF3/MC1DN18 gap with neonatal/infantile complex I deficiency, lactate, leukomalacia, perinatal death, respiratory failure, hypotonia, and optic atrophy. |
| [680](IEMBASE-0680-NDUFAF4_complex_I_assembly_factor_deficiency-2026-07-07.md) | NDUFAF4-related complex I assembly factor 4 deficiency | CANDIDATE | Reject COX8A complex IV candidate; true NDUFAF4/MC1DN15 gap with neonatal/infantile complex I deficiency, lactate, Leigh syndrome, cardiomyopathy, and encephalomyopathy. |
| [681](IEMBASE-0681-NDUFAF5_complex_I_assembly_factor_deficiency-2026-07-07.md) | NDUFAF5-related complex I assembly factor 5 deficiency | CANDIDATE | Reject COX4I1 complex IV candidate; true NDUFAF5/MC1DN16 gap with broad Leigh/complex I overlap plus CSF lactate, dysmorphology, IUGR, hair/toe, sacral-pit, and movement-disorder prompts. |
| [682](IEMBASE-0682-NDUFAF6_complex_I_assembly_factor_deficiency-2026-07-07.md) | NDUFAF6-related complex I assembly factor 6 deficiency | UNMAPPED | Partial gene-level coverage in `Fanconi_Renotubular_Syndrome.yaml#FRTS5`, but exact MC1DN17 Leigh/striatal-necrosis phenotype remains under-covered. |
| [683](IEMBASE-0683-FOXRED1_complex_I_deficiency-2026-07-07.md) | FOXRED1-related mitochondrial complex I deficiency, nuclear type 19 | CANDIDATE | Reject PET117 complex IV candidate; true FOXRED1/MC1DN19 gap with decreased complex I activity, lactate, Leigh syndrome, hypertrophic cardiomyopathy, cerebellar atrophy, and pulmonary hypertension. |

## Batch 58

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [684](IEMBASE-0684-TMEM126B_complex_I_deficiency-2026-07-07.md) | TMEM126B-related transmembrane protein 126B deficiency | CANDIDATE | Reject COX11 complex IV candidate; true TMEM126B/MC1DN29 gap with decreased complex I activity, hypertrophic cardiomyopathy, myopathy, renal tubular acidosis, and exercise intolerance. |
| [685](IEMBASE-0685-NDUFV1_complex_I_deficiency-2026-07-07.md) | NDUFV1-related NADH dehydrogenase flavoprotein 1 deficiency | UNMAPPED | Partial gene-level coverage in `Leigh_Syndrome.yaml`, but no standalone NDUFV1/MC1DN4 target; preserve lactate, brainstem/basal-ganglia lesions, cardiomyopathy, ophthalmoplegia, microcephaly, and regression prompts. |
| [686](IEMBASE-0686-NDUFV2_complex_I_deficiency-2026-07-07.md) | NDUFV2-related NADH dehydrogenase flavoprotein 2 deficiency | CANDIDATE | Reject COX6B1 complex IV candidate; true NDUFV2/MC1DN7 gap with leukodystrophy, liver dysfunction, myopathy, optic neuropathy, parkinsonism, and hypertrophic cardiomyopathy prompts. |
| [687](IEMBASE-0687-NDUFS1_complex_I_deficiency-2026-07-07.md) | NDUFS1-related NADH dehydrogenase iron-sulfur protein 1 deficiency | CANDIDATE | Reject COX8A complex IV candidate; true NDUFS1/MC1DN5 gap with lactate, cardiomyopathy, encephalopathy, hypotonia, liver dysfunction, myopathy, leukodystrophy, and optic neuropathy. |
| [688](IEMBASE-0688-NDUFS2_complex_I_deficiency-2026-07-07.md) | NDUFS2-related NADH dehydrogenase iron-sulfur protein 2 deficiency | CANDIDATE | Reject COX4I1 complex IV candidate; true NDUFS2/MC1DN6 gap with lactate, encephalopathy, hypotonia, Leigh syndrome, liver dysfunction, parkinsonism, cardiomyopathy, and myopathy. |
| [689](IEMBASE-0689-NDUFS3_complex_I_deficiency-2026-07-07.md) | NDUFS3-related NADH dehydrogenase iron-sulfur protein 3 deficiency | CANDIDATE | Reject TACO1 complex IV candidate; true NDUFS3/MC1DN8 gap with decreased complex I activity, lactate, developmental delay, encephalopathy, Leigh syndrome, and myopathy. |
| [690](IEMBASE-0690-NDUFS4_complex_I_deficiency-2026-07-07.md) | NDUFS4-related NADH dehydrogenase iron-sulfur protein 4 deficiency | UNMAPPED | Partial gene-level coverage in `Leigh_Syndrome.yaml`, but no standalone NDUFS4/MC1DN1 target; preserve complex I/III activity, glucose, lactate, basal-ganglia, failure-to-thrive, hypotonia, cardiomyopathy, and Leigh prompts. |
| [691](IEMBASE-0691-NDUFS6_complex_I_deficiency-2026-07-07.md) | NDUFS6-related NADH dehydrogenase iron-sulfur protein 6 deficiency | CANDIDATE | Reject PET117 complex IV candidate; true NDUFS6/MC1DN9 gap with severe multisystem complex I disease, cardiomyopathy, basal-ganglia, hypotonia, lactic-acidosis, and failure-to-thrive prompts. |
| [692](IEMBASE-0692-NDUFS7_complex_I_deficiency-2026-07-07.md) | NDUFS7-related NADH dehydrogenase iron-sulfur protein 7 deficiency | CANDIDATE | Reject COX10 complex IV candidate; true NDUFS7/MC1DN3 gap with lactate, ataxia, epilepsy, feeding difficulty, liver dysfunction, myopathy, cardiomyopathy, encephalopathy, and Leigh prompts. |
| [693](IEMBASE-0693-NDUFS8_complex_I_deficiency-2026-07-07.md) | NDUFS8-related NADH dehydrogenase iron-sulfur protein 8 deficiency | CANDIDATE | Reject COX11 complex IV candidate; true NDUFS8/MC1DN2 gap with decreased complex I activity, Leigh syndrome, ataxia, dysarthria, hypotonia, cardiomyopathy, myopathy, and progressive external ophthalmoplegia. |

## Batch 59

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [694](IEMBASE-0694-NDUFA1_complex_I_deficiency-2026-07-07.md) | NDUFA1-related NADH dehydrogenase alpha subcomplex subunit 1 deficiency | CANDIDATE | Reject PET100 complex IV candidate; true NDUFA1/MC1DN12 gap with X-linked inheritance, decreased complex I activity, lactate, epilepsy, hypotonia, lactic acidosis, psychomotor retardation, basal-ganglia MRI abnormalities, and Leigh syndrome. |
| [695](IEMBASE-0695-NDUFA2_complex_I_deficiency-2026-07-07.md) | NDUFA2-related NADH dehydrogenase alpha subcomplex subunit 2 deficiency | CANDIDATE | Reject COX10 complex IV candidate; true NDUFA2/MC1DN13 gap with decreased complex I activity, lactate, lactic acidosis, Leigh syndrome, and leukoencephalopathy; source OMIM:256000 should be reviewed against expected OMIM:618235. |
| [696](IEMBASE-0696-NDUFA4_COXFA4_deficiency-2026-07-07.md) | NDUFA4-related cytochrome c oxidase subunit NDUFA4 (COXFA4) deficiency | MAPPED | Correct exact mapping to `COXFA4-Related_COX_Deficiency.yaml`; DisMech is strong for corrected complex IV mechanism and lactate/Leigh identity, while IEMbase adds alanine, CSF lactate, FTT, regression, neuropathy, optic, renal, respiratory, dystonia, and hypertension prompts. |
| [697](IEMBASE-0697-NDUFA9_complex_I_deficiency-2026-07-07.md) | NDUFA9-related NADH dehydrogenase alpha subcomplex subunit 9 deficiency | CANDIDATE | Reject COX11 complex IV candidate; true NDUFA9/MC1DN26 gap with decreased complex I activity, lactate, brain/brainstem MRI disease, dysarthria, dysphagia, lactic acidosis, Leigh syndrome, dystonia, and retinitis pigmentosa; source OMIM:256000 should be reviewed against expected OMIM:618247. |
| [698](IEMBASE-0698-NDUFA10_complex_I_deficiency-2026-07-07.md) | NDUFA10-related NADH dehydrogenase alpha subcomplex subunit 10 deficiency | CANDIDATE | Reject COX16 complex IV candidate; true NDUFA10/MC1DN22 gap with decreased complex I activity, lactate, lactic acidosis, psychomotor retardation, basal-ganglia MRI abnormalities, hypertrophic cardiomyopathy, hypotonia, and Leigh syndrome. |
| [699](IEMBASE-0699-NDUFA11_complex_I_deficiency-2026-07-07.md) | NDUFA11-related NADH dehydrogenase alpha subcomplex subunit 11 deficiency | CANDIDATE | Reject COA3 complex IV candidate; true NDUFA11/MC1DN14 gap with decreased complex I activity, lactate, cardiomyopathy, encephalopathy, and a source lactic-acidosis marker anomaly. |
| [700](IEMBASE-0700-NDUFA12_complex_I_deficiency-2026-07-07.md) | NDUFA12-related NADH dehydrogenase alpha subcomplex subunit 12 deficiency | CANDIDATE | Reject COX11 complex IV candidate; true NDUFA12/MC1DN23 gap with decreased complex I activity, growth retardation, Leigh syndrome, psychomotor retardation, dystonia, and hypotonia. |
| [701](IEMBASE-0701-NDUFA13_complex_I_deficiency-2026-07-07.md) | NDUFA13-related NADH dehydrogenase alpha subcomplex subunit 13 deficiency | CANDIDATE | Reject TACO1 complex IV candidate; true NDUFA13/MC1DN28 gap with decreased complex I activity, lactate, cerebellar atrophy, developmental delay, encephalopathy, feeding difficulties, lactic acidosis, and hypotonia. |
| [702](IEMBASE-0702-NDUFB3_complex_I_deficiency-2026-07-07.md) | NDUFB3-related NADH dehydrogenase beta subcomplex subunit 3 deficiency | CANDIDATE | Reject COX18 complex IV candidate; true NDUFB3/MC1DN25 gap with decreased complex I activity, lactate, developmental delay, encephalopathy, hypotonia, myopathy, and lactic acidosis; source OMIM:252010 should be reviewed against expected OMIM:618246. |
| [703](IEMBASE-0703-NDUFB9_complex_I_deficiency-2026-07-07.md) | NDUFB9-related NADH dehydrogenase beta subcomplex subunit 9 deficiency | CANDIDATE | Reject FASTKD5 complex IV candidate; true NDUFB9/MC1DN24 gap with decreased complex I activity, lactate, perinatal death, hypotonia, and lactic acidosis; source OMIM:252010 should be reviewed against expected OMIM:618245. |

## Batch 60

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [704](IEMBASE-0704-NDUFB11_complex_I_deficiency-2026-07-07.md) | NDUFB11-related NADH dehydrogenase beta subcomplex subunit 11 deficiency | CANDIDATE | Reject COX10 complex IV candidate; true NDUFB11/MC1DN30 or NDUFB11/LSDMCA3 gap with decreased complex I activity, lactate, sideroblastic anemia, cardiomyopathy, microphthalmia, perinatal death, and lactic acidosis; source OMIM:252010 should be reviewed against MONDO's NDUFB11/LSDMCA3 OMIM:300952 context. |
| [705](IEMBASE-0705-MT-ND1_complex_I_deficiency-2026-07-07.md) | MT-ND1-related NADH dehydrogenase core subunit 1 deficiency | UNMAPPED | True MT-ND1 complex I gap with decreased complex I activity, lactate, exercise intolerance, LHON, hypertrophic cardiomyopathy, dystonia, MELAS-like features, myopathy, and spasticity; reject weak PDH E1-beta candidate. |
| [706](IEMBASE-0706-MT-ND2_complex_I_deficiency-2026-07-07.md) | MT-ND2-related NADH dehydrogenase core subunit 2 deficiency | UNMAPPED | True MT-ND2 complex I gap with decreased complex I activity, lactate, low-to-normal glucose, exercise intolerance, LHON, Leigh syndrome, and ragged red fibers; reject weak PDH E1-beta candidate. |
| [707](IEMBASE-0707-MT-ND3_complex_I_deficiency-2026-07-07.md) | MT-ND3-related NADH dehydrogenase core subunit 3 deficiency | UNMAPPED | True MT-ND3 complex I gap with decreased complex I activity, lactate, dystonia, epilepsy, abnormal eye movements, LHON, neuropathy, encephalopathy, Leigh syndrome, myopathy, and optic atrophy; reject weak PDH E1-beta candidate. |
| [708](IEMBASE-0708-MT-ND4_complex_I_deficiency-2026-07-07.md) | MT-ND4-relatedNADH dehydrogenase core subunit 4 deficiency | UNMAPPED | True MT-ND4 complex I gap with decreased complex I activity, lactate, dystonia, LHON, adult MELAS-like features, and Leigh syndrome; reject weak PDH E1-beta candidate and preserve the source-label spacing anomaly. |
| [709](IEMBASE-0709-MT-ND4L_complex_I_deficiency-2026-07-07.md) | MT-ND4L-related NADH dehydrogenase core subunit 4L deficiency | UNMAPPED | True MT-ND4L complex I/LHON gap with decreased complex I activity and adolescent/adult LHON; reject weak PDH E1-beta candidate. |
| [710](IEMBASE-0710-MT-ND5_complex_I_deficiency-2026-07-07.md) | MT-ND5-related NADH dehydrogenase core subunit 5 deficiency | UNMAPPED | Partial MT-ND5 context exists in Leigh and MELAS entries, but exact MT-ND5 complex I deficiency remains missing; preserve complex I activity, lactate, LHON, Leigh, MELAS-like, source-spelled MERFF-like, renal failure, and myopathy prompts. |
| [711](IEMBASE-0711-MT-ND6_complex_I_deficiency-2026-07-07.md) | MT-ND6-related NADH dehydrogenase core subunit 6 deficiency | UNMAPPED | True MT-ND6 complex I gap with decreased complex I activity, lactate, dystonia, lactic acidosis, LHON, MELAS-like features, stroke-like episodes, epilepsy, Leigh syndrome, and optic atrophy; reject weak PDH E1-beta candidate. |
| [712](IEMBASE-0712-TTC19_complex_III_deficiency-2026-07-07.md) | TTC19-related Mitochondrial complex III deficiency, nuclear type 2 | CANDIDATE | Reject COX11 complex IV candidate; true TTC19/MC3DN2 complex III gap with lactate, low-to-normal glucose, hypoglycemia, metabolic acidosis, basal ganglia MRI abnormalities, developmental delay, and gait ataxia. |
| [714](IEMBASE-0714-UQCC3_complex_III_deficiency-2026-07-07.md) | UQCC3-related Mitochondrial complex III deficiency, nuclear type 9 | CANDIDATE | Reject PET117 complex IV candidate; true UQCC3/MC3DN9 complex III gap with lactate, developmental delay, and short stature. |

## Batch 61

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [715](IEMBASE-0715-LYRM7_complex_III_deficiency-2026-07-07.md) | LYRM7-related Mitochondrial complex III deficiency, nuclear type 8 | CANDIDATE | Reject TACO1 complex IV candidate; true LYRM7/MC3DN8 complex III gap with lactate, cavitating leukodystrophy, developmental delay, episodic encephalopathy, hypotonia, and possible perinatal death. |
| [716](IEMBASE-0716-UQCRB_complex_III_deficiency-2026-07-07.md) | UQCRB-related Mitochondrial complex III deficiency, nuclear type 3 | CANDIDATE | Reject COX10 complex IV candidate; true UQCRB/MC3DN3 complex III gap with decreased complex III activity, lactate, epilepsy, growth retardation, intellectual disability, cardiomyopathy, encephalopathy, exercise intolerance, lactic acidosis, and myopathy. |
| [717](IEMBASE-0717-UQCRQ_complex_III_deficiency-2026-07-07.md) | UQCRQ-related Mitochondrial complex III deficiency, nuclear type 4 | CANDIDATE | Reject SCO1 complex IV candidate; true UQCRQ/MC3DN4 complex III gap with low-to-normal glucose, lactate, basal ganglia MRI abnormalities, intellectual disability, loss of speech, and extrapyramidal signs. |
| [719](IEMBASE-0719-COA3_COX_deficiency-2026-07-07.md) | COA3-related Cytochrome c oxidase assembly factor 3 deficiency | UNMAPPED | False negative; resolve to exact `COA3-Related_COX_Deficiency.yaml`, with IEMbase adding developmental delay on top of local neuropathy, exercise intolerance, obesity, short stature, and COX1-coupling mechanism. |
| [720](IEMBASE-0720-COA5_COX_deficiency-2026-07-07.md) | COA5-related Cytochrome c oxidase assembly factor 5 deficiency | CANDIDATE | Reject COX15/type 2 candidate; true COA5 fatal infantile COX deficiency type 3 gap with neonatal cardiomyopathy and perinatal death. |
| [721](IEMBASE-0721-COA6_COX_deficiency-2026-07-07.md) | COA6-related Cytochrome c oxidase assembly factor 6 deficiency | CANDIDATE | Reject COX15/type 2 candidate; true COA6 fatal infantile COX deficiency type 4 gap with neonatal/infantile lactate elevation, cardiomyopathy, and perinatal death. |
| [722](IEMBASE-0722-COA7_COX_deficiency-2026-07-07.md) | COA7-related Cytochrome c oxidase assembly factor 7 deficiency | UNMAPPED | Reject COA3 as exact; true COA7 complex IV assembly gap with ataxia, developmental delay, peripheral neuropathy, and leukodystrophy. |
| [723](IEMBASE-0723-COX10_COX_deficiency-2026-07-07.md) | COX10-related Cytochrome c oxidase assembly factor 10 deficiency | UNMAPPED | False negative; resolve to exact `COX10-Related_COX_Deficiency.yaml`, preserving source alternate-name anomaly and IEMbase glucose, hemoglobin/anemia, cardiomyopathy, renal, developmental, and hypotonia prompts. |
| [724](IEMBASE-0724-COX14_COX_deficiency-2026-07-07.md) | COX14-related Cytochrome c oxidase assembly factor 14 deficiency | UNMAPPED | False negative; resolve to exact `COX14-Related_COX_Deficiency.yaml`, with IEMbase adding explicit cardiomyopathy and perinatal-death prompts to local fatal neonatal lactic acidosis and COX I assembly mechanism. |
| [725](IEMBASE-0725-COX15_COX_deficiency-2026-07-07.md) | COX15-related Cytochrome c oxidase assembly factor 15 deficiency | MAPPED | Correct exact mapping to `COX15-Related_COX_Deficiency.yaml`; IEMbase adds age-banded lactate, basal ganglia MRI, hypotonia, Leigh, perinatal-death, developmental-delay, and epilepsy prompts. |

## Batch 62

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [726](IEMBASE-0726-COX20_COX_deficiency-2026-07-07.md) | COX20-related Cytochrome c oxidase assembly factor 20 deficiency | UNMAPPED | False negative; resolve to exact `COX20-Related_COX_Deficiency.yaml`, with IEMbase adding age-banded normal-to-high lactate to local ataxia, hypotonia, dystonia, dysarthria, areflexia, sensory neuropathy, and COX2-maturation mechanism. |
| [727](IEMBASE-0727-SCO1_complex_IV_deficiency-2026-07-07.md) | SCO1-related Mitochondrial complex IV deficiency | MAPPED | Correct exact mapping to `SCO1-Related_COX_Deficiency.yaml`; IEMbase adds alanine, dicarboxylic acids, CSF/plasma/urine lactate, brain atrophy, hypertrophic cardiomyopathy, neonatal hepatic/respiratory/feeding features, and perinatal-death prompts. |
| [728](IEMBASE-0728-SCO2_fatal_infantile_cardioencephalomyopathy-2026-07-07.md) | SCO2-related Myopia 6 | MAPPED | Correct for the fatal infantile cardioencephalomyopathy alternate identity, but preserve the source primary-label caveat; IEMbase adds detailed neurologic, neuromuscular, respiratory, ocular-motor, and age-banded lactate prompts. |
| [729](IEMBASE-0729-SURF1_Leigh_syndrome-2026-07-07.md) | SURF1-related COX IV deficiency | UNMAPPED | False negative; resolve to exact `SURF1-Related_Leigh_Syndrome.yaml`, with IEMbase adding basal-ganglia/brainstem MRI, hypertrichosis, ophthalmoplegia, tremor, nystagmus, feeding/vomiting, cardiomyopathy, optic, respiratory, and perinatal-death prompts. |
| [730](IEMBASE-0730-COX4I2_EPIDACH-2026-07-07.md) | COX4I2-related Cytochrome c oxidase subunit 4I2 deficiency | MAPPED | Correct exact EPIDACH mapping to `COX4I2-Related_Pancreatic_Insufficiency-Anemia-Hyperostosis_Syndrome.yaml`; IEMbase adds hepatomegaly, splenomegaly, and failure-to-thrive prompts while local captures anemia, hyperostosis, malabsorption, and mechanism. |
| [731](IEMBASE-0731-COX6A1_CMTD-2026-07-07.md) | COX6A1 related Cytochrome c oxidase subunit 6A1 deficiency | UNMAPPED | Reject COX6A2 as exact; true COX6A1/recessive intermediate Charcot-Marie-Tooth disease type D gap with hearing loss and progressive polyneuropathy. |
| [732](IEMBASE-0732-COX6B1_COX_deficiency-2026-07-07.md) | COX6B1-related Cytochrome c oxidase subunit 6B1 deficiency | UNMAPPED | False negative; resolve to exact `COX6B1-Related_COX_Deficiency.yaml`, with IEMbase adding lactate, leukodystrophy, myopathy, and epilepsy prompts to local encephalopathy, hydrocephalus, cardiomyopathy, and structural-subunit mechanism. |
| [733](IEMBASE-0733-COX7B_linear_skin_defects-2026-07-07.md) | COX7B-related Cytochrome c oxidase subunit 7B deficiency | UNMAPPED | Reject COX6B1 as exact; true COX7B/linear skin defects with multiple congenital anomalies 2 gap with X-linked inheritance, microcephaly, short stature, and linear skin defects. |
| [734](IEMBASE-0734-COX8A_COX_deficiency-2026-07-07.md) | COX8A-related Cytochrome c oxidase subunit 8A deficiency | UNMAPPED | False negative; resolve to exact `COX8A-Related_COX_Deficiency.yaml`, with IEMbase adding microcephaly, developmental delay, and pulmonary hypertension prompts to local epilepsy, leukodystrophy, Leigh-like syndrome, and structural-subunit mechanism. |
| [735](IEMBASE-0735-MT-CO1_COX_deficiency-2026-07-07.md) | MT-CO1-related Cytochrome c oxidase subunit 1 deficiency | UNMAPPED | Reject COX4I1 as exact; true MT-CO1 mtDNA-encoded complex IV gap with alanine, rhabdomyolysis, stroke-like episodes, epilepsy, and muscle weakness; review source inheritance before modeling. |

## Batch 63

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [736](IEMBASE-0736-MT-CO2_COX_deficiency-2026-07-07.md) | MT-CO2-related Cytochrome c oxidase subunit 2 deficiency | UNMAPPED | Reject COX4I1 as exact; true MT-CO2 mtDNA-encoded complex IV gap with age-banded lactate, myopathy, muscle weakness, cardiomyopathy, developmental delay, and retinopathy prompts. |
| [737](IEMBASE-0737-MT-CO3_COX_deficiency-2026-07-07.md) | MT-CO3-related Cytochrome c oxidase subunit 3 deficiency | UNMAPPED | Reject COX4I1 as exact; true MT-CO3 mtDNA-encoded complex IV gap with lactate, myopathy, weakness, possible Leigh syndrome, and psychomotor-delay prompts. |
| [738](IEMBASE-0738-ATPAF2_complex_V_deficiency-2026-07-07.md) | ATPAF2-related Mitochondrial ATP synthase F1 assembly factor 2 deficiency | CANDIDATE | Reject SURF1 complex IV candidate; true ATPAF2 complex V assembly gap with neonatal organic acids, lactate, neuroimaging, renal/hepatic, dysmorphology, seizure, feeding/FTT, and perinatal-death prompts. |
| [739](IEMBASE-0739-ATP5F1A_complex_V_deficiency-2026-07-07.md) | ATP5F1A-related Mitochondrial ATP synthase F1 subunit alpha deficiency | CANDIDATE | Reject SCO1 complex IV candidate; true ATP5F1A complex V gap with alanine, asymmetric white matter lesions, irritability, nystagmus, hypotonia, microcephaly, and perinatal-death prompts. |
| [740](IEMBASE-0740-ATP5F1E_complex_V_deficiency-2026-07-07.md) | ATP5F1E-related Mitochondrial ATP synthase F1 subunit epsilon deficiency | CANDIDATE | Reject COX10 complex IV candidate; true ATP5F1E complex V gap with adult lactate, hypertrophic cardiomyopathy, hypotonia, polyneuropathy, and psychomotor-delay prompts. |
| [741](IEMBASE-0741-MT-ATP6_NARP_complex_V_deficiency-2026-07-07.md) | MT-ATP6-related Mitochondrial ATP synthase F0 subunit 6 deficiency | UNMAPPED | False negative; resolve primarily to `NARP_syndrome.yaml`, with `Myopathy_Lactic_Acidosis_and_Sideroblastic_Anemia.yaml` as MLASA3 context and IEMbase adding broad NARP/MILS, sideroblastic anemia, cardiomyopathy, EEG, stroke-like, ocular, retinal, neuropathy, and lactate prompts. |
| [742](IEMBASE-0742-MT-ATP8_complex_V_deficiency-2026-07-07.md) | MT-ATP8-related Mitochondrial ATP synthase F0 subunit 8 deficiency | UNMAPPED | Reject HMGCS candidate; true MT-ATP8 complex V gap with partial MT-ATP6/8 context in `NARP_syndrome.yaml`, preserving adolescent neurologic, visual, neuropathy, cardiomyopathy, and lactate prompts. |
| [744](IEMBASE-0744-MT-CYB_cytochrome_b_deficiency-2026-07-07.md) | MT-CYB-related Mitochondrial cytochrome b deficiency | UNMAPPED | Reject HMGCS candidate; true MT-CYB mtDNA-encoded complex III gap with lactate, 3-methylglutaconic acid, CK/transaminases, exercise intolerance, proximal weakness, neuropathy, seizures, neuroimaging, ocular/auditory, gastrointestinal, and cardiomyopathy prompts. |
| [745](IEMBASE-0745-CYC1_complex_III_deficiency-2026-07-07.md) | CYC1-related Mitochondrial cytochrome c1 deficiency | CANDIDATE | Reject COX4I1 complex IV candidate; true CYC1 complex III nuclear type 6 gap with lactate, hyperammonemia, lactic acidosis, episodic encephalopathy, seizures, liver failure, FTT, and hyperglycemia prompts. |
| [746](IEMBASE-0746-CYCS_thrombocytopenia_4-2026-07-07.md) | CYCS-related Mitochondrial cytochrome c deficiency | UNMAPPED | False negative; resolve to exact `CYCS-Related_Thrombocytopenia.yaml`, preserving the source label caveat and low thrombocytes/thrombocytopenia phenotype while local adds CYCS respiratory/apoptosis and megakaryocyte-release mechanism. |

## Batch 64

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [747](IEMBASE-0747-HCCS_linear_skin_defects_type_1-2026-07-07.md) | HCCS-related Holocytochrome c synthase deficiency | UNMAPPED | Reject HMGCS2 ketogenesis candidate; true HCCS / linear skin defects with multiple congenital anomalies type 1 gap with ocular, skin, neurologic, cardiac, growth, and severe survival prompts. |
| [748](IEMBASE-0748-ACSL4_X_linked_intellectual_disability_63-2026-07-07.md) | ACSL4-related Long-chain fatty acid-CoA ligase 4 deficiency | UNMAPPED | Reject VLCAD candidate; true ACSL4 / X-linked intellectual disability 63 gap with decreased enzyme activity in fibroblasts and white blood cells plus intellectual disability. |
| [749](IEMBASE-0749-AGPAT2_congenital_generalized_lipodystrophy_1-2026-07-07.md) | AGPAT2-related Lysophosphatidic acid acyltransferase deficiency | MAPPED | Correct exact mapping to `Berardinelli_Seip_Congenital_Lipodystrophy.yaml`; local CGL1/AGPAT2 coverage captures lipodystrophy, insulin resistance/diabetes, hypertriglyceridemia, hepatomegaly, steatosis, and acylglycerol mechanism. |
| [750](IEMBASE-0750-LPIN1_recurrent_rhabdomyolysis-2026-07-07.md) | LPIN1-related Lipin 1 deficiency | UNMAPPED | Reject multiple pterygium candidate; true LPIN1 recurrent rhabdomyolysis gap with very high CK, myoglobinuria, muscle cramps, episodic/exercise-induced rhabdomyolysis, acute renal failure, and possible death. |
| [751](IEMBASE-0751-LPIN2_Majeed_syndrome-2026-07-07.md) | LPIN2-related Lipin 2 deficiency | UNMAPPED | True LPIN2 / Majeed syndrome gap with inflammatory bone disease, recurrent fever, psoriasiform dermatitis, microcytic/dyserythropoietic anemia, neutropenia, hepatosplenomegaly, jaundice, ESR, and transaminase prompts. |
| [752](IEMBASE-0752-DGAT1_congenital_diarrhea_7-2026-07-07.md) | DGAT1-related Diacylglycerol acyltransferase deficiency | UNMAPPED | Reject Travelers' diarrhea candidate; true DGAT1 / congenital diarrhea type 7 gap with chronic diarrhea, protein-losing enteropathy, hypoalbuminemia, low IgG, immunodeficiency, recurrent infection, anemia, acidosis, FTT, and transaminase prompts. |
| [753](IEMBASE-0753-ABHD5_Chanarin_Dorfman_syndrome-2026-07-07.md) | ABHD5-related 1-Acylglycerol-3-phosphate O-acyltransferase deficiency | AMBIGUOUS | Exact local coverage exists, best resolved to `Dorfman_Chanarin_Disease.yaml`; `Triglyceride_Storage_Disease_Type_1.yaml` appears duplicate/synonymous and should be reconciled while preserving leukocyte vacuole, short stature, and ID prompts. |
| [754](IEMBASE-0754-PNPLA2_neutral_lipid_storage_myopathy-2026-07-07.md) | PNPLA2-related Adipose triglyceride lipase deficiency | MAPPED | Correct exact mapping to `Neutral_Lipid_Storage_Myopathy.yaml`; local core PNPLA2/NLSDM coverage is strong for myopathy, hyperCKemia, lipid storage, cardiomyopathy, and ATGL mechanism, with hepatic/metabolic/Jordans prompts to check. |
| [755](IEMBASE-0755-PLIN1_familial_partial_lipodystrophy_4-2026-07-07.md) | PLIN1-related Perilipin 1 deficiency | UNMAPPED | False negative/partial coverage via `Familial_Partial_Lipodystrophy.yaml` FPLD4 subtype; local group-level FPLD coverage captures core lipodystrophy/metabolic features but lacks PLIN1-specific cholesterol, low BMI, cushingoid, ovarian failure, and stroke prompts. |
| [756](IEMBASE-0756-LIPE_familial_partial_lipodystrophy_6-2026-07-07.md) | LIPE-related Hormone-sensitive lipase deficiency | UNMAPPED | False negative/partial coverage via `Familial_Partial_Lipodystrophy.yaml` FPLD6 subtype; local group-level FPLD coverage captures core lipodystrophy/metabolic features but needs LIPE-specific CK, cholesterol, low BMI, and adult-onset prompts. |

## Batch 65

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [759](IEMBASE-0759-PTDSS1_Lenz_Majewski_syndrome-2026-07-08.md) | PTDSS1-related Phosphatidylserine synthase 1 superactivity | AMBIGUOUS | Exact disease-file coverage in `Lenz-Majewski_hyperostotic_dwarfism.yaml`; ambiguity reflects local Classic/Attenuated subtype matches, while IEMbase adds detailed skeletal, craniofacial, genitourinary, gastrointestinal, and neurodevelopmental prompts. |
| [760](IEMBASE-0760-PLA2G6_NBIA2A_PLAN-2026-07-08.md) | PLA2G6-related Phospholipase A2 group 6 deficiency | MAPPED | Correct mapping to `Neurodegeneration_With_Brain_Iron_Accumulation.yaml` PLAN subtype, with `Adult_Onset_Dystonia_Parkinsonism.yaml` as narrower spectrum context; IEMbase adds ocular, electrophysiology, seizure, peripheral nerve, and neuroaxonal-dystrophy prompts. |
| [761](IEMBASE-0761-DDHD1_spastic_paraplegia_28-2026-07-08.md) | DDHD1-related Phosphatidic acid-preferring phospholipase 1 deficiency | UNMAPPED | Reject SCYL1/CALFAN candidate; true DDHD1/SPG28 gap with spastic paraparesis, ataxia, polyneuropathy, retinal/cone-rod dystrophy, optic atrophy, intellectual disability, basal-ganglia, and brain-iron prompts. |
| [762](IEMBASE-0762-DDHD2_spastic_paraplegia_54-2026-07-08.md) | DDHD2-related Phosphatidic acid-preferring phospholipase 2 deficiency | UNMAPPED | Reject ALDH18A1/SPG9 candidate; true DDHD2/SPG54 gap with developmental delay, behavioral disorder, microcephaly, spastic paraparesis, pyramidal signs, bulbar dysfunction, abnormal eye movements, brainstem/cerebellar/corpus-callosum MRI prompts, and source OMIM review needed. |
| [763](IEMBASE-0763-PNPLA6_spastic_paraplegia_39_spectrum-2026-07-08.md) | PNPLA6-related Spastic paraplegia type 39 | UNMAPPED | False negative/partial coverage via `Boucher-Neuhauser_Syndrome.yaml`, which is locally curated as a PNPLA6 spectrum entry including SPG39; preserve GH deficiency, hypothyroidism, chorioretinal degeneration, hypogonadotropic hypogonadism, neuropathy, spasticity, and ataxia prompts. |
| [764](IEMBASE-0764-CYP2U1_spastic_paraplegia_56-2026-07-08.md) | CYP2U1-related Spastic paraplegia 56 | CANDIDATE | Reject GBA2/SPG46 candidate; true CYP2U1/SPG56 gap with CSF 5-MTHF, basal-ganglia calcification, pigmentary maculopathy, thin corpus callosum, dystonia, neuropathy, intellectual disability, psychomotor regression, and spastic paraplegia prompts. |
| [765](IEMBASE-0765-ABHD12_PHARC_syndrome-2026-07-08.md) | ABHD12-related Polyneuropathy, hearing loss, ataxia, retinitis pigmentosa, and cataract syndrome | UNMAPPED | False negative; exact local coverage exists in `PHARC_syndrome.yaml`, which covers ABHD12, lysophosphatidylserine mechanism, peripheral neuropathy, hearing loss, ataxia, retinitis pigmentosa, and cataract. |
| [766](IEMBASE-0766-TBXAS1_Ghosal_hematodiaphyseal_syndrome-2026-07-08.md) | TBXAS1-related Thromboxane synthase deficiency | UNMAPPED | Reject HMGCS2 ketogenesis candidate; true TBXAS1/Ghosal hematodiaphyseal syndrome gap with diaphyseal/metaphyseal thickening, anemia, bone pain/swelling, thrombocytopenia, leukocytosis, splenomegaly, and cutis verticis gyrata prompts. |
| [767](IEMBASE-0767-HPGD_primary_hypertrophic_osteoarthropathy_1-2026-07-08.md) | HPGD-related 15-Hydroxy-prostaglandin dehydrogenase deficiency | CANDIDATE | Accept `Primary_Hypertrophic_Osteoarthropathy.yaml` PHOAR1 subtype as exact local coverage; concordant for HPGD/PGE2 mechanism and PHO triad, with IEMbase normal PGE-M conflicting with local decreased PHOAR1 PGE-M evidence and needing review. |
| [768](IEMBASE-0768-SLCO2A1_primary_hypertrophic_osteoarthropathy_2-2026-07-08.md) | SLCO2A1-related Prostaglandin transporter deficiency | CANDIDATE | Accept `Primary_Hypertrophic_Osteoarthropathy.yaml` PHOAR2 subtype as exact local coverage; concordant for SLCO2A1, high urinary PGE2/PGE-M, PHO triad, anemia, myelofibrosis, and peptic ulcer, with chronic gastritis as a completeness prompt. |

## Batch 66

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [769](IEMBASE-0769-TREX1_Aicardi_Goutieres_syndrome_1-2026-07-08.md) | TREX1-related 3-prime repair exonuclease 1 deficiency | AMBIGUOUS | Exact subtype coverage in `Aicardi_Goutieres_Syndrome.yaml` subtype Aicardi-Goutieres syndrome 1; ambiguity reflects disease-level plus subtype match, with CSF neopterin, feeding, sleep, startle, platelet, and optional cardiopulmonary/ocular rows as prompts. |
| [770](IEMBASE-0770-RNASEH2B_Aicardi_Goutieres_syndrome_2-2026-07-08.md) | RNASEH2B-related ribonuclease H2 subunit B deficiency | AMBIGUOUS | Exact subtype coverage in `Aicardi_Goutieres_Syndrome.yaml` subtype Aicardi-Goutieres syndrome 2; preserve local RNASEH2B IFN-negative nuance while treating IEMbase CSF neopterin, feeding, sleep, startle, and platelet rows as prompts. |
| [773](IEMBASE-0773-RNASET2_cystic_leukoencephalopathy-2026-07-08.md) | RNASET2-related ribonuclease T2 deficiency | UNMAPPED | Reject `COA8-Related_COX_Deficiency.yaml`; true RNASET2 cystic leukoencephalopathy gap with congenital cystic leukoencephalopathy without megalencephaly, calcifications, microcephaly, spasticity, psychomotor delay, seizures, movement disorder, and hearing-loss prompts. |
| [774](IEMBASE-0774-SAMHD1_Aicardi_Goutieres_syndrome_5_SAMS-2026-07-08.md) | SAMHD1-related stenosis, aneurysm, moyamoya and stroke association | AMBIGUOUS | Exact subtype coverage in `Aicardi_Goutieres_Syndrome.yaml` subtype Aicardi-Goutieres syndrome 5; local captures SAMHD1 vasculopathy mostly in mechanism/prose, while IEMbase adds explicit stenosis, aneurysm, moyamoya, and stroke prompts. |
| [775](IEMBASE-0775-ADAR_Aicardi_Goutieres_syndrome_6-2026-07-08.md) | ADAR-related RNA-specific adenosine deaminase deficiency | AMBIGUOUS | Exact subtype coverage in `Aicardi_Goutieres_Syndrome.yaml` subtype Aicardi-Goutieres syndrome 6; IEMbase usefully highlights bilateral striatal degeneration as an ADAR-specific phenotype prompt. |
| [776](IEMBASE-0776-IFIH1_Aicardi_Goutieres_syndrome_7-2026-07-08.md) | IFIH1-related MDA5 superactivity | AMBIGUOUS | Exact subtype coverage in `Aicardi_Goutieres_Syndrome.yaml` subtype Aicardi-Goutieres syndrome 7; concordant for dominant IFIH1 gain-of-function AGS, with isolated spastic paraparesis and CSF neopterin as prompts. |
| [777](IEMBASE-0777-TMEM173_STING_associated_vasculopathy-2026-07-08.md) | TMEM173-related STING superactivity | MAPPED | Correct exact mapping to `STING_Associated_Vasculopathy_with_Onset_in_Infancy.yaml`; local captures STING1/TMEM173 gain-of-function, interferonopathy, ILD, vasculopathy, arthritis, and JAK context, while IEMbase adds immune-lab, recurrent infection, lymphadenopathy, nail, and gangrenous vasculopathy prompts. |
| [778](IEMBASE-0778-OAS1_PAPHG-2026-07-08.md) | OAS1-related 2-prime,5-prime-oligoadenylate synthetase 1 deficiency | UNMAPPED | Reject `Holocarboxylase_Synthetase_Deficiency.yaml` and do not collapse into CSF2RA/CSF2RB hereditary PAP; true OAS1/PAPHG gap with pulmonary alveolar proteinosis, hypogammaglobulinemia, viral susceptibility, leukocyte-count ambiguity, small non-foamy macrophages, and early-death prompts. |
| [779](IEMBASE-0779-ABCC6_GACI2-2026-07-08.md) | ABCC6-related generalized arterial calcification of infancy type 2 | AMBIGUOUS | Exact subtype coverage in `Arterial_Calcification_of_Infancy.yaml` subtype ABCC6-related; preserve ABCC6-vs-ENPP1 distinction and review renal/coronary/valve/joint calcification, myocardial infarction, nephrocalcinosis, and low-frequency ABCC6 rickets prompts. |
| [780](IEMBASE-0780-ENPP1_GACI1-2026-07-08.md) | ENPP1-related ectonucleotide pyrophosphatase-phosphodiesterase 1 deficiency | AMBIGUOUS | Exact subtype coverage in `Arterial_Calcification_of_Infancy.yaml` subtype ENPP1-related; local captures PPi/FGF23/rickets/hearing-loss mechanism, while IEMbase adds prenatal, dental, angioid-streak, renal/coronary/valve, myocardial infarction, and joint-calcification prompts. |

## Batch 67

| IEMbase ID | IEMbase disease | Generated mapping status | Manual conclusion |
|---:|---|---|---|
| [781](IEMBASE-0781-ENPP1_Cole_disease-2026-07-11.md) | ENPP1-related Ectonucleotide pyrophosphatase-phosphodiesterase 1 dimerization deficiency | UNMAPPED | True local gap for autosomal dominant Cole disease; reject ENPP1-related GACI because local ENPP1 coverage is recessive arterial calcification/rickets rather than dimerization-defect palmoplantar keratoderma, hypopigmented macules, calcinosis, and tendinopathy. |
| [782](IEMBASE-0782-NT5E_ACDC-2026-07-11.md) | NT5E-related Ecto-5'-nucleotidase deficiency | MAPPED | Correct exact mapping to `Hereditary_Arterial_and_Articular_Multiple_Calcification_Syndrome.yaml`; local captures CD73/adenosine/TNAP/PPi mechanism, arterial and periarticular calcification, claudication, joint disease, etidronate, and support care; IEMbase adds tendon and valve/aortic-ring prompts. |
| [783](IEMBASE-0783-SLC29A1_Augustine_null_ectopic_mineralization-2026-07-11.md) | SLC29A1-related Equilibrative nucleoside transporter 1 deficiency | UNMAPPED | True local gap for SLC29A1/ENT1 Augustine-null blood type with ectopic mineralization; reject `SLC35A2-CDG.yaml` and incidental ENT1 transporter mentions. |
| [784](IEMBASE-0784-SLC29A3_H_syndrome_familial_Rosai_Dorfman-2026-07-11.md) | SLC29A3-related Equilibrative nucleoside transporter 3 deficiency | UNMAPPED | Partial local context exists in `Rosai-Dorfman_Disease.yaml` for familial RDD/Faisalabad histiocytosis and SLC29A3, but no exact broad H-syndrome/SLC29A3-spectrum target exists; IEMbase adds endocrine, skeletal, pigmentary, deafness, and inflammatory prompts. |
| [785](IEMBASE-0785-AICDA_hyper_IgM_type_2-2026-07-11.md) | AICDA-related Activation-induced cytidine deaminase deficiency | UNMAPPED | True local gap for AICDA/HIGM2; reject ADA-SCID and generic hyper-IgM-like neighbors because local entries do not capture AICDA class-switch failure, giant germinal centers, low IgG/IgA/IgE, normal B-cell counts, and normal-to-high IgM. |
| [786](IEMBASE-0786-UNG_hyper_IgM_type_5-2026-07-11.md) | UNG-related Uracil-DNA glycosylase deficiency | UNMAPPED | True local gap for UNG/HIGM5; reject IKBKG and other hyper-IgM-like neighbors because they have different genes and mechanisms despite overlapping class-switch phenotypes. |
| [788](IEMBASE-0788-AMPD2_pontocerebellar_hypoplasia_9-2026-07-11.md) | AMPD2-related Adenosine monophosphate deaminase 2 deficiency | CANDIDATE | Reject generated `Pontocerebellar_Hypoplasia.yaml#PCH2` candidate; broad PCH context exists but no AMPD2/PCH9 subtype is modeled locally, so preserve microcephaly, seizures, psychomotor delay, and dysmorphic craniofacial prompts as a gap. |
| [789](IEMBASE-0789-AMPD3_erythrocyte_AMPD_deficiency-2026-07-11.md) | AMPD3-related Erythrocyte adenosine monophosphate deaminase 3 deficiency | UNMAPPED | True local gap and likely low-priority trait; IEMbase reports no clinical significance, so do not over-map to hereditary orotic aciduria or symptomatic purine/red-cell disorders. |
| [790](IEMBASE-0790-ADA2_DADA2-2026-07-11.md) | ADA2-related Adenosine deaminase 2 deficiency | UNMAPPED | False negative; exact local coverage exists in `Deficiency_of_Adenosine_Deaminase_2.yaml`, with concordant ADA2/CECR1, low enzyme activity, recessive inheritance, and polyarteritis-nodosa vasculopathy; Sneddon-like disease is a phenotype prompt, not a separate mapping. |
| [791](IEMBASE-0791-AK1_adenylate_kinase_deficiency-2026-07-11.md) | AK1-related Adenylate kinase 1 deficiency | UNMAPPED | True local gap for AK1 nonspherocytic hemolytic anemia with low RBC adenylate kinase activity and basophilic stippling; reject adenosine kinase deficiency, lead poisoning, and generic hemolytic anemia entries as exact coverage. |
