# Grouping membership logic in Lean

A Lean 4 model of how [`src/dismech/groupings.py`](../../src/dismech/groupings.py) decides
whether a disease meets a grouping's `membership_criteria`, with proofs of what its answers
mean. It has no dependencies beyond Lean itself.

```bash
just check-grouping-logic
```

This builds the proofs, then runs the model and `groupings.py` on the same inputs: every
criterion up to depth 2 with at most two operands per branch, every way to nest four
groupings, and every grouping in `kb/`. It takes under a minute and needs
[Lean 4](https://lean-lang.org/install/). It is not part of `just qc` or CI, so run it after
changing how criteria, members or candidates are evaluated.

| File | Contents |
|---|---|
| `GroupingLogic.lean` | The model and its theorems |
| `Defects.lean` | Wrong or misleading answers the code gives today |
| `Main.lean` | Reads cases and prints the model's answers |
| `crosscheck.py` | Compares those answers with `groupings.py` |

## What is proved

| Theorem | What it says |
|---|---|
| `eval_sound` | If the verdicts on the leaves are right, SATISFIED and NOT_SATISFIED are right for the whole criterion. An UNKNOWN leaf can hide an answer but not cause a wrong one. |
| `eval_known` | Combining never creates an UNKNOWN, so each one traces back to a leaf. |
| `annotate_mono` | Without negation, adding annotations to an entry never costs it a SATISFIED. With negation it can: an entry that records nothing satisfies every exclusion. |
| `respects_iff` | Criteria bound the member list. Whatever a SUFFICIENT block accepts must be in it, and nothing a NECESSARY block rejects may be. |
| `necessary_only` | NECESSARY criteria alone identify no members. Even an empty list respects them. |
| `report_sound`, `report_complete` | A contradicted member or a candidate always means that the list and the criteria disagree. If there are none, and nothing is UNKNOWN, they agree. |
| `satisfiable_iff` | Some member list respects the criteria exactly when no disease is accepted by one block and rejected by another. |
| `follows_iff` | A child grouping's single-term criterion guarantees its parent's OR of terms exactly when one of those terms is the child's term or an ancestor of it. |
| `walk_iff_member` | Expanding nested groupings yields exactly the diseases listed at any depth, even if the nesting has cycles. |

## What the code gets wrong

| Name in `Defects.lean` | What happens |
|---|---|
| `conflict_reported_as_membership` | If one block accepts a disease and another rejects it, the disease is reported as contradicted when listed and as a candidate when not. Nothing says that the blocks conflict. |
| `deep_nesting_listed_as_undeclared` | The nesting report lists a grouping nested two or more levels down as an undeclared containment. |
| `unrecorded_band_dropped` | With `min_frequency`, a matching phenotype with no recorded frequency is ignored if another has one, so the verdict can be NOT_SATISFIED where UNKNOWN is right. |
| `module_match_strict_when_negated` | A negated `CONFORMS_TO_MODULE` leaf rejects an entry that conforms to the module at a different node, and no report shows it. |
| `negated_branch_ignored` (Python only) | `negated: true` on an AND, OR or NOT branch passes validation and has no effect. |

When one of these is fixed, `crosscheck.py` says so and fails until its entry is removed there
and in `Defects.lean`.

## What is not covered

- **The facts.** The proofs take each leaf's verdict as given. They do not check how
  `extract_disease_facts` reads an entry, or that `cache/closure/` matches the ontology.
- **The disease itself.** A verdict is about what the entry records. NOT_SATISFIED can mean that
  nobody has annotated the entry yet.
- **SUBTYPE members.** They are judged on their parent disease's whole entry, so SATISFIED may
  rest on a different subtype.
- **MONDO mappings** of a grouping, which `just grouping-mondo-consistency` checks.
