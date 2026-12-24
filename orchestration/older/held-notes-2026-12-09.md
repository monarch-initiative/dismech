# Held fix notes for older pull requests (written 2026-12-09, never pushed)

These record optional fixes that were promised in comments on the pull requests and held back so that each pull request got one push per review round. They are kept here so that they are not lost. They are leads, not verified content.

## held_adamts19.md

Held optional fixes for #20899 (ADAMTS19), promised in issuecomment-7565021551; next push only:
1. treatments[Surgical management of valve disease].target_mechanisms -> target: Progressive Cardiac Valve Dysplasia; evidence PMID:31844321 "disease manifestations are regularly observed in the other valves and patients frequently require surgery" (BACKGROUND, INDIRECT); description: surgery repairs/replaces dysplastic valves, does not act on the mechanism.
2. datasets: geo:GSE109247 via `just verify-datasets` (commit references_cache/GEO_GSE109247.md); title copied exactly from GEO; drop the notes sentence naming it.
Plus an EDIT history record for the round.

## held_meis2.md

Held optional fix for #20902 (MEIS2), promised in issuecomment-7565021988; next push only:
1. Phenotype "Cleft lip and palate" (HP:0410030 Cleft lip): add a description sentence that HPO has no combined term (HP:0000202 definition: "It is preferable to code each defect separately"), so the lip is bound here and the palate is the separate Cleft palate phenotype.
(Suggestion 2, IN_VITRO -> OTHER on two BACKGROUND quotes, declined.)
Plus an EDIT history record for the round.

## held_prkar1b.md

Held optional fixes for #20898 (PRKAR1B), promised in issuecomment-7564745943; push only with user OK / next push:
1. New phenotype Feeding difficulties HP:0011968 (label "Feeding difficulties"); evidence PMID:41163438 row
   "Feeding difficulties | No | No | Yes | No | No | 4 out of 12" and "Individual #3 presented with dysphagia." ; 2/7 in PMID:35789103 column.
2. Apraxia frequency: FREQUENT (6/6 2021 + 4/7 2026 = 10/13; + 2/7 2022 = 12/20).
3. Sleep disturbance HP:0002360 (3/10 2026; 4/6 2021; 4/7 2022 via 2026 summary row
   "Sleep abnormalities | No | No | No | No | No | 3 out of 12 | 4 out of 6 | 4 out of 7"); heterogeneous (snoring, OSA, delayed sleep onset).
   Aggressive behavior HP:0000718 (2026: "Auto‐ and hetero‐aggressive behaviors (HP:0000718) were recorded in Individuals #4 and #12."; 2021 table 3/6).
Also: history EDIT record for the round.

