---
name: go-process-curation
description: >
  Decide whether a pathophysiology node should carry a GO biological process
  in `biological_processes`, and which one. Use when adding, reviewing, or
  removing a GO process on a node, especially cell death terms such as
  `GO:0006915` apoptotic process; when a node bundles a stressor with the
  death it causes; and when reviewing a PR that binds a GO process the node's
  own text does not name. Not for lookup mechanics, labels, or caches; see
  dismech-terms for those.
---

# GO biological process curation

A GO biological process names a **program**: a regulated sequence of molecular
events that a cell or organism carries out. Bind one to a pathophysiology node
only when the node claims that this program is being run, blocked, exaggerated
or hijacked in the disease.

An outcome is not a program. Cells dying, a tissue shrinking, or a population
being lost are things that happen to cells. They are carried by the node's
`name`, its `cell_types`, and the phenotype it points at. Putting
`GO:0006915` apoptotic process on a node called "Motor neuron degeneration"
asserts that the neurons die by executing the apoptotic program, and nothing
in such a node says so.

## The test

Before binding a GO process, find the words that name the program or its
machinery in two places: the node's own `description`, which has to make the
claim, and a cited `snippet`, which has to support it. Either alone is not
enough. A `description` is curator-written, so on its own it can assert
anything; a snippet that names the program while the node's own text does not
is a claim the node is not making.

| The node says, with a cited snippet behind it | Binding |
|---|---|
| names the program or its machinery (apoptosis, caspase activation, Fas-FasL, cytochrome c release, TUNEL or annexin V positivity) | bind it, with a `modifier` |
| says a block in the program is the lesion ("cannot assemble the apoptosome", "BCL2 overexpression prevents apoptosis") | bind it, `modifier: DECREASED` |
| says cells die, degenerate, are lost or depleted, with no mode given | no cell death term |
| names a different mode (necrosis, necroptosis, pyroptosis, ferroptosis) | not apoptosis; see below |
| says only what the upstream lesion is (a TP53 mutation, an oncogene fusion, a toxin exposure) | no cell death term on that node |

Leaving `biological_processes` absent is a correct outcome. An unbound node
is a smaller defect than one that asserts a mechanism its sources do not.

What an unbound death node can still record is `node_class: CELL_DEATH`, whose
class in `kb/node_classes/pathograph_node_classes.txt` covers "the loss of a
named cell type by death" and not only a named programme. Set it explicitly:
that class's automatic definition is `biological_processes some GO:0008219`,
so an unbound node matches it only when the slot says so.

The same test applies to every GO process, not only cell death.
`inflammatory response` on any node in an inflamed tissue, or
`cell population proliferation` on any oncogene node, are the same shape.

## What does not count as the node naming the program

- **The gene.** "TP53 is mutated" does not say apoptosis is evaded. If the
  entry does make that claim, it is usually on the downstream edge or the next
  node, and the binding belongs there.
- **A downstream edge's description.** If only the edge to the next node
  mentions apoptosis, the next node is where the process is claimed.
- **A module.** A `conforms_to` link does not carry the module node's GO terms
  across. The conforming node needs its own source for the program.
  `just check-conformance-content` will report `process_absent`; that report
  is a lead, and here it is the expected result.
- **Textbook knowledge.** Cytotoxic T cells do kill by inducing apoptosis, and
  ER stress often ends in it. If the cited source says "destruction" or "cell
  death", bind the program the source does name (`T cell mediated
  cytotoxicity`, the unfolded protein response) and stop there.

## Other modes of cell death

Read each CURIE below from `cache/go/terms.csv` again before binding it.

| Source says | Term |
|---|---|
| apoptosis | `GO:0006915` apoptotic process, or a cell-type child |
| necroptosis | `GO:0070266` necroptotic process |
| pyroptosis | `GO:0141201` pyroptotic cell death |
| ferroptosis | `GO:0097707` ferroptosis |
| regulated necrosis, mode not given | `GO:0097300` programmed necrotic cell death |
| necrosis, ischaemic or toxic, unregulated | none |

Unregulated necrosis is the clearest case of death without a program. GO
retired its own term for it (`GO:0070265` obsolete necrotic cell death).
`GO:0008219` cell death is not a fallback for it: that term still asserts a
biological process, and on a node that already says "cell death" in its name
it adds nothing.

Where one source reports apoptosis and necrosis together, binding apoptosis
is supported. Do not bind it when the source only raises it as contested.

## Prefer the cell-type child when the node has one cell type

GO has children for many cell types, and the term contract asks for the most
specific accurate term: `GO:0051402` neuron apoptotic process, `GO:0097049`
motor neuron apoptotic process, `GO:0010659` cardiac muscle cell apoptotic
process, `GO:0097284` hepatocyte apoptotic process, `GO:1903210` podocyte
apoptotic process. Search before using the parent:

```bash
uv run runoak -i sqlite:obo:go search "l~apoptotic process"
rg -i "apoptotic process" cache/go/terms.csv
```

This applies only after the node has passed the test above. Narrowing a
binding that should not be there makes it look better sourced than it is.

## Bundled nodes

A stressor and the death it causes are two claims, and `biological_scale` and
`node_class` are single-valued for that reason. Signs that a node bundles:

- the name joins a cause and a death with "and", a comma or "-induced"
  ("Cell Cycle Arrest and Apoptosis" in `Parvovirus_B19_Infection`,
  "Enterocyte apoptosis, villus blunting, and surface loss");
- three or more entries in `biological_processes`, one of them a death term;
- a cellular death plus its tissue consequence in one node ("Enterocyte
  apoptosis, villus blunting, and surface loss").

Split it: the stressor node keeps its own processes and gains a `downstream`
edge to a death node, and each evidence item moves to the node whose claim it
quotes. Renaming a node breaks every bare `target:` and `<kind>#<name>`
reference to it, so search the file for the old name and run
`just check-causal-targets` and `just check-entity-refs` afterwards.

If the sources do not support a separate death node, drop the death term from
the bundled node instead of splitting.

`Juvenile_Open_Angle_Glaucoma` shows what a finished split looks like. "Mutant
Myocilin Misfolding and Trabecular Cell Stress" binds the unfolded protein
response and protein folding, carries no death term, and points `downstream` at
"Trabecular Meshwork Cell Apoptosis", which is where `GO:0006915` sits. Its name
joins a cause to a stress rather than to a death, which is why the name alone
never settles the question.

## Modifier

`modifier` states the direction of the program, not of the cell count.
`INCREASED` apoptosis means more cells run the program; `DECREASED` means
the program is blocked or evaded. A node about tumour cells surviving takes
`DECREASED` only when the source says they survive by escaping apoptosis.

## Finding candidates

```bash
rg -l "GO:0006915" kb/disorders kb/modules            # every file binding it
rg -B12 "id: GO:0006915" kb/disorders/MyDisease.yaml  # the node around it
just node-class-scan --format debundle                # nodes spanning two classes
```

## Worked examples

Each verdict below is what the test gives for that node as it stands, whether
or not the binding has been corrected yet.

- `Kennedy_Disease`, "Motor neuron degeneration": the description says the
  lower motor neurons degenerate and are lost, while the node's own snippet says
  only that they are "selectively affected" and the degeneration appears in
  snippets elsewhere in the entry. No mode of death is given anywhere, so no
  cell death term belongs here.
- `Diphtheria`, "Diphtheritic Myocarditis": the biopsy shows patchy myocyte
  necrosis, so apoptosis is the wrong program and does not belong. The sibling
  node "Translational Arrest and Host Cell Death" keeps it, because its source
  says the toxin "provokes cell death by apoptosis".
- `Linear_Skin_Defects_with_Multiple_Congenital_Anomalies_1`, "Diversion of
  Cell Death Toward Necrosis": cytochrome c-deficient cells cannot assemble
  the apoptosome. The program is blocked, so `DECREASED` apoptosis belongs. The
  node calls itself proposed and its snippet opens "We hypothesize", which does
  not make this the contested case ruled out above: what is hypothesised is the
  switch to necrosis. The authors take the block in cytochrome c-mediated
  apoptosis as given, inferring it from the loss of cytochrome c; this paper
  does not measure it.
- `G6PC3_Deficiency`, "Neutrophil functional defects": this node bundles
  chemotaxis, respiratory burst and apoptosis, while the same entry has a
  separate node for myeloid apoptosis. The term belongs on that node only.
- `Hepatocellular_Carcinoma`, "TP53 Pathway Inactivation", and
  `Choroid_Plexus_Carcinoma`, "TP53 Tumor Suppressor Loss": neither keeps the
  term. Both describe a lost checkpoint, the HCC node saying that it allows
  "survival of cells with DNA damage", and neither names apoptosis or cites a
  source that does; the HCC node has no `evidence` at all. Surviving DNA damage
  is not the same claim as escaping the death program. What would keep the term
  is a source naming the escape, as the apoptosome and BCL2 rows above do.
