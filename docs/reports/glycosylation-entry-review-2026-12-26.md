# Review of the glycosylation disorder entries, December 2026

A review of the congenital disorders of glycosylation (CDG) in `kb/disorders/`:
86 entries, covering N-linked, O-linked and GPI-anchor biosynthesis, the
deglycosylation disorders, and the Golgi homeostasis and nucleotide-sugar
supply defects that sit across more than one pathway.

The companion review of the *groupings* themselves is
[glycosylation-groupings-review-2026-08-20](glycosylation-groupings-review-2026-08-20.md);
this one is about the entries and the claims inside them.

## What this report does and does not cover

**It is not a complete audit.** A first pass in November 2026 read all 86
entries against their cached sources and recorded several hundred findings. Those
findings files were lost before they were committed. What survived was a short
list naming 39 of them well enough to re-check. Those 39 were re-verified
against the entries as they stand on `main` and against the cached
sources, and corrected where the problem was still there. The rest are not
recovered, so the absence of a finding about an entry below is not evidence that
the entry is clean.

Everything stated as a defect here was re-verified in December against a cached
source, and every number in the sweep was re-measured. Where this report
describes the November pass rather than a re-verified finding, it says so.

## Deterministic sweep

Measured over the 86 entries on 2026-12-26, after the corrections in this branch.
Every offline gate in CI's whole-repo step passes, so what follows is the
report-only signal.

| Measure | Value |
|---|---|
| Phenotype nodes | 2,097 |
| Causally connected | 1,516 (72.3%) |
| Entries where no phenotype is connected | 1 |
| Entries partially connected | 52, of which 15 below 50% |
| Snippets verified over the 37 changed entries | 3,344, no failures |
| Reference titles checked | 3,520, no failures |

Corpus-wide connectivity is 53.9% against a 50.0 floor, so this family is well
above it. The tail is what matters: the worst entries here are `CAMLG-CDG` (2/23),
`UGP2-Related_Developmental_and_Epileptic_Encephalopathy_83` (2/16),
`EDEM3-Congenital_Disorder_of_Glycosylation` (2/15),
`ALG11-Congenital_Disorder_of_Glycosylation` (5/37) and
`OGT-Congenital_Disorder_of_Glycosylation` (6/37). These are entries whose
pathograph stops at the mechanism layer, with the clinical features listed
beside it and no edge asserting which mechanism produces which feature. That is
ordinary unfinished curation rather than a defect, and it is the single largest
piece of remaining work in the family.

## What the re-checked findings had in common

Of the 39 re-checked items, 37 were still present and were corrected, one had
been fixed on `main` in the intervening five weeks, and one was not reproduced.
Two further parts were deferred as too large for this pass. They fall into six
shapes, in rough order of how often they recurred.

### Frequency bands and counts that disagree with the cited table

The commonest shape, and the one no gate can catch: a band or an "N of M" that
does not match the table it cites.

`Congenital_Disorder_of_Glycosylation_Type_IIr` (ATP6AP2) recorded both jaundice
and coagulopathy as `OCCASIONAL`, "1 of 4 published patients". The clinical
table of PMID:29127204 records neonatal icterus for two of its three patients,
which with the Chinese patient's recurrent jaundice is 3 of 4; and it records
coagulopathy for one of the three, which with the Chinese patient is 2 of 4. Both
are now `FREQUENT`. Note that the surviving November note claimed coagulopathy
was 4 of 4 — re-reading the table does not support that, because it reports no
clotting studies for the other two patients, and the entry's note now says so.

`DPAGT1-Congenital_Disorder_of_Glycosylation` banded microcephaly `FREQUENT` on
a 6/24 denominator. `PMM2-Congenital_Disorder_of_Glycosylation` banded
hyperinsulinaemic hypoglycaemia `OCCASIONAL`. `RFT1` and `DPM2` each banded a
feature `VERY_FREQUENT` where the source reports an exception.

`COG7-Congenital_Disorder_of_Glycosylation` is the instructive one. Its
recurrent-fever row carried `FREQUENT`, sourced to "approximately 40% of
reported patients" — but that figure comes from PMID:42269412, a systematic
review of **COG deficiency**, whose denominator is published COG6 and COG7
patients together. A pooled denominator cannot produce a COG7 frequency, so the
band is removed rather than restated, and the quote is kept with its explanation
corrected.

### Evidence graded as something the cited paper is not

`evidence_source` grades the study the quoted text describes, and several items
graded the citing paper instead.

`VPS51-Related_Pontocerebellar_Hypoplasia-CDG` rested its glycosylation claim on
a sentence from PMID:34161137 reading "a patient ... **was shown to exhibit**
abnormal glycosylation of cellular and serum glycoproteins" — the introduction of
a cell-biology paper restating an earlier report — graded `IN_VITRO`. That
asserted a GARP-knockout cell study had measured a patient's serum. It is now
`HUMAN_CLINICAL` with `quote_role: BACKGROUND`, which is exactly the case that
slot exists for. The primary report's cached abstract carries no glycosylation
result at all, so this remains the only quotable statement of it.

In the same entry family, `CCDC115-CDG` graded a PSI-BLAST homology result and a
microscopy localisation as a single `IN_VITRO` item; they are now split into
`COMPUTATIONAL` and `IN_VITRO`. Its citation of PMID:26833330 for the
identification of TMEM199 as a yeast Vph2p homolog was `HUMAN_CLINICAL`, where
the `TMEM199-CDG` entry grades the same sentence `COMPUTATIONAL`; the two now
agree.

`Congenital_Disorder_of_Glycosylation_Type_IIr` cited PMID:29388887 twice with
`quote_role: PRIMARY_RESULT` and called it "the second founding paper". It is a
`Comment` — the same authors' commentary in *Autophagy* on their own 2017 study
— so both items are now `REVIEW_SYNTHESIS`.

Several negative observations were graded `SUPPORT`: a quote reporting that a
patient *lacked* a feature supports the claim only if the claim is that it is
absent.

### Ontology bindings that are self-consistent and wrong

Each of these passed term validation, because the label matched the CURIE. What
they did not match was the claim beside them.

- `COG7` bound wrinkled skin to `HP:0000973` **Cutis laxa**, with a note saying
  the cutis laxa definition covers wrinkled skin. `HP:0007392` **Excessive
  wrinkled skin** exists, and the entry's own cited Orphanet record ORPHA:79333
  uses it at Frequent. Cutis laxa is loose, sagging, inelastic skin — a
  different finding, which no cited source reports here.
- `TMEM199-CDG` bound a row named "Intellectual disability or language delay" to
  `HP:0001249` **Intellectual disability**. The source reports the two findings
  as alternatives within one count of three patients and does not say which
  patients had which, so the binding asserted the more severe finding in all
  three. It is now `HP:0011446` **Abnormality of mental function**, the nearest
  term covering both.
- `MPDU1` bound glaucoma to a term for a different glaucoma; `DHRSX` bound
  `HP:0000007` where the disorder is not autosomal recessive; `B4GALT1` bound
  `GO:0035250` where the gene's activity is `GO:0003831`; `SLC10A7`'s knee
  dislocation was bound to the patellar term where the founding table records
  knee dislocation.

### Pathograph rows the graph silently merges or splits

`dismech.graph` keys nodes on `name`, case-sensitively. Two consequences, both
invisible to validation:

`GALNT2-Congenital_Disorder_of_Glycosylation` carried a terminal pathophysiology
node "Decreased HDL Cholesterol" duplicating the phenotype of the same name, with
the same quote on both. The graph collapses them. Deleting the node and moving
its quote onto the previously unevidenced incoming edge leaves the entry fully
connected, 10/10.

`TMEM199-CDG` had the mirror problem three times over: a node "Hepatic
Steatosis" differing from the phenotype "Hepatic steatosis" only in case, so the
graph drew two nodes with an arrow between them; a node "Hypercholesterolaemia"
with no description at all, existing only to arrow at the American spelling; and
a `biochemical` row restating the `Coagulopathy` phenotype on the same HP term
from the same patient. The descriptionless node and the duplicate row are gone,
the steatosis node is renamed for the tissue-level process it actually carries,
and the entry now reports no name collisions.

### Mechanism statements the cited source contradicts

The sharpest of these is `Musculocontractural_Ehlers-Danlos_Syndrome`, which
said the Chst14-null mouse's perinatal lethality "means it does not recapitulate
the progressive postnatal connective-tissue fragility that dominates the human
disease", with a `HUMAN_MODEL_MISMATCH` discussion built on that. Its own cited
review, PMID:31905796, says the opposite for the cutaneous arm: adult
Chst14−/− mice are obtained, though few, and they show **increased skin
fragility**; and a DS-epi1−/− mouse shows the same phenotype from altered
collagen fibril morphology. The entry now carries that mouse as its own model
record, the mismatch narrows to what the mouse has *not* been shown to report on
(joints, vessels, hollow organs, lung), and a proposed experiment asking whether
a Dse-null mouse exists and is fragile is rewritten, since it is answered.

`Short_Stature_Amelogenesis_Imperfecta_And_Skeletal_Dysplasia_With_Scoliosis`
routed its amelogenesis imperfecta through glycoprotein trafficking and said the
founding study favoured that route. PMID:30082715 proposes instead a role for
SLC10A7 in ameloblast calcium handling during enamel maturation; its trafficking
argument is only an argument by exclusion against the proteoglycan arm. The
enamel node is now drawn from the calcium node, with trafficking kept as an
untested alternative.

`SRD5A3` described the gene as a polyprenol reductase; it reduces polyprenal.
`DK1`'s description was rewritten as the non-syndromic childhood dilated
cardiomyopathy its sources report.

### Classifications taken from a group's name rather than its code

Three entries assigned `classifications.icimd_category` by reading what a group
sounds like. ICIMD group 18.2 is the O-linked disorders *including
glycosaminoglycan synthesis* and 18.4 is the multiple-pathway group, so:

- `UGDH-Related_Developmental_and_Epileptic_Encephalopathy_84` was `o_linked`
  on the reasoning that the O-linked group includes GAG synthesis. The
  crosswalk records UGDH at **18.4.50.01** → `multiple_glycosylation_pathways`.
- `Short_Stature_Amelogenesis_Imperfecta...` was `multiple_pathways` with a note
  citing "18.2" *as* the multiple-pathway group, while the code it cited was
  **18.2.30.03** → `o_linked_protein_glycosylation`.
- `Musculocontractural_Ehlers-Danlos_Syndrome` had no ICIMD block; its two
  gene-defined forms are at **18.2.12.01** and **18.2.13.01**.

The entries' grouping placements are unchanged in all three cases: an ICIMD
group and a dismech grouping answer different questions, and `SLC10A7` sits in
the multiple-pathway grouping on mechanistic grounds while ICIMD files it by the
glycosaminoglycan arm.

## Grouping placement

Twenty-three entries satisfied a glycosylation sub-grouping's `NECESSARY` GO
criterion while sitting in no glycosylation grouping, including the "type II
remainder" that the CDG grouping's own notes already listed as qualifying. They
are now placed:

| Grouping | Members | Added |
|---|---|---|
| Congenital Disorders of Glycosylation (N-linked) | 40 | COG3, COG4, COG5, COG6, COG8, MAN1B1, EDEM3, SLC35A3, ALG14 |
| Other Multiple Glycosylation Pathway Disorders | 14 | TMEM199, ATP6AP1, ATP6AP2, TMEM165, CCDC115 (moved), SLC37A4, CAMLG, PGM3, GMPPA |
| Disorders of O-linked Protein Glycosylation | 11 | XYLT2, CHSY1, CHST14, DSE, BPNT2 |
| Disorders of GPI Anchor Biosynthesis | 10 | PIGG |
| Congenital Disorders of Deglycosylation | 2 | — |

The parent grouping's GPI criterion also had to be repaired: it bound
`GO:0006506` *GPI anchor biosynthetic process*, which the transamidase members
(GPAA1, PIGS) do not annotate — they annotate `GO:0016255`. At the time of this
review the strict audit failed on `main` for those two members; with the operand
changed to `GO:0180046` *GPI anchored protein biosynthesis* it passes. `main` has
since made the same change independently, which is why merging it into the review
branch produced the criterion twice.

**One placement reverses an existing decision and is worth a curator's eye.**
CCDC115 moved from the N-linked grouping to the multiple-pathway grouping. The
reason is that both groupings' own text already requires it: the N-linked
grouping's OMIMPS justification says the Golgi V-ATPase combined N/O defects
belong in the sibling, and the multiple-pathway grouping already holds
ATP6V0A2 on exactly that basis. Keeping CCDC115 apart from TMEM199, its direct
assembly-factor partner, was the inconsistency.

## Open decisions this review did not take

**Nine entries that this review's scope derivation picked up as MONDO
descendants of `MONDO:0015286` are in no glycosylation grouping**, because each
needs a decision rather than a placement:
`Developmental_And_Epileptic_Encephalopathy_50` (CAD), `Dowling-Degos_Disease`,
`GM3_Synthase_Deficiency`, `GNE_Myopathy`, `Leukocyte_Adhesion_Deficiency_Type_II`,
`Retinitis_Pigmentosa_59` (DHDDS), `SLC35A1-Congenital_Disorder_of_Glycosylation`,
`FCSK-Congenital_Disorder_of_Glycosylation` and
`A4GALT-Congenital_Disorder_of_Glycosylation`. Two of them, FCSK and A4GALT,
satisfy no sub-grouping's criterion at all: A4GALT is a glycosphingolipid
disorder, and the family has no glycosphingolipid branch. GM3 synthase
deficiency has the same problem. A glycosphingolipid sub-grouping is the obvious
remedy and is a scope decision, not a repair.

**The module leaves two branches uncovered and has a gap in the middle of the
one it covers.** `kb/modules/congenital_disorder_of_glycosylation.yaml` has two
trigger nodes — ER lipid-linked oligosaccharide assembly (`GO:0006488`) and
Golgi processing and trafficking (`GO:0006491`, `GO:0048193`) — and **no node for
the oligosaccharyltransferase transfer step** between them. Neither trigger fits
the OST-subunit disorders: in STT3A, STT3B and DDOST deficiency the lipid-linked
oligosaccharide is assembled normally and the defect is not in the Golgi. Each of
those three entries accordingly conforms only to the two downstream nodes,
*Protein Hypoglycosylation* and *Multisystem Glycoprotein Dysfunction*, so the
module records what their defect causes and never where it is. Separately,
the module's consequence node *Multisystem Glycoprotein Dysfunction* rebinds
`GO:0006487`, the same term as its own upstream central effector, so the
consequence restates the process instead of naming the dysfunction. And there is
no GPI-anchor module and no GAG-*synthesis* module at all — `mps_gag_storage`
covers GAG degradation — which is why only 2 of 10 GPI members and 3 of 11
O-linked members declare any `conforms_to`.

**COG4's phenotype wiring was deferred.** Both COG4 and COG8 now declare module
conformance, but in COG4 all 22 clinical phenotypes hang directly off the root
variant node while the glycan nodes dead-end. Re-hanging those edges needs an
edge-level citation each, which is a curation pass rather than a repair.

## A checker defect worth fixing

`just check-genereviews` reports `CITED_UNTAGGED` for six entries
(`B4GALT1`, `DPAGT1`, `DPM2`, `MPI`, `SLC35A1`, `SRD5A3`) on the strength of
PMID:20301507 — which in every case appears **only inside `notes:` prose
explaining why that chapter is not used**, because it is a retired Overview.
The entries are doing the right thing and the checker is reading prose as a
citation. `scripts/check_genereviews_baseline.py` should restrict its
cited-PMID scan to reference and evidence slots.

For context on the rest of that check over this family: of 86 entries, 60 have
no GeneReviews chapter, 7 are correctly tagged, 10 tag only retired chapters and
4 tag only Overview-format chapters — so for 74 of 86 entries the GeneReviews
phenotype baseline is either absent or unusable, and the phenotypes come from
the primary literature and Orphanet instead. Seven of the no-chapter verdicts
are from entries with no `synonyms:`, where the check cannot rule a chapter out.
