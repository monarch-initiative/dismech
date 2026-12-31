# DisMech Design Decisions

This document is the **decision register** for the Disorder Mechanisms Knowledge Base
(DisMech). It records the deliberate design and scope choices that shape the project.

Both human contributors and AI agents need a single place that answers *"why is it built this way, and what is in or out of scope?"* rather than re-deriving the rationale from source each time.

**How to use this document**

- **Agents**: consult this before making structural, scope, ontology, or evidence
  decisions. When a choice here is relevant to a change, cite it. Do not silently
  contradict a recorded decision. If a decision looks wrong or stale, surface it.
- **Humans**: to change a recorded decision, open an issue describing the change and the
  rationale, and tag a maintainer (e.g. `@cmungall`). This document should be updated in
  the same PR that enacts a decision change.
- This document **describes** decisions. It is not the authoritative source for the data
  itself. Where a decision is enforced by a file (e.g. the ontology list in
  `conf/oak_config.yaml`), that file remains canonical and is linked below.

A human-readable summary of the headline decisions is also published in the
[detailed docs](https://dismech.monarchinitiative.org/details/#design-decisions).

**How to suggest changes to these design decisions**

1. Open a GitHub issue describing the decision change and its rationale.
2. Tag a maintainer (e.g. `@cmungall`) for sign-off on scope/governance changes.
3. Update the canonical source (schema, `oak_config.yaml`, exporter, etc.) **and** this
   document in the same PR.
4. Update the agent instructions in
   [`CLAUDE.md`](https://github.com/monarch-initiative/dismech/blob/main/CLAUDE.md) and
   [`AGENTS.md`](https://github.com/monarch-initiative/dismech/blob/main/AGENTS.md).

## 1. Project scope

**Decision.** DisMech is a *mechanism-first* knowledge base of disease pathophysiology.
Each entry models the causal chain from etiology (genetic, environmental, infectious)
through molecular and cellular dysfunction to clinical phenotypes, with curated,
literature-grounded evidence.

**In scope.** Any disease or disorder with a mechanistic story worth modeling is in scope.
Mendelian, complex/common, infectious, environmental/exposure-related, neoplastic,
and psychiatric conditions are all represented. Rare and common diseases are both in
scope. Though DisMech is primarily intended as a resource for human diseases and disorders,
veterinary and animal-model observations are in scope as *evidence*
(`evidence_source: MODEL_ORGANISM`).

**Out of scope.** DisMech is **not**:

- a clinical-care guideline or treatment protocol authority,
- a diagnostic decision-support tool for individual patients,
- a store of patient-level / individual data (see
  [individual data](individual-data.md)),
- a new ontology. We **reuse** existing ontologies rather than minting terms
  (see *Ontology constraints* below).

**Disease selection and prioritization.**

Which diseases get curated next is driven by:

- the needs of one or more specific research projects,
- the [MONDO Prioritizer](../mondo-prioritizer.md), and
- the compliance/priority dashboard. See `dashboard/priority.json`.

## 2. Schema framework

DisMech is based on a data model represented in the [LinkML](https://linkml.io/linkml/) data modeling language.

**Decision.** The data model is defined in
[`src/dismech/schema/dismech.yaml`](https://github.com/monarch-initiative/dismech/blob/main/src/dismech/schema/dismech.yaml).

**Rationale.** As compared to other schema or data model representations, LinkML supports:

- **Human-friendly authoring** in YAML (curators and AI agents both edit plain YAML),
- **Ontology binding** via `meaning` fields and `reachable_from` dynamic enumerations, so enum
  values are validated against authoritative ontologies,
- **Multi-format generation** (JSON Schema, SHACL, Pydantic, docs, etc.) from a single
  source of truth,
- **Built-in tools** for schema linting, data validation, and other parts of the data management lifecycle, and
- Alignment with the broader Monarch Initiative and OBO tooling ecosystem.

The internal representation uses LinkML with OBO ontology terms directly. Interoperable
knowledge graph concerns (Biolink Model) are handled separately at the export layer (see *Biolink reuse* below).

---

## 3. Knowledge-representation principles

**One `Disease` class, one file per disorder.** Each disorder is a single YAML file in
[`kb/disorders/`](https://github.com/monarch-initiative/dismech/tree/main/kb/disorders)
that validates against the `Disease` class. Comorbidity and module files reuse the same
schema.

**Subtypes vs. separate entries.** Closely related variants of one diagnosis are modeled
as `has_subtypes` within a single file, using the subtype `name` as a foreign key that
other sections (`phenotypes`, `genetic_basis`, etc.) reference via their `subtype` slot
(enforced by `check_subtype_foreign_keys`). Create a **separate disorder file** only when
the condition has a distinct MONDO identity and a substantially independent mechanism;
otherwise prefer a subtype. See the subtype naming conventions in
[`CLAUDE.md`](https://github.com/monarch-initiative/dismech/blob/main/CLAUDE.md).

**OMIM phenotypic series have explicit mapping scope (2026-11-18).**
`mappings.omimps_mappings` applies to Disease, Subtype, and Grouping records.
Its separate type validates `OMIMPS:` identifiers against OMIM and prevents
confusion with an individual `OMIM:` record sharing the same six-digit number.
It also preserves a direct source alignment when a MONDO crosswalk has a
different scope. A series can correspond to one syndrome Disease (BBS), a
curated union of distinct diseases (hereditary tyrosinemias), or a susceptibility
locus collection related to a complex Disease (celiac disease). The required
justification explains that choice and the mapping predicate. Neither a
series mapping nor its numbered members automatically establishes Mendelian
inheritance, complete member curation, or a disease-grouping boundary.

**Mechanism modules are conformance, not inheritance.** Modules in
[`kb/modules/`](https://github.com/monarch-initiative/dismech/tree/main/kb/modules)
capture conserved pathological processes (e.g. the fibrotic response) that recur across
disorders. A disorder node declares `conforms_to: "module_name#Node Name"`. This is a
**consistency check**: conforming entries fully duplicate the relevant
content and substitute organ-specific cell types/genes. Modules deliberately do not act
as a base class that disorders inherit from.

**Module collections are navigation, not disease groupings.** Records in
`kb/module_collections/` organize modules into published frameworks or broad
mechanistic families without claiming that the collection is itself a mechanism. They
use the dedicated `ModuleCollection` class and module filename stems as foreign keys.
`Grouping` remains reserved for explicit unions of diseases (and nested disease
groupings); it may refer to a module in membership criteria or a differentiating
mechanism, but a module cannot be one of its members. This separation prevents framework
navigation such as the Hallmarks of Aging from acquiring disease-membership semantics.

**Parallel drug targets may share one mechanism module (2026-08-08).** The
`fungal_ergosterol_synthesis_inhibition` module keeps the allylamine target Erg1
(squalene epoxidase) and the azole target Cyp51/Erg11 (sterol
14-alpha-demethylase) as parallel therapeutic-vulnerability branches in one module.
The targets are separated by many biosynthetic intermediates, so neither is modeled
as directly causing the other. They belong together because both normal dependencies
converge on ergosterol production and ergosterol-dependent fungal plasma-membrane
organization. Conformance is branch-specific: a disorder duplicates the applicable
target-to-ergosterol-to-membrane slice and need not duplicate the other target branch.
This is analogous to retaining distinct DHPS and DHFR targets within one conserved
bacterial folate-pathway module.

**Causal graph / pathograph.** Pathophysiology nodes connect via `downstream` causal
edges with a `causal_link_type`, forming a directed graph from etiology to phenotypes.
This graph backs the rendered pathographs and the computational-model integration
(see [computational models](computational-models.md)).

### 3a. Cancer granularity ladder (2026-08-28)

**Decision.** Somatic cancer entries follow an explicit **granularity ladder**. The
generic §3 rule ("separate file only for a distinct MONDO identity and a substantially
independent mechanism") was written for Mendelian disease; cancer needs its own clause
because the field's own taxonomy is layered — a histogenesis backbone with molecular
alterations *promoted* into entity definitions case by case (WHO Classification of
Tumours 5th ed. / cIMPACT-NOW integrated diagnosis, WHO-HAEM5 and ICC 2022, ICD-O,
OncoTree) — and because most of the KB's precision-oncology entries sit *below* MONDO's
granularity, which the Mendelian rule never contemplated.

| Level | Represent as | Rule |
|---|---|---|
| **L1 Organ/system pool** ("lung cancer", "lymphoma") | Lean umbrella `Disease` entry or a `Grouping` | Never the curation target for mechanism content; every pathophysiology node must hold for all members |
| **L2 Histologic entity** (PDAC, SCLC, DLBCL, osteosarcoma) | `Disease` entry — **the default level for a new cancer entry** | The WHO blue-book / ICD-O morphology level; anchor to the entity's MONDO term |
| **L3 Molecularly defined entity** (IDH-wildtype glioblastoma, APL with PML::RARA, NPM1-mutant AML, Ewing sarcoma) | `Disease` entry | Create when WHO/ICC defines the entity molecularly — the field has already made the promotion call, and MONDO nearly always has the term |
| **L4 Biomarker/therapy stratum** (EGFR-mutant NSCLC, MSI-H CRC, TNBC, FLT3-mutant AML) | Default: `has_subtypes` on the L2/L3 entry. **Promote to its own entry** only when it passes the disjunction test (issue #7082): ≥2 pathophysiology nodes not true of sibling strata **and** a distinct first-line therapy or diagnostic pathway | On promotion: (a) file a MONDO NTR; until granted, anchor `disease_term` to the parent term but record `mapping_predicate: skos:broadMatch` in `mappings.mondo_mappings` with a justification — SKOS mapping predicates read subject to object, so the stratum (subject) records the parent as `broadMatch` (broader), not `narrowMatch`; never a bare parent-term reuse presented as exact; (b) record non-disjointness with sibling strata (e.g. FLT3×NPM1 AML, MSI-H×BRAF-V600E CRC) in `notes` and grouping `differentiating_mechanisms`; (c) add or extend the covering `Grouping` (`Molecularly_Defined_NSCLC_Subtypes` is the worked precedent); (d) the parent's `has_subtypes` keeps a *pointer* subtype naming the split file rather than a divergent copy |
| **L5 Variant tier** (exon 19 del vs L858R vs T790M) | `has_subtypes` inside the L4 entry | Never its own file. Exception: a variant *is* the L4 stratum when therapy is variant-specific (KRAS G12C is the stratum because sotorasib/adagrasib are G12C-covalent; "KRAS-mutant NSCLC" would be the wrong grain) |
| **Stage / metastasis** | `stages:` on the parent entry, progression records, and `conforms_to` on the `invasion_and_metastasis` module | **Never a `Disease` entry.** TNM stage is orthogonal to taxonomy in every classification system |
| **Etiologic stratum** (HPV± oropharyngeal SCC, EBV-associated gastric cancer) | Case-by-case via the same L4 promotion test | HPV-positive oropharyngeal SCC passes (distinct mechanism, AJCC 8 stages it separately); EBV-GC is a TCGA molecular subgroup and sits closer to a subtype |
| **Tissue-agnostic biomarker indication** (NTRK fusion-positive cancer) | One MONDO-anchored entry per biomarker, categorized `Tumor-Agnostic Indication` | Do not also stamp it as a subtype of every organ cancer; organ-specific entries reference it |
| **Pathway / hallmark biology** (MAPK, PI3K, the Hanahan–Weinberg hallmarks) | `kb/modules/`; use `ModuleCollection` when several modules form a named framework | **Never a `Disease` entry** — pathways recur across entities and across the cancer/non-cancer boundary (cf. RASopathies) |

**Germline cancer-predisposition syndromes** (Li-Fraumeni, Lynch, FAP, VHL, HBOC…) are
Mendelian diseases and stay under the plain §3 rules; this clause governs the somatic
neoplasm entries only. The associated somatic cancer remains a separate entry
(Lynch vs MSI-H CRC, Gorlin vs basal cell carcinoma).

**Rationale.** Neither variants, genes, nor pathways can serve as the primary axis: the
same lesion is a different disease in a different lineage (BRAF V600E melanoma responds
to BRAF inhibition; BRAF V600E CRC does not, via EGFR feedback — modeled in the KB's own
entry), yet a single lesion *can* define an entity when it is the initiating, universal,
lineage-bound driver (CML, APL, Ewing). The KB's biomarker-stratum entries are retained
— they carry exactly the distinct mechanism + therapy content that justifies a
mechanism-first split and that `has_subtypes` cannot scope (no `subtype:` discriminator
exists on `Pathophysiology` or `Treatment`) — but new ones must earn promotion rather
than default to it. This supersedes the informal "Molecular Subtypes as Discrete
Entities" policy in `projects/CANCER.md` and resolves the cancer buckets (A/B) of issue
#5121 non-uniformly: driver strata stay split under the anchoring convention above;
"Metastatic X" stage entries are folded into their parents (enacted in the same PR as
this decision — the ten former `Metastatic_*` entries are now `stages` + merged content
on their histologic parents, with `Cutaneous_Melanoma` and `Breast_Carcinoma` created as
previously missing parent rungs).

**Origin.** Issues [#306](https://github.com/monarch-initiative/dismech/issues/306),
[#3881](https://github.com/monarch-initiative/dismech/issues/3881),
[#5121](https://github.com/monarch-initiative/dismech/issues/5121),
[#7082](https://github.com/monarch-initiative/dismech/issues/7082); full review in
[cancer-taxonomy-granularity-review-2026-08-28](../reports/cancer-taxonomy-granularity-review-2026-08-28.md).
Enacted at maintainer direction (@cmungall, 2026-08-28 session). **Still open:** the
MONDO NTR list for promoted strata; creating remaining missing L2 parents (e.g.
`Lung_Adenocarcinoma`); structural overlap annotation between non-disjoint strata.


### 3b. Model-to-target scale gap is recorded as a fact and derived, not asserted (2026-09-02)

**Status: ENACTED (2026-09-03, `@cmungall`-approved).** See
[model credibility](model-credibility.md) for the reader-facing explanation.

**Decision.** `ModelMechanismLink` carries an optional `model_scale`
(`BiologicalScaleEnum`, the same enum as `Pathophysiology.biological_scale`) recording the
biological scale the model **observes**. The gap between a model and the node it is cited
for is then *derived* by comparing the two, never stored.

**Problem it solves.** A model linked to a node is not necessarily operating at that
node's scale. A Boolean signalling network whose output node is named "bone erosion"
observes molecular or cellular state and *infers* the tissue-level outcome; a
transcription-level model of dopamine synthesis is not a model of striatal dopamine
concentration. Before this slot the caveat survived only as prose in `limitations` —
unqueryable, inconsistently written, and easy to omit altogether. `fidelity` compresses
it into a coarse tier that also absorbs species divergence, expression level, and every
other translational concern, so a `LOW` tier does not say *which* problem it is.

**Why derive rather than store.** A stored `scale_mismatch` flag would duplicate
information already present in two slots and could drift out of sync with them. The
comparison is cheap (`just model-scale-audit`).

**Why the comparison is directional.** The two directions are different claims and must
not be collapsed into a single "mismatch" boolean:

- **Model below target** — upward extrapolation. The model cannot observe the outcome it
  is cited for. This is the reviewable state, and `check_upward_extrapolating_links_are_caveated`
  requires `limitations` on it, mirroring the existing
  `FAILS_TO_RECAPITULATE`-must-be-substantiated rule.
- **Model above target** — the model contains the target's scale and is normally
  unremarkable: a whole animal can report a molecular readout.

**Scope limits, deliberately.** `model_scale` is *orthogonal* to `fidelity` and
`relationship`, not a replacement for either: a molecular model linked to a molecular node
shows no scale gap even when it is a poor model for an unrelated reason (pathway
activation standing in for recombination fidelity, say). An aligned result means "no
*scale* gap", never "good model". Both slots are optional, so a link with neither is
`UNDETERMINED` rather than defective — the state of most existing links.

**Feasibility.** 80.5% of the KB's 1,131 model→mechanism links already have a target
node carrying `biological_scale`, so the comparison is computable for the large majority
as soon as `model_scale` is populated. The initial pilot covers the ten Boolean-model
links; on those, the derived gap independently reproduced the hand-assigned `fidelity`
tiers (every 2-step upward extrapolation was graded `LOW`, every aligned link `MODERATE`),
which is the evidence that the slot captures something real rather than restating
curator intuition.

**Not decided here.** Whether `ExperimentalReadout` should carry its own scale, and
whether models themselves (rather than their links) should declare a scale span for
multiscale frameworks such as PhysiBoSS.

### 3c. Model divergence is typed and explained, not compressed into a fidelity tier (2026-09-02)

**Status: ENACTED (2026-09-03, `@cmungall`-approved), alongside §3b.** See
[model credibility](model-credibility.md) for the reader-facing explanation.

**Decision.** `ModelMechanismLink` carries `divergences`: a multivalued list of
`ModelDivergence`, each naming a kind from a closed `ModelDivergenceTypeEnum`, a required
curator `description` of why that kind applies to this link, and an optional
`materiality` recording whether it bears on this link's claim.

**Problem.** 831 of 1,131 model→mechanism links (73%) already carry a `limitations`
string, so curators reliably *write* the caveat. What is missing is structure. `fidelity`
compresses every translational concern into one coarse tier, so `LOW` does not say which
problem it is; and prose cannot answer "which models are limited by calibration
provenance rather than by species" — a question with a very different answer for
computational models than for animal ones.

**The taxonomy is evidenced, not invented.** All 50 computational-model `limitations`
strings were read and clustered, with the animal and NAM sets keyword-probed to establish
which kinds are shared. The modality profiles differ sharply: the animal set is dominated
by species divergence (276 hits) and allele mismatch (123), the computational set by
calibration provenance, absent dynamics, and proxy quantities, with species divergence
nearly absent. Full survey:
[model-divergence taxonomy](../superpowers/specs/2026-09-02-model-divergence-taxonomy.md).

**Relation to §3b.** `model_scale` gives one machine-derivable divergence
(`SCALE_EXTRAPOLATION`); the taxonomy gives the ones that cannot be derived. The two
cross-check: a `SCALE_EXTRAPOLATION` divergence contradicted by the scale slots fails both
`check_scale_extrapolation_divergence_agrees_with_scales` and
`just model-scale-audit --strict`. The most important thing the taxonomy adds is
`PROXY_QUANTITY` — a model reporting a *different quantity* at the *same* scale, which no
scale comparison can see. The Fanconi anemia FA/BRCA link is the worked case: aligned on
scale, `PARTIALLY_RECAPITULATES` because pathway activation state stands in for
recombination fidelity.

**Why per-divergence `materiality` rather than only per-link `fidelity`.** A link can
carry several divergences of different weight, and `IMMATERIAL` is worth recording
precisely because it stops a reader inferring that a known limitation of the model
undermines this particular use of it. Consistent with §3b's derive-don't-store principle,
recording materiality per divergence is what could eventually let `fidelity` be derived
rather than authored — though that is not proposed here.

**Coexistence with `limitations`, not replacement.** The prose slot holds 831 existing
caveats and remains the summary form; a typed divergence now satisfies the caveat
requirement wherever `limitations` did. Migrating the existing prose is a separate
decision and is not proposed.

**Scope.** Populated on computational models only (10 links, 26 divergences). The value
set was chosen to extend to NAM and animal models unchanged; extending it would add
`SUPRAPHYSIOLOGICAL_EXPRESSION` and `INCOMPLETE_PHENOTYPE`, each already visible in the
animal set at 20-53 keyword hits and so evidenceable the same way.

**Prior art, and the limits of the borrowing.**
[ASME V&V 40](https://www.asme.org/codes-standards/find-codes-standards/assessing-credibility-of-computational-modeling-through-verification-and-validation-application-to-medical-devices)
(FDA-recognized consensus standard) and the FDA's
[Assessing the Credibility of Computational Modeling and Simulation in Medical Device
Submissions](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions)
(final guidance, CDRH, 16 November 2023) anchor credibility in a stated *context of use*
and require an *applicability analysis* — the relevance of validation evidence to that
context. A `ModelMechanismLink` is a context-of-use statement; a typed divergence list is
its applicability analysis. `PROXY_QUANTITY` maps to a quantity-of-interest mismatch, and
`materiality` is the per-divergence analogue of that framework's risk grading
(model influence × decision consequence).

Both were written for regulatory submissions of physics-based device models, so only the
*structural* ideas are borrowed — assess a model for a stated use, argue applicability
separately from validity, grade evidence by how much the answer matters. The *procedural*
apparatus is not imitated: no V&V plan, no uncertainty quantification, no numeric
credibility goals, and no claim about numerical accuracy, since dismech annotates
published models from their papers rather than building them. The domain-general check is
[the ten rules of credible practice in healthcare modeling](https://pmc.ncbi.nlm.nih.gov/articles/PMC7526418/)
(Erdemir et al., *J Transl Med* 2020, PMID:32993675), which reach the same conclusions
with no device framing at all: rule 1 "define context clearly" is the link, rule 3
"evaluate within context" is `materiality`, and rule 4 "list limitations explicitly" is
`divergences` — typed rather than prose being the only change. All four references are
carried in the schema itself as `see_also` on `ModelMechanismLink`, `ModelDivergence`,
`ModelDivergenceTypeEnum` and `ModelDivergenceMaterialityEnum`.

### 3d. Cell of origin is derived from the pathograph, not stored in a slot (2026-09-02)

**Decision.** A neoplasm entry's **cell of origin is derived**, by finding the
pathophysiology node where the transforming lesion occurred and reading that node's
`cell_types`. dismech adds **no `cell_of_origin:` slot**, on `Disease` or on `Subtype`.

The origin node is identified by two rules, **both reading a structured claim** rather
than a naming convention, with the rule that fired reported alongside the answer:

| Rule | Marker |
|---|---|
| `SOMATIC_LESION` | `pathophysiology[].genetic_context.variant_origin: SOMATIC` (or `GERMLINE_AND_SOMATIC`) — the transforming lesion. Not restricted to root nodes: a second-hit or transformation lesion is still a somatic event. `allelic_hit_role: FIRST_HIT` narrows it further |
| `ENVIRONMENTAL_TRIGGER` | an `environmental[].influences_mechanisms` link marking the node `environmental_effect: TRIGGERS` — non-mutational initiation (HPV, H. pylori, asbestos, UV), where there is no host lesion to mark. The same value the KGX exporter and compliance scoring already treat as causal |

The exposure rule applies **only when no lesion is recorded**, which is a statement about
meaning and not confidence: the cell of origin is the cell the transforming event occurred
in, so once the entry records that event the exposure is upstream context.

**Rejected: fallback rules for unmarked entries.** The first implementation also read an
initiating-sounding free-text `role` on a root node, and chained fallbacks so a stronger
rule could not discard a weaker rule's answer. Both existed to cover entries that had not
recorded their origin, and both mis-fired — the role rule derived macrophage and pancreatic
stellate cell as the cell of origin of pancreatic ductal adenocarcinoma, from a
chronic-inflammation node. A `CONTEXT_NODE_MARKED` finding was added to catch that, and
then false-positived on cancers that really are inflammation-initiated. The correct fix was
to mark the records (`scripts/backfill_cancer_origin.py`, 105 entries) and delete the
heuristics; an entry that does not say where it starts is now reported as not saying it
(@cmungall, 2026-09-02).

**Rationale.** A dedicated slot would restate what the pathograph already says, and the
two would drift. It would also sit at the disease level, unable to distinguish a
subtype's origin from its parent's, and it would invite filling in from the disease name
rather than from the mechanism. Deriving it keeps the claim attached to the node holding
its evidence, and makes an unmarked entry visible *as unmarked* rather than as an empty
field. This was raised as a possible `cell_of_origin:` slot and rejected in favour of the
marker on the node (@cmungall, 2026-09-02 session).

**Consequence — the multi-origin finding is the lump/split signal.** Deriving more than
one cell of origin is reported and **never gated**, because it means one of three
different things and only a curator can say which: (a) a pool wearing a Disease entry's
clothes (`Non-Small_Cell_Lung_Cancer` derives alveolar type 2 *and* bronchial epithelial
cell, which is exactly what NSCLC is) — remedy a `Grouping` or a split per §3a; (b) one
disease with genuine cell-of-origin **subtypes** (B-lymphoblastic leukemia across its 19
subtypes; `GPR101-related_pituitary_adenoma_2`'s somatotroph and mammotroph) — remedy
`has_subtypes`; (c) an origin the literature has not settled
(`Melanoma_in_Congenital_Melanocytic_Nevus` names melanocyte and neural crest cell) —
remedy a note. Seven entries currently report it, which is short enough to work through.
A **viral** mechanism is never marked under rule 1 — HPV E6/E7 and HTLV-1 Tax leave no
host variant for `variant_origin` to describe — and a spurious mark there is doubly
harmful, since a recorded lesion suppresses the exposure rule that should answer for it
(caught in review of PR #10629).

**NCIT is a cross-check, not a binding target.** NCIT asserts cell of origin per disease
inside its `owl:equivalentClass` definitions — `NCIT:R104` Disease_Has_Normal_Cell_Origin,
`NCIT:R112` (weak form), and `NCIT:R105` Disease_Has_Abnormal_Cell into the Abnormal Cell
branch (`NCIT:C12913`); DLBCL is *Mature B-Lymphocyte* → *Neoplastic Large B-Lymphocyte*.
All three are ingested by the manifest-driven `OntologyEdgeSource` as quotable
`references_cache/NCIT_*.md` rows. `CellTypeTerm` stays `reachable_from: CL:0000000`
alone, so `cell_types` remains CL-only and an NCIT code there fails term validation. There
is no NCIT-to-CL mapping in the repo, so agreement between our derived CL term and NCIT's
class is a curator's judgement, not a computed match.

**Enacted.** `scripts/check_cancer_origin.py` (`just check-cancer-origin`, advisory,
inside `just qc`), `scripts/backfill_cancer_origin.py`, `tests/test_cancer_origin.py`, and
105 entries marked. 124 of 252 assessed neoplasm entries now derive a cell of origin, and
`ORIGIN_WITHOUT_CELL` is at zero — every entry that marks an origin binds a cell there,
which makes that class ready to become a hard gate. **Still open:** the remaining 128
unmarked entries, whose pathographs name no genetic lesion, or name one with no cell type
anywhere in the entry — both need a curator rather than a script; and whether CL should
gain lineage-specific transformed-cell terms, or `CellTypeTerm` gain `NCIT:C12913` as a
second source node, so an entry needing "H3 K27M-mutant glioma cell" stops binding the
generic `CL:0001063`. See [cancer-cell-of-origin.md](../cancer-cell-of-origin.md).

### 3e. Infectious disease granularity ladder (2026-09-16)

**Status: ENACTED at maintainer direction (`@cmungall`, 2026-09-16 session).** Origin:
[#10115](https://github.com/monarch-initiative/dismech/issues/10115) and the
[microbial disease granularity review](../reports/microbial-disease-granularity-2026-08-29.md),
which proposed this as "§3b"; that number was taken by the time it was ratified. The
review's proposed ladder is adopted with the three corrections its discussion produced,
each marked below. Day-to-day mechanics are in
[`CLAUDE.md`](https://github.com/monarch-initiative/dismech/blob/main/CLAUDE.md)
under *Infectious Disease Entry Granularity*.

**Decision.** Infectious disease entries follow an explicit granularity ladder, the
infection counterpart of §3a. The generic §3 rule was written for Mendelian disease and
§3a for somatic neoplasms; neither says what to do when one organism causes two named
syndromes, one syndrome is caused by four unrelated organisms, or a species has two
thousand serovars. The KB was resolving those three situations along six axes at once
(organism, organ syndrome, eponym, phase, transmission setting, neoplastic sequela) with
no rule for which wins, so *Legionella* was split by syndrome while four meningitis
organisms were lumped by syndrome, and two diseases were curated in full at two rungs at
once.

**The default rung is the named clinical entity**: the pathogen–syndrome pair the field
names, diagnoses and treats as a unit (cholera, Legionnaires' disease, Pontiac fever,
Buruli ulcer). Neither the organism alone nor the organ syndrome alone. Move off it only
by meeting the stated test of another rung.

| Rung | Represent as | Rule |
|---|---|---|
| **0 Abstraction** (*infectious disease*, *viral infectious disease*, *bacterial infectious disease*) | `stubs/` entry with `entry_type: OUT_OF_SCOPE` | Too abstract to carry a mechanism. Record the reason in `notes` so the concept is not re-nominated. `Infectious_Disease` (`MONDO:0005550`; three generic host-response nodes headed by "Pathogen Invasion and Replication") was retired under this rung in #12096 |
| **1 Grouping** (the treponematoses, the enteric fevers, the viral hepatitides) | `kb/groupings/` | A union of diseases the field already names separately, or an organ syndrome spanning unrelated organisms. Explicit `members`, `grouping_basis`, a `grouping_rationale` that states **the axes on which the members were split** and not only what they share, `mondo_mappings` with an explicit predicate; no `pathophysiology` of its own. `Treponematoses` is the reference implementation. An organ syndrome with an organism-independent mechanism is a `kb/modules/` module plus `conforms_to` instead |
| **2 Named clinical entity** — **the default** | `Disease` entry | `disease_term` bound at the entry's own scope (`skos:broadMatch` to the nearest class where no exact one exists; never bare parent reuse); ≥1 NCBITaxon-bound `infectious_agent`; ≥1 `transmission` route; `agent_life_cycle` with `hosts` (and `vectors`) wherever a non-human reservoir or arthropod vector exists; `life_cycle_stages` for helminth and protozoan agents; `progression` phases where the disease has a recognised phase structure; ≥1 `pathophysiology` node specific to this entity. **Test for rung 2 over rung 1:** every pathophysiology node is true of every case the entry covers. A node written vaguely enough to span two organisms with different mechanisms means the entry is at the wrong rung |
| **3 Organism stratum** (species → subspecies → serovar → serotype) | `has_subtypes` on the rung-2 entry | A stratum earns a subtype when it is **documented to differ** from its siblings on at least one of: presentation or organ involvement; diagnosis; first-line treatment or drug susceptibility; prognosis; transmission route, vector or reservoir; geography or at-risk population. The threshold is documented difference, **not nomenclatural availability, and the default is to lump**. Each subtype's `description` says *what differs* and its `evidence` cites it; `subtype_term` is bound where an honest term exists and omitted rather than bound to the parent |
| **3a Non-phylogenetic stratum** (pathotype, biotype, lineage, viral genotype, clade) | `has_subtypes` on the rung-2 entry, with `classification: pathotype` (or `biotype`, `lineage`, `genotype`, `clade`) | Defined by gene content or phylogeny below any rank a taxonomy names, so carried **structurally, never by an identifier**: the `description` names the defining determinant (LT/ST enterotoxin; Shiga toxin; *mecA*/SCC*mec*), `subtype_term` is bound only at a genuine serotype-rank node (*E. coli* O157:H7 → `NCBITaxon:83334`) and **never to the parent species** (binding *E. coli* to ETEC is a false grounding), and a genome or assembly accession is never a stratum's identity. The same rung-3 evidence gate applies, and it bites correctly here: ETEC, EPEC, EAEC and EHEC clear it on toxin, syndrome and (for EHEC) management; a serotype with a name and no reported clinical distinction stays lumped |
| **4 Promoted stratum** | Own `Disease` entry, a covering rung-1 Grouping, and a **pointer** subtype left on the parent | **The Treponematoses test:** promote only when the stratum differs from its siblings on **at least two** of: transmission route or vector; reservoir host; natural history or tempo; organ systems ultimately involved; first-line therapy. Name the satisfied axes in the entry or the grouping's `grouping_rationale`. Own `disease_term`, or `skos:broadMatch` to the parent (the stratum is the subject; the parent is broader). The parent keeps the stratum's row as a pointer (below) and drops any divergent copy of its content: nothing is *curated* at two rungs at once |
| **Never a rung** | see below | A phase of one infection; an organ syndrome across unrelated organisms (rung 1 or a module); a post-infectious immune sequela (its own entry, cross-linked to the index infection, because the mechanism is host-immune); an infection-attributed neoplasm (§3a — the pathogen is an annotation, never a granularity axis); a mechanism shared across diseases (`kb/modules/`) |

**The rules, numbered so a review can cite one.** These restate the ladder as law and
carry the numbering the issue discussion settled on; `just check-granularity` reports
each of its finding classes against the rule it enforces.

- **R1** The default rung is the named clinical entity. Move off it only by satisfying a
  rule below. **R2** A concept too abstract to carry a mechanism is an `OUT_OF_SCOPE`
  stub with the reason, never an entry. **R3** A union of diseases the field already
  names separately is a Grouping, with no `pathophysiology` of its own. **R4** An organ
  syndrome spanning unrelated organisms is a Grouping; if the syndrome has an
  organism-independent mechanism, a module plus `conforms_to`. **R5** An entry's
  pathophysiology nodes must be true of every case it covers.
- **R6** Organism strata below an entry are `has_subtypes`. **R7** A stratum earns a
  subtype on at least one documented differentiating axis (the six in rung 3). **R8**
  The threshold is documented difference, not nomenclatural availability. **R9** The
  default is to lump; a deliberate lump is recorded (see *Recording a deliberate lump*).
  **R10** Splitting is progressive and additive: a subtype added later as evidence
  accrues is the normal lifecycle of an entry, not a repair. **R11** Every subtype states
  what differs in `description` and cites it in `evidence`. **R12** `subtype_term` is
  bound where an honest term exists and omitted rather than bound to the parent — MONDO
  on a disease-level subtype, NCBITaxon on an agent-level stratum (see *Where a stratum's
  taxonomic identity lives*).
- **R13** Pathotype, biotype, lineage, viral genotype and clade are carried
  structurally, not by an identifier. **R14** The subtype `description` names the
  defining determinant. **R15** A pathotype is never bound to its parent species; bind
  only at a genuine serotype-rank node. **R16** A genome or assembly accession is never
  a stratum's identity; a specific isolate belongs in a `datasets:` record or an evidence
  snippet.
- **R17** Promote only on at least two of the five Treponematoses axes, and name them.
  **R18** A promoted stratum gets its own `disease_term`, or `skos:broadMatch` to the
  parent (the stratum is the subject, the parent is broader); never bare parent reuse.
  **R19** Promoted siblings are covered by a Grouping.
  **R20** The parent keeps a pointer subtype marked `curated_in` and drops any divergent
  copy; nothing is curated at two rungs at once. *(Corrected from the issue body, which
  asked the parent to drop the row entirely — see below.)*
- **R21** A phase of one infection is never an entry, **and** the entry lists its phases
  in `progression:`. **R22** A post-infectious immune sequela is its own entry,
  cross-linked to the index infection. **R23** An infection-attributed neoplasm follows
  §3a. **R24** A mechanism shared across diseases is a module.
- **R25** Every microbial entry declares at least one NCBITaxon-bound `infectious_agent`
  and at least one `transmission` route. **R26** Where a non-human reservoir or arthropod
  vector exists, `agent_life_cycle` with `hosts` (and `vectors`) is required — R17 cannot
  be evaluated without them. **R27** NCBITaxon is the sole binding vocabulary for
  organisms. **R28** `disease_term` is bound at the entry's own scope; broader is wrong
  and narrower is wrong.

**The predicate direction, stated once.** R18 and §3a L4 record `skos:broadMatch`
rather than `skos:narrowMatch` for a stratum anchoring to its parent, because SKOS
mapping predicates read subject to object with the dismech entry as the subject:
`<entry> skos:narrowMatch <term>` asserts the mapped term is narrower (a child
concept); `skos:broadMatch` asserts it is broader (a parent or class). A stratum
anchoring to a broader parent is therefore `broadMatch`. This reading matches the
one case that already used it correctly (a MONDO phase-specific class recorded as
`narrowMatch` on its general parent entry, since the phase class is the narrower
one). It is the opposite of an earlier, internally-consistent-but-nonstandard
convention some `kb/groupings` mappings and the §3a instruction itself used, under
which the *entry* described its own narrower/broader relationship to the mapped
term. `check_shared_disease_terms.py` and `check_granularity.py`'s shared-anchor
checks accept `broadMatch` as the now-canonical spelling for this case while
continuing to accept the legacy `narrowMatch` spelling on existing entries, so
migrating the legacy data is not forced through as a bulk rewrite here.

**Pointer subtypes are marked, not described.** *(Correction 1.)* The issue reported
`Spotted_Fever_Rickettsiosis` as "modelled twice", because Rocky Mountain spotted fever
and boutonneuse fever are subtypes there and full entries elsewhere, and asked for the
rows to be dropped. Reading the entry shows it is doing exactly what §3a L4 prescribes
for a promoted stratum: the parent is deliberately thin, each of those subtypes is a
20-line row with a bound term, cited evidence and the sentence "Curated in full in
`Rocky_Mountain_Spotted_Fever.yaml`", and the two files anchor to different MONDO
classes. Dropping the rows would delete a working instance of the pattern this ladder is
establishing. What was actually missing is that the pointer existed only as an English
sentence inside a `description`, so a consumer counting diseases still double-counted,
and a checker could not tell the prescribed shape from the defect it resembles. `Subtype`
therefore gains **`curated_in`**: the file stem of the entry where the stratum is curated
in full, the same identifier a cross-file entity reference uses. A subtype carrying it is
a pointer and is not a disease; one that names a disease with its own entry and does
*not* carry it is the defect (`DOUBLE_MODELLED`). The slot serves §3a's L4 rule (d) as
much as this one, and the KB-wide backfill of the umbrella-entry pattern it now makes
visible (`Epilepsy` listing `Juvenile Myoclonic Epilepsy`, which has its own entry; some
250 such rows) is tracked under #10116, not here. `Viral_Hemorrhagic_Fever` is the entry
that genuinely has the defect — eight one-line subtypes across six virus families, three
of which are full entries with no cross-link either way — and the rung-1 conversion is
right for it.

**Where a stratum's taxonomic identity lives.** *(Correction 2.)* The issue proposed a
`pathotype:` slot on `InfectiousAgent`. There are already two places a stratum can live —
the disease-level `has_subtypes`, and `InfectiousAgent.has_subtypes` — and a third would
make the choice worse, because `subtype:` discriminators elsewhere in a file resolve only
against the disease-level list (`SECTION_KEYS` in `entity_refs.py`): a pathotype put under
the agent could not scope a phenotype, treatment or prevalence record. So **no `pathotype:`
slot is added**. The two existing homes divide the work: a disease-level subtype is a
*clinical* stratum, gated by R7 and bound to MONDO where a named disease variant exists,
with `classification:` recording the axis (`etiologic_species`, `serovar`, `pathotype`,
`biotype`, `lineage`, `genotype`, `clade` — free text today, as the existing
`Spotted_Fever_Rickettsiosis` rows use it); an agent-level stratum is a *taxonomic* one,
bound to NCBITaxon, carrying no R7 gate and no foreign-key role. A serovar that is
clinically distinct appears in both, each binding its own kind of term. A pathotype has
no NCBITaxon node and so appears only at the disease level. Binding an agent-level stratum
to NCBITaxon is not possible on `main` today — `Subtype.subtype_term` ranges over the
MONDO/NCIT disease enum, which is why all three entries using the slot carry name-only
strata — and is enacted by PR #10353 (`AgentSubtype`); until it merges, R12's agent-level
half is aspirational and the checker reports the strata as `UNBOUND_AGENT_STRATUM`,
advisory.

**Phases are listed, not split off.** The ladder wins over MONDO on phase, exactly as
§3a wins over MONDO on stage: MONDO has classes for metastatic carcinomas and the ten
`Metastatic_*` entries were still folded into their parents as `stages`. A phase of one
infection (acute vs chronic, latent vs reactivated, colonisation vs invasive) is never a
separate entry, **and** the entry it belongs to must enumerate its phases in
`progression:` — `ProgressionInfo` already carries `phase`, `subtype`, `age_range`,
incubation and duration fields, and `evidence`, so this is a curation gap and not a schema
request. Dropping a phase distinction is as wrong as promoting it, and is the easier
mistake once the first half of the rule is in place. Where MONDO has a separate class for
the phase, the entry records it as a `mondo_mappings` row with `skos:narrowMatch`, which
retires the concept from the curation queue under the existing MONDO coverage rule.
Consequence: `Acute_Hepatitis_C_Virus_Infection` (1,528 lines, `MONDO:0100371`) merges
into `Hepatitis_C` as content plus a `progression` phase, with the same care the
`Metastatic_*` fold took — merged, not deleted, with a `history/` record carrying
`superseded_by` — and the MONDO class survives as a `skos:narrowMatch` mapping. The
review's counter-argument, that a rule requiring the deletion of a substantial entry with
its own MONDO class will lose in review, is answered by not deleting anything: the content
moves, the identifier is kept, and the KB stops having two entries for one disease
distinguished by when you look at it.

**Recording a deliberate lump.** R9 makes an undifferentiated lump the default state, not
a defect, which means "nobody has looked" and "somebody looked and found no documented
difference" must be distinguishable, or the rule becomes an excuse. The mechanism is the
one `check-environmental-evidence` already uses for an exposure that cannot be cited: a
paragraph of the entry-level `review_notes` that begins with the sentence
`Deliberately lumped.` and is followed by at least twenty words saying which strata were
kept together, what was searched, and why it came up empty. `notes` is disease content
and cannot waive; prose that merely mentions the phrase does not trigger it. The
`TAXON_LUMP` finding clears to `LUMP_RECORDED` on that paragraph and on nothing else. The
issue's proposed curator-filled case catalog (one row per lump/split case with
`axis_presentation`, `axis_therapy`, … columns) is **not** created: the decision it would
record already has a home in the entry — a subtype with its evidence, or this paragraph —
and a parallel file would drift from it. The computed half of that catalog is the
checker's `--format tsv` output, regenerated on demand rather than committed.

**Identifier policy: NCBITaxon only.** It is the sole vocabulary in use and reaches below
species (*S. enterica* serovar Paratyphi A `NCBITaxon:54388` at serovar rank; *E. coli*
O157:H7 `NCBITaxon:83334` at serotype rank), so the unbound agents in the KB are curation
misses, not ontology limits. GTDB is not adopted: it has no pathotype concept either, and
its species assignments diverge from clinical names — queried live, it classifies
*Shigella dysenteriae* and *S. sonnei* as *Escherichia coli*, which would collapse the
agent of `Shigellosis` into *E. coli* and erase exactly the distinction this ladder
preserves. GTDB is right for microbial phylogenomics and wrong for naming what a patient
has. Genome and assembly accessions are not agent identities (R16).

**What is mechanically checked.** `scripts/check_granularity.py`
(`just check-granularity`, report-only, inside `just qc`) walks the corpus once and reports
each infectious entry against the rules above. Its **deterministic** classes are defects
with no judgement in them and gate under `--strict`: `MISSING_AGENT`, `UNBOUND_AGENT`,
`MISSING_TRANSMISSION` (R25), `ROOT_AS_ENTRY` (R2), `DOUBLE_MODELLED` and
`DANGLING_POINTER` (R20), `DUPLICATE_ANCHOR` (R18/R28), `PATHOTYPE_COLLAPSE` (R15). Its
**advisory** classes are questions the ladder asks a curator and never gate: `TAXON_LUMP`
(R7–R9), `UNBOUND_SUBTYPE` and `UNBOUND_AGENT_STRATUM` (R12), `NO_PROGRESSION` (R21),
`MISSING_LIFECYCLE` (R26, the one heuristic — transmission prose naming a vector or
reservoir), `POINTER_TERM_MISMATCH`. Scope follows the ladder's own exclusions: a neoplasm
with a viral agent is assessed under §3a (R23), a Mendelian susceptibility disorder under
§3, a post-infectious sequela under R22, a mycotoxicosis not at all, and the summary prints
how many pathogen-marked entries each exclusion removed. Over-broad anchoring (R28's
"broader is wrong") needs a MONDO descendant count and stays a manual audit; grouping-shaped
entries and phase-as-entry are judgement calls. The cross-entry classes are the mechanical
half of #10113 and #10116 as much as of this decision, and `--scope all` runs them over the
whole corpus.

**Rationale.** The organism cannot be the primary axis (one *Legionella* species causes
two diseases the field never confuses), the organ syndrome cannot be (four meningitis
organisms differ in age distribution, vaccine, pathogenesis and empiric therapy — ampicillin
is added specifically for *Listeria*), and neither can phase, eponym or setting. The named
clinical entity is the level at which infectious-disease practice actually reasons, and it
is stable: the organism-defined core the KB already has (cholera, measles, rabies, leprosy,
tetanus, the hepatitides A–E) sits there. Lumping by default with an evidence-gated
subtype rung tracks the literature as it develops and keeps the two thousand *Salmonella*
serovars from burying the handful that behave differently; requiring two axes for
promotion keeps the split entries to the cases where a merged entry would erase how the
disease is transmitted, prevented or treated, which is the test `Treponematoses` already
passes in prose. The corrections above all move in one direction — toward a rule that is
checkable and toward not destroying curated work — which is the same direction §3a took
when it deferred to WHO/ICC and folded rather than deleted the stage entries.

**Enacted in the same PR.** This clause; `Subtype.curated_in`; `check_granularity.py`
with `tests/test_granularity.py`; the promoted pointer rows on
`Spotted_Fever_Rickettsiosis` marked; the review merged to `docs/reports/`.
**Enacted since (as of 2026-10-03):** the `infectious_agent` and `transmission`
backfills on 48 entries (#12097, #12099, #12100, #12107), which also bound the
previously free-text agents on `Choroiditis`, `Cytomegalovirus_Retinitis`, `Tetanus` and
`Hantavirus_Pulmonary_Syndrome` and left `Southern_Tick-Associated_Rash_Illness` and
`Paralytic_Poliomyelitis` deliberately unbound with the reason recorded in the agent's
`description` (an undetermined agent; a virus NCBITaxon names only at serotype rank);
`Acute_Hepatitis_C_Virus_Infection` merged into `Hepatitis_C` with the phases listed
(#12098); `Infectious_Disease` retired to an `OUT_OF_SCOPE` stub (#12096); agent-level
strata able to bind NCBITaxon (#10353). Typhoid fever, anthrax, diphtheria and sepsis
have since been curated; herpes zoster and UTI still have no entry. **Still open (work
items on #10115):** the `Viral_Hemorrhagic_Fever` conversion; `transmission` on the
oral, genitourinary and systemic entries and on entries curated since the ladder
landed; `agent_life_cycle` wherever the new transmission text names a vector or
reservoir (the checker's `MISSING_LIFECYCLE` count rose as the backfills named them);
the rung-3 review of the undecided lumps, one at a time; the rung-1 groupings
(rickettsioses, viral hepatitides, soil-transmitted helminthiases, enteric fevers,
arboviral haemorrhagic fevers); the `UNDECIDED` infectious stubs. Two
decisions this clause does *not* make: an ontology binding for `Transmission`, which is
free text today so R25's second half is a required string that no query can use — R17
turns on transmission route and vector, so a bound slot is a prerequisite for enforcing
rung 4, tracked in §12; and whether `Subtype.classification` should become an enum now that
it carries the rung-3a axis.

### 3f. Injury and trauma granularity (2026-10-01)

**Status: ACCEPTED as the working rule (`@cmungall`, 2026-10-01), to be tested on a
pilot before any wider curation.** The schema change it needed is enacted (see *MONDO
constraint* below); no KB entry has yet been written under it. The first test case is the
[traumatic brain injury pilot](../superpowers/specs/2026-10-01-traumatic-brain-injury-pilot.md).

**Problem.** §1 puts exposure-related disease in scope but says nothing about physical
injury, and the KB has handled it only implicitly. There is no entry for an injury itself
(no traumatic brain injury, spinal cord injury, burn, fracture or crush injury), while the
diseases that follow injury are curated with the trauma as their cause:
`Post-Traumatic_Epilepsy` and `Chronic_Traumatic_Encephalopathy` each carry the head
trauma as an `environmental:` record. That is a sound default, but it cannot represent
the cases where the tissue's response to the injury is itself the disease being studied
and treated, nor the biomechanics of the injury.

**Rule: the entry sits where most of the mechanism is.**

| Situation | Represent as | Examples |
|---|---|---|
| The injury is a one-off trigger and the disease then runs on its own mechanism | An entry for the **sequela**; the injury is an `environmental:` record linked with `influences_mechanisms` (`TRIGGERS`) and, where the entry models it, a root pathophysiology node | post-traumatic epilepsy, chronic traumatic encephalopathy, post-traumatic stress disorder |
| The tissue response to the injury is the clinical entity managed as a unit, with its own phases and treatment window | An entry for the **injury**, its phases (primary injury, secondary injury, chronic) in `progression:` | traumatic brain injury, spinal cord injury, crush syndrome |
| A response cascade recurs across several injuries or sequelae | A **mechanism module** that both injury and sequela entries conform to | secondary injury after neurotrauma, ischemia-reperfusion injury |
| An anatomical or mechanical category with no single mechanism | A `GROUPING`, or an `OUT_OF_SCOPE` stub | *injury*, *head injury*, *bone fracture* as a class |

This mirrors §3e: a phase is never an entry, and a sequela is its own entry. A module
holds the shared injury biology once, so curating the sequela and modelling the injury in
detail do not compete.

**Biomechanics.** The pathograph starts at biology, and mechanical load sits upstream of
every GO, CL or HP term. Handling, with no schema change:

- The mechanical event is a root pathophysiology node at `TISSUE` or `ORGANISM`
  `biological_scale`, with `locations` bound to UBERON. `Post-Traumatic_Epilepsy`'s
  `Traumatic Brain Injury` node already has this shape.
- Quantitative biomechanics (finite-element tissue-strain models, injury-threshold
  models) goes in `computational_models:`, linked with `modeled_mechanisms`. The scale
  gap between a tissue-strain model and an axonal or cellular node is what §3b's
  `model_scale` records, and strain standing in for tissue damage is a `PROXY_QUANTITY`
  divergence under §3c.

**MONDO constraint.** MONDO files injuries under `MONDO:0021178` *injury*, a root that
is **not** a subclass of `MONDO:0000001` *disease*, and `DiseaseTerm` admits only
descendants of `disease` and `inherited disease susceptibility`. Of the 23 descendants
of *injury* checked against OLS on 2026-10-01, those reachable from *disease* through a
second parent validate as a `disease_term` (`MONDO:0858950` traumatic brain injury,
`MONDO:0043797` spinal cord injury, `MONDO:0015796` acute lung injury, `MONDO:0043510`
brain injury); those under *injury* alone do not (`MONDO:0043519` burn, `MONDO:0800177`
frostbite, `MONDO:0005315` bone fracture and its children, `MONDO:0005203` ischemia
reperfusion injury, `MONDO:0043458` radiation injury, `MONDO:0800482` head injury).
**Enacted:** `MONDO:0021178` is now a source node of both `DiseaseTerm` and
`DiseaseOrSubtypeTerm`, so every MONDO injury term can anchor an entry or a subtype.
This admits every fracture and ankle injury as a *candidate*; the granularity table
above, not the enum, decides which of them become entries. The widening was accepted
partly because MONDO's top-level category is expected to become an input to curation
rules and possibly a type designator for an entry, so injuries should sit in the KB
under their own root rather than be forced under *disease*.

**ECTO constraint.** ECTO has no term for mechanical or traumatic injury exposure:
searches of the local build on 2026-10-01 for `l~injur`, `l~trauma`, `l~concuss`,
`l~impact`, `l~crush`, `l~collision`, `l~acceleration` and `l~force` returned nothing.
`ExposureTerm` also admits XCO, which does have injury terms (`XCO:0000968` experimental
traumatic brain injury, `XCO:0001041` experimental spinal cord contusion), but those
describe experimental procedures on animals and are wrong for a human exposure; they fit
`animal_models:` context only. **Decided:** no ECTO term request is filed. A human trauma
exposure is left unbound with the searches recorded in `notes`, which is the state of
both existing entries.

**Severity and lesion type are not subtypes by default.** Injury severity (mild,
moderate, severe) is a gradient of one exposure, recorded in the environmental record
and in `progression:`, not a `has_subtypes` split. Lesion types that usually co-occur in
one patient (focal contusion and diffuse axonal injury in traumatic brain injury) are
parallel pathophysiology branches from the mechanical node, not subtypes either; a
subtype must be a stratum a patient belongs to.

**Shared cascades are small modules.** Where an injury cascade overlaps existing modules
(`glutamate_excitotoxicity`, `neuroinflammation_glial_activation`), entries conform to
those. New modules are added per mechanism (barrier breakdown, axonal injury) so they
are reusable outside trauma, not as one trauma-specific "secondary injury" module.

**Worked example.** `Traumatic_Brain_Injury`, with the modules
`blood_brain_barrier_breakdown` and `focal_axonal_injury_wallerian_degeneration`, and
conformance from `Post-Traumatic_Epilepsy`. Its finite-element head model is the first
`BIOMECHANICAL` computational model.

**Still open.** Whether injury entries need their own `check-granularity`-style audit,
or §3e's checks are enough to copy. Decide after the pilot.

### 3g. Composite and multi-moiety chemical granularity (2026-11-25)

**Status: PROPOSED.** Awaiting maintainer sign-off. Two entries were curated alongside
it as its first test cases — `Sodium_Azide_Poisoning`, and a firing-range exposure record
on `Lead_Poisoning` — and both stand under the pre-existing rules, so revising this
section would not invalidate them.

**Problem.** §1 puts environmental and exposure-related disease in scope, and §3a, §3e
and §3f give granularity ladders for cancer, infection and injury. None covers a chemical
that is a *composite*: a salt whose cation and anion are separately toxic, a mixture, an
adulterated product, or a substance whose toxicity is carried by a metabolite. Lead azide
is the case that raised the question. It is used industrially as a detonator initiator;
its cation is the subject of `Lead_Poisoning`, and its anion inhibits cytochrome c
oxidase, which is the mechanism `xenobiotic_oxidative_phosphorylation_blockade` already
models for cyanide and carbon monoxide. Exposure routes exist for the intact compound and
for each moiety, and nothing recorded which of the three is an entry.

**Rule: the entry sits on the toxic moiety unless the composite has a mechanism of its own.**

| Situation | Represent as | Examples |
|---|---|---|
| The composite's toxicity is its moieties' toxicity, differing only in how much of each is absorbed | An entry per **moiety**; the composite is an `environmental:` record on each, linked with `influences_mechanisms` | lead azide (lead + azide), most inorganic salts |
| A metabolite or breakdown product carries the toxicity | An entry for the **parent substance**, with the toxic species as a pathophysiology node | methanol (formate), diethylene glycol (diglycolic acid) |
| The composite produces a syndrome neither moiety produces | An entry for the **composite** | toxic oil syndrome (aniline-adulterated rapeseed oil) |
| A class of agents sharing one mechanism | An entry at the **class** level, or a `GROUPING` | nerve agent poisoning, organophosphate poisoning |
| A chemical category with no single mechanism | An `OUT_OF_SCOPE` stub, or — where the composite has no MONDO term — a note in this register | *azide*, *heavy metal poisoning* as a class |

**Why the moiety is the default.** Mechanism and treatment both follow it. Chelation
treats the lead; hemodynamic support and the candidate azide antidotes treat the azide;
nothing treats the intact compound. This is §3e's reasoning applied to chemistry — the
level the field diagnoses and treats as a unit — and the literature sits at the same
level. A PubMed search on 2026-11-25 for `"lead azide"[tiab]` paired with toxicity,
poisoning, exposure, occupational and health terms returned 16 records: 14 are
materials-chemistry papers on replacing the compound, one is an NTP sodium azide rodent
study (PMID:12637970), and one is a 1986 blast-physics paper. No clinical case, cohort or
occupational-health study describes poisoning by the intact compound. The substitution
programme is itself driven by the lead content, which is the moiety-level reading of the
hazard.

**What the composite contributes is usually ADME, not mechanism.** Speciation, solubility,
particle size and route decide how much of each moiety is absorbed and how fast. That is a
property of an exposure, so it belongs in an `environmental:` record with `exposure_term`
bound and `influences_mechanisms` naming the node the exposure initiates — not in a new
entry, and not in a new slot. This rule needs no schema change.

**Duplication across the moiety entries is expected, not a defect.** Two entries each
carrying their own copy of a shared chain is what `conforms_to` is for, and conformance is
explicitly not DRY. Where the moieties' chains converge — lead and azide both reach
mitochondrial dysfunction and oxidative stress — the convergence is held once in a module
that both entries conform to, so modelling the composite adds nothing the modules do not
already carry.

**The ontology constraint points the same way.** Lead azide has no MONDO term (an OLS
search scoped to `mondo` on 2026-11-25 returned 0 hits for each of `azide`, `hydrazoic`,
`sodium azide` and `azide poisoning`), no ChEBI term and no ECTO term (an OLS search
scoped to `chebi,ecto` on 2026-12-16 returned 0 hits for each of `lead azide`,
`lead(II) azide` and `lead diazide`, while the same search for `sodium azide` returned
`CHEBI:278547` and `ECTO:9001253`); the only identifier found for it was `mesh:C037372`.
Both moieties bind cleanly: `MONDO:0018019` lead poisoning with `ECTO:9000945` exposure to
lead, and `CHEBI:278547` sodium azide with `ECTO:9001253` exposure to sodium azide, all
four of which are in the committed `cache/` term files. Under §4 and *no term beats a bad one*, a
composite entry would have nothing correct to anchor on. Where a composite does earn an
entry and MONDO lacks the term, the `Aconitine_Poisoning` precedent governs: no
`disease_term`, an ONTOLOGY GAP `notes` field recording the exact searches run, and an
ICD-10-CM `broadMatch` where a billing-level container exists.

**A composite with no MONDO term cannot be recorded as a stub.** `CurationStub.mondo_id`
is required and patterned `^MONDO:[0-9]{7}$`, so the `OUT_OF_SCOPE` route that normally
retires a concept and stops it being re-nominated is unavailable for precisely the
composites this section rules out. Lead azide is therefore recorded here, in the register,
rather than in `stubs/`.

**Co-exposure is not a comorbidity.** One exposure delivering two toxicants is a single
environmental record referenced from two entries, not a disease-disease association.
`kb/comorbidities/` is for co-occurring diseases, and a composite source does not make the
two moiety poisonings comorbid.

**Test cases.** The rule was checked against the entries the KB already holds.
`Toxic_Oil_Syndrome` keeps its entry: the syndrome is not aniline poisoning.
`Methanol_Poisoning` and `Diethylene_Glycol_Poisoning` keep theirs: the toxic species is a
metabolite with its own mechanism, which is the second row rather than the first.
`Nerve_Agent_Poisoning` keeps its class-level entry. Lead azide fails every row but the
first, and gets no entry.

**Still open.**

- Whether `stubs/` should admit a non-MONDO key so that a composite ruled out here can be
  retired through the normal queue rather than only in this register.
- Whether azide's second mechanism — oxidation to nitric oxide, causing the hypotension
  that distinguishes azide from cyanide clinically — earns a module. No module currently
  covers xenobiotic NO-mediated vasodilation, so `Sodium_Azide_Poisoning` is where that
  chain sits, entry-local.
- Whether a `GROUPING` should collect moiety entries that share a composite exposure
  source. Nothing needs it yet; revisit if a second composite reaches the same shape.

## 4. Ontology constraints

**Decision.** Term validation is restricted to an explicit, curated set of ontologies.

The canonical list is
[`conf/oak_config.yaml`](https://github.com/monarch-initiative/dismech/blob/main/conf/oak_config.yaml);
the table below mirrors it.

| Domain | Ontology | Prefix(es) |
|---|---|---|
| Disease | MONDO, ICD-10-CM, ICD-11 foundation | `MONDO:`, `ICD10CM:`, `icd11f:` |
| Phenotype | Human Phenotype Ontology | `HP:` |
| Cell types | Cell Ontology | `CL:` |
| Biological process / function / component | Gene Ontology | `GO:` |
| Anatomy | UBERON | `UBERON:` |
| Chemicals / drugs | ChEBI | `CHEBI:` |
| Genes | HGNC | `hgnc:` (canonical lowercase), `HGNC:` (legacy) |
| Non-human genes, on model and dataset genes only (`animal_models[].genes`, `experimental_models[].genes`, `datasets[].genes`) | Alliance of Genome Resources MODs and PomBase first; NCBI Gene for a species without one | `MGI:`, `RGD:`, `ZFIN:`, `Xenbase:`, `FB:`, `WB:`, `SGD:`, `PomBase:`; then `NCBIGene:` |
| Inheritance / variant effects | Genotype Ontology | `GENO:` |
| Physical variant classes / genomic sequence contexts | Sequence Ontology | `SO:` |
| Treatments / clinical interventions | NCI Thesaurus | `NCIT:` |
| Exposures | ECTO, ExO, XCO | `ECTO:`, `ExO:`, `XCO:` |
| Environment | ENVO | `ENVO:` |
| Food | FOODON | `FOODON:` |
| Parasite life cycle | OPL | `OPL:` |
| Taxonomy | NCBITaxon | `NCBITaxon:` |
| Human populations / ancestry | Human Ancestry Ontology (HANCESTRO) | `HANCESTRO:` |

**Rationale.** A constrained, OBO/Monarch-aligned set keeps terms interoperable,
machine-validatable (offline SQLite adapters via OAK), and resistant to AI hallucination
of fake identifiers.

**Selection priority when several ontologies could apply:**

- **Treatments**: use the *most specific* accurate NCIT clinical-intervention term
  (all reachable from `NCIT:C25218`). When NCIT has no suitable clinical-action term,
  omit `term:` and keep a free-text `preferred_term` — never invent an identifier.
- **Therapeutic agents**: prefer **CHEBI** for specific small-molecule drugs; use **NCIT**
  for drug classes and for biologics/newer drugs lacking a CHEBI term.
- **Disease-like phenotypes** (phenotypes that are also diseases, e.g. osteoporosis,
  glaucoma): dual-code with both an `HP:` and a `MONDO:` identifier where appropriate.

**Conventions.**

- **HGNC casing**: gene CURIEs use **lowercase** `hgnc:` (e.g. `hgnc:746`). This is the
  canonical form that passes validation; do not flag it as an error.
- **Non-human genes (2026-10-09, revised 2026-10-15, #13548)**: a model system or
  dataset names its genes in its own species, so the `genes` of `AnimalModel`,
  `ExperimentalModel` and `Dataset` accept non-human identifiers. Every other gene slot
  stays HGNC-only, and a human gene is `hgnc:` even inside a model. The order of
  preference, set by @cmungall's review: the species' **Alliance MOD** (MGI mouse, RGD
  rat, ZFIN zebrafish, Xenbase Xenopus, FB fly, WB worm, SGD yeast) whenever one exists,
  whether the model acts on the gene or its product; otherwise `NCBIGene:`.
  This is the Monarch KG's convention (the MOD ID is the
  gene node; NCBI Gene is ingested only for non-MOD taxa), and it **deliberately differs**
  from Biolink's `id_prefixes` order and Translator node normalization, which both lead
  with NCBIGene. Prefix spellings are Biolink's, shared by the Monarch KG and GO; GO's
  `MGI:MGI:` local-ID form is rejected. None of the MOD prefixes or NCBIGene is routed in
  `conf/oak_config.yaml`, so the term validator would pass any label on them; they are
  checked by `scripts/check_gene_namespaces.py` (`just check-gene-namespaces`) against
  committed `cache/<prefix>/terms.csv` files filled from the Alliance API and NCBI
  E-utilities. The same script
  gates any of these prefixes outside a model's or dataset's `genes`, and a fallback
  prefix on a species that has a MOD. A gene-product (`UniProtKB:`) accession is not an
  accepted namespace for now; a follow-up issue tracks adding it. Orthology to the human
  gene is prose for now; a structured link is a planned follow-up.
- **Fission yeast genes (2026-12-04)**: *Schizosaccharomyces pombe* genes take `PomBase:`
  with the systematic ID (`PomBase:SPCC338.17c`, label `rad21`), ranked with the Alliance
  MODs. PomBase is not an Alliance member, so the Alliance API has no record of its genes;
  `check_gene_namespaces.py` resolves them against PomBase's own gene-name file instead.
  The prefix and its expansion are Biolink's, and the Monarch KG files its *S. pombe* gene
  nodes under it, so the rule above (the organism database's ID is the gene node) is
  unchanged. Before this, a fission yeast gene could only be bound to `NCBIGene:`, which
  put one model organism on the fallback namespace while every other one had its own.
- **`preferred_term` vs `term.label`**: `term.label` must exactly match the canonical
  ontology label (OAK-verified); `preferred_term` may be more specific/clinical when the
  ontology term is too broad.

**How to add an ontology.** Add the prefix → OAK adapter mapping in
`conf/oak_config.yaml`, ensure the SQLite adapter is available, and re-run term
validation. **Known gap:** prefixes *not* listed there are silently skipped during
validation (only a warning), so an unconstrained prefix can pass unchecked — see *Gaps* below.

### 4b. Coarse phenotype bindings state a basis; specificity is never scored (2026-09-05)

**Decision.** A phenotype bound to a **coarse HPO term** must declare
`coarse_binding_basis` on its descriptor: `VARIABLE_SPECTRUM`, `SOURCE_UNSPECIFIED`,
`NO_HPO_TERM`, or `PATHOGRAPH_HUB`. Two are bare declarations; the other two carry a
checkable requirement. The coarse set is 56 terms across two hand-reviewed schema
enums — the 23 direct children of `HP:0000118` (`PhenotypeCategoryEnum`, which is also
the browser's *Phenotype Systems* facet vocabulary) and 33 curated terms below those
roots (`CoarsePhenotypeTermEnum`) that still name a system, organ or region. All are
enforced offline and whole-KB by `just check-coarse-phenotypes`; the bindings predating
the slot are grandfathered in a shrink-only baseline.

**A coarse binding states a reason; it never lists what it left out.** The first
implementation gave `VARIABLE_SPECTRUM` (then named `SPECTRUM_SUMMARY`) a companion
`spectrum_terms` slot holding the constituent findings, term-bound but without frequency
or evidence, so that a curator could keep the specifics cheaply. That was wrong twice
over, and the slot was removed before the design shipped. First, it inverted the value's
meaning: a spectrum is precisely the case where the findings *cannot* be pinned down, so
requiring a list demands what is by definition unavailable. Second, where the findings
*are* known and evidenced — as in the worked example, whose cited sentence names
strabismus, esotropia and myopia — they are ordinary `phenotypes` entries and should be
curated as such. The slot's version of them was strictly worse: invisible to the
phenotype table, the browser facets, the KGX/CX2 exports, `phenotypes#` entity
references and the pathograph. A cheap way to record a finding badly is not worth
having when recording it properly costs one more block.

**What was rejected, and why it stays rejected.** Three approaches to the same problem
were considered and are recorded here so they are not re-proposed:

1. **Information content or term depth.** Depth is a property of how HPO happens to be
   built, not of the claim. `HP:0004322` *Short stature* is the most-used HP term in the
   knowledge base and is exactly as specific as the literature ever gets; `HP:0001627`
   *Abnormal heart morphology* carries "Congenital heart defect" as an EXACT synonym and
   is the correct binding for a paper that names no lesion. Any metric ranking those as
   vague would flag the terms most often exactly right.
2. **Rewarding specificity in compliance scoring.** A score gradient towards narrower
   terms is precisely the pressure that manufactures bindings the source does not
   support, which §4's term contract forbids outright. Coverage is scored; grain is not.
3. **Category-gated rules.** §10 already records why *category = X ⇒ term under X* is
   circular — the category is derived from the term's HPO ancestry. Nothing about the
   derived facet can say whether a coarse binding was deliberate.

What remains is a **closed, hand-reviewed list**: membership is the whole specificity
model, and widening it is a schema pull request with an argument attached. Tier 0 is read
from `PhenotypeCategoryEnum`'s `meaning:` values rather than restated, so the coarse set
and the facet set cannot drift apart.

**Rationale.** The three legitimate reasons for a coarse binding were already present in
the knowledge base as prose nothing could read — `PAICS_Deficiency` ("the specific ocular
finding is not characterized in the available abstract"), the paragraph in
`PUS3-Related_Neurodevelopmental_Disorder` arguing that `HP:0001627` is "the right binding
rather than a mere fallback parent", and the `Li-Fraumeni_Syndrome` note recording that
HPO has no term for neoplasm multiplicity. Making the reason structured leaves the
*unexplained* coarse binding as the only thing a guard can fail, which is the one the
maintainer objected to.

**A hub is defined by incoming edges, not outgoing ones.** The `PATHOGRAPH_HUB` value
covers a coarse term used deliberately as a convergence node inside the causal graph. An
earlier draft required outgoing `sequelae` into the specific findings; that was wrong and
was corrected before enactment. `sequelae` is a `CausalEdge`, and a coloboma is not
*caused by* an eye abnormality — it *is* one, so the requirement would have had curators
drawing an is-a hierarchy as a causal chain to satisfy a guard. A hub is instead required
to be *targeted* by at least one causal edge in its entry, and to carry no `frequency`
(frequency is a claim about patients; a hub makes none). Its constituent findings, where
known, are ordinary phenotype entries beside it. A hub is also distinct from a
pathophysiology node such as "disrupted eye development", which binds GO and asserts a
process: no HP slot is being added to `Pathophysiology`.

**The coarse set is two enums and was curated by hand.** Tier 0 is
`PhenotypeCategoryEnum`'s meanings. Tier 1 is `CoarsePhenotypeTermEnum`, 33 terms below
those roots naming a body system, whole organ or gross body region, curated in one pass
over all 360 distinct `Abnormal*` HP terms bound in the KB. That pass is the argument for
the list-not-rule design rather than an illustration of it: it admits `HP:0000077`
*Abnormality of the kidney* and `HP:0000924` *Abnormality of the skeletal system* while
excluding `HP:0001627` *Abnormal heart morphology* (149 uses, EXACT synonym "Congenital
heart defect") and `HP:0001999` *Abnormal facial shape* (177 uses, dysmorphic facies) —
decisions one step below the same roots that no depth, subsumption or naming-pattern rule
separates. Four terms were left out as undecided rather than judged; the enum's
description records them, the excluded findings, and the inclusion rule, so the reasoning
is inherited rather than redone. Widening the set is a schema pull request.

**Scope.** HP only. The same design would extend to GO and `biological_processes`, whose
`goslim_*` subsets are the natural starting list, but that is not enacted. Companion rules
are checked wherever a basis is declared, including on terms outside both tiers, so a
curator may annotate a term they judge coarse before anyone agrees to add it.

**Reference.** [`docs/coarse-phenotype-bindings.md`](../coarse-phenotype-bindings.md);
brainstorm in
[`docs/superpowers/specs/2026-09-05-coarse-hpo-bindings-brainstorm.md`](../superpowers/specs/2026-09-05-coarse-hpo-bindings-brainstorm.md).

### 4a. MAXO removed in favour of NCIT (2026-07-31)

**Decision.** The Medical Action Ontology (MAXO) was removed from dismech entirely. All
4,300+ MAXO `treatment_term` / `diagnosis_term` bindings were remapped to NCI Thesaurus
clinical-intervention terms, `MAXO:0000001` was dropped from `TreatmentActionTerm`'s
`source_nodes` (leaving `NCIT:C25218` as the sole root), and the MAXO adapter and term
cache were deleted. This reverses the earlier decision to treat MAXO and NCIT as co-equal
treatment vocabularies. See PR #7228 and the frozen crosswalk
`docs/superpowers/maxo_ncit_final_map.tsv`.

**Rationale.** One treatment vocabulary rather than two removes the recurring "which
ontology has the better term?" judgement call, and NCIT covers the clinical-action space
more completely and more specifically.

**What was traded away.** This is a genuine loss of specificity in places, recorded here so
it is not rediscovered as a bug:

- Some MAXO terms have no exact NCIT counterpart and were mapped to a broader parent
  (e.g. drug-class "X agent therapy" terms → `NCIT:C15986` Pharmacotherapy). Where a drug
  class was lost from the action term it is recovered in `therapeutic_agent`; a tail of
  such bindings still carries no coded agent.
- Seven MAXO terms have no NCIT equivalent at all (orthotic/hearing-aid/glasses usage,
  airway management, emollient application, apoptosis assay, transepithelial nasal
  potential difference). Those entries keep a free-text `preferred_term` with no `term:`.
- Mapping a route- or method-agnostic source term to a route- or method-specific NCIT term
  would assert something the source never said, so defaults are deliberately neutral
  (e.g. corticosteroid therapy → `NCIT:C15370` Steroid Therapy, not the *Systemic* child).

**Cache provenance.** NCIT is served via `ols:ncit` (issue #5160) and the OLS adapter
cannot compute ancestors, so dynamic-enum membership cannot be re-derived from the
committed configuration. `cache/enums/treatmentactionterm_*.csv` was therefore generated
by temporarily pointing the `NCIT:` adapter at a local `sqlite:obo:ncit` build — the same
build the `ncit-edges` structured source already uses — and `conf/oak_config.yaml` was
then reverted to `ols:ncit`. Regenerating that cache requires repeating this; the
committed configuration alone is not sufficient.


## 5. Biolink reuse

**Decision.** [BioLink](https://github.com/biolink/biolink-model)
(`biolink-model>=4.3.1`) is used **only at the export layer**, in the KGX exporter
([`src/dismech/export/kgx_export.py`](https://github.com/monarch-initiative/dismech/blob/main/src/dismech/export/kgx_export.py)).
The internal DisMech schema does **not** use BioLink. Rather, it uses LinkML with OBO terms
directly.

**Rationale.** This deliberately separates the *internal curation model* (optimized for
authoring and mechanism representation) from the *interoperable exchange format*
(optimized for integration into knowledge graphs). Each can evolve without
forcing churn on the other.

The KGX exporter emits typed, directed edges with the knowledge source identifier
`infores:dismech`. Mapping currently used:

**Entity categories:** `biolink:PathologicalProcess`, `biolink:Procedure`,
`biolink:Dataset`, `biolink:ClinicalTrial`, `biolink:Disease`, `biolink:PhenotypicFeature`, `biolink:Cell`,
`biolink:AnatomicalEntity`, `biolink:BiologicalProcess`, `biolink:Treatment`,
`biolink:Gene`, `biolink:ExposureEvent`, `biolink:OrganismTaxon`,
`biolink:GeneticInheritance`, `biolink:MolecularActivity`, `biolink:CellularComponent`,
`biolink:ChemicalEntity`, `biolink:Pathway`, `biolink:MacromolecularComplex`,
`biolink:MolecularEntity`.

**Predicates:**

| Predicate | Edge (subject → object) |
|---|---|
| `biolink:has_phenotype` | Disease → PhenotypicFeature |
| `biolink:associated_with` | Disease → Disease; ExposureEvent → Disease (`disease_effect: MODULATES`, or `causal_role: ASSOCIATED_ONLY`) |
| `biolink:has_participant` | Disease → Cell / CellularComponent / ChemicalEntity / MacromolecularComplex |
| `biolink:disease_has_location` | Disease → AnatomicalEntity |
| `biolink:affects` | Disease → BiologicalProcess / MolecularActivity / Pathway (with INCREASED/DECREASED direction qualifiers) |
| `biolink:treats_or_applied_or_studied_to_treat` | Treatment → Disease |
| `biolink:contributes_to` | Gene → Disease; ExposureEvent → Disease (no declared `disease_effect`) |
| `biolink:associated_with_decreased_likelihood_of` | ExposureEvent → Disease (protective) |
| `biolink:exacerbates_condition` / `biolink:predisposes_to_condition` | ExposureEvent → Disease (`disease_effect: EXACERBATES` / `PREDISPOSES`) |
| `biolink:has_mode_of_inheritance` | Disease → GeneticInheritance |
| `biolink:causes` | OrganismTaxon → Disease; ExposureEvent → Disease (`disease_effect: TRIGGERS`) |
| `biolink:has_biomarker` | Disease → MolecularEntity |
| `biolink:disease_has_basis_in` | Disease → PathologicalProcess (a pathophysiology node, `dismech:<Disease>#<Node>`) |
| `biolink:causes` (also) | PathologicalProcess → PathologicalProcess / PhenotypicFeature (`downstream`); PhenotypicFeature → PhenotypicFeature (`sequelae`, with `disease_context_qualifier`) |
| `biolink:similar_to` | Disease → Disease (`differential_diagnoses`) |
| `biolink:is_diagnosed_by` | Disease → Procedure (`diagnosis`) |
| `biolink:mentions` | Dataset → Disease (`datasets`) |
| `biolink:related_to_at_instance_level` | ClinicalTrial → Disease / PhenotypicFeature (`clinical_trials`) |

Several of these are the closest canonical predicate rather than an exact one
(Biolink 4.4 has no differential-diagnosis or trial-to-condition edge); the
reasoning for each is in [KGX Export](../kgx-export.md).


## 6. Evidence & provenance policy

**Decision.** Every evidence item must cite a real, resolvable reference and quote it
exactly.

- **Accepted reference types**: literature and registry IDs `PMID:`, `DOI:`, `PPR:`
  (Europe PMC preprints), `clinicaltrials:` (ClinicalTrials.gov NCT records) and
  `ICTRP:` (WHO trial registries); structured-source IDs `ORPHA:` (Orphanet),
  `CGGV:`/`CGDS:` (ClinGen), `CIVIC_ASSERTION:`/`CIVIC_EID:` (CIViC), `ICEES:`,
  `NCIT:` and `STRCHIVE:`; dataset accessions such as `GEO:` and `metabolights:`;
  plus `file:` and `url:` for sources with no citable identifier. `url:` is the
  widest of these and the least self-describing — it covers agency and regulator
  pages (CDC, FDA, EMA), database endpoints (Orphadata, Monarch), preprints, and,
  under §6g, community sources. The authoritative machine-readable list is
  `ALLOWED_REFERENCE_PREFIXES` in `tests/test_data.py`; this prose lags it, so
  check there first.
- **Exact-snippet rule**: `snippet` values must be exact substring quotes from the cited
  reference, enforced by `linkml-reference-validator`. Paraphrase fails validation.
- **Cache files are tool-generated**: `references_cache/*.md` are created exclusively by
  `just fetch-reference` or the validator. They are **never** hand-written or hand-edited.
- **Signed full-text excerpts are synced from `claimstore`, never hand-authored**:
  `signed_excerpts/*.yaml` contain brief fair-use excerpts synced from the private
  `monarch-initiative/claimstore` repository, where closed-access full-text PDFs and
  extracted Markdowns are validated with `linkml-reference-validator` and
  `linkml-term-validator` (see §6d below). They are **never** created or edited by hand in
  `dismech`.
- **`evidence_source` describes the study type** reported in the publication
  (HUMAN_CLINICAL, MODEL_ORGANISM, IN_VITRO, COMPUTATIONAL, OTHER), **not** how curation
  was performed. Model-organism evidence must not be the sole support for a human
  phenotype.
- **Deep-research outputs are leads, not ground truth.** PMIDs, snippets, and ontology
  terms suggested by deep-research tools must be independently verified before commit.
- **Frequency qualifiers need their own evidence**: a phenotype `frequency:` band is a
  separate quantitative claim from the association; when in doubt, omit it. See
  [frequency-evidence-guidelines](../frequency-evidence-guidelines.md).

**Rationale.** The exact-quote-plus-validation pipeline is DisMech's primary defense
against AI hallucination and is core to the project's scientific credibility.

### Jev judgments prioritize recuration; they do not replace curation

**Decision.** The scheduled Jev audit sends public disease assertions and their
selected snippets to TypeSafe to assess claim/evidence agreement. MATCH,
MISMATCH and PARTIAL are advisory report labels, assessed per aspect and for the
whole claim. They never automatically change KB assertions, `supports` or
`directness`, or become benchmark curator labels.

**Rationale.** A model can identify likely snippet-selection problems at corpus
scale, while the decision to change a claim or its evidence remains a curation
task. This audit evaluates snippet support rather than source quality or the
claim's truth elsewhere. Missing evidence, API errors and incomplete runs remain
separate from model judgments.

**Storage and execution.** Corpus assessment history and the weekly workflow live
in the public `monarch-initiative/dismech-evals` repository. Dismech owns the
classifier and extraction code; `dismech-bench` owns curated benchmark cases and
benchmark results. Local corpus outputs in dismech are ignored build artifacts.
The evaluation repository stores each canonical input snapshot once, shared by
assessment records across configurations. It retains historical inputs, scores
and observed activity. A first corpus pass is large enough that committing it to
dismech would burden ordinary checkouts; compression does not resolve that boundary.
The evaluation workflow pins classifier and source revisions, then automatically
commits generated data to its own repository using its own token. It has no write
access to dismech or benchmark curation. See [the audit guide](../jev-evidence-audit.md).

### 6a. Superseded hypotheses are retained and marked, not deleted (2026-08-02)

**Decision.** When a disease-level mechanistic hypothesis has been overturned, it is
curated as a `mechanistic_hypotheses` entry with `status: DEPRECATED` — kept in the entry,
not removed from it — and the rendered page states explicitly that DisMech does **not**
assert it as the current mechanism.

- **Retain rather than delete.** An overturned model that is still circulating in reviews,
  textbooks or older diagnostic criteria is exactly the claim a reader arrives wanting to
  check. Deleting it leaves them with nothing to check against; recording it with a verdict
  and cited refutations is the more useful artifact.
- **Citation volume does not decide standing.** A deprecated hypothesis will often carry
  *more* supporting than refuting citations, because the supporting literature accumulated
  for decades before the refutation landed. Where evidence conflicts, DisMech follows the
  more recent and more direct evidence — a quantitative or orthogonal-method refutation
  outweighs any number of narrative citations asserting the older view.
- **Both sides get cited.** The hypothesis's own `evidence` list carries the founding
  supporting citations (`supports: SUPPORT`) alongside the refutations (`supports: REFUTE`),
  each with a verified snippet, so the assessment is auditable rather than editorial
  assertion. Renderers surface the SUPPORT/REFUTE/NO_EVIDENCE split as an evidence-balance row.
- **Disputed nodes are marked, not asserted.** A pathophysiology node that exists only to
  represent a deprecated model carries `mechanism_confidence: HYPOTHETICAL`, and its causal
  edges opt into the deprecated `hypothesis_groups` so the disputed chain stays separable
  from the live models. Hypothesis chips on nodes and edges carry the deprecated status.
- **No conformance on a disputed claim.** Do not add a `conforms_to` edge to a mechanism
  module on the strength of a hypothesis curated as DEPRECATED — that would assert as fact
  precisely what the assessment rejects.

**Rationale.** Mechanism knowledge bases fail readers in two opposite ways: by omitting
retired models (so a reader meeting the claim in the literature has no recourse), and by
listing them undifferentiated alongside live ones (so retired models keep accruing
authority). Recording the model *with* an explicit verdict and a visible evidence balance
avoids both. The worked example is the beta-amyloid hypothesis of sporadic inclusion body
myositis (`amyloid_beta_proteotoxicity` in `kb/disorders/Inclusion_Body_Myositis.yaml`),
whose literature is itself the documented subject of a citation-distortion analysis
(PMID:19622839) — the clearest available case of citation weight outrunning data. See
[the exploration report](../reports/ibm-amyloid-beta-hypothesis-2026-08-02.md).

### 6b. `supports` is direction only; directness is a separate axis (2026-08-29)

**Decision.** `EvidenceItemSupportEnum` is narrowed to `SUPPORT` / `REFUTE` /
`NO_EVIDENCE`, and an optional `directness` slot (`DIRECT` / `INDIRECT` / `UNKNOWN`) is
added alongside it. `PARTIAL` and `WRONG_STATEMENT` are retired. This is the partial
adoption of the SEPIO evidence model proposed in
[#7439](https://github.com/monarch-initiative/dismech/issues/7439).

**Rationale.** `supports` conflated several unrelated judgements. Reading the curators'
own `explanation` prose on the 11,620 `PARTIAL` items, the value was carrying at least
four: indirect support, an inverted model system, an item that supported one claim while
contradicting another, and plain irrelevance. `WRONG_STATEMENT` had a single use, which
recorded that an earlier version of an entry's text was inaccurate — provenance for a
`history/` record, not a direction of evidence.

**Directness rather than strength.** #7439 proposed SEPIO's direction/strength split.
We took direction/directness instead:

- **Strength is not judgeable from the record.** It needs study design, sample size and
  replication, none of which the evidence item holds. Directness needs the snippet and
  the claim, both of which are right there — so two curators who disagree about
  directness have a shared referent, and two who disagree about strength do not.
- **The measured churn argues against it.** `scripts/check_snippet_grading.py` counts one
  quoted sentence graded two ways in one file. Before this change: 8,285 divergences on
  `supports` against 715 on `evidence_source`. Strength would be worse than either, being
  a property of the evidence itself (so any divergence is a flat contradiction) *and* the
  most judgement-laden of the three.
- This is consistent with the §12 position that strength should be **derived** from a
  typed, snippet-anchored experiment model rather than authored as a grade.

**Migrated items are left unassessed.** All 11,620 `PARTIAL` items became `SUPPORT` with
`directness` **absent**, not backfilled to a default. Absent means nobody has assessed the
item, which is true of essentially the whole KB; defaulting would have manufactured 11,620
appraisals no curator made. The population is enumerated in
`docs/reports/data/partial-evidence-directness-worklist-2026-08-29.tsv`.

**Effect.** Retiring `PARTIAL` cut `supports` divergences from 8,285 to 353 — a 96%
reduction — which indicates most of that signal was the value's ambiguity rather than the
legitimate claim-relativity that justifies leaving `supports` ungated. Gating it is worth
revisiting.

**Not adopted:** SEPIO's `EvidenceLine` / `DataItem` / `Document` classes. An
`EvidenceItem` is already an evidence line holding one data item and one document, and
`linkml-reference-validator`'s `ELLIPSIS_INSERTION` support means a single `snippet`
already carries a discontinuous multi-span quote — which was most of what the nesting
bought. §5's export-layer-only rule for external models therefore stands: the SEPIO
alignment is expressed as `exact_mappings` on the dismech-native slots, and in
`sepio_export.py`. The known cost is that evidence *about* other evidence (a rebuttal of a
refutation, as in `glymphatic_dysfunction.yaml`) remains unrepresentable.

**Consequence for the exporter.** `NO_EVIDENCE` has no SEPIO direction — SEPIO's `neutral`
means the evidence bears on the claim without favouring a side, whereas `NO_EVIDENCE`
means it does not bear on the claim at all. The old mapping of `NO_EVIDENCE` to `NEUTRAL`
asserted something the curator did not and was removed; such lines now carry no
`direction_of_evidence_provided` and retain the raw value on `dismech_supports`.

### 6c. A dataset accession is a reference, cached one file per record (2026-08-27)

**Decision.** A `Dataset.accession` is verified by **fetching its repository record into
`references_cache/`**, the same mechanism that backs a PMID — not by a separate shared
verification cache. `geo:` is migrated; the remaining prefixes follow one at a time.

- `Dataset.accession` already declares `implements: linkml:authoritative_reference`. It
  was always a reference slot; `conf/reference_validator_config.yaml` merely lists the
  dataset prefixes under `skip_prefixes`.
- `just verify-datasets <file>` resolves a `geo:` accession through the reference fetcher,
  which writes `references_cache/GEO_<ID>.md` (GEO's own title and summary). **The cache
  file is the verification** — the fetcher writes one only after the repository returned a
  record — and it is committed with the `datasets:` block.
- All 919 `geo:` accessions in `kb/` were backfilled, so the check is offline in CI.
- **`geo` and `GEO` have been removed from `skip_prefixes`**, so the validator now checks
  GEO records like any other reference — the accession must resolve, a `GEO:`-cited
  snippet must be an exact quote from the cached summary, and `datasets[].title` must be
  the repository's own title (a title slot adjacent to a reference field is compared with
  the fetched record). **`datasets[].title` is the repository's title, copied exactly** —
  the curator's summary belongs in `description`, and the title keeps the repository's
  typos, for the same reason a snippet never corrects its source. Turning this on was a
  curation pass, not a config change: it required fixing 32 records — 30 titles that
  paraphrased or replaced GEO's own (of 951; now 951/951 match) and 2 evidence snippets,
  one a reordered paraphrase of a sentence that was in the cache all along
  (`GEO:GSE289185`) and one quoting GEO's uncached "overall design" field
  (`GEO:GSE316127`). KB-wide, 133,610 of 138,867 snippets verify with zero GEO failures.
- **`cache/dataset_accessions.json` is retired and deleted.** No script, module, test, workflow, or
  recipe reads or writes it, enforced by
  `test_no_automation_touches_the_frozen_dataset_cache`, which also checks Git's index
  for reintroduction on every CI run. The temporary freeze has ended. Old PRs must
  retain its deletion when resolving conflicts, without reading or merging its contents.

**Rationale — the storage shape, not the checking, was the defect.** The old cache was one
sorted JSON object rewritten *in full* on every run, including a run over a single
disorder file. So every curation PR that touched a `datasets:` block churned the same
1.8 MB file, and with 919 `geo:` keys sorted into one contiguous region, two PRs adding
neighbouring accessions landed inside each other's diff context and conflicted. It also
bought nothing that justified being committed: no CI job and no test read it, unlike
`references_cache/` and `cache/**/*.csv`, which are committed precisely because
validation determinism requires them. Its 1,800 entries were all status `OK` (the
negative-cache machinery held nothing), and its payload — a title — duplicated the
`datasets[].title` already in the entry. Per-record files are add-only, so two PRs adding
datasets touch disjoint paths.

**A `datasets/` folder was considered and rejected.** As a de-duplication layer it does
not pay: of 1,747 dataset records, 1,696 accessions are distinct and only **49 (2.9%)**
appear in more than one entry, maximum fan-out 3 — and every one of those is a pair of
sibling entries (`MED13`/`MED13L`, `Ehlers-Danlos`/`Hypermobile_EDS`,
`Schwannoma`/`Schwannomatosis`), which is a lump/split question rather than a storage one.
Inline `datasets:` records stay inline. A genuine *catalog* layer — access tier, file
manifests, checksums, local mirror paths for a lakehouse — is a different argument and
still open; if it is built, its home is the existing structured-source framework
(`src/dismech/structured_sources/` + `data/<source>/MANIFEST.yaml`), which is already
"one generated file per entity, checked into git", not a third mechanism.

**Consequence for evidence.** Bulk-generated dataset records carry no `evidence:` because
an evidence item needs an exact quote and there was nothing quotable. With the GEO summary
cached there now is, so a dataset record *may* carry evidence quoting it and citing
`GEO:<ID>` (worked example: `Acne_Vulgaris`). This does not license bulk evidence
generation; the §6 exact-quote rule is unchanged.

**Follow-ups.** (1) Give the remaining prefixes a fetcher, highest-volume first (`ega`
382, `massive` 120, `metabolomics_workbench` 81, `dbgap` 71), adding each to
`REFERENCE_CACHED_PREFIXES` and removing it from `skip_prefixes`; lrv ships a
`BIOPROJECT` source already, and its generic `json_api` source may cover others without
new code. Budget each migration as a backfill *plus* whatever the newly-enabled title and
snippet checks surface — it is a curation pass, not a config edit. (2) Delete the frozen
blob once open PRs have drained.


### `quote_role`: provenance of the finding, separate from provenance of the sentence

**Decision.** `EvidenceItem` carries an optional `quote_role`
(`PRIMARY_RESULT` / `BACKGROUND` / `REVIEW_SYNTHESIS`) recording **where in the cited
publication's own argument the quoted sentence sits**. Absent means unassessed and stays
legal; nothing gates on it.

**Why a fourth axis.** `reference` records which paper a quote came from. It does not
record whether that paper *produced* the finding or was repeating somebody else's, and
until this slot the model represented the two identically. The case that forced it
([#10262](https://github.com/monarch-initiative/dismech/issues/10262)) is a chick-embryo
study whose introduction states the human clinical picture, quoted for that human fact:

- `MODEL_ORGANISM` asserts a chick measured human perinatal mortality. False.
- `HUMAN_CLINICAL` asserts a study type the paper never ran. Also false.
- `OTHER`, which review pressure settles on, says nothing at all, and collapses this case
  together with the unrelated "quoted from a review" case.

`HUMAN_CLINICAL` + `BACKGROUND` is true, and queryable. The distinction is orthogonal to
all three existing axes and composes with each: `supports` is direction, `directness` is
inferential distance, `evidence_source` is study type.

**Why this passes the "derived, not authored" test** that
[the evidence model](evidence-model.md) sets for new appraisal slots. It is not an
appraisal: it is a fact about the cited document, and a partly *derivable* one. For a
reference whose cached body carries NLM structured-abstract section labels, the zone a
snippet sits in is a string containment; `just list-background-citations` reports that
derivation as a worklist. Derivable is not autofilled: the derivation covers a minority of
the corpus and a structured `BACKGROUND:` paragraph routinely closes with the authors' own
framing, so the report proposes and a curator decides, the same line `dismech-terms` draws
for ontology-term suggestions.

**Three values, not four, and no `UNKNOWN`.** `REVIEW_SYNTHESIS` is load-bearing rather
than decorative: it is what separates the two unrelated reasons an item ends up `OTHER`.
`UNKNOWN` is omitted because absent already means "nobody has assessed this";
`DirectnessEnum` carries both spellings and CLAUDE.md then has to instruct curators not to
use one of them.

**Mapped out, not modelled on.** Values carry CiTO mappings (`cito:citesAsEvidence`,
`cito:obtainsBackgroundFrom`, `cito:citesAsAuthority`), following the §4 static-enum ruling.
All three are `close_mappings`, not `exact_mappings`, because the two vocabularies describe
different ends of the same citation: a CiTO property types the *citing* entity's use of a
reference, while `quote_role` records where the sentence sits inside the *cited* document.
They correlate and they come apart. An item quoting an introduction sentence as support for
a KB claim is `citesAsEvidence` from the citing side while its `quote_role` is `BACKGROUND`,
which is the case the slot exists for, so an exact mapping would assert an equivalence that
fails precisely where it matters.

**Not decided here.** A quoted *aim* statement ("the aim of the present study was to…")
has no value in this enum; it is neither the paper's finding nor somebody else's fact.
`just list-background-citations` reports those separately rather than the enum growing a
value for them; see [#10262](https://github.com/monarch-initiative/dismech/issues/10262).
Whether `quote_role` should ever be gated, and whether the same treatment should reach a
full text's own section headings
([#9711](https://github.com/monarch-initiative/dismech/issues/9711)), are both open.

### 6d. Signed full-text excerpts (`signed_excerpts/`) are verified in `claimstore` and synced as fair-use bundles (2026-11-15)

**Decision.** When a cited publication's full text cannot be redistributed in
`references_cache/` (for example, a paywalled publisher PDF or an article whose public
fetch returns `abstract_only` or `unavailable`), brief fair-use excerpts may be verified
against the full-text PDF and extracted Markdown in the private
[`monarch-initiative/claimstore`](https://github.com/monarch-initiative/claimstore)
repository and synced into `signed_excerpts/<REF_ID>.yaml`.

- **Two-stage verification.** In `claimstore`, `linkml-reference-validator` (`>=0.6.0`)
  verifies that every excerpt is an exact substring (with `...` ellipsis support) of the
  full-text Markdown in `claimstore/references_cache/`, enforces fair-use length and
  fraction bounds (`max_excerpt_part_length: 250`, `max_excerpt_length: 450`,
  `max_total_chars_per_reference: 1500`, `max_reference_fraction: 0.05`), and checks the
  publication title; `linkml-term-validator` verifies all ontology entity annotations.
- **Exact-match fallback in `dismech`.** Both `linkml-reference-validator` (configured via
  `signed_excerpts_dir: signed_excerpts` in `conf/reference_validator_config.yaml` and
  `.linkml-reference-validator.yaml`) and `just count-verified-snippets`
  (`src/dismech/reference_snippet_audit.py`) accept a `kb/` snippet when it either
  substring-matches `references_cache/` **or** exact-matches (after whitespace
  normalization) a verified entry in `signed_excerpts/<REF_ID>.yaml`. Any local edit or
  paraphrase of a signed excerpt fails the exact-match check and falls through to normal
  `references_cache/` substring matching, failing validation.
- **Synced with `just sync-signed-excerpts`.** The recipe runs
  `linkml-reference-validator excerpts sync` against a local claimstore clone
  (`../claimstore` or `$CLAIMSTORE_DIR`), so only people with claimstore read access can
  run it; CI only validates the committed copy. The `signed_excerpts_sync` section of
  `conf/reference_validator_config.yaml` selects a bundle if an excerpt is tagged
  `target_repo: dismech:...` or its reference is cited anywhere under `kb/`, copies it
  byte-for-byte, and prunes bundles no longer selected. `--check` reports drift without
  writing.
- **Never hand-authored in `dismech`.** `signed_excerpts/*.yaml` files are synced from
  `claimstore` and are governed by the same no-hand-editing rule as `references_cache/*.md`.
  `tests/test_signed_excerpts.py` enforces provenance metadata (`reference_id`,
  `source_md_sha256`, `source_char_count`, and `source_pdf_sha256` for a bundle built from
  a PDF; a bundle built from publisher XML has no PDF to hash), per-excerpt `sha256` and
  `char_count` integrity, and fair-use bounds on every committed bundle, and `signed_excerpts/`
  is excluded from the routine curation PR scope allowlist in `.github/workflows/main.yaml`.


### 6e. Regulatory test guidelines are leads, not evidence (2026-11-16)

**Decision.** An OECD Test Guideline, and any comparable regulatory consensus
document, may not be cited in an evidence `reference:`. It is a lead, on the same
footing as AOP-Wiki: it points at a claim, and the claim is then sourced from the
primary literature. `OECDTG:` is deliberately absent from
`ALLOWED_REFERENCE_PREFIXES` in `tests/test_data.py`, as `AOP:` always has been.

**Why.** A Test Guideline describes what an assay measures in the **key-event**
terms of an Adverse Outcome Pathway. TG 442D is titled for the AOP key event on
keratinocyte activation, and its methods are defined as addressing KE2 of the skin
sensitisation AOP. A key event is not a dismech pathograph node. The two are
different objects at different granularity, written by different communities for
different purposes, and nothing in this repository records the correspondence
between any particular pair of them.

So an evidence item on a `modeled_mechanisms` link citing a guideline asserts that
correspondence silently, under a citation that does not make it. The guideline
says the assay reads KE2; the entry says the model recapitulates a named node; the
step between is the curator's, and a reader following the citation finds no trace
of it. That is a provenance skip, and it falls on exactly the claim a guideline is
least entitled to support.

EnviroMech already treats this step as something that must be written down rather
than assumed: a `KeyEventAggregation` record carries an explicit
`aggregation_relation`, a rationale, and any level mismatch between the key event
and the node it is mapped onto. A guideline citation in `evidence` is the same
step taken without any of that.

**What this does not say.** A guideline is still worth reading, caching and
recording. `references_cache/OECDTG_442D.md` and the committed paragraph index stay,
and `just fetch-reference OECDTG:442D` still works — they are how a curator reads
the guideline, and how `data/oecd_tg/*-methods.json` extraction is audited. What
changes is only that the cached text may not appear behind an evidence
`reference:`.

**Where guideline-only facts go.** Some facts have no primary source: a method's
Validated Reference Method standing, a guideline's own judgement that a result is
shown only indirectly, a construct description that differs from the originating
paper's. Record these in the record's `notes:`, attributed to the guideline and
marked as a lead. `notes:` is curator prose and carries no evidence claim, which is
the correct strength for a fact whose only source is a consensus document.

**Worked example.** `Contact_Dermatitis`, which carries the TG 442D methods. The
branch adding the last two of them (#18286) first cited `OECDTG:442D` in eleven
evidence items; under this decision all eleven were removed. Two re-sourced to
something stronger than the guideline — the marker-gene-to-response mapping behind
EpiSensA and Epi2SensA now cites `PMID:27965148`, which reports the P2X7-antagonist
and Nrf2-siRNA knockdowns that established it rather than asserting it — and the
rest moved to `notes:`.

### 6f. Every pathograph downstream edge requires its own evidence, enforced as a ratchet (2026-12-16)

**Decision.** A `pathophysiology[].downstream[]` entry (a `CausalEdge`) must carry
at least one edge-level `evidence` item of its own — not just the parent
node's description or node-level evidence. The rule applies going forward,
enforced by `scripts/check_causal_edge_evidence.py` (`just
check-causal-edge-evidence`), not by a schema cardinality constraint.

**Why a rule was needed.** A corpus-wide scan (dismech#21833, item 319) found
that 49.8% of 80,575 downstream edges cited nothing at all, across 3,246
entries (1,084 of them with not one cited edge), and the share was *rising* in
newer entries — 12% in 2025 H1 curation versus 54% in 2026 H2. A causal edge is
a specific mechanistic claim ("A causes B"), distinct from the claim that node
A or node B individually exists; leaving it uncited was becoming the default
rather than the exception.

**Why it is a ratchet and not a schema constraint.** LinkML can express "at
least one" on a multivalued slot with `minimum_cardinality: 1`, scoped to
`CausalEdge.evidence` alone with no effect on any other class reusing
`evidence` by name (`GenomicRegion.between_genes`, with
`minimum_cardinality: 2` / `maximum_cardinality: 2`, is the existing precedent
for a cardinality override scoped to one class). That part of the mechanism is
clean. What is not clean is that `linkml-validate` has no notion of a
grandfathered record: a hard cardinality minimum applies uniformly to every
record, old and new alike, so it would fail `just validate` on most existing
disorder files (half of all edges) and `just qc`'s whole-KB schema pass on
every PR regardless of what it touches — the exact failure mode CLAUDE.md's
"Retired Enum Values" note warns about for a schema narrowing applied with no
exemption path. Turning a 40,000-edge backlog into an instant, everywhere, hard
failure is not a rollout; it would only teach curators to work around the
gate.

So the rule is enforced the same way `check-causal-targets` enforces bare-name
target resolution: an ungated, whole-KB, offline ratchet. The pre-existing
backlog is grandfathered in `tests/causal_edge_evidence_baseline.txt`
(shrink-only, regenerated with `just update-causal-edge-evidence-baseline`,
never hand-edited); a downstream edge not already recorded there — including
every edge in a brand-new disorder file — fails the guard with no exemption.

**What this does not change.** The usual evidence-item rules — exact-quote
`snippet`, a real resolvable `reference`, `evidence_source` classifying the
cited study — are unchanged and unrelated; this only adds that a
`CausalEdge`'s `evidence` list may not be empty. It does not ask for bulk
backfilling of the legacy backlog: shrinking the baseline is ordinary curation
(adding a missing edge citation while wiring or reviewing an entry, as the
phenotype-wiring and series-curation work already in flight routinely does),
not a dedicated project. It also does not touch the Jev evidence-claim-mismatch
classifier, which is a separate quality layer assessing whether cited evidence
actually supports its claim — this decision is only about whether an edge
cites anything at all.

### 6g. Patient-organization sources may corroborate, never carry, a claim (2026-08-29)

**Decision (`@mellybelly`).** Published content from patient-advocacy and disease-foundation
organizations is a citable `url:` reference, subject to a corroboration rule. **User-generated
social-media content is not citable.** The pattern was worked out in
[#7674](https://github.com/monarch-initiative/dismech/pull/7674) (FSHD), which swept both an
advocacy organization and a public subreddit; the organization half is accepted and the
forum half is not. #7674 merged before this decision did, so the PR recording it
([#9654](https://github.com/monarch-initiative/dismech/pull/9654)) also removed the FSHD
entry's three Reddit citations and its two cached Reddit pages, and tagged its FSHD Society
references.

- **`PatientOrganization` is citable.** Published disease-education content from an advocacy
  organization or disease foundation — institutionally authored, publicly distributed, no
  personal data. It may corroborate a claim, and may supply the experiential phrasing a
  community actually uses, which is often what makes an under-reported manifestation findable
  at all.
- **Never sole support.** Every evidence block containing a `PatientOrganization` reference
  must also carry at least one non-community reference. Enforced in CI by
  `scripts/check_community_evidence.py`, which runs ungated and whole-KB — the matching
  pytest check (`check_community_sourced_evidence_is_not_sole_support`) runs inside the
  `kb_data` sweep and so is selected by path filters that a `kb/`-only curation PR never matches,
  which is the #9473 shape. The rule is otherwise invisible: the URL resolves and the
  snippet is a real quote from it, so LinkML, term and reference validation all pass.
- **Tag it.** The reference carries `tags: [PatientOrganization]` on its top-level
  `references:` entry, so the sourcing class is filterable, auditable, and — if this policy
  is ever narrowed — retractable by query rather than by re-reading every entry. Tagging is
  a curation step: no tool can infer it, because no cache marker distinguishes an advocacy
  page from any other fetched URL. The corroboration gate is therefore opt-in, and a
  reviewer should check the tag was applied.
- **Adjudicate, don't promote.** A community signal that literature corroborates becomes a
  normal curated entry; one it does not becomes a `discussions` entry recording an explicitly
  unvalidated lead. It does not become a phenotype on organizational assertion alone.
- **Social media is not citable, for now.** Public forums, subreddits, and social platforms
  may not be cited as references. `scripts/check_social_media_references.py` fails a
  reference on a known social-media host. This is **deferred, not settled** — the question
  may be revisited, and the enum has no `PatientCommunity` value until it is.
- **Closed groups are out of scope regardless.** Members disclosing health information in a
  private group have not consented to public aggregation, whatever the platform's technical
  accessibility. Where a community signal needs quantifying, a national patient registry is
  the consented substitute — in #7674 that substitution is what produced the head-pain and
  hearing-loss findings.

**Rationale.** Patient communities describe manifestations the primary clinical literature
under-represents: in FSHD, fatigue and pain rank at nearly the prevalence of the weakness
that defines the disease, and the mechanism graph explains neither. Refusing the source class
entirely means those manifestations stay invisible to the KB. Accepting it without constraint
means unreviewed assertion enters a knowledge base whose credibility rests on the exact-quote
pipeline. The corroboration rule takes the useful half — these sources are good at telling
you *where to look* — while keeping every curated claim standing on something citable.

The line falls between organizations and forums because they are not the same risk, and the
yield matched the risk. An advocacy organization's symptom page is institutional publishing
that happens not to be indexed in PubMed. A forum is individuals talking about their own
health: citing one means quoting a person who did not consent to being a source, and caching
it means carrying usernames and self-disclosed health status in git permanently. In #7674 the
organization produced seven of the eight community-sourced evidence items and the forum
produced one — for a claim already supported by GeneReviews.

## 7. Curation process & governance

**Decision.** DisMech is **agent-forward**: most curation is performed by AI agents,
initiated either by humans or by GitHub Actions.

- Humans **initiate** work; agents execute and may also author issue/PR comments.
- The default assumption is that issue/PR contents *and comments* are AI-generated; humans
  are **not** assumed to have verified every line their agent produced. Mark human-authored
  content explicitly if desired.
- **Human-in-the-loop is the PR review gate.** Every PR receives an automated
  review and must address its findings. Unresolved disagreements are escalated to a human
  maintainer.

See [`CONTRIBUTING.md`](https://github.com/monarch-initiative/dismech/blob/main/CONTRIBUTING.md)
and the workflow definitions in `.github/workflows/`.


## 8. Prevalence representation

**Decision.** Disease occurrence is modeled with **structured, separated slots** on the
`Prevalence` class rather than the single overloaded `percentage` field that preceded
them. The strategy mirrors how phenotype frequency is banded (`FrequencyEnum`), but at
population scale and without discarding the underlying number.

`Prevalence` now carries:

- **`population`** — cohort / geography only (e.g. "Worldwide", "Ashkenazi Jewish
  population"). Measure-type qualifiers that used to be jammed in here (e.g. "(Orphanet
  point prevalence)") belong in `measure_type`.
- **`measure_type`** (`PrevalenceMeasureEnum`) — which epidemiological measure the record
  reports: `POINT_PREVALENCE`, `BIRTH_PREVALENCE`, `LIFETIME_PREVALENCE`,
  `PERIOD_PREVALENCE`, `ANNUAL_INCIDENCE`, `CARRIER_FREQUENCY`, `CASES_IN_LITERATURE`,
  `UNKNOWN`. This prevents a point prevalence from being silently compared with an
  incidence rate or a literature head-count.
- **`prevalence_class`** (`PrevalenceClassEnum`) — the coarse, always-fillable, queryable
  band. Numeric tiers are the **Orphanet prevalence classes** (`>1/1,000`, `1-5/10,000`,
  `1-9/100,000`, `1-9/1,000,000`, `<1/1,000,000`, `Not yet documented`), so records that
  quote Orphanet (and the `ORPHA:` structured source) map directly; qualitative tiers
  (`COMMON`, `RARE`, `ULTRA_RARE`, `UNKNOWN`) cover prose-only records with no numeric
  estimate. This is the population-rate analog of phenotype `FrequencyEnum`.
- **`rate_per_100000`** (+ **`rate_low`** / **`rate_high`** for ranges) — one normalized,
  machine-comparable number in cases per 100,000. Every source notation (`%`,
  `per 100,000`, `per million`, `1 in N`, Orphanet `N / M`) converts losslessly into it.
- **`notes`** retains the verbatim source phrasing; **`evidence`** is unchanged.
- **`percentage`** is **deprecated** (kept read-only during transition). It was an `Any`
  (float | int | string) field that, across the KB, conflated measure type, rate, unit,
  uncertainty, and a qualitative fallback in ~six mutually incompatible notations
  (audited: of 834 records, only ~5% were an actual percentage; ~18% were unit-ambiguous
  bare numbers, ~18% qualitative prose, the rest split across `per N` / `1 in N` /
  Orphanet bands / explicit `%`). Do not populate `percentage` on new records.

**Migration.** `scripts/migrate_prevalence.py` performs a non-destructive,
idempotent backfill: it parses the deterministic notations into the structured slots and
**leaves genuinely ambiguous records (bare unit-less numbers, free-text head-counts)
unconverted**, listing them for manual resolution in
`research/prevalence_migration_report.md`. Measure type is inferred only from the
`percentage` value and `population` label, never from prose `notes` (which routinely
mention "newborn screening" / "carrier frequency" / "incidence" as background and would
otherwise mislabel ordinary point-prevalence records); auto-defaulted measure types are
flagged for verification in the same report.

**Rationale.** One field cannot be both honest about imprecision and machine-queryable.
Splitting the measure out, banding coarsely (Orphanet-aligned), and keeping one normalized
rate gives a value that is always fillable (the band), precise when the source supports it
(the rate), and never conflates incompatible epidemiological measures. Because prevalence
is not yet rendered on disorder pages, the remodel carries no display-breakage risk.


**Amendment (2026-09): prevalence vs. incidence — what a band means.** The
`measure_type` discriminator above was necessary but not sufficient. Nothing below it
respected the distinction it drew: `rate_per_100000` carried no dimension (a point
prevalence of `5.0` is a dimensionless proportion; an annual incidence of `5.0` is
5 per 100,000 *per year*), `_band_from_rate()` assigned Orphanet **prevalence** classes
purely as a function of the number, and no test or QC plugin read `measure_type` at all.
The KB drifted accordingly — 118 of 140 `ANNUAL_INCIDENCE` and 41 of 45
`CARRIER_FREQUENCY` records carry numeric prevalence bands (issue #8431).

*Counts in this amendment are a snapshot taken on the branch that landed it
(`c5496675ec`, 2026-09-04), over `kb/disorders/`, `kb/comorbidities/`, and
`kb/modules/`. This repository merges fast enough that they drift within days —
they are recorded to show the scale of the problem the decision addresses, not
as figures to re-derive against a later tree. The audit is reproducible: walk
each `prevalence:` record and cross-tabulate `measure_type` against
`prevalence_class`.*

**Decision.** A `prevalence_class` band reports **magnitude only**; `measure_type`
supplies the semantics. `BAND_1_9_PER_100000` means "1-9 per 100,000 of whatever this
record measures" — people with the disease, new cases per year, or carriers — and is
meaningless read alone. Consumers **must** read `measure_type` alongside the band, and
should prefer the new `rate_denominator` slot (`RateDenominatorEnum`: `POPULATION`,
`LIVE_BIRTHS`, `PERSON_YEARS`, `POPULATION_PER_YEAR`) where present, which pins the
dimension explicitly instead of leaving it implied.

`ANNUAL_INCIDENCE` deliberately has **no** implied fallback. A published "annual incidence
per 100,000" is usually computed against a mid-year population, while person-year
denominators are standard in cohort studies, and the two are interchangeable only when the
population is stable. Neither is right often enough to assume, and assuming would assert a
dimension for all 138 existing incidence records, none of which were migrated with
denominator information. An unstated default costs a consumer one branch; a usually-wrong
default costs it correctness.

The qualitative tiers are the exception: `COMMON`, `RARE`, and `ULTRA_RARE` are each
defined by a *prevalence* threshold and each presuppose that the source gave no numeric
estimate. They are therefore invalid on the two measures that are definitely not
prevalence — `ANNUAL_INCIDENCE` and `CARRIER_FREQUENCY` — and should not sit alongside a
populated `rate_per_100000`. They remain correct on the prevalence measures, on
`CASES_IN_LITERATURE`, and on `UNKNOWN`, which is the ordinary prose-only case: a source
that says only "rare" without naming its measure. Scoping the rule this way matters — 82
of the 90 records pairing a qualitative tier with a non-prevalence measure are `UNKNOWN`
and legitimate; only 8 (all `ANNUAL_INCIDENCE`) are errors.

**Rationale for this reading over the alternative.** The alternative — treating bands as
strictly prevalence-typed and stripping them from incidence and carrier records — would
have required rewriting 159 KB records against a queue of 100+ open curation PRs, and
would have *lost* information: the only landing place for those records is a qualitative
tier, which is both less precise and itself prevalence-semantic, so the category error
would survive in a less detectable form. Worked counterexample:
`2-Methylbutyryl-CoA_Dehydrogenase_Deficiency` records a 21.8% Hmong carrier frequency
alongside a 1-in-227,571 Zhejiang birth prevalence; demoting the carrier record's band to
its nearest tier (`COMMON`) would make one file assert both that the disease is common and
that it is 1-9 per million.

The magnitude reading costs one thing: a band is no longer self-describing. There is
exactly **one** consumer to hold to that rule — `src/dismech/templates/disorder.html.j2`,
which has rendered `measure_type`, `rate_per_100000`, and `prevalence_class` on every
disorder page since "Render nine curated sections that no page showed" (#9510). It did not
honour the rule: it printed `1.2 per 100,000` for an annual incidence with no time
dimension, and mapped a band to a standalone self-describing label, so a carrier-frequency
record showed a tag reading "1–9 per 100,000" that a reader would take as disease
prevalence. This decision fixes that template alongside the schema — the band label is now
qualified by `measure_type` ("per year", "(carriers)") and `rate_denominator` is rendered
rather than silently dropped.

(An earlier draft of this amendment asserted the fields had *no* consumer. That was a
stale-base error: the grep behind it predated #9510 by ~1,100 commits. Recorded here
because the false premise was load-bearing for the decision, and the corrected fact —
one existing consumer, already mis-rendering — argues *more* strongly against a
157-record rewrite, not less.)

#7520 (render structured epidemiology on disorder pages) remains open and covers the
broader epidemiology sections; the prevalence part shipped ahead of it.

**Accepted debt.** The slot is still named `prevalence_class` and the class is still
`Prevalence`, so the names remain prevalence-flavored while the semantics are now
occurrence-general. Renaming would touch every KB record carrying a prevalence block and
was judged not worth the churn; the enum documentation carries the meaning instead.

**Deferred to follow-ups.** (a) A QC check gating qualitative tiers to prevalence-shaped
measure types, landing alongside the band-vs-rate check proposed in #7005 — **23**
records to fix, not 8. The rule has two halves and only the first was counted initially:
8 records carry a qualitative tier on `ANNUAL_INCIDENCE`/`CARRIER_FREQUENCY`, and 20 carry
one alongside a populated numeric estimate (counting `rate_low`/`rate_high`, not just
`rate_per_100000`), overlapping in 5 (22 distinct files — `Specific_Antibody_Deficiency`
carries two such records). Five of the 18 are a distinct pre-existing data bug
— `rate_per_100000: 0.0` on `CASES_IN_LITERATURE` records, where zero is not a rate. (b) Backfilling the 286 records that set no `measure_type` (a further 218 are
`UNKNOWN`), after which the slot can become required. (c) Whether `CARRIER_FREQUENCY`
belongs on `Prevalence` at all — it is a genotype frequency among unaffected people, and
`GeneCaseFraction` is structurally closer; moving it would remove 41 of the flagged
records from this class entirely.
(d) `SCREEN_POSITIVE_RATE` is still missing from `PrevalenceMeasureEnum` (#7003), the same
modeling gap one level up.

**Per-gene case fractions (the genetic-spectrum analog).** For a genetically
heterogeneous disease, "what share of cases does each gene explain?" is a *different axis*
from population occurrence — it is cohort/ancestry-dependent (e.g. BBS1 dominates European
Bardet-Biedl cohorts, BBS10 others) and needs its own population + evidence per estimate.
It was previously handled only by the overloaded free-text `Genetic.frequency` field
(qualitative prose such as "one of the most prevalent BBS genes") with the actual numbers
trapped inside evidence `snippet:` text. It now has a structured home: `Genetic.case_fractions`
(multivalued `GeneCaseFraction`), mirroring the Prevalence remodel — `population` (cohort)
+ `case_fraction_percent` (with `case_fraction_low`/`case_fraction_high` and optional
`cohort_size`) + `evidence` + `notes`, while `frequency` is retained as the coarse,
always-fillable qualitative band. This keeps the relative genetic spectrum distinct from
population occurrence (`Prevalence`) and from population allele frequency. Worked example:
`Bardet-Biedl_Syndrome` carries per-cohort case fractions across five genes — BBS1
(24.6% German / 27% metabolic / 7% Indian), BBS10 (32.8% / 30% / 10%), and the minor
genes ARL6/BBS3 (14%), MKKS/BBS6 (10%), and BBS9 (10%) in an Indian cohort — making the
ancestry-dependence of the genetic spectrum explicit (BBS1 falls from ~25% in Europeans
to 7% in the Indian cohort).


## 9. Imaging & detection modality representation

**Decision.** In-vivo imaging findings are modeled with a **dedicated, ontology-bound
`ImagingFinding` class** on the `Disease` entry (slot `imaging_findings`), the macroscopic
/ in-vivo counterpart of `HistopathologyFinding`. The **modality** (the test) and the
**finding** (what is seen) are represented separately, because they answer different
questions and bind to different vocabularies:

- **`modality`** (`ImagingModalityEnum`) — a small closed set (MRI, functional MRI, CT,
  micro-CT, PET, SPECT, ultrasound, X-ray, mammography, angiography, OCT, other), with
  `meaning:` values bound to the **NCI Thesaurus Diagnostic Imaging branch** where NCIT
  has a term for the modality (e.g. `NCIT:C16809` Magnetic Resonance Imaging,
  `NCIT:C17204` Computed Tomography, `NCIT:C17007` PET). `MICRO_CT` and `OTHER` carry
  no meaning: NCIT has no micro-CT term, and the value is scoped to *in-vivo*
  micrometer-resolution CT so it stays inside this decision's boundary; ex vivo
  micro-CT of fixed specimens (diceCT embryo morphometry) is a model readout, recorded
  on an `ExperimentalReadout` with an `IMAGING` dataset, not an `ImagingFinding`.
- **`imaging_finding_term`** (`ImagingFindingDescriptor`) — the imaging appearance, bound
  via `ImagingFindingTerm` to the **NCIT Imaging Finding branch** (`NCIT:C176708` /
  `NCIT:C199145`) and/or the **HP Phenotypic-abnormality branch** (`HP:0000118`), since
  most radiologic observations coincide with a described phenotype (white-matter lesions,
  atrophy, hyperintensity). The term binding is **RECOMMENDED, not REQUIRED**: many
  specific radiologic appearances (e.g. "gadolinium-enhancing lesion") lack a dedicated
  NCIT/HP term and are carried on `preferred_term` alone rather than being forced onto an
  ill-fitting code or fabricated.
- **Body site** reuses the existing `located_in` (UBERON) slot, plus `laterality` and
  `spatial_extent` (focal/multifocal/diffuse), because imaging is inherently spatial. An
  optional `phenotype_term` cross-links the finding to the HP phenotype it also maps to.

**In scope.** Imaging *findings* that are mechanistically- or diagnostically-meaningful
readouts — a lesion, an atrophy pattern, a contrast-enhancement behavior that reflects the
underlying pathophysiology or defines a diagnostic criterion (`diagnostic: true`).

**Out of scope.** Acquisition/protocol parameters, per-patient reads, and radiology
decision support — consistent with §1 (DisMech is not a diagnostic decision-support tool).
`ImagingFinding` is the in-vivo/macroscopic sibling of `HistopathologyFinding` (biopsy/
microscopy) and is distinct from the generic free-text `diagnosis` slot (which records that
a test was ordered / its presence-absence result) and from the molecular `Biomarker*` /
`Biochemical` machinery (lab analytes, unchanged).

**Rationale.** Before this decision, imaging leaked into four places — free-text
`diagnosis` entries (e.g. `"MRI with Gadolinium Contrast"`), free-text `imaging_requirements`
in criteria sets, HP `phenotypes` / UBERON anatomy, and `notes`/`evidence` prose — none of
it queryable by modality or finding. Splitting modality from finding makes "which diseases
show white-matter T2 lesions on MRI?" answerable while keeping the anti-hallucination
guarantee (every attached term must be a real NCIT/HP/UBERON term with a matching label).

**Ontology choice.** RadLex is the natural radiology vocabulary but is **not hosted on EBI
OLS4** (it lives on BioPortal, which needs the `bioportal:` adapter + an API key), so it is
not wired into `conf/oak_config.yaml` today. The grounding therefore uses **NCIT (already
OLS-served) + HP**, which covers modality cleanly and findings adequately; a future
tightening to RadLex-grade finding granularity is a deferred follow-up (see §12). Because
the finding binding is RECOMMENDED, the ontology gap does not block curation.

**Worked example.** `Multiple_Sclerosis` carries two `imaging_findings`: multifocal
periventricular white-matter lesions on MRI (bound to `HP:0007052`, `located_in`
`UBERON:0003544` brain white matter, `spatial_extent: MULTIFOCAL`, `diagnostic: true`) and
a gadolinium-enhancing lesion (modality MRI, `preferred_term`-only — the RECOMMENDED-no-code
case).

## 10. Electrophysiologic findings: phenotype post-composition, *not* a finding class

**Decision.** In-vivo electrophysiologic findings (EEG, and by extension EMG/EKG) are
modeled as **ordinary `phenotypes` post-composed with an optional `electrophysiology:`
sidecar** (`ElectrophysiologyContext`), **not** as a dedicated `ElectrophysiologyFinding`
class. This is a deliberate, principled *asymmetry* with imaging (§9), and it turns on a
single test:

> **If the finding term already lives in the phenotype ontology, it belongs in `phenotypes`
> and needs no separate class. If it doesn't, it needs one.**

Imaging findings bind to the **NCIT Imaging Finding** branch and histopathology to **NCIT
morphology** — vocabularies *outside* HP — so `ImagingFinding` / `HistopathologyFinding`
exist to give those terms a home, and their **modality** axis (MRI vs CT vs PET) is a real,
queryable dimension with its own NCIT branch. **Electrophysiologic findings are different on
both counts**: the terms *are* HP phenotypes (the EEG subtree `HP:0002353`, EMG `HP:0003457`,
EKG `HP:0003115` all descend from `HP:0000118`), so they are already correctly typed as
phenotypes; and the "modality" is near-degenerate (almost always EEG, and implied by the
term itself). Both pillars that justified a dedicated imaging class collapse for EEG, so a
sibling class would only *re-home* terms that were already phenotypes and bolt on a
low-value modality axis.

**The sidecar.** A phenotype whose `phenotype_term` is an EEG/EMG/EKG finding may carry an
optional `electrophysiology:` block (`ElectrophysiologyContext`) with exactly the axes a
flat HP term cannot express:

- **`electrophysiology_modality`** (`ElectrophysiologyModalityEnum`; EEG, video-EEG, ECG,
  EMG, NCS, evoked potential, PSG, MEG) — `meaning:` bound to the NCI Thesaurus
  diagnostic-procedure branch (`NCIT:C38054` EEG, `NCIT:C38053` ECG, `NCIT:C38056` EMG).
- **`ictal_state`** (`IctalStateEnum`: ICTAL / INTERICTAL / POSTICTAL).
- **`recording_state`** (`EEGRecordingStateEnum`: awake / asleep / drowsy / sleep-deprived /
  photic-stimulation / hyperventilation).

This is the same post-composition move dismech already uses for `temporality`,
`clinical_course`, `severity`, and `onset` on descriptors — the EEG-specific qualifiers just
travel in a named sidecar so they don't pollute the generic `PhenotypeDescriptor`.
Localization/laterality/extent reuse the descriptor slots already on `phenotype_term`; the
HP term (e.g. "EEG with focal epileptiform discharges") usually already carries them.

**Preclinical / no-HP-term findings** stay phenotypes too — a `preferred_term`-only
phenotype (no bound `term:`) carrying the sidecar, e.g. an animal-model *electrographic
seizure* (no HP term exists), tagged `evidence_source: MODEL_ORGANISM`. This keeps ictal
model-organism EEG alongside the interictal human findings instead of stranding it in prose.

**Rationale / history.** An `ElectrophysiologyFinding` sibling class was first built by
analogy to §9, then **reverted** once the analogy was checked and found not to hold (EEG
terms are HP phenotypes; imaging terms are not). Recording the reversal here so the register
reflects the corrected reasoning, not the false symmetry.

**Category is already HP-derived — the sidecar does not touch it.** The disorder-page
renderer does *not* group phenotypes by the free-text `phenotypes.category` string; it
derives the broad category from the **`phenotype_term`'s HPO ancestry**, walking
`rdfs:subClassOf` to the 22 top-level children of `HP:0000118` (`HpoCategoryProvider` /
`HPO_TOP_LEVEL_CATEGORIES`, already codified as the `PhenotypeCategoryEnum` in
`schema/classifications/phenotype_category.yaml`). EEG findings roll up to **Nervous
System** (`HP:0000707`), so that is the correct `category` value — *not* a novel
"Electrophysiologic" bucket. **The EEG-ness is carried entirely by the `electrophysiology:`
sidecar, not by the category**, which is exactly why the sidecar exists: it adds the
electrophysiologic axes without disturbing the organ-system categorization.

**No category constraint is wanted here.** A rule of the form *category = X ⇒ `phenotype_term`
under X* would be **circular** — the category is *derived from* the term's HP ancestry, so it
has no independent content to check — and the 22 top-level categories are too coarse to pick
out "EEG finding" anyway (EEG rolls up to the whole Nervous System). The sidecar is an
optional post-composition qualifier exactly like `temporality` / `clinical_course` /
`severity` / `onset`, **none of which are category-gated or rule-enforced**; this one follows
the same convention-over-constraint pattern. The only guardrail that would even type-check is
"sidecar present ⇒ term under `HP:0002353`/`0003457`/`0003115` *or* term-less (the preclinical
`preferred_term`-only case)", and that is at most an advisory lint, not a schema rule.

**Deferred (see §12).** Independently of EEG, the `PhenotypeCategoryEnum` already exists but
is not yet wired to the `phenotypes.category` slot (still `range: string`); binding it, or
deprecating the hand-entered field in favour of the HP-derived value, is a separate cleanup.

**Worked example.** `Dravet_syndrome` carries five EEG phenotypes (`category: Nervous
System`) — the four interictal human patterns (multifocal / focal / generalized epileptiform
discharges and interictal epileptiform activity, HP-bound, sidecar `ictal_state:
INTERICTAL`), plus one preclinical `preferred_term`-only phenotype — ictal electrographic
seizures in the Scn1a+/- mouse model (sidecar `electrophysiology_modality: EEG`,
`ictal_state: ICTAL`, `evidence_source: MODEL_ORGANISM`).

**Linking investigation-readout phenotypes into the pathograph (`reports_on`).** Many HP
terms are *investigation results* rather than states of the organism — an *abnormal
electroretinogram* (`HP:0000512`), an abnormal EEG, an *elevated circulating creatine kinase
concentration*. They are legitimately HP phenotypes and stay in `phenotypes` (per the test
above), but functionally they are **readouts of** an underlying mechanism, not causal
participants in disease progression. As a result they tend to float as disconnected nodes in
the pathograph: nothing lists them as a `downstream` target and they carry no `sequelae`. The
tempting fix — adding a `downstream` edge `mechanism → Abnormal ERG` — is **wrong**, because a
`downstream`/`causes` edge asserts causal disease progression, whereas the test merely
*measures* the mechanism.

**Decision.** A phenotype may carry a `reports_on:` list (`PhenotypeReadout`) linking it to
the pathograph node whose underlying state it measures or reflects, exactly mirroring the
`Biochemical.readouts` (`BiomarkerReadout`) mechanism already used for molecular biomarkers.
It reuses the same `BiomarkerReadoutRelationshipEnum` (`READOUT_OF` / `CORRELATES_WITH` /
`PREDICTS` / `PHARMACODYNAMIC_MARKER_OF`), direction, and endpoint-context vocabularies, and
renders as the **same dashed observational edge** (`mechanism -.-> readout`, `graph.py`
`predicate: readout`) — *not* a solid causal arrow. `PhenotypeReadout` is deliberately the
**lean** counterpart of `BiomarkerReadout`: it omits the surrogate-endpoint/regulatory slots
(`regulatory_endpoint_refs` and the FDA source-table bridge) that belong only to molecular
biomarker readouts. This keeps the term where HPO places it (`phenotypes`), preserves the
"reports-on ≠ caused-by" distinction the schema already encodes for biomarkers, and makes the
otherwise-orphan test-result phenotype a first-class, evidenced pathograph edge.

**Worked example.** `Bardet-Biedl_Syndrome`'s *Abnormal electroretinogram* phenotype now
`reports_on` the *Photoreceptor outer-segment transport defect* pathophysiology node
(`relationship: READOUT_OF`, `direction: NEGATIVE`, `endpoint_context: DIAGNOSTIC`),
replacing the previous — semantically incorrect — `downstream` causal edge from the
mechanism to the ERG. The ~200 `Elevated/Decreased circulating … concentration` lab-readout
phenotypes are candidate backfills (tracked in §12).

## 11. Reader-facing disclaimers (AI curation & not medical advice)

**Decision.** Every reader-facing DisMech page carries a **disclaimer bar** stating two
things: that the resource is AI-curated and AI-maintained, and that it is not medical advice.
A single canonical long-form statement lives in [`docs/disclaimer.md`](../disclaimer.md); the
bar links to it. The bar is shown by default on every page and may be dismissed **for the
browsing session only** — see the "Dismissible for the browsing session" design point below
for the scope and its rationale. *(This paragraph originally read "persistent,
non-dismissible"; revised by
[#7421](https://github.com/monarch-initiative/dismech/issues/7421).)*

**Why page-level rather than documentation-level.** §7 already records that DisMech is
agent-forward, and §6 records the evidence policy — but both are *contributor-facing process
documentation*. The common way a reader encounters DisMech is by landing on a single
disorder page from a search engine or an external link, never seeing the project
documentation at all. Provenance and fitness-for-use therefore have to travel with the page.

**Where it is implemented.**

| Surface | Mechanism |
|---|---|
| Generated KB pages (disorder, module, grouping, comorbidity, classification, project, research, and their index pages) | `src/dismech/templates/_disclaimer.html.j2` + `_disclaimer.css.j2`, `{% include %}`-ed into every full-page template (the same partial pattern already used for `_palette.css.j2`) |
| Hand-maintained site pages (`index.html`, `app/`, `details/`) | The same markup inlined, kept in step with the partial |
| MkDocs documentation site (`elements/`) | `copyright:` footer in `mkdocs.yml`, plus admonitions on `docs/index.md` and `docs/about.md` |
| Repository | Disclaimer section at the top of `README.md` |

**Design points.**

- **Dismissible for the browsing session.** *(Revised by
  [#7421](https://github.com/monarch-initiative/dismech/issues/7421); this decision originally
  read "Not dismissible".)* The bar carries a close button, and the closed state is recorded
  under the `dismech-disclaimer-dismissed` **sessionStorage** key. sessionStorage is scoped to
  a single tab and cleared when that tab closes, so moving between DisMech pages in the same
  tab keeps the bar dismissed, while a fresh tab or a later visit shows it again.

    **Deliberately not localStorage.** Permanent dismissal would let a reader silence the
    statement once and never see it again. Session scope keeps the escape hatch — the bar is a
    banner, and a reader working through twenty disorder pages should not have to see it twenty
    times — without turning "I have read this" into "never tell me again". A test asserts the
    localStorage API is not used *by the disclaimer script* on any surface, so this cannot
    regress by accident. Deliberately scoped to that script rather than to whole files:
    `disorder.html.j2` legitimately uses localStorage elsewhere, for its Q&A answer cache.

    One consequence worth knowing: sessionStorage follows the *tab*, not the page load. A
    reader who dismisses the bar and then types a DisMech URL into that same tab will not see
    it again; it takes a new tab (or a later visit) to bring it back.

    Mechanics worth keeping: the control is a real focusable `<button>` with an accessible
    label and tooltip, not the click-anywhere `.notice-banner` behaviour, which would fight the
    link inside the bar. It is CSS-hidden by default and revealed by the script, so a reader
    without JavaScript is never shown a control that cannot work. The script is inline and
    synchronous directly after the bar, so an already-dismissed bar is hidden before first
    paint instead of flashing. Every `sessionStorage` access is inside a `try`, because the
    property getter itself throws when storage is blocked; the bar then simply stays visible.
    Dismissing moves focus to the page's `main`/`h1` rather than letting it fall back to
    `<body>`, so a keyboard reader keeps their place.

    Layout: the bar is a flex row and the button sits **in flow**, so it cannot overlap the
    text however the bar wraps. The button carries a 28px right margin to clear the
    [Hypothes.is](https://web.hypothes.is/) sidebar, which mounts a toolbar over the right edge
    of every page that embeds the annotation client (`disorder.html.j2`, `module.html.j2`) and
    swallows clicks there. This is not cosmetic: measured in headless Chromium, a button at
    `right: 8px` is unclickable on disorder pages at both 1280px and 375px wide. The clearance
    is therefore **not** dropped on narrow viewports.

- **A dismissed page still carries the statement.** Because the bar can be closed, generated
  disorder and module pages also carry `_disclaimer_footer.html.j2` — a one-line,
  non-dismissible disclaimer in the page footer, worded to match the MkDocs `copyright:`
  footer. Without it, the reader §11 exists for (one disorder page, arrived from a search
  engine) could dismiss the bar and be left on a page with no disclaimer at all: the MkDocs
  `copyright:` footer renders only on `docs/` pages, and `render.py` pages have their own
  footer. **Known gap:** disorder and module are the only full-page templates with a
  `<footer>`, so grouping, comorbidity, classification, project and research pages have no
  footer line; on those, a dismissed bar does leave the page bare until the session ends.
- **Distinct from `.notice-banner`.** The pre-existing `.notice-banner` (pre-alpha content
  warning) is also dismissible, but only for the page view — it just removes itself and
  returns on the next page. The disclaimer is styled neutral grey rather than amber, and holds
  its dismissal for the session, precisely so the two read as different things when they
  appear together.
- **Top of page, not footer.** A reader who leaves after the first screen must still have
  seen it. (The footer line above is an *addition* for the dismissed case, not a relocation.)
- **One canonical wording.** `docs/disclaimer.md` is the source of truth; the banner is its
  summary. `tests/test_disclaimers.py` gates that every full-page template and every
  hand-maintained site page still carries the disclaimer, so a new template cannot silently
  ship without one — and, since #7421, that each of them also carries the dismiss control, the
  shared sessionStorage key (and *not* the localStorage API), and the `[hidden]` rule that
  makes dismissal actually hide the bar (`display: flex` on the bar outranks the user-agent
  rule for the `hidden` attribute).

**Scope.** Internal/derived QC surfaces are excluded — they present curation-completeness
metrics, not disease claims: `dashboard/` (generated by `just gen-dashboard`) and
`frontpage-candidates/` (a design-candidate gallery). `pages/nih-topics/index.html` is
*included* despite being a coverage report, because it sits under `pages/` alongside the
disease surfaces and links out to disease and project pages; it is generated from an inline
template string in `scripts/gen_nih_topics_summary.py` rather than from
`src/dismech/templates/`, so it is covered by its own test rather than by the template glob.

**Origin.** [#7182](https://github.com/monarch-initiative/dismech/issues/7182). Revised by
[#7421](https://github.com/monarch-initiative/dismech/issues/7421) (dismissible for the
browsing session, plus the non-dismissible footer line).

## 12. Gaps

This section details decisions we have **not yet made or formalized**.

| Area | Status | Tracking |
|---|---|---|
| Exposure → disease relations (`disease_effect` / `causal_role`) | **PROPOSED, not ratified.** An `environmental[]` entry can say an exposure acts on a *mechanism node* (`influences_mechanisms`), but nothing states how it acts on the *disease*. The only slot for that is free-text `effect:`, used on 285 entries across 118 files — of which ~64 carry enum-shaped values (`HARMFUL` 28, `TRIGGERS` 20, `RISK_FACTOR` 7, `CAUSATIVE` 5, `EXACERBATES` 4) written into a string because no vocabulary exists at this scope. The KGX exporter already emits the exposure→disease edge and infers its predicate by requiring unanimity across mechanism links, then regex-matching four phrasings of the prose (`kgx_export.py:_exposure_predicate`); its docstring records the unanimity rule as a workaround for one exposure protecting against a mechanism while driving another. Proposal: two scalar slots on `Environmental` — `disease_effect` (direction, reusing `EnvironmentalEffectEnum` with scope-neutral value descriptions) and `causal_role` (strength, a new `EnvironmentalCausalRoleEnum`) — supported by the entry's existing `evidence:` block, which already holds the disease-level claim. Would home the ~22 exposures #10359 could not place, and let KGX read one declared field. **Open:** whether `causal_role` is its own axis or folds into `disease_effect`; whether the `NECESSARY`/`SUFFICIENT`/`COMPONENT_CAUSE` framing is heavier than the KB needs; and how to migrate `HARMFUL` (a valence, not a direction) and `CAUSATIVE` (which collapses both axes). Settle the vocabulary before populating at scale — narrowing an enum later is the merge-shaped failure of #10061. | [#11112](https://github.com/monarch-initiative/dismech/issues/11112) · draft schema in PR |
| Experiment-grounded evidence (`experiment.design` / `inference.role`) | Design exploration, **not yet a schema change.** The `EvidenceItem` model is a validated citation-pointer (real reference + exact snippet + validator = citation integrity) with a thin appraisal layer — `supports` is polarity, `evidence_source` is a coarse organism bucket, and neither records *what experiment* produced a claim or *how* the mechanistic edge was inferred from it. Proposal: an optional `experiment{design, system, perturbation, readout, result, inference}` block plus two small closed enums — `experiment.design` (*how it was shown*) and `inference.role` (*necessity / sufficiency / rescue / direct-physical / therapeutic-rescue*, what the result licenses about the edge), mutually constraining so strength is *derived, not authored* and `experiment.result.snippet` stays substring-validated. Bespoke enum preferred over ECO (which types entity→term annotations, not causal-graph assertions); SEPIO reserved for the export layer. Worked on the FH PCSK9 sub-graph. | [The Evidence Model](evidence-model.md) · [FH worked example](../reports/fh-experiment-grounded-evidence-2026-07-30.md) |
| Social media as a citable source | **DEFERRED (2026-08-29).** §6g accepts patient-organization content and declines user-generated social media; `@mellybelly`'s decision was "not social media, may be included at a later date", so this is deferred rather than settled. `ReferenceTagEnum` carries no `PatientCommunity` value and `scripts/check_social_media_references.py` fails a reference on a known social-media host, so revisiting means adding both back, not relaxing a host list. The open sub-questions are the ones that made the forum half hard: quoting an identifiable account without its consent, and what a cached copy of a user-generated page carries into git permanently (the r/FSHD listing cached in #7674 held 19 usernames). A national patient registry remains the consented substitute. | [#7674](https://github.com/monarch-initiative/dismech/pull/7674) · [#9654](https://github.com/monarch-initiative/dismech/pull/9654) |
| `Experiment` class shape / cloud-lab execution | **PARTLY ENACTED.** Stages 1a and 1b have landed; the rest is design proposal. `Experiment` is one flat class reached from `Discussion.proposed_experiments`, and the fill rates across 2,378 experiments show it does not fit what curators write: `experiment_type` 15.5%, `model_systems` 5.7%, `assays` 0.5%, against `description` at 99.7% — and of 368 `experiment_type` values there are 330 distinct strings and exactly one ontology CURIE, curators hand-rolling the taxonomy the schema declined to give them. (The documented "prefer OBI terms" instruction is currently unfollowable: OBI is absent from `conf/oak_config.yaml` and has no `cache/enums/` membership cache, the same gap already recorded for `assays:`.) Proposal: an abstract base carrying the type-agnostic slots plus `is_a` subclasses per **design family** (perturbation screen / human observational / interventional trial / in-silico), whose discriminating slots are near-disjoint; an `executability` ladder (`CONCEPTUAL` / `SPECIFIED` / `PARAMETERIZED` / `EXECUTABLE`, where all 2,378 are today `CONCEPTUAL`); and a typed `protocol_binding` handle to an external LabOP/Autoprotocol/protocols.io document. **Key boundary:** execution detail (reagents, plate maps, volumes) is protocol engineering, not disease knowledge, and does not belong in `kb/` — it would duplicate across every entry that screens a library. What dismech owns is the pre-registered decision rule bound to a named causal edge, so hardening `decision_criterion` (free text, 30.5% filled) is worth more than any reagent slot — an asymmetry against the already-hardened `would_support` (#9224) that is backwards. **Fixes a live bug independently:** `Experiment.model_systems` has range `ExperimentalModel` (non-animal NAMs only), so animal, human-cohort and in-silico proposals all leak into `experimental_model_type: OTHER` — 38 of 135 — which `ExperimentalModel`'s own comment forbids; #8199 closed this for realized models but never for proposed ones. **Must be co-designed with the Experiment-grounded evidence row above:** those are the same object prospective vs retrospective (`experiment.design` is this row's design-family enum; `experiment.readout` is `Experiment.readouts`), and designing them separately would yield two vocabularies for one concept. **Enacted (stage 1a):** `ExperimentDesignEnum` (8 values: perturbation screen, targeted perturbation, human observational, interventional trial, descriptive profiling, in-silico, method development, mixed) and `ExperimentExecutabilityEnum` (`CONCEPTUAL` / `SPECIFIED` / `PARAMETERIZED` / `EXECUTABLE`) are available as the optional `experiment_design` and `executability` slots on `Experiment`, and `animal_models` / `computational_models` are now `Experiment` slots, reusing the existing classes so the experiment level mirrors the disease level's three-way model split. Both enum slots are optional, so all 2,378 existing prose-level proposals validate unchanged (39,410 `kb_data` assertions pass). **Two findings worth keeping:** LinkML 1.10 already gives implicit subclass polymorphism on a plain `inlined_as_list` range — it accepts any subclass and rejects a chimera that mixes two siblings' slots — so the `any_of` this row originally proposed for `proposed_experiments` is unnecessary; and `any_of` over *inlined object* ranges is actively unsafe here, because `range: Any` + `any_of` (the idiom `percentage` uses for scalars) leaves only `$ref: Any` effective under JSON Schema's ignore-siblings-of-`$ref` rule and silently accepts arbitrary keys — the `qualifiers` blind spot (#10197) in a new place. Backfilling `experiment_design` across the 330 free-text `experiment_type` strings is stage 1b and not yet done. **Enacted (stage 1b):** `scripts/backfill_experiment_design.py` classified **1,165 of 3,200 experiments (36.4%)** across 729 files, in a diff of 1,165 insertions and zero deletions (a line edit, not a YAML round-trip, so no folded scalar reflows). `experiment_design` is now better filled than `decision_criterion` (26.4%) and nearly 3x better than the `experiment_type` it supersedes (13.4%) -- whose distinct-string ratio is meanwhile getting *worse* (330/368 values in September, 384/428 now), which is the strongest evidence this was a schema problem and not a curation-effort one. The other 2,035 are worklisted rather than guessed, per `migrate_supports_enum.py`. Precision was *measured* on two blind stratified hand-read samples: 80%, then 94% after scoping matches to each experiment's method statement, with the two residual failures fixed by guards now in the script, and a later review's systematic `hypomorphic` error (patients' own alleles read as an engineered perturbation) fixed by requiring an engineered system in the same method statement. **Two findings:** `PERTURBATION_SCREEN` matches only twice in 3,191, so the cloud-lab-executable slice is far thinner than the headline proposal count and stage 3 should be sized against the screens, not the corpus; and of the 59 model systems still typed `OTHER`/absent, only 17 are migrations (each an `organism`->`species` transformation, not a move, so left as curator work rather than mechanically mis-tagged) while **21 are human cohorts with no home in any of the three model classes** -- a patient cohort is the study population, not a model of anything, which is why curators parked it in `OTHER`. That is the single largest use of the bucket this row set out to close, and it moves a study-population slot into stage 1c. **Stage 3 is largely superseded:** `Experiment.executable_protocols` / `ExecutableProtocol` landed upstream while this was being written, carrying provider, `venue_type`, catalogue `protocol_id`/`protocol_url`, `inputs_required`, `retrieved_date` and a `measures` link into the pathograph, with `test_executable_protocol_schema.py` gating both the deliberate exclusion of price/turnaround/throughput and the rule that an identifier is never stored without its retrieval date. It is a better fit for the layer-1/layer-2 boundary than the `protocol_binding` sketch this row originally proposed -- it is documented as a feasibility note that does not authorise running anything, and it ties the service to the node whose gap it would close. The only remaining gap there is a machine-readable protocol *format* (LabOP/Autoprotocol), which a provider URL is not, and which is worth closing only with real automation access. | [The Experiment Model](experiment-model.md) · [`projects/AUTONOMOUS_LABS.md`](../../projects/AUTONOMOUS_LABS.md) |
| Chromosomal-disorder curation guidelines | **Partly addressed (§15, PR #11943).** Optional named regions, cytoband syntax, and qualitative gene landmarks represent affected intervals without patient-specific coordinates. The noncoding-variant-impact skill covers their use; a dedicated chromosomal-disorder skill and the wider formation-mechanism guidance remain open. | [#3756](https://github.com/monarch-initiative/dismech/issues/3756) |
| Noncoding region–disease representation | **Qualitative representation added (§15, PR #11943).** Regional `Genetic` records can name affected enhancers and intervals without substituting a host gene. Stable region identifiers and dedicated region nodes in external knowledge graphs remain separate follow-ups. | [#4394](https://github.com/monarch-initiative/dismech/issues/4394) |
| Structural `knowledge_gaps:` schema slot | Deferred; knowledge gaps currently modeled via `discussions` (`kind: KNOWLEDGE_GAP`) | schema follow-up |
| Measurement context on `ExperimentalReadout` (spatial position, sampling rate, named comparator) | **Open; narrower than first recorded.** `model_scale` and `divergences` now cover the *scale* and *shortfall* axes on `ModelMechanismLink`, and a NAM curation pass populated both across eight links. What they do not cover is positive metadata about how a measurement was made: an **internal spatial comparator** (organoid interior vs. edge in the same construct — `STRUCTURAL_IDEALIZATION` is the wrong shape, since the spatial structure is the model's strength), a **sampling rate** (20 ms light-sheet calcium imaging, currently in free-text `culture_system`; `TEMPORAL_SCOPE` types a mismatch, not a rate), and the **comparator arm** that `ModelReadoutDirectionEnum` is explicitly defined against but which no slot names — a readout reading `DECREASED` against epicardium-free tissue rather than untreated tissue is nearly meaningless without its prose. The comparator is the narrowest and most tractable piece and every readout in the KB inherits it. Weigh against sparse population of the slots that already exist. `assays` is populated on several hundred readouts but is **never ontology-bound**: every entry carries a bare `preferred_term` and not one carries a `term:`, because `OBI` is absent from `conf/oak_config.yaml` and has no `cache/enums/` membership cache, so a curator who tried could not validate it. Scale is near-universally `UNDETERMINED`. Both counts move with every curation pass and are deliberately not pinned in this register — read them from `just model-scale-audit` and from a `term:`-under-`assays:` scan of `kb/`. (An earlier revision of this row said `assays` was used on 0 of 289 readouts; the slot is used, it is the ontology binding that is at zero.) | [Spatially resolved in vitro models](../reports/spatially-resolved-in-vitro-models-2026-09-02.md) |
| Cell-line identity on `ExperimentalModel` (Cellosaurus) | **Open; surfaced by brainstorm, no schema change proposed yet.** A model system or perturbation names a gene (`hgnc:`) and a cell *type* (`cell_types`, CL), but the specific **cell line** — K562 vs. an iPSC clone vs. SK-N-SH — has no bound slot, though it is identity-bearing: a CRISPRi screen in K562 is not the same experiment as one in an iPSC-derived cardiomyocyte, and the isogenic relationships NAM/MorPhiC work rests on are statements about *lines*, not types. Today it is free text only — `Neuroblastoma` records SH-SY5Y / SH-EP / SK-N-SH as `CVCL_0019` / `CVCL_0524` / `CVCL_0531` in a `notes` paragraph, and the [2026-10-15 maturity evaluation](../reports/dismech-maturity-evaluation-2026-10-15.md) lists "Cellosaurus disease cell lines" as "None yet". CL is a registry of cell *types*, not lines, so this is **not** reachable by widening an existing binding. Candidate: an optional `cell_line` descriptor on `ExperimentalModel` (and on a model/perturbation inside `proposed_experiments`) bound to Cellosaurus `CVCL_` accessions. Validation path undecided — Cellosaurus is absent from `conf/oak_config.yaml`, the same unbound-prefix state already recorded for OBI `assays` and RadLex imaging-findings; it ships as OBO and has its own API, so a routed adapter or an API-cached `cache/cellosaurus/terms.csv` would need adding. A compact derived signature rendered *from* the structured object (e.g. `CRISPRi(CVCL_0531, hgnc:7553)`) is a possible downstream dedup/index key, not a storage change. | [#22772](https://github.com/monarch-initiative/dismech/issues/22772) · [maturity eval](../reports/dismech-maturity-evaluation-2026-10-15.md) |
| `would_support` / `would_refute` range | **ENACTED (#9224).** These two `Experiment` slots hold **entity references only** — the `[<file>:]<kind>#<name>` grammar shared with `attaches_to` — and name *what a result bears on*. A prose statement of *what would be observed* goes in the sibling `supporting_outcome` / `refuting_outcome` slots. The alternative (widen the reference slots to accept both forms and split on whitespace at render time) was rejected: the two are different **types**, not two spellings of one. "No enrichment of these lesions in tissue would indicate that the dominant clinical resistance mechanism lies outside the bypass lesions currently modeled at this node" is a conditional inference with no referent, and a slot whose meaning turns on whether its value contains a space cannot be exported. The ~51 prose values that motivated the issue have been migrated (zero remain across `kb/`), and the anchors now resolve: `render._build_semantic_ref_index` is driven by `entity_refs.SECTION_KEYS` (#9193), so **562 of 564** references in these slots render as live in-page links rather than dead chips — the 2 exceptions name `diagnosis` and `prevalence`, sections the disorder page renders no card for, which is a page-coverage gap rather than a modeling one. Gated by `check_entity_ref_foreign_keys`, which now fails a prose value, an unknown `<kind>`, or a dangling anchor in these slots, with **no baseline** — the backlog is zero, so a finding is always newly introduced. **Not precluded:** if a structural `knowledge_gaps:` slot (#2617) later wants a `ModelMechanismLink`-shaped object carrying a target *plus* qualifying prose *plus* its own evidence, this decision is compatible with it — the prose lives in a named slot either way. | [#9224](https://github.com/monarch-initiative/dismech/issues/9224) · [#9193](https://github.com/monarch-initiative/dismech/issues/9193) |
| Hypothesis-exploration report assessments and reconciliation | **ENACTED (assessment: PR #7017; reconciliation: 2026-08-29; data/analysis provenance: 2026-08-29).** A focused hypothesis report is a research lead, not disease-level curated evidence. One standalone LinkML-validated YAML sidecar is stored for each `<provider>-assessment-by-<assessor>` pair under `kb/hypotheses/<Disease>/<hypothesis_id>/assessments/`; optional Markdown/PDF files with the same stem are human-readable renderings. Each sidecar captures an overall qualitative verdict plus claim-level `RETAINED` / `QUALIFIED` / `REJECTED` / `NEEDS_VERIFICATION` dispositions, each optionally anchored to the raw report. It also inventories material `data_sources` and provider `analyses`: data access distinguishes accessed, negative-search, cited-only, and unverifiable sources; execution status distinguishes succeeded, partial, failed, skipped, and reported-only work; and claims link to the analyses to which the provider attributes them. Status and auditability determine whether execution actually supports the claim. `SUCCEEDED` is intentionally limited to artifact-backed, reproducible execution with recorded inputs, method, versioned software, code, environment, and outputs. Failed-tool and lower-fidelity fallback lineage is explicit, so prose or model knowledge cannot silently replace computation. Manifests, code, environment records, and small derived outputs are committed; large recoverable raw data, provider lakes, controlled data, and secrets remain external with stable identifiers and checksums. When comparison is useful, one authoritative `reconciliation.yaml` at the hypothesis root reconciles at least two separately assessed reports; it never replaces the source assessments (which may share an assessor, but must review each report on its own). Each provider input links both its report and selected assessment, and every reconciled claim records all providers' stances; every non-silent position also records source assessment claim IDs, a verbatim report quote, and claim lineage. Lineage distinguishes new-source discovery, new extraction from a seed-cited source, provider analysis, provider inference, seed-derived repetition, and prior-provider-derived repetition. A provider-reported but unauditable analysis remains visible as `REPORTED_ONLY`, but is not verified execution or independent computational support. Inherited claims, shared code, shared derived results, and shared upstream outputs are not independent convergence; use of the same public accession requires comparison of cohort, method, parameters, and outputs before calling analyses independent. The reconciliation assigns its own evidence-based claim dispositions and overall verdict; provider majority and citation count do not determine truth. Validation enforces layout, source and artifact containment, metadata and foreign-key consistency, data/analysis/claim links, the execution-auditability matrix, fallback and claim lineage, all-provider claim coverage, and report-quote anchoring. Literature identifiers and provider-derived datasets in either artifact remain review context, not disease-YAML evidence; promotion still requires normal reference-cache, dataset, and evidence validation. This hypothesis-local artifact is distinct from the broad disorder-level `research/<Disease>-research-synthesis.yaml`. | `src/dismech/schema/hypothesis_assessment.yaml`; `src/dismech/schema/hypothesis_reconciliation.yaml`; `docs/hypothesis-report-assessments.md` |
| Hypothesis-based phenotype algorithms | **ENACTED (2026-07-12, `@cmungall`-approved).** `definition_type: PHENOTYPE_ALGORITHM` previously assumed established/validated grounding. `Definition` now carries an orthogonal `derivation_basis` (`ESTABLISHED_CRITERIA` / `MECHANISTIC_HYPOTHESIS` / `MODEL_SYSTEM_EXTRAPOLATION`); **reuses the existing `attaches_to` slot** to link the pathograph node(s)/edge(s) it is predicated on (so the hypothesis basis is *inferred* from those edges' `hypothesis_groups` → `mechanistic_hypotheses[].status`, not stored as a drift-prone duplicate ID); and a **structured `validation_status` object** (`AlgorithmValidationStatus`: `status` enum `PROPOSED` / `UNVALIDATED` / `VALIDATED_AGAINST_GOLD_STANDARD` + free-text `rationale` + optional `evidence`). Net effect: a mechanism-predicated EHR case-finding query (e.g. fever-triggered arrhythmia surfacing latent CACNA1C carriers) is not conflated with a consensus/OHDSI-validated phenotype. Gated by `check_hypothesis_based_definition_attaches_to_foreign_keys` (a `MECHANISTIC_HYPOTHESIS` definition must have resolving `attaches_to` refs). Worked examples spanning the spectrum: `Timothy_Syndrome` (`fever_exacerbated_cav1.2`; `MECHANISTIC_HYPOTHESIS`/`PROPOSED`, zebrafish), `Brugada_Syndrome` (fever-unmasking of the type-1 ECG; `ESTABLISHED_CRITERIA`/`UNVALIDATED`), `Long_QT_Syndrome` (QT-prolonging-*drug* unmasking of latent congenital LQTS; `ESTABLISHED_CRITERIA`/`UNVALIDATED` — a pharmacological rather than physiological trigger), and `Malignant_Hyperthermia_of_Anesthesia` (*anesthetic* trigger, skeletal-muscle RYR1/CACNA1S; `ESTABLISHED_CRITERIA`/`UNVALIDATED` — the first non-cardiac example, whose definition `attaches_to` the entry's existing trigger node). See [hypothesis-based-phenotype-algorithms.md](../hypothesis-based-phenotype-algorithms.md) and the candidate register in [reports/hypothesis-driven-ehr-case-finding](../reports/hypothesis-driven-ehr-case-finding-2026-07-12.md). **Remaining follow-ups:** advisory declared-vs-inferred consistency lint; renderer badge; KGX/BioLink export treatment (suppress or specially mark). | [#6245](https://github.com/monarch-initiative/dismech/issues/6245) |
| `updated_date` field | Deprecated in favor of git history; legacy entries may retain it pending bulk cleanup | — |
| Deprecated `prevalence.percentage` cleanup | `percentage` superseded by structured prevalence slots (§8) and deprecated. The bare-number unit-ambiguity backlog is effectively resolved: of 199 records, **166 are converted** via `scripts/resolve_bare_prevalence.py` plus reviewed batches — 91 low-value rare-disease prevalences, 47 high-percent population/cohort prevalences (conditional ones qualified by their `population` field), 9 hand-fixed `DISAGREE`, and 19 final records (12 uncorroborated-but-legit + 7 filter false-positives) using the rule **decimal = percent, scientific-notation = proportion** (e.g. CHIME `1e-06` = 1/million; Cockayne `4e-06` = 1/250,000; carrier/birth measures set where stated). All additive; `percentage` preserved. The **33 not converted are not a unit problem**: 32 are records that are *not population prevalence at all* (`MISPLACED_STAT` in `research/prevalence_bare_number_report.md` — metastatic-cancer 5-year survival, staging fractions, complication rates, and fraction-of-category such as "X% of all lymphomas/leukemias/cancers"), which belong in a different slot and need **relocation, not unit-fixing** — a distinct data-quality task pending a schema home for survival/staging/subtype-share data; plus 1 genuinely-ambiguous record (Nephronophthisis `0.1-1.0`, neither a clean percent nor proportion with no corroborating evidence). Plus ~8 free-prose head-counts. `percentage` field removal is deferred until the misplaced-data relocation lands. **Post-migration correction (PR review):** a systematic scan found **19 records across 16 files** where a *fraction-of-category* or *penetrance* value (with the qualifier living in `notes`, so the percentage-only guard missed it) had been wrongly converted to a population `rate_per_100000` — e.g. Osteogenesis_Imperfecta_Type_II `50%` (half of prenatal-onset OI cases → 50,000/100k), HPAH/FXTAS carrier **penetrance** (~40% → 40,000/100k), Minimal_Change_Disease (70–90% of idiopathic NS), Cholesteatoma (419/1710 otitis-media patients). These had their `measure_type`/`prevalence_class`/`rate_*` slots stripped (bare `percentage` preserved). The migration guard was hardened accordingly: `FRACTION_OF_CATEGORY_RE` now also matches cohort head-counts (`N of M`) and `% of <solved/idiopathic/sporadic/typhoidal/…>` categories stated in the percentage, and a new `PENETRANCE_RE` (safe to run against `notes`) catches penetrance/lifetime-risk qualifiers. Bare-percentage cohort fractions whose qualifier is *only* in prose remain inherently ambiguous from the value alone and are corrected by hand rather than by an aggressive notes scan (which would false-positive on records like Lathyrism, whose notes cite a cohort count but whose `percentage` is a genuine population estimate). **Second correction batch (PR review):** a follow-up KB-wide scan surfaced a further class of measure-type/conditional errors on rate-bearing records — (a) **genotype-conditional cumulative incidence / penetrance** stated as "N% diagnosed by age X" (Hemochromatosis male C282Y homozygotes 56.4% by age 80) or "cumulative risk of new cases up to age N" (Oppositional_Defiant_Disorder), which were stripped like the penetrance records; (b) **wrong measure_type** where the type lived only in `notes`/snippet — lifetime prevalence tagged POINT (Anorexia_Nervosa, Migraine_with_Aura → LIFETIME_PREVALENCE) and 12-month prevalence tagged POINT (Obsessive-Compulsive_Disorder → PERIOD_PREVALENCE); (c) **cohort-conditional risk-factor rates** (Furunculosis S. aureus nasal-carriage 60%/36%, Acute_Hypotension 88% intraoperative-event rate in ASA 3–4 surgical patients), stripped; and (d) a **two-figure percentage** where the parser captured the incidence not the prevalence (Systemic_Lupus_Erythematosus North America "23.2/100k incidence; 241/100k prevalence"), split into separate POINT_PREVALENCE (241) and ANNUAL_INCIDENCE (23.2) records. `PENETRANCE_RE` was extended with `cumulative incidence/risk` and `diagnosed by age` (verified against the KB to add no false positives on legitimate rate-bearing records). **Third correction batch (PR review):** a further scan found cohort-conditional / diagnostic-procedure rates whose qualifier lives only in the **`population` label** (not `percentage`/`notes`), which the guards do not parse: e.g. FICUS_syndrome (PICS-F among ICU family members), Coronary_Vasospasm (spasm among ANOCA patients), Refeeding_Syndrome (event rate in hospitalized/PN patients), Aortitis (histology among aortic-surgery patients), Brucellosis (pooled prevalence among included study populations), Silent_Sinus_Syndrome (radiologic finding among head-CT patients), Laryngotracheoesophageal_Cleft (proportion among endoscopy referrals) — structured slots stripped. Plus three `measure_type` corrections to BIRTH_PREVALENCE (Klinefelter_Syndrome, Wolf-Hirschhorn_Syndrome, MECP2_Duplication_Syndrome) where the birth-prevalence language was in the snippet only. Population-label conditionality is deliberately **not** auto-guarded: the label alone cannot separate a selected referral cohort ("adults undergoing head CT") from a legitimate large-scale screening population that approximates the general rate ("Pregnant women undergoing genome-wide NIPS", 333,187 women → 6.9/100,000), so this class stays manual-review. | migration follow-up + schema follow-up (destination for survival/staging/subtype-share) |
| Per-gene `case_fractions` backfill | New structured `Genetic.case_fractions` slot added (§8). `Bardet-Biedl_Syndrome` backfilled for five genes (BBS1, BBS10, ARL6/BBS3, MKKS/BBS6, BBS9) across European, metabolic, and Indian cohorts. **Method/caveat:** dominant-gene fractions (BBS1, BBS10) appear in citable abstracts; minor-gene fractions are recoverable only from **open-access full-text** cohort papers/reviews whose cache is `full_text_xml` (the Indian-cohort figures came from PMID:27853007), since abstracts and the GeneReviews table (NBK1363 T3) and the Niederlová meta-analysis abstract (PMID:31283077) do not carry them. Backfilling the remaining minor genes is gated on finding such full-text-cacheable sources — figures must **not** be filled from memory (anti-hallucination policy, §6). Whether to deprecate the overloaded `frequency` field is also outstanding; no automated extractor yet. | schema follow-up |
| RadLex-grade imaging-finding granularity | `ImagingFinding` (§9) grounds findings in NCIT + HP, which is patchy for specific radiologic appearances (e.g. contrast enhancement, T2 hyperintensity resolve to procedures or CTCAE grades). Tightening `ImagingFindingTerm` to a RadLex `reachable_from` (and `finding_term` to REQUIRED) is deferred: RadLex is not on EBI OLS4, so it needs a `bioportal:` adapter + API key in `conf/oak_config.yaml`. | schema/ontology follow-up |
| `Transmission` route binding | **Open.** `Transmission` is `name`/`description`/`evidence`/`notes`/`effect` with no ontology slot, so §3e R25's "at least one transmission route" is a required free-text string that no query can use and no validator can check beyond presence — and R17 (promotion to a separate entry) turns on transmission route and vector. A bound slot is the prerequisite for enforcing rung 4 mechanically. Candidate vocabularies are ECTO exposure routes (already used by `exposure_term`) or a small closed enum; undecided. | [#10115](https://github.com/monarch-initiative/dismech/issues/10115) |
| Umbrella-entry pointer backfill (`Subtype.curated_in`) | **Open.** §3e added `curated_in` so a subtype that is curated in full elsewhere is a machine-readable pointer (§3a L4 rule d had asked for one in prose). The promoted `Spotted_Fever_Rickettsiosis` rows carry it as the worked infectious-disease example. `just check-granularity --scope all` finds further subtype rows KB-wide whose `subtype_term` or name is another entry's (`Epilepsy` → `Juvenile Myoclonic Epilepsy`, `Glomerulonephritis` → `IgA Nephropathy`); most are umbrella entries whose rows are pointers in spirit and need the slot, some are the §3a L1 pattern that should be a `Grouping`. Mechanical where the MONDO terms agree; a judgement where only the names do. | [#10116](https://github.com/monarch-initiative/dismech/issues/10116), [#10113](https://github.com/monarch-initiative/dismech/issues/10113) |
| Non-imaging detection modalities | **Resolved for electrophysiology (§10)** via phenotype post-composition (an `electrophysiology:` sidecar carrying modality + `ictal_state` + `recording_state`), *not* a finding class — because EEG/EMG/EKG terms are already HP phenotypes. `Dravet_syndrome` is the worked example. **Still open:** functional/provocation tests (e.g. tensilon, tilt-table) remain free-text `diagnosis`. | schema follow-up |
| Investigation-readout phenotype backfill (`reports_on`) | New lean `PhenotypeReadout` slot added (§10): investigation-result phenotypes (abnormal ERG/EEG, `Elevated circulating … concentration`) attach to the mechanism they measure via a dashed observational readout edge instead of floating as orphan nodes or being mis-wired as causal `downstream` edges. `Bardet-Biedl_Syndrome` (Abnormal electroretinogram → Photoreceptor outer-segment transport defect) is the worked exemplar. **First batch done** (`scripts/migrate_readout_phenotypes.py`): 69 mis-wired causal edges across 60 files migrated to `reports_on` — restricted to **pure lab/investigation readouts that are never themselves disease drivers** (tissue-leakage enzymes: transaminases/CK/LDH/aldolase/ALP; acute-phase reactants; tumor markers AFP/β-hCG; newborn-screening acylcarnitines; the electroretinogram), HP-verified via descendants of `HP:0032180`/`HP:0034684`/`HP:0010876`/`HP:0003111`/`HP:0030453`. **Deliberately NOT flipped:** ~179 causally-active analytes where the `downstream` edge is *correct* — ammonia (→ encephalopathy), lactate (→ acidosis), vitamins (deficiency → neuropathy/retinopathy), cholesterol, hormones, ions, immunoglobulins — plus any readout carrying its own `sequelae`. **Second batch done** (floating pure readouts): 55 `reports_on` links added across 47 files by a parallel curation pass, each choosing the best-fit existing mechanism node (liver enzymes → hepatocyte-injury node, CK/aldolase/LDH → myofiber-necrosis node, ERG/EOG → photoreceptor-degeneration node, CRP/acute-phase → inflammation node, AFP/β-hCG/tryptase → tumor/mast-cell node, bone ALP → osteoblast node). **~14 deliberately left unlinked** where the disease pathograph has no node the organ-injury lab measures (e.g. transaminases in Graves/Celiac/Stevens-Johnson, the Murine-typhus organ-injury labs) — these are genuine *modeling gaps* (the entry doesn't yet represent that organ's involvement), not readout-link gaps, and were skipped rather than invent a node. **Open:** the ~58 non-pure floating readouts (causally-active analytes) and the modeling-gap skips; causally-active analytes could also optionally gain a *second* `reports_on` link alongside their (correct) causal edge where the value is used diagnostically. | KB migration (batches 1–2 done) |
| Wire the existing `PhenotypeCategoryEnum` to `phenotypes.category` | The renderer already **derives** each phenotype's organ-system category from its HPO ancestry (`HpoCategoryProvider` → the 22 top-levels, codified as `PhenotypeCategoryEnum` in `schema/classifications/phenotype_category.yaml`), so the hand-entered `category` (still `range: string`, ~200 inconsistent values, ~4k blank) is not what drives display. The cleanup is to bind that enum to the slot and/or deprecate the free-text field in favour of the derived value — not to invent new category values. (Note: category-gated *rules* are a non-goal — the category is derived from the term, so such a rule would be circular; see §10.) | schema follow-up / KB migration |
| Histopathology (NCIT) vs phenotype (HP) boundary | **Undecided — maintainer call outstanding.** `HistopathologyFindingTerm` binds the NCIT Histopathology Result branch (`NCIT:C83490`) plus a narrow `HP:0025461` (Abnormal cell morphology) carve-out; HP covers many organ-specific microscopic findings (foot-process effacement, ragged-red fibers) that fall outside both. Four questions are open: (1) should `finding_term` bind HP beyond `HP:0025461`, and what is the NCIT-vs-HP selection rule; (2) HP+NCIT dual-coding, mirroring the HP+MONDO disease-like-phenotype precedent (§4); (3) the authoritative `phenotypes` vs `histopathology` rule for a microscopic observation — §10's test ("if the term already lives in the phenotype ontology it belongs in `phenotypes`") answers the *class-existence* question but not the *slot-choice* one; (4) whether entity-level "findings" (Barrett esophagus, Castleman variants, the DNET glioneuronal element) should move to `disease_term`/subtype — independent of the vocabulary question. **Re-census (2026-08-18)** reframes the options: **325 of 707 findings (46%) across 188 files are unbound** (up from 123/76 at the 2026-07-02 triage), the `HP:0025461` carve-out carries almost no load (14 bound findings vs 368 NCIT), and the unbound tail is **not** a recurring-vocabulary gap — 324 distinct labels for 325 findings, 58% of them post-composed clauses vs 20% of bound ones. So broadening the HP root reaches at most the ~135 single-concept findings. Meanwhile **0 of 707 findings use any of the `located_in`/`modifier`/`laterality`/`spatial_extent`/`severity` slots `HistopathologyFindingDescriptor` already inherits from `Descriptor`** — undocumented on that class, unlike its `ImagingFindingDescriptor` sibling — making "bind the head term, post-compose the rest" a fifth option needing no schema change. | [#5140](https://github.com/monarch-initiative/dismech/issues/5140) · [re-census](../reports/histopathology-binding-recensus-2026-08-18.md) · [2026-07-02 triage](../reports/histopathology_ncit_triage-2026-07-02.md) |
| Heteroplasmy and genome of origin for mtDNA disease | **Undecided — proposed, not enacted.** Gene assignment binds HGNC CURIEs on `GeneDescriptor.gene_term` with no `reachable_from` constraint. That is *complete* for mitochondrial genetics at the identifier level — all 37 mtDNA-encoded genes resolve in HGNC with correct labels and SO types — but two things it cannot express. (1) **Genome of origin.** No HGNC gene group unites the 37 (`hgnc.genegroup:1974` covers only the 13 protein-coding genes; tRNAs sit in `843`, rRNAs in `1378`), and in the OAK sqlite build every gene-group node is a label-less `rdf:type` stub, so a `reachable_from` enum on it would be unlabeled and incomplete. SO type does not separate genomes either (`MT-ND1` and `NDUFS4` are both `SO:0001217`). The only current signal is the `MT-` symbol prefix — a naming convention, not an assertion. (2) **Heteroplasmy.** `ZygosityEnum` has no homoplasmic/heteroplasmic values, and heteroplasmy is orthogonal to zygosity in any case; the fraction and its tissue-specific threshold are what determine penetrance and severity for an mtDNA disease. The concept appears in 20 files as free text only. Proposed shape: an optional `Genetic.genome` (`GenomeEnum: NUCLEAR | MITOCHONDRIAL`) plus an optional `Genetic.heteroplasmy` block (`state: HOMOPLASMIC | HETEROPLASMIC | BOTH`, `threshold_percent`, `threshold_tissue`, standard `evidence`). `genome` is mechanically backfillable over a closed 37-gene set; `heteroplasmy` needs per-entry curation from the 20 prose files. Both additive and optional, so legacy entries validate unchanged. | [report](../reports/mitochondrial-disease-genetics-review-2026-08-27.md) |
| Quantity kind: analyte **amount** vs catalytic **activity** | **Deferred (2026-08-26).** MP splits these into two disjoint upper-level branches — abnormal *level* terms under `MP:0001764` abnormal homeostasis (e.g. `MP:0005319` *abnormal enzyme/coenzyme level*), abnormal *activity* terms under `MP:0005266` abnormal metabolism (e.g. `MP:0005584` *abnormal enzyme/coenzyme activity*). HPO does not: both live under `HP:0001939` (Abnormality of metabolism/homeostasis), and the merge is explicit in the labels — `HP:0034684` *Abnormal enzyme concentration **or** activity* ("Concentration or activity of an enzyme is above or below the limits of normal"), with `HP:0012379` its circulating child. HPO will even file an activity term *under* a level term: `HP:0003282` *Decreased circulating alkaline phosphatase activity* has parent `HP:0004379` *Abnormality of alkaline phosphatase level*. That is faithful to clinical chemistry (ALP is assayed as an activity in U/L and reported as a "level") but is not reasonable over. **Why the axis matters mechanistically:** amount and activity dissociate in all four combinations and the combination *is* the lesion — normal amount / low activity (catalytically dead missense, cofactor deficiency, inhibitor present); low amount / normal specific activity (nonsense, unstable protein); high amount / low activity (accumulated misfolded protein, compensatory upregulation). It bears directly on curated content: pseudodeficiency alleles (ARSA/HEXA — low in-vitro activity, no disease; `Metachromatic_Leukodystrophy`, `Krabbe_Disease`, `Late-Onset_Pompe_Disease`, `Hurler_syndrome`, `Multiple_Sulfatase_Deficiency`), pharmacological chaperones (migalastat) whose whole mechanism is restoring activity of protein that is already present, ERT raising activity without changing endogenous level, cofactor-responsive disorders, and the residual-enzyme-activity genotype-severity question raised in 173 disorder entries. **What DisMech does today:** draws the distinction by **slot**, not by subsumption — amount in `biochemical:` (`presence`, `reference_ranges` + unit), catalytic capability as a GO molecular function on a pathophysiology node carrying `modifier:` (PATO-bound `PATO:0002300`/`PATO:0002301`). That is the compositional form of what MP encodes as a branch split, and it is orthogonal to the quantitative-vs-qualitative axis (`INCREASED` vs `GAIN_OF_FUNCTION`, see CLAUDE.md). **Residual gap:** `biochemical:` is DisMech's own `HP:0012379` — it holds enzyme *activity assays* alongside analyte concentrations, distinguished only by free-text `name` and `reference_ranges.unit` (U/L vs nmol/mg protein/hr vs mg/dL). `Farber_Disease` ("Reduced acid ceramidase activity") and `Alpha_Mannosidosis` ("Reduced acid alpha-mannosidase activity") each carry such a record (`presence: DECREASED`, no bound `biomarker_term.term`) *and* a same-named GO MF node with `modifier: DECREASED`; those are two different assertions — an assay result and a mechanism claim — and should not be collapsed into one. **Deferred decision:** do not add a level/activity enum or restructure anything. The candidate, if the axis ever needs to be queryable, is an optional *quantity kind* slot (amount / catalytic activity / flux) on `Biochemical` and `ExperimentalReadout` — the one thing MP gets from its branch split and HPO discards. Until then the distinction rides on unit discipline in `reference_ranges` and on binding a GO molecular function for every activity claim. **Worked examples (2026-08-28).** Mouse models were curated from the MGI genotype annotations that sit on each MP branch, chosen from genes annotated on *both*: `Hypophosphatasia` (the `Alpl` null on the level branch vs. the `Alpl` A116T knock-in on the activity branch, 50% residual plasma activity with a normal postcranial skeleton), `Mucolipidosis_Type_II` (`Gnptab` gene-trap — serum hydrolase levels *up* while M6P tagging is abolished, the two directions curated as readouts on one link), `Menkes_Disease` (`Atp7a` brindled — SOD3 specific activity down, partially restored by adding copper, with SOD1 unaffected), and `Gaucher_Disease_Due_To_Saposin_C_Deficiency` (activator loss with a `FAILS_TO_RECAPITULATE` link: no glucosylceramide accumulation, no organomegaly). | schema follow-up (no issue yet) |
| LOINC slots not yet bound | **Open; the decision itself is §17.** Two homes for a LOINC CURIE have no `LoincTerm` binding and no `LoincCode` pattern: `mappings_list` (a multi-ontology `ModelVariableDescriptor` crosswalk, 20 LOINC entries at 2026-10-06) and two CURIEs mis-slotted in `biomarker_term` (`Isolated_Thyroid-stimulating_Hormone_Deficiency`), a slot documented as NCIT-only. Whether `Biochemical.loinc_term` supersedes `mappings_list` for LOINC, and whether `Diagnosis.markers` is ever narrowed to a list (#10046), are the follow-ups. | [`projects/LOINC_DIAGNOSTICS.md`](../../projects/LOINC_DIAGNOSTICS.md) · [#10046](https://github.com/monarch-initiative/dismech/issues/10046) |
| Bulk pattern-matched LOINC binding (karyotype) | **Open; deliberately not dispatched (2026-10-17).** Roughly 140 `kb/disorders/` entries name karyotype in a diagnosis row, and the two karyotype identity codes bound individually to specific tranche-K rows (`LOINC:29770-5`, Blood or Tissue; `LOINC:33773-3`, Amniotic fluid) would attach mechanically to nearly all of them by pattern match: find the row, read its specimen, bind the matching code. Every LOINC binding made so far has instead rested on reading one entry's own claim among several candidate codes — specimen, screen-vs-confirmation, panel-vs-component — and a bare karyotype mention does not reliably say which specimen was used (blood/tissue, amniotic fluid/CVS, or something a pattern match cannot tell apart, such as a postmortem sample or a buccal swab). The choice: (a) a slower dedicated pass that still reads each row individually, or (b) a deliberately separate rule-based bulk operation with its own review standard. Neither has been acted on; if the entry count makes (a) impractical, narrowing the pattern (require the row's own `presence:` value to name a specific abnormal result) is the better fallback over lowering what counts as a binding. | [`projects/LOINC_DIAGNOSTICS.md`](../../projects/LOINC_DIAGNOSTICS.md) · [tranche K closing ledger](../reports/loinc-tranche-k-closing-ledger-2026-10-17.md) |
| Whether a bare LOINC Part may fill `biochemical[].loinc_term` | **Open; no convention recorded, and the corpus has not settled it.** §17's identity convention (prefer the Part or the panel / total-score code) was written for `diagnosis[].measurements`. Whether it also governs `biochemical[].loinc_term` is unresolved, and the two readings diverge: the slot describes *the measurement that quantifies the marker*, which argues for an observation code carrying a scale, specimen and units, while a Part is a component that quantifies nothing. Against that, **64 `biochemical[].loinc_term` bindings across 38 entries are `LOINC:LP…` Parts** (counted 2026-10-17), several of them deliberate — `Neurohypophyseal_Diabetes_Insipidus`'s plasma copeptin binds `LOINC:LP200145-3` with a `notes` line saying the only 2.83 observation code is immunoassay- and specimen-specific, which is the argument for the Part rather than an oversight. So declaring Parts inadmissible here would make 64 merged bindings non-conforming and would need a migration, and declaring them admissible would need to say when an observation code is nonetheless preferred. Entries that found a Part and chose not to bind it record that in the record's own `notes` (`Renal_Hypomagnesemia_4`, `Isolated_Growth_Hormone_Deficiency`), which is the current practice in both directions. Decide the slot's reading first; the count is the migration cost either way. | [`projects/LOINC_DIAGNOSTICS.md`](../../projects/LOINC_DIAGNOSTICS.md) |
| `ReferenceRangeBand` bounds cannot state a strict `>` or a non-strict `≤` threshold | **Open; recorded, not a proposed schema change.** The half-open convention (`lower_bound` inclusive, `upper_bound` exclusive) expresses `< x`, `≥ x` and `[x, y)` exactly, and the two complementary forms not at all: there is **no exclusive lower bound**, so a source's `> x` criterion cannot be stated, and **no inclusive upper bound**, so a source's `≤ x` criterion cannot be stated either. In both cases the only available bound misclassifies the boundary value — which is usually the exact value at which the cited operating characteristics were computed, so moving it is not a rounding matter. The gap is therefore two-sided, and either side alone can be mistaken for a curator's oversight. Worked cases: `Narcolepsy`'s CSF hypocretin-1 "above 200 pg/mL" normal tier, where `lower_bound: 200` wrongly includes exactly 200 and banding the tier below it as `[110, 200)` wrongly excludes 200 from either side; and `Cushing_Disease`'s early postoperative nadir serum cortisol "at or below 3 mcg/dL", where `upper_bound: 3` wrongly excludes exactly 3 and the complementary higher-nadir band is a strict `>` that fails the other way. `Renal_Hypomagnesemia_4`'s fractional magnesium excretion "above 2%" is a third instance of the strict-`>` side. Note the convention is not simply too coarse: a source stating `< x` (`Familial_Hypocalciuric_Hypercalcemia_1`'s calcium/creatinine clearance ratio cut-off at `< 0.020`) is expressed faithfully by an exclusive upper bound, so the right response to an unrepresentable threshold is to decline the band and record the inequality, not to widen the convention per entry. | [`projects/LOINC_DIAGNOSTICS.md`](../../projects/LOINC_DIAGNOSTICS.md) |
| Computed indices and composite endpoints in aging biology | **Undecided — surfaced by curation, no schema change proposed yet.** Curating biomarkers into the aging-hallmark modules (`inflammaging`, `mitochondrial_dysfunction`, `telomere_attrition`, `epigenetic_alterations`, `deregulated_nutrient_sensing`) hit the same wall five times: **dismech represents mechanisms and analytes, and does not represent anything computed over them.** On inspection this is *two* related gaps, not one, and conflating them would produce the wrong schema. **(1) Computed indices over measurements.** An epigenetic clock is a penalized regression over hundreds of CpG sites whose output is an age estimate in years; a composite biomarker panel is a fitted combination the field explicitly prefers over any single analyte (the 2025 Delphi consensus states "there is no existing consensus on the best combination of biomarkers to fully capture biological aging" and calls closing that a research priority); a deficit-accumulation frailty index is a ratio over a 36-item deficit list. None is an analyte, so none belongs in `Biochemical` — yet `Biochemical.readouts` is the only place a `BiomarkerReadout` link to a pathograph node can live, so DNAm PhenoAge is currently curated there under protest, with the reasoning recorded in the entry's own `notes`. **(2) Composite clinical outcome endpoints.** Disability-free survival (ASPREE: a time-to-event composite of death, dementia, and persistent physical disability) and multimorbidity (TAME: a count of incident age-related diseases) are *outcomes*, not measurements — a different type again, and the thing a candidate surrogate would be surrogate *for*. `kb/surrogate_endpoints/fda_surrogate_endpoints.yaml` holds 225 FDA rows and none is an aging endpoint, so `BiomarkerReadout.regulatory_endpoint_refs` has no target and every `endpoint_context: CANDIDATE_SURROGATE` in these modules currently points nowhere. The frailty index straddles the two, being a computed index used as an outcome. So does RetiME (Xu et al. 2026, DOI:10.1038/s41551-026-01822-4), a deep-learning predictor of 13-year mortality from a single fundus photograph: its input is an image rather than any analyte, so the interim biochemical binding would name a photography procedure (`NCIT:C147467` Eye Fundus Photography) as the biomarker, and it is trained directly on death, so it has no mechanism node of its own to read out. It is curated provisionally under `inflammaging` `computational_models:`, linked only to the mortality outcome node, following the EpInflammAge precedent there, which is candidate shape (b) adopted case by case rather than decided. **Nothing existing covers it:** `SeverityTier`/`severity_scale` is a threshold-label pair on a model variable, not an estimator; `computational_models:` means mechanistic simulation (tellurium/SED-ML), not a fitted predictor. **Candidate shapes, none worked through:** (a) a `CompositeMeasure`/`derived_index` class carrying the input features, the fitting provenance, and reusing `BiomarkerReadout` for its mechanism links; (b) admit estimators to `computational_models:` and reach the pathograph via the existing `ModelMechanismLink`, accepting that "computational model" then means two different things; (c) extend `SurrogateEndpoint` beyond the FDA import to carry non-regulatory clinical outcome assessments, addressing gap (2) only. **Interim state:** five `KNOWLEDGE_GAP` discussions record the problem where a curator will meet it — `knowledge_gap_composite_vs_single_inflammaging_markers` and `knowledge_gap_surrogate_for_which_geroscience_endpoint` in `inflammaging`, `knowledge_gap_no_ontology_term_for_epigenetic_clock` in `epigenetic_alterations`, plus the marker-or-driver and telomere-reliability gaps. **Ontology sub-gap (§4):** NCIT has no term for an epigenetic clock or for biological age — "Epigenetic Clock" returns nothing and "Biological Age" returns only *Biological Agent* and descendants. `NCIT:C17961` (DNA Methylation) and `NCIT:C16269` (Aging) were considered and rejected as not-the-measurement; the interim binding names the assay (`NCIT:C63328`, DNA Methylation Analysis) and carries the clock identity in `preferred_term`, per the Ontology Term Contract. An NCIT term request is the real fix and is not yet filed. This blocks little today but compounds: five hallmark modules remain uncurated, and each will work around the same absence. | [report](../reports/biomarkers-of-aging-gap-analysis-2026-08-31.md) · schema follow-up |
| Obsolete ontology terms | Should fail validation but do not yet | [#712](https://github.com/monarch-initiative/dismech/issues/712) |
| Unlisted ontology prefixes | Silently skipped by term validation (only a warning) — an unconstrained prefix can pass unchecked | — |
| Schema docs vs. script docs separation | Schema element pages currently mix in script docs | [#2737](https://github.com/monarch-initiative/dismech/issues/2737) |
| Abstract (non-disease) comorbidity/trajectory poles | Undecided. `ComorbidityAssociation.disease_a/disease_b` are `ConditionDescriptor`s where `slug` is optional, so a pole need not resolve to a `Disease` entry — e.g. an exposure/state like "accelerated biological aging" expressed via `preferred_term` (optionally MONDO/HP-bound). Schema permits it; whether it is idiomatic (vs. requiring both poles to be bona fide conditions, and modeling the broad mechanism on a module instead) is not yet decided. Convention so far: keep the conserved mechanism on a `kb/modules/` module and reserve trajectory entries for concrete condition pairs, with the module referenced via `conforms_to` from the trajectory's hypothesis nodes. | schema/governance follow-up |
| Structured effect-modifier / life-stage on associations | Deferred. `ComorbidityDirectionEnum` encodes only **temporal precedence** (A_BEFORE_B, BIDIRECTIONAL, …), not the **sign** of an effect, and `AssociationSignal.demographics.age_range` is free text. There is no first-class way to represent a context-dependent **sign reversal** (antagonistic pleiotropy) — e.g. accelerated aging being risk-increasing for early-onset cancer but tumor-suppressive in later life. Today this is recorded only via two stratified `association_signals` (opposite-sign metrics + `age_range` strings) plus prose `hypotheses`, which is legible to humans but not to tooling. Candidate enhancement: an enum-backed `life_stage`/`context` and/or an `effect_direction` (RISK_INCREASING / PROTECTIVE) distinct from temporal `directionality`. **Precedent for the modeling alternative:** for the senescence case the antagonistic pleiotropy was modeled instead as **two complementary precomposed modules** — `cellular_senescence` (deleterious arm) and `senescence_tumor_suppression` (protective arm) — rather than a single effect-reversing edge. This sidesteps the missing construct and is the preferred pattern when the opposing effects are mechanistically separable; the structured effect-modifier remains a candidate only for genuinely single-edge sign reversals. | schema follow-up |
| Xogenesis lesion anchoring (MPATH retirement) | **PROPOSED, not enacted** — see [§13](#13-xogenesis-lesion-anchoring-retire-mpath-in-favour-of-a-clinical-vocabulary) for the full rationale. MPATH is the *Mouse* pathology ontology, is absent from `conf/oak_config.yaml` (so its ids have never been validated — an instance of the *unlisted ontology prefixes* row above), and lacks continuant classes for thrombus / atheroma / amyloid, which three of the five Xogenesis modules already flag as gaps. Proposal: drop MPATH entirely and re-ground the lesion-identity slot on NCIt via a bound `XogenesisAnchor` slot (`output_kind` + OGMS genus + UBERON site), with ICD-O-3 as a neoplasm-only mapping. Open: whether to reuse `HistopathologyFindingTerm` or mint a narrower enum, and how far the allow-list stretches for lesion terms NCIt files under *Disease or Disorder*. | [#7356](https://github.com/monarch-initiative/dismech/issues/7356) |

## 13. Xogenesis lesion anchoring: retire MPATH in favour of a clinical vocabulary

> **Status: PROPOSED, not enacted.** No module file, schema file, or skill has been
> changed. This section records the rationale and the open questions so they can be
> signed off before any migration. Numbered 13 rather than inserted before *Gaps* so the
> existing `#12-gaps` anchor keeps resolving.

**Decision (proposed).** **MPATH is dropped from DisMech entirely.** The lesion-identity
slot in the Xogenesis anchor convention is re-grounded on the **NCI Thesaurus**, with
**ICD-O-3** available as a mapping for the neoplasm case only. The anchor moves out of
free-text `notes:` into a **bound schema slot** so it is covered by term validation.

**What MPATH is doing today.** Modules whose terminal output is the formation of a
pathological material entity ("Xogenesis" modules) carry a four-part anchor stanza in
`notes:` — process genus (`OGMS:0000061` and its `OGMS:0000080` / `OGMS:0000081`
sub-types), output continuant (`OGMS:0000078` / `OGMS:0000079`), **lesion identity
(MPATH)**, and site (`UBERON`). The convention lives in
`.claude/skills/create-module/SKILL.md`; five modules carry it — `granuloma_formation`
(`MPATH:847`), `renal_cystogenesis` (`MPATH:62`), `thrombogenesis` (`MPATH:125`),
`atherogenesis` (`MPATH:28`), `amyloidogenesis` (none).

**Rationale for dropping MPATH.**

1. **Mouse vocabulary, human KB.** MPATH is the *Mouse pathology ontology* — per OBO
   Foundry, "a structured controlled vocabulary of mutant and transgenic mouse pathology
   phenotypes", built for Pathbase mouse histopathology annotation. It is not a clinical
   terminology and has no clinical deployment. DisMech is a human-disease KB that is
   careful enough to segregate `MODEL_ORGANISM` evidence (§6); anchoring *human* lesion
   identity in a mouse-phenotype vocabulary contradicts that discipline.
2. **Process/continuant conflation, running in both directions.** The Xogenesis slot needs
   a *continuant* — the lesion itself — and MPATH's labels do not reliably tell you which
   branch a term is on. Ancestor checks against `sqlite:obo:mpath` for the ids the
   convention actually uses:

   | id | label | MPATH branch |
   |---|---|---|
   | `MPATH:62` | cyst | `MPATH:603` pathological anatomical entity ✅ |
   | `MPATH:125` | thrombosis | `MPATH:603` pathological anatomical entity |
   | `MPATH:847` | granuloma | **`MPATH:596` pathological process** ❌ |
   | `MPATH:28` | atherosclerosis | **`MPATH:596` pathological process** ❌ |
   | `MPATH:181` | fibrosis | **`MPATH:596` pathological process** ❌ |

   `MPATH:125` carries a *process* word (thrombosis) but is filed under the **continuant**
   branch; `MPATH:847` carries a *continuant* word (granuloma) and is filed under
   **process**. Label and BFO placement disagree in both directions, which is a worse
   defect than a missing term — a curator reading the label cannot tell what they are
   binding. Consequently **four of five** Xogenesis modules do not have a correctly-placed
   continuant: `renal_cystogenesis` (`MPATH:62`) is the only one that does.
   `granuloma_formation` is presented throughout the repo as the clean exemplar
   (`CLAUDE.md`, `kb/modules/granuloma_formation.yaml`, and `SKILL.md`'s claim that the
   anchors are `MPATH:603` *subtree* terms) and is not one.
3. **Unvalidated — and adding a config line is not the fix.** `MPATH:` is not in
   `conf/oak_config.yaml`, so it falls squarely into the *unlisted ontology prefixes* gap
   recorded in §12 — silently skipped, warning only. The anchors are additionally *prose*,
   and term validation inspects bound `term:` objects in data, not CURIEs in free text. So
   MPATH ids in DisMech have never been checked by anything except a curator running
   `runoak` by hand. The cheap remedy is real and should be named rather than left hanging:
   `sqlite:obo:mpath` exists, is ~689 KB, and works offline, so adding
   `MPATH: sqlite:obo:mpath` would close this validation gap in one line. It is rejected
   because it closes *only* this gap — the vocabulary would still be a mouse ontology
   (#1) and its terms would still be on the wrong branches (#2), and binding a slot to it
   would tie human lesion identity to that vocabulary harder than prose does. Note also
   that **moving the anchor out of `notes:` into a bound slot is separable from which
   vocabulary is bound**: the two halves of this proposal can be argued independently, and
   rationale #3 supports only the first.

**Why NCIt, and why not ICD-11 or SNOMED CT.**

- **NCIt** is already a bound, OLS-served vocabulary in DisMech (§4), already carries the
  imaging and histopathology finding axes (§9), is openly licensed, is clinically
  deployed (CDISC/caDSR, cancer registries, regulatory submission vocabularies), and is
  UMLS-mapped to SNOMED CT — so it doubles as a SNOMED bridge without SNOMED's licensing
  constraints.
- **ICD-11 Foundation is not a lesion vocabulary.** Verified against
  `sqlite:obo:icd11f`: searches for the eight lesion types enumerated in the skill's
  MPATH id list (`SKILL.md:89-91`) return *diseases*,
  not morphologic entities — granuloma → "Granulomatosis with polyangiitis"; thrombus →
  "Cerebral ischaemic stroke due to thrombus of extracranial large artery"; "amyloid
  deposition" exists only as a synonym on `icd11f:2078467774` **Amyloidosis**, the
  disease. ICD-11 remains what §4 already says it is: a disease-mapping axis for
  `*_mappings` blocks. It is **not** a fallback for this slot.
- **ICD-O-3** applies only to `neoplasm`, and DisMech already has the idiomatic pattern
  for it: `src/dismech/schema/classifications/icdo_morphology.yaml` binds `meaning: NCIT:…` and
  carries `ICDO:8010/3`-style codes in `exact_mappings`. Same shape applies here — NCIt
  binds, ICD-O rides along.
- **SNOMED CT** is the terminology that actually has a coherent *morphologically abnormal
  structure* axis (`49755003`), and the create-module skill already names it as an
  external census/gap guide that is **never bound**. That stays true, on the grounds §4
  and the skill actually rest on: SNOMED is neither OBO nor OLS-served, and its affiliate
  licensing is incompatible with redistributing a validation artifact. Note this is *not*
  an offline-validatability argument — §4 gives "offline SQLite adapters via OAK" as
  rationale, not as a constraint, and `conf/oak_config.yaml` deliberately departs from it
  for five prefixes including `NCIT: ols:ncit` (resolved over the network, per #5160). An
  offline-validatability criterion, applied literally, would argue for *keeping* MPATH —
  a small offline SQLite — over the NCIt that replaces it.

**Binding is RECOMMENDED, not REQUIRED** — following the `ImagingFindingTerm` precedent in
§9. A lesion with no defensible NCIt term is carried on `preferred_term` alone with an
explicit gap note, exactly as "gadolinium-enhancing lesion" is in `Multiple_Sclerosis`.
Two lesions are known to need this treatment already: **thrombus** (NCIt's nearest is
`NCIT:C27083` *Blood Clot*, which is arguably a different concept from an in-situ
thrombus) and **concretion/calculus** (no clean morphologic term surfaced).

**NCIt has no single coherent lesion axis — but that is a routine situation here, not a
blocker.** Ancestor checks against OLS4 place the ten candidate lesion concepts in four
unrelated NCIt branches. All eleven CURIEs below are OAK-verified against `ols:ncit`
(labels match exactly):

| Lesion | NCIt term | NCIt branch |
|---|---|---|
| granuloma | `NCIT:C3064` | Lesion (`NCIT:C3824`) → Finding |
| cyst | `NCIT:C2978` | Lesion (`NCIT:C3824`) → Finding |
| fibrosis | `NCIT:C3044` | **Morphologic Finding** (`NCIT:C35867`) → Histopathology Result |
| amyloid deposition | `NCIT:C54018` | Deposit → **Morphologic Finding** (`NCIT:C35867`) |
| aneurysm | `NCIT:C26693` | Cardiovascular System Finding → Finding by Site or System |
| abscess | `NCIT:C26686` | **Disease or Disorder** (Infectious / Inflammatory Disorder) |
| neoplasm | `NCIT:C3262` | **Disease or Disorder** |
| atherosclerotic plaque | `NCIT:C78739` | **Biospecimen / Specimen / Material** — semantically wrong |
| thrombus | — | no exact term (nearest `NCIT:C27083` *Blood Clot*) |
| concretion | — | unresolved |

This scatter is the coherence SNOMED's `49755003` axis provides and NCIt does not.
Separately, on coverage: **eight of these ten** lesions carry an NCIt term, and
`NCIT:C3824` Lesion plus `NCIT:C35867` Morphologic Finding between them cover only four of
those eight.

**A multi-root `reachable_from` is, however, already idiomatic in DisMech** — this exact
problem has been solved twice before, both times because NCIt lacked a single root:

- the **`HistopathologyFindingTerm`** enum in `src/dismech/schema/dismech.yaml` — **13**
  source nodes spanning two ontologies, including `NCIT:C35867` Morphologic Finding and
  the cross-ontology `HP:0025461`.
- the **`ImagingFindingTerm`** enum in the same file — 3 source nodes including
  `HP:0000118`.

(Both are cited by enum name rather than line number on purpose: these line numbers have
already gone stale twice as `main` moved beneath the branch.)

So the open decision is **not** "multi-root or not" — that is settled convention — but
*which* roots, plus how far the allow-list stretches for the strays (abscess, aneurysm,
neoplasm sit under *Disease or Disorder*, whose root cannot be used wholesale without
admitting every disease in NCIt).

**Reuse before minting.** `HistopathologyFindingTerm` already contains two of the eight
lesion terms in its permissible set (`NCIT:C3044` Fibrosis, `NCIT:C54018` Amyloid
Deposition) and is rooted on the same `NCIT:C35867` branch this decision wants — and a
Xogenesis lesion arguably *is* a morphologic finding. Reusing it, rather than minting a
new enum, is therefore the **leading option** and the enacting PR must either adopt it or
state explicitly why a separate binding is needed (§3 is reuse-first in the same spirit —
prefer a subtype over a new entry, share one schema across disorders and modules).
The likely argument for a separate binding is scope: `HistopathologyFindingTerm`
deliberately spans grading, immunophenotype, ultrastructure, and staining intensity, none
of which can be a Xogenesis *output*, so reuse would bind a far looser range than the slot
means. That trade-off is a decision for the enacting PR, not a settled matter here.

**Proposed shape.** A `XogenesisAnchor` class carrying `output_kind` (NCIt-bound,
RECOMMENDED), `process_genus` + `derivation_type` (OGMS), and `site` (UBERON), replacing
the prose stanza. `OGMS: sqlite:obo:ogms` would be added to `conf/oak_config.yaml`
(verified available: `OGMS:0000078` resolves). NCIt and UBERON are already configured.
Note that §4's ontology table currently lists `NCIT:` only under *Treatments / medical
actions*, though §9 already uses it for imaging and histopathology findings; the enacting
PR should widen that row rather than leave it three-times understated.

**Terminology note.** The convention currently calls the lesion slot **"species"**, in the
genus–differentia sense (the *kind* of lesion under the `OGMS:0000078` genus). This reads
as *biological species* and has already caused a real misunderstanding — NCBITaxon was
proposed for it. Rename to **`output_kind`**. NCBITaxon's role in DisMech is unchanged and
correct: pathogen, vector, reservoir, host, and model-system organisms (§4), matching
Mondo's own use of NCBITaxon in its `infectious_disease_by_agent`, `vectorBorneDisease`,
and `nonhuman_disease_taxon` patterns.

**Migration surface.** Larger than a `CLAUDE.md`-driven grep suggests, so the enacting PR
should work from this list:

- The five module `notes:` stanzas, but note that `renal_cystogenesis` carries `MPATH:62`
  in the module file while its `CLAUDE.md` registry line never mentions MPATH — only four
  registry lines name it.
- `.claude/skills/create-module/SKILL.md:88-91` states the anchors are `MPATH:603`
  (pathological anatomical entity) **subtree** terms. Per rationale #2 that premise is
  false for three of the eight ids it lists (granuloma, fibrosis, and — in the registry —
  atherosclerosis are under `MPATH:596` pathological process), so the claim must be
  corrected or removed, not merely re-pointed at NCIt. The same false premise is repeated
  in `kb/modules/granuloma_formation.yaml` and the `CLAUDE.md` registry line for it.
- `.claude/skills/create-module/SKILL.md:110-113`, which
  declares **eight** worked Xogenesis modules while only five carry a stanza —
  `nephrolithiasis_crystal_nucleation`, `cholelithiasis_biliary_supersaturation`, and
  `fibrotic_response` have none. Those three are exactly where the unresolved *concretion*
  and *fibrosis* rows land, so the migration must decide whether to backfill them.
- `docs/reports/mondo-anchoring-audit-2026-07-30.md:191,193` mentions MPATH. It is a dated
  snapshot report, so the default is to **leave it unedited** rather than rewrite history.

**Open questions (need sign-off before enacting).**

1. Does `output_kind` **reuse `HistopathologyFindingTerm`** (whose range is looser than the
   slot's meaning) or mint a narrower enum? If minted: which roots beyond `NCIT:C3824` +
   `NCIT:C35867`, and how far does the allow-list stretch for the *Disease or Disorder*
   strays (abscess, aneurysm, neoplasm) before they are better left `preferred_term`-only
   with gap notes? (Multi-root binding itself is settled convention — see above.)
2. Is `NCIT:C78739` Atherosclerotic Plaque acceptable despite sitting under *Biospecimen*,
   or is atheroma a gap plus an upstream NCIt term request?
3. Should the retired SNOMED "census guide only" line stay in the skill, given NCIt is
   UMLS-mapped to SNOMED and partly supersedes it?
4. Where the disposition is "leave unanchored + flag the gap" (thrombus, concretion, and
   possibly atheroma), should the module's gap note carry a **tracked upstream NCIt/OGMS
   term-request id** rather than free prose? Otherwise the migration converts a silent
   MPATH gap into a silent NCIt gap, and the register gains nothing on that axis. Decide
   alongside Q2.

## 14. Pathograph node classes are curated content under `kb/`, not a new ontology (2026-09-15; slot added 2026-11-04)

**Decision.** The pathograph node-class tree
(`kb/node_classes/pathograph_node_classes.txt`, with its GO seed table alongside) is
**curated content, edited by pull request like any other `kb/` entry**. Since tree
v1.0 its classes under the cascade tiers and DISPOSITION are also the permissible values
of an optional `Pathophysiology.node_class` slot, through an enum generated from the tree
(see the revision below). It is **not** a new ontology in the sense §1 forbids: it mints
no CURIEs, and where a class *can* be stated in existing ontology terms it carries a
`= ...` logical definition over the GO / CL / UBERON / CHEBI / ECTO slots a node already
binds, checked against those ontologies.

**Why `kb/` and not `docs/`.** The tree began life as a design artifact under
`docs/superpowers/`, and the argument for moving it is that its leaves are real
`(node, disease)` pairs verified against the KB on every run: it drifts when curation
renames a node, exactly as a pathograph target does, and the fix is a curation edit, not
a documentation edit. Content that rots with the KB and is repaired by curating belongs
with the KB. Nothing in `kb/` depends on it yet, which is the difference between "curated
content" and "a slot": the vocabulary is being stabilised against worked examples
(seven random draws so far; new leaves per draw have run 9, 4, 0, 2, 5, 0, 1) before
anything is asked to conform to it.

**How it relates to "not a new ontology" (§1).** The classes are *kinds of causal claim*
ordered as a cascade (genomic, environmental, molecular activity, molecular substance,
pathway, cellular, tissue, systemic, outcome) plus a few cross-cutting judgement classes
(disposition, compensation, intervention point). MPATH and NCIt were checked as prior art
and neither carries that axis: MPATH classifies lesions as a pathologist sees them and
stops at the cell, NCIt's *Pathologic Process* is a flat list. So the axis is DisMech's
own, but the *leaves* are anchored to existing ontologies wherever a term exists, and
the classes without a definition are the ones no ontology term can decide (a standing
disposition, the body pushing back, "aetiology unresolved"). That is reuse, not minting.

**What would change this.** As recorded on 2026-09-15, two things were deferred until
the leaf set stabilised: (1) a `node_class` slot on `Pathophysiology`, which would also
settle whether it supersedes `biological_scale`; (2) deriving the seed table from the
definitions and retiring the hand-labelled GO rows. The design record is
[`docs/superpowers/specs/2026-08-16-pathograph-node-classification-brainstorm.md`](../superpowers/specs/2026-08-16-pathograph-node-classification-brainstorm.md);
the tree's own build notes record what each draw forced.

**Revision (2026-11-04): the slot exists, beside `biological_scale`.** No draw was run
after the seventh, so waiting for the leaf set to stabilise had no process behind it,
while the slots the tree was meant to inform kept growing: `biological_scale` went from
about 30% of nodes to about 68%, and the free-text `role` from 69 normalised values to
over 150. So the tree was declared **v1.0** and given versioning rules in its header (a
new class is a minor version; a rename, move or removal is a major one, because it
changes or invalidates curated values), and (1) was settled:

- `node_class` is optional and single-valued, ranged on `PathographNodeClassEnum`,
  which `just gen-node-class-enum` generates from the tree into
  `src/dismech/schema/pathograph_node_class.yaml`; a test fails while the two disagree.
  Values are the classes under the nine cascade tiers and DISPOSITION, each carrying
  the class it sits under as `is_a`. ALSO CLASSES are excluded because a compensating
  node is also a cellular or tissue effect, which a single-valued slot cannot say;
  DEBUNDLE TARGETS and STILL UNPLACED are worklists. Tree v1.1 (2026-12-08) moved
  INTERVENTION POINT out of ALSO CLASSES and made it a value, restricted by its gloss
  to nodes that assert no host pathology of their own (a pathogen process a drug acts
  on, a requirement that gates therapy, resistance). Those nodes had no tier to take,
  which left every antimicrobial drug-target module unclassifiable; a drug target that
  is itself a pathological effect still takes its tier class.
- **It does not supersede `biological_scale`.** The two answer different questions
  (what kind of claim, and at what scale its substrate sits), and scale cannot be
  migrated into class mechanically: MOLECULAR alone covers four tiers. A report-only
  check (`just node-class-scan --format scale`) flags a node whose class tier and scale
  disagree. Whether the slot should later replace `biological_scale` is left to the
  coverage the slot actually reaches.
- No entry was backfilled. Nothing in `kb/` is required to carry the slot, and the
  scanner's term-based suggestions are not written into entries: they are tier-level,
  and on lesion nodes the GO molecular-function rule mostly disagrees with the module
  side of `conforms_to` pairs (it is rated MEDIUM confidence for that reason).

(2) stays deferred: as a classifier the definitions agree less with `conforms_to` pairs
than the seed table does, so retiring the seed rows is not yet a free swap.

## 15. Affected genomic regions use names and qualitative landmarks (2026-09-21)

**Decision.** `affected_regions` is an optional list of `GenomicRegion` objects
on `GeneticContext`, `Variant`, and `Genetic`. Each region has a required name
and optional description, cytoband (`chromosomal_region`), regulatory-element
class, and typed gene landmarks. A named region may be the full affected
interval or a relevant element within it; the description makes that scope
explicit. Neither an ontology identifier nor a nucleotide coordinate pair is
required. Existing free-text records remain valid, so this introduces no bulk
migration.

**Why qualitative regions.** Disease entries often summarize multiple alleles
with different breakpoints. Copying one patient's coordinates onto the disease
would manufacture precision, while a gene list loses the affected enhancer,
boundary, or multigene interval. The pilots therefore identify the EPHA4-PAX3
regulatory boundary, ZRS within LMBR1, and the variable 16p12.2-p11.2 deletion
interval at the level their shared evidence supports. Specific cited variants
can still retain genome build, coordinates, and breakpoint resolution in their
descriptions.

**Relations describe linear reference-genome placement.** `between_genes`
contains exactly two distinct, unordered gene descriptors flanking the named
region without overlapping it; they need not be nearest neighbors or coincide
with its endpoints.
`within_gene` identifies a containing gene span. `overlaps_genes` records
overlap without claiming the list is exhaustive. `adjacent_to_genes` means
sharing a sequence boundary without overlap, following the Sequence Ontology
[`adjacent_to` definition](https://github.com/The-Sequence-Ontology/SO-Ontologies/blob/master/Ontology_Files/so.obo);
it does not mean merely nearby. Left/right relations are deferred because
reference-coordinate direction and transcriptional direction are different,
and the current cases need neither. These relations do not describe contacts
in three-dimensional chromatin or adjacency on a rearranged allele.

**The subject matters.** The EPHA4-PAX3 boundary lies between the gene landmarks;
the whole deletion also removes EPHA4 and cannot be described as confined
between those genes. ZRS lies within LMBR1; a duplication containing ZRS can
extend beyond LMBR1. Positional landmarks do not assert causal-gene involvement
or a regulatory target. Target genes, expression changes, and their confidence
remain separately curated. A regional `Genetic` record need not have a
`gene_term`; using LMBR1 solely as a stand-in for ZRS would recreate the
conflation the region object resolves.

**Relationship to earlier work.** [Issue #3756](https://github.com/monarch-initiative/dismech/issues/3756)
requested structured chromosomal regions and curation guidance, and
[#4394](https://github.com/monarch-initiative/dismech/issues/4394) raised the
noncoding region–disease gap. Their proposed models had not been implemented.
[PR #8996](https://github.com/monarch-initiative/dismech/pull/8996) fixed a
different problem: the KGX exporter no longer invents HGNC identifiers from
arbitrary `genetic[].name` strings. That protection remains. Region names and
positional gene landmarks are metadata, not a reason to emit a gene–disease
causal edge. Stable region identifiers and external region-node modeling can
be considered if an actual integration requires them.

Population guidance and worked examples live in the
[noncoding-variant-impact skill](../../.claude/skills/noncoding-variant-impact/SKILL.md),
with the schema, rendering, and export support implemented in
[PR #11943](https://github.com/monarch-initiative/dismech/pull/11943).

## 16. Population-specific variant effects bind populations to HANCESTRO (2026-10-08)

**Decision.** A variant's effect can differ between human populations, and
`Variant.population_effects` records that as a list of `VariantPopulationEffect`
objects, one per population and source. Each record keeps the population in the
source's own words (`population`, required), may bind it to the **Human Ancestry
Ontology (HANCESTRO)** (`ancestry_terms`, optional), says how the source defined
the group (`ancestry_basis`: self-reported, genetically inferred, geographic, or
not stated), and says which aspect of the effect differs (`effect_differences`:
classification, penetrance, severity, phenotype spectrum, allele frequency, or a
tested `NO_DIFFERENCE`). Population-specific classification, penetrance, allele
frequency and cohort size have their own slots; `evidence` is recommended.
HANCESTRO is added to `conf/oak_config.yaml` (`ols:hancestro`) and to the table in
section 4, and `AncestryTerm` is rooted at `HANCESTRO:0004` *ancestry category*,
under which every HANCESTRO population class sits.

**The gap this closes.** Issue
[#13677](https://github.com/monarch-initiative/dismech/issues/13677) reported that
dismech did not take population-specific variant effects into account, and the
schema confirmed it. `Variant.clinical_significance` is a single value with no
population, penetrance existed only on the disease-level `Inheritance` block, and
population was recorded only per gene (`GeneCaseFraction.population`, section 8),
never per variant. A variant that is a disease-causing allele in one population
and a common low-penetrance allele in another had to receive one
population-blind call, or be described in prose that no query reaches. Familial
Mediterranean fever (FMF) is the motivating case: M694V, the commonest variant in
Mediterranean patients, was carried by none of 80 Japanese patients in a
nationwide series ([PMID:19531756](https://pubmed.ncbi.nlm.nih.gov/19531756/)),
and nothing in the schema could record that against the variant.

**Why HANCESTRO.** Three vocabularies were compared on twenty populations that
matter for FMF and for founder variants: Singaporean Chinese, Malay and Indian;
Han Chinese, Japanese and Korean; Turkish, Armenian and Arab; Ashkenazi,
Sephardic and Mizrahi Jewish; Druze; Finnish, Amish and French Canadian; East and
South Asian; African American; and Hispanic or Latino.

| | HANCESTRO | CDC Race & Ethnicity (HL7) | NCIT |
|---|---|---|---|
| What it codes | Ancestry and population groups used in genomic studies | US social race and ethnicity categories | Mixed race, ethnicity and population terms |
| Of the 20 populations | 18 (Druze only as a reference panel) | 6 | 14 |
| Clinical-system use | Essentially none | US standard (EHRs, public health, FHIR US Core) | Clinical trial data |

The populations, as looked up on 2026-10-08 by label search in OLS (HANCESTRO,
NCIT) and in the HL7 v3 Race code system that mirrors CDC Race and Ethnicity,
with every hit checked by hand:

| Population | HANCESTRO | CDC / HL7 | NCIT |
|---|---|---|---|
| Singaporean Chinese | yes | no | no |
| Singaporean Malay | yes | no | no |
| Singaporean Indian | yes | no | no |
| Han Chinese | yes | no | yes |
| Japanese | yes | yes | yes |
| Korean | yes | yes | yes |
| Turkish | yes | no | no (a language term only) |
| Armenian | yes | yes | yes |
| Arab | yes | yes | yes |
| Ashkenazi Jewish | yes | no | yes |
| Sephardic Jewish | no | no | yes |
| Mizrahi Jewish | no | no | yes |
| Druze | reference panel only (HGDP) | no | no |
| Finnish | yes | no | yes |
| Amish | yes | no | no |
| French Canadian | yes (*French Canadian founder*) | no | yes (*Canadian French*) |
| East Asian | yes | no | yes |
| South Asian | yes | no | yes |
| African American | yes | yes (*Black or African American*) | yes |
| Hispanic or Latino | yes | yes (ethnicity code) | yes |

HANCESTRO is the only one with the Singapore groups the issue started from and
the only one with Turkish, Finnish and Amish. It is an open (CC BY 4.0), actively
maintained OBO ontology built for the GWAS Catalog, and it is in OLS, so it
validates the same way HP or NCIT does. Its gap is Sephardic and Mizrahi Jewish,
which NCIT has; those populations stay in free text until HANCESTRO adds them.

**Why not an HL7 vocabulary.** HL7 has no equivalent. The HL7 terminology package
(`hl7.terminology` 7.4.0) contains no HANCESTRO registration; its population
vocabularies (CDC Race and Ethnicity, the deprecated v3 Race and Ethnicity code
systems, and v2 table 0189 Ethnic Group) code US social categories, and cannot say
"Turkish" or "Singaporean Malay". The FHIR core genetics ancestry extension
(`observation-geneticsAncestry`) is deprecated, carried no terminology binding,
and points to the Genomics Reporting guide, whose 3.0.0 package has no ancestry
element. Clinical relevance for this question comes instead through variant
interpretation, which rests on population allele frequencies reported for
research cohorts in ancestry terms. Mapping to clinical race and ethnicity codes,
if a FHIR export needs them, is an export step, not a curation one, so curators
learn one vocabulary.

**Why the free text stays required.** A group label can name a self-identified
ethnicity, a genetically inferred ancestry cluster, or a place, and studies
rarely say which. Binding self-reported ethnicity as genetic ancestry would
overstate what the study measured, so the record keeps the source's own words,
binds a HANCESTRO term only at the level the source supports, and records the
basis separately. HANCESTRO also mixes ancestry categories, populations and
reference-panel cohorts (1KGP, HGDP, SGDP); a reference-panel term is bound only
when the data came from that panel, so "Japanese patients" is `HANCESTRO:0019`
*Japanese*, not `HANCESTRO:0754` *Japanese in Tokyo, Japan (1KGP)*.

**Record only what the source states.** A population difference has to be
reported by the source. Comparing two allele frequencies or two cohorts and
writing the difference down is the curator's inference, not a finding, the same
rule `TreatmentEffectModifier.effect_in_stratum` follows. A difference in
treatment response by ancestry is a treatment effect modifier
(`effect_modifier_type: ANCESTRY`), not a variant population effect.

**Not done, and why.**

- `Prevalence.population` and `GeneCaseFraction.population` remain free text with
  no HANCESTRO binding. Extending the binding there is the natural next step, and
  is additive, but it was kept out of scope so this change carries no migration.
- Phenotypes have no population slot. Population-specific phenotype frequency was
  raised in the same issue; it is a separate decision because `Phenotype` has no
  per-population record to hang a binding on.
- No audit lists variants with a classification but no population record for
  ancestry-clustered diseases. It would be report-only and is deferred until more
  entries carry population effects.
- HANCESTRO is not registered with the HL7 Terminology Authority, so FHIR has no
  official system URI for it. Registering it would be a request to HL7, outside
  this repository.

## 17. LOINC on disease entries: loinc2mondo is dismech content, loinc2hpo is not (2026-10-06)

**Decision.** A LOINC code identifies a *measurement* — an analyte in a
specimen, a panel, an instrument's total score. That is a third axis beside the
analyte entity (`biomarker_term`, NCIT) and the abnormal state a result reveals
(`phenotype_term`, HP). A code belongs on a disease entry when its component
names the disease, its agent, its gene, or a decision threshold the disease
owns: anti-CCP for rheumatoid arthritis, hexosaminidase A activity, a CFTR
sequencing panel, the PHQ-9 with its severity cut-offs. Each of those is a
disease-specific, citable claim, so it sits inside the §6 evidence policy with
no waiver. Three slots carry it: `diagnosis[].measurements` (the LOINC "thing"
beside the NCIT `diagnosis_term` "action", mirroring
`treatment_term`/`therapeutic_agent`), `biochemical[].loinc_term` (a code on a
marker without inventing a reference interval), and `reference_ranges` on a
`diagnosis` row or a marker (the disease-owned cut-off or grading, keyed on
the code via `loinc_term`). `Diagnosis.markers`, the free-text analyte list
(129 uses, 57 packing several analytes — #10046), is superseded and kept.

**What is out of scope.** The disease-*independent* map from a test result to
a phenotype class — "potassium high → Hyperkalemia", the loinc2hpo relation —
is a property of the test, not of any disease. It has no paper to quote for a
definition, and its consumers are EHR pipelines and the Monarch KG rather than
this knowledge base. The existing loinc2hpo annotation set is stale (7,013
edges in the KG at 2026-10-06, 3,898 codes, 963 HP terms, unchanged for
years); its re-curation is a standalone SSSOM effort, to which dismech
contributes a gap report, not rows. `ReferenceRangeBand.phenotype_term` may
cite such a mapping; dismech does not author it.

**Identity convention.** Bind the LOINC Part (`LP…`) or the panel /
total-score code for a measurement's identity; method- and specimen-specific
codes only inside a `definitions[]` phenotype algorithm that needs them. LOINC
has dozens of codes for one assay, and binding method codes for identity puts
the same test on different codes in different entries. The label is the Long
Common Name. An instrument's panel and its total score are different codes
(MoCA `72133-2` / `72172-0`): a numeric cut-off goes on the score.

**Two practical consequences for picking a code.** Part codes are readable
through the Monarch KG but are **absent from the LOINC release table** a curator
enumerates for observation and panel codes, so "is there a Part for this"
and "which observation codes exist" are two searches against two sources, and
a finding should say which source answered it. And a KG search must be
**paginated to its stated `total`** before any absence is claimed: the default
page of 100 silently truncates `Testosterone` (104 records) and `Somatotropin`
(371), which is exactly where a Part claim is decided.

**Validation, and why the enum has no hierarchy.** `LoincTerm` is a
label-match enum with no `reachable_from`, the `GeneTerm` pattern. The
authority is the Monarch KG, which carries the full LOINC table (~108k
`biolink:ClinicalMeasurement` nodes labelled with the Long Common Name,
LOINC's own Part hierarchy as `subclass_of`) through OAK's `monarch:` adapter,
which answers `label()` and nothing else — a closure constraint would fail
every binding rather than tighten it. The binding sits on the `loinc_term`
slot itself rather than retyping it to a descriptor, so the pre-existing
`{id, label}` blocks are unchanged (the two-stage migration rule in
`extend-schema`). Because a binding resolves a CURIE through the adapter for
its *own* prefix, the enum alone would accept a real NCIT term in a LOINC
slot; `LoincCode`, a `Term` subclass with `id` pattern
`^LOINC:(LP|LG)?[0-9]+-[0-9]$`, is what pins the vocabulary, enforced by
`linkml-validate`. Before this, LOINC was unvalidated twice over — no adapter
and no binding — and the first checked sweep found two wrong labels in 21
files among the bound slots, plus two more in unbound `mappings_list` terms.

**`reachable_from` on the LOINC root was considered and measured, not
assumed.** The KG has a root, `LOINC:lc0000001`, but at 2026-10-06 only
13,627 of 107,791 LOINC nodes carry any `subclass_of` edge; 94,164 have none
(whole instrument families, such as the PROMIS items, among them), and 10,547
of the connected ones hang directly off the root. A root closure would reject
87% of real codes. If a later KG release connects every code — LOINC's own
multiaxial hierarchy could, for laboratory codes — switching the enum is a
one-line change with no data migration, but the `monarch:` adapter would
first need to map `biolink:subclass_of` to `rdfs:subClassOf` in
`relationships()`, since OAK's ancestor walk filters on the latter and today
matches nothing.

**Sequencing.** The pinned oaklib cannot serve LOINC labels (its adapter reads
`symbol`, which only genes populate; fixed in
[INCATools/ontology-access-kit#920](https://github.com/INCATools/ontology-access-kit/pull/920)).
Until a release carrying that fix is pinned and `conf/oak_config.yaml` routes
`LOINC: "monarch:"`, codes seeded in `cache/loinc/terms.csv` validate offline
and new codes are skipped as unknown-prefix; `just loinc-seed-cache` bridges
the gap and is marked for deletion.

**Licensing.** LOINC's terms of use require a fixed notice on every document
containing LOINC content and require a code's `EXTERNAL_COPYRIGHT_NOTICE` (the
owner of a third-party instrument) to travel with it. The first is met by
`NOTICE` and a conditional page-footer notice; the second by a pinned extract of
that field from the Tuva Project's LOINC 2.83 table (the Monarch KG does not
carry it) and a test requiring the notice verbatim beside any code that has one.
Of the 192 codes bound by the first three tranches none carries such a notice;
instruments do (PHQ-9, MoCA, MMSE, GAD-7, BDI-II, NIHSS…), so the rule matters
from the instrument tranche on. Reproducing an instrument's items stays out of
scope; binding its code and citing published thresholds is the use LOINC's
"used with permission" covers.

**Relationship to the §12 computed-indices row.** A LOINC code for a total
score (MELD, Child-Pugh, MoCA) answers the *identity* half of that question
for the subset LOINC covers — a composite can be named without minting a term
— and none of the provenance half: the scoring logic still has no home. "Code
plus bands" is enough for this project's tranches; the open row stands.

Campaign tracking in
[`projects/LOINC_DIAGNOSTICS.md`](../../projects/LOINC_DIAGNOSTICS.md); schema
in PR #13636.

## 18. Entry names match entry scope; single-gene entries use established gene-related names (2026-10-29)

**Decision.** An entry's `name` covers exactly what the entry covers: if a
patient could have the condition the name describes without the entry's
defining cause, the name is too broad. A single-gene Mendelian entry is named
`<GENE>-Related <Phenotype>` when that dyadic name is established, meaning it
appears as the bound MONDO label or an EXACT synonym, as a ClinGen-preferred
label, as a GeneReviews chapter title for the same scope, as the current OMIM
title, or in recurring recent primary literature cited in `notes`. The bound
`disease_term` fixes the entry's identity; the `name` is dismech's own choice,
and the MONDO label is one candidate for it, not the default. Prior names
(the MONDO label, eponyms, the OMIM title) are kept in `synonyms`. The working
procedure is the `entry-naming` skill.

**Why gene-related names.** ClinGen's dyadic nomenclature
(PMID:33417889, PMID:39241757) names a monogenic disease by its gene and its
phenotype. For a mechanism resource, the gene is the root of the pathograph, so
a dyadic name tells a reader where the causal graph starts and separates
entries that share a clinical label but not a mechanism. Several hundred
dismech entries are already named this way (`ls kb/disorders | grep -ic
related` gives the current filename count).

**Why the MONDO label is not the default.** A scan in October 2026 found about
30 single-gene MONDO classes whose label names a phenotype, tumour type or
clinical syndrome that other genes or non-genetic causes also produce, and
around 17 labels with casing errors (monarch-initiative/mondo#10836). Copying
the label carries those problems into dismech. The curation queue makes copying
the easy path: the stub `label` is the MONDO label, and the stub filename and
claim title are built from it. The same scan found about 27 dismech entries
whose name is broader than the entry, including 17 whose name drops scope words
that their own MONDO term has.

**What this does not mean.**

- A gene-related name is not required where none is established. dismech does
  not coin one. A clear eponym or numbered series name is specific, even if it
  is opaque.
- An umbrella name (`POLG-Related Disorders`) is never used for a single
  entry on that spectrum; that would break the scope rule in the other
  direction. An umbrella is a candidate for a `Grouping` or a parent entry with
  `has_subtypes` (§3 granularity rules apply).
- An entry already specific to one gene (cystic fibrosis, Gaucher disease) does
  not need renaming.
- When a single-gene MONDO class carries a broad label, the fix may be the
  entry's binding rather than its name: if the entry is really about the
  broad condition, it needs a broader `disease_term` and a fuller `genetic`
  section.

**Open: how a rename moves the file.** Changing `name` alone is safe. Changing
the file slug moves cross-file references (`File:pathophysiology#...`, grouping
members, comorbidity entries) and needs a `history/` record with
`superseded_by`. Whether renames move slugs (with a `rename-entry` tool) or
slugs stay fixed while names change is undecided. Until it is decided, renames
change `name` and `synonyms` only. Tracked in dismech#15894, with the tooling
(`check-entry-names`, stub name candidates) and the content worklist.

## 19. Natural menopause and perimenopause are a life stage, not an entry (2026-11-14)

**Decision.** Natural menopause and the perimenopausal transition are not DisMech
entries. There is no `Menopause` or `Perimenopause` `Disease` entry and neither is a
`Grouping`. What DisMech curates instead is the mechanism oestrogen withdrawal sets off,
as a `kb/modules/` mechanism module, plus the disorders of the transition that the field
names, diagnoses and treats as units. The stage itself is recorded on the entries it
bears on, through the slots in *Where a menopause fact goes* below.

**In scope.**

- A mechanism module for oestrogen-withdrawal biology, which oestrogen-sensitive entries
  conform to rather than re-deriving. §3's conformance rules apply: the module holds the
  shared chain once and conforming entries substitute the tissue-specific receptor, cell
  type and effector.
- **Vasomotor symptoms**, **genitourinary syndrome of menopause** and **postmenopausal
  osteoporosis**, each a disorder of the transition rather than the transition. All three
  were curated under this decision on 2026-11-14, and their anchoring is uneven, so §3
  decides each one separately.

  **Which predicate an entry records follows the direction of the mismatch, and §3e
  states the reading once** (*The predicate direction, stated once*): a SKOS mapping
  reads subject to object with the dismech entry as the subject, so `skos:broadMatch`
  asserts the mapped class is broader than the entry and `skos:narrowMatch` asserts it
  is narrower. §3a's case is the first of those — a promoted stratum anchoring its
  broader parent class, which records `broadMatch`.

  Genitourinary syndrome of menopause is the second, and so is the **mirror image** of
  §3a rather than an application of it. MONDO has no class under that name;
  `MONDO:0001410` *postmenopausal atrophic vaginitis* is the nearest one and it is
  narrower than the entry, because MONDO defines it as inflammation of the vagina while
  the entry also covers the vulva, vestibule, urethra and bladder. The entry therefore
  anchors `MONDO:0001410` as its `disease_term` and records it as `skos:narrowMatch` in
  `mappings.mondo_mappings`. §3e's note that `narrowMatch` is a legacy spelling being
  migrated away from is about the first case, where it was used for what `broadMatch`
  now says; it does not reach this one, which is a different direction and not a
  different spelling of the same one. What the two cases do share is the rest of the
  convention: anchor the nearest available class, and say in `mappings.mondo_mappings`
  how the entry differs from it rather than reusing the class silently.

  Postmenopausal osteoporosis has its own MONDO class (`MONDO:0008159`), now bound as a
  `has_subtypes` stratum of `Osteoporosis` (see *Settled by this decision's own
  curation* below) while the parent entry keeps `MONDO:0005298`. Vasomotor symptoms has
  no MONDO class at all (MONDO searches for `vasomotor symptom` and `hot flash`, OLS,
  2026-11-14), only `HP:0031217` *Hot flashes*, so that entry carries no `disease_term`
  and records the gap as a `KNOWLEDGE_GAP` discussion instead of anchoring a proxy
  class.
- The existing premature and primary ovarian insufficiency entries, which are diseases on
  any reading and need no special treatment here. MONDO files `MONDO:0001119` *premature
  menopause* as a descendant of `MONDO:0005387` *primary ovarian failure*, not as a
  variant of the life stage. `kb/disorders/` holds the `Premature_Ovarian_Failure_*` and
  `Fragile_X-Associated_Primary_Ovarian_Insufficiency` entries, and
  `stubs/Primary_Ovarian_Failure.yaml` carries the parent with `entry_type: GROUPING`.

**Out of scope.** Any entry, grouping or module whose subject is the life stage as such.
Such an entry would have no etiology to root a pathograph in, and no phenotype set that
is not either normal physiology or one of the disorders above. Note that the curation
queue cannot record this exclusion: `CurationStub.mondo_id` is `required` and
`identifier`, and MONDO has no term for the stage, so there is no stub to mark
`OUT_OF_SCOPE` and this register is the only place the decision can live.

**Rationale: the ontologies already draw this line.** GO, MONDO and HP checked against
OLS on 2026-11-14; the annotation counts below against QuickGO the same day.

- **GO** has `GO:0042697` *menopause*, but as a phase: its parents are `GO:0022601`
  *menstrual cycle phase* and `GO:1990636` *reproductive senescence*, both under
  `GO:0044848` *biological phase*, and it carries GO's phase-term `rdfs:comment` that the
  term "should not be used for direct annotation", directing annotators to a regulation
  term, a process occurring during the phase, or an annotation extension. QuickGO returns
  zero annotations for `GO:0042697` and zero for `GO:1990636`. So the stage has a GO
  identifier that is explicitly not an annotation target, which is also why no DisMech
  node should bind it.
- **MONDO** has no term for natural menopause or perimenopause. Searches for
  `perimenopause` and `climacteric` return nothing at all; `menopause` and `menopausal`
  return no stage term, and the only four classes whose *label* carries the word are
  `MONDO:0001119` *premature menopause*, the two disorder classes above, and
  `MONDO:0017379` *polyneuropathy-intellectual disability-acromicria-premature menopause
  syndrome* (the remaining hits match on a synonym or definition). MONDO thus already
  treats the normal transition as outside the disease hierarchy while naming its
  pathological forms, which is the same split this decision adopts.
- **HP** files `HP:0040406` *Perimenopausal* under `HP:0032443` *Past medical history*,
  not under `HP:0000118` *Phenotypic abnormality* — it is patient context, not a finding.
  The findings of the transition are filed as abnormalities (`HP:0033840` *Postmenopausal
  bleeding* and `HP:0031217` *Hot flashes* both sit under *Phenotypic abnormality*), and
  the stage-as-timing is a clinical modifier (`HP:6000314` *Perimenopausal onset* and
  `HP:6000315` *Postmenopausal onset*, under `HP:0003674` *Onset*). Those three homes map
  onto the three DisMech slots a menopause fact can take: context, phenotype, onset.

**Rationale: the KB's own precedent.** DisMech already curates disorders of a life stage
without curating the stage. `Preeclampsia` (`MONDO:0005081`) and `Ectopic_Pregnancy`
(`MONDO:0000755`) are entries; pregnancy is not. `Central_Precocious_Puberty`
(`MONDO:0019165`) is an entry; puberty is not. This is the same rule §3e and §3f state
for their own domains — a phase is never an entry, and the entry sits where the mechanism
is.

**The ICD-anchored route is not forbidden.**
`Ageing_Associated_Decline_in_Intrinsic_Capacity` shows that a life-stage-adjacent concept
can be an entry without a MONDO class: it carries no `disease_term` at all, only a
`mappings.icd11f_mappings` `skos:exactMatch` to `icd11f:835503193`, an ICD-11 Foundation
entity under *Symptoms, signs or clinical findings*. Symptomatic menopause could take the
same route, and what would justify it is a project that needs the symptomatic transition
as a single unit — one entry carrying the vasomotor, genitourinary, skeletal and
sleep/mood phenotypes together, because the clinical question is about the syndrome rather
than about any one of its disorders. Absent such a project the default stands, since an
umbrella entry would duplicate the three disorder entries and the module. An entry taken
this way must use the ICD anchor rather than binding `GO:0042697` or reusing a MONDO
disorder class as a proxy for the stage, and would need §4 ontology sign-off.

**Where a menopause fact goes.**

| The fact being recorded | Where it goes | Worked example |
|---|---|---|
| Oestrogen withdrawal drives a mechanism in this disease | An `environmental:` record whose `exposure_term` binds `ECTO:9000010` *exposure to estrogens* with `modifier: DECREASED`, linked by `influences_mechanisms`. Bind the hormonal state, not the stage: ECTO has no menopause term. Where the entry also carries the receptor step as a node, point the link at that node rather than at the lesion below it, so the exposure is not asserted as the cause of a lesion that other drivers reach by other routes | `Osteoporosis` (*Estrogen Deficiency*, `TRIGGERS`, targeting *Loss of Bone-Cell Estrogen Receptor Signalling*, which is the node that conforms to the module), `Semicircular_Canal_Dehiscence_Syndrome` (*Post-Menopausal Estrogen Decline*, `PREDISPOSES`) |
| The withdrawal is itself a step in the entry's causal chain | A root `pathophysiology` node at `ORGANISM` scale, with the receptor-level consequence as a separate `CELLULAR` node bound to `GO:0030520` *estrogen receptor signaling pathway* with `modifier: DECREASED`. The receptor node is also the right conformance target for the module, since that is the step the module holds once; the halves are separable, and an entry whose scope is not postmenopausal disease can take the receptor node without the systemic one | `Heart_Failure` (*Postmenopausal Oestrogen Withdrawal* → *Loss of Myocardial Oestrogen Receptor Signalling*); `Osteoporosis` takes the receptor node alone, with the systemic fall left as the exposure record above |
| The disease behaves differently before and after the transition | `progression:` phases across the reproductive lifespan | `Uterine_Leiomyoma` (Premenarchal / Reproductive years / Postmenopausal) |
| A treatment's effect differs by menopausal status | `treatments[].effect_modifiers` with `effect_modifier_type: REPRODUCTIVE_STATUS`, which exists for exactly this stratifier and is distinct from `SEX` | `Sarcopenia` (resistance training, `NO_DIFFERENCE`, `META_ANALYSIS_SUBGROUP`) |
| A laboratory interval differs by menopausal status | Two `reference_ranges` on the same `loinc_term`, separated by `population` | `Gout` (serum urate, `LOINC:3084-1`) |
| A finding occurs only after the transition | A `phenotypes:` entry bound to the HP term for the finding itself | four entries bind `HP:0033840` *Postmenopausal bleeding* |
| A phenotype's frequency or severity differs by status | `phenotypes[].phenotype_contexts[].population` | `CHEK2-related_Cancer_Predisposition` |
| The disease's onset is at or after the transition | `onset.onset_category: PERIMENOPAUSAL` or `POSTMENOPAUSAL` (`HP:6000314` / `HP:6000315`), added to `OnsetEnum` with this decision alongside the existing `PUERPERAL` | none yet; `Morgagni-Stewart-Morel_Syndrome` carries it as free-text `progression[].age_range` |

Two slots in that table are free text and not bound to a vocabulary: `population` on a
reference range or a phenotype context, and `stratum` on an effect modifier. §16 binds
populations to HANCESTRO for ancestry only, and reproductive status is not ancestry, so
these strings stay free text; §12's deferred *structured effect-modifier / life-stage*
row is the standing proposal that would change that.

**What not to do.** Do not bind `GO:0042697` on a pathophysiology node, for the reason
above. Do not bind `HP:0040406` *Perimenopausal* as a phenotype: it is past medical
history, not an abnormality. Do not use a menopause-scoped NCIT treatment term for a
treatment that is not menopausal hormone therapy — `NCIT:C15599` *Hormone Replacement
Therapy* is defined by NCIT as post-menopausal or post-ovariectomy oestrogen replacement
("Treatment with estrogens or estrogen/progesterone after menopause or ovariectomy...")
and is widely bound to growth-hormone, thyroid and adrenal replacement instead
(dismech#11705, open, which carries the current count and the proposed sweep).

**Current state.** The census below was taken immediately before this decision's own
curation landed, so it does not count the two new entries or the `Osteoporosis` changes
described above. Menopause was mentioned in 75 `kb/disorders/` entries. In 64 of them it
appeared only in prose — a `description`, `notes`, or an evidence `snippet` or
`explanation` — and so was not queryable. Eleven carried it in a named slot, and those
are the worked examples above. `Osteoporosis` was counted in the prose group, correctly
at the time: its exposure record is named *Estrogen Deficiency* and binds oestrogen,
with menopause appearing only in the surrounding prose, which is what the first table
row asks for. It now also carries the stage in named slots — a `Postmenopausal`
`has_subtypes` stratum and two `progression:` phases keyed to the final menstrual
period — so it belongs in the named-slot group.

**Settled by this decision's own curation (2026-11-14).**

- **Postmenopausal osteoporosis is a `has_subtypes` stratum of `Osteoporosis`, not its
  own entry on `MONDO:0008159`.** It shares the parent's whole downstream chain — the
  RANKL/OPG shift, the remodelling imbalance, the microarchitectural deterioration and
  the fracture phenotypes — and the parent's first-line therapy. What is specific to it
  is the driver (ovarian oestrogen withdrawal rather than ageing, hypogonadism or a
  secondary cause) and the timing (bone loss anchored on the final menstrual period and
  largely spent within three years of it, rather than accumulating with age). A driver
  and a tempo are exactly what a `has_subtypes` row plus `progression:` phases carry,
  and §3a's promotion test reads the same way: the stratum has no pathophysiology of its
  own beyond its driver, so it does not earn an entry. `MONDO:0008159` is bound as the
  stratum's `subtype_term`.
- **Both new entries need a MONDO term request.** The vasomotor entry carries no
  `disease_term` because MONDO has no class for the concept; the genitourinary entry
  anchors a class narrower than itself. Each says so in its own `notes`, and the
  vasomotor entry carries it as a `KNOWLEDGE_GAP` discussion. So the question is not
  whether a request is warranted but that neither has been filed, which is the open item
  below.

**Still open.** Two MONDO term requests, neither filed: a class for the vasomotor
syndrome of menopause, sibling to `MONDO:0001410`, and a class for genitourinary
syndrome of menopause as a parent of `MONDO:0001410` and a sibling of the lower urinary
tract classes. And whether the free-text status strings above should move to a bound
vocabulary (§12).

## 20. Computable phenotypes live on the disorder, and their codes are transcribed, not bound (2026-11-22)

**Decision.** A computable phenotype (an EHR case-finding algorithm from PheKB, the HDR
UK Phenotype Library, OHDSI or a paper) is a `definitions[]` entry on the disorder it
identifies, with `definition_type: PHENOTYPE_ALGORITHM`. It is not a separate knowledge
base. Its codes go in `CriteriaItem.code_lists` as `CodeList` objects, its counts and
time windows go in `minimum_occurrences` / `minimum_interval_days`, and the way its
criteria sets combine goes in `Definition.criteria_set_logic`. The library record it was
transcribed from is cited as a structured-source reference (`HDRUK:`, `PHEKB:`) through
`source_reference`. See [`docs/computable-phenotypes.md`](../computable-phenotypes.md).

**Why the codes are not ontology bindings.** The codes come from ICD-9-CM, WHO ICD-10,
SNOMED CT, Read v2/CTV3 and OPCS-4, and none of these is in the §4 ontology set. SNOMED
CT in particular stays "never bound", for the reasons §13 gives. A code in a `CodeList`
does not say what a dismech node or phenotype *is*. It records a code that a cited
algorithm uses, together with the label that algorithm gives it, in the same way that a
snippet records a sentence. So `codes` is an unbound `Term` list, and
`just check-codelists` checks it against the cited record instead of against a
vocabulary. That check confirms the code was copied from the source; it does not show
that the vocabulary still contains the code. For ICD-10-CM codes, the label is also
compared with the committed term cache.

**Licensing.** HDR UK records are CC BY-SA 4.0 for non-commercial use, or they carry
their own notice in the definition text (OpenSAFELY codelists drawn from NHS Digital
refsets are under the Open Government Licence). The cached records keep that text.
PheKB states no licence, so its cache transcribes only the phenotype page and PDF
algorithm documents, not journal articles.

**Still open.** Whether SNOMED CT identifiers drawn from UK refsets can be
redistributed this way at the scale of a bulk import. The pilot entries carry 109
SNOMED codes. Also open: a vocabulary check for the code systems that have no adapter.
WHO ICD-10 and SNOMED builds exist outside `conf/oak_config.yaml`.

## 21. Proposed ontology edits have a separate registry (2026-11-25)

An upstream mapping correction can be supported before an issue is filed.
Disease mappings and `tracked_issues` express current bindings and ticket
pointers; neither identifies a proposed external edit with its old and new
values. Curation history records sessions rather than a request lifecycle.

Store one independently reviewable edit in `ontology_changes/<id>.yaml`,
using a standalone LinkML schema adapted from ai-gene-review's
`ProposedOntologyChange`. This keeps proposals out of the asserted biological
knowledge graph and avoids adding slots to every disease. `affected_records`
provides links to diseases, groupings and analyses; queries supply the reverse
links without duplicating status. Origin, outbound-request status and local
adoption are separate axes. Source snapshots identify what was verified and
when. Curator confidence is qualitative and never derived from solver scores.

Mapping changes identify both endpoints and their source representation. For
MONDO the requested edit may replace an xref qualifier; a Boomer subclass
hypothesis representing that mapping is not the literal ontology patch.
The first population is the anterior segment dysgenesis ICD-11 qualifier
correction. The registry supports validation, JSON queries and a reviewable
Markdown export; KGCL execution and automatic ticket filing are not implemented.
See the [registry guide](../../ontology_changes/README.md).

Coordinated mapping changes are recorded in `ontology_changes/change_sets/`,
with a `changes` list referencing all atomic edit IDs. Membership is stored once;
reverse links are derived. Each change-set YAML materializes the complete
`before` and `after` lists of mapping assertions, with IDs and labels, so a GitHub reader
can understand the move in one file. The atomic proposals remain authoritative:
a deterministic refresh command populates the view and validation rejects any
disagreement, including labels. A curated justification explains the complete move.
The review view also materializes analysis/source links, affected paths and the
individual member statuses with verification dates. These are checked projections
of the atomic records, not independently maintained status or evidence. The
justification is preserved by refresh and reviewed against the linked sources;
it is not inferred from solver scores. Legacy context-free sets remain valid,
while a populated context must be complete and match the members.
`MAPPING_RESTRUCTURE` supports N-to-M mapping deltas using removals, creations
and predicate changes. `MAPPING_MOVE` is a constrained special case with one
removal and one creation, preserving target and qualifier while changing subject.
The views include withdrawn/introduced assertions rather than unchanged context;
empty sides are valid. Duplicate assertions and remove/add cancellation are
rejected because the set describes one transition, not a sequential edit script.
All atomic lifecycles remain authoritative, so partial upstream application is
visible without an aggregate status. These sets group edits for review; they do
not promise transactional execution or imply concept merges/splits. Those require
explicit operations that this registry does not yet model. The legacy pairwise
shape remains readable; refresh migrates it to the general representation.

## 22. A treatment that failed or did harm is a typed link with its own predicate (2026-11-24)

**Decision.** `TreatmentEffectEnum` has two negative values, `NO_EFFECT` and
`EXACERBATES`. The pathograph draws them as `no_effect_on` and `worsens`; every
other value, and an absent one, still draws `targets`. Both need evidence on the
link, and `supports` is graded against the link as typed, so a paper reporting
that a drug failed is `SUPPORT` for a `NO_EFFECT` link.

**Why.** `graph.py` drew every `target_mechanisms` link as `targets`, so an entry
that curated a drug because it does not work rendered the opposite claim
([#10151](https://github.com/monarch-initiative/dismech/issues/10151)). Entries
reached for `MODULATES` with the denial in prose, or `ACTIVATES` with the harm in
prose ([#10004](https://github.com/monarch-initiative/dismech/issues/10004)).
Environmental and model links already carried their direction in the predicate.

**Rejected.**

- *Infer the sign from `REFUTE` grades.* 23 links carry both `SUPPORT` and
  `REFUTE` evidence, and a refuting trial does not settle which way the link
  should read.
- *Reuse `exacerbates`.* It is in `qc_plugins.CAUSAL_PREDICATES`, so a drug would
  count as the mechanism that explains a phenotype.
- *A `CONTRAINDICATED` value.* A contraindication is a claim about the treatment
  record, not about one link, and stays open on #10151.

**Not settled here.** Existing links were not migrated in bulk. Prose that denies
its link ([#10048](https://github.com/monarch-initiative/dismech/issues/10048))
is reported by `just list-treatment-effects` and repaired entry by entry. KGX
does not export `target_mechanisms`, so no Biolink predicate was chosen.
