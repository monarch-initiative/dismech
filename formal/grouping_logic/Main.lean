import GroupingLogic

/-!
Prints what the model reports for one grouping and one disease per input line. `crosscheck.py`
writes the input and compares the output with `groupings.py`.

    input      LISTED (SEMANTICS CRITERION)*
    LISTED     1 if the disease is a member, else 0
    CRITERION  LEAF, with ! in front if it is negated;
               or AND:n, OR:n or NOT:n, followed by n criteria
    LEAF       S, N or U, its verdict;
               BANDS:bound:ranks for `bandsLeaf`, where - is a record with no band;
               or MODULE, NODE or MISS:ref:refs for `moduleLeaf`, `nodeLeaf` or `Miss`
    output     if the disease is a member, the verdict of each block that audits members;
               then contradicted, candidate and conflict as 0 or 1
-/

open GroupingLogic

def verdict (t : String) : Option Verdict := do
  let items (s : String) := (s.splitOn ",").filter (· ≠ "")
  let ref (s : String) : Option Ref := do
    let [m, n] := s.splitOn "#" | none
    return ⟨m, n⟩
  match t.splitOn ":" with
  | ["S"] => return .sat
  | ["N"] => return .unsat
  | ["U"] => return .unknown
  | ["BANDS", bound, ranks] => return bandsLeaf (← bound.toNat?) ((items ranks).map String.toNat?)
  | ["MODULE", r, entry] => return moduleLeaf (← (items entry).mapM ref) (← ref r)
  | ["NODE", r, entry] => return nodeLeaf (← (items entry).mapM ref) (← ref r)
  | ["MISS", r, entry] => return if Miss (← (items entry).mapM ref) (← ref r) then .sat else .unsat
  | _ => none

partial def criterion : List String → Option (Criterion Verdict × List String)
  | [] => none
  | t :: ts => do
    let branch (op : Op) (n : String) : Option (Criterion Verdict × List String) := do
      let mut operands := #[]
      let mut rest := ts
      for _ in [0:← n.toNat?] do
        let (c, ts) ← criterion rest
        operands := operands.push c
        rest := ts
      return (.branch op operands.toList, rest)
    match t.splitOn ":" with
    | ["AND", n] => branch .and n
    | ["OR", n] => branch .or n
    | ["NOT", n] => branch .not n
    | _ =>
      let negated := t.startsWith "!"
      return (.leaf (← verdict (if negated then (t.drop 1).toString else t)) negated, ts)

partial def blocks : List String → Option (List (Block Verdict))
  | [] => some []
  | s :: ts => do
    let semantics ← match s with
      | "NECESSARY" => some Semantics.necessary
      | "SUFFICIENT" => some Semantics.sufficient
      | "NECESSARY_AND_SUFFICIENT" => some Semantics.necessaryAndSufficient
      | _ => none
    let (logic, rest) ← criterion ts
    return ⟨semantics, logic⟩ :: (← blocks rest)

def answer (line : String) : Option String := do
  let listed :: ts := line.trimAscii.toString.splitOn " " | none
  let bs ← blocks ts
  let leaf (_ : Unit) (v : Verdict) := v
  let M (_ : Unit) := listed = "1"
  let letter : Verdict → String
    | .sat => "S" | .unsat => "N" | .unknown => "U"
  let audited := if listed = "1" then bs.filter (·.semantics.audits) else []
  let verdicts := audited.map (letter <| ·.logic.eval id)
  let bit (b : Bool) := if b then "1" else "0"
  return " ".intercalate (verdicts ++ [bit (decide (Contradicted leaf bs M ())),
    bit (decide (Candidate leaf bs M ())), bit (decide (Conflict leaf bs ()))])

partial def main : IO UInt32 := do
  let stdin ← IO.getStdin
  let stdout ← IO.getStdout
  let rec loop : IO UInt32 := do
    let line ← stdin.getLine
    if line.isEmpty then return 0
    match answer line with
    | some out => stdout.putStrLn out; loop
    | none => IO.eprintln s!"cannot read: {line}"; return 1
  loop
