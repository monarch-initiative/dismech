# Survey: how other resources model antibacterial drug mechanisms

**Status:** survey, closes the "short survey of existing drug-mechanism KBs / DSSs"
item in §7 of [`projects/ANTIMICROBIAL.md`](../ANTIMICROBIAL.md) (question raised in §0).
**Project:** detail file for [`projects/ANTIMICROBIAL.md`](../ANTIMICROBIAL.md).
Only top-level `projects/*.md` render to `pages/projects/`, so this file stays unpublished.
**Date:** 2026-12-14
**Purpose:** (a) borrow vocabulary and identifiers instead of reinventing them, and
(b) say where the drug–bug *mechanistic-explanation* layer is additive rather than
overlapping, as §0 asks.

---

## Bottom line

No surveyed resource does what the dismech antibacterial modules do: model the
**pathogen-property × drug-class interactions** (intracellular niche excludes
β-lactams; no peptidoglycan means no β-lactam target; acquired PBP2a protects the
pathway) as shared, evidence-backed nodes that many disease entries conform to.
The resources split into three groups, and each is useful to dismech in a
different way:

1. **Drug → target facts** (ChEMBL, DrugBank, Inxight, KEGG DRUG). ChEMBL is the
   one to reuse: openly licensed, and its antibacterial mechanisms already point
   at the same pathogen targets the module nodes describe.
2. **Drug → disease mechanism paths** (DrugMechDB; Hetionet and SPOKE as graphs).
   DrugMechDB is the closest analogue to `target_mechanisms`, and the schema
   already says so. It is per indication, has no shared or gating layer, no
   resistance, and some of its bacterial paths carry identifier errors. Cross-reference
   it, don't import it.
3. **Resistance and stewardship knowledge** (CARD/ARO, EUCAST expected resistant
   phenotypes, WHO AWaRe, guideline tools). These cover the gating and
   resistance axes of §4 that the drug-mechanism resources ignore. CARD's ARO
   (CC BY 4.0) is the natural vocabulary for the acquired-resistance nodes, and
   a validated ARO→GO bridge already exists in ai-gene-review.

Recommendations are in §5.

## 1. What is being compared on the dismech side

- Seven antibacterial modules in `kb/modules/`: `bacterial_cell_wall_synthesis_inhibition`,
  `bacterial_protein_synthesis_inhibition`, `bacterial_dna_topoisomerase_inhibition`,
  `bacterial_rna_polymerase_inhibition`, `bacterial_folate_synthesis_inhibition`,
  `intracellular_pathogen_persistence` (gating, not a target) and
  `bacterial_riboswitch_targeting`. (The project page's status table lists six; the
  riboswitch module was added later.)
- 78 disorder files have a pathophysiology node that `conforms_to` one of these
  modules (cell wall 27, protein synthesis 53, topoisomerase 5, RNA polymerase 5,
  folate 4, intracellular persistence 39, riboswitch 1; many files conform to
  several).
- A record is a **disease-anchored edge**: `Treatment` (agent as CHEBI) →
  `target_mechanisms` (`treatment_effect`: INHIBITS / ACTIVATES / MODULATES /
  BYPASSES / RESTORES) → a named pathophysiology node, which carries GO bindings
  and verified evidence snippets and `conforms_to` a module node.
- In those 78 files, 143 treatments have a CHEBI agent and `target_mechanisms`;
  125 point at a module-conforming node. Of the other 18, five are adjuncts
  (corticosteroids, cyclosporin, thalidomide) that point at host nodes as
  intended. Thirteen are antimicrobials or antiseptics. The nitroimidazoles,
  mupirocin and dequalinium have no module yet (see §4). The rest (ceftriaxone
  in Pelvic Inflammatory Disease, benzathine penicillin in Yaws, fosfomycin and
  ceftazidime–avibactam in Klebsiella Pneumonia, the Cepacia Syndrome
  combination) have a module but point at disease-specific nodes that do not
  conform to it.
- `kb/modules/filarial_wolbachia_endosymbiosis.yaml` (doxycycline against a
  bacterial endosymbiont of filarial worms) is left out of scope here; the
  module describes itself as distinct from the target-class modules.

## 2. Comparison table

| Resource | What a record is | How mechanism is represented | Antibacterial coverage | Identifiers | License | Relation to dismech modules |
|---|---|---|---|---|---|---|
| **DrugMechDB** | One drug–indication path (YAML/JSON graph) | Directed path drug → protein/gene family → GO process → taxon → disease, Biolink-style predicates | Good breadth: 1,338 of 4,846 paths include an `OrganismTaxon` node (all pathogen kinds, not only bacteria) | MeSH (drug, disease), DrugBank, CHEBI, UniProt, GO, NCBITaxon (`taxonomy:` prefix), InterPro/TIGR/Pfam, HP, UBERON, CL, Reactome | CC0-1.0 | Closest analogue to `target_mechanisms`. The GO-process step ≈ a module node. No shared layer, no gating, little resistance |
| **ChEMBL** (`drug_mechanism`) | One drug–target mechanism statement | `mechanism_of_action` text, `action_type` (INHIBITOR, …), target with type and organism, binding site, references | Strong: antibacterials point at bacterial targets (PBP family, 70S ribosome, gyrase, topo IV, RNAP, DHPS, DHFR) | CHEMBL molecule and target IDs, UniProt via target components | CC BY-SA 3.0 | Maps almost one-to-one onto the target-class modules. Best source of target IDs and action vocabulary |
| **DrugBank** | One drug, with targets/enzymes/carriers/transporters | Target list with actions (inhibitor, …) and free-text mechanism | Broad | DrugBank IDs, UniProt | Full data CC BY-NC 4.0 (academic only); only the vocabulary and structures are CC0 | Same layer as ChEMBL, but licensing makes it a poor reuse target |
| **CARD / ARO** | Resistance determinant (gene/variant) with ontology terms | ARO: determinant → resistance mechanism → drug class / antibiotic; `participates_in`, `has_part` | Antibacterial resistance is its whole scope | ARO, NCBI accessions, CARD model IDs | ARO ontology CC BY 4.0 (academic and commercial); CARD data free for non-commercial use only, commercial needs a license | Fills the acquired-resistance nodes; does not model the drug's own mechanism of action |
| **NCATS Inxight Drugs** | One substance | Targets section (19 fields incl. organism), curated mechanism text, target–condition links when causal | Present, not a focus | UNII/G-SRS, links to ChEMBL etc. | US government (NCATS) portal; reuse terms not checked | Drug-centric look-up; not a mechanism model |
| **Reactome** | Reaction/pathway | Drugs as chemical/protein drug entities acting in human reactions | Expected to be minimal for antibacterial targets (human-centric scope; not queried, see §6) | Reactome stable IDs, ChEBI, UniProt | CC0 | Little overlap; relevant only to host-side nodes |
| **Hetionet** | Typed graph (11 node, 24 edge types) | Compound–binds–Gene, Compound–treats–Disease, Pharmacologic Class–includes–Compound | Weak: genes are human, so bacterial targets are absent | DrugBank, Entrez Gene, DOID, … | Original content CC0; per-source licenses vary | Treats edges only; no pathogen mechanism |
| **SPOKE** | Large integrated graph | Compound–target and organism nodes from many sources | Some, inherited from its sources | Mixed | Mixed, access by request/API | Same as Hetionet, larger; useful for queries, not for curation |
| **KEGG DRUG / PATHWAY** | Drug entry; pathway map | Drug targets with KO IDs; BRITE target-based classes; maps such as map01501 β-lactam resistance (drug targets + resistance: β-lactamases, altered PBPs, porins, efflux) and map00550 peptidoglycan biosynthesis | Good, including resistance maps | KEGG D/KO/map IDs | Free web use; bulk/FTP and commercial use need a license | Conceptually close to cell-wall module + resistance node; IDs can be cited as cross-references, but bulk reuse needs a license |
| **MeSH Pharmacological Action** | Drug → class assertion | Class terms, e.g. Anti-Bacterial Agents (D000900), Protein Synthesis Inhibitors (D011500), Topoisomerase II Inhibitors (D059005), Folic Acid Antagonists (D005493) | Good at class level | MeSH | NLM, free | Class labels only; useful as a crosswalk because DrugMechDB keys drugs and diseases on MeSH |
| **ChEBI roles** | Chemical entity with `has_role` | Roles such as antibacterial agent (CHEBI:33282), protein synthesis inhibitor (CHEBI:48001), DNA synthesis inhibitor (CHEBI:59517) | Good at class level | ChEBI | CC BY 4.0 | Already dismech's agent vocabulary; roles give a free consistency check (§5) |
| **EUCAST expected resistant phenotypes** | Organism × agent table (v1.2, Jan 2023; replaced "intrinsic resistance") | A species is listed when ≥90% of isolates should be considered resistant | Antibacterial by design | Species and agent names | "All rights reserved EUCAST" | Evidence source for the intrinsic-resistance and gating nodes; cite, don't copy |
| **Stewardship / guideline tools** (WHO AWaRe, IDSA guidelines, Sanford Guide, CLSI/EUCAST breakpoints, local antibiograms) | Recommendation or category per drug or drug–syndrome | Expert rules, not mechanism | Antibacterial by design | Mostly none | Mostly proprietary; AWaRe is a WHO publication with its own open terms (not checked here) | Out of scope as data, per §0 "not a DSS"; dismech can be the mechanistic substrate they cite |

## 3. Notes per resource

### DrugMechDB

Checked against the repository itself (commit `aef2242`, 2026-06-02;
`indication_paths.json`).

- 4,846 paths over 4,663 drug–disease pairs. 1,338 paths include an
  `OrganismTaxon` node, which is how pathogen biology enters: e.g. amoxicillin →
  *decreases activity of* PBP 1A (TIGR family) → *participates in* peptidoglycan
  biosynthetic process (GO:0009252) → *occurs in* *Streptococcus pyogenes* →
  *causes* streptococcal tonsillitis.
- The commonest GO steps in taxon paths are translation, peptidoglycan
  biosynthesis/cell-wall biogenesis, DNA replication and topological change, and
  ergosterol biosynthesis: the same target classes as the dismech modules.
- **Name-level overlap with dismech** (exact, case-insensitive names, so a lower
  bound): 26 of the 78 conformer disease names appear in DrugMechDB. Counting
  CHEBI agents on treatments that have `target_mechanisms`, 44 of 56 distinct
  drugs appear, and 25 of 206 distinct drug–disease pairs match exactly. Misses are mostly naming (rifampin vs
  rifampicin, benzathine penicillin forms, MONDO vs MeSH disease names), so a
  MONDO↔MeSH and CHEBI↔MeSH crosswalk would raise these numbers.
- **Quality issues seen in bacterial paths**, which is where dismech's verified
  evidence adds value:
  - levofloxacin → pyelonephritis uses `UniProt:P11388` labelled "DNA gyrase";
    P11388 is human DNA topoisomerase 2-alpha (TOP2A), not *E. coli* GyrA. (A
    second levofloxacin path for the same indication correctly uses InterPro
    gyrase/topo IV families.)
  - metronidazole → bacterial septicemia uses `GO:0003676`, which is
    *nucleic acid binding* (a molecular function), as a BiologicalProcess
    "bacterial nucleic acid synthesis", and the generic taxon "Bacteria".
  - Labels are inconsistent ("Peptidoglycan Biosyntheic Process", mixed case
    duplicates of the same GO term).
- No resistance modelling to speak of (32 taxon paths mention resistance or a
  β-lactamase anywhere), no gating (e.g. intracellular niche), no shared
  sub-paths across indications, no evidence per edge.

**Relation:** the dismech `target_mechanisms` edge plus the module node is a
superset of a DrugMechDB path's drug → target → process steps, anchored to a
curated disease node instead of a MeSH disease. The schema comment
("Analogous to DrugMechDB paths but anchored to dismech pathophysiology nodes")
is accurate.

### ChEMBL

Live API check on 2026-12-14 for agents used in the conformer files:

| Agent | ChEMBL mechanism | Target (type, organism) | dismech module node |
|---|---|---|---|
| amoxicillin | Bacterial penicillin-binding protein inhibitor | CHEMBL2354204 (protein family, Bacteria) | cell wall: PBP cross-linking |
| vancomycin | Peptidoglycan inhibitor | CHEMBL3041361 (macromolecule, Bacteria) | cell wall: precursor / lipid II |
| doxycycline, linezolid, azithromycin | Bacterial 70S ribosome inhibitor | CHEMBL2363135 (protein–nucleic-acid complex) | protein synthesis: ribosomal translation |
| ciprofloxacin | Bacterial DNA gyrase inhibitor; topoisomerase IV inhibitor | CHEMBL2311224, CHEMBL2363076 (protein complexes) | topoisomerase |
| rifampin | Bacterial DNA-directed RNA polymerase inhibitor | CHEMBL2364672 (protein complex) | RNA polymerase |
| sulfamethoxazole | Bacterial DHPS inhibitor | CHEMBL2364668 (single protein, Bacteria) | folate: DHPS |
| trimethoprim | Bacterial DHFR inhibitor | CHEMBL2364669 (single protein, Bacteria) | folate: DHFR |
| dapsone | DHPS 1 inhibitor | CHEMBL2362993 (*M. leprae*) | folate: DHPS |
| metronidazole | DNA inhibitor | CHEMBL2364041 (nucleic acid) | none yet |
| mupirocin | Isoleucyl-tRNA synthetase inhibitor | CHEMBL1982 (*S. aureus*), CHEMBL2364671 (*S. pyogenes*) | none (protein synthesis, but not the ribosome) |

ChEMBL also lists doxycycline's human MMP inhibition, which is the
anti-inflammatory mechanism, a reminder that one agent can need two
`target_mechanisms` edges.

**Relation:** ChEMBL targets are the right granularity for module nodes, which
are pathogen processes rather than single proteins. `action_type` maps cleanly
onto `treatment_effect` (INHIBITOR → INHIBITS). CC BY-SA 3.0 permits storing
the IDs as mappings.

### DrugBank

Rich target and action data, but the full dataset is CC BY-NC 4.0, its downloads
page says academic downloads are paused, and only the vocabulary and
structures are CC0. Keep DrugBank IDs as cross-references at most (DrugMechDB
already carries them); take mechanism content from ChEMBL instead.

### CARD / ARO, AntibioticMech and the ai-gene-review AMR work

- ARO organises resistance determinants by mechanism (e.g. antibiotic
  inactivation, target alteration, efflux, reduced permeability), drug class and
  AMR gene family, linked with `participates_in`/`has_part`. It does not model
  how the drug kills; it models how the bug escapes. That is exactly the
  complement of the target-class modules.
- ARO is CC BY 4.0. CARD's curated data (models, sequences) is free only for
  non-commercial use, so reference ARO terms and avoid copying CARD data.
- **AntibioticMech** (mechregistry; CC BY 4.0 records) is drug-centric: one
  record per ChEBI structure, with targets and resistance determinants largely
  from CARD, and it declares that it follows dismech's curation pattern. It is
  the right home for per-drug facts; dismech stays disease-centric and
  links to it.
- **ai-gene-review** (`projects/ANTIMICROBIAL_RESISTANCE.md`) built a validated
  SSSOM ARO→GO mapping (23 mappings plus 9 recorded gaps) and reviewed 30 AMR
  determinants. Because dismech nodes bind GO terms, that bridge lets a dismech
  resistance node carry both a GO process and the matching ARO mechanism term
  with little new curation. Two caveats: most of its mappings are to GO
  molecular functions (only six ARO mechanisms map to GO processes), and
  "validated" there means the terms resolve; the project itself treats its
  propagated annotations as curator leads.

### Classification vocabularies (MeSH PA, ChEBI roles, KEGG BRITE, ATC)

Class-level only: they say "protein synthesis inhibitor", not which pathogen
process or why it fails for a given bug. ChEBI roles are the obvious choice
because dismech already uses CHEBI for agents. MeSH PA is worth carrying as a
crosswalk for DrugMechDB/Translator users. KEGG and ATC have reuse restrictions.

### Reactome, Hetionet, SPOKE, Inxight

These matter little for the antibacterial modules. Reactome and Hetionet are
human-target-centric, so the bacterial target layer is absent; Hetionet's
Compound–treats–Disease edges are indication data, which §0 explicitly leaves to
other resources. Inxight is a curated drug look-up with an organism field on
targets, not a mechanism model.

### Stewardship and guideline tools

EUCAST's expected resistant phenotypes table is the only one that is
structured and directly mechanistic in effect (species × agent where ≥90% of
isolates are resistant, e.g. *Klebsiella pneumoniae* × ampicillin). It is
strong evidence for the intrinsic-resistance and gating nodes, but it is "all
rights reserved", so cite the table rather than reproduce it. AWaRe, IDSA and
Sanford are recommendation systems; §0's "not a DSS" position stands.

## 4. Where dismech is additive, and gaps the survey exposes

**Additive (nothing surveyed does this):**
- Shared, evidence-backed **gating** nodes (intracellular niche; cell-wall
  absence; acquired protection) that explain why a drug class *fails*.
- **Composition**: one disease conforming to several independent constraints
  (Leprosy: RNA polymerase + DHPS + intracellular niche).
- **Disease-anchored causality**: the drug acts on a node inside the disease's
  own causal graph, so downstream phenotypes are linked to the treatment.
- **Verified evidence per edge** (exact abstract snippets), where DrugMechDB's
  bacterial paths contain wrong-organism proteins and wrong GO aspects.

**Gaps exposed by comparing with ChEMBL and DrugMechDB:**
- No module for **nitroimidazoles** (metronidazole, tinidazole, secnidazole;
  ChEMBL lists DNA as the target; the literature describes reductive
  activation in anaerobes). This is also the "anaerobe / O₂-dependent uptake"
  axis of §4 in the project page, and it is why the Bacterial Vaginosis and
  Pelvic Inflammatory Disease metronidazole treatments point at no module node.
  (Metronidazole for giardiasis in Travelers' Diarrhea is antiprotozoal and is
  not counted as an antibacterial gap.)
- **Non-ribosomal protein-synthesis targets** (mupirocin → isoleucyl-tRNA
  synthetase) don't fit the ribosome-centred protein synthesis module; either
  widen that module's first node or add a sibling node.
- **β-lactamase inhibitor combinations** (ceftazidime–avibactam in Klebsiella
  pneumonia) should point at the acquired-resistance node; this is where ARO
  terms (β-lactamase families, carbapenemases) would land.
- **Module-covered drugs pointing at disease-specific nodes** (fosfomycin hits
  MurA, which belongs to the cell-wall precursor node; ceftriaxone in Pelvic
  Inflammatory Disease; benzathine penicillin in Yaws): these need their
  disease nodes to `conforms_to` the existing module, not a new module.
- The §7 item saying `#Suppression of Toxin and Exoprotein Synthesis` had no
  conformer was out of date and has since been ticked: Toxic Shock Syndrome,
  Scarlet Fever and Staphylococcal Scalded Skin Syndrome conform to it.

## 5. Recommendations

1. **Map module nodes to ChEMBL targets** (low effort, high value). Add the
   ChEMBL target IDs in the table above as mappings or cross-references on the
   matching module nodes, and treat `action_type` as the source vocabulary for
   `treatment_effect`. This makes the modules joinable with any ChEMBL-derived
   graph (Translator, Open Targets).
2. **Use ARO on resistance nodes.** Bind ARO mechanism and drug-class terms on
   the acquired-resistance node of the cell-wall module (PBP2a/MRSA, β-lactamases)
   and on the ribosomal-target-resistance node, reusing ai-gene-review's ARO→GO
   SSSOM set. The topoisomerase, folate and RNA polymerase modules have
   resistance nodes that could take ARO terms the same way. Link per-drug facts
   to AntibioticMech rather than duplicating them.
3. **Cross-reference DrugMechDB, don't import it.** Build a crosswalk
   (MONDO↔MeSH disease, CHEBI↔MeSH/DrugBank drug) and record matching
   DrugMechDB path IDs on treatments. Optionally export dismech
   treatment → node edges in DrugMechDB's path shape for Translator users, and
   report the identifier errors found here upstream.
4. **Add a consistency check.** For each treatment whose `target_mechanisms`
   points at a module node, check that the agent's ChEMBL mechanism target (or
   ChEBI role) agrees with that module. The 125 module-linked CHEBI
   treatments are the test set; the 13 unlinked antimicrobials (§1) are
   candidates for linking once checked.
5. **Cite EUCAST expected resistant phenotypes** as evidence on the intrinsic
   gating nodes (for example the cell-wall-deficient branch of the cell-wall
   module), without copying the table.
6. **Next modules:** nitroimidazole / reductive-activation DNA damage (with the
   anaerobe gating axis), and a decision on where aminoacyl-tRNA synthetase
   inhibitors live.
7. **Keep the scope line from §0.** Indication catalogues (DrugCentral,
   Hetionet treats, DrugBank) and DSS logic (AWaRe, breakpoints, Sanford) stay
   external; dismech supplies the mechanism they can cite.

## 6. Method and provenance

| Claim | How checked |
|---|---|
| DrugMechDB counts, examples, errors | Script over `indication_paths.json` from a clone of SuLab/DrugMechDB (commit `aef2242`) |
| dismech counts | Scripts over `kb/disorders/*.yaml` and `kb/modules/*.yaml` on this branch's base |
| ChEMBL mechanisms | ChEMBL REST API (`molecule`, `mechanism`, `target`), 2026-12-14 |
| GO and ChEBI labels | EBI OLS API |
| MeSH descriptor IDs | NLM MeSH lookup API |
| P11388 = human TOP2A | EBI Proteins API (TOP2A_HUMAN); UniProt's own site was not reachable from the survey environment |
| Licenses | DrugMechDB repository; CARD About page; DrugBank downloads page; Hetionet repository; EUCAST page footer |
| ai-gene-review ARO→GO bridge | `projects/ANTIMICROBIAL_RESISTANCE.md` in ai4curation/ai-gene-review |
| Reactome, SPOKE, Inxight, KEGG coverage | Documentation and pages only; Reactome's API was not reachable, so its antibacterial coverage is described from its documented scope, not queried |

The name-level overlap figures are deliberately conservative (exact string
match); treat them as a floor.
