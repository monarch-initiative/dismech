---
provider: claude_code
cached: false
run_kind: manual_literature_sweep
disease_name: Carnosinemia
mondo_id: MONDO:0008921
causal_genes: CNDP1
omim_id: OMIM:212200
synonyms: carnosinase 1 (CNDP1) deficiency; serum carnosinase deficiency; carnosinuria; aminoacyl-histidine dipeptidase deficiency
searched_on: '2026-12-19'
databases: PubMed (MEDLINE), via connector
records_found: 17
records_cited: 5
citation_count: 5
---

# Carnosinemia (MONDO:0008921) - literature sweep

## How this sweep was made

Assembled by hand through PubMed, not by a deep-research provider. The repository's
standing instruction is to drop the `just research-disorder` providers and use the
PubMed, Firecrawl and Consensus connectors for a manual literature review instead, so
there is no provider run to report and no provider metadata in the frontmatter above.

Three searches were run on 2026-12-19:

1. `carnosinase deficiency carnosinemia serum` - 11 records.
2. `carnosinuria` - 6 records.
3. The 2026 systematic review's own reference list, read from its cached PMC full text.

Every record that could be quoted was cached with `just fetch-reference`, which is the
only sanctioned route to `references_cache/`. The citation sidecar
(`Carnosinemia-deep-research-claude_code.md.citations.md`) lists each record and whether
its text is retrievable.

## What the literature holds

Carnosinemia is a biochemical phenotype, not an established disease. The whole clinical
literature is nine case reports and case series published across six decades, which the
2026 systematic review (PMID:43200046) assembled from 346 database records. That review
concludes that the available evidence "does not currently establish a causal relationship
between CNDP1 deficiency and neurological disease".

**The consistent part is biochemical.** Every reported case has raised plasma and urinary
carnosine with reduced or absent serum carnosinase activity. Physiological plasma
concentrations are very low and often undetectable while fasting, so the elevation is
unambiguous when present.

**The clinical part is not consistent.** Three independent sources, 46 years apart, say
the causal step is unproven:

- Fleisher et al. 1980 (PMID:7375183), reporting a variant with high residual activity,
  close with the speculation that carnosinuria "may be merely associated with the
  strinking neurologic findings that have been reported rather than causally related".
- Gjessing et al. 1990 (PMID:2358806) state flatly that "serum carnosinase deficiency
  alone is not the cause of the neurological symptoms", having compared affected children
  with a biochemically affected but asymptomatic mother. Note that the family in this
  abstract is the homocarnosinosis family, not a carnosinemia family: its four adults also
  had elevated homocarnosine in CSF and brain, Sjaastad is an author, and the spastic
  paraparesis with retinitis pigmentosa is the phenotype PMID:43200046 says later genetic
  work attributed to SPG11. Treat it as evidence about the sibling disease, which happens
  to cut the same way, and not as a second carnosinemia pedigree.
- Peters, Zschocke and Schmitt 2018 (PMID:29027595) write that carnosinemia due to CN1
  deficiency "may be a non-disease", and that the genetic basis has not been formally
  confirmed to be due to CNDP1 variants.

Three structural reasons sit behind the uncertainty, all named by the 2026 review:
ascertainment bias, because most cases were found while neurological symptoms were being
investigated; consanguinity in several reported families, which leaves room for a second
recessive disorder; and intrafamilial discordance, most sharply in Murphey's family,
where a neurologically normal sister shared her two affected brothers' biochemistry, and
again in the homocarnosinosis family Gjessing reports, though that family's neurology
was later attributed to SPG11, so it is a precedent rather than a carnosinemia pedigree.

**Genetics.** No pathogenic CNDP1 genotype has been formally confirmed. The only
cytogenetic finding in the literature is a de novo terminal 18q deletion in a single
patient, with no second allele identified. CNDP1 itself is at 18q22.3, across 12 exons.
One biochemical study (PMID:1521330) found that sera from homocarnosinosis patients
lacking carnosinase activity still contain an immunoreactive protein indistinguishable
from the normal enzyme band, which bears on whether the defect is absent protein or
inactive protein; it is recorded here as a lead, not cited in the entry.

**Specificity.** Reduced serum carnosinase activity is not specific to an inherited
defect. It falls secondarily in overt hypothyroidism and in chronic liver disease, and
plasma activity can be absent altogether in urea cycle disorders. The closest related
disorder, homocarnosinosis, is this disease's direct MONDO parent, and its original
family's neurodegeneration was later shown to be caused by SPG11 variants rather than by
homocarnosine metabolism at all.

**Management.** No standardized approach exists. Dietary restriction of carnosine-rich
food was tried in some cases; carnosinuria persisted on a meat-free diet in at least two
patients (PMID:7266778 and the review's case table). Long-term histidine restriction in
homocarnosinosis reduced CSF homocarnosine by about 70% without altering the neurological
picture (PMID:3736769), which is the nearest thing to a dietary trial in this group.

## What this sweep adds beyond PMID:43200046

Little on the disease itself, as expected for a condition with nine case reports: the
systematic review had already gathered them. What it does add is **three further
primary and secondary sources whose text can be quoted**, where the review could only be
paraphrased:

- PMID:7375183 (Fleisher 1980) - the causality doubt in the original authors' words, and
  the high-residual-activity variant.
- PMID:2358806 (Gjessing 1990) - the flat statement that the enzyme defect alone is not
  the cause, and the count of 23 children reported by then. Its four-adult family is the
  homocarnosinosis family, not a second carnosinemia one.
- PMID:7266778 (Wisniewski 1981) - carnosinuria persisting on a meat-free diet, and
  progressive neurological disease with sensory polyneuropathy.

## Leads not taken

- PMID:1521330, the immunoreactive-protein finding, would support a pathophysiology node
  on whether the enzyme is absent or inactive. Left out because it studies
  homocarnosinosis sera rather than carnosinemia.
- PMID:3736769, histidine restriction in homocarnosinosis, belongs to the
  homocarnosinosis entry if one is ever written.
- PMID:413519 reports persistent carnosinuria on a vegetarian diet in familial
  cardiomyopathy. French-language, and the carnosinuria is incidental to its subject.
