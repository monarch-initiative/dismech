import GroupingLogic

/-!
Prints what the model reports for one grouping and one disease per input line. `crosscheck.py`
writes the input and compares the output with `groupings.py`.

    input      LISTED (SEMANTICS CRITERION)*
    LISTED     1 if the disease is a member, else 0
    CRITERION  S, N or U, the leaf's verdict, with ! in front if the leaf is negated;
               or AND:n, OR:n or NOT:n, followed by n criteria
    output     if the disease is a member, the verdict of each block that audits members;
               then contradicted and candidate as 0 or 1
-/

open GroupingLogic

partial def criterion : List String → Option (Criterion Verdict × List String)
  | [] => none
  | t :: ts =>
    let leaf v n := some (.leaf v n, ts)
    match t with
    | "S" => leaf .sat false
    | "N" => leaf .unsat false
    | "U" => leaf .unknown false
    | "!S" => leaf .sat true
    | "!N" => leaf .unsat true
    | "!U" => leaf .unknown true
    | _ => do
      let [op, n] := t.splitOn ":" | none
      let op ← match op with
        | "AND" => some Op.and
        | "OR" => some Op.or
        | "NOT" => some Op.not
        | _ => none
      let mut operands := #[]
      let mut rest := ts
      for _ in [0:← n.toNat?] do
        let (c, ts) ← criterion rest
        operands := operands.push c
        rest := ts
      return (.branch op operands.toList, rest)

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
  return " ".intercalate
    (verdicts ++ [bit (decide (Contradicted leaf bs M ())), bit (decide (Candidate leaf bs M ()))])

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
