---
provider: claude-deep-research
model: claude-opus-5-5
harness: Claude Code literature sweep (PubMed E-utilities search + just fetch-reference)
cached: false
generated: '2026-12-10T00:00:00Z'
template_variables:
  disease_name: Pentosuria
  mondo_id: MONDO:0009846
  category: Mendelian
note: >
  Claude Code literature sweep run for PR #20759 because no external
  deep-research provider was usable in the curation runner (falcon had no API
  key configured; the OpenAI account had no access to o3-deep-research or
  o4-mini-deep-research). It records what was searched and what was found.
  The snippet-validated evidence lives in kb/disorders/Pentosuria.yaml; do not
  import claims from this file without re-verifying them against the cited
  source with just fetch-reference and just count-verified-snippets.
---

# Pentosuria (DCXR L-xylulose reductase deficiency): literature sweep

**Disease:** Pentosuria (essential pentosuria; L-xylulose reductase deficiency)
**MONDO:** MONDO:0009846 | **OMIM:** 260800 | **Orphanet:** 2843
**Gene:** DCXR (hgnc:18985) | **Inheritance:** autosomal recessive

## Searches run

PubMed E-utilities, 2026-12-10:

| Query | Hits |
|---|---|
| `pentosuria` | 57 |
| `pentosuria AND (aminopyrine OR barbital OR antipyrine OR drug)` | 1 (PMID:13636940) |
| `alimentary pentosuria OR arabinosuria` | 2 (PMID:12359133, PMID:15432342) |

The 57 `pentosuria` hits are dominated by historical case reports (1950s-1960s)
and Garrod-centenary commentaries. Candidate primary papers were fetched with
`just fetch-reference`.

## Findings

### 1. Molecular basis (already in the entry)

Pierce et al. 2011 (PMID:22042873) identified the two Ashkenazi Jewish founder
alleles, DCXR c.583delC and c.52+1G>A, showed absent DCXR protein on
immunoblots of patient lymphoblast lysates, and measured plasma xylulose of
0.9-1.9 mg/dL in affected individuals against undetectable levels in carriers
and controls. These two observations come from different specimens: the
protein result is from cultured cells (in vitro), the xylulose result from
patient plasma (human clinical).

### 2. Two L-xylulose reductase isozymes; the Lebanese family is recessive

Lane and Jenkins 1985 (PMID:4073836) report that only one of the two main
human L-xylulose reductases is lost in pentosuria. The affected isozyme has
mitochondrial and cytosolic forms; the unaffected one is cytosolic only. This
explains the partial deficiency reported by Lane 1985 (PMID:3994659). The same
paper reinvestigated the Lebanese family once thought to show dominant
inheritance and found it recessive, and estimated an Ashkenazi allele frequency
of at least 0.0127, consistent with the 0.0173 later measured by genotyping.

**Added to the entry:** isozyme evidence on the deficiency node; Lebanese
family evidence on the inheritance block.

### 3. The enzyme that makes L-xylulose

Malatesta et al. 2025 (PMID:40737316, PNAS) show that the DUF1907 domain of
C11orf54 decarboxylates beta-keto-L-gulonate to L-xylulose, filling a
long-standing gap in the glucuronate-xylulose (pentose) pathway upstream of
DCXR. The paper does not study patients with pentosuria.

**Added to the entry:** a sentence and an in-vitro evidence item on the
L-xylulose accumulation node. The gene was not bound, because the study
addresses the normal pathway rather than the disease.

### 4. Differential diagnosis: L-arabinosuria

Onkenhout et al. 2002 (PMID:12359133) describe L-arabinosuria, a reducing
pentose in urine (L-arabinose from dietary fruit, with raised L-arabitol),
presumed due to L-arabitol dehydrogenase deficiency. It is the other reported
inborn error presenting as a urinary pentose, and is told apart from
pentosuria by identifying the sugar.

**Added to the entry:** as a differential diagnosis.

### 5. Drug-induced increase in L-xylulose excretion: not citable

Textbook accounts say aminopyrine and barbiturates increase L-xylulose
excretion in people with pentosuria. The only PubMed hit (PMID:13636940, a 1959
German case report) has no abstract, and the cache fetch returned no content.
Nothing quotable was found, so the claim is **not** added.

### 6. Elevated blood xylulose as a separate phenotype

Plasma xylulose values are already quoted on the accumulation node. An HPO
term for raised blood or plasma xylulose does not exist: an OLS search of HP
for `xylulose` (2026-12-10) returns only HP:0025742, Elevated urine L-xylulose
level. No separate phenotype was added.

### 7. Non-Ashkenazi cases

A Japanese case (PMID:3157832) and a North American Indian case (PMID:6066554)
exist, but neither has an abstract in the cache and neither identifies DCXR
alleles. The entry's `notes` already state that these cases have unidentified
alleles.

## Not pursued

- DCXR's second identity as sperm surface protein P34H (review PMID:24720935).
  No study of fertility in people with pentosuria was found, so there is
  nothing to curate about the disease.
- The diabetic-nephropathy question raised by Pierce et al. is already
  recorded as a `KNOWLEDGE_GAP` discussion in the entry.
