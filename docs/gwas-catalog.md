# GWAS Catalog: citing a study's association rows

A disease's genome-wide association results usually live in two places: the
paper that reported them, and the **NHGRI-EBI GWAS Catalog**, which curates each
study's associations into one uniform table. The `GCST:` prefix lets an entry
cite the Catalog record directly and quote a single association row as an
evidence snippet, the same way `ORPHA:` and `ICTRP:` rows are quoted.

## Why cite the Catalog and not only the paper

For a classical GWAS either source works, and citing the paper is still fine.
Two cases need the Catalog:

- **Biobank phenome-wide scans.** The Million Veteran Program atlas behind
  rosacea's `GCST90476178` (PMID:39024449) reports 2,068 traits and never names
  rosacea in its text, so there is nothing in the paper to quote. The per-trait
  loci exist only in the Catalog record (issue #11247).
- **Locus-level detail.** A paper's abstract rarely lists every locus with its
  lead variant, effect size and nearby gene. The Catalog row does.

## Using it

```bash
# Cache one or more studies (accession with or without the GCST: prefix)
just gwas-catalog-fetch GCST004549 GCST90258638

# Equivalently, through the normal reference-fetch entry point
just fetch-reference GCST:GCST004549

# Refresh everything already cached, or list it
just gwas-catalog-rebuild
just gwas-catalog-list
```

Each study becomes `references_cache/GCST_<accession>.md`. Commit it with the
entry that cites it, as with any reference cache file.

Find a study's accession on the Catalog's trait or publication page
(`https://www.ebi.ac.uk/gwas/`), or through the REST API:
`https://www.ebi.ac.uk/gwas/rest/api/v2/studies?efo_trait=<trait label>`.

## Citing a row

```yaml
genetic:
- name: ID4
  relationship_type: SUSCEPTIBILITY
  gene_term:
    preferred_term: ID4
    term:
      id: hgnc:5363
      label: ID4
  evidence:
  - reference: GCST:GCST004549
    supports: SUPPORT
    evidence_source: HUMAN_CLINICAL
    snippet: "rs760794-T | 2e-10 | OR 1.09 | 1.06–1.12 | 0.43 | ID4 | LNC-LBCS"
    explanation: >-
      The Sapkota 2017 meta-analysis reports a genome-wide significant 6p22.3
      signal whose reported gene is ID4.
```

A cached study holds a **Study** table (trait, publication, sample sizes,
ancestry, platform) and two association tables, one for rows at genome-wide
significance (p ≤ 5×10⁻⁸) and one for the rest. Each association row reads:

| Column | Meaning |
|---|---|
| Variant and risk allele | `rs760794-T`; `?` when the Catalog records no allele |
| P-value | the Catalog's stored mantissa and exponent, e.g. `2e-10` |
| Effect | `OR …` or `beta …` as the Catalog records it |
| 95% CI | the Catalog's range field, with any enclosing square brackets removed |
| Risk allele frequency | verbatim; `NR` when not reported |
| Reported gene(s) | the gene(s) the study's authors named for the locus |
| Mapped gene(s) | gene(s) the Catalog assigns from genomic position |
| Location (GRCh38) | chromosome:position |
| Association ID | the Catalog's own key for the row |

Quote from the start of the row and stop wherever the claim is covered. The
values are copied verbatim, including the source's own typography (an en dash in
one study's CI, a hyphen in another's), so copy a snippet from the cache file
rather than retyping it.

The one change from the Catalog's text is square brackets. The reference
validator reads `[...]` in a snippet as an editorial insertion and drops it
before matching, so a row carrying the Catalog's `[1.14-1.26]` could not be
quoted past its CI. The cache writes that interval as `1.14-1.26`, and a
bracketed value inside a longer cell (the SNP count in `Illumina [407632]`) as
parentheses.

## What a row supports, and what it does not

**A row supports "an association signal lies at or near this gene". It does not
establish that the gene causes the association.** The two gene columns are
different claims:

- **Reported gene(s)** come from the paper. They are the authors' choice of
  candidate gene for the locus, which is often but not always the nearest gene.
  Recent large-scale studies frequently report none (`NR`).
- **Mapped gene(s)** come from the Catalog's own positional mapping against the
  current gene build. They change when the gene build changes, and they often
  disagree with the literature. The endometriosis 1p36.12 signal in
  `GCST90258638` (Rahmioglu 2023) is mapped to `CDC42`, not to `WNT4`, and the
  6p22.3 signal near ID4 is mapped to the lncRNA `LNC-LBCS` in every study that
  carries it.

So when a `genetic:` row names a gene on the strength of a GWAS locus:

- cite a row whose **reported** gene is that gene where one exists;
- where only the mapped gene matches, say so in the `explanation`;
- for a claim that the gene *is* the susceptibility gene, add fine-mapping,
  colocalization, Mendelian randomization or functional evidence from the
  literature. Rahmioglu 2023's SMR results are the endometriosis example.

## Things to check before citing

- **Pick the right study.** One paper often deposits several studies: separate
  ancestries, sub-phenotypes (endometriosis stage 3/4, infertility), conditional
  analyses. Each has its own accession. Cite the one the claim is about.
- **Sub-threshold rows are not genome-wide significant.** The second
  association table holds rows the study reported above 5×10⁻⁸. The split
  follows the Catalog's rounded p-values, so a row printed `5e-8` sits on the
  threshold.
- **Repeated rows are separate analyses.** The Catalog can hold several
  associations for the same variant in one study (for example a discovery and
  a combined meta-analysis) without labelling which is which. The Association
  ID tells them apart; the paper says which analysis each came from.
- **Very large deposits.** Some studies deposit every variant below a threshold
  rather than one row per locus: `GCST90854281` (Guare 2026, endometriosis) has
  2,733 associations. Fetching makes one request per association to read the
  reported genes, at roughly three requests a second, so such a study takes
  many minutes and yields a very large cache file. Prefer a smaller study from
  the same paper, or cite the paper.

## Staleness

Each cache file records the Catalog data release it was read from as
`source_snapshot`. A rebuild changes a file only when the Catalog has published
a new release, and the commonest change is a mapped gene following a gene-build
update. Committed cache files are never rewritten by validation, so a snippet
stays valid until someone rebuilds. After `just gwas-catalog-rebuild`, run
`just count-verified-snippets` on the entries that cite `GCST:` and review the
cache diff.

## Implementation notes

- Source: `src/dismech/structured_sources/gwas_catalog.py`, modelled on the
  ICTRP source: no bulk file, one record per accession fetched on demand. The
  Catalog does publish bulk downloads; a pinned snapshot would be the route if
  per-record fetching ever becomes a bottleneck.
- It uses the **REST API v2**. The legacy v1 API (`/gwas/rest/api/studies`) is
  retired and answers `410 Gone`.
- The API rate-limits bursts with `429 Too Many Requests`. The client spaces
  its requests and retries with backoff, honouring `Retry-After`.
- Each study's `terms_of_license` is recorded as the cache file's `license`.
  Recent studies are CC0; older ones point to EMBL-EBI's terms of use.
- Not done: a `gcst:` **dataset** accession prefix for studies with full
  summary statistics, the optional half of issue #11247. A study can be cited
  as evidence today; recording it as a `datasets:` entry is a follow-up.
- Tests: `tests/test_gwas_catalog_source.py`, offline against saved API
  responses in `tests/data/gwas_catalog/`.
