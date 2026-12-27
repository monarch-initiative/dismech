# The AOP–dismech scope boundary, and a plan for representing AOPs

*Status: proposal, for review and editing. Nothing here has been executed.*

## Context

`kb/disorders/Contact_Dermatitis.yaml` includes the OECD skin-sensitization battery, which
aligns to Key Events in AOP #40. That is five TG 442D methods, four TG 442E, the mouse
local lymph node assay, two TG 406 guinea pig methods and four integration models, added
between 28 October and 5 November 2026 across issues #15944, #16068, #16259, #16338 and
#16340, and completed by #23843, which adds the three TG 442C *in chemico* methods (DPRA,
ADRA, kDPRA). Those three had been recorded as uncurated since 29 October for two reasons
that both lapsed: the node they measure, `Covalent hapten-protein adduct formation`, was
added two days later under #16068, and the
`CELL_FREE` model type proposed for them in #16010 was not stalled but closed without
merging on 2026-12-23, with the question moved to NAMO. They take
`experimental_model_type: OTHER` in the meantime. The curation was careful, but one
artefact of it is misframed.

AOP 40 exists to support **chemical safety risk assessment and the uptake of new approach
methodologies**. A dismech entry exists to characterize a **disease**, in order to prevent
and treat it. These are different purposes, and AOP 40's adverse outcome — KE 827
*sensitisation, skin* — is where the difference shows: it is the point at which a chemical
is classified a sensitizer, not a step in a patient's pathophysiology. The committed
AOP-Wiki snapshot shows this structurally. KE 827 is the only event in AOP 40 with no
event components at all (`ecs: []`, `cell_term: null`, `organ_term: null`), where its
molecular initiating event (KE 396) and KE 272 are each specified in GO, CL and CHEBI
terms.

The entry nevertheless carries a discussion, `no_node_for_integrated_outcome_prediction`,
typed `KNOWLEDGE_GAP` — which in this repository means *evidence is absent* — ending:

> Should the entry carry a sensitization-outcome node?

Nothing is absent. AOP 40 stops roughly where the disease starts: its adverse outcome is
completed induction, an asymptomatic acquired susceptibility, while contact dermatitis is
the elicitation reaction on re-exposure. The boundary falls on an edge the entry already
carries, `Allergen-specific T-cell priming → Re-exposure-driven effector T-cell
recruitment`. Left standing as a gap, the obvious way for the next curator to close it is
to add the adverse-outcome node, which is what should not happen.

**Intended outcome:** the scope boundary is recorded where the next curator meets it, the
sibling modelling questions are typed honestly, the unresolved question about hazard
models is filed where conventions are argued, and the larger question of representing AOPs
in dismech gets a written proposal rather than an ad-hoc schema change.

## Step 1 — Rewrite the discussion

In `kb/disorders/Contact_Dermatitis.yaml`, at `discussion_id:
no_node_for_integrated_outcome_prediction`:

- `kind: KNOWLEDGE_GAP` → `kind: INTERPRETATION`. That is the only `DiscussionKindEnum`
  value that fits a modelling-scope question: "a discussion about how to interpret
  existing evidence or model an edge".
- Add `status: RESOLVED`, `resolved_date`, and a `resolution_note`.
- Keep `discussion_id` — three `computational_models` records cite it by name — and keep
  `attaches_to` and both evidence items. They still support the claim that the models'
  outputs are outcome-level, which becomes the premise of the answer rather than the
  statement of a gap.

Rewrite `prompt` to pose the scope question rather than the node question, and `rationale`
to carry the argument: AOP purpose against disease-entry purpose; KE 827 having no event
components; induction against elicitation, and where that boundary falls on the chain the
entry already has. Note that the battery straddles the boundary and the entry already
spans it — TG 442C, 442D and 442E all map to induction-side nodes, while the two TG 406
guinea pig methods map to `Re-exposure-driven effector T-cell recruitment`, because what
they score is the challenge-patch reaction.

The `resolution_note` states the decision: no adverse-outcome node, and the four
integration models stay unlinked, because no node in a disease entry is the right owner
for a statement about a chemical.

## Step 2 — Retype the two sibling modelling discussions

All three `no_node_for_*` discussions in the corpus are in this one file, and all three
are typed `KNOWLEDGE_GAP`. The prefix is the tell: each asks whether the entry *should
carry a node*, which is a modelling decision rather than missing evidence.

- `no_node_for_non_covalent_metal_initiation` → `INTERPRETATION`, left open. The
  nickel and cobalt TLR4 mechanism is published and already cited in the discussion
  (PMID:20711192); what is unresolved is whether the entry models it as a separate
  initiating route.
- `no_node_for_hapten_driven_keratinocyte_activation` → `INTERPRETATION`. Already
  `RESOLVED` on 2026-11-01; retype only, leaving its `resolution_note` untouched.

Three discussions keep `KNOWLEDGE_GAP`, because each names something nobody has
established: `unidentified_proximal_route_to_hapten_inflammasome_activation`,
`unresolved_human_priming_antigen_presenting_cell`, and
`no_reproducible_hla_basis_for_hapten_susceptibility`.

## Step 3 — Record the decision

`docs/explanation/design-decisions.md` has no AOP entry; §6e covers only the citation of
test guidelines. Add a numbered section recording the purpose distinction and what follows
from it:

1. An AOP's adverse outcome is a regulatory classification endpoint, not a missing
   pathograph node.
2. A correspondence to an AOP is an alignment, not an import.
3. A model that predicts a property of a chemical has no mechanism node to attach to.

Cross-reference §6e, and the finding in #10687 that an AOP is provenance rather than a
mechanism boundary — so any mapping between AOPs and dismech modules is many-to-many, and
a count of AOPs is not a count of mechanisms.

Add a short section to `projects/AOP_40_SKIN_SENSITIZATION.md` as well. That page is the
AOP-40 use case's home and currently records the assay-to-Key-Event table without the
purpose distinction.

## Step 4 — File the question about hazard-prediction models

Whether a model that predicts a chemical's hazard belongs in `computational_models` on a
disease entry at all is a cross-entry convention question, so it belongs in an issue
labelled `schema` and `discussion`, cross-linked from #18328 and from the rewritten
discussion.

The corpus is already inconsistent, and that contrast is the useful part of the issue:

| Model | Links to a node? | What its state variables are |
|---|---|---|
| SARA, SARA-ICE, SSPM, Derek/kNN (`Contact_Dermatitis`) | no | properties of a chemical or formulation |
| IEUBK lead biokinetic model (`Lead_Poisoning`) | yes — `Lead absorption`, `Systemic lead distribution` | absorbed dose in a child, so it defensibly recapitulates those steps |
| SAR/QSAR phospholipidosis models (`drug_induced_phospholipidosis`) | yes — `MEASURES` against `Intralysosomal Phospholipid Accumulation` at `MOLECULAR` scale | chemical substructures and descriptors; it measures nothing in a cell |

A candidate discriminator, offered for discussion rather than as a ruling: whether the
model's state variables are biological quantities of the patient or properties of the
substance. On that reading the IEUBK link is sound and the QSAR link is the same category
error as linking SARA to a mechanism node would be. Regulatory provenance alone clearly
does not disqualify a model, since IEUBK is itself a regulatory model.

These three were found by a regex scan over `computational_models` prose, so the table is
a lower bound rather than a census, and the issue should say so.

## Step 5 — A written proposal for representing AOPs in dismech

This step delivers a proposal for discussion, not an implementation. #18328 already
enumerates eighteen prose cross-references across seven files carrying eleven identifiers
(AOP 12, 39, 40, 552 and 558; Key Events 188, 396, 398, 693 and 826; KER 833) with nothing
checking any of them, and carries a comment from Ginnie dated 2026-11-17 saying she has
further thoughts on how AOPs should be included. Post the proposal there, summarize it on
#10272, which tracks the nine open AOP schema questions, and record it in
`projects/AOP_EMOD_ALIGNMENT.md` beside the questions it answers — that page explicitly
defers adoption decisions to their own issues.

It should cover:

1. **A Key Event cross-reference slot** (#10272 question 1) on `Pathophysiology`, and
   whether a Key Event Relationship cross-reference belongs on `downstream[]`.
   Many-to-many, per #10687.
2. **Where an adverse-outcome correspondence attaches** (#10272 question 2). Step 1
   answers this: at the entry, as a framework boundary, or not at all — never as a node.
3. **Prefix declaration** (#10272 question 3) — `aop`, `aop.events`, `aop.relationships`
   and `aop.stressor`, all registered in Bioregistry with pattern `^\d+$`. Declaring a
   prefix is separable from citing AOP-Wiki as evidence, which stays blocked for want of a
   fetcher and a cacheable body to substring-match against, as `OECDTG:` is under §6e.
4. **Validation**, offline and cache-first as every other prefix is, against a committed
   dated extract of the `aop-wiki-cli` cache. The `aop-wiki` skill forbids download or
   parsing code in dismech; `scripts/aop_dismech_crosswalk.py` is the sanctioned pattern
   for reading that cache.
5. **A UI view**, modelled on the mechanism browser (`app/mechanisms/`, documented in
   `docs/mechanism-browser.md`), which already solves the same shape: an index built at
   page-build time that joins an external framework's nodes to dismech nodes, with the
   derived `data.js` never committed from a curation PR.

Ground the proposal in a real correspondence rather than an abstract design. Run:

```bash
python scripts/aop_dismech_crosswalk.py --data-dir <aop-data> --date 10-03-2026 \
    --aop 40 --entry Contact_Dermatitis
```

It reports, per Key Event, which pathophysiology nodes and phenotypes match and on what
basis — term binding, `conforms_to`, label, or name — and whether each node's
`biological_scale` agrees with the Event's level of biological organization. It needs an
`aop-wiki-cli` data directory holding the 10-03-2026 cache. If that is not available, say
so in the proposal rather than hand-writing the table: only a small test extract is
committed, under `tests/data/aop_crosswalk/outputs/cache/10-03-2026/`.

## Verification

Steps 1 and 2 are the only ones that touch `kb/`. Evidence is unchanged by them, so
snippet counts should match the 197 snippets and 220 titles the 30 November history record
reports.

```bash
just validate kb/disorders/Contact_Dermatitis.yaml
just count-verified-snippets kb/disorders/Contact_Dermatitis.yaml
just check-enum-values kb/disorders/Contact_Dermatitis.yaml
just check-entity-refs kb/disorders/Contact_Dermatitis.yaml
just check-duplicate-keys kb/disorders/Contact_Dermatitis.yaml
just check-block-scalar-comments kb/disorders/Contact_Dermatitis.yaml
just check-snippet-grading kb/disorders/Contact_Dermatitis.yaml
just validate-disorders kb/disorders/Contact_Dermatitis.yaml   # once, at the end
```

`check-enum-values` is the gate that matters for the retyping. `INTERPRETATION` is a live
`DiscussionKindEnum` value and `RESOLVED` a live `DiscussionStatusEnum` value; both were
confirmed against `src/dismech/schema/dismech.yaml`.

The change then needs a `history/disorders/Contact_Dermatitis/` record, scaffolded with
`just new-history --kind disorder --slug Contact_Dermatitis --event EDIT --outcome
changed`, whose `details` record the scope argument, the three retypings, and the issue
number from step 4.

## Out of scope

- **Rewording the four `computational_models` notes.** Each says the entry "has no
  adverse-outcome node to attach that to", which stays literally true under the new
  framing. Whether to reframe them from a statement of a lack into a statement of scope is
  a separate call.
- **A corpus audit of the other twenty-five or so `kb/` files mentioning AOPs or key
  events.** #18328 already enumerates the cross-references, and a scope-framing audit has
  nothing to audit against until the design decision in step 3 exists.
- **Any schema or `app/` code.** Step 5 is a proposal.
- **#15944**, still open, which asks to carry the skin-sensitization AOP work beyond
  `Contact_Dermatitis`. The scope boundary changes what that issue should do, which is
  worth a comment on it rather than work here.
