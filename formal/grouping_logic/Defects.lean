import GroupingLogic

/-!
# Wrong or misleading answers `groupings.py` gives today

`crosscheck.py` reproduces each one in Python and fails when it stops happening, so fixing one
there means deleting it here.

One more has no theorem. The schema and `lint_criterion` accept `negated: true` on an AND, OR or
NOT branch, but `_eval_node` ignores it, so `Criterion` has nowhere to put it.
-/

namespace GroupingLogic

/-! ## The nesting report lists declared nestings as undeclared -/

section NestingReport
variable {G D : Type} {N : Nesting G D} {g k : G}

/-- `compute_nesting_report` lists `k` as contained in `g` with no declared nesting. This is the
case of unequal member sets. Equal ones are listed once, in name order, even if a nesting is
declared the other way round. -/
def Nesting.Undeclared (N : Nesting G D) (g k : G) : Prop :=
  ¬ N.child g k ∧ (∃ d, N.Member k d) ∧ (∀ d, N.Member k d → N.Member g d) ∧
  ∃ d, N.Member g d ∧ ¬ N.Member k d

/-- Everything nested in `g` below the first level is listed, although its nesting is declared step
by step. Testing `¬ N.Reaches g k` in place of `¬ N.child g k` would remove exactly these. -/
theorem deep_nesting_listed_as_undeclared (h : N.Reaches g k) (deep : ¬ N.child g k)
    (some : ∃ d, N.Member k d) (more : ∃ d, N.Member g d ∧ ¬ N.Member k d) : N.Undeclared g k :=
  ⟨deep, some, h.contains, more⟩

end NestingReport

/-! ## Criteria that conflict are reported as a fault in the member list -/

/-- One block puts `d` in the grouping and another keeps it out. Listed, `d` is reported as
contradicted; not listed, it is offered as a candidate. Neither report says that no member list
can respect both blocks, so the criteria or the entry must change instead. -/
theorem conflict_reported_as_membership {D α : Type} {facts : D → α → Prop} {leaf : D → α → Verdict}
    {blocks : List (Block α)} {d : D} (h : ∀ d a, (leaf d a).Claims (facts d a))
    (putsIn : ∃ b ∈ blocks, b.semantics.classifies ∧ b.logic.eval (leaf d) = .sat)
    (keepsOut : ∃ b ∈ blocks, b.semantics.audits ∧ b.logic.eval (leaf d) = .unsat) :
    (∀ M : D → Prop, (M d → Contradicted leaf blocks M d) ∧ (¬ M d → Candidate leaf blocks M d)) ∧
    ¬ ∃ M, Respects facts blocks M := by
  refine ⟨fun M => ⟨(⟨·, keepsOut⟩), (⟨·, putsIn⟩)⟩, fun ⟨M, hM⟩ => ?_⟩
  by_cases hd : M d
  · exact report_sound h (.inl ⟨hd, keepsOut⟩) hM
  · exact report_sound h (.inr ⟨hd, putsIn⟩) hM

/-! ## An unrecorded frequency disappears when another is recorded -/

/-- `_stronger_freq`. A band is its rank, 0 being the most frequent, and `none` is unrecorded. -/
def stronger : Option Nat → Option Nat → Option Nat
  | some a, some b => some (min a b)
  | none, b => b
  | a, none => a

/-- One band against `min_frequency`. -/
def bandVerdict (bound : Nat) : Option Nat → Verdict
  | none => .unknown
  | some r => if r ≤ bound then .sat else .unsat

/-- Two matching phenotypes, one unrecorded and one OCCASIONAL (3), against FREQUENT (2). Merging
the bands and then comparing gives NOT_SATISFIED, but the unrecorded one could be frequent. -/
theorem unrecorded_band_dropped :
    bandVerdict 2 ([none, some 3].foldl stronger none) = .unsat ∧
    Verdict.any ([none, some 3].map (bandVerdict 2)) = .unknown := by decide

/-- Comparing each band and then combining, as an OR does, is sound. -/
theorem compare_then_combine_sound {β : Type} {actual : β → Nat} {band : β → Option Nat}
    (h : ∀ x r, band x = some r → actual x = r) (bound : Nat) (xs : List β) :
    (Verdict.any (xs.map fun x => bandVerdict bound (band x))).Claims
      (∃ x ∈ xs, actual x ≤ bound) := by
  refine Verdict.Claims.any fun x _ => ?_
  cases hb : band x with
  | none => simp [bandVerdict, Verdict.Claims]
  | some r => simp [bandVerdict, Verdict.Claims, h x r hb]

/-! ## The module-anchor advisory is silent on negated leaves -/

/-- A `module#Node` reference. -/
structure Ref where
  module : String
  node : String
  deriving DecidableEq

/-- CONFORMS_TO_MODULE as evaluated: only the module is compared. -/
def moduleLeaf (entry : List Ref) (r : Ref) : Verdict :=
  if ∃ e ∈ entry, e.module = r.module then .sat else .unsat

/-- The same leaf with the node compared as well (`anchor_exact`). -/
def nodeLeaf (entry : List Ref) (r : Ref) : Verdict := if r ∈ entry then .sat else .unsat

/-- Ignoring the node is lenient, as documented, for a criterion without negation. -/
theorem module_match_lenient (entry : List Ref) (c : Criterion Ref) (hc : c.Positive) :
    c.eval (nodeLeaf entry) ≤ c.eval (moduleLeaf entry) := by
  refine c.eval_mono (fun r => ?_) hc
  by_cases hr : r ∈ entry
  · have : ∃ e ∈ entry, e.module = r.module := ⟨r, hr, rfl⟩
    simp [moduleLeaf, this, Verdict.le_def]
  · simp [nodeLeaf, hr, Verdict.le_def]

/-- On a negated leaf it is strict instead: the criterion excludes node A, the entry conforms at
node B, and the entry fails. `leaf_anchor_miss` skips negated leaves by design, so no report shows
that the verdict turned on the node. -/
theorem module_match_strict_when_negated :
    let c : Criterion Ref := .leaf ⟨"m", "A"⟩ true
    c.eval (moduleLeaf [⟨"m", "B"⟩]) = .unsat ∧ c.eval (nodeLeaf [⟨"m", "B"⟩]) = .sat := by
  simp [Criterion.eval, moduleLeaf, nodeLeaf, Verdict.negate]

end GroupingLogic
