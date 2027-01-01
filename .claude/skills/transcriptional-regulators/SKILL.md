---
name: transcriptional-regulators
description: >-
  Curate or review a disease caused by a transcription factor, coactivator,
  corepressor or chromatin regulator (TWIST1, CREBBP, CIITA), or by the
  regulatory DNA that controls one. Use when choosing the activity to state,
  splitting a bundled regulator node, recording the partner a coactivator works
  through, or aligning a node with ai-gene-review core functions and modules.
---

# Curating diseases of transcriptional regulators

Background, counts and open questions are in
[the project page](../../../projects/TRANSCRIPTIONAL_REGULATORS.md). For the
variant and region fields of a regulatory lesion, use
[noncoding-variant-impact](../noncoding-variant-impact/SKILL.md) as well.

## 1. Decide the gene's role

Look at the gene's `core_functions` in ai-gene-review (also shown on the dismech
gene page). That content is AI-generated: it helps you choose a term and is
never cited as evidence. Look every term up before you write it.

| Role | Activity to bind |
|---|---|
| DNA-binding transcription factor | `GO:0000981`; `GO:0001228` or `GO:0001227` only when a source shows it activates or represses |
| Coactivator, corepressor, or both | `GO:0003713`, `GO:0003714`, or `GO:0003712` |
| Enzyme or reader of chromatin | Its own catalytic or reader activity |
| General transcription machinery | `GO:0140223` or `GO:0003711`, or a child |
| Inhibitor of a transcription factor | `GO:0140416`, or the binding that was measured |

- Do not bind `GO:0003700` for a human nuclear factor; `GO:0000981` is the floor.
- Do not bind `GO:0003700` or any child of it to a coregulator.
- One gene can have two roles. CREBBP is a coactivator and an acetyltransferase.
  Give each role the disease breaks its own node.

## 2. One claim per node

Take the claims in this order and give each one its own node and edge evidence:

| Claim | `node_class` |
|---|---|
| The lesion: lost copy, altered protein, deleted or copied regulatory DNA | `DOSAGE`, `PATHOGENIC_SEQUENCE_VARIANT`, `CIS_REGULATORY_VARIANT` |
| Regulatory lesions only: more, less or misplaced RNA of the regulator | `TRANSCRIPT_LEVEL` |
| The regulator can no longer touch DNA or its partner | `BINDING_AND_COMPLEX_ASSEMBLY` |
| The regulator no longer does its job | `TRANSCRIPTION_REGULATOR_ACTIVITY`, or `CATALYTIC_ACTIVITY` for an enzyme |
| The **partner's** function changes | The class of what changes in the partner |
| Target genes go up or down | `TRANSCRIPT_LEVEL` |
| The cell or tissue fails | The cellular or tissue class |

Split a node when its name or description joins two of these rows ("X
haploinsufficiency **and** loss of Y"), when it carries both a lesion class and a
regulator activity, or when it binds a regulator activity and a differentiation
or morphogenesis process.

Leave a row out when no source supports it. Say in the description what is
missing; do not add a step to complete the chain. When only the step before it is
known, mark the edge `INDIRECT_UNKNOWN_INTERMEDIATES`.

Keep phenotype edges on the last node the evidence reaches. In
Rubinstein-Taybi_Syndrome the malformations stay on the dosage node, because no
source says whether they follow from lost acetylation or lost coactivation.

## 3. Give the partner its own node

A coactivator does nothing alone, and a transcription factor that pairs or
inhibits changes what its partners do. Record that as a node about the partner:

- `genes:` names the **partner**, not the mutated gene.
- `molecular_functions:` is the **partner's** activity.
- `modifier:` is the direction for the partner. It is often the opposite of the
  lesion: less TWIST1 means **more** RUNX2 activity.
- The description says the partner's gene is normal, when it is.

| The mutated protein | Partner node | Example |
|---|---|---|
| Coactivator scarce | Transcription factor works less well | CREB1 in Rubinstein-Taybi_Syndrome |
| Enzyme that modifies a transcription factor | Transcription factor less stable, then less active | HSF2 in Rubinstein-Taybi_Syndrome |
| DNA-binding platform missing | Coactivator cannot dock | CIITA in MHC_Class_II_Deficiency |
| Inhibitor scarce | Transcription factor released | RUNX2 in Saethre-Chotzen_Syndrome |
| Dominant-negative subunit | Normal partners trapped | TCF3, TCF4 and TCF12 in Sweeney-Cox_Syndrome |

Inhibiting a protein is not repressing its gene. TWIST1 holds the RUNX2 protein
inactive, so the released thing is RUNX2 activity and not RUNX2 RNA.

If a source names no partner, say so in the description and stop there. When a
protein has many partners, give nodes only to those studied in this disease or in
a model of it.

## 4. Complexes

Put genes with different roles on different nodes. In MHC_Class_II_Deficiency,
RFX5 reads the DNA, RFXANK and RFXAP are the partners it needs, and CIITA is the
coactivator; the three RFX genes then meet at one node for the missing complex.
Do not give a subunit the activity of the whole complex.

## 5. Regulatory DNA

- Do not put the regulator in `genes:` on the lesion node. Its sequence is intact.
- Coding and regulatory lesions that cause the **same** disease meet at one
  activity node (Saethre-Chotzen_Syndrome, Aniridia).
- If nobody measured the protein's activity, stop at the RNA and say so
  (Auriculocondylar_Syndrome).

## 6. Keep it aligned with ai-gene-review

| dismech | Gene review | Module |
|---|---|---|
| Activity on the regulator's node | `core_functions[].molecular_function` | annoton `function.term` |
| Gene on the partner node | `core_functions[].substrates` of the coregulator, as UniProtKB | annoton `function.targets` |
| Target genes in `genes:` on the RNA node | not recorded | `function.targets` of the transcription factor |
| Shared activity of a complex | `contributes_to_molecular_function` and `in_complex` | a complex-level annoton |

If the review lacks the partner, add it there from the paper you read. If you have
no ai-gene-review checkout, list it in the pull request.

## 7. Check

```bash
uv run python projects/TRANSCRIPTIONAL_REGULATORS/audit.py kb/disorders/MyDisease.yaml
```

For each causal regulator this prints whether its activity is stated, what else
the activity node claims (`activity_node_also_states`), and whether a partner has
its own node (`partner_function_node`). It reports; it does not gate.
