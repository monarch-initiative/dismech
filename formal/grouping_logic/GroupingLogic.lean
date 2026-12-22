/-!
# The logic of disease groupings

A grouping in `kb/groupings/` lists its members and may state `membership_criteria`.
`src/dismech/groupings.py` evaluates those criteria on every disease entry and reports where
the list and the criteria disagree. This file models that logic and proves what its answers
mean. Definitions name the Python they transcribe, and `crosscheck.py` runs both on the
same inputs.
-/

namespace GroupingLogic

/-! ## 1. Evaluating a criterion -/

/-- `Satisfaction`: SATISFIED, NOT_SATISFIED, UNKNOWN. -/
inductive Verdict | sat | unsat | unknown
  deriving DecidableEq

namespace Verdict

/-- `Satisfaction.negate` -/
def negate : Verdict → Verdict
  | sat => unsat
  | unsat => sat
  | unknown => unknown

/-- `_combine_and` -/
def all (vs : List Verdict) : Verdict :=
  if vs = [] then unknown
  else if unsat ∈ vs then unsat
  else if unknown ∈ vs then unknown
  else sat

/-- `_combine_or` -/
def any (vs : List Verdict) : Verdict :=
  if vs = [] then unknown
  else if sat ∈ vs then sat
  else if unknown ∈ vs then unknown
  else unsat

/-- What a verdict on the statement `p` asserts. UNKNOWN asserts nothing. -/
def Claims (v : Verdict) (p : Prop) : Prop := (v = sat → p) ∧ (v = unsat → ¬ p)

/-- `v ≤ w`: going from `v` to `w` loses no SATISFIED and gains no NOT_SATISFIED. -/
instance : LE Verdict := ⟨fun v w => (v = sat → w = sat) ∧ (w = unsat → v = unsat)⟩

theorem le_def {v w : Verdict} : v ≤ w ↔ (v = sat → w = sat) ∧ (w = unsat → v = unsat) := .rfl

theorem known (v : Verdict) : v = sat ∨ v = unsat ∨ v = unknown := by cases v <;> simp

variable {β : Type} {xs : List β} {f g : β → Verdict} {v w : Verdict} {p : Prop} {P : β → Prop}

theorem negate_eq_sat : v.negate = sat ↔ v = unsat := by cases v <;> decide
theorem negate_eq_unsat : v.negate = unsat ↔ v = sat := by cases v <;> decide
theorem negate_eq_unknown : v.negate = unknown ↔ v = unknown := by cases v <;> decide

theorem all_eq_sat : all (xs.map f) = sat ↔ xs ≠ [] ∧ ∀ x ∈ xs, f x = sat := by
  have := fun x => known (f x); cases xs <;> simp [all] <;> grind
theorem all_eq_unsat : all (xs.map f) = unsat ↔ ∃ x ∈ xs, f x = unsat := by
  cases xs <;> simp [all] <;> grind
theorem any_eq_sat : any (xs.map f) = sat ↔ ∃ x ∈ xs, f x = sat := by
  cases xs <;> simp [any] <;> grind
theorem any_eq_unsat : any (xs.map f) = unsat ↔ xs ≠ [] ∧ ∀ x ∈ xs, f x = unsat := by
  have := fun x => known (f x); cases xs <;> simp [any] <;> grind
theorem all_known (hne : xs ≠ []) (h : ∀ x ∈ xs, f x ≠ unknown) : all (xs.map f) ≠ unknown := by
  cases xs <;> simp [all] at * <;> grind
theorem any_known (hne : xs ≠ []) (h : ∀ x ∈ xs, f x ≠ unknown) : any (xs.map f) ≠ unknown := by
  cases xs <;> simp [any] at * <;> grind

theorem Claims.negate (h : v.Claims p) : v.negate.Claims (¬ p) := by
  simp only [Claims, negate_eq_sat, negate_eq_unsat] at *; grind
theorem Claims.all (h : ∀ x ∈ xs, (f x).Claims (P x)) :
    (all (xs.map f)).Claims (∀ x ∈ xs, P x) := by
  simp only [Claims, all_eq_sat, all_eq_unsat] at *; grind
theorem Claims.any (h : ∀ x ∈ xs, (f x).Claims (P x)) :
    (any (xs.map f)).Claims (∃ x ∈ xs, P x) := by
  simp only [Claims, any_eq_sat, any_eq_unsat] at *; grind

theorem all_mono (h : ∀ x ∈ xs, f x ≤ g x) : all (xs.map f) ≤ all (xs.map g) := by
  simp only [le_def, all_eq_sat, all_eq_unsat] at *; grind
theorem any_mono (h : ∀ x ∈ xs, f x ≤ g x) : any (xs.map f) ≤ any (xs.map g) := by
  simp only [le_def, any_eq_sat, any_eq_unsat] at *; grind

end Verdict

/-- `LogicalCriterionOperatorEnum` -/
inductive Op | and | or | not

/-- A `LogicalCriterion`. A branch has no `negated` field: `lint_criterion` rejects one. -/
inductive Criterion (α : Type) where
  | leaf (atom : α) (negated : Bool)
  | branch (op : Op) (operands : List (Criterion α))

namespace Criterion

variable {α : Type} {leaf leaf' : α → Verdict} {p : α → Prop}

/-- `_eval_node`, given the verdict on each leaf before `negated` is applied. -/
def eval (leaf : α → Verdict) : Criterion α → Verdict
  | .leaf a negated => if negated then (leaf a).negate else leaf a
  | .branch .and cs => .all (cs.map (eval leaf))
  | .branch .or cs => .any (cs.map (eval leaf))
  | .branch .not cs => (Verdict.all (cs.map (eval leaf))).negate

/-- What the criterion says, given which atoms are true. -/
def Holds (p : α → Prop) : Criterion α → Prop
  | .leaf a negated => if negated then ¬ p a else p a
  | .branch .and cs => ∀ c ∈ cs, Holds p c
  | .branch .or cs => ∃ c, ∃ _ : c ∈ cs, Holds p c
  | .branch .not cs => ¬ ∀ c ∈ cs, Holds p c

/-- What `lint_criterion` adds to the type: every branch has an operand. -/
def Linted : Criterion α → Prop
  | .leaf _ _ => True
  | .branch _ cs => cs ≠ [] ∧ ∀ c ∈ cs, Linted c

/-- `P` holds of every leaf, negated or not. -/
def Each (P : α → Prop) : Criterion α → Prop
  | .leaf a _ => P a
  | .branch _ cs => ∀ c ∈ cs, Each P c

/-- No NOT branch and no negated leaf. -/
def Positive : Criterion α → Prop
  | .leaf _ negated => negated = false
  | .branch op cs => op ≠ .not ∧ ∀ c ∈ cs, Positive c

/-- **Evaluation is sound.** If the leaf verdicts are right, so is the verdict on the whole
criterion. An UNKNOWN leaf can hide an answer but cannot cause a wrong one. -/
theorem eval_sound (h : ∀ a, (leaf a).Claims (p a)) :
    ∀ c : Criterion α, (c.eval leaf).Claims (c.Holds p)
  | .leaf a negated => by
    cases negated <;> simp [eval, Holds, h a, (h a).negate]
  | .branch op cs => by
    have ih : ∀ c ∈ cs, (c.eval leaf).Claims (c.Holds p) := fun c _ => eval_sound h c
    cases op
    · simpa [eval, Holds] using Verdict.Claims.all ih
    · simpa [eval, Holds] using Verdict.Claims.any ih
    · simpa [eval, Holds] using (Verdict.Claims.all ih).negate

/-- **Combining never creates an UNKNOWN.** If every leaf verdict is settled, so is the verdict on
any linted criterion. -/
theorem eval_known (h : ∀ a, leaf a ≠ .unknown) :
    ∀ c : Criterion α, c.Linted → c.eval leaf ≠ .unknown
  | .leaf a negated, _ => by
    cases negated <;> simp [eval, Verdict.negate_eq_unknown, h a]
  | .branch op cs, hc => by
    simp only [Linted] at hc
    have ih : ∀ c ∈ cs, c.eval leaf ≠ .unknown := fun c hm => eval_known h c (hc.2 c hm)
    cases op
    · simpa [eval] using Verdict.all_known hc.1 ih
    · simpa [eval] using Verdict.any_known hc.1 ih
    · simpa [eval, Verdict.negate_eq_unknown] using Verdict.all_known hc.1 ih

/-- Leaves that agree give the same verdict. -/
theorem eval_congr {P : α → Prop} (h : ∀ a, P a → leaf a = leaf' a) :
    ∀ c : Criterion α, c.Each P → c.eval leaf = c.eval leaf'
  | .leaf a _, hc => by simp only [Each] at hc; simp [eval, h a hc]
  | .branch op cs, hc => by
    simp only [Each] at hc
    have ih : cs.map (eval leaf) = cs.map (eval leaf') :=
      List.map_congr_left fun c hm => eval_congr h c (hc c hm)
    cases op <;> simp only [eval, ih]

/-- **Without negation, better leaves never give a worse verdict.** -/
theorem eval_mono (h : ∀ a, leaf a ≤ leaf' a) :
    ∀ c : Criterion α, c.Positive → c.eval leaf ≤ c.eval leaf'
  | .leaf a negated, hc => by
    simp only [Positive] at hc; simpa [eval, hc] using h a
  | .branch op cs, hc => by
    simp only [Positive] at hc
    have ih : ∀ c ∈ cs, c.eval leaf ≤ c.eval leaf' := fun c hm => eval_mono h c (hc.2 c hm)
    cases op
    · simpa [eval] using Verdict.all_mono ih
    · simpa [eval] using Verdict.any_mono ih
    · exact absurd rfl hc.1

end Criterion

/-! ## 2. Evaluating a leaf

`entry` is what a disease entry records. A leaf is about the entry, not the disease: silence
counts as "no". For ontology terms, `le a t` means that `a` is `t` or a descendant of it. -/

section Terms
variable {T : Type} {le : T → T → Prop} {closure : T → Option (List T)}

/-- What an HP or GO leaf asks: the entry records `t` or something below it. -/
def Records (le : T → T → Prop) (entry : List T) (t : T) : Prop := ∃ a ∈ entry, le a t

/-- **When a parent's OR of terms follows from a child's single term `t`.** Every entry that
records `t` records one of `ts` exactly when some term of `ts` is `t` or an ancestor of it. -/
theorem follows_iff (refl : ∀ a, le a a) (trans : ∀ a b c, le a b → le b c → le a c)
    (t : T) (ts : List T) :
    (∀ entry, Records le entry t → ∃ s ∈ ts, Records le entry s) ↔ ∃ s ∈ ts, le t s := by
  constructor
  · intro h
    obtain ⟨s, hs, a, ha, hle⟩ := h [t] ⟨t, by simp, refl t⟩
    exact ⟨s, hs, by simpa [List.mem_singleton.1 ha] using hle⟩
  · rintro ⟨s, hs, hts⟩ entry ⟨a, ha, hat⟩
    exact ⟨s, hs, a, ha, trans _ _ _ hat hts⟩

variable [DecidableEq T]

/-- The HP and GO cases of `_eval_leaf`. `closure` is `term_closure`; `none` is not cached. -/
def termLeaf (closure : T → Option (List T)) (entry : List T) (t : T) : Verdict :=
  match closure t with
  | none => .unknown
  | some below => if ∃ a ∈ entry, a ∈ below then .sat else .unsat

theorem termLeaf_sound (h : ∀ t below, closure t = some below → ∀ a, a ∈ below ↔ le a t)
    (entry : List T) (t : T) : (termLeaf closure entry t).Claims (Records le entry t) := by
  unfold termLeaf Records
  split
  · simp [Verdict.Claims]
  · next below hb => simp only [← h t below hb]; split <;> simp_all [Verdict.Claims]

/-- Without negation, annotating an entry further never costs it a SATISFIED. -/
theorem annotate_mono {entry entry' : List T} (h : ∀ a ∈ entry, a ∈ entry') (c : Criterion T)
    (hc : c.Positive) : c.eval (termLeaf closure entry) ≤ c.eval (termLeaf closure entry') := by
  refine Criterion.eval_mono (fun t => ?_) c hc
  unfold termLeaf
  split <;> simp [Verdict.le_def] <;> grind

/-- With negation it can: an entry that records nothing satisfies every exclusion. -/
theorem silence_satisfies_negation {t : T} {below : List T} (h : closure t = some below) :
    (Criterion.leaf t true).eval (termLeaf closure []) = .sat := by
  simp [Criterion.eval, termLeaf, h, Verdict.negate]

end Terms

/-- One matching phenotype record against `min_frequency`. A band is its rank, 0 being the most
frequent, and `none` is a record that gives no band. -/
def bandVerdict (bound : Nat) : Option Nat → Verdict
  | none => .unknown
  | some r => if r ≤ bound then .sat else .unsat

/-- The HAS_PHENOTYPE case of `_eval_leaf` with a `min_frequency`, given the band of each matching
record. -/
def bandsLeaf (bound : Nat) (bands : List (Option Nat)) : Verdict :=
  if bands = [] then .unsat else .any (bands.map (bandVerdict bound))

/-- **A record without a band leaves the answer open** unless another is frequent enough. -/
theorem bandsLeaf_sound {β : Type} {actual : β → Nat} {band : β → Option Nat}
    (h : ∀ x r, band x = some r → actual x = r) (bound : Nat) (xs : List β) :
    (bandsLeaf bound (xs.map band)).Claims (∃ x ∈ xs, actual x ≤ bound) := by
  have each : ∀ x ∈ xs, (bandVerdict bound (band x)).Claims (actual x ≤ bound) := by
    intro x _
    cases hb : band x with
    | none => simp [bandVerdict, Verdict.Claims]
    | some r => simp [bandVerdict, Verdict.Claims, h x r hb]
  cases xs with
  | nil => simp [bandsLeaf, Verdict.Claims]
  | cons x xs => simpa [bandsLeaf, Function.comp_def] using Verdict.Claims.any each

/-- A `module#Node` reference. A criterion that names no node has none to ignore. -/
structure Ref where
  module : String
  node : String
  deriving DecidableEq

/-- The CONFORMS_TO_MODULE case of `_eval_leaf`: only the module is compared. -/
def moduleLeaf (entry : List Ref) (r : Ref) : Verdict :=
  if ∃ e ∈ entry, e.module = r.module then .sat else .unsat

/-- The same with `anchor_exact`: the node is compared as well. -/
def nodeLeaf (entry : List Ref) (r : Ref) : Verdict := if r ∈ entry then .sat else .unsat

/-- `leaf_anchor_miss`: the entry conforms to the module, but not at the node. -/
abbrev Miss (entry : List Ref) (r : Ref) : Prop := (∃ e ∈ entry, e.module = r.module) ∧ r ∉ entry

/-- **No verdict turns on an ignored node unless a miss is reported.** -/
theorem same_without_miss (entry : List Ref) (c : Criterion Ref)
    (h : c.Each fun r => ¬ Miss entry r) :
    c.eval (moduleLeaf entry) = c.eval (nodeLeaf entry) := by
  refine c.eval_congr (fun r hr => ?_) h
  have : r ∈ entry → ∃ e ∈ entry, e.module = r.module := fun hm => ⟨r, hm, rfl⟩
  unfold moduleLeaf nodeLeaf; grind

/-! ## 3. Necessary and sufficient criteria -/

/-- `criteria_semantics` -/
inductive Semantics | necessary | sufficient | necessaryAndSufficient
  deriving DecidableEq

/-- Member ⇒ criteria. -/
def Semantics.audits (s : Semantics) : Bool := s ≠ .sufficient
/-- Criteria ⇒ member. -/
def Semantics.classifies (s : Semantics) : Bool := s ≠ .necessary

/-- One entry of `membership_criteria`. -/
structure Block (α : Type) where
  semantics : Semantics
  logic : Criterion α

section Membership
variable {D α : Type} (facts : D → α → Prop) (leaf : D → α → Verdict)
  (blocks : List (Block α)) (M : D → Prop) (d : D)

/-- The criteria put `d` in the grouping. -/
def Forced : Prop := ∃ b ∈ blocks, b.semantics.classifies ∧ b.logic.Holds (facts d)
/-- The criteria do not keep `d` out. -/
def Allowed : Prop := ∀ b ∈ blocks, b.semantics.audits → b.logic.Holds (facts d)

/-- The member list `M` makes every block's implication true. -/
def Respects : Prop := ∀ b ∈ blocks,
  (b.semantics.audits → ∀ d, M d → b.logic.Holds (facts d)) ∧
  (b.semantics.classifies → ∀ d, b.logic.Holds (facts d) → M d)

/-- Some block makes `d` a member. -/
abbrev Accepted : Prop := ∃ b ∈ blocks, b.semantics.classifies ∧ b.logic.eval (leaf d) = .sat
/-- Some block rules `d` out. -/
abbrev Rejected : Prop := ∃ b ∈ blocks, b.semantics.audits ∧ b.logic.eval (leaf d) = .unsat

/-- `evaluate_grouping` returns NOT_SATISFIED for the listed disease `d`. -/
abbrev Contradicted : Prop := M d ∧ Rejected leaf blocks d
/-- `find_candidate_members` returns `d`. -/
abbrev Candidate : Prop := ¬ M d ∧ Accepted leaf blocks d ∧ ¬ Rejected leaf blocks d
/-- `find_criteria_conflicts` returns `d`. -/
abbrev Conflict : Prop := Accepted leaf blocks d ∧ Rejected leaf blocks d

variable {facts leaf blocks M d}

/-- **Criteria bound the member list from both sides.** -/
theorem respects_iff : Respects facts blocks M ↔
    ∀ d, (Forced facts blocks d → M d) ∧ (M d → Allowed facts blocks d) := by
  unfold Respects Forced Allowed; grind

/-- Some member list respects the criteria iff they never force in a disease they keep out. -/
theorem satisfiable_iff :
    (∃ M, Respects facts blocks M) ↔ ∀ d, Forced facts blocks d → Allowed facts blocks d := by
  simp only [respects_iff]
  exact ⟨fun ⟨_, h⟩ d hf => (h d).2 ((h d).1 hf), fun h => ⟨_, fun d => ⟨id, h d⟩⟩⟩

/-- NECESSARY criteria alone classify nothing: even the empty list respects them. -/
theorem necessary_only (h : ∀ b ∈ blocks, b.semantics = .necessary) :
    Respects facts blocks fun _ => False := by
  intro b hb; simp [h b hb, Semantics.classifies]

/-- **Every report is right.** A contradicted member, a candidate or a conflict means that the
list and the criteria disagree. -/
theorem report_sound (h : ∀ d a, (leaf d a).Claims (facts d a))
    (hr : Contradicted leaf blocks M d ∨ Candidate leaf blocks M d ∨ Conflict leaf blocks d) :
    ¬ Respects facts blocks M := by
  have key := fun b : Block α => Criterion.eval_sound (h d) b.logic
  unfold Respects Verdict.Claims at *; grind

/-- **Together they miss nothing.** With nothing UNKNOWN and nothing reported, they agree. -/
theorem report_complete (h : ∀ d a, (leaf d a).Claims (facts d a))
    (hk : ∀ d, ∀ b ∈ blocks, b.logic.eval (leaf d) ≠ .unknown)
    (hr : ∀ d, ¬ Contradicted leaf blocks M d ∧ ¬ Candidate leaf blocks M d ∧
      ¬ Conflict leaf blocks d) : Respects facts blocks M := by
  have key := fun d (b : Block α) => Criterion.eval_sound (h d) b.logic
  have cases := fun d (b : Block α) => Verdict.known (b.logic.eval (leaf d))
  unfold Respects Verdict.Claims at *; grind

/-- **No member list settles a conflict.** `--strict` counts only those found both with
`moduleLeaf` and with `nodeLeaf`, which are real whichever reading is right. -/
theorem conflict_unsatisfiable (h : ∀ d a, (leaf d a).Claims (facts d a))
    (hc : Conflict leaf blocks d) : ¬ ∃ M, Respects facts blocks M :=
  fun ⟨_, hM⟩ => report_sound h (.inr (.inr hc)) hM

/-- **Listing or dropping `d` settles anything else**: list it if and only if a block accepts it. -/
theorem settled_without_conflict (hc : ¬ Conflict leaf blocks d)
    (hM : M d ↔ Accepted leaf blocks d) :
    ¬ Contradicted leaf blocks M d ∧ ¬ Candidate leaf blocks M d := by grind

end Membership

/-! ## 4. Nested groupings -/

/-- The `members` rows of every grouping: `direct` for DISEASE and SUBTYPE rows, `child` for
GROUPING rows. -/
structure Nesting (G D : Type) where
  direct : G → D → Prop
  child : G → G → Prop

namespace Nesting
variable {G D : Type} (N : Nesting G D)

/-- `h` is `g` or nested in it at any depth. -/
inductive Reaches : G → G → Prop
  | refl : Reaches g g
  | step : N.child g h → Reaches h k → Reaches g k

/-- `d` is listed by `g` or by a grouping nested in it. -/
def Member (g : G) (d : D) : Prop := ∃ h, N.Reaches g h ∧ N.direct h d

/-- `iter_disease_targets` yields `d` for `g`, where `path` is `_stack`. -/
inductive Walk (d : D) : List G → G → Prop
  | here : N.direct g d → Walk d path g
  | into : N.child g h → h ∉ path → h ≠ g → Walk d (g :: path) h → Walk d path g

/-- `d` is listed exactly `n` levels below `g`. -/
inductive Depth (d : D) : Nat → G → Prop
  | here : N.direct g d → Depth d 0 g
  | into : N.child g h → Depth d n h → Depth d (n + 1) g

variable {N}

theorem Reaches.trans (h₁ : N.Reaches a b) (h₂ : N.Reaches b c) : N.Reaches a c := by
  induction h₁ with
  | refl => exact h₂
  | step hc _ ih => exact .step hc (ih h₂)

/-- A grouping holds everything that a grouping nested in it holds. -/
theorem Reaches.contains (h : N.Reaches g k) : ∀ d, N.Member k d → N.Member g d :=
  fun _ ⟨m, hm, hd⟩ => ⟨m, h.trans hm, hd⟩

/-- `compute_nesting_report` lists `k` as contained in `g` with no nesting declared between them.
(It lists two equal member sets once, in name order.) -/
def Undeclared (N : Nesting G D) (g k : G) : Prop :=
  (∃ d, N.Member k d) ∧ (∀ d, N.Member k d → N.Member g d) ∧ ¬ N.Reaches g k ∧ ¬ N.Reaches k g

/-- `N` with `k` listed under `g` as well. -/
def declare (N : Nesting G D) (g k : G) : Nesting G D :=
  { N with child := fun a b => N.child a b ∨ (a = g ∧ b = k) }

/-- **An undeclared containment can always be declared.** Doing so gives no grouping a new member
and makes no cycle. -/
theorem declare_undeclared (h : N.Undeclared g k) :
    (∀ a d, (N.declare g k).Member a d ↔ N.Member a d) ∧ ¬ (N.declare g k).Reaches k g := by
  obtain ⟨-, sub, -, back⟩ := h
  refine ⟨fun a d => ⟨?_, ?_⟩, ?_⟩
  · rintro ⟨b, hr, hd⟩
    induction hr with
    | refl => exact ⟨_, .refl, hd⟩
    | step hc _ ih =>
      obtain hc | ⟨rfl, rfl⟩ := hc
      · obtain ⟨m, hm, hd⟩ := ih hd; exact ⟨m, .step hc hm, hd⟩
      · exact sub d (ih hd)
  · rintro ⟨b, hr, hd⟩
    refine ⟨b, ?_, hd⟩
    clear hd
    induction hr with
    | refl => exact .refl
    | step hc _ ih => exact .step (.inl hc) ih
  · -- A route to `g` in the new nesting reaches `g` without using the new row.
    suffices ∀ {a b}, (N.declare g k).Reaches a b → b = g → N.Reaches a g from
      fun hr => back (this hr rfl)
    intro a b hr hb
    induction hr with
    | refl => exact hb ▸ .refl
    | step hc _ ih =>
      obtain hc | ⟨rfl, -⟩ := hc
      · exact .step hc (ih hb)
      · exact .refl

/-- Follow a shortest route to `d`: it never revisits a grouping, so no cut applies to it. -/
theorem walk_of_depth : ∀ n path g, N.Depth d n g → (∀ m, m < n → ¬ N.Depth d m g) →
    (∀ x ∈ path, ∀ m, m ≤ n → ¬ N.Depth d m x) → N.Walk d path g
  | _, _, _, .here h, _, _ => .here h
  | n + 1, path, g, .into (h := h) hc hd, hmin, hpath => by
    refine .into hc (fun hm => hpath h hm n (by omega) hd)
      (fun he => hmin n (by omega) (he ▸ hd)) ?_
    refine walk_of_depth n _ h hd (fun m hm hd' => hmin (m + 1) (by omega) (.into hc hd')) ?_
    intro x hx m hm
    rcases List.mem_cons.1 hx with rfl | hx
    · exact hmin m (by omega)
    · exact hpath x hx m (by omega)

/-- **Cutting cycles loses nobody.** `iter_disease_targets` yields exactly the diseases listed at
any depth, whether or not the nesting has cycles. -/
theorem walk_iff_member : N.Walk d [] g ↔ N.Member g d := by
  constructor
  · generalize ([] : List G) = path
    intro h
    induction h with
    | here h => exact ⟨_, .refl, h⟩
    | into hc _ _ _ ih => obtain ⟨k, hk, hd⟩ := ih; exact ⟨k, .step hc hk, hd⟩
  · rintro ⟨k, hk, hd⟩
    have : ∃ n, N.Depth d n g := by
      induction hk with
      | refl => exact ⟨0, .here hd⟩
      | step hc _ ih => obtain ⟨n, hn⟩ := ih hd; exact ⟨n + 1, .into hc hn⟩
    obtain ⟨n, hn⟩ := this
    induction n using Nat.strongRecOn with
    | ind n ih =>
      by_cases h : ∃ m, m < n ∧ N.Depth d m g
      · obtain ⟨m, hm, hd'⟩ := h; exact ih m hm hd'
      · exact walk_of_depth n [] g hn (fun m hm hd' => h ⟨m, hm, hd'⟩) (by simp)

end Nesting
end GroupingLogic
