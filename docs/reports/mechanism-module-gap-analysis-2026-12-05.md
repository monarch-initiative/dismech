# Mechanisms that recur across disorder entries without a module

*Analysis of `kb/` at commit `cec60c685` (2026-12-05). `scripts/module_candidate_scan.py`
regenerates the counts from the candidate definitions in
`docs/reports/data/mechanism-module-candidates-2026-12-05.tsv`. Five modules have since
been created: the first four recommended below, and the fetal movement module that came
out of the phenotype factor comparison. [Modules created](#modules-created) gives the
totals, and each module's own section says what was built and linked. The counts in the
candidate tables are those of the analysed commit.*

## Summary

Of the 31,345 pathophysiology nodes in the 4,353 disorder and comorbidity entries that
have any (63 more entries have none), 5,068 (16.2%) declare `conforms_to` against one
of the 245 mechanism modules. 1,878 entries have at least one conforming node; 2,475
(57%) have none. This report asks which
mechanisms recur among the unwired nodes often enough, and as a coherent enough causal
chain, to justify a new module.

A recurrence scan over the ontology terms and names of pathophysiology nodes gave 56
scoped candidates. Thirty were reviewed node by node: the 24 with the strongest
recurrence, and then six more. None of the first 24 turned out to be covered by an
existing module, and none survived as first drafted: 17 were narrowed and 7 were split
into sibling modules, usually by direction of effect. That gave 31 proposed modules.
Sixteen are recommended for creation; they are listed below in suggested order, with the
first four having both the cleanest chains and no open scope question. Those four have
been created ([Modules created](#modules-created)). The six reviewed later gave five
more narrowed proposals and one candidate that an existing module already covers
([Six further candidates](#six-further-candidates)).

| # | Proposed module | Key conformance target | Entries matching the draft scope | Reviewed sample: entries with a true instance / entries read | Estimated conformers |
|---:|---|---|---:|---:|---:|
| 1 | `megakaryocyte_proplatelet_formation_failure` (created) | Impaired proplatelet formation and platelet release | 52 | 30 / 38 | ~30 |
| 2 | `mtdna_maintenance_defect` (created) | mtDNA depletion or multiple mtDNA deletions | 45 | 32 / 44 | ~30 |
| 3 | `thymocyte_developmental_arrest` (created) | Arrest of thymocyte development | 97 | 26 / 37 | ~35 |
| 4 | `regulatory_t_cell_suppression_failure` (created) | Loss of regulatory T cell suppressive function | 115 | 32 / 48 | ~35 |
| 5 | `unresolved_er_stress_secretory_cell_failure` | Unresolved PERK-eIF2alpha-ATF4-CHOP signaling | 182 | 32 / 44 | ~80 |
| 6 | `mitochondrial_fusion_fission_imbalance` | Altered mitochondrial fusion-fission balance | 59 | 37 / 50 | ~30 |
| 7 | `procoagulant_factor_deficiency_clot_failure` | Insufficient thrombin generation and fibrin clot | 124 | 15 / 36 | ~30 |
| 8 | `sterile_type_i_interferonopathy` | Chronic type I interferon production with a sustained interferon-stimulated gene signature | 86 | 27 / 46 | ~32 |
| 9 | `constitutive_canonical_nfkb_activation` | Constitutive IkappaBalpha degradation and RelA/p50 nuclear translocation | 108 † | 27 / 53 † | ~35 |
| 10 | `procollagen_triple_helix_misfolding` | Defective procollagen triple-helix folding and assembly | 191 | 18 / 31 | ~28 |
| 11 | `type_2_cytokine_inflammation` | IL-4/IL-5/IL-13 production by Th2 cells and ILC2s | 80 | 20 / 41 | ~25 |
| 12 | `ige_mast_cell_activation` | Mast cell degranulation and mediator release | 57 | 22 / 47 | ~18 |
| 13 | `il17_immunity_deficiency` | Deficient IL-17A/F and IL-22 production or action | 70 † | 24 / 49 † | ~18 |
| 14 | `il23_il17_type17_inflammation` | IL-17A/F and IL-22 production by type-17 lymphocytes | 70 † | 24 / 49 † | ~16 |
| 15 | `wnt_beta_catenin_destruction_complex_failure_neoplasia` | Beta-catenin stabilization and nuclear accumulation | 142 † | 16 / 37 † | ~20 |
| 16 | `homocysteine_remethylation_failure` | Methionine synthase failure | 36 | 17 / 36 | ~14 |

† The draft candidate was split into two sibling modules; these two counts are for the
draft candidate as a whole.

Fifteen further proposals clear the bar but are smaller, depend on a scope decision, or
overlap an existing module in part ([Smaller and scope-dependent
candidates](#smaller-and-scope-dependent-candidates)). The review also found nodes that
fit an existing module and are simply not wired to it, most of them under
`germinal_center_reaction` and `sustaining_proliferative_signaling` ([Wiring gaps for
existing modules](#wiring-gaps-for-existing-modules)). Twenty-six candidates have counts
but no node-level review yet ([Candidates not yet
reviewed](#candidates-not-yet-reviewed)).

The repository's phenotype factor model, which looks for missing modules from phenotype
co-occurrence, was run as an independent check. Eleven of its 20 factors line up with a
candidate here, and reading the factors against the nodes pointed to two mechanisms the
scan had not scoped: reduced fetal movement leading to congenital contractures, which 17
entries state as a step, and deficient fetal androgen action, which 12 entries state.
Both hold up when their nodes are read. The first now has a module,
`fetal_akinesia_deformation_sequence`; the second has none ([Comparison with the
phenotype factor model](#comparison-with-the-phenotype-factor-model)).

## How to read the counts

**Entries matching the draft scope** is a deterministic count. A node matches a
candidate when one of its bound GO or CL terms is in the candidate's term list or its
name matches the candidate's name pattern; the definitions are in the
[appendix](#appendix-candidate-definitions). It is an upper bound on recurrence, not a
count of conformers: a node bound to `GO:0007596` *blood coagulation* may describe a
bleeding disorder, a thrombosis, or a passing remark about a laboratory finding.

**Reviewed sample** is the node-level result. For each of the 30 reviewed candidates, up
to 62 matching nodes (at most two per entry, strongest term matches first) were read
with their descriptions, bound terms, cell types, genes and downstream edges, next to
the scope statements and node chains of the nearest existing modules. Each node was
classed as an instance of a step in the candidate chain, a trigger only, a passing
mention, the opposite direction, or a different mechanism. The table reports how many
of the entries read had at least one node classed as an instance. The reading was done
by an AI model from the entry text; it did not re-read the cited literature.
One candidate was read twice, independently, by two different models and received the
same verdict and near-identical counts.

**Estimated conformers** extrapolates the sample to the full matching set and is the
least reliable column. Treat it as an order of magnitude.

Four checks were applied to every proposal afterwards. All 402 example conformer nodes
named in this report exist under that name in the cited entry. On 2026-12-26, with the
links described under [Modules created](#modules-created) in place, 61 of them carry a
`conforms_to` and are marked in the [example list](#appendix-example-conformer-nodes);
the other 341 carry none. The names of all pathophysiology nodes in the 245 modules were
searched for each proposal's key terms, and the hits are reported in the sections below.
Open issue and pull-request titles were searched on 2026-12-05, and none proposes any of
the 56 candidates ([Related open work](#related-open-work)).

The bar applied to each candidate: one conserved mechanism that reduces to a short
causal chain with a single rate-limiting step for conformers to anchor on; at least five
entries with a true instance; not already the chain of an existing module; and not a
single-gene lesion, a generic outcome label, or a union of unrelated mechanisms that
happen to share a gene family or a phenotype. Where a candidate held both a gain and a
loss of the same pathway, it was split, because the two directions have different
consequences and a conformer must be able to say which one it is.

## Modules created

Five modules have been built from this analysis: the first four recommended below, and
the fetal movement module that came out of the phenotype factor comparison. Each has a
"Created" note in its own section, with the chain as built and the scope decisions
recorded in the module's notes. The totals are here.

| Module | Nodes | Quotations (references) | Treatments | Linked nodes | Linked entries |
|---|---:|---:|---:|---:|---:|
| `megakaryocyte_proplatelet_formation_failure` | 6 | 27 (17) | 1 | 54 | 37 |
| `mtdna_maintenance_defect` | 6 | 53 (30) | 3 | 99 | 39 |
| `thymocyte_developmental_arrest` | 8 | 70 (43) | 2 | 129 | 40 |
| `regulatory_t_cell_suppression_failure` | 6 | 36 (21) | 3 | 58 | 25 |
| `fetal_akinesia_deformation_sequence` | 8 | 52 (33) | 1 | 62 | 27 |

In all, 402 nodes in 165 entries now conform to one of the five. Three entries conform
to two of them, the thymocyte and the regulatory T cell modules:
`Combined_Immunodeficiency_Due_To_CD3gamma_Deficiency`, `LCK_Deficiency` and
`Omenn_Syndrome`.

### How the links were made

A link adds `conforms_to` to a disorder node and changes nothing else in the entry. The
nodes read for each module were those matching its candidate definition, together with
nodes found by further sweeps: entries whose causal genes are among the module's, and
entries whose text mentions a step of the chain, taken with the nodes upstream and
downstream of the match. That is why the sections below report more nodes read than the
draft scope matched. An AI model read each node with its description, bound terms,
evidence and neighbouring nodes, and proposed links. A second model then read each
proposal again in its entry and rejected it unless the node itself asserts the module
step. The first 34 megakaryocyte links were made before that second reading was used,
and were read once. No reading went back to the cited literature. A node that is an
instance was linked whether or not it binds the module node's GO term, and a node that
already conformed to another module kept that reference and gained the new one.

The modules differ on one point, which the KB has no rule for. The megakaryocyte,
thymocyte and regulatory T cell modules were linked wherever a node states the step, so
an entry that spreads a lesion over a gene node, a protein node and a signalling node
may have all three at one module node. The notes of `mtdna_maintenance_defect` ask for
one anchor per step, on the last node of the step, and the fetal movement module's
trigger was linked the same way. Neither practice is new. On `main` at commit
`31aaa706d` (2026-12-23), a later tree than the one analysed above and without any of
these links, 124 of the 2,091 entries with a `conforms_to` linked several nodes to one
module node.

### What the conformance report shows

`just check-conformance-content` compares each linked node with its module node.

| Module | Links | Share a GO term with the module node | Bind none of the module node's GO terms | Module node binds no GO term | No cell type where the module binds one |
|---|---:|---:|---:|---:|---:|
| `megakaryocyte_proplatelet_formation_failure` | 55 | 40 | 4 | 11 | 1 |
| `mtdna_maintenance_defect` | 99 | 47 | 38 | 14 | 0 |
| `thymocyte_developmental_arrest` | 129 | 50 | 39 | 40 | 59 |
| `regulatory_t_cell_suppression_failure` | 58 | 15 | 34 | 9 | 9 |
| `fetal_akinesia_deformation_sequence` | 62 | 4 | 26 | 32 | 9 |

The megakaryocyte module has 55 links on 54 nodes, because one node is linked at two
module nodes.

The links in the "Module node binds no GO term" column are that way by design. Five of
the six trigger nodes bind no GO process, because each disorder binds the molecular
function of its own lesion; the exception is the dNTP pool trigger of the mtDNA module.
A few later nodes of the chains bind no GO process either.

The "Bind none of the module node's GO terms" column is a list of leads for term
curation in the entries, and does not put the links in doubt. In 70 of its 141 links the
disorder node binds no GO process or function at all. In others it binds a more specific
term than the module does. At the key target of the mtDNA module, 14 nodes bind
`GO:0006264` *mitochondrial DNA replication* and not its parent `GO:0032042`
*mitochondrial DNA metabolic process*, which the module binds. On a node that reports
depletion and makes no claim about replication, the parent term is the more accurate
binding.

The fetal movement module shares a term with 4 of its 62 links, because the entries'
fetal movement nodes almost never bind a GO process. The module binds `GO:0050881`
*musculoskeletal movement* at the key target and `GO:0003009` *skeletal muscle
contraction* at the node before it. The 19 nodes linked at the key target, and 6 of the
10 linked at the node before it, are the place to add them.

Of the 59 thymocyte links with no cell type, 36 are lesion nodes that state a gene
defect and 12 are infection-susceptibility nodes.

### Leads for curators

Reading the entries for linking turned up points in the entries themselves. None was
checked against the literature, and none was changed.

| Entry | Observation |
|---|---|
| `Congenital_Amegakaryocytic_Thrombocytopenia_2` | Three nodes (thrombopoietin loss, deficient supply, loss of MPL signalling) state one step of the megakaryocyte chain. |
| `ARPC1B_Deficiency` | No node describes the megakaryocyte cytoskeleton itself. "Megakaryocyte and Platelet Cytoskeletal Failure" reports reduced proplatelet formation and is linked at the key target; the actin lesion node, "Defective Branched Actin Nucleation", binds no cell type. |
| `Early-onset_Combined_Immunodeficiency_With_Low_Ig_Due_To_Dominant_Negative_IKAROS_Mutation` | The T-cell arrest node's only edge goes to "Increased naive T cells". |
| `Gastrointestinal_Defects_And_Immunodeficiency_Syndrome_1` | "Defective Thymopoiesis" has no upstream edge from the TTC7A lesion node. |
| `Ataxia_Telangiectasia` | The receptor gene rearrangement defect is mentioned only inside broader nodes, and no node states a thymic or thymic-output step. |
| `Evans_Syndrome` | Lists CTLA4 and LRBA as causal genes and has no node for the regulatory T cell or CTLA-4 route. |
| `IKZF2-related_Combined_Immunodeficiency` | The regulatory T cell dysfunction node has no edge to the entry's effector T cell activation node. |
| `Lethal_Congenital_Contracture_Syndrome`, `Congenital_Hypomyelinating_Neuropathy`, `SCN4A-Related_Myopathy_Autosomal_Recessive`, `ACTA1-Related_Nemaline_Myopathy`, `Centronuclear_Myopathy` | Reduced fetal movement is stated only on an edge or as a phenotype. A node for the step would conform at the key target of the fetal movement module. |
| `Camptodactyly` | The "Fetal Akinesia" node calls reduced fetal movement "the fundamental pathomechanism across arthrogryposis types" and cites no evidence, on the node or on its edge. |
| `Autosomal_Recessive_Multiple_Pterygium_Syndrome` | The fetal hypokinesia node has a causal edge to oligohydramnios. Its only evidence is a case report that lists the two findings together, and in the module's chain reduced movement leads to polyhydramnios, through impaired swallowing. |
| `DPAGT1-Congenital_Disorder_of_Glycosylation` | No edge runs from the neuromuscular transmission node to the fetal akinesia node. |
| `Mitochondrial_DNA_Depletion_Syndrome_6_Hepatocerebral_Type` | "Combined Respiratory Chain Deficiency" names no complex and no assay. With the measurement quoted it would conform at `mtdna_maintenance_defect#Tissue-Specific Combined Respiratory Chain Deficiency` and at `primary_oxphos_deficiency#OXPHOS Complex Deficiency`. |
| `Mitochondrial_Neurogastrointestinal_Encephalomyopathy`, `Progressive_External_Ophthalmoplegia_With_Mitochondrial_DNA_Deletions_Autosomal_Recessive_4` | The respiratory chain node names no complex; in the first, cytochrome c oxidase deficiency appears only in edge text, and the second says the deficiency is inferred. |
| `Sengers_syndrome` | The respiratory chain node reports complexes I and V in fibroblasts, while the edge into it from the depletion node says I, III and IV. |
| `Combined_Oxidative_Phosphorylation_Defect_Type_37` | The depletion node binds *mitochondrial DNA replication* as decreased and gives no evidence about replication. |
| `Perrault_Syndrome`, `Sensory_Ataxic_Neuropathy_Dysarthria_Ophthalmoparesis` | One node bundles the lesion, impaired replication and the mtDNA finding. Split, each part could conform at its own step. |
| `Mitochondrial_DNA_Depletion_Syndrome_7` | One node bundles the Twinkle lesion and impaired replication; depletion has its own node. |
| `Chronic_Intestinal_Pseudoobstruction` | One node bundles the thymidine phosphorylase lesion, the dNTP pool imbalance and the mtDNA deletions. |
| `Hereditary_Spastic_Paraplegia_7` | Multiple mtDNA deletions are stated in two nodes in sequence, the mitochondrial dysfunction node and the muscle node. |
| `Autosomal_Dominant_Progressive_External_Ophthalmoplegia` | One sentence of PMID:19664747 is graded `HUMAN_CLINICAL` in the entry and `OTHER` with `quote_role: BACKGROUND` in the module. It is the abstract's opening summary of what defects in these proteins "probably" lead to, and reports no observation, so the entry's grading is the one to check. |

## Recommended new modules

### 1. Megakaryocyte and proplatelet formation failure

The draft scope matches 113 nodes in 52 entries, and in 42 of those entries none of the
matching nodes is wired to a module. Thirty of the 38 entries read carry a true
instance. No node in any existing module is named for megakaryocytes, proplatelets or
thrombopoiesis.

The gap is already named in the KB. `primary_hemostatic_plug_failure`, to which 16
entries conform, limits itself in its own notes: "This module models the FUNCTIONAL
failure of a platelet that reaches the site of injury. It deliberately does NOT model
the quantitative arm - impaired thrombopoiesis, defective proplatelet formation, or
accelerated clearance producing thrombocytopenia and macrothrombocytopenia. That is a
mechanistically distinct route (megakaryocyte maturation and platelet biogenesis,
GO:0030220 platelet formation)". `cmp_sialic_acid_supply_deficiency` has one node for
accelerated clearance of hyposialylated platelets, which is a clearance route and not a
production one.

- **Chain:** Lesion in the Megakaryocyte Programme, TPO-MPL Signalling or Megakaryocyte Cytoskeleton → Defective Megakaryocyte Maturation or Proplatelet Machinery → Impaired Proplatelet Formation and Platelet Release → Reduced Platelet Output (Thrombocytopenia, Often Macrothrombocytopenia) → Bleeding Diathesis from Low Platelet Count
- **Key conformance target:** Impaired Proplatelet Formation and Platelet Release
- **Example conformers:** `ANKRD26-Related_Thrombocytopenia`, `ETV6-Related_Thrombocytopenia`, `RUNX1_Familial_Platelet_Disorder`, `Platelet-type_Bleeding_Disorder_15`, `Platelet-type_Bleeding_Disorder_19`, `TPM4-related_Platelet_Disorder`, `Thrombocytopenia_3`, `Congenital_Amegakaryocytic_Thrombocytopenia_1`, `Bernard-Soulier_Syndrome`, `Sitosterolemia` and 2 more

Transcriptional and thrombopoietin-signaling lesions (RUNX1, ETV6, ANKRD26, MPL) and
cytoskeletal lesions (MYH9, TUBB1, ACTN1, the GPIb-IX-V complex) differ at the trigger
and converge on failed proplatelet formation, so one module with two trigger classes is
enough.

**Created.** `kb/modules/megakaryocyte_proplatelet_formation_failure.yaml` now holds
this module. The chain above became six nodes. The two trigger classes are kept apart as
parallel nodes, `Defective Megakaryocyte Maturation` and `Disorganized Megakaryocyte
Cytoskeleton`, which both lead to the key target, and bleeding from thrombocytopenia is
its own final node. Every node cites evidence; the module carries 27 quotations from 17
references across its nodes, edges and one treatment entry, which records the
thrombopoietin receptor agonists. Accelerated platelet clearance, the third route named
in the note above, stays out: the module's notes list thrombocytopenia from accelerated
clearance, such as hypersplenism and the clearance of hyposialylated platelets, among
the mechanisms that must not conform.

Fifty-four nodes in 37 entries are linked to the module: 8 to the trigger node, 15 to
the maturation node, 5 to the cytoskeleton node, 24 to the key target and 3 to the
reduced-platelet-output node, with one Bernard-Soulier syndrome node linked to two. The
linked entries include three whose megakaryocyte nodes bind no GO process
(`SLC35A1-Congenital_Disorder_of_Glycosylation`, `Sitosterolemia`, `ARPC1B_Deficiency`)
and two that reached `main` after the commit analysed here
(`IKZF5-Related_Thrombocytopenia`, `GALE-Related_Syndromic_Thrombocytopenia`). Nodes
that assert the opposite direction or a different mechanism were not linked, among them
those of `Essential_Thrombocythemia`, `Primary_Myelofibrosis` and
`THPO-Related_Thrombocythemia`.

One scope question is open. The `Impaired Megakaryopoiesis` node of
`Immune_Thrombocytopenia` describes autoantibodies and cytotoxic T cells impairing
megakaryocyte maturation and platelet production, which fits the key target. The
`Suppression of Fetal Megakaryopoiesis` node of
`Fetomaternal_Alloimmune_Thrombocytopenia_1` describes maternal antibodies killing early
megakaryocytes and their progenitors while the survivors mature normally, which is
reduced platelet production by another route. In both the trigger is acquired and
immune, and the module is written for inherited lesions of the megakaryocyte, so both
were left unlinked. Admitting them would need an acquired trigger class in the module.

### 2. Mitochondrial DNA maintenance defect

The draft scope matches 73 nodes in 45 entries; 32 of the 44 entries read carry a true
instance. `primary_oxphos_deficiency` covers only the end of this chain. Its mtDNA
quantity and integrity class is a single trigger node, *Mitochondrial DNA Depletion or
Deletion*, to which 11 entries conform; it has no node for the replisome or nucleotide
supply lesion and none for replication stalling. Entries that model those steps as
separate nodes therefore wire only their depletion node; four of the twelve example
nodes below already conform to `primary_oxphos_deficiency`.

The proposal is an upstream sibling of `primary_oxphos_deficiency`, parallel to
`mitochondrial_translation_deficiency`, which already sits upstream of it in the same
way. `mitochondrial_dysfunction` is the aging-hallmark module for acquired, age-related
mtDNA damage and does not cover inherited maintenance defects.

- **Chain:** mtDNA Replisome or Mitochondrial dNTP Supply Lesion → Stalled or Error-Prone mtDNA Replication → mtDNA Depletion or Multiple mtDNA Deletions → Clonal Expansion of Deleted or Depleted Genomes Above the Biochemical Threshold → Tissue-Specific Combined Respiratory Chain Deficiency
- **Key conformance target:** mtDNA Depletion or Multiple mtDNA Deletions
- **Example conformers:** `Mitochondrial_DNA_Depletion_Syndrome_Myopathic_Form`, `Mitochondrial_Neurogastrointestinal_Encephalomyopathy`, `Mitochondrial_DNA_Depletion_Syndrome_7`, `RNASEH1-Related_Progressive_External_Ophthalmoplegia`, `Alpers-Huttenlocher_Syndrome`, `Mitochondrial_DNA_Depletion_Syndrome_3_Hepatocerebral_Type`, `Autosomal_Dominant_Progressive_External_Ophthalmoplegia`, `SUCLA2-Related_Mitochondrial_DNA_Depletion_Syndrome`, `FBXL4-Related_Mitochondrial_DNA_Depletion_Syndrome`, `Combined_Oxidative_Phosphorylation_Deficiency_33` and 2 more

The scope is nuclear-gene defects of mtDNA replication and of mitochondrial nucleotide
supply. Sporadic single large-scale deletions (Kearns-Sayre and Pearson syndromes),
age-related somatic deletions and mitochondrial translation defects are out of scope.
The respiratory chain deficiency at the end of the chain hands off to
`primary_oxphos_deficiency`. Several conformers are subtypes of one family (the
progressive external ophthalmoplegia series, the mtDNA depletion syndromes, the OPA1
phenotypes), but the distinct genes still number well over five.

**Created.** `kb/modules/mtdna_maintenance_defect.yaml` holds this module. It has six
nodes. Two parallel trigger nodes, `mtDNA Replisome Defect or Inhibition` and
`Mitochondrial dNTP Pool Insufficiency or Imbalance`, lead to
`Stalled or Error-Prone mtDNA Replication` and then to the key target,
`mtDNA Depletion or Multiple mtDNA Deletions`.
`Clonal Expansion of Deleted mtDNA Above the Biochemical Threshold` and
`Tissue-Specific Combined Respiratory Chain Deficiency` follow. The module carries 53
quotations from 30 references and three treatments, all on the nucleotide-supply arm:
deoxynucleoside substrate therapy in thymidine kinase 2 deficiency, and haematopoietic
stem cell or liver transplantation in thymidine phosphorylase deficiency. It is tagged
for toxicology as well as metabolism, because a nucleoside analogue runs the same chain
from an acquired trigger and the module cites that evidence (fialuridine, zidovudine).

The notes narrow the scope proposed above in one respect. Mitochondrial fusion and other
homeostasis genes (OPA1, MFN2, MSTO1, FBXL4, SPG7, CHCHD10, C1QBP, MICOS13, AGK) are a
boundary class: their depletion or deletion node conforms at the key target, and their
upstream nodes conform nowhere unless the entry has its own evidence that replication is
impaired. The proposal above lists the OPA1 phenotypes among the conformers without that
distinction.

The notes also set how the module shares nodes with `primary_oxphos_deficiency`. A
depletion or deletion node carries this module's key target and that module's mtDNA
trigger, and a respiratory chain node carries this module's terminal node and that
module's `OXPHOS Complex Deficiency` node. There are limits. A single large-scale
deletion (Kearns-Sayre and Pearson syndromes) keeps the `primary_oxphos_deficiency`
anchor alone. A depletion node takes the anchor here alone when its entry reports no
respiratory chain complex deficiency, which is that module's own rule for admission, or
when the entry does not place the depletion on the route to its complex deficiency.

Ninety-nine nodes in 39 entries are linked: 12 at the replisome trigger, 16 at the dNTP
pool trigger, 10 at stalled replication, 39 at the key target, 2 at clonal expansion and
20 at the terminal node. They come from 457 nodes read in 68 entries; the second reading
rejected 9 proposed links and moved 2 to another module node. Of the 59 nodes linked at
the key target or the terminal node, 35 already carried the `primary_oxphos_deficiency`
anchor and 19 gained it, each checked against that module's rules. Five depletion nodes
were left with this module's anchor alone. Four are in entries that report no complex
deficiency: `MSTO1-Related_Mitochondrial_Myopathy`, `GABA_Aminotransaminase_Deficiency`,
`Optic_Atrophy_13_With_Retinal_And_Foveal_Abnormalities` and
`Chronic_Intestinal_Pseudoobstruction`. The fifth,
`Combined_Oxidative_Phosphorylation_Defect_Type_37`, reports one, but its depletion node
has no edge to it.

### 3. Thymocyte developmental arrest and T-cell deficiency

The draft scope matches 146 nodes in 97 entries, and in 96 of them none is wired.
Twenty-six of the 37 entries read carry a true instance. No module node is named for
thymocytes, thymic selection, V(D)J recombination or the pre-T-cell receptor. This is
the largest recurring mechanism found with nothing near it.

- **Chain:** Lesion at a Thymocyte Developmental Checkpoint → Failure of Pre-TCR/TCR, Cytokine or Recombination Checkpoint Signalling → Arrest of Thymocyte Development / Failed Thymic Selection → Peripheral T-Cell Lymphopenia or Non-Functional T-Cell Pool → Loss of Cellular Immunity and T-Cell Help with Opportunistic Infection
- **Key conformance target:** Arrest of Thymocyte Development / Failed Thymic Selection
- **Example conformers:** `Immunodeficiency_18`, `Immunodeficiency_19`, `LAT_Deficiency`, `LCK_Deficiency`, `Immunodeficiency_25`, `Severe_Combined_Immunodeficiency_Due_To_DNA-PKcs_Deficiency`, `Cernunnos-XLF_deficiency`, `T-cell_Immunodeficiency_Congenital_Alopecia_and_Nail_Dystrophy`, `PAX1-Related_Otofaciocervical_Syndrome`, `Schimke_Immuno-osseous_Dysplasia` and 1 more

The entries differ at the trigger and share everything after it. In the sample the
triggers fall into four classes: pre-TCR and TCR signaling or complex assembly (10
entries; the CD3 chains, ZAP70, LAT, LCK), cytokine-receptor and other
thymocyte-intrinsic lesions (6 or more), V(D)J recombination and its repair (4), and
the thymic stroma (4; FOXN1, PAX1, CHARGE syndrome, 22q11.2 deletion). The review kept
stromal defects inside the module, since the central node does not say where in the
thymus the block sits; a module author could instead make them a sibling. Peripheral
T-cell activation defects (CARD11-BCL10-MALT1, ITK, RASGRP1, ORAI1/STIM1) are a
different mechanism and out of scope. `jak_stat_pathway_activation` models the
activation arm only, and its description assigns loss-of-function JAK3 disease (SCID)
to a separate deficiency module, which this proposal would supply. Recombination
defects also arrest B cells, which links this module to the smaller
`early_b_lymphopoiesis_arrest` proposal below.

**Created.** `kb/modules/thymocyte_developmental_arrest.yaml` holds this module, under a
shorter name than the `thymocyte_developmental_arrest_t_cell_deficiency` first proposed.
It has eight nodes. The trigger, `Lesion Disabling a Thymocyte Developmental
Checkpoint`, leads to four parallel nodes for the four trigger classes above: loss of
the interleukin-7 receptor signal, failed antigen receptor gene rearrangement, failed
pre-TCR or TCR signal transduction, and failure of the thymic epithelial niche. All four
lead to the key target, `Arrest of Thymocyte Development or Failed Thymic Selection`,
which is followed by peripheral T-cell lymphopenia and loss of cellular immunity.
Stromal defects stayed inside the module, as the niche node. The module carries 70
quotations from 43 references and two treatments: haematopoietic stem cell
transplantation, which restores thymopoiesis when the lesion is in the thymocyte, and
cultured thymus tissue implantation, which replaces the niche when the lesion is in the
stroma.

Its notes settle three scope points. Peripheral activation defects with normal thymic
output (the CARD11-BCL10-MALT1 complex, ORAI1 and STIM1) do not conform; ITK and RASGRP1
deficiency conform only on evidence of reduced thymic output. Lesions of thymic egress
or of peripheral T-cell survival, such as coronin 1A deficiency, are not an arrest, and
conform only at the peripheral lymphopenia node. Failure of negative selection that
breaks tolerance without lowering T-cell output does not conform. The notes of the
regulatory T cell module record that no module covers it yet; a central-tolerance module
(AIRE, medullary thymic epithelium) is a candidate this report did not scope.

One hundred and twenty-nine nodes in 40 entries are linked: 40 to the trigger, 28 to the
four arm nodes (2 interleukin-7 receptor, 4 rearrangement, 15 signal transduction, 7
niche), 31 to the key target, 14 to the peripheral lymphopenia node and 16 to the loss
of cellular immunity node. They come from 312 nodes read in 118 entries; the second
reading rejected 33 proposed links and moved 2 to another module node.

### 4. Regulatory T cell suppression failure

The draft scope matches 139 nodes in 115 entries, and in 113 of them none is wired.
Thirty-two of the 48 entries read carry a true instance.

Three existing modules touch regulatory T cells without modeling their failure.
`cdc1_tolerogenic_maturation` ends at the induction of antigen-specific FOXP3+ cells by
dendritic cells, which is the gain direction and a different chain.
`immune_checkpoint_blockade` shares CTLA-4 biology but models the tumor-immune cycle
under drug blockade. `molecular_mimicry_autoimmunity` starts from a cross-reactive
foreign antigen.

- **Chain:** Treg Lineage, CTLA-4 or IL-2/STAT5 Axis Lesion → Reduced Treg Number, Stability or Effector Molecule Availability → Loss of Regulatory T Cell Suppressive Function → Unrestrained Autoreactive Effector T and B Cell Activation → Loss of Peripheral Tolerance and Multi-organ Autoimmunity
- **Key conformance target:** Loss of Regulatory T Cell Suppressive Function
- **Example conformers:** `CTLA4_Haploinsufficiency`, `DEF6_Deficiency`, `CD25_Deficiency`, `IPEX_Syndrome`, `STAT5B_Deficiency`, `SOCS1_Haploinsufficiency`, `IKZF2-related_Combined_Immunodeficiency`, `Autoimmune_Hemolytic_Anemia`, `Combined_Immunodeficiency_Due_To_MALT1_Deficiency`, `Immunodeficiency_60` and 2 more

The monogenic disorders (FOXP3, CTLA4, LRBA, IL2RA, STAT5B, DEF6) are the core
conformers. Common autoimmune diseases whose entries report a regulatory T cell defect
conform only where the entry's own node asserts reduced number or function, which is a
per-entry judgement.

**Created.** `kb/modules/regulatory_t_cell_suppression_failure.yaml` holds this module.
It has six nodes. The trigger,
`Regulatory T Cell Lineage, IL-2 Receptor-STAT5 or CTLA-4 Machinery Lesion`, leads to two
parallel nodes, `Reduced Regulatory T Cell Number or Lineage Stability` and
`Reduced CTLA-4 Availability on Regulatory T Cells`. Both lead to the key target,
`Loss of Regulatory T Cell Suppressive Function`, which is followed by unrestrained
activation of autoreactive effector T and B cells and by loss of peripheral tolerance
with multi-organ autoimmunity and lymphoproliferation. The module carries 36 quotations
from 21 references and three treatments: CTLA-4 immunoglobulin fusion protein, which
replaces the missing CTLA-4 function, mTOR inhibition that spares regulatory T cells,
and haematopoietic stem cell transplantation. Its notes exclude failure of central
tolerance (AIRE deficiency, thymoma), expansion of regulatory T cells in tumours, and
lymphoproliferation from failed lymphocyte apoptosis with intact regulation, as in
autoimmune lymphoproliferative syndrome.

Fifty-eight nodes in 25 entries are linked: 9 to the trigger, 16 to the number and
stability node, 7 to the CTLA-4 node, 10 to the key target, 5 to the effector activation
node and 11 to the loss of tolerance node. They come from 205 nodes read in 132 entries;
the second reading rejected 16 proposed links and moved 2 to another module node. Most
of the common autoimmune diseases in the draft scope were not linked, because their
entries mention regulatory T cells without a node that asserts the defect.

### 5. Unresolved endoplasmic reticulum stress in secretory cells

This is the largest candidate: 204 nodes in 182 entries, 171 of them with no matching
node wired, and 32 of the 44 entries read carrying a true instance.

Existing modules model ER stress only as a step inside a tissue-specific chain.
`er_protein_storage_disease` has a node *ER Stress and Unfolded Protein Response*, but
its scope is hepatocellular storage disease ending in fibrosis, and one entry conforms
to it. `serpinopathy` is restricted to serpin polymers. `loss_of_proteostasis` is the
aging-hallmark chain from network decline to aggregation. None takes the step from ER
stress-sensor signaling to CHOP-driven death of a secretory cell as its key target.

- **Chain:** Misfolded Secretory Protein ER Retention → Unfolded Protein Response Activation → Unresolved PERK-eIF2alpha-ATF4-CHOP Signalling → ER Stress-Induced Secretory Cell Apoptosis and Dysfunction → Secretory Tissue Failure
- **Key conformance target:** Unresolved PERK-eIF2alpha-ATF4-CHOP Signalling
- **Example conformers:** `Achondrogenesis_Type_II`, `Metaphyseal_Chondrodysplasia_Schmid_Type`, `Severe_Congenital_Neutropenia_1_Autosomal_Dominant`, `Wolcott-Rallison_Syndrome`, `Wolfram_Syndrome`, `Spondyloepimetaphyseal_Dysplasia_Shohat_Type`, `Interstitial_Lung_Disease_2`, `Marinesco-Sjogren_Syndrome`, `Cataract_9_Multiple_Types`

The review narrowed the scope in three ways, and each is a decision for whoever creates
the module. It keeps the gain direction only: a sustained response to a misfolded cargo
in a professional secretory cell (chondrocyte, beta cell, type II pneumocyte, neutrophil
precursor, lens fiber cell). It leaves out loss of an arm of the response, which is the
opposite direction. It leaves out the integrated stress response reached through eIF2B
or the other eIF2alpha kinases, which would be a sibling, and ER stress from lipid or
calcium overload. The beta-cell proposal in the next section is a single-tissue instance
of this chain, and collagen misfolding (module 10) is one of its triggers.

### 6. Mitochondrial fusion-fission imbalance

The draft scope matches 73 nodes in 59 entries, and in 57 of them none is wired.
Thirty-seven of the 50 entries read assert a shift in fusion, fission or network
morphology; about 28 remain after discounting findings made only in cell models and
fragmentation secondary to another defect.

`membrane_contact_site_dysfunction` models organelle tethering and lipid transfer.
Mitofusin 2 also tethers the ER to mitochondria, so some MFN2 nodes fit either module.
`peripheral_axonal_degeneration` is a downstream consequence for the Charcot-Marie-Tooth
type 2 entries. `mitochondrial_dysfunction` does not model network morphology.

- **Chain:** Lesion in Mitochondrial Fusion or Fission Machinery or Its Regulators → Altered Mitochondrial Fusion-Fission Balance (Network Fragmentation or Hyperfusion) → Loss of Cristae Integrity, mtDNA/Nucleoid Distribution, Content Mixing and Mitochondrial Positioning → Bioenergetic Failure in High-Energy-Demand Cells → Degeneration or Dysfunction of Energy-Dependent Tissue (Long Axons, Retinal Ganglion Cells, Muscle)
- **Key conformance target:** Altered Mitochondrial Fusion-Fission Balance (Network Fragmentation or Hyperfusion)
- **Example conformers:** `Autosomal_Dominant_Optic_Atrophy`, `Charcot-Marie-Tooth_Disease_Axonal_Autosomal_Recessive_Type_2A2B`, `Charcot-Marie-Tooth_Disease_Type_2`, `Autosomal_Dominant_Charcot-Marie-Tooth_Disease_Type_2K`, `Encephalopathy_Due_To_Defective_Mitochondrial_And_Peroxisomal_Fission_2`, `AFG3L2-related_Optic_Atrophy_And_Or_Spastic_Ataxia_Spectrum`, `Optic_Atrophy_14`, `MSTO1-Related_Mitochondrial_Myopathy`, `Jeffries-Lakhani_Neurodevelopmental_Syndrome`, `Megaconial_Congenital_Muscular_Dystrophy` and 2 more

This is the one proposal that keeps two directions in one module. Loss of fusion (OPA1,
MFN2) and loss of fission (DNM1L, MFF, GDAP1) are placed under a single
altered-balance node because both lead to the same next steps: loss of cristae
integrity, uneven mtDNA distribution and failed positioning of mitochondria in long
axons. A reviewer could reasonably ask for two siblings instead. Defects confined to
cristae structure (the MICOS complex and about ten entries like it), fragmentation that
is a bystander of respiratory chain deficiency, infection or toxin, and PINK1-Parkin
mitophagy failure are out of scope.

### 7. Procoagulant factor deficiency and clot failure

The draft scope, every node about coagulation, matches 202 nodes in 124 entries. Only
15 of the 36 entries read carry a true instance of clot failure; most of the rest are
thrombosis or consumption nodes that belong to `thrombogenesis`. The estimate of about
30 conformers reflects that.

The proposal is the secondary-hemostasis counterpart of `primary_hemostatic_plug_failure`
and the opposite direction of `thrombogenesis`. `viral_hemorrhagic_fever_syndrome` has a
node *Decreased Coagulation Factor Production*, inside an infection-specific chain.

- **Chain:** Deficiency or Dysfunction of a Procoagulant Factor, Cofactor or Substrate → Impaired Tenase or Prothrombinase Complex Activity → Insufficient Thrombin Generation → Deficient or Mechanically Unstable Fibrin Clot → Delayed Deep-Tissue and Joint Bleeding Diathesis
- **Key conformance target:** Deficient or Mechanically Unstable Fibrin Clot
- **Example conformers:** `Hemophilia_A`, `Hemophilia_B`, `Hemophilia`, `Congenital_Factor_X_Deficiency`, `Congenital_Factor_V_Deficiency`, `Congenital_Prothrombin_Deficiency`, `Factor_XIII_A_Subunit_Deficiency`, `Congenital_Hypofibrinogenemia`, `Vitamin_K_Dependent_Coagulation_Factor_Deficiency`, `Chlorophacinone_Poisoning`

Inherited factor deficiencies, failure of vitamin K-dependent carboxylation (including
anticoagulant rodenticide poisoning) and fibrinogen and factor XIII defects all fit.
Contact-factor deficiencies that prolong a clotting time without bleeding do not.

### 8. Sterile type I interferonopathy

The draft scope matches 117 nodes in 86 entries; 27 of the 46 entries read carry a true
instance.

`cgas_sting_pathway_activation`, to which five entries conform, restricts itself to the
DNA-sensing arm. Its notes say: "A conforming node must evidence STING-dependence, not
merely an interferon signature. A raised interferon score is the shared readout of
every type I interferonopathy, including the RNA-sensing (MDA5/IFIH1) and
proteasome-associated ones that do not run through this pathway at all". Issue #17155
records an IFIH1 entry conforming to a STING-specific node against that rule, which is
what happens when the only available module is narrower than the mechanism. Four of the
twelve example nodes below already conform, three of them to the cGAS-STING module.
`innate_antiviral_interferon_response` models the protective antiviral cascade and is
the right target for interferon nodes in infection entries, several of which are
unwired.

- **Chain:** Self Nucleic Acid or Proteotoxic Stress Trigger → Constitutive Nucleic-Acid Sensor-Adaptor Signalling → Chronic Type I Interferon Production with Sustained ISG Signature → Sustained IFNAR-JAK-STAT Signalling with Failed Negative Feedback → Interferon-Driven Tissue Injury
- **Key conformance target:** Chronic Type I Interferon Production with Sustained ISG Signature
- **Example conformers:** `IFIH1-Related_Type_1_Interferonopathy`, `Singleton-Merten_Syndrome_2`, `Proteasome_Associated_Autoinflammatory_Syndrome`, `RELA-Associated_Inflammatory_Disease`, `Aicardi_Goutieres_Syndrome`, `COPA_Syndrome`, `STING_Associated_Vasculopathy_with_Onset_in_Infancy`, `Spondyloenchondrodysplasia`, `C1Q_Deficiency`, `X-linked_Reticulate_Pigmentary_Disorder` and 2 more

There are two ways to build it. One is a sensor-agnostic module whose central node is
chronic interferon production, fed by cGAS-STING, MDA5/RIG-I-MAVS, TLR7 and
proteasome-stress triggers, with the existing cGAS-STING module left as the detailed
account of one input. The other is a sibling module for the RNA-sensing arm alone. The
first matches how the entries are written.

### 9. Constitutive canonical NF-kappaB activation

The draft scope matches 121 nodes in 108 entries. The sample holds both directions:
about 27 entries show gain and about 16 show loss, so the candidate was split. The loss
sibling is in the next section.

No module has constitutive NF-kappaB activation as its chain.
`eda_edar_nfkb_ectodermal_appendage` models loss of the pathway in ectodermal
appendages. `photoaging` has NF-kappaB activation as one step of an
ultraviolet-specific chain. `nlrp3_inflammasome_activation` uses NF-kappaB priming only as its trigger.
`tumor_promoting_inflammation` treats NF-kappaB as a tumor-cell response to
microenvironment cytokines. `jak_stat_pathway_activation` is the precedent for a module
of this shape.

- **Chain:** Activating Lesion or Loss of NF-kB Brake → Receptor-Proximal Scaffold and IKK Complex Hyperactivation → Constitutive IkappaBalpha Degradation and RelA/p50 Nuclear Translocation → Sustained NF-kB-Driven Cytokine and Anti-Apoptotic Gene Transcription → Chronic Inflammation, Survival and Clonal Proliferation
- **Key conformance target:** Constitutive IkappaBalpha Degradation and RelA/p50 Nuclear Translocation
- **Example conformers:** `BENTA_Disease`, `Primary_Central_Nervous_System_Lymphoma`, `Marginal_Zone_Lymphoma`, `Familial_Pityriasis_Rubra_Pilaris`, `ROSAH_Syndrome`, `Immunodeficiency_15A`, `OTULIN-Related_Autoinflammatory_Syndrome`, `CYLD_Cutaneous_Syndrome`, `Psoriasis`, `MALT_Lymphoma` and 2 more

The scope is the canonical pathway only. B-cell lymphoma nodes can conform both here
and to `sustaining_proliferative_signaling`.

### 10. Procollagen triple-helix misfolding

The draft scope, every node about collagen structure or secretion, matches 303 nodes in
191 entries; 18 of the 31 entries read carry a true instance.

`growth_plate_chondrocyte_failure` overlaps in part: its trigger node covers structural
components of the cartilage matrix (COL2A1, COL11A2, COL10A1) and its target is loss of
growth-plate zonal organization. `fibrotic_response` models excess deposition of normal
collagen, a different mechanism. `aortopathy_tgfbeta_dysregulation` covers the vascular
consequence of matrix-gene defects.

- **Chain:** Collagen Chain or Collagen-Folding Machinery Lesion → Defective Procollagen Triple-Helix Folding and Assembly → ER Retention, Overmodification and Impaired Procollagen Secretion → Structurally Abnormal or Deficient Collagen Fibril Matrix → Collagen-Rich Tissue Fragility
- **Key conformance target:** Defective Procollagen Triple-Helix Folding and Assembly
- **Example conformers:** `Achondrogenesis_Type_II`, `Spondyloepimetaphyseal_Dysplasia_Strudwick_Type`, `Osteogenesis_Imperfecta_Type_VIII`, `Osteogenesis_Imperfecta_Type_III`, `Marshall_Syndrome`, `Bethlem_Myopathy`, `Steel_Syndrome`, `Bone_Fragility_With_Contractures_Arterial_Rupture_And_Deafness`, `COL11A2_Skeletal_Spectrum`, `Osteogenesis_Imperfecta_Type_X` and 2 more

The scope is a structurally abnormal collagen chain, or a defect of the machinery that
folds and modifies it, leading to retention in the ER and impaired secretion.
Quantitative null alleles, cross-linking defects, N-propeptide processing defects and
fibrotic deposition are out of scope. Most conformers belong to two families,
osteogenesis imperfecta (about ten subtypes) and the type II and type XI
collagenopathies (about ten); six to eight entries lie outside both.

### 11. Type 2 cytokine inflammation

The draft scope matches 137 nodes in 80 entries; 20 of the 41 entries read carry a true
instance.

Two existing modules are special cases of this chain.
`helminth_larval_migration_type2_response`, to which four entries conform, has the same
shape and is scoped to a migrating helminth larva. `chemical_respiratory_allergy` is
specific to low-molecular-weight haptens and anchors on the dendritic-cell step.
`epithelial_barrier_dysfunction` ends at type 2 sensitization and IgE class switch and
does not model the cytokine effector program.

- **Chain:** Type 2-Biasing Trigger (allergen exposure, barrier injury, or Th2-skewing lesion) → Alarmin Release and Dendritic-Cell Th2 Priming → IL-4/IL-5/IL-13 Production by Th2 Cells and ILC2s → IL-4R-STAT6 Effector Programme (IgE switching, eotaxin-driven eosinophilia, mast-cell arming, mucus, itch) → Eosinophilic Tissue Inflammation and Remodelling
- **Key conformance target:** IL-4/IL-5/IL-13 Production by Th2 Cells and ILC2s
- **Example conformers:** `Asthma`, `Atopic_Dermatitis`, `Eosinophilic_Esophagitis`, `Food_Allergy`, `STAT6_Gain_of_Function_Disease`, `Immunodeficiency_88`, `Eosinophilic_Granulomatosis_with_Polyangiitis`, `Aspergillosis`, `Aspirin-Exacerbated_Respiratory_Disease`, `Alpha-gal_Syndrome` and 1 more

The decision is between a new general module, with the two existing ones kept as
special cases, and widening the helminth module. Eosinophilia with no stated type 2
driver (clonal or idiopathic hypereosinophilia) is out of scope either way.

### 12. IgE and mast cell activation

The draft scope matches 83 nodes in 57 entries, and in 56 of them none is wired.
Twenty-two of the 47 entries read carry a true instance; many of the remaining
mast-cell nodes are speculative mentions.

This is the effector step downstream of module 11. `h1_receptor_antagonism` is a
pharmacology module for the histamine effect, and `chemical_respiratory_allergy` states
that specific IgE is deliberately absent from it.

- **Chain:** Mast Cell Sensitization and Activating Stimulus → Receptor Cross-linking and Activation Signalling → Mast cell degranulation and mediator release → Mediator-Driven Vascular, Smooth Muscle and Sensory Nerve Effects → Immediate Hypersensitivity Reaction (urticaria, angioedema, bronchospasm, anaphylaxis)
- **Key conformance target:** Mast cell degranulation and mediator release
- **Example conformers:** `Alpha-gal_Syndrome`, `Fire_Ant_Poisoning`, `Urticaria`, `Autoimmune_Disease_Multisystem_Infantile-onset_3`, `Food_Allergy`, `Mast_Cell_Activation_Syndrome`, `Systemic_Mastocytosis`, `Thunderstorm_Asthma`, `Anisakiasis`, `Carboxypeptidase_N_Deficiency` and 1 more

IgE cross-linking, KIT-driven clonal mast cells and IgE-independent activation
(MRGPRX2, complement anaphylatoxins) are trigger classes of one degranulation node.

### 13 and 14. IL-17 immunity deficiency, and IL-23/IL-17 type-17 inflammation

The draft scope matches 90 nodes in 70 entries, and in 67 of them none is wired.
Twenty-four of the 49 entries read carry a true instance of one direction or the other.
No existing module node is named for IL-17, IL-23 or Th17 cells; `granuloma_formation`
mentions Th17 cells in passing.

The two directions are separate modules. Deficiency gives chronic mucocutaneous
candidiasis and staphylococcal skin infection:

- **Chain:** Inborn or Autoimmune Lesion of the IL-23/STAT3/RORC or IL-17 Receptor Axis → Failed Th17 Differentiation and Type-17 Lymphocyte Depletion → Deficient IL-17A/F and IL-22 Production or Action → Loss of Epithelial IL-17 Receptor Signalling and Antimicrobial Peptide Output → Impaired Mucosal Antifungal and Antistaphylococcal Defence
- **Key conformance target:** Deficient IL-17A/F and IL-22 Production or Action
- **Example conformers:** `Chronic_Mucocutaneous_Candidiasis`, `Autosomal_Dominant_Hyper-IgE_Syndrome`, `ZNF341_Deficiency`, `Combined_Immunodeficiency_Due_To_DOCK8_Deficiency`, `Combined_Immunodeficiency_Due_To_MALT1_Deficiency`, `Immunodeficiency_53`, `CARMIL2_Deficiency`, `Autoimmune_Polyendocrinopathy`, `Mendelian_Susceptibility_To_Mycobacterial_Diseases_Due_To_Complete_IL12B_Deficiency`, `Mendelian_Susceptibility_To_Mycobacterial_Diseases_Due_To_Complete_IL12RB1_Deficiency` and 1 more

Excess gives neutrophil-rich inflammation of skin, entheses and gut, and is the weaker
of the pair on current entries:

- **Chain:** IL-23 Production by Myeloid and Dendritic Cells → Th17 and Type-17 Lymphocyte Differentiation and Expansion → IL-17A/F and IL-22 Production by Type-17 Lymphocytes → IL-17 Receptor Signalling in Epithelial and Stromal Cells → Neutrophil-Rich Tissue Inflammation and Epithelial Hyperproliferation
- **Key conformance target:** IL-17A/F and IL-22 Production by Type-17 Lymphocytes
- **Example conformers:** `Psoriasis`, `Ankylosing_Spondylitis`, `Familial_Pityriasis_Rubra_Pilaris`, `Hidradenitis_Suppurativa`, `Psoriatic_Arthritis`, `Crohn_Disease`, `Prurigo_Nodularis`, `Periodontitis`, `Leukocyte_Adhesion_Deficiency_1`, `Netherton_Syndrome` and 2 more

### 15. Wnt/beta-catenin destruction-complex failure in neoplasia

The draft scope, every Wnt node, matches 189 nodes in 142 entries and was split three
ways: this oncogenic arm, a high-bone-mass arm (next section), and a remainder of
developmental Wnt nodes with no common chain. Sixteen of the 37 entries read carry a
true instance of one of the two retained arms.

`sustaining_proliferative_signaling` models receptor tyrosine kinase, RAS-MAPK and
PI3K-AKT-mTOR autonomy and has no Wnt step. `germline_two_hit_tumor_predisposition`
supplies the APC first hit but not the pathway state.
`norrin_fzd4_retinal_vascular_development` is the loss direction in retinal
endothelium. `hedgehog_pathway_activation` is the precedent for a module of this shape.

- **Chain:** Destruction-Complex or Wnt-Receptor-Turnover Lesion, or Stabilising CTNNB1 Variant → Beta-Catenin Stabilisation and Nuclear Accumulation → Constitutive TCF/LEF-Dependent Target Gene Transcription → Progenitor Expansion with Blocked Differentiation → Adenoma or Tumour Initiation
- **Key conformance target:** Beta-Catenin Stabilisation and Nuclear Accumulation
- **Example conformers:** `Medulloblastoma_WNT_Activated`, `Desmoid_Tumor`, `Familial_Adenomatous_Polyposis`, `Classic_Familial_Adenomatous_Polyposis`, `Hepatoblastoma`, `Wilms_Tumor`, `Small_Intestine_Cancer`, `Adrenal_Cortex_Adenoma`, `MSH3-Related_Attenuated_Familial_Adenomatous_Polyposis`, `Sessile_Serrated_Polyposis_Cancer_Syndrome` and 1 more

### 16. Homocysteine remethylation failure

The draft scope matches 93 nodes in 36 entries; 17 of the 36 entries read carry a true
instance. All of them belong to one pathway family: the intracellular cobalamin
processing defects, MTHFD1 deficiency, and the intrinsic factor and cubam receptor
defects that starve the same enzyme. `metabolic_intoxication_decompensation` covers the
acute crisis of the methylmalonic arm and does not model remethylation.

- **Chain:** Cobalamin or Folate Supply, Transport or Processing Defect → Loss of Methylcobalamin / 5-Methyltetrahydrofolate Delivery to Methionine Synthase → Methionine Synthase Failure (Impaired Homocysteine Remethylation) → Homocysteine Accumulation with Methionine/SAM Depletion and Methyl-Folate Trap → Vascular, Neurological and Megaloblastic Haematopoietic Injury
- **Key conformance target:** Methionine Synthase Failure (Impaired Homocysteine Remethylation)
- **Example conformers:** `Methylcobalamin_Deficiency_Type_cblG`, `Methylcobalamin_Deficiency_Type_cblE`, `MTHFD1_Deficiency`, `Imerslund-Grasbeck_Syndrome_Type_1`, `MMADHC-related_Disorder_of_Cobalamin_Metabolism_cblD_Type`, `Methylmalonic_Aciduria_and_Homocystinuria_cblL_Type`, `MMACHC-related_Methylmalonic_Aciduria_and_Homocystinuria_cblC_Type`, `Methylmalonic_Acidemia_With_Homocystinuria_Type_cblJ`, `Homocystinuria`, `Hereditary_Intrinsic_Factor_Deficiency`

## Smaller and scope-dependent candidates

These fifteen proposals clear the bar of five entries. They are listed separately
because they are small, heterogeneous at the consequence end, or overlap an existing
module in part.

| Proposed module | Estimated conformers | Why it is not in the first group |
|---|---:|---|
| `autoantibody_target_binding_injury` | ~25 | The effector arm differs by target (receptor blockade, complement lysis, Fc-mediated clearance), and several tissue-specific modules already model antibody binding for their own tissue, among them `paraneoplastic_neuronal_autoimmunity`, `neuromuscular_transmission_failure` and `hemolytic_anemia_erythrocyte_destruction`. |
| `connexin_gap_junction_coupling_failure` | ~18 | About ten independent diseases. The tissue consequences diverge (cochlea, epidermis, lens, myelin) and existing modules take the downstream part for each tissue; two of the twelve example nodes already conform to the myelin modules. The shared element is a gene family more than a chain, so a Grouping may be the better home. |
| `nfkb_activation_failure_immunodeficiency` | ~15 | The loss sibling of module 9. Overlaps `eda_edar_nfkb_ectodermal_appendage` for the ectodermal dysplasia with immunodeficiency entries. |
| `germline_rasopathy_ras_mapk_hyperactivation` | ~14 | Eight of 32 entries read. The cancer nodes of the draft scope are already covered by `sustaining_proliferative_signaling`, and the FGFR skeletal entries by `fgfr_gain_of_function_skeletal_dysplasia`; what is left is the germline developmental syndromes. |
| `notch_loss_of_signalling_developmental_malformation` | ~14 | The consequences are spread over bile duct, limb, skin and vessel. |
| `immune_complex_deposition_injury` | ~14 | Overlaps `necrotizing_vasculitis` in part and adjoins `complement_dysregulation`. |
| `early_b_lymphopoiesis_arrest` | ~12 | Only the bone-marrow arm of antibody deficiency is uncovered. The class-switch, plasma-cell and memory B cell nodes belong to `germinal_center_reaction`. |
| `distal_cholesterol_synthesis_block` | ~11 | A clean chain in a small family, the post-squalene sterol synthesis defects. |
| `beta_cell_stress_apoptotic_loss` | ~11 | A single-tissue instance of module 5. The other half of the draft candidate, K-ATP channel stimulus-secretion coupling, has about three strong conformers and does not clear the bar. |
| `distal_nephron_salt_wasting` | ~10 | A sibling pair with the next row; eight of 34 entries read carry an instance of one or the other. |
| `distal_nephron_salt_retention` | ~7 | Adjoins `cul3_substrate_adaptor_dysfunction` and the pharmacology module `at1_receptor_blockade`. |
| `adrenal_cortisol_deficiency_acth_feedback_loss` | ~9 | Low confidence. The enzyme-block chain of congenital adrenal hyperplasia alone has about three entries; the wider feedback-loss chain is the adrenal analogue of `hypothyroidism_thyroid_hormone_deficiency`. |
| `sclerostin_lrp5_wnt_bone_formation_excess` | ~8 | The high-bone-mass arm split from module 15. |
| `notch_nicd_stabilisation_gain_of_signalling` | ~7 | The gain sibling of the Notch loss module; six to eight solid entries. |
| `mevalonate_isoprenoid_depletion` | ~6 | Borderline against the five-entry bar. |

Chains, key targets and example conformers for these proposals:

**`autoantibody_target_binding_injury`**

- **Chain:** Autoreactive B Cell Autoantibody Production → Autoantibody Binding to a Surface or Matrix Antigen → Complement and Fc-Receptor Effector Recruitment (CDC, ADCC, opsonic phagocytosis) → Direct Receptor Blockade, Internalisation or Stimulation → Loss of Target Cell or Target Function
- **Key conformance target:** Autoantibody Binding to a Surface or Matrix Antigen
- **Example conformers:** `Neuromyelitis_Optica_Spectrum_Disorder`, `Adult-Onset_Myasthenia_Gravis`, `Acquired_Epidermolysis_Bullosa`, `Glomerulonephritis`, `Type_B_Insulin_Resistance_Syndrome`, `Cogan_Syndrome`, `Evans_Syndrome`, `Autoimmune_Hemolytic_Anemia`, `Mucous_Membrane_Pemphigoid`, `Idiopathic_CD4_Lymphocytopenia` and 1 more

**`connexin_gap_junction_coupling_failure`**

- **Chain:** Heritable Connexin Gene Variant → Connexin Misassembly, Mistrafficking or Dominant-Negative Subunit Interference → Loss of Gap-Junctional Intercellular Coupling (or Dysregulated Hemichannel Activity) → Failure of Ion, Metabolite and Signal Exchange in the Coupled Syncytium → Tissue-Specific Connexinopathy Phenotype
- **Key conformance target:** Loss of Gap-Junctional Intercellular Coupling (or Dysregulated Hemichannel Activity)
- **Example conformers:** `GJB2-GJB6_Digenic_Nonsyndromic_Hearing_Loss`, `Cataract_1_Multiple_Types`, `Keratitis-Ichthyosis-Deafness_Syndrome`, `Clouston_Syndrome`, `Erythrokeratodermia_Variabilis`, `Oculodentodigital_Dysplasia`, `Hereditary_Spastic_Paraplegia_44`, `Hypomyelinating_Leukodystrophy_2`, `Charcot-Marie-Tooth_Disease_Type_1`, `Craniometaphyseal_Dysplasia` and 1 more

**`nfkb_activation_failure_immunodeficiency`**

- **Chain:** Loss-of-Function Lesion in a Receptor-Proximal NF-kB Component → Failed Signalosome or Ubiquitin Scaffold Assembly (CBM, MyD88-IRAK, LUBAC, RIPK1) → Failure of IKK-Dependent IkappaBalpha Degradation and RelA/p50 Nuclear Translocation → Absent NF-kB Target-Gene Transcription and Survival Signalling → Combined Immunodeficiency and Cytokine Hyporesponsiveness
- **Key conformance target:** Failure of IKK-Dependent IkappaBalpha Degradation and RelA/p50 Nuclear Translocation
- **Example conformers:** `IKK2_Deficiency`, `MyD88_Deficiency`, `Immunodeficiency_67`, `Immunodeficiency_37`, `Combined_Immunodeficiency_Due_To_MALT1_Deficiency`, `Immunodeficiency_89_And_Autoimmunity`, `Immunodeficiency_57`, `Ectodermal_Dysplasia_and_Immunodeficiency_2`, `CARMIL2_Deficiency`, `Autoinflammation_With_Episodic_Fever_And_Immune_Dysregulation` and 2 more

**`germline_rasopathy_ras_mapk_hyperactivation`**

- **Chain:** Germline RAS-MAPK Pathway Lesion → Increased RAS-GTP Loading → Sustained RAS-RAF-MEK-ERK Signalling in Developing Tissues → Dysregulated ERK-Dependent Developmental Programs → Multisystem RASopathy Phenotype
- **Key conformance target:** Sustained RAS-RAF-MEK-ERK Signalling in Developing Tissues
- **Example conformers:** `Noonan_Syndrome`, `Neurofibromatosis-Noonan_Syndrome`, `CBL-related_Disorder`, `Cardiofaciocutaneous_Syndrome`, `Noonan_Syndrome_11`, `Neurofibromatosis_Type_1`, `Neurofibroma`, `Capillary_Malformation-Arteriovenous_Malformation_Syndrome`

**`notch_loss_of_signalling_developmental_malformation`**

- **Chain:** Lesion in Notch ligand, receptor, modifier or gamma-secretase → Impaired ligand trans-activation, receptor presentation or gamma-secretase release of NICD → Reduced canonical Notch output to RBPJ-HES/HEY targets → Mis-specified progenitor fate in the Notch-dependent lineage → Tissue-specific developmental malformation or progenitor depletion
- **Key conformance target:** Reduced canonical Notch output to RBPJ-HES/HEY targets
- **Example conformers:** `Alagille_syndrome`, `Deafness_Congenital_Heart_Defects_And_Posterior_Embryotoxon`, `Adams-Oliver_Syndrome`, `Dowling-Degos_Disease`, `Hidradenitis_Suppurativa`, `Neurodevelopmental_Disorder_With_Nonspecific_Brain_Abnormalities_And_With_Or_Without_Seizures`, `Autosomal_Recessive_Limb-Girdle_Muscular_Dystrophy`, `Charcot-Marie-Tooth_Disease_Type_2`, `Congenital_Renal_Artery_Stenosis`, `Neurocardiorenal_Malformation_Syndrome` and 1 more

**`immune_complex_deposition_injury`**

- **Chain:** Immune Complex Formation → Tissue Deposition of Immune Complexes (circulating or in situ) → Classical Complement and Fc-gamma Receptor Engagement → Leukocyte Recruitment and Activation at the Deposit → Immune-Complex Tissue Injury (glomerulus, skin junction, synovium, lung)
- **Key conformance target:** Classical Complement and Fc-gamma Receptor Engagement
- **Example conformers:** `Systemic_Lupus_Erythematosus`, `Lupus_Nephritis`, `Autosomal_Systemic_Lupus_Erythematosus_Type_16`, `Membranous_Nephropathy`, `Pemphigus_Erythematosus`, `Antisynthetase_Syndrome`, `Cryoglobulinemic_Vasculitis`

**`early_b_lymphopoiesis_arrest`**

- **Chain:** Lesion in Pre-BCR / B-Lineage Commitment Machinery → Failed Pre-B-Cell Receptor Checkpoint Signalling → Arrest of B-Cell Development at the Pro-B to Pre-B Stage → Peripheral B-Cell Lymphopenia → Agammaglobulinemia and Recurrent Sinopulmonary Infection
- **Key conformance target:** Arrest of B-Cell Development at the Pro-B to Pre-B Stage
- **Example conformers:** `X-linked_Agammaglobulinemia`, `Autosomal_Agammaglobulinemia`, `Bone_Marrow_Failure_Syndrome_4`, `Early-onset_Combined_Immunodeficiency_With_Low_Ig_Due_To_Dominant_Negative_IKAROS_Mutation`, `Combined_Immunodeficiency_Due_To_Dimerization_Defective_IKAROS_Mutation`, `Sideroblastic_Anemia_B-Cell_Immunodeficiency_Periodic_Fevers_and_Developmental_Delay`, `Severe_Combined_Immunodeficiency_Due_To_DNA-PKcs_Deficiency`, `Radioulnar_Synostosis_with_Amegakaryocytic_Thrombocytopenia`

**`distal_cholesterol_synthesis_block`**

- **Chain:** Post-Squalene Sterol Enzyme Deficiency → Reduced Distal Cholesterol Synthesis Flux → Sterol Intermediate Accumulation with Cholesterol Deficiency → Impaired Cholesterol-Dependent Hedgehog Signalling and Membrane or Barrier Disturbance → Sterol-Disorder Malformation Phenotype (skeletal, cutaneous, ocular, genital)
- **Key conformance target:** Sterol Intermediate Accumulation with Cholesterol Deficiency
- **Example conformers:** `Smith-Lemli-Opitz_syndrome`, `Lathosterolosis`, `MEND_Syndrome`, `MSMO1_Deficiency`, `CHILD_Syndrome`, `X-linked_Chondrodysplasia_Punctata_2`, `Greenberg_Dysplasia`, `Regressive_Spondylometaphyseal_Dysplasia`, `Hypotrichosis_14`, `Cytochrome_P450_Oxidoreductase_Deficiency`

**`beta_cell_stress_apoptotic_loss`**

- **Chain:** Beta-Cell Secretory and Proteostatic Stress Load → Unresolved ER Stress and Calcium Dyshomeostasis → Beta-Cell Intrinsic Apoptosis → Loss of Functional Beta-Cell Mass → Non-Autoimmune Insulin Deficiency and Diabetes
- **Key conformance target:** Beta-Cell Intrinsic Apoptosis
- **Example conformers:** `Type_2_Diabetes_Mellitus`, `Microcephaly_Epilepsy_And_Diabetes_Syndrome_2`, `Diabetes_Deafness_Developmental_Delay_and_Short_Stature_Syndrome`, `Wolfram_Syndrome`, `Wolcott-Rallison_Syndrome`, `Juvenile-Onset_Diabetes_Mellitus_with_Central_and_Peripheral_Neurodegeneration`, `Friedreich_Ataxia`, `Microcephaly_Short_Stature_and_Impaired_Glucose_Metabolism_1`, `Microcephaly_Short_Stature_and_Impaired_Glucose_Metabolism_2`

**`distal_nephron_salt_wasting`**

- **Chain:** Loss of a Distal Sodium Transport or Aldosterone-Response Step → Impaired Aldosterone-Sensitive Distal Sodium Reabsorption → Renal Salt Wasting and Extracellular Volume Depletion → Compensatory Renin-Angiotensin-Aldosterone Activation → Altered Distal Potassium and Hydrogen Ion Handling
- **Key conformance target:** Impaired Aldosterone-Sensitive Distal Sodium Reabsorption
- **Example conformers:** `Pseudohypoaldosteronism_Type_IB1_Autosomal_Recessive`, `Pseudohypoaldosteronism_Type_IB2_Autosomal_Recessive`, `Pseudohypoaldosteronism_Type_IB3_Autosomal_Recessive`, `Autosomal_Dominant_Pseudohypoaldosteronism_Type_1`, `Bartter_Syndrome`, `Gitelman_Syndrome`, `EAST_Syndrome`, `Early-onset_Familial_Hypoaldosteronism`, `Addisons_Disease`

**`distal_nephron_salt_retention`**

- **Chain:** Mineralocorticoid Receptor, ENaC or WNK-SPAK-NCC Activation → Constitutive Aldosterone-Sensitive Distal Sodium Reabsorption → Extracellular Volume Expansion with Renin and Aldosterone Suppression → Altered Distal Potassium and Hydrogen Ion Secretion → Low-Renin Hypertension
- **Key conformance target:** Constitutive Aldosterone-Sensitive Distal Sodium Reabsorption
- **Example conformers:** `Primary_Aldosteronism`, `Liddle_Syndrome`, `Apparent_Mineralocorticoid_Excess`, `Pseudohypoaldosteronism_Type_2D`, `Pseudohypoaldosteronism_Type_2E`, `17_Alpha_Hydroxylase_17_20_Lyase_Deficiency`

**`adrenal_cortisol_deficiency_acth_feedback_loss`**

- **Chain:** Impaired Adrenocortical Steroidogenic Output → Cortisol Deficiency → Loss of Cortisol Negative Feedback and ACTH Rise → ACTH-Driven Adrenal Stimulation with Precursor Accumulation and Shunting → Mineralocorticoid or Androgen Imbalance and Adrenal Insufficiency Phenotype
- **Key conformance target:** Loss of Cortisol Negative Feedback and ACTH Rise
- **Example conformers:** `Congenital_Adrenal_Hyperplasia`, `17_Alpha_Hydroxylase_17_20_Lyase_Deficiency`, `Cytochrome_P450_Oxidoreductase_Deficiency`, `Chronic_Primary_Adrenal_Insufficiency`, `Addisons_Disease`, `Familial_Glucocorticoid_Deficiency`, `Sphingosine_Phosphate_Lyase_Insufficiency_Syndrome`, `Multiple_Mitochondrial_Dysfunctions_Syndrome_9B`, `Cortisone_Reductase_Deficiency`, `Glucocorticoid_Resistance`

**`sclerostin_lrp5_wnt_bone_formation_excess`**

- **Chain:** SOST Loss or LRP5/LRP4 Antagonist-Resistant Variant → Loss of Sclerostin/DKK1 Restraint at LRP5/6 → Unopposed Canonical Wnt Signalling in Osteoblasts → Excess Osteoblast Differentiation and Bone Formation → Generalised Hyperostosis and Osteosclerosis
- **Key conformance target:** Unopposed Canonical Wnt Signalling in Osteoblasts
- **Example conformers:** `Sclerosteosis`, `Van_Buchem_Disease`, `Craniodiaphyseal_Dysplasia`, `Autosomal_Dominant_Osteosclerosis_Worth_Type`, `Autosomal_Dominant_Osteopetrosis_Type_I`

**`notch_nicd_stabilisation_gain_of_signalling`**

- **Chain:** Lesion removing NRR/PEST control or the FBXW7 degradation route → Stabilised, ligand-independent or prolonged NICD → Excess canonical Notch output to RBPJ-HES/HEY targets → Lineage-specific differentiation block, osteoclastogenesis or progenitor proliferation → Bone loss, connective tissue dysplasia or neoplastic expansion
- **Key conformance target:** Excess canonical Notch output to RBPJ-HES/HEY targets
- **Example conformers:** `Hajdu-Cheney_Syndrome`, `Lateral_Meningocele_Syndrome`, `Acute_Lymphoblastic_Leukemia`, `Adenoid_Cystic_Carcinoma`, `Infantile_Myofibromatosis`, `FBXW7-Related_Neurodevelopmental_Disorder`, `Familial_Partial_Lipodystrophy`

**`mevalonate_isoprenoid_depletion`**

- **Chain:** Mevalonate Pathway Enzyme Deficiency or Inhibition → Reduced Mevalonate Pathway Flux → Non-Sterol Isoprenoid (GGPP) Depletion → Impaired Protein Prenylation and Geranylgeranylation → Tissue-Specific Dysfunction (muscle, cochlea, ovary, epidermis, inflammatory)
- **Key conformance target:** Non-Sterol Isoprenoid (GGPP) Depletion
- **Example conformers:** `Muscular_Dystrophy_Limb-girdle_Autosomal_Recessive_28`, `Mevalonate_Kinase_Deficiency`, `Statin_Toxicity`, `Muscular_Dystrophy_Congenital_Hearing_Loss_And_Ovarian_Insufficiency_Syndrome`, `Perrault_Syndrome`, `Porokeratosis`

## Six further candidates

Six of the 32 candidates left after the first pass were then reviewed the same way. Five
gave a narrowed proposal and one is already covered by an existing module.

| Proposed module | Key conformance target | Entries matching the draft scope | Reviewed sample: entries with a true instance / entries read | Estimated conformers | Standing |
|---|---|---:|---:|---:|---|
| `ineffective_erythropoiesis` | Intramedullary erythroblast death or maturation arrest despite erythropoietin drive | 76 | 8 / 26 | ~22 | The largest of the five, with an open scope question. In megaloblastic and sideroblastic anemia the erythroblast death is secondary to failed DNA or heme synthesis, so those entries would enter by a substituted trigger. `hepcidin_deficiency_iron_overload` already holds the iron-loading tail. |
| `cytotoxic_lymphocyte_lytic_killing_failure` | Failure of perforin-dependent target-cell killing | 35 | 19 / 35 | ~15 | A clean chain. `cytokine_storm_hyperinflammation` takes over at the hyperinflammatory end, and `lysosome_related_organelle_biogenesis` covers the granule-trafficking lesions of Griscelli, Chediak-Higashi and Hermansky-Pudlak syndromes through one effector node. Three of the twelve example nodes conform to one of those two modules today. |
| `osteoclast_resorption_failure` | Failure of osteoclastic bone resorption | 100 | 6 / 22 | ~14 | A clean chain, and the loss-direction sibling of `osteoporosis_bone_resorption`. Twenty-five of the 44 nodes read assert the opposite direction and belong to that module. |
| `copii_bulky_cargo_export_failure` | Failed COPII carrier assembly or enlargement at ER exit sites | 30 | 8 / 30 | ~7 | Small, and the consequence is tissue-specific: the example entries span skeletal dysplasia, congenital dyserythropoietic anemia, chylomicron retention disease and hereditary spastic paraplegia. |
| `pyrin_inflammasome_autoinflammation` | Pyrin inflammasome assembly and caspase-1 activation | 111 | 3 / 33 | ~6 | Borderline against the five-entry bar, and a close disease family. Thirty-four of the 44 nodes read are other mechanisms, most of them NLRP3 nodes. |

The second and third rows would sit with the recommended group above. Chains, key
targets and example conformers:

**`ineffective_erythropoiesis`**

- **Chain:** Erythroblast-Intrinsic Maturation Lesion → Intramedullary Erythroblast Death or Maturation Arrest Despite EPO Drive → Erythroid Hyperplasia with Low Effective Reticulocyte Output → Anemia
- **Key conformance target:** Intramedullary Erythroblast Death or Maturation Arrest Despite EPO Drive
- **Example conformers:** `Beta_Thalassemia`, `Alpha_Thalassemia`, `Dominant_Beta-Thalassemia`, `Congenital_Dyserythropoietic_Anemia`, `Sideroblastic_Anemia_4`, `DDX41-related_Hematologic_Malignancy_Predisposition_Syndrome`, `Developmental_And_Epileptic_Encephalopathy_50`, `Fibrosis_Neurodegeneration_And_Cerebral_Angiomatosis`

**`cytotoxic_lymphocyte_lytic_killing_failure`**

- **Chain:** Loss of a Cytotoxic Granule, Perforin or Lytic-Synapse Component → Failed Lytic Granule Polarisation, Docking, Priming or Degranulation at the Synapse → Failure of Perforin-Dependent Target-Cell Killing → Persistence of Infected or Antigen-Presenting Target Cells with Sustained Lymphocyte Stimulation → Uncontrolled Herpesvirus/EBV Infection, Lymphoproliferation or HLH
- **Key conformance target:** Failure of Perforin-Dependent Target-Cell Killing
- **Example conformers:** `Hemophagocytic_Lymphohistiocytosis`, `Griscelli_Syndrome_Type_2`, `Chediak-Higashi_Syndrome`, `Chronic_Lymphocytic_Inflammation_With_Pontine_Perivascular_Enhancement_Responsive_To_Steroids`, `Combined_Immunodeficiency_Due_To_DOCK8_Deficiency`, `DOCK2_Deficiency`, `Severe_Combined_Immunodeficiency_Due_To_CORO1A_Deficiency`, `Immunodeficiency_64`, `STIM1_Deficiency`, `X-linked_Lymphoproliferative_Disease_Due_To_SH2D1A_Deficiency` and 1 more

**`osteoclast_resorption_failure`**

- **Chain:** Osteoclast Lineage or Resorptive Apparatus Lesion → Failed Osteoclast Formation or Lacunar Acidification and Matrix Degradation → Failure of Osteoclastic Bone Resorption → Accumulation of Unremodeled Sclerotic Bone → Marrow Space Obliteration, Foraminal Narrowing and Brittle Fractures
- **Key conformance target:** Failure of Osteoclastic Bone Resorption
- **Example conformers:** `Osteopetrosis`, `Autosomal_Recessive_Osteopetrosis_1`, `Autosomal_Recessive_Osteopetrosis_3`, `Pycnodysostosis`, `Craniometaphyseal_Dysplasia`, `Gnathodiaphyseal_Dysplasia`

**`copii_bulky_cargo_export_failure`**

- **Chain:** Loss of COPII Coat or ER-Exit-Site Regulator Function → Failed COPII Carrier Assembly or Enlargement at ER Exit Sites → ER Retention of Bulky Cargo with Dilated ER → Tissue-Specific Secretion Failure
- **Key conformance target:** Failed COPII Carrier Assembly or Enlargement at ER Exit Sites (cargo-sized carrier cannot form)
- **Example conformers:** `Chylomicron_Retention_Disease`, `X-Linked_Spondyloepiphyseal_Dysplasia_Tarda`, `Cole-Carpenter_Syndrome`, `Congenital_Dyserythropoietic_Anemia`, `Hereditary_Spastic_Paraplegia_49`, `TRAPPC12-Related_Encephalopathy`, `Spondyloepiphyseal_Dysplasia_Kondo-Fu_Type`, `Combined_Factor_V_And_Factor_VIII_Deficiency`

**`pyrin_inflammasome_autoinflammation`**

- **Chain:** Loss of RhoA/PKN Restraint on Pyrin → Pyrin Inflammasome Assembly and Caspase-1 Activation → IL-1beta/IL-18 Maturation and Gasdermin D Pyroptosis → Neutrophil-Rich Sterile Inflammation → Recurrent Fever, Serositis and AA Amyloidosis
- **Key conformance target:** Pyrin Inflammasome Assembly and Caspase-1 Activation: pyrin-dependent ASC/caspase-1 activation without infection, after loss of RhoA-GTPase activity or PKN phosphorylation of pyrin
- **Example conformers:** `Familial_Mediterranean_Fever`, `PAPA_Syndrome`, `Mevalonate_Kinase_Deficiency`

The sixth candidate was a ribosomopathy chain, from a ribosome biogenesis defect through
nucleolar stress to p53-dependent loss of progenitor cells. It is not a new module. Its
key step is already the central effector of
`pol1_nucleolar_stress_neural_crest_apoptosis`, the node `Nucleolar Stress and
RPL5/RPL11 Sequestration of MDM2`. Only six of the 44 nodes read assert that step, and
25 stop at the ribosome biogenesis lesion. That module's trigger, effector and
consequence nodes are written for RNA polymerase I and the neural crest, so a marrow
ribosomopathy such as Diamond-Blackfan anemia could attach at the central effector
only. Whether to widen the module's framing is a question for its curators. The unwired
nodes are counted in the next section.

## Wiring gaps for existing modules

Some of what looked like a missing module is an existing module with unwired
conformers. The table counts nodes in the reviewed samples that fit an existing module
node and do not conform to it. The samples cover at most 62 nodes per candidate, so the
real totals are larger. Each row is a lead for a curator to confirm against the module's
own description, not a list of defects.

| Existing module node | Unwired nodes in the samples | Examples |
|---|---:|---|
| `sustaining_proliferative_signaling#Constitutive Mitogenic Pathway Activation`, `#Oncogenic Growth-Signal Lesion`, `#ERK Signal Persistence and Adaptive Escape` | 44 | `Medullary_Thyroid_Carcinoma` (RAS Mutation-Driven Proliferation); `Ovarian_Mucinous_Carcinoma` (KRAS Oncogenic Activation); `BRAF_V600E_Mutant_Colorectal_Cancer` (Acquired MAPK Reactivation) |
| `germinal_center_reaction#Germinal Center Reaction`, `#Affinity-Matured Class-Switched B Cell Output` | 38 | `Hyper-IgM_Syndrome_Type_2` (Failed Immunoglobulin Class-Switch Recombination); `SEC61A1_Deficiency` (Impaired Plasma Cell Differentiation and Survival); `Immunodeficiency_131` (Impaired B Cell Maturation and Plasma Cell Differentiation) |
| `nlrp3_inflammasome_activation#NLRP3 Inflammasome Assembly and Caspase-1 Activation`, `#IL-1 Family Cytokine Maturation and Gasdermin D-Mediated Pyroptosis` | 28 | `CINCA_Syndrome` (Constitutive NLRP3 inflammasome activation); `Majeed_Syndrome` (Loss of Lipin-2 Restraint on the NLRP3 Inflammasome); `Chondrocalcinosis_2` (NLRP3 Inflammasome Activation by CPP Crystals) |
| `osteoporosis_bone_resorption#RANKL-Driven Osteoclastogenesis`, `#Increased Osteoclastic Bone Resorption` | 19 | `Paget_Disease_of_Bone` (Focal Accelerated Bone Resorption); `Cherubism` (Enhanced Osteoclastogenesis); `Juvenile_Paget_Disease` (Accelerated Osteoclastic Bone Resorption) |
| `helminth_larval_migration_type2_response#Type 2 Immune Response` | 10 | `Ascariasis` (Type 2 Eosinophilic Immune Response) |
| `innate_antiviral_interferon_response` (three nodes) | 8 | `IFNAR2_Deficiency` (Absent Type I Interferon Receptor Signaling); `Hepatitis_C` (NS3/4A-mediated innate immune evasion) |
| `germline_two_hit_tumor_predisposition#Constitutional First-Hit Tumor Suppressor Inactivation` | 7 | `Classic_Familial_Adenomatous_Polyposis` (APC promoter 1B deletion); `Neurofibromatosis-Noonan_Syndrome` (Neurofibromin RAS-GAP Loss) |
| `cytokine_storm_hyperinflammation#Uncontrolled Immune Activation Trigger`, `#Unrestrained Myeloid Cytokine Amplification` | 7 | `Autosomal_Recessive_STAT1_Deficiency` (Hyperinflammatory Hemophagocytic Syndrome); `Immunodeficiency_65_IRF9_Deficiency` (Hyperinflammation and Haemophagocytic Lymphohistiocytosis) |
| `pol1_nucleolar_stress_neural_crest_apoptosis#Nucleolar Stress and RPL5/RPL11 Sequestration of MDM2`, `#Reduced Pol I rRNA Transcription` | 7 | `PEHO_Syndrome` (Nucleolar Stress and p53-p21 Activation); `Wilson-Turner_Syndrome` (p53-Dependent Nucleolar Stress Response); `Hypomyelinating_Leukodystrophy_27` (Reduced rDNA Transcription and Aberrant rRNA Processing) |
| `jak_stat_pathway_activation#Constitutive STAT Activation and Nuclear Translocation` | 6 | `Pyoderma_Gangrenosum` (JAK-STAT Pathway Overactivation) |
| `peripheral_axonal_degeneration#Axonal Transport Impairment and Mitochondrial Dysfunction` | 6 | `Charcot-Marie-Tooth_Disease_Type_2` (Mitochondrial Fragmentation) |
| `thrombogenesis#Coagulation Cascade Activation and Thrombin-Driven Fibrin Formation` | 6 | `Thrombophilia` (Factor V Leiden-Mediated Activated Protein C Resistance); `Protein_S_Deficiency` (Disseminated Microvascular Thrombosis) |

The `germinal_center_reaction` row is the clearest. That module's description says an
immunodeficiency conforms to it with decreased or absent modifiers, and 11 entries
conform to it today, but the class-switch, plasma-cell and memory B cell nodes of most
antibody-deficiency entries are unwired. `research/conforms_to_suggestions.tsv` holds a separate,
embedding-based list of candidate links to existing modules.

## Candidates not yet reviewed

These 26 candidates have deterministic counts only. Their draft chains have not been
tested against the nodes, so the counts say that a vocabulary recurs, not that a module
exists. On the evidence of the 30 reviewed candidates, most will need narrowing or
splitting and some will turn out to be wiring gaps.

Two of them have since been taken up independently. The module
`gnrh_deficiency_central_hypogonadism` addresses the same mechanism as the GnRH
candidate: its key target is "Deficient LH and FSH Secretion" and nine entries
conform to it. How much of the candidate's scope it takes in was not reviewed for this
report. A module named `elastic_fiber_assembly_failure` is proposed in pull request
#23535, which was open on 2026-12-26 and was not reviewed either.

| Candidate | Matching nodes | Entries | Entries with no matching node wired | Nearest existing modules |
|---|---:|---:|---:|---|
| V-ATPase / organelle and luminal acidification failure (`v_atpase_organelle_acidification_failure`) | 61 | 42 | 38 | `lysosomal_substrate_accumulation`, `congenital_disorder_of_glycosylation`, `disabled_macroautophagy`, `osteoporosis_bone_resorption` |
| GnRH neuron ontogeny / secretion failure (hypogonadotropic hypogonadism) (`gnrh_neuron_hpg_axis_failure`) | 60 | 39 | 38 | `menopausal_estrogen_withdrawal`, `sex_steroid_driven_proliferation`, `somatotroph_camp_pka_overactivation`, `hypothyroidism_thyroid_hormone_deficiency` |
| Calcium-sensing receptor / PTH set-point axis (`calcium_sensing_pth_axis`) | 90 | 50 | 38 | `casr_positive_allosteric_modulation`, `defective_skeletal_mineralization`, `nephrolithiasis_crystal_nucleation`, `osteoporosis_bone_resorption` |
| Glycogen metabolism block: polyglucosan body formation and glycogenolysis failure (`polyglucosan_body_formation`) | 64 | 31 | 27 | `lysosomal_substrate_accumulation`, `hepatic_gluconeogenesis_failure`, `metabolic_intoxication_decompensation`, `amyloidogenesis` |
| GH - IGF-1 axis failure (`gh_igf1_axis_failure`) | 55 | 29 | 26 | `somatotroph_camp_pka_overactivation`, `growth_plate_chondrocyte_failure`, `jak_stat_pathway_activation`, `deregulated_nutrient_sensing` |
| Mucociliary clearance failure and the airway infection-inflammation cycle (bronchiectasis) (`mucociliary_clearance_failure`) | 64 | 41 | 38 | `ciliopathy_dysfunction`, `emphysema_protease_antiprotease_imbalance`, `inhaled_irritant_airway_injury`, `epithelial_barrier_dysfunction` |
| Ferroptosis (iron-dependent lipid peroxidation cell death) (`ferroptosis`) | 32 | 29 | 28 | `keap1_nrf2_are_signaling`, `hepcidin_deficiency_iron_overload`, `resisting_cell_death`, `glutamate_excitotoxicity` |
| Haematopoietic stem cell attrition (inherited and acquired bone marrow failure) (`bone_marrow_failure_hsc_attrition`) | 162 | 98 | 79 | `myelosuppression`, `stem_cell_exhaustion`, `telomere_attrition`, `genome_instability_mutation`, `dna_damage_checkpoint_arrest` |
| Endothelial dysfunction (loss of nitric oxide bioavailability) (`endothelial_dysfunction_nitric_oxide`) | 131 | 106 | 74 | `atherogenesis`, `diabetic_vascular_complications`, `pulmonary_vascular_remodeling`, `thrombogenesis`, `deep_placentation_defect` |
| Autoreactive cytotoxic T cell-mediated destruction of a target cell population (`cytotoxic_t_cell_tissue_destruction`) | 183 | 134 | 113 | `drug_hypersensitivity_scar`, `immune_checkpoint_blockade`, `molecular_mimicry_autoimmunity`, `paraneoplastic_neuronal_autoimmunity` |
| Elastic fibre assembly failure (`elastic_fiber_assembly_failure`) | 73 | 48 | 40 | `aortopathy_tgfbeta_dysregulation`, `emphysema_protease_antiprotease_imbalance`, `extracellular_pyrophosphate_deficiency`, `photoaging` |
| Melanin biosynthesis failure (oculocutaneous albinism chain) (`melanin_biosynthesis_failure`) | 138 | 65 | 45 | `neural_crest_melanocyte_deficiency`, `lysosome_related_organelle_biogenesis`, `photoreceptor_degeneration`, `ocular_morphogenesis_failure` |
| Hair-bundle (stereocilia) mechanotransduction failure (`hair_bundle_mechanotransduction_failure`) | 143 | 75 | 55 | `sensorineural_hair_cell_loss`, `ciliopathy_dysfunction`, `synaptic_vesicle_cycle`, `phototransduction_cascade_dysfunction` |
| Skeletal-muscle sarcomere / thin-filament dysfunction (nemaline and related congenital myopathies) (`skeletal_muscle_sarcomere_thin_filament_dysfunction`) | 165 | 107 | 75 | `cardiomyopathy_maladaptive_remodeling`, `sarcolemmal_fragility_myofiber_necrosis`, `skeletal_muscle_mechanotransduction`, `neuromuscular_transmission_failure` |
| Ureteric bud induction / branching failure (CAKUT) (`ureteric_bud_induction_branching_failure`) | 44 | 39 | 33 | `renal_cystogenesis`, `ciliopathy_dysfunction`, `pharyngeal_arch_patterning_serial_homology`, `ocular_morphogenesis_failure` |
| Axon guidance / midline crossing failure (`axon_guidance_midline_failure`) | 60 | 46 | 42 | `microtubule_dependent_neuronal_migration_failure`, `corticospinal_tract_axonopathy`, `projection_neuron_subtype_specification`, `ciliopathy_dysfunction` |
| Insulin resistance (post-receptor signalling failure from ectopic lipid and inflammation) (`insulin_resistance`) | 38 | 25 | 25 | `deregulated_nutrient_sensing`, `hepatic_steatosis_lipotoxicity`, `diabetic_vascular_complications`, `glp1_receptor_agonism` |
| Na+/K+-ATPase pump failure (`na_k_atpase_pump_failure`) | 24 | 19 | 19 | `epilepsy_excitation_inhibition_imbalance`, `migraine_neurovascular_mechanism`, `glutamate_excitotoxicity`, `xenobiotic_cardiac_channel_perturbation` |
| Nuclear lamina / envelope dysfunction (laminopathy) (`nuclear_envelope_laminopathy`) | 53 | 40 | 37 | `cellular_senescence`, `genomic_instability_aging`, `cardiomyopathy_maladaptive_remodeling`, `sarcolemmal_fragility_myofiber_necrosis`, `skeletal_muscle_mechanotransduction` |
| DNA replication origin licensing / replisome failure (`dna_replication_licensing_fork_stress`) | 67 | 49 | 45 | `neural_progenitor_centrosome_spindle_dysfunction`, `genome_instability_mutation`, `dna_damage_checkpoint_arrest`, `genomic_instability_aging` |
| Bacterial AB exotoxin intoxication (`bacterial_exotoxin_intoxication`) | 84 | 46 | 39 | `toxoid_neutralizing_humoral_immunity`, `electrolyte_transport_related_diarrhea`, `synaptic_vesicle_cycle`, `bacterial_protein_synthesis_inhibition` |
| Ischaemia-driven ocular neovascularisation (HIF - VEGF axis) (`ocular_pathological_neovascularization`) | 172 | 136 | 105 | `tumor_angiogenesis`, `norrin_fzd4_retinal_vascular_development`, `diabetic_vascular_complications`, `vegf_inhibitor_hypertension`, `glaucoma_optic_neuropathy` |
| Complement: existing-module conformance gap, and the complement-deficiency arms (`terminal_and_classical_complement_deficiency`) | 144 | 103 | 85 | `complement_dysregulation`, `necrotizing_vasculitis`, `polysaccharide_conjugate_t_dependent_switching`, `hemolytic_anemia_erythrocyte_destruction` |
| Hippo-YAP/TAZ pathway dysregulation (`hippo_yap_taz_dysregulation`) | 70 | 60 | 54 | `evading_growth_suppressors`, `sustaining_proliferative_signaling`, `germline_two_hit_tumor_predisposition`, `skeletal_muscle_mechanotransduction` |
| BMP signalling dysregulation (ALK1-endoglin vascular arm; ACVR1 / GDF5 skeletal arm) (`bmp_signaling_dysregulation`) | 108 | 72 | 63 | `pulmonary_vascular_remodeling`, `limb_digit_patterning_serial_homology`, `cranial_suture_premature_fusion`, `aortopathy_tgfbeta_dysregulation` |
| Gs-alpha - cAMP - PKA signalling dysregulation (`gs_alpha_camp_pka_signaling`) | 82 | 63 | 56 | `somatotroph_camp_pka_overactivation`, `cardiac_camp_pka_calcium_handling`, `corticotroph_egfr_pomc_acth_activation`, `casr_positive_allosteric_modulation` |

## Comparison with the phenotype factor model

The repository already has a tool that looks for missing modules from a different
signal. `scripts/module_denovo_factors.py`, described in the
[anchored module-factor model](../module-factor-model.md), learns factors over the
disease by phenotype matrix for the phenotype co-occurrence that the curated module
signatures do not explain. The scan in this report reads pathophysiology nodes and
never looks at phenotypes, so the two lists are independent.

Run on the tree that included `megakaryocyte_proplatelet_formation_failure` and none of
the four modules created later, the factor script reports 20 factors over 4,299 diseases
and 6,071 phenotype columns, with 209 module signatures held fixed. For each factor, its
ten top-loading diseases were compared with the entries that match each candidate scope
here (`scripts/module_candidate_scan.py --factors
output/module_map/module_denovo_factors.json`). Eleven factors share at least five of
the ten with a candidate:

| Factor: top phenotypes | Candidate scope sharing the most diseases | Shared of ten | Where the candidate stands |
|---|---|---:|---|
| Failure to thrive, increased IgE, bronchiectasis, decreased total T cell count | `regulatory_t_cell_tolerance_failure`; `thymocyte_development_block` | 8; 7 | Reviewed: modules 4 and 3 |
| Decreased immunoglobulin, recurrent bacterial infections, decreased total B cell count | `thymocyte_development_block`; `b_cell_differentiation_antibody_deficiency`; `regulatory_t_cell_tolerance_failure` | 6; 5; 5 | Reviewed: module 3, `early_b_lymphopoiesis_arrest` and the `germinal_center_reaction` wiring gap |
| Talipes equinovarus, camptodactyly, downslanted palpebral fissures, ptosis | `fetal_akinesia_sequence`; `skeletal_muscle_sarcomere_thin_filament_dysfunction` | 9; 7 | The first was scoped from this factor, is described below, and is now the module `fetal_akinesia_deformation_sequence`. The second is not yet reviewed |
| Joint hypermobility, hyperextensible skin, atrophic scars | `procollagen_misfolding_secretion_defect` | 7 | Reviewed and narrowed to module 10 |
| Bone pain, increased bone mineral density, generalized osteosclerosis | `osteoclast_failure_osteopetrosis` | 7 | Reviewed: `osteoclast_resorption_failure` |
| Recurrent fever, elevated C-reactive protein, increased leukocyte count, arthritis | `canonical_nfkb_pathway_activation`; `pyrin_inflammasome_il1_autoinflammation` | 6; 6 | Reviewed: module 9 and `pyrin_inflammasome_autoinflammation` |
| Hypogonadotropic hypogonadism, delayed puberty, primary amenorrhea | `gnrh_neuron_hpg_axis_failure`; `androgen_synthesis_or_action` | 6; 6 | The first is not yet reviewed here; the module `gnrh_deficiency_central_hypogonadism`, added since, addresses it. The second was scoped after reading the factors and is described below |
| Mesomelia, brachydactyly, clinodactyly | `wnt_beta_catenin_pathway_activation` | 5 | Reviewed and split into module 15 and a bone-formation sibling. The top diseases are the Robinow syndromes, which the review cited under neither; their nodes are among the developmental Wnt nodes with no common chain |
| High myopia, midface retrusion, craniosynostosis | `procollagen_misfolding_secretion_defect` | 5 | Reviewed and narrowed to module 10 |
| Fever, vasculitis, sinusitis, autoimmunity | `terminal_and_classical_complement_deficiency` | 5 | Not yet reviewed. Three of the ten diseases already conform to `necrotizing_vasculitis` |
| Axial muscle weakness, myopathic EMG, spinal rigidity | `skeletal_muscle_sarcomere_thin_filament_dysfunction` | 5 | Not yet reviewed |

The count is of diseases that have a node inside the candidate's draft scope. It shows
that the two signals point at the same group of entries. It does not show that those
entries are instances of the narrowed module.

Of the other nine factors, seven are clusters of developmental delay, facial
dysmorphism, growth restriction or congenital heart defects, one is a single disease
(alkaptonuria), and one is 46,XY sex development. The factor model's own documentation
expects many factors to be organ-system clusters and not mechanisms.

Reading the factors against the nodes pointed to two mechanisms the scan had not
scoped. They are the last two rows of the candidate file. Both scopes are name patterns
written after reading the factors, so their overlap with a factor in the table above is
expected and is not independent support. The nodes behind each were then read with their
upstream and downstream neighbours, and the node names of all modules and the groupings
were searched. Neither was compared with the full node chains of neighbouring modules,
as the 30 reviewed candidates were, so both stay marked as not reviewed in the candidate
file.

### Reduced fetal movement and congenital contractures

The scope (`fetal_akinesia_sequence`) matches 37 nodes in 29 entries by name, and none
of them conforms to a module. No module has a node named for fetal movement, akinesia,
arthrogryposis or contracture.

Seventeen entries carry a node that states the step: a lesion elsewhere reduces or
abolishes fetal movement, and the loss of movement produces the deformations. The lesion
is in motor neurons or the spinal cord in four entries (`Congenital_Zika_Syndrome`,
`Fowler_Syndrome`, `Wieacker_Wolff_Syndrome`,
`X-Linked_Infantile_Spinal_Muscular_Atrophy`), at the neuromuscular junction or in motor
innervation in three (`Autosomal_Recessive_Multiple_Pterygium_Syndrome`,
`CHRNA1-associated_Fetal_Hypo-akinesia_Disorder_of_Prenatal_Onset`,
`Distal_Arthrogryposis_Type_5D`), in muscle in four (`Bailey-Bloch_Congenital_Myopathy`,
`Congenital_Myopathy_18`,
`Contractures_Pterygia_and_Spondylocarpotarsal_Fusion_Syndrome_1A`,
`Distal_Arthrogryposis_Type_1B`), in the brain or brainstem in two
(`Developmental_And_Epileptic_Encephalopathy_89`,
`Fetal_Akinesia_Respiratory_Insufficiency_Microcephaly_Polymicrogyria_And_Dysmorphic_Facies`),
and is mixed or not stated in four (`Arthrogryposis_Multiplex_Congenita`,
`Camptodactyly`, `DPAGT1-Congenital_Disorder_of_Glycosylation`, `Schaaf-Yang_Syndrome`).
In 14 of the 17 the node's own downstream edges point at joint contractures or
arthrogryposis; in the other three they point at the fetal akinesia sequence phenotype
or at an intermediate joint-development node. Pterygia, micrognathia, polyhydramnios,
hydrops and pulmonary hypoplasia follow in subsets. Some entries present the step as
proposed and not observed, among them `Developmental_And_Epileptic_Encephalopathy_89`
and `Distal_Arthrogryposis_Type_1B`. An eighteenth entry, `Marden-Walker_Syndrome`, has
a node named for the fetal akinesia deformation sequence. That node places the syndrome
in the class and does not say that reduced movement produces the contractures, which the
entry's own chain attributes to tendon shortening.

In ten further entries a congenital contracture node is attributed directly to the
muscle, tendon or matrix lesion, with no movement step: increased contractility or
impaired relaxation of developing muscle (`Distal_Arthrogryposis_Type_1A`,
`Distal_Arthrogryposis_Type_2B1`, `Distal_Arthrogryposis_Type_2B2`,
`Freeman-Sheldon_Syndrome`), impaired myofibril assembly
(`Distal_Arthrogryposis_Type_2B3`), reduced contractile force
(`Distal_Arthrogryposis_Type_1C`), tendon or perimuscular connective tissue development
(`Distal_Arthrogryposis_Type_5`, `Gordon_Syndrome`, `Distal_Arthrogryposis_Type_12`) and
fibrillin microfibril assembly (`Congenital_Contractural_Arachnodactyly`). Whether these
belong is the scope question. A joint held by sustained muscle tension or a short tendon
also fails to move through its range before birth, but these entries do not say so.
`Arthrogryposis-Renal_Dysfunction-Cholestasis_Syndrome` names neurogenic arthrogryposis
without the step.

The chain already exists once in the KB, as a disease entry.
`Arthrogryposis_Multiplex_Congenita` runs from five etiologic branches through
`Etiology-specific fetal hypomobility or akinesia` and
`Movement-dependent joint development disruption` to
`Congenital multi-region contracture state`. Its text limits the claim in a way a module
should keep: the movement node "represents a bounded causal branch and is not asserted
for every person meeting the AMC definition", and "Evidence for sufficiency comes mainly
from experimental immobilization". The `Distal_Arthrogryposes` grouping collects the
numbered types on phenotype and clinical convention, and describes the family as not
defined by a shared pathway.

- **Chain:** Lesion of Motor Neurons, Motor Innervation, the Neuromuscular Junction, Muscle or Central Motor Drive → Reduced or Absent Fetal Movement → Movement-Dependent Failure of Joint Development with Congenital Contractures → Secondary Deformations (Pterygia, Micrognathia, Pulmonary Hypoplasia, Polyhydramnios)
- **Key conformance target:** Reduced or Absent Fetal Movement
- **Would conform at the key target:** the 17 entries listed above

The phenotypes show how much of this the entries leave unmodelled. Fifty-eight entries
bind `HP:0002804` *Arthrogryposis multiplex congenita* (40 entries), `HP:0001558`
*Decreased fetal movement* (22) or `HP:0001989` *Fetal akinesia sequence* (7), and 42 of
them have no node in this scope. Of the 27 that bind one of the two movement phenotypes,
16 have no node for the step, among them `Lethal_Congenital_Contracture_Syndrome`,
`Centronuclear_Myopathy`, `TPM2-Related_Myopathy` and
`SCN4A-Related_Myopathy_Autosomal_Recessive`. Only four of the 37 nodes bind a GO
process, so the group has almost no recurring term for a term-based scan to find.

**Created.** `kb/modules/fetal_akinesia_deformation_sequence.yaml` holds this module. It
has eight nodes. `Fetal Motor Pathway Lesion` leads to
`Loss of Effective Fetal Skeletal Muscle Contraction` and then to the key target,
`Reduced or Absent Fetal Movement`. From there one route runs through
`Movement-Dependent Disruption of Joint Development` to `Congenital Joint Contractures`,
and three further nodes carry the other deformations: pterygia, micrognathia and a short
umbilical cord; pulmonary hypoplasia from reduced fetal breathing; and polyhydramnios
from impaired fetal swallowing. The module carries 52 quotations from 33 references. Its
one treatment is specific to one trigger class: treating the mother to lower fetal
exposure to antibodies against the fetal acetylcholine receptor.

The scope question above was settled on how the entries state their own mechanism. The
module models the movement route only, so a contracture node that an entry attributes
directly to a muscle, tendon or matrix lesion does not conform, and no contracture node
of the ten entries of that kind was linked. One of the ten,
`Distal_Arthrogryposis_Type_1C`, conforms at the muscle contraction node: the edge from
its force-loss node to its contracture node says that reduced fetal limb movement is
proposed to fix the joints. The notes keep the limits of the evidence: that immobility
is sufficient rests on experimental paralysis of rat, chick and mouse embryos, the human
evidence is associative, and a conformer that presents the movement step as proposed
keeps that wording. Mechanical restriction of a fetus with an intact motor pathway, as
in the oligohydramnios sequence, may conform at the key target only.

Sixty-two nodes in 27 entries are linked: 28 lesion nodes at the trigger, 10 at the
muscle contraction node, 19 at the key target, one at the joint development node, two at
the contracture node, one at the pterygia node and one at the swallowing node. They come
from 306 nodes read in 55 entries; the second reading rejected 24 proposed links and
moved one to another module node. All 17 entries listed above conform at the key target,
and `Marden-Walker_Syndrome` is not linked. Two entries not on that list also conform at
the key target, `Contractures_Pterygia_and_Spondylocarpotarsal_Fusion_Syndrome_1B` and
`Spinal_Muscular_Atrophy_with_Congenital_Bone_Fractures`. Eight entries conform without
a key-target node, at the trigger or the muscle contraction node
(`Lethal_Congenital_Contracture_Syndrome` also at the swallowing node), because they
have no node for the movement step and state it on an edge, in a phenotype or inside
another node: among them `Lethal_Congenital_Contracture_Syndrome`,
`Centronuclear_Myopathy` and `SCN4A-Related_Myopathy_Autosomal_Recessive`. The two fetal
acetylcholine receptor lesion nodes (`Autosomal_Recessive_Multiple_Pterygium_Syndrome`,
`CHRNA1-associated_Fetal_Hypo-akinesia_Disorder_of_Prenatal_Onset`) also conform to
`neuromuscular_transmission_failure#Endplate Component Lesion`.

### Deficient fetal androgen action

The scope (`androgen_synthesis_or_action`) matches 61 nodes in 34 entries by name, and
none of them conforms to a module. Read by name, 12 entries describe deficient fetal
androgen synthesis or action with 46,XY undervirilization, 3 describe androgen
deficiency of another kind, 10 describe androgen excess, and 9 use the words for
something else, such as androgen-dependent growth. Only the nodes of the first group
were read.

All 12 carry a node in which too little androgen production or action in fetal life
leads to incomplete masculinization of the external genitalia. The lesion is in testis
determination or differentiation in six entries (`45_X_46_XY_Mixed_Gonadal_Dysgenesis`,
`46_XY_Partial_Gonadal_Dysgenesis`, `46_XY_Sex_Reversal_11`, `46_XY_Sex_Reversal_5`,
`46_XY_complete_gonadal_dysgenesis`, `NR5A1_Related_Sex_Development_Disorder`), in fetal
Leydig or Sertoli cell function in two (`Testicular_Dysgenesis_Syndrome`,
`ATRX_Syndrome`), in a steroidogenic enzyme in three
(`46_XY_DSD_Due_to_17_Beta_Hydroxysteroid_Dehydrogenase_3_Deficiency`,
`46_XY_DSD_Due_to_5_Alpha_Reductase_2_Deficiency`,
`Cytochrome_P450_Oxidoreductase_Deficiency`) and in the receptor in one
(`Androgen_Insensitivity_Syndrome`). In the NR5A1 and ATRX entries the step shares a
node with another claim. Three entries name the receptor-signaling step itself
(`Reduced Androgen Receptor Signaling`, `Reduced AR-Dependent Transcription`,
`Deficient Androgen Action in the Masculinization Programming Window`); the others go
from hormone deficiency straight to undervirilization. Between them the nodes bind ten
different GO terms, and in three entries they bind none, so there is no recurring term
for a term-based scan to find.

Two groupings already divide part of this set by the level of the lesion.
`Androgen_Synthesis_and_Action_Disorders` holds the two enzyme deficiencies of
testosterone and dihydrotestosterone synthesis, on a criterion of the androgen
biosynthetic process, and `Gonadal_Dysgenesis` holds `46_XY_complete_gonadal_dysgenesis`.
Nine of the 12 entries are in neither, among them `Androgen_Insensitivity_Syndrome`. No
module has a node for androgen deficiency. The only module nodes named for androgens are
in `mtor_androgen_deprivation_resistance`, which is about resistance to
androgen-deprivation therapy.

- **Chain:** Failure of Testis Differentiation, Fetal Leydig Cell Function, Androgen Synthesis or the Androgen Receptor → Deficient Fetal Testosterone or Dihydrotestosterone → Deficient Androgen Receptor Signaling in the Developing Genitalia → Incomplete Masculinization of the External Genitalia
- **Key conformance target:** Deficient Androgen Receptor Signaling in the Developing Genitalia
- **Would conform:** the 12 entries listed above; the receptor defect enters at the key target

Two things in these entries run the other way and would stay out: the virilization at
puberty that both enzyme-deficiency entries model, and the androgen excess of the 46,XX
fetus in `Cytochrome_P450_Oxidoreductase_Deficiency`. The ten androgen-excess entries
would be a sibling module if they hold up; their nodes have not been read.

## Leads rejected as modules

- **Bare process labels.** Inflammatory response, apoptotic process, cell proliferation
  and oxidative stress are among the most frequent terms on unwired nodes. Each is an
  outcome or a step shared by unrelated chains, with no single upstream route, and none
  is a module.
- **Lesion-level steps.** Nonsense-mediated decay, loss of a transcription factor's
  DNA binding and similar steps recur widely but describe how a variant removes a gene
  product, not a pathological process downstream of it.
- **"Neurodevelopmental impairment" and similar phenotype-level nodes.** These are
  endpoints reached by many mechanisms.
- **K-ATP channel stimulus-secretion coupling in the beta cell.** About three strong
  conformers; the other hyperinsulinism entries assert hypersecretion with no channel
  mechanism.
- **Steroidogenic enzyme block with precursor shunting, on its own.** About three clear
  entries. The wider cortisol feedback-loss chain is listed above as a low-confidence
  proposal.
- **Antibody deficiency as one module.** Covered by `germinal_center_reaction` apart
  from the early B-cell arrest arm.
- **All RAS-MAPK hyperactivation as one module.** Covered for somatic cancers by
  `sustaining_proliferative_signaling`.

Several mechanisms that the recurrence scan surfaced already have a module and are not
discussed further: `cholestatic_liver_injury`, `hepcidin_deficiency_iron_overload`,
`pol1_nucleolar_stress_neural_crest_apoptosis`, `pulmonary_vascular_remodeling`,
`cytokine_storm_hyperinflammation`, `hypothyroidism_thyroid_hormone_deficiency`,
`hyperammonemic_encephalopathy`, `serpinopathy`, `neural_crest_melanocyte_deficiency`,
`renal_cystogenesis`, `somatotroph_camp_pka_overactivation` and
`gout_urate_crystal_inflammation`.

## Related open work

Open issues and pull requests on 2026-12-05 that adjoin these proposals. None proposes
one of them.

- Issue #17155: an IFIH1 entry conforming to a STING-specific node of
  `cgas_sting_pathway_activation` (see module 8).
- Issue #17001: a module gap for respiratory sensitization by high-molecular-weight
  protein allergens, adjacent to modules 11 and 12.
- Issue #15923: an H2-receptor module for mediator-release symptoms, adjacent to
  module 12.
- Issues #16879 and #16880: module gaps for efflux-mediated multidrug resistance and
  developmental neurotoxicity.
- Pull requests #20063 (reactive acyl-CoA protein acylation module) and #19850 (complex
  III deficiency module).
- Epic #9005 (a neuromuscular module layer) and discussion #11575 (when to create a
  module).
- Pull request #23535, open on 2026-12-26, adds an `elastic_fiber_assembly_failure`
  module. A candidate of that name is among those not yet reviewed here.

## Limits

- The node-level review read entry text, not the literature. A proposed chain records
  what the entries say recurs. Creating a module still needs each node and edge
  supported by cited evidence, as the `create-module` skill requires, and that step may
  change a chain.
- The review read samples. Classifications of individual nodes were not each checked by
  a second reader, with the one exception noted above.
- Matching is by bound term and node name. Entries that describe the same mechanism in
  different words, or that leave the step out, are not counted. Mechanisms that the KB
  describes in inconsistent vocabulary are therefore under-detected.
- The 56 candidates came from terms that recur on unwired nodes. A mechanism that is
  rare today because few of its diseases are curated will not appear. The comparison
  with the phenotype factor model found two mechanisms the scan had not scoped, and
  there are likely to be more.
- Proposed module names are working labels.

## Appendix: counts for the reviewed candidates

One row per candidate as first scoped. *Entries with no matching node wired* counts
entries in which none of the matching nodes carries `conforms_to`.

| Candidate as first scoped | Matching nodes | Entries | Entries with no matching node wired | Entries sampled | Sampled entries with a true instance | Outcome | Proposed module(s) |
|---|---:|---:|---:|---:|---:|---|---|
| `maladaptive_unfolded_protein_response` | 204 | 182 | 171 | 44 | 32 | new module, narrowed | `unresolved_er_stress_secretory_cell_failure` |
| `coagulation_cascade_failure` | 202 | 124 | 103 | 36 | 15 | new module, narrowed | `procoagulant_factor_deficiency_clot_failure` |
| `megakaryocyte_proplatelet_formation_failure` | 113 | 52 | 42 | 38 | 30 | new module, narrowed | `megakaryocyte_proplatelet_formation_failure` |
| `regulatory_t_cell_tolerance_failure` | 139 | 115 | 113 | 48 | 32 | new module, narrowed | `regulatory_t_cell_suppression_failure` |
| `il23_il17_axis_inflammation` | 90 | 70 | 67 | 49 | 24 | split | `il23_il17_type17_inflammation`, `il17_immunity_deficiency` |
| `ige_mast_cell_activation` | 83 | 57 | 56 | 47 | 22 | new module, narrowed | `ige_mast_cell_activation` |
| `type_2_inflammation` | 137 | 80 | 67 | 41 | 20 | new module, narrowed | `type_2_cytokine_inflammation` |
| `beta_cell_stimulus_secretion_coupling` | 98 | 52 | 52 | 42 | 15 | new module, narrowed | `beta_cell_stress_apoptotic_loss` |
| `steroidogenic_block_acth_drive` | 94 | 52 | 52 | 39 | 13 | new module, narrowed | `adrenal_cortisol_deficiency_acth_feedback_loss` |
| `mtdna_maintenance_defect` | 73 | 45 | 32 | 44 | 32 | new module, narrowed | `mtdna_maintenance_defect` |
| `mitochondrial_dynamics_imbalance` | 73 | 59 | 57 | 50 | 37 | new module, narrowed | `mitochondrial_fusion_fission_imbalance` |
| `homocysteine_remethylation_failure` | 93 | 36 | 32 | 36 | 17 | new module, narrowed | `homocysteine_remethylation_failure` |
| `cholesterol_biosynthesis_block` | 40 | 32 | 28 | 32 | 13 | split | `distal_cholesterol_synthesis_block`, `mevalonate_isoprenoid_depletion` |
| `thymocyte_development_block` | 146 | 97 | 96 | 37 | 26 | new module, narrowed | `thymocyte_developmental_arrest` |
| `b_cell_differentiation_antibody_deficiency` | 194 | 144 | 135 | 41 | 8 | new module, narrowed | `early_b_lymphopoiesis_arrest` |
| `canonical_nfkb_pathway_activation` | 121 | 108 | 98 | 53 | 27 | split | `constitutive_canonical_nfkb_activation`, `nfkb_activation_failure_immunodeficiency` |
| `rasopathy_ras_mapk_hyperactivation` | 250 | 195 | 146 | 32 | 8 | new module, narrowed | `germline_rasopathy_ras_mapk_hyperactivation` |
| `wnt_beta_catenin_pathway_activation` | 189 | 142 | 129 | 37 | 16 | split | `wnt_beta_catenin_destruction_complex_failure_neoplasia`, `sclerostin_lrp5_wnt_bone_formation_excess` |
| `notch_signaling_dysregulation` | 79 | 60 | 59 | 54 | 14 | split | `notch_loss_of_signalling_developmental_malformation`, `notch_nicd_stabilisation_gain_of_signalling` |
| `type_i_interferonopathy` | 117 | 86 | 72 | 46 | 27 | new module, narrowed | `sterile_type_i_interferonopathy` |
| `distal_nephron_sodium_handling` | 155 | 84 | 69 | 34 | 8 | split | `distal_nephron_salt_wasting`, `distal_nephron_salt_retention` |
| `immune_complex_and_autoantibody_injury` | 223 | 155 | 132 | 40 | 19 | split | `immune_complex_deposition_injury`, `autoantibody_target_binding_injury` |
| `procollagen_misfolding_secretion_defect` | 303 | 191 | 144 | 31 | 18 | new module, narrowed | `procollagen_triple_helix_misfolding` |
| `gap_junction_connexin_channel_dysfunction` | 53 | 28 | 25 | 28 | 19 | new module, narrowed | `connexin_gap_junction_coupling_failure` |
| `ineffective_erythropoiesis` | 115 | 76 | 65 | 26 | 8 | new module, narrowed | `ineffective_erythropoiesis` |
| `ribosomopathy_nucleolar_stress_p53` | 152 | 116 | 60 | 30 | 6 | covered |  |
| `copii_er_export_failure` | 34 | 30 | 27 | 30 | 8 | new module, narrowed | `copii_bulky_cargo_export_failure` |
| `osteoclast_failure_osteopetrosis` | 152 | 100 | 85 | 22 | 6 | new module, narrowed | `osteoclast_resorption_failure` |
| `pyrin_inflammasome_il1_autoinflammation` | 147 | 111 | 98 | 33 | 3 | new module, narrowed | `pyrin_inflammasome_autoinflammation` |
| `cytotoxic_granule_exocytosis_failure_hlh` | 40 | 35 | 31 | 35 | 19 | new module, narrowed | `cytotoxic_lymphocyte_lytic_killing_failure` |

## Appendix: candidate definitions

A pathophysiology node in `kb/disorders/` or `kb/comorbidities/` matches a candidate
when one of its bound GO terms (biological process, molecular function or cellular
component) or CL cell types is listed, or its `name` matches the pattern
(case-insensitive). A node whose name matches the candidate's exclusion pattern is
dropped first. Only terms bound somewhere in the KB are listed, with their labels from
the term cache. `docs/reports/data/mechanism-module-candidates-2026-12-05.tsv` holds the
same definitions in the form `scripts/module_candidate_scan.py` reads, and
`--list <id>` prints the matching nodes of one candidate.

- **`maladaptive_unfolded_protein_response`**: `GO:0034976` response to endoplasmic reticulum stress; `GO:0030968` endoplasmic reticulum unfolded protein response; `GO:0036499` PERK-mediated unfolded protein response; `GO:0006986` response to unfolded protein; `GO:0036498` IRE1-mediated unfolded protein response; `GO:0036500` ATF6-mediated unfolded protein response; `GO:0070059` intrinsic apoptotic signaling pathway in response to endoplasmic reticulum stress; `GO:0140467` integrated stress response signaling; `GO:0036503` ERAD pathway; node name matches `unfolded protein response|\bUPR\b|ER stress|endoplasmic reticulum stress|integrated stress response|ER retention|\bERAD\b`.
- **`coagulation_cascade_failure`**: `GO:0007596` blood coagulation; `GO:0072378` blood coagulation, fibrin clot formation; `GO:0007597` blood coagulation, intrinsic pathway; `GO:0007598` blood coagulation, extrinsic pathway; `GO:0042730` fibrinolysis; node name matches `coagulation|thrombin generation|fibrin (clot|polymer|stabil|cross|format)|tenase|prothrombinase|factor (V|VII|VIII|IX|X|XI|XIII)\b|vitamin K|gamma-carboxyl|fibrinogen|clot (stabil|format)`.
- **`megakaryocyte_proplatelet_formation_failure`**: `GO:0030220` platelet formation; `GO:0030219` megakaryocyte differentiation; `CL:0000556` megakaryocyte; node name matches `megakaryo|proplatelet|thrombopoie|platelet (production|formation|biogenesis|release)|macrothrombocyt`.
- **`regulatory_t_cell_tolerance_failure`**: `GO:0045066` regulatory T cell differentiation; `GO:0043029` T cell homeostasis; `CL:0000815` regulatory T cell; node name matches `regulatory T|\bTreg|peripheral tolerance|FOXP3|CTLA-?4|immune dysregulation`.
- **`il23_il17_axis_inflammation`**: `GO:0072539` T-helper 17 cell differentiation; `GO:0032620` interleukin-17 production; `GO:0072538` T-helper 17 type immune response; `GO:0097400` interleukin-17-mediated signaling pathway; `CL:0000899` T-helper 17 cell; node name matches `Th17|IL-?17|IL-?23|type[- ]17`.
- **`ige_mast_cell_activation`**: `GO:0043303` mast cell degranulation; `GO:0002553` histamine secretion by mast cell; `GO:0016068` type I hypersensitivity; `CL:0000097` mast cell; `CL:0000767` basophil; node name matches `mast cell|\bIgE\b|degranulat|anaphyla|histamine release|basophil`.
- **`type_2_inflammation`**: `GO:0042092` type 2 immune response; `GO:0045064` T-helper 2 cell differentiation; `GO:0032634` interleukin-5 production; `GO:0032616` interleukin-13 production; `GO:0032633` interleukin-4 production; `CL:0000546` T-helper 2 cell; `CL:0001069` group 2 innate lymphoid cell; `CL:0000771` eosinophil; node name matches `type 2 (immun|inflamm)|\bTh2\b|IL-?4\b|IL-?13|IL-?5\b|eosinophil|alarmin|TSLP|IL-?33`.
- **`beta_cell_stimulus_secretion_coupling`**: `GO:0030073` insulin secretion; `GO:0035773` insulin secretion involved in cellular response to glucose stimulus; `GO:0032024` positive regulation of insulin secretion; `CL:0000169` type B pancreatic cell; node name matches `beta[- ]cell|β[- ]cell|insulin secretion|K.?ATP|islet|hyperinsulin`.
- **`steroidogenic_block_acth_drive`**: `GO:0006702` androgen biosynthetic process; `GO:0006704` glucocorticoid biosynthetic process; `GO:0006694` steroid biosynthetic process; `GO:0006700` C21-steroid hormone biosynthetic process; `GO:0006705` mineralocorticoid biosynthetic process; `GO:0006703` estrogen biosynthetic process; `GO:0034651` cortisol biosynthetic process; `GO:0032342` aldosterone biosynthetic process; node name matches `steroidogen|cortisol (synth|defici|biosynth)|androgen (excess|synth|biosynth|defici)|ACTH|adrenal (hyperplasia|insufficien|cortex)|21-hydroxylase|precursor (accumul|shunt)|mineralocorticoid (excess|defici)`.
- **`mtdna_maintenance_defect`**: `GO:0006264` mitochondrial DNA replication; `GO:0032042` mitochondrial DNA metabolic process; `GO:0043504` mitochondrial DNA repair; node name matches `mtDNA|mitochondrial DNA|mitochondrial (dNTP|nucleotide)|dNTP pool|nucleotide pool`; causal gene symbol matches `^(POLG|POLG2|TWNK|TK2|DGUOK|RRM2B|MPV17|SUCLA2|SUCLG1|TYMP|SLC25A4|MGME1|DNA2|RNASEH1|TFAM|FBXL4|SSBP1|ABAT|AGK|TOP3A|LIG3)$` (entry list only, not counted as a node match).
- **`mitochondrial_dynamics_imbalance`**: `GO:0008053` mitochondrial fusion; `GO:0000266` mitochondrial fission; node name matches `mitochondrial (fusion|fission|fragment|dynamics|network|hyperfus|elongat)|cristae`; causal gene symbol matches `^(OPA1|MFN2|DNM1L|MFF|GDAP1|SLC25A46|MSTO1|FIS1|OPA3|YME1L1|OMA1|MIEF1|MIEF2|AFG3L2|SPG7|TMEM135|MTFP1)$` (entry list only, not counted as a node match).
- **`homocysteine_remethylation_failure`**: `GO:0006730` one-carbon metabolic process; `GO:0050667` homocysteine metabolic process; `GO:0009086` obsolete methionine biosynthetic process; `GO:0046655` folic acid metabolic process; `GO:0009235` cobalamin metabolic process; `GO:0015889` cobalamin transport; `GO:0046653` tetrahydrofolate metabolic process; `GO:0035999` tetrahydrofolate interconversion; node name matches `homocyst|methionine synthase|remethylation|folate|cobalamin|one-carbon|megaloblast|methyl.?trap|vitamin B12|S-adenosylmethionine|methylation capacity`.
- **`cholesterol_biosynthesis_block`**: `GO:0006695` cholesterol biosynthetic process; `GO:0016126` sterol biosynthetic process; `GO:0008299` isoprenoid biosynthetic process; node name matches `cholesterol (bio)?synth|sterol (bio)?synth|sterol (precursor|intermediate)|7-dehydrocholesterol|desmosterol|lathosterol|mevalon|isoprenoid`; causal gene symbol matches `^(DHCR7|DHCR24|SC5D|EBP|NSDHL|LSS|MSMO1|HSD17B7|CYP51A1|LBR|TM7SF2|SQLE|FDFT1|MVK|PMVK|MVD|FDPS|MBTPS2|SREBF1)$` (entry list only, not counted as a node match).
- **`thymocyte_development_block`**: `GO:0050852` T cell receptor signaling pathway; `GO:0033077` T cell differentiation in thymus; `GO:0033151` V(D)J recombination; `GO:0030217` T cell differentiation; `GO:0042098` T cell proliferation; node name matches `T[- ]cell receptor|\bTCR\b|thymocyte|V\(D\)J|T[- ]cell (development|lymphopen|deficien|differentiation)|thym(ic|us) (output|hypoplasia|aplasia|develop|select)|common gamma|IL-?7\b`.
- **`b_cell_differentiation_antibody_deficiency`**: `GO:0030183` B cell differentiation; `GO:0050853` B cell receptor signaling pathway; `GO:0002317` plasma cell differentiation; `GO:0045190` isotype switching; `GO:0016446` somatic hypermutation of immunoglobulin genes; `GO:0002467` germinal center formation; node name matches `B[- ]cell (development|differentiation|maturation|deficien)|agammaglobulin|hypogammaglobulin|class[- ]switch|antibody (deficien|production)|pre-BCR|B[- ]cell receptor|plasma cell differentiation|immunoglobulin (deficien|production)`.
- **`canonical_nfkb_pathway_activation`**: `GO:0007249` canonical NF-kappaB signal transduction; `GO:0043123` positive regulation of canonical NF-kappaB signal transduction; `GO:0038061` non-canonical NF-kappaB signal transduction; `GO:0051092` obsolete positive regulation of NF-kappaB transcription factor activity; node name matches `NF-?κB|NF-kappa ?B|NF-kB|NFKB|\bIKK|NEMO|\bA20\b|linear ubiquitin|LUBAC`.
- **`rasopathy_ras_mapk_hyperactivation`**: `GO:0000165` MAPK cascade; `GO:0070371` ERK1 and ERK2 cascade; `GO:0007265` Ras protein signal transduction; node name matches `RAS[-/ ]?MAPK|MAPK|\bERK|RASopath|\bRAS\b`; causal gene symbol matches `^(PTPN11|SOS1|SOS2|RAF1|BRAF|KRAS|NRAS|HRAS|RIT1|RRAS|RRAS2|MRAS|LZTR1|SHOC2|PPP1CB|CBL|NF1|SPRED1|SPRED2|MAP2K1|MAP2K2|MAPK1|RASA1|EPHB4|RASA2)$` (entry list only, not counted as a node match).
- **`wnt_beta_catenin_pathway_activation`**: `GO:0060070` canonical Wnt signaling pathway; `GO:0016055` Wnt signaling pathway; `GO:0090090` negative regulation of canonical Wnt signaling pathway; node name matches `\bwnt|catenin|\bAPC\b|destruction complex|sclerostin|LRP5|LRP6`.
- **`notch_signaling_dysregulation`**: `GO:0007219` Notch signaling pathway; node name matches `\bnotch|\bJAG1|\bDLL[134]\b|RBPJ`; causal gene symbol matches `^(NOTCH1|NOTCH2|NOTCH3|NOTCH4|JAG1|JAG2|DLL1|DLL3|DLL4|RBPJ|MAML\d|HES7|LFNG|MESP2|POGLUT1|POFUT1|EOGT|PSENEN|NCSTN|ADAM10)$` (entry list only, not counted as a node match).
- **`type_i_interferonopathy`**: `GO:0060337` type I interferon-mediated signaling pathway; `GO:0032606` type I interferon production; `GO:0034340` response to type I interferon; `GO:0039529` RIG-I signaling pathway; `GO:0039530` MDA-5 signaling pathway; node name matches `type I interferon|type 1 interferon|interferonopath|interferon signature|interferon-stimulated|\bISG|MDA5|RIG-I|MAVS`.
- **`distal_nephron_sodium_handling`**: `GO:0070294` renal sodium ion absorption; `GO:0035725` sodium ion transmembrane transport; `GO:0055078` sodium ion homeostasis; `GO:0055075` potassium ion homeostasis; `GO:0032342` aldosterone biosynthetic process; `GO:0002018` renin-angiotensin regulation of aldosterone production; node name matches `renin|aldosteron|salt[- ]wasting|sodium (reabsorption|retention|wasting|loss)|ENaC|mineralocortic|\bNCC\b|NKCC2|volume (depletion|expansion|contraction)|kaliure|potassium (secretion|wasting)`.
- **`immune_complex_and_autoantibody_injury`**: `GO:0002455` humoral immune response mediated by circulating immunoglobulin; `GO:0006958` complement activation, classical pathway; `GO:0001788` antibody-dependent cellular cytotoxicity; `GO:0002377` immunoglobulin production; node name matches `immune[- ]complex|autoantibod|antibody[- ]mediated|complement[- ]mediated|cryoglobulin|(mesangial|subendothelial|subepithelial) deposit`.
- **`procollagen_misfolding_secretion_defect`**: `GO:0005201` extracellular matrix structural constituent; `GO:0030020` extracellular matrix structural constituent conferring tensile strength; `GO:0030199` collagen fibril organization; `GO:0032964` collagen biosynthetic process; node name matches `collagen|triple helix|procollagen`; causal gene symbol matches `^(COL1A1|COL1A2|COL2A1|COL3A1|COL5A1|COL5A2|COL9A[123]|COL10A1|COL11A[12]|COL4A[1-6]|COL6A[123]|COL7A1|COL12A1|COL17A1|CRTAP|P3H1|PPIB|SERPINH1|FKBP10|PLOD[123]|BMP1|SERPINF1|IFITM5|TMEM38B|SP7|CREB3L1|MBTPS2|KDELR2|SEC24D)$` (entry list only, not counted as a node match).
- **`gap_junction_connexin_channel_dysfunction`**: `GO:0005243` gap junction channel activity; `GO:0005921` gap junction; `GO:0010644` cell communication by electrical coupling; node name matches `gap junction|connexin|hemichannel`; causal gene symbol matches `^GJ[A-E]\d+$` (entry list only, not counted as a node match).
- **`v_atpase_organelle_acidification_failure`**: `GO:1902600` proton transmembrane transport; `GO:0007035` vacuolar acidification; `GO:0015701` bicarbonate transport; node name matches `V-ATPase|vacuolar.{0,14}ATPase|acidification|proton (secretion|pump)|tubular acidosis`; causal gene symbol matches `^(ATP6V\w+|ATP6AP1|ATP6AP2|TCIRG1|TMEM199|CCDC115|VMA21|SLC4A1|FOXI1|WDR72)$` (entry list only, not counted as a node match).
- **`gnrh_neuron_hpg_axis_failure`**: `GO:0032274` gonadotropin secretion; `GO:0032275` luteinizing hormone secretion; `GO:0021828` gonadotrophin-releasing hormone neuronal migration to the hypothalamus; node name matches `GnRH|gonadotrop|hypothalamic-pituitary-gonadal|HPG axis|kisspeptin|pubert`; causal gene symbol matches `^(ANOS1|FGFR1|FGF8|PROK2|PROKR2|CHD7|GNRH1|GNRHR|KISS1|KISS1R|TAC3|TACR3|SEMA3A|SOX10|WDR11|HS6ST1|NSMF|FEZF1|IL17RD|DUSP6|SPRY4|FLRT3|MKRN3|DLK1|LHB|FSHB|NR0B1)$` (entry list only, not counted as a node match).
- **`calcium_sensing_pth_axis`**: `GO:0035898` parathyroid hormone secretion; `GO:0055074` calcium ion homeostasis; node name matches `parathyroid|\bPTH\b|calcium[- ]sensing|CaSR|hypocalc|hypercalc`; causal gene symbol matches `^(CASR|GNA11|AP2S1|PTH|GCM2|GATA3|TBX1|TBCE|FAM111A|GNAS|PTH1R|CDC73|MEN1|CYP27B1|VDR|CYP24A1|CLDN16|CLDN19|TRPM6)$` (entry list only, not counted as a node match).
- **`polyglucosan_body_formation`**: `GO:0005977` glycogen metabolic process; `GO:0005978` glycogen biosynthetic process; `GO:0005980` glycogen catabolic process; node name matches `glycogen|polyglucosan|lafora`; causal gene symbol matches `^(GBE1|EPM2A|NHLRC1|RBCK1|GYG1|GYS1|GYS2|PYGL|PYGM|PHKA1|PHKA2|PHKB|PHKG2|AGL|G6PC1|SLC37A4|GAA|PRKAG2|PGM1|PFKM|LAMP2)$` (entry list only, not counted as a node match).
- **`gh_igf1_axis_failure`**: `GO:0060396` growth hormone receptor signaling pathway; `GO:0048009` insulin-like growth factor receptor signaling pathway; `GO:0030252` growth hormone secretion; node name matches `growth hormone|IGF-?1|\bGH\b|somatotrop`; causal gene symbol matches `^(GH1|GHRHR|GHR|STAT5B|IGF1|IGF1R|IGFALS|PAPPA2|GHSR|POU1F1|PROP1|LHX3|LHX4|HESX1|BTK|RNPC3|IGF2)$` (entry list only, not counted as a node match).
- **`mucociliary_clearance_failure`**: `GO:0120197` mucociliary clearance; `GO:0070254` mucus secretion; `GO:0003351` epithelial cilium movement involved in extracellular fluid movement; node name matches `mucocili|mucus|bronchiecta|airway (obstruct|infection|coloni|plugg)|ciliary beat`.
- **`ferroptosis`**: `GO:0097707` ferroptosis; node name matches `ferropto|lipid peroxid|GPX4`.
- **`bone_marrow_failure_hsc_attrition`**: `GO:0030097` hemopoiesis; `GO:0019827` stem cell population maintenance; `GO:0060218` hematopoietic stem cell differentiation; `CL:0000037` hematopoietic stem cell; node name matches `bone marrow failure|hematopoietic stem|haematopoietic stem|\bHSC|pancytopen|marrow (hypoplasia|aplasia)`.
- **`ineffective_erythropoiesis`**: `GO:0030218` erythrocyte differentiation; `GO:0043249` erythrocyte maturation; `CL:0000038` erythroid progenitor cell; `CL:0000764` erythroid lineage cell; `CL:0000547` proerythroblast; node name matches `erythropoie|erythroid|erythroblast|dyserythropoie`.
- **`ribosomopathy_nucleolar_stress_p53`**: `GO:0042254` ribosome biogenesis; `GO:0006364` rRNA processing; `GO:0042274` ribosomal small subunit biogenesis; `GO:0042273` ribosomal large subunit biogenesis; `GO:0002181` cytoplasmic translation; node name matches `ribosom|nucleolar stress|rRNA`; excluding names matching `mitochondrial|mitoribosom|mt-rRNA`.
- **`endothelial_dysfunction_nitric_oxide`**: `GO:0006809` nitric oxide biosynthetic process; `GO:0042311` vasodilation; `GO:0001974` blood vessel remodeling; node name matches `endothelial (dysfunction|activation|injury)|nitric oxide|vasoconstrict|\beNOS`.
- **`cytotoxic_t_cell_tissue_destruction`**: `GO:0001913` T cell mediated cytotoxicity; `GO:0002456` T cell mediated immunity; `CL:0000625` CD8-positive, alpha-beta T cell; `CL:0000794` CD8-positive, alpha-beta cytotoxic T cell; node name matches `cytotoxic T|CD8|T[- ]cell[- ]mediated (cytotox|destruct|killing)`.
- **`copii_er_export_failure`**: `GO:0006888` endoplasmic reticulum to Golgi vesicle-mediated transport; `GO:0090110` COPII-coated vesicle cargo loading; node name matches `COPII|ER[- ]to[- ]Golgi|ER export|secretory (cargo|traffick)`; causal gene symbol matches `^(SEC23A|SEC23B|SEC24D|SAR1B|SEC31A|MIA3|TRAPPC\d+\w*|SEC16A|KLHL12|PREB|CTAGE5|TFG|TANGO2)$` (entry list only, not counted as a node match).
- **`osteoclast_failure_osteopetrosis`**: `GO:0045453` bone resorption; `GO:0030316` osteoclast differentiation; `GO:0046849` bone remodeling; `CL:0000092` osteoclast; node name matches `osteoclast|bone resorption|RANKL|osteopetro|ruffled border`; causal gene symbol matches `^(TCIRG1|CLCN7|OSTM1|SNX10|PLEKHM1|CA2|TNFSF11|TNFRSF11A|TNFRSF11B|CTSK|LRRK1|SLC29A3|FERMT3|IKBKG|CSF1R|MITF|SLC4A2|TRAF6)$` (entry list only, not counted as a node match).
- **`pyrin_inflammasome_il1_autoinflammation`**: `GO:0032611` interleukin-1 beta production; `GO:0070269` pyroptotic inflammatory response; `GO:0032621` interleukin-18 production; node name matches `IL-?1β|IL-?1 ?beta|interleukin-1|autoinflammat|inflammasome|pyrin|caspase-1|pyropto`.
- **`cytotoxic_granule_exocytosis_failure_hlh`**: `GO:0042267` natural killer cell mediated cytotoxicity; `GO:0002418` immune response to tumor cell; `GO:0043320` natural killer cell degranulation; node name matches `hemophagocyt|haemophagocyt|cytotoxic granule|perforin|degranulation defect|macrophage activation syndrome|NK[- ]cell cytotox`; causal gene symbol matches `^(PRF1|UNC13D|STX11|STXBP2|RAB27A|LYST|AP3B1|SH2D1A|XIAP|ITK|CD27|CD70|MAGT1|NLRC4|CDC42|RHOG)$` (entry list only, not counted as a node match).
- **`elastic_fiber_assembly_failure`**: `GO:0048251` elastic fiber assembly; `GO:0085029` extracellular matrix assembly; node name matches `elast`; causal gene symbol matches `^(ELN|EFEMP2|FBLN5|LTBP4|LOX|ATP6V0A2|ATP6V1A|ATP6V1E1|PYCR1|ALDH18A1|GORAB|RIN2|SLC2A10|ATP7A|FBN1|FBN2|MFAP5|LOXL1)$` (entry list only, not counted as a node match).
- **`melanin_biosynthesis_failure`**: `GO:0042438` melanin biosynthetic process; `GO:0032438` melanosome organization; `GO:0030318` melanocyte differentiation; `CL:0000148` melanocyte; node name matches `melan`; causal gene symbol matches `^(TYR|OCA2|TYRP1|SLC45A2|SLC24A5|LRMDA|GPR143|DCT|MC1R|PMEL|MLANA|TPCN2)$` (entry list only, not counted as a node match).
- **`hair_bundle_mechanotransduction_failure`**: `GO:0060088` auditory receptor cell stereocilium organization; `GO:0060122` inner ear receptor cell stereocilium organization; `GO:0050910` detection of mechanical stimulus involved in sensory perception of sound; `GO:0007605` sensory perception of sound; node name matches `stereocili|hair bundle|mechanotransduction|tip link|\bMET\b`.
- **`skeletal_muscle_sarcomere_thin_filament_dysfunction`**: `GO:0045214` sarcomere organization; `GO:0030239` myofibril assembly; `GO:0003009` skeletal muscle contraction; `GO:0030240` skeletal muscle thin filament assembly; node name matches `sarcomer|myofibril|thin filament|thick filament|nemaline|Z-dis[ck]`; causal gene symbol matches `^(ACTA1|NEB|TPM2|TPM3|TNNT1|TNNT3|TNNI2|TNNC2|CFL2|LMOD3|KLHL40|KLHL41|KBTBD13|MYPN|MYH2|MYH3|MYH7|MYH8|MYBPC1|TTN|RYR1|MTM1|DNM2|BIN1|SELENON|STAC3|CACNA1S|ORAI1|STIM1)$` (entry list only, not counted as a node match).
- **`ureteric_bud_induction_branching_failure`**: `GO:0001822` kidney development; `GO:0001657` ureteric bud development; `GO:0001658` branching involved in ureteric bud morphogenesis; node name matches `ureteric bud|nephrogen|metanephr|kidney development|renal (hypoplasia|agenesis|dysplasia|hypodysplasia)|nephron (endowment|number)`; causal gene symbol matches `^(RET|GDNF|GFRA1|PAX2|EYA1|SIX1|SIX5|SALL1|GATA3|HNF1B|FRAS1|FREM1|FREM2|GRIP1|ITGA8|GREB1L|NPNT|WNT4|ROBO2|SLIT2|DSTYK|TBX18|CHD1L|SOX17|UPK3A|BMP4)$` (entry list only, not counted as a node match).
- **`axon_guidance_midline_failure`**: `GO:0007411` axon guidance; `GO:0007409` axonogenesis; node name matches `axon (guidance|pathfinding|outgrowth)|commissur|midline crossing|growth cone|decussat`; causal gene symbol matches `^(ROBO3|ROBO1|DCC|NTN1|SLIT2|L1CAM|KIF21A|TUBB3|TUBB2B|CHN1|PHOX2A|EPHB2|SEMA3A|PLXNA1|DRAXIN|EPHA4|RAD51|ARHGEF7)$` (entry list only, not counted as a node match).
- **`insulin_resistance`**: `GO:0008286` insulin receptor signaling pathway; `GO:0032869` cellular response to insulin stimulus; node name matches `insulin resistan|insulin signal|insulin receptor|lipodystroph|ectopic (fat|lipid)|hyperinsulin`; causal gene symbol matches `^(INSR|AGPAT2|BSCL2|CAV1|CAVIN1|LMNA|PPARG|PLIN1|AKT2|PIK3R1|LIPE|CIDEC|ZMPSTE24|POLD1|TBC1D4|LEP|LEPR)$` (entry list only, not counted as a node match).
- **`na_k_atpase_pump_failure`**: `GO:0005391` P-type sodium:potassium-exchanging transporter activity; node name matches `Na\+?/K\+?|sodium[-/ ]potassium|Na,K|sodium pump`; causal gene symbol matches `^(ATP1A1|ATP1A2|ATP1A3|ATP1B\d|FXYD2)$` (entry list only, not counted as a node match).
- **`nuclear_envelope_laminopathy`**: `GO:0006998` nuclear envelope organization; `GO:0005652` nuclear lamina; `GO:0005635` nuclear envelope; node name matches `nuclear (envelope|lamina|membrane)|\blamin\b|lamin A|laminopath|progerin|prelamin|nucleoskelet|LINC complex`; causal gene symbol matches `^(LMNA|LMNB1|LMNB2|ZMPSTE24|EMD|LBR|TMPO|SYNE1|SYNE2|SUN1|SUN2|BANF1|LEMD2|LEMD3|TOR1A|TOR1AIP1|NUP\d+)$` (entry list only, not counted as a node match).
- **`dna_replication_licensing_fork_stress`**: `GO:0006270` DNA replication initiation; `GO:0031297` replication fork processing; `GO:0006260` DNA replication; node name matches `replication (licens|origin|initiation|fork|stress)|pre-replication|replisome`; causal gene symbol matches `^(ORC1|ORC4|ORC6|CDT1|CDC6|CDC45|GMNN|MCM\d+|GINS\d|POLE|POLE2|POLA1|POLD1|DONSON|RECQL4|ATR|ATRIP|DNA2|RBBP8|TONSL|CTC1)$` (entry list only, not counted as a node match).
- **`bacterial_exotoxin_intoxication`**: `GO:0090729` toxin activity; node name matches `toxin|superantigen`.
- **`ocular_pathological_neovascularization`**: `GO:0001525` angiogenesis; `GO:0048010` vascular endothelial growth factor receptor signaling pathway; `GO:0002040` sprouting angiogenesis; node name matches `neovascular|angiogen|VEGF|vascular (leak|permeab)|macular (o)?edema`.
- **`terminal_and_classical_complement_deficiency`**: `GO:0006956` complement activation; `GO:0006958` complement activation, classical pathway; `GO:0006957` complement activation, alternative pathway; `GO:0001905` activation of membrane attack complex; node name matches `complement|membrane attack`.
- **`hippo_yap_taz_dysregulation`**: `GO:0035329` hippo signaling; node name matches `hippo|\bYAP|\bTAZ\b|TEAD`.
- **`bmp_signaling_dysregulation`**: `GO:0030509` BMP signaling pathway; `GO:0030510` regulation of BMP signaling pathway; node name matches `\bBMP|ALK1|endoglin|SMAD1|heterotopic ossif|arteriovenous|telangiect`.
- **`gs_alpha_camp_pka_signaling`**: `GO:0007189` adenylate cyclase-activating G protein-coupled receptor signaling pathway; `GO:0007186` G protein-coupled receptor signaling pathway; node name matches `\bcAMP\b|Gs.?alpha|Gsα|GNAS|\bPKA\b|protein kinase A`; causal gene symbol matches `^(GNAS|PRKAR1A|PRKACA|PRKACB|PDE4D|PDE11A|PDE8B|PDE3A|ADCY5|GPR101|MC2R|TSHR|LHCGR|FSHR|AVPR2|PTH1R|MC4R)$` (entry list only, not counted as a node match).

## Appendix: example conformer nodes

The nodes the review cited as instances of each proposed chain, as `entry`: node name.
These are starting points for wiring, not a complete list. A node that conformed to a
module on 2026-12-26 is marked with that module. Four of the created modules have a list
here, and the marks naming the module itself are links described in its section: all 12
example nodes of `megakaryocyte_proplatelet_formation_failure`,
`mtdna_maintenance_defect` and `thymocyte_developmental_arrest`, and 10 of the 12 of
`regulatory_t_cell_suppression_failure`. The module's notes exclude the other two, one
as resistance of effector T cells to intact regulatory T cells and one as a shift in the
Th17 to regulatory T cell ratio in cross-sectional data.

**`early_b_lymphopoiesis_arrest`**

- `X-linked_Agammaglobulinemia`: Arrest of B-Cell Development at the Pre-B Stage
- `X-linked_Agammaglobulinemia`: BTK Loss of Function Impairs B-Cell Receptor Signaling
- `Autosomal_Agammaglobulinemia`: Impaired B-Cell Development
- `Autosomal_Agammaglobulinemia`: Impaired Pre-B-Cell Receptor Assembly
- `Bone_Marrow_Failure_Syndrome_4`: Block in Early B-Cell Development
- `Early-onset_Combined_Immunodeficiency_With_Low_Ig_Due_To_Dominant_Negative_IKAROS_Mutation`: Early B Cell Developmental Arrest
- `Combined_Immunodeficiency_Due_To_Dimerization_Defective_IKAROS_Mutation`: Impaired B Cell Development and Antibody Production
- `Sideroblastic_Anemia_B-Cell_Immunodeficiency_Periodic_Fevers_and_Developmental_Delay`: Pre-B-Cell Maturation Arrest
- `Severe_Combined_Immunodeficiency_Due_To_DNA-PKcs_Deficiency`: Arrested T- and B-Lymphocyte Development (already conforms to `thymocyte_developmental_arrest#Arrest of Thymocyte Development or Failed Thymic Selection`)
- `Radioulnar_Synostosis_with_Amegakaryocytic_Thrombocytopenia`: B-Cell Developmental Arrest

**`beta_cell_stress_apoptotic_loss`**

- `Type_2_Diabetes_Mellitus`: Islet Amyloid Polypeptide Oligomer Proteotoxicity
- `Microcephaly_Epilepsy_And_Diabetes_Syndrome_2`: Beta-Cell ER Stress
- `Diabetes_Deafness_Developmental_Delay_and_Short_Stature_Syndrome`: Beta-Cell ER Stress Under Proinsulin Folding Load
- `Wolfram_Syndrome`: Cytosolic Calcium Dysregulation
- `Wolcott-Rallison_Syndrome`: ER-Stress-Induced Beta-Cell Failure
- `Wolfram_Syndrome`: Beta Cell Apoptosis
- `Juvenile-Onset_Diabetes_Mellitus_with_Central_and_Peripheral_Neurodegeneration`: Pancreatic Beta-Cell Apoptosis via BIM and PUMA
- `Friedreich_Ataxia`: Pancreatic Beta-Cell Apoptosis
- `Microcephaly_Short_Stature_and_Impaired_Glucose_Metabolism_1`: Beta-Cell Oxidative Stress and Intrinsic Apoptosis
- `Microcephaly_Short_Stature_and_Impaired_Glucose_Metabolism_2`: Pancreatic Beta-Cell Secretory Failure and Apoptosis
- `Microcephaly_Short_Stature_and_Impaired_Glucose_Metabolism_1`: Progressive Beta-Cell Mass Loss
- `Wolcott-Rallison_Syndrome`: Insulin Deficiency

**`constitutive_canonical_nfkb_activation`**

- `BENTA_Disease`: Constitutive NF-kappaB Activation
- `Primary_Central_Nervous_System_Lymphoma`: Constitutive Canonical NF-kB Activation
- `Marginal_Zone_Lymphoma`: Constitutive NF-kB Pathway Activation
- `Familial_Pityriasis_Rubra_Pilaris`: Keratinocyte NF-kappaB Hyperactivation
- `ROSAH_Syndrome`: Constitutive Canonical NF-kappaB Activation
- `Immunodeficiency_15A`: Enhanced Canonical NF-kappaB Signalling
- `OTULIN-Related_Autoinflammatory_Syndrome`: Increased Canonical NF-kB Signaling
- `CYLD_Cutaneous_Syndrome`: NF-kappaB Pathway Derepression
- `Psoriasis`: CARD14 Gain-of-Function NF-kappaB Activation
- `MALT_Lymphoma`: NF-kB-Activating Translocations
- `Familial_Expansile_Osteolysis`: Ligand-Independent RANK Signalling and NF-kappaB Activation
- `SQSTM1-related_Multisystem_Proteinopathy`: Enhanced RANKL-NF-kB Signalling in Osteoclast Precursors

**`nfkb_activation_failure_immunodeficiency`**

- `IKK2_Deficiency`: Failure of Canonical NF-kappaB Activation
- `MyD88_Deficiency`: Defective NF-kappaB and MAPK Activation
- `Immunodeficiency_67`: Defective NF-kappaB and MAPK Activation
- `Immunodeficiency_37`: Defective Antigen Receptor-Induced NF-kappaB Activation
- `Combined_Immunodeficiency_Due_To_MALT1_Deficiency`: Defective CBM Signalosome Signaling to NF-kappaB
- `Immunodeficiency_89_And_Autoimmunity`: Impaired CBM Complex NF-kappaB Signaling
- `Immunodeficiency_57`: Impaired NF-kappaB and MAPK Signalling
- `Ectodermal_Dysplasia_and_Immunodeficiency_2`: Constitutive NF-kB Inhibition by Gain-of-Function IkBa
- `CARMIL2_Deficiency`: Failure of CD28-Dependent Canonical NF-kB Activation
- `Autoinflammation_With_Episodic_Fever_And_Immune_Dysregulation`: Attenuated Canonical NF-kappaB Signalling
- `Immunodeficiency_11B_With_Atopic_Dermatitis`: Attenuated NF-kB, JNK and mTORC1 Signaling Downstream of the Antigen Receptor
- `Incontinentia_Pigmenti`: Impaired Canonical NF-kB Activation

**`distal_cholesterol_synthesis_block`**

- `Smith-Lemli-Opitz_syndrome`: DHCR7 Deficiency
- `Smith-Lemli-Opitz_syndrome`: 7-Dehydrocholesterol Accumulation
- `Lathosterolosis`: Lathosterol Accumulation
- `MEND_Syndrome`: Sterol Precursor Accumulation and Cholesterol Deficiency
- `MSMO1_Deficiency`: MSMO1 Deficiency
- `MSMO1_Deficiency`: Impaired Distal Cholesterol Biosynthesis
- `CHILD_Syndrome`: Impaired Sterol C4-Demethylation
- `X-linked_Chondrodysplasia_Punctata_2`: EBP Sterol-Delta8-Isomerase Deficiency
- `Greenberg_Dysplasia`: LBR Sterol C14-Reductase Deficiency
- `Regressive_Spondylometaphyseal_Dysplasia`: Accumulation of Cholesta-8,14-dien-3-beta-ol and Impaired Cholesterol Biosynthesis
- `Hypotrichosis_14`: Impaired Local Lanosterol and Cholesterol Synthesis
- `Cytochrome_P450_Oxidoreductase_Deficiency`: Reduced Chondrocyte Sterol Synthesis and Hedgehog Signalling

**`mevalonate_isoprenoid_depletion`**

- `Muscular_Dystrophy_Limb-girdle_Autosomal_Recessive_28`: Mevalonate Pathway Flux Reduction
- `Muscular_Dystrophy_Limb-girdle_Autosomal_Recessive_28`: Isoprenoid Depletion and Impaired Protein Geranylgeranylation
- `Mevalonate_Kinase_Deficiency`: Mevalonate Kinase Deficiency and Isoprenoid Shortage
- `Statin_Toxicity`: Depletion of Mevalonate Pathway Isoprenoid Intermediates
- `Muscular_Dystrophy_Congenital_Hearing_Loss_And_Ovarian_Insufficiency_Syndrome`: Geranylgeranyl Pyrophosphate Depletion
- `Perrault_Syndrome`: Isoprenoid Synthesis and Protein Prenylation Failure
- `Porokeratosis`: Cholesterol and Non-Sterol Isoprenoid Depletion
- `Porokeratosis`: Biallelic Mevalonate Pathway Enzyme Deficiency

**`procoagulant_factor_deficiency_clot_failure`**

- `Hemophilia_A`: Factor VIII Deficiency
- `Hemophilia_B`: Factor IX Deficiency
- `Hemophilia`: Intrinsic Tenase Complex Failure
- `Hemophilia_A`: Impaired Thrombin Generation
- `Congenital_Factor_X_Deficiency`: Reduced Thrombin Generation
- `Congenital_Factor_X_Deficiency`: Impaired Fibrin Clot Formation
- `Congenital_Factor_V_Deficiency`: Impaired Fibrin Clot Formation
- `Congenital_Prothrombin_Deficiency`: Impaired Fibrinogen-to-Fibrin Conversion
- `Factor_XIII_A_Subunit_Deficiency`: Mechanically Unstable Fibrin Clot
- `Congenital_Hypofibrinogenemia`: Impaired Fibrin Clot Formation
- `Vitamin_K_Dependent_Coagulation_Factor_Deficiency`: Undercarboxylated, functionally defective coagulation factors
- `Chlorophacinone_Poisoning`: Functional Deficiency of Coagulation Factors II, VII, IX and X

**`copii_bulky_cargo_export_failure`**

- `Chylomicron_Retention_Disease`: Defective COPII Coat Assembly at Endoplasmic Reticulum Exit Sites
- `Chylomicron_Retention_Disease`: Failed Pre-Chylomicron Transport Vesicle Export from the Endoplasmic Reticulum
- `X-Linked_Spondyloepiphyseal_Dysplasia_Tarda`: Impaired Sar1 Cycling and COPII Megacarrier Formation
- `X-Linked_Spondyloepiphyseal_Dysplasia_Tarda`: Procollagen Retention in Dilated Rough Endoplasmic Reticulum
- `Cole-Carpenter_Syndrome`: SEC24D/COPII-dependent procollagen ER export failure
- `Congenital_Dyserythropoietic_Anemia`: CDA II COPII trafficking and hypoglycosylation defect
- `Hereditary_Spastic_Paraplegia_49`: Destabilised COPII Coat and ER Exit Site Failure
- `TRAPPC12-Related_Encephalopathy`: Reduced COPII Outer-Coat Assembly
- `TRAPPC12-Related_Encephalopathy`: Delayed ER-to-Golgi Transport
- `Spondyloepiphyseal_Dysplasia_Kondo-Fu_Type`: ER Retention of Collagen in Chondrocytes
- `Combined_Factor_V_And_Factor_VIII_Deficiency`: Impaired ER-to-Golgi Export of Factor V and Factor VIII

**`cytotoxic_lymphocyte_lytic_killing_failure`**

- `Hemophagocytic_Lymphohistiocytosis`: Defective Cytotoxic Granule Exocytosis
- `Hemophagocytic_Lymphohistiocytosis`: Impaired Lymphocyte Cytotoxicity (already conforms to `cytokine_storm_hyperinflammation#Uncontrolled Immune Activation Trigger`)
- `Griscelli_Syndrome_Type_2`: Loss of Cytotoxic Granule Exocytosis (already conforms to `lysosome_related_organelle_biogenesis#Failure of Other Lysosome-Related Organelles Sharing the Machinery`)
- `Chediak-Higashi_Syndrome`: Leukocyte Dysfunction and Impaired Cytotoxicity (already conforms to `lysosome_related_organelle_biogenesis#Failure of Other Lysosome-Related Organelles Sharing the Machinery`)
- `Chronic_Lymphocytic_Inflammation_With_Pontine_Perivascular_Enhancement_Responsive_To_Steroids`: Impaired Cytotoxic Lymphocyte Granule-Mediated Killing
- `Combined_Immunodeficiency_Due_To_DOCK8_Deficiency`: Defective NK Cell Lytic Immunological Synapse
- `DOCK2_Deficiency`: Impaired NK Cell Degranulation
- `Severe_Combined_Immunodeficiency_Due_To_CORO1A_Deficiency`: Impaired NK-Cell Lytic Synapse Function
- `Immunodeficiency_64`: Impaired NK Cell Cytotoxic Synapse Assembly
- `STIM1_Deficiency`: Impaired NK Cell Cytotoxic Function
- `X-linked_Lymphoproliferative_Disease_Due_To_SH2D1A_Deficiency`: 2B4/NTB-A Inhibitory Switch on NK Cells
- `Hermansky_Pudlak_Syndrome`: Leukocyte Granule Trafficking Failure

**`distal_nephron_salt_wasting`**

- `Pseudohypoaldosteronism_Type_IB1_Autosomal_Recessive`: Distal nephron ENaC sodium reabsorption failure
- `Pseudohypoaldosteronism_Type_IB2_Autosomal_Recessive`: Distal nephron ENaC sodium reabsorption failure
- `Pseudohypoaldosteronism_Type_IB3_Autosomal_Recessive`: Extracellular volume depletion
- `Autosomal_Dominant_Pseudohypoaldosteronism_Type_1`: Impaired Distal Nephron Sodium Reabsorption
- `Autosomal_Dominant_Pseudohypoaldosteronism_Type_1`: Compensatory Renin-Angiotensin-Aldosterone Activation
- `Bartter_Syndrome`: Compensatory Distal Sodium Reabsorption and Potassium Wasting
- `Bartter_Syndrome`: NKCC2 Apical Cotransport Failure (Type 1)
- `Gitelman_Syndrome`: NCC loss in distal convoluted tubule
- `Gitelman_Syndrome`: Collecting-duct potassium and hydrogen wasting
- `EAST_Syndrome`: Distal Tubule Salt Wasting
- `Early-onset_Familial_Hypoaldosteronism`: Renal sodium wasting and potassium retention
- `Addisons_Disease`: Reduced Aldosterone Production

**`distal_nephron_salt_retention`**

- `Primary_Aldosteronism`: Mineralocorticoid Receptor Overactivation in the Distal Nephron
- `Liddle_Syndrome`: ENaC gain of function in distal nephron
- `Liddle_Syndrome`: Renal potassium wasting
- `Apparent_Mineralocorticoid_Excess`: Cortisol-Mediated Mineralocorticoid Receptor Activation
- `Apparent_Mineralocorticoid_Excess`: Extracellular Volume Expansion
- `Pseudohypoaldosteronism_Type_2D`: Increased Distal Nephron Sodium Chloride Reabsorption
- `Pseudohypoaldosteronism_Type_2E`: NCC Phosphorylation and Overactivity
- `Pseudohypoaldosteronism_Type_2E`: Increased Distal Nephron Salt Reabsorption
- `17_Alpha_Hydroxylase_17_20_Lyase_Deficiency`: Mineralocorticoid Receptor Overactivation
- `17_Alpha_Hydroxylase_17_20_Lyase_Deficiency`: Renin and Aldosterone Suppression

**`connexin_gap_junction_coupling_failure`**

- `GJB2-GJB6_Digenic_Nonsyndromic_Hearing_Loss`: Loss of Cochlear Connexin Gap-Junction Coupling
- `Cataract_1_Multiple_Types`: Loss of Connexin 50 Channel Function
- `Cataract_1_Multiple_Types`: Dominant Inhibition of Wild-type Lens Connexins
- `Keratitis-Ichthyosis-Deafness_Syndrome`: Loss of Gap Junction Intercellular Communication
- `Clouston_Syndrome`: Impaired Connexin 30 Trafficking
- `Erythrokeratodermia_Variabilis`: Impaired Gap Junction Assembly
- `Oculodentodigital_Dysplasia`: Dominant-negative GJA1 mutations disrupt gap junction communication
- `Hereditary_Spastic_Paraplegia_44`: Connexin-47 Channel Loss of Function (already conforms to `cns_myelin_failure#Oligodendrocyte-Lineage or Myelin-Membrane Insult`)
- `Hypomyelinating_Leukodystrophy_2`: Connexin-47 ER Retention and Unfolded Protein Response (already conforms to `misfolded_membrane_protein_retention#Endoplasmic Reticulum Quality Control Retention`)
- `Charcot-Marie-Tooth_Disease_Type_1`: Connexin-32 Gap Junction Failure in CMTX1 (already conforms to `schwann_cell_myelin_maintenance#Myelin Gene Dosage or Structural Lesion in Schwann Cells`)
- `Craniometaphyseal_Dysplasia`: Connexin 43 Gap Junction Dysfunction
- `Bart-Pumphrey_Syndrome`: Cochlear Gap Junction Network Dysfunction

**`homocysteine_remethylation_failure`**

- `Methylcobalamin_Deficiency_Type_cblG`: Homocysteine Remethylation Block
- `Methylcobalamin_Deficiency_Type_cblE`: Impaired Homocysteine Remethylation
- `Methylcobalamin_Deficiency_Type_cblE`: Methyl-Group and Folate Trapping
- `MTHFD1_Deficiency`: Impaired Homocysteine Remethylation to Methionine
- `Imerslund-Grasbeck_Syndrome_Type_1`: Cobalamin-Dependent Enzyme Block
- `Imerslund-Grasbeck_Syndrome_Type_1`: Loss of Ileal Intrinsic Factor-Cobalamin Endocytosis
- `MMADHC-related_Disorder_of_Cobalamin_Metabolism_cblD_Type`: Loss of Cytosolic Cobalamin Routing to Methionine Synthase
- `Methylmalonic_Aciduria_and_Homocystinuria_cblL_Type`: Combined Methylmalonyl-CoA Mutase and Methionine Synthase Cofactor Deficiency
- `MMACHC-related_Methylmalonic_Aciduria_and_Homocystinuria_cblC_Type`: Hyperhomocysteinemia and hypomethioninemia
- `Methylmalonic_Acidemia_With_Homocystinuria_Type_cblJ`: Failure of Lysosomal Cobalamin Export to the Cytosol
- `Homocystinuria`: MTHFR remethylation pathway deficiency
- `Hereditary_Intrinsic_Factor_Deficiency`: Impaired intrinsic factor-dependent cobalamin absorption

**`ige_mast_cell_activation`**

- `Alpha-gal_Syndrome`: Alpha-gal-specific IgE and effector-cell sensitization
- `Fire_Ant_Poisoning`: Mast cell arming by venom-specific IgE
- `Urticaria`: MRGPRX2-Mediated Non-IgE Activation
- `Autoimmune_Disease_Multisystem_Infantile-onset_3`: Mast Cell Hyperactivation
- `Food_Allergy`: Mast Cell and Basophil Degranulation
- `Urticaria`: Cutaneous Mast-Cell Activation and Degranulation
- `Mast_Cell_Activation_Syndrome`: Mast Cell Degranulation and Mediator Release
- `Systemic_Mastocytosis`: Mast Cell Mediator Release
- `Thunderstorm_Asthma`: IgE-Mediated Mast Cell Activation and Type 2 Airway Inflammation
- `Anisakiasis`: Anisakis IgE-Mediated Immediate Hypersensitivity
- `Carboxypeptidase_N_Deficiency`: Mast Cell Histamine Release
- `Prurigo_Nodularis`: Mast Cell and Eosinophil Degranulation

**`il23_il17_type17_inflammation`**

- `Psoriasis`: IL-23/IL-17 Axis
- `Ankylosing_Spondylitis`: IL-23/IL-17 Axis Activation
- `Familial_Pityriasis_Rubra_Pilaris`: IL-23/IL-17 Axis Amplification
- `Hidradenitis_Suppurativa`: Th17-Driven Adaptive Inflammation
- `Psoriatic_Arthritis`: Innate Immune Activation and IL-17-Expressing Mast Cells
- `Crohn_Disease`: IL-23/Th17 Axis Dysregulation
- `Prurigo_Nodularis`: Th17 and Th22 Cutaneous Inflammation
- `Periodontitis`: Th17 Expansion and Neutrophil-Rich Periodontal Inflammation
- `Leukocyte_Adhesion_Deficiency_1`: Dysregulated IL-23/IL-17 Axis at Barrier Sites
- `Netherton_Syndrome`: IL-17/IL-36 inflammatory amplification
- `Behcets_Disease`: Th1/Th17 Cytokine Imbalance
- `Epidermolytic_Hyperkeratosis_2`: Cutaneous TH17 Inflammation

**`il17_immunity_deficiency`**

- `Chronic_Mucocutaneous_Candidiasis`: Deficient IL-17A, IL-17F and IL-22 Production
- `Chronic_Mucocutaneous_Candidiasis`: IL-17 Receptor and ACT1 Adaptor Deficiency
- `Autosomal_Dominant_Hyper-IgE_Syndrome`: Impaired Th17 differentiation and IL-17/IL-22 immunity
- `ZNF341_Deficiency`: Impaired Th17 differentiation and IL-17/IL-22 immunity
- `Combined_Immunodeficiency_Due_To_DOCK8_Deficiency`: Th17 Differentiation Block
- `Combined_Immunodeficiency_Due_To_MALT1_Deficiency`: Impaired Th17 Immunity
- `Immunodeficiency_53`: Impaired Th17 Differentiation
- `CARMIL2_Deficiency`: Reduced Th17 Effector Output
- `Autoimmune_Polyendocrinopathy`: Neutralizing Th17-Cytokine Autoantibodies and Mucosal Antifungal Failure
- `Mendelian_Susceptibility_To_Mycobacterial_Diseases_Due_To_Complete_IL12B_Deficiency`: Impaired IL-23-Dependent IL-17 Immunity
- `Mendelian_Susceptibility_To_Mycobacterial_Diseases_Due_To_Complete_IL12RB1_Deficiency`: Impaired IL-23-Dependent IL-17 Immunity
- `SOCS1_Haploinsufficiency`: Th17 Compartment Reduction

**`immune_complex_deposition_injury`**

- `Systemic_Lupus_Erythematosus`: Formation of Immune Complexes
- `Systemic_Lupus_Erythematosus`: Complement Pathway Dysregulation
- `Lupus_Nephritis`: Autoantibody Production and Immune Complex Formation
- `Lupus_Nephritis`: Complement Activation and Glomerular Inflammation
- `Autosomal_Systemic_Lupus_Erythematosus_Type_16`: Complement Consumption
- `Membranous_Nephropathy`: In situ subepithelial immune complex deposition
- `Pemphigus_Erythematosus`: Dermal-Epidermal Junction Immune Complex and Complement Deposition
- `Antisynthetase_Syndrome`: HARS Immune-Complex Activation of Alveolar Monocyte-Macrophages
- `Cryoglobulinemic_Vasculitis`: B-cell clonal immune-complex production

**`autoantibody_target_binding_injury`**

- `Neuromyelitis_Optica_Spectrum_Disorder`: Complement-Mediated Astrocyte Destruction
- `Neuromyelitis_Optica_Spectrum_Disorder`: AQP4 Endocytosis and Complement-Independent Cytotoxicity
- `Adult-Onset_Myasthenia_Gravis`: AChR Autoantibody Binding
- `Acquired_Epidermolysis_Bullosa`: Autoantibody Binding to Type VII Collagen at the Dermal-Epidermal Junction
- `Glomerulonephritis`: Anti-GBM Autoantibody Binding to Type IV Collagen
- `Type_B_Insulin_Resistance_Syndrome`: Anti-Insulin Receptor Autoantibodies
- `Cogan_Syndrome`: Autoantibodies bind CD148 on inner ear sensory epithelium and endothelial cells
- `Evans_Syndrome`: Antibody-Mediated Erythrocyte Destruction
- `Autoimmune_Hemolytic_Anemia`: Classical Complement Activation
- `Mucous_Membrane_Pemphigoid`: Fc Receptor and Complement Activation at the Basement Membrane Zone
- `Idiopathic_CD4_Lymphocytopenia`: Anti-CD4 T Cell Autoantibody-Mediated Lymphocyte Destruction
- `Autoimmune_Autonomic_Ganglionopathy`: Antibody-Mediated Ganglionic Acetylcholine Receptor Dysfunction (already conforms to `neurogenic_orthostatic_hypotension#Ganglionic Cholinergic Transmission Failure`)

**`ineffective_erythropoiesis`**

- `Beta_Thalassemia`: Ineffective Erythropoiesis
- `Alpha_Thalassemia`: Ineffective Erythropoiesis
- `Dominant_Beta-Thalassemia`: Ineffective Erythropoiesis
- `Dominant_Beta-Thalassemia`: Failure of Erythroid Protein Quality Control
- `Congenital_Dyserythropoietic_Anemia`: Ineffective erythropoiesis
- `Sideroblastic_Anemia_4`: Ineffective Erythropoiesis
- `DDX41-related_Hematologic_Malignancy_Predisposition_Syndrome`: Ineffective Erythropoiesis and Marrow Dysplasia
- `Developmental_And_Epileptic_Encephalopathy_50`: Dyserythropoiesis
- `Fibrosis_Neurodegeneration_And_Cerebral_Angiomatosis`: Dyserythropoiesis and Multinucleated Erythroblast Formation

**`unresolved_er_stress_secretory_cell_failure`**

- `Achondrogenesis_Type_II`: Chondrocyte Endoplasmic Reticulum Stress
- `Achondrogenesis_Type_II`: ER Stress-Associated Chondrocyte Apoptosis
- `Metaphyseal_Chondrodysplasia_Schmid_Type`: Collagen X Misfolding and ER Stress
- `Metaphyseal_Chondrodysplasia_Schmid_Type`: PERK-Mediated Disruption of Chondrocyte Differentiation
- `Severe_Congenital_Neutropenia_1_Autosomal_Dominant`: Endoplasmic Reticulum Stress and Unfolded Protein Response
- `Severe_Congenital_Neutropenia_1_Autosomal_Dominant`: Apoptosis of Granulocytic Precursors
- `Wolcott-Rallison_Syndrome`: Unresolved Endoplasmic Reticulum Stress
- `Wolfram_Syndrome`: Beta Cell Apoptosis
- `Spondyloepimetaphyseal_Dysplasia_Shohat_Type`: Chondrocyte Endoplasmic Reticulum Stress with PERK-CHOP Apoptotic Signaling
- `Interstitial_Lung_Disease_2`: Misfolded SP-A2 Retention in the Endoplasmic Reticulum
- `Marinesco-Sjogren_Syndrome`: PERK-Branch Unfolded Protein Response Activation
- `Cataract_9_Multiple_Types`: Unfolded Protein Response Activation in Lens

**`megakaryocyte_proplatelet_formation_failure`**

- `ANKRD26-Related_Thrombocytopenia`: Impaired Proplatelet Formation (already conforms to `megakaryocyte_proplatelet_formation_failure#Impaired Proplatelet Formation and Platelet Release`)
- `ETV6-Related_Thrombocytopenia`: Megakaryocyte Maturation Arrest (already conforms to `megakaryocyte_proplatelet_formation_failure#Defective Megakaryocyte Maturation`)
- `RUNX1_Familial_Platelet_Disorder`: Impaired Megakaryocyte Maturation (already conforms to `megakaryocyte_proplatelet_formation_failure#Defective Megakaryocyte Maturation`)
- `Platelet-type_Bleeding_Disorder_15`: Impaired Proplatelet Formation (already conforms to `megakaryocyte_proplatelet_formation_failure#Impaired Proplatelet Formation and Platelet Release`)
- `Platelet-type_Bleeding_Disorder_19`: Defective Proplatelet Formation (already conforms to `megakaryocyte_proplatelet_formation_failure#Impaired Proplatelet Formation and Platelet Release`)
- `TPM4-related_Platelet_Disorder`: Impaired Proplatelet Formation (already conforms to `megakaryocyte_proplatelet_formation_failure#Impaired Proplatelet Formation and Platelet Release`)
- `Thrombocytopenia_3`: Ectopic Proplatelet Release into the Bone Marrow Compartment (already conforms to `megakaryocyte_proplatelet_formation_failure#Impaired Proplatelet Formation and Platelet Release`)
- `Congenital_Amegakaryocytic_Thrombocytopenia_1`: Failure of Megakaryopoiesis (already conforms to `megakaryocyte_proplatelet_formation_failure#Defective Megakaryocyte Maturation`)
- `Bernard-Soulier_Syndrome`: Uncoupling of the Membrane Skeleton from the Megakaryocyte Cytoskeleton (already conforms to `megakaryocyte_proplatelet_formation_failure#Disorganized Megakaryocyte Cytoskeleton` and `megakaryocyte_proplatelet_formation_failure#Impaired Proplatelet Formation and Platelet Release`)
- `Sitosterolemia`: Megakaryocyte Demarcation Membrane System Defect (already conforms to `megakaryocyte_proplatelet_formation_failure#Defective Megakaryocyte Maturation`)
- `Takenouchi-Kosaki_Syndrome`: Defective Megakaryopoiesis and Proplatelet Formation (already conforms to `megakaryocyte_proplatelet_formation_failure#Impaired Proplatelet Formation and Platelet Release`)
- `Thrombocytopenia-Absent_Radius_Syndrome`: Megakaryocyte Maturation Failure (already conforms to `megakaryocyte_proplatelet_formation_failure#Defective Megakaryocyte Maturation`)

**`mitochondrial_fusion_fission_imbalance`**

- `Autosomal_Dominant_Optic_Atrophy`: Impaired Mitochondrial Inner-Membrane Fusion
- `Autosomal_Dominant_Optic_Atrophy`: Cristae Disorganization
- `Charcot-Marie-Tooth_Disease_Axonal_Autosomal_Recessive_Type_2A2B`: Fragmented and Clumped Mitochondrial Network
- `Charcot-Marie-Tooth_Disease_Type_2`: Impaired Mitochondrial Fission
- `Autosomal_Dominant_Charcot-Marie-Tooth_Disease_Type_2K`: Mitochondrial Network Fragmentation
- `Encephalopathy_Due_To_Defective_Mitochondrial_And_Peroxisomal_Fission_2`: Failure of DRP1-Mediated Organelle Scission
- `AFG3L2-related_Optic_Atrophy_And_Or_Spastic_Ataxia_Spectrum`: Dysregulated OPA1 Processing and Mitochondrial Fragmentation
- `Optic_Atrophy_14`: Disrupted Mitochondrial Network Dynamics
- `MSTO1-Related_Mitochondrial_Myopathy`: Impaired Mitochondrial Fusion and Network Fragmentation
- `Jeffries-Lakhani_Neurodevelopmental_Syndrome`: Mitochondrial Hyperfusion
- `Megaconial_Congenital_Muscular_Dystrophy`: Reduced Mitochondrial Fission
- `Mitochondrial_DNA_Depletion_Syndrome_14B`: Impaired Inner Mitochondrial Membrane Fusion
- `SLC25A46-Related_Hereditary_Motor_And_Sensory_Neuropathy`: Aberrant Mitochondrial Network Morphology

**`mtdna_maintenance_defect`**

- `Mitochondrial_DNA_Depletion_Syndrome_Myopathic_Form`: Imbalanced Mitochondrial dNTP Pool (already conforms to `mtdna_maintenance_defect#Mitochondrial dNTP Pool Insufficiency or Imbalance`)
- `Mitochondrial_Neurogastrointestinal_Encephalomyopathy`: Mitochondrial dNTP Pool Imbalance (already conforms to `mtdna_maintenance_defect#Mitochondrial dNTP Pool Insufficiency or Imbalance`)
- `Mitochondrial_DNA_Depletion_Syndrome_7`: Impaired Twinkle Helicase Function and mtDNA Replication (already conforms to `mtdna_maintenance_defect#mtDNA Replisome Defect or Inhibition`)
- `RNASEH1-Related_Progressive_External_Ophthalmoplegia`: Stalled and Incomplete mtDNA Replication (already conforms to `mtdna_maintenance_defect#Stalled or Error-Prone mtDNA Replication`)
- `Alpers-Huttenlocher_Syndrome`: Impaired Mitochondrial DNA Replication (already conforms to `mtdna_maintenance_defect#Stalled or Error-Prone mtDNA Replication`)
- `Mitochondrial_DNA_Depletion_Syndrome_3_Hepatocerebral_Type`: Liver-Predominant mtDNA Depletion (already conforms to `primary_oxphos_deficiency#Mitochondrial DNA Depletion or Deletion` and `mtdna_maintenance_defect#mtDNA Depletion or Multiple mtDNA Deletions`)
- `Autosomal_Dominant_Progressive_External_Ophthalmoplegia`: Multiple Large-Scale mtDNA Deletion Formation (already conforms to `mtdna_maintenance_defect#mtDNA Depletion or Multiple mtDNA Deletions` and `primary_oxphos_deficiency#Mitochondrial DNA Depletion or Deletion`)
- `SUCLA2-Related_Mitochondrial_DNA_Depletion_Syndrome`: Neuronal and Muscle mtDNA Depletion (already conforms to `primary_oxphos_deficiency#Mitochondrial DNA Depletion or Deletion` and `mtdna_maintenance_defect#mtDNA Depletion or Multiple mtDNA Deletions`)
- `FBXL4-Related_Mitochondrial_DNA_Depletion_Syndrome`: Mitochondrial DNA Depletion (already conforms to `primary_oxphos_deficiency#Mitochondrial DNA Depletion or Deletion` and `mtdna_maintenance_defect#mtDNA Depletion or Multiple mtDNA Deletions`)
- `Combined_Oxidative_Phosphorylation_Deficiency_33`: Multiple mtDNA Deletions in Post-Mitotic Tissue (already conforms to `primary_oxphos_deficiency#Mitochondrial DNA Depletion or Deletion` and `mtdna_maintenance_defect#mtDNA Depletion or Multiple mtDNA Deletions`)
- `Autosomal_Recessive_Progressive_External_Ophthalmoplegia_1`: Clonal Expansion Above the Biochemical Threshold (already conforms to `mtdna_maintenance_defect#Clonal Expansion of Deleted mtDNA Above the Biochemical Threshold`)
- `Hereditary_Spastic_Paraplegia_7`: Skeletal and Extraocular Muscle Mitochondrial Myopathy (already conforms to `mtdna_maintenance_defect#mtDNA Depletion or Multiple mtDNA Deletions` and `primary_oxphos_deficiency#Mitochondrial DNA Depletion or Deletion`)

**`notch_loss_of_signalling_developmental_malformation`**

- `Alagille_syndrome`: Attenuated portal vascular-to-cholangiocyte Notch signaling
- `Deafness_Congenital_Heart_Defects_And_Posterior_Embryotoxon`: Loss of Cell-Surface Jagged1 and Failure of Notch Trans-Activation
- `Adams-Oliver_Syndrome`: Reduced Canonical Notch Signaling
- `Dowling-Degos_Disease`: Gamma-Secretase Notch Cleavage Deficiency
- `Dowling-Degos_Disease`: Notch Receptor O-Glycosylation Deficiency
- `Hidradenitis_Suppurativa`: Gamma-Secretase Loss of Function
- `Neurodevelopmental_Disorder_With_Nonspecific_Brain_Abnormalities_And_With_Or_Without_Seizures`: Impaired Notch Signaling in Neural Progenitors
- `Autosomal_Recessive_Limb-Girdle_Muscular_Dystrophy`: Reduced Notch Signalling in Muscle Progenitors
- `Charcot-Marie-Tooth_Disease_Type_2`: Reduced JAG1 Cell Surface Expression
- `Congenital_Renal_Artery_Stenosis`: JAG1-Mediated Notch Vascular Signaling Defect
- `Neurocardiorenal_Malformation_Syndrome`: Reduced Notch Receptor Surface Presentation
- `MEGF10-related_Myopathy`: Impaired MEGF10 and Notch1 Signaling in Satellite Cells

**`notch_nicd_stabilisation_gain_of_signalling`**

- `Hajdu-Cheney_Syndrome`: Enhanced NOTCH2 signaling with increased osteoclastogenesis
- `Hajdu-Cheney_Syndrome`: NOTCH2 terminal-exon truncation escapes nonsense-mediated decay
- `Lateral_Meningocele_Syndrome`: NOTCH3 Gain of Function Through Loss of PEST-Mediated Degradation
- `Acute_Lymphoblastic_Leukemia`: T-ALL NOTCH1 and T-Cell Transcriptional Activation
- `Adenoid_Cystic_Carcinoma`: NOTCH1 Pathway Hyperactivation
- `Infantile_Myofibromatosis`: Activating NOTCH3 Signaling in Perivascular Myofibroblastic Precursors
- `FBXW7-Related_Neurodevelopmental_Disorder`: NOTCH Accumulation in Neural Stem Cells
- `Familial_Partial_Lipodystrophy`: NOTCH3 gain of function and adipose senescence

**`osteoclast_resorption_failure`**

- `Osteopetrosis`: Defective osteoclast acidification
- `Osteopetrosis`: Defective osteoclast differentiation (osteoclast-poor forms)
- `Autosomal_Recessive_Osteopetrosis_1`: Vacuolar Proton Pump Deficiency in Osteoclasts
- `Autosomal_Recessive_Osteopetrosis_1`: Progressive Skeletal Sclerosis
- `Autosomal_Recessive_Osteopetrosis_3`: Osteoclast Resorption Lacuna Acidification Failure
- `Autosomal_Recessive_Osteopetrosis_3`: Impaired Osteoclastic Bone Resorption
- `Pycnodysostosis`: Cathepsin K Deficiency in Osteoclasts
- `Craniometaphyseal_Dysplasia`: Impaired Osteoclast Differentiation and Bone Resorption
- `Craniometaphyseal_Dysplasia`: Connexin 43 Gap Junction Dysfunction
- `Gnathodiaphyseal_Dysplasia`: Osteoclast Differentiation Blockade and Apoptosis

**`procollagen_triple_helix_misfolding`**

- `Achondrogenesis_Type_II`: Type II Collagen Triple-Helix Destabilization
- `Spondyloepimetaphyseal_Dysplasia_Strudwick_Type`: Collagen Triple Helix Disruption
- `Osteogenesis_Imperfecta_Type_VIII`: Delayed Collagen Helix Folding and Chain Overmodification
- `Osteogenesis_Imperfecta_Type_III`: Dominant-Negative Collagen Defect
- `Marshall_Syndrome`: Dominant-Negative Poisoning of the Collagen XI Heterotrimer
- `Bethlem_Myopathy`: Defective intracellular collagen VI assembly
- `Steel_Syndrome`: Structurally Defective or Absent Collagen XXVII
- `Bone_Fragility_With_Contractures_Arterial_Rupture_And_Deafness`: Abnormal Type IV Collagen Triple Helix
- `COL11A2_Skeletal_Spectrum`: COL11A2 Dominant-Negative Disruption of Type XI Collagen
- `Osteogenesis_Imperfecta_Type_X`: Impaired Procollagen Quality Control and Defective Secretion
- `Cole-Carpenter_Syndrome`: SEC24D/COPII-dependent procollagen ER export failure
- `Stickler_Syndrome_Type_2`: Disorganized Cartilage Collagen Matrix

**`pyrin_inflammasome_autoinflammation`**

- `Familial_Mediterranean_Fever`: Autoinflammatory Pathway Activation
- `Familial_Mediterranean_Fever`: Gasdermin D-Mediated Pyroptosis
- `PAPA_Syndrome`: Enhanced PSTPIP1-Pyrin Binding
- `PAPA_Syndrome`: Excess IL-1beta Production
- `Mevalonate_Kinase_Deficiency`: Defective Protein Prenylation and Pyrin Inflammasome Activation
- `Mevalonate_Kinase_Deficiency`: Systemic Autoinflammation

**`germline_rasopathy_ras_mapk_hyperactivation`**

- `Noonan_Syndrome`: ERK Cascade Hyperactivation
- `Neurofibromatosis-Noonan_Syndrome`: RAS-MAPK Pathway Hyperactivation
- `Neurofibromatosis-Noonan_Syndrome`: Neurofibromin RAS-GAP Loss
- `CBL-related_Disorder`: RAS-MAPK Pathway Hyperactivation
- `CBL-related_Disorder`: Developmental RASopathy Phenotype
- `Cardiofaciocutaneous_Syndrome`: RAS-MAPK Pathway Hyperactivation
- `Noonan_Syndrome_11`: Constitutive M-Ras GTP Loading
- `Noonan_Syndrome_11`: RAS-MAPK and PI3K-AKT Pathway Hyperactivation
- `Neurofibromatosis_Type_1`: RAS-MAPK Pathway Hyperactivation (already conforms to `sustaining_proliferative_signaling#Constitutive Mitogenic Pathway Activation`)
- `Neurofibromatosis_Type_1`: Neurodevelopmental GABAergic Plasticity Defect
- `Neurofibroma`: RAS Pathway Hyperactivation
- `Capillary_Malformation-Arteriovenous_Malformation_Syndrome`: RAS-MAPK/ERK-driven arteriovenous malformation formation

**`regulatory_t_cell_suppression_failure`**

- `CTLA4_Haploinsufficiency`: Impaired regulatory T-cell suppression (already conforms to `regulatory_t_cell_suppression_failure#Loss of Regulatory T Cell Suppressive Function`)
- `DEF6_Deficiency`: Defective Regulatory T Cell Suppression (already conforms to `regulatory_t_cell_suppression_failure#Loss of Regulatory T Cell Suppressive Function`)
- `CD25_Deficiency`: Impaired Regulatory T Cell Suppression (already conforms to `regulatory_t_cell_suppression_failure#Loss of Regulatory T Cell Suppressive Function`)
- `IPEX_Syndrome`: FOXP3 Loss and Regulatory T Cell Deficiency (already conforms to `regulatory_t_cell_suppression_failure#Regulatory T Cell Lineage, IL-2 Receptor-STAT5 or CTLA-4 Machinery Lesion`)
- `STAT5B_Deficiency`: Regulatory T Cell Deficiency and Dysfunction (already conforms to `regulatory_t_cell_suppression_failure#Reduced Regulatory T Cell Number or Lineage Stability`)
- `SOCS1_Haploinsufficiency`: Defective Regulatory T Cell Compartment (already conforms to `regulatory_t_cell_suppression_failure#Reduced Regulatory T Cell Number or Lineage Stability`)
- `IKZF2-related_Combined_Immunodeficiency`: Proinflammatory Regulatory T Cell Dysfunction (already conforms to `regulatory_t_cell_suppression_failure#Reduced Regulatory T Cell Number or Lineage Stability`)
- `Autoimmune_Hemolytic_Anemia`: Regulatory T-Cell Suppressive Dysfunction (already conforms to `regulatory_t_cell_suppression_failure#Loss of Regulatory T Cell Suppressive Function`)
- `Combined_Immunodeficiency_Due_To_MALT1_Deficiency`: Regulatory T Cell Deficiency (already conforms to `regulatory_t_cell_suppression_failure#Reduced Regulatory T Cell Number or Lineage Stability`)
- `Immunodeficiency_60`: Impaired Regulatory T Cell Differentiation (already conforms to `regulatory_t_cell_suppression_failure#Reduced Regulatory T Cell Number or Lineage Stability`)
- `Autoimmune_Disease_Multisystem_Infantile-onset_3`: Effector T Cell Resistance to Regulatory T Cell Suppression
- `Hashimotos_Thyroiditis`: Th17/Treg Imbalance

**`adrenal_cortisol_deficiency_acth_feedback_loss`**

- `Congenital_Adrenal_Hyperplasia`: CYP21A2 21-Hydroxylase Deficiency
- `Congenital_Adrenal_Hyperplasia`: ACTH-Driven Adrenal Hyperplasia and Androgen Excess
- `17_Alpha_Hydroxylase_17_20_Lyase_Deficiency`: Cortisol Synthesis Failure
- `17_Alpha_Hydroxylase_17_20_Lyase_Deficiency`: Deoxycorticosterone and Corticosterone Accumulation
- `Cytochrome_P450_Oxidoreductase_Deficiency`: Deoxycorticosterone Accumulation and Mineralocorticoid Excess
- `Chronic_Primary_Adrenal_Insufficiency`: Adrenal Cortex Destruction
- `Addisons_Disease`: Reduced Cortisol Production
- `Familial_Glucocorticoid_Deficiency`: ACTH Receptor Complex Signaling Failure
- `Sphingosine_Phosphate_Lyase_Insufficiency_Syndrome`: Adrenocortical Zonation and Steroidogenesis Failure
- `Multiple_Mitochondrial_Dysfunctions_Syndrome_9B`: Impaired Mitochondrial Steroidogenesis
- `Cortisone_Reductase_Deficiency`: ACTH-Mediated Adrenal Hyperandrogenism
- `Glucocorticoid_Resistance`: Adrenal Steroidogenesis Stimulation

**`thymocyte_developmental_arrest`**

- `Immunodeficiency_18`: Arrest of Thymocyte Development (already conforms to `thymocyte_developmental_arrest#Arrest of Thymocyte Development or Failed Thymic Selection`)
- `Immunodeficiency_19`: Failure of pre-TCR and TCR Complex Assembly (already conforms to `thymocyte_developmental_arrest#Failed Pre-TCR or TCR Signal Transduction in Thymocytes`)
- `LAT_Deficiency`: Arrest of Thymic T Cell Development (already conforms to `thymocyte_developmental_arrest#Arrest of Thymocyte Development or Failed Thymic Selection`)
- `LCK_Deficiency`: Failure of Proximal TCR Signalling (already conforms to `thymocyte_developmental_arrest#Failed Pre-TCR or TCR Signal Transduction in Thymocytes`)
- `Immunodeficiency_25`: Failed Thymic Selection and T-Cell Development (already conforms to `thymocyte_developmental_arrest#Arrest of Thymocyte Development or Failed Thymic Selection`)
- `Severe_Combined_Immunodeficiency_Due_To_DNA-PKcs_Deficiency`: Defective V(D)J Recombination (already conforms to `thymocyte_developmental_arrest#Failed Antigen Receptor Gene Rearrangement in Thymocytes`)
- `Cernunnos-XLF_deficiency`: Defective V(D)J recombination and lymphocyte development (already conforms to `thymocyte_developmental_arrest#Failed Antigen Receptor Gene Rearrangement in Thymocytes`)
- `T-cell_Immunodeficiency_Congenital_Alopecia_and_Nail_Dystrophy`: Absent Thymopoiesis (already conforms to `thymocyte_developmental_arrest#Arrest of Thymocyte Development or Failed Thymic Selection`)
- `T-cell_Immunodeficiency_Congenital_Alopecia_and_Nail_Dystrophy`: Profound T-Cell Lymphopenia (already conforms to `thymocyte_developmental_arrest#Peripheral T-Cell Lymphopenia or Non-Functional T-Cell Pool`)
- `PAX1-Related_Otofaciocervical_Syndrome`: Failure of Thymic T Cell Development (already conforms to `thymocyte_developmental_arrest#Arrest of Thymocyte Development or Failed Thymic Selection`)
- `Schimke_Immuno-osseous_Dysplasia`: Thymic T-cell Development Failure (already conforms to `thymocyte_developmental_arrest#Arrest of Thymocyte Development or Failed Thymic Selection`)
- `Purine_Nucleoside_Phosphorylase_Deficiency`: Impaired Thymocyte Development and Reduced T-Cell Output (already conforms to `thymocyte_developmental_arrest#Arrest of Thymocyte Development or Failed Thymic Selection`)

**`type_2_cytokine_inflammation`**

- `Asthma`: Type 2 Immune Response / Th2 Signaling
- `Atopic_Dermatitis`: Type 2 Immune Response
- `Eosinophilic_Esophagitis`: Type 2 Immune Activation
- `Food_Allergy`: Type 2 Immune Reprogramming
- `STAT6_Gain_of_Function_Disease`: TH2 immune skewing
- `Immunodeficiency_88`: Excessive Th2 Cytokine Production by Adaptive CD4+ Alpha-Beta T Cells
- `Eosinophilic_Granulomatosis_with_Polyangiitis`: Type 2 eosinophilic immune polarization
- `Aspergillosis`: Th2 Sensitisation and IgE-Mediated Hypersensitivity to Aspergillus Antigens
- `Aspirin-Exacerbated_Respiratory_Disease`: Enhanced IL-33-ST2 Signaling
- `Alpha-gal_Syndrome`: Tick-saliva alpha-gal exposure and type 2 immune polarization
- `Eosinophilic_Esophagitis`: Eosinophil Recruitment to Esophagus
- `Cough_Variant_Asthma`: Eosinophilic Airway Inflammation

**`sterile_type_i_interferonopathy`**

- `IFIH1-Related_Type_1_Interferonopathy`: Constitutive MDA5-MAVS Signaling
- `Singleton-Merten_Syndrome_2`: Constitutive RIG-I Signaling Through MAVS (already conforms to `innate_antiviral_interferon_response#Viral PAMP Sensing by Pattern-Recognition Receptors`)
- `Proteasome_Associated_Autoinflammatory_Syndrome`: PKR-Mediated Type I Interferon Signaling
- `RELA-Associated_Inflammatory_Disease`: TLR7-Driven Type I Interferon Overproduction
- `Aicardi_Goutieres_Syndrome`: Constitutive type I interferon signaling (already conforms to `cgas_sting_pathway_activation#TBK1-IRF3 Activation and Type I Interferon Induction`)
- `COPA_Syndrome`: Constitutive type I interferon signaling (already conforms to `cgas_sting_pathway_activation#TBK1-IRF3 Activation and Type I Interferon Induction`)
- `STING_Associated_Vasculopathy_with_Onset_in_Infancy`: Constitutive STING signaling and type I interferonopathy (already conforms to `cgas_sting_pathway_activation#TBK1-IRF3 Activation and Type I Interferon Induction`)
- `Spondyloenchondrodysplasia`: Type I Interferon Overproduction
- `C1Q_Deficiency`: Type I Interferon Pathway Activation
- `X-linked_Reticulate_Pigmentary_Disorder`: Constitutive Type I Interferon Activation
- `Mendelian_Susceptibility_To_Mycobacterial_Diseases_Due_To_Complete_ISG15_Deficiency`: Sustained Type I Interferon Signalling and ISG Over-Amplification (already conforms to `jak_stat_pathway_activation#Sustained STAT-Driven Target-Gene Transcription`)
- `Cystic_Leukoencephalopathy_Without_Megalencephaly`: Type I Interferon-Driven Neuroinflammation

**`wnt_beta_catenin_destruction_complex_failure_neoplasia`**

- `Medulloblastoma_WNT_Activated`: Nuclear Beta-Catenin Accumulation
- `Desmoid_Tumor`: Failure of Cytoplasmic beta-catenin Degradation
- `Desmoid_Tumor`: Constitutive Activation of the Wnt-beta-catenin Axis
- `Familial_Adenomatous_Polyposis`: Wnt/β-Catenin Pathway Activation
- `Classic_Familial_Adenomatous_Polyposis`: APC-initiated WNT pathway activation
- `Hepatoblastoma`: CTNNB1-Driven WNT/Beta-Catenin Signaling
- `Wilms_Tumor`: Canonical Wnt Signaling Hyperactivation
- `Small_Intestine_Cancer`: APC Loss and Beta-Catenin Destruction Complex Failure
- `Adrenal_Cortex_Adenoma`: Wnt Beta-Catenin Pathway Activation
- `MSH3-Related_Attenuated_Familial_Adenomatous_Polyposis`: Constitutive Wnt Pathway Activation
- `Sessile_Serrated_Polyposis_Cancer_Syndrome`: Increased Wnt Signalling with Reduced R-spondin Dependence (already conforms to `germline_two_hit_tumor_predisposition#Clonal Expansion and Tumor Initiation`)
- `Colon_Adenocarcinoma`: WNT and RAS Pathway Cooperation

**`sclerostin_lrp5_wnt_bone_formation_excess`**

- `Sclerosteosis`: Unopposed Wnt/Beta-Catenin Osteoblast Activation
- `Sclerosteosis`: Impaired Sclerostin Action at LRP4
- `Van_Buchem_Disease`: Unopposed Canonical Wnt Signaling and Excessive Bone Formation
- `Van_Buchem_Disease`: Hypomorphic Sclerostin and Loss of Wnt Antagonism
- `Craniodiaphyseal_Dysplasia`: Loss of Sclerostin Restraint on Osteoblastic Wnt Signaling
- `Autosomal_Dominant_Osteosclerosis_Worth_Type`: Enhanced Canonical Wnt Signaling in Bone
- `Autosomal_Dominant_Osteosclerosis_Worth_Type`: Variant-Dependent LRP5 Antagonist Resistance
- `Autosomal_Dominant_Osteopetrosis_Type_I`: Enhanced Canonical Wnt Signaling in Bone-Forming Cells
