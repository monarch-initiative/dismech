# Grouping membership logic in Lean

A Lean 4 model of how [`src/dismech/groupings.py`](../../src/dismech/groupings.py) decides
whether a disease meets a grouping's `membership_criteria`, with proofs of what its answers
mean. It has no dependencies beyond Lean itself.

```bash
just check-grouping-logic
```

This builds the proofs, then compares the model with `groupings.py` on every small case (criteria
up to depth 2, entries with up to three records of a phenotype, up to four nested groupings) and
on every grouping in `kb/`. It takes about a minute and needs
[Lean 4](https://lean-lang.org/install/). It is not part of `just qc` or CI, so run it after
changing how criteria, members or nesting are evaluated.

| File | Contents |
|---|---|
| `GroupingLogic.lean` | The model and its theorems |
| `Main.lean` | Reads cases and prints the model's answers |
| `crosscheck.py` | Compares those answers, and the definitions about nesting, with `groupings.py` |

## What is proved

| Theorem | What it says |
|---|---|
| `eval_sound` | If the verdicts on the leaves are right, SATISFIED and NOT_SATISFIED are right for the whole criterion. An UNKNOWN leaf can hide an answer but not cause a wrong one. |
| `eval_known` | Combining never creates an UNKNOWN, so each one traces back to a leaf. |
| `annotate_mono` | Without negation, adding annotations to an entry never costs it a SATISFIED. With negation it can: an entry that records nothing satisfies every exclusion. |
| `bandsLeaf_sound` | With `min_frequency`, SATISFIED and NOT_SATISFIED are right even if some matching records give no frequency band. Such a record leaves the answer UNKNOWN unless another is frequent enough. |
| `same_without_miss` | `CONFORMS_TO_MODULE` compares only the module, even if the criterion names a node. Whenever that decides a verdict, negated or not, the audit reports a miss. |
| `respects_iff` | Criteria bound the member list. Whatever a SUFFICIENT block accepts must be in it, and nothing a NECESSARY block rejects may be. |
| `necessary_only` | NECESSARY criteria alone identify no members. Even an empty list respects them. |
| `report_sound`, `report_complete` | A contradicted member, a candidate or a criteria conflict always means that the list and the criteria disagree. If there are none, and nothing is UNKNOWN, they agree. |
| `satisfiable_iff` | Some member list respects the criteria exactly when no disease is accepted by one block and rejected by another. |
| `conflict_unsatisfiable`, `settled_without_conflict` | No member list settles a criteria conflict. Listing or dropping the disease settles anything else. |
| `follows_iff` | A child grouping's single-term criterion guarantees its parent's OR of terms exactly when one of those terms is the child's term or an ancestor of it. |
| `walk_iff_member` | Expanding nested groupings yields exactly the diseases listed at any depth, even if the nesting has cycles. |
| `declare_undeclared` | Declaring an undeclared containment gives no grouping a new member and makes no cycle. |

## What is not covered

- **The facts.** The proofs start from what an entry records. They do not check how
  `extract_disease_facts` reads the entry, or that `cache/closure/` matches the ontology.
- **The disease itself.** A verdict is about what the entry records. NOT_SATISFIED can mean that
  nobody has annotated the entry yet.
- **SUBTYPE members.** They are judged on their parent disease's whole entry, so SATISFIED may
  rest on a different subtype.
- **Malformed criteria.** The structural check rejects them, so the model has no place for, say,
  `negated` on a branch.
- **MONDO mappings** of a grouping, which `just grouping-mondo-consistency` checks.
