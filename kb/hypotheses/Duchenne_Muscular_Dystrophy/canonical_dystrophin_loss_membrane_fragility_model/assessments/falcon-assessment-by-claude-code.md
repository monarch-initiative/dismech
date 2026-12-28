# Falcon literature run, canonical dystrophin-loss model

Assessment of `../falcon.md` by `claude-code`, 2026-12-28. The YAML sidecar
beside this file is authoritative; this is the human-readable version.

**Verdict: PARTIALLY_SUPPORTED**, where the report itself says "Supported, with
important scope-qualifiers".

## What the run was

Ten minutes, 40 citations, one artifact, no computation. A pure literature
synthesis, searched 2026-05-24, on the same template as the OpenScientist run
against this hypothesis — so the two are directly comparable and differ in kind,
not degree.

## Why the verdict is lower than the report's

Two reasons, and only one of them is the report's fault.

The first is timing. It searched six months before the randomised EMBARK
primary-endpoint report and before the cross-agent synthesis that found no
relationship between restored dystrophin and preserved ambulation. EMBARK
appears in its reference list as a registry record with a sponsor and a year,
because that is all there was. The favourable interventional evidence was the
only interventional evidence available to it.

The second is an over-read it could have avoided. It presents a four-patient
phase 1/2a cohort — mean North Star score 20.5 to 27.5 at year four,
propensity-weighted least-squares mean difference 9.4 against external
controls — as human interventional validation of the causal chain. Its own
evidence matrix records that study's limitations as "n=4, external controls,
and incomplete mechanistic readout at late follow-up". That caveat does not
reach the verdict. A design of that shape cannot validate a causal chain
whatever the point estimate, and that was as true in May as it is now.

## What it contributes that the OpenScientist run does not

The mechanical segment, which this entry was thin on.

- **Contraction-dependence tested rather than inferred.** Denervation or a
  myosin inhibitor abolishes the injury; a fast-myosin inhibitor with roughly
  250-fold selectivity over slow and cardiac myofibrils protects at under 15
  percent contraction reduction. The entry's Sarcolemmal Fragility node asserts
  contraction-induced injury and cites no test that removes contraction.
- **Acute membrane-sealant rescue.** Twitch sarcomere shortening in mdx fibres
  is 30 percent of control and is restored 110 percent at 15 µM and 220 percent
  at 150 µM P188, with calcium transients improving alongside. Dose-ordered, in
  isolated live fibres.
- **A mechanism for the dose-to-function gap.** Full-length dystrophin restores
  cardiac cavin 4 localization where micro-dystrophin does not, so the two
  constructs are not interchangeable at the level of signalling. Put beside the
  later finding that more restored dystrophin does not buy more preserved
  walking, this is more useful than either observation alone.
- **Stage-dependence.** A moderate eccentric protocol costs 40 ± 8 percent of
  maximal force in aged mdx muscle with over 90 percent branched fibres and no
  force at all below 10 percent — a sharp contrast, in an entry that models
  degeneration as one process rather than as stage-dependent.

It also reaches the same qualifier on the canonical ordering that the
OpenScientist run reached from different data — that calcium entry can be
sufficient without primary membrane permeability — and cites the same primary
work for it. That is convergence on a shared source, not independent
replication.

## Credit where it is due

The report volunteers evidence against its own membrane-centred reading: that
poloxamer 188 helps acutely in cardiac models while other skeletal-muscle
studies report deleterious or mixed effects, "limiting a universal
membrane-sealant strategy". A synthesis that argues against its own emphasis is
doing the job properly.

## What bounds its use

**No analysis was run**, so nothing here is artifact-backed; the sole artifact
is the evidence matrix itself, which records what the provider concluded from
each paper rather than what it searched for or read and discarded.

**No citation carries a PMID**, though the template asks for PMIDs by
preference and PMIDs exist for all sixteen sources. Each is given with journal,
date and DOI, and DOI is an accepted reference prefix here, so this costs a
lookup per reference rather than blocking promotion.

**The provenance handles resolve to nothing.** Strings such as `pqac-00000015`,
and page ranges against keys such as `russell2023modulatingfastskeletal`,
identify passages of the provider's own index. A reader cannot check from this
bundle that a quoted figure came from where the report says it did.

## Promotion

Nothing here is promotable as it stands. Each claim would need its reference
fetched into `references_cache/` and an exact snippet verified. The contraction
-dependence and cavin 4 results are the two most worth doing that for.
