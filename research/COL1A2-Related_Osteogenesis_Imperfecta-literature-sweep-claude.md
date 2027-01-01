# COL1A2-related osteogenesis imperfecta (MONDO:0100596) — literature sweep

**Searched by:** Claude Code (agent PubMed/E-utilities and OLS searches, not a
deep-research provider report), 2027-01-01. Every PMID below was fetched into
`references_cache/` and read there; nothing in this report is written from
memory of a paper.

**Stub:** `stubs/COL1A2-related_Osteogenesis_Imperfecta.yaml` (priority HIGH,
`entry_type: UNDECIDED`).

## 1. What the MONDO term is

`MONDO:0100596` is a **gene-defined class**, not a clinical entity. Its
definition, read from OLS on 2027-01-01, is "Any osteogenesis imperfecta in
which the cause of the disease is a variant in the COL1A2 gene." Its only
cross-reference is `GARD:0027284` — there is no OMIM, Orphanet, MeSH or SCTID
xref, which is what a clinically described entity would carry. Its parent is
`MONDO:0019019` osteogenesis imperfecta and its causal gene is `HGNC:2198`.

Its COL1A1 counterpart is modelled differently: `MONDO:0008146` osteogenesis
imperfecta type 1 carries **"COL1A1-related osteogenesis imperfecta" as an exact
synonym** and `HGNC:2197` as its causal gene, so in MONDO the COL1A1 gene-dyadic
name is attached to a numbered clinical type while the COL1A2 one is a separate
class above the types. That asymmetry is MONDO's, not this entry's, and it is
the reason a dismech disorder entry on this term would have nothing of its own to
describe.

## 2. ClinGen has already made the lump/split call, and it is on record

`CGGV:assertion_d67b74d4-3c39-4632-9eba-106b99230f37-2022-12-05T170000.000Z`
(Skeletal Disorders GCEP, 5 December 2022, SOP9): **COL1A2 / COL1A2-related
osteogenesis imperfecta, autosomal dominant, Definitive.** Its evidence summary
states the reasoning verbatim:

> Based on overlap in phenotypic spectrums and shared modes of inheritance,
> osteogenesis imperfecta types 1, 2, 3, and 4 were lumped under a single disese
> entity, COL1A2 -related osteogenesis imperfecta.

and, in the same paragraph, that Ehlers-Danlos syndrome and Ehlers-Danlos
syndrome cardiac valvular type were **split** off because they differ in
molecular mechanism, inheritance pattern and phenotypic variability. The
curation rests on 18 unique variants in 20 probands across 11 publications plus
functional and animal-model evidence.

So the term is exactly a union of OI types 1–4 restricted to one of the two
collagen chains.

## 3. The two chains are not interchangeable — this is the group's own biology

PMID:17078022 (Marini et al., *Hum Mutat* 2007) assembled 832 independent
structural mutations in COL1A1 and COL1A2 and reports chain-specific
genotype-phenotype rules:

- "Mutations in COL1A2 are predominantly nonlethal (80%)."
- "Lethal substitutions are located in eight regularly spaced clusters along the
  chain, supporting a regional model. The lethal regions align with proteoglycan
  binding sites along the fibril, suggesting a role in fibril-matrix
  interactions." In α1(I) the two lethal regions align instead with integrin,
  MMP, fibronectin and COMP binding regions.
- "Recurrences at the same site in alpha2(I) are generally concordant for
  outcome, unlike alpha1(I)."
- In α2(I), "lethal exon skipping events are located in the carboxyl half of the
  chain", whereas COL1A1 splice-site mutations "are rarely lethal" and tend to
  give the mild type I phenotype.

PMID:30886339 (364 Italian patients) adds, in one cohort: "All COL1A2 lethal
mutations are localized in the helical region from exons 19 to 41"; the COL1A2
disease-causing changes in that series were all qualitative defects; and COL1A2
variants were associated with shorter stature and with a triangular face.

PMID:28820180 (*Nat Rev Dis Primers*) and PMID:39450342 (294 paediatric
patients) supply the background: about 85–90% of OI is caused by dominant
COL1A1/COL1A2 variants, acting either on collagen quantity or on its structure.

## 4. The recessive boundary, which decides what this term does *not* cover

PMID:43149503 (2026) states the distinction precisely: biallelic COL1A2 variants
that act through nonsense-mediated decay leave no proα2(I) chain, so collagen is
assembled as α1(I) homotrimers, and that produces **cardiac-valvular
Ehlers-Danlos syndrome**; alleles "that result in stable mRNA with an altered
abnormal proα2(I) chain as final product cause an autosomal recessive form of
osteogenesis imperfecta (OI)". PMID:30821104 confirms the clinical separation
from the bone side: the absence of bone fragility in their cvEDS patients
separates it both from autosomal recessive OI with COL1A2 variants and from
dominant OI with severe valvular disease.

Two consequences. First, cvEDS is a COL1A2 disease and is **not** a member here
(dismech curates it as `Cardiac_Valvular_Ehlers-Danlos_Syndrome`), which agrees
with ClinGen's split. Second, an autosomal **recessive** COL1A2 OI exists in the
literature and is not the entity ClinGen rated, which is explicitly autosomal
dominant; dismech has no entry for it.

## 5. What dismech already holds

- 23 `Osteogenesis_Imperfecta_Type_*` disorder entries, plus the
  `Osteogenesis_Imperfecta` grouping (types I–VIII) and `Type_2_Collagenopathies`
  (the COL2A1 analogue of this group).
- COL1A2 is recorded as a causal gene in `Osteogenesis_Imperfecta_Type_II`
  (`CAUSATIVE`), `Osteogenesis_Imperfecta_Type_III` and
  `Osteogenesis_Imperfecta_Type_IV`. `Osteogenesis_Imperfecta_Type_I` records
  COL1A1 only, which matches MONDO's own gene assignment for that type and
  Marini's statement that the quantitative defects causing type I OI were
  excluded from the structural-mutation consortium — but it does **not** match
  ClinGen's lumping of types 1–4, so type I is a candidate member pending a
  gene-level review of that entry rather than something this sweep can settle.
- COL1A2 also appears in `Arthrochalasia_Ehlers-Danlos_Syndrome` and
  `Cardiac_Valvular_Ehlers-Danlos_Syndrome` (both `CAUSATIVE`), which are not OI.

## 6. Decision

**`entry_type: GROUPING`.** The term is a union of independently curated
diseases that each remain separate, which is what `kb/groupings/` is for, and a
disorder entry would have no pathograph of its own that is not already in the
type II/III/IV entries. The group's content that is *not* in those entries is the
chain-specific biology in §3 and the recessive boundary in §4.

The MONDO mapping takes `skos:relatedMatch`, not `exactMatch` or `narrowMatch`:
the members are clinical-type entries that each also cover COL1A1 cases, so they
do not sit inside the MONDO class case-for-case, even though the class is
narrower than their union. Copying ClinGen's or MONDO's framing as an exact match
would overstate it.
