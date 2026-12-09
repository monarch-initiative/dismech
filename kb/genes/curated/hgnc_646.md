---
hgnc_id: hgnc:646
symbol: ARAF
status: DRAFT
---

# ARAF across dismech

<details>
<summary>Claim setup</summary>

<pre><code>
from dismech.genes.claims import gene
g = gene("hgnc:646")
</code></pre>

</details>

**<span class="result" data-code="g.symbol()">ARAF<span class="method"></span></span>**
(<span class="result" data-code="g.name()">A-Raf proto-oncogene, serine/threonine kinase<span class="method"></span></span>)
is the least represented of the three RAF kinases in the KB: two disorder entries
name it
(<span class="result" data-code="g.disorder_count()">2<span class="method"></span></span>).

## Normal function

ai-gene-review gives ARAF's core molecular functions as
<span class="result" data-compare="names" data-code="g.core_function_terms('molecular_function')">MAP kinase kinase kinase activity; and protein heterodimerization activity<span class="method"></span></span>,
acting in
<span class="result" data-compare="names" data-code="g.core_function_terms('directly_involved_in')">MAPK cascade<span class="method"></span></span>.

## Somatic driver record

Langerhans Cell Histiocytosis types ARAF as a
<span class="result" data-code="g.relationship('Langerhans Cell Histiocytosis')">somatic driver<span class="method"></span></span>,
origin
<span class="result" data-code="g.variant_origin('Langerhans Cell Histiocytosis')">somatic<span class="method"></span></span>:
activating ARAF mutations are a rare alternative to BRAF V600E there. The
entry places ARAF beside BRAF on the node
<span class="result" data-code="g.node('Langerhans Cell Histiocytosis', 'Somatic MAPK Lesion in a Myeloid Precursor')">Somatic MAPK Lesion in a Myeloid Precursor<span class="method"></span></span>.

## Named only on a mechanism node

Rosai-Dorfman Disease has
<span class="result" data-code="g.relationship('Rosai-Dorfman Disease')">no genetic record<span class="method"></span></span>
for ARAF and names it on the node
<span class="result" data-code="g.node('Rosai-Dorfman Disease', 'MAPK/ERK Pathway Activation')">MAPK/ERK Pathway Activation<span class="method"></span></span>,
which lists ARAF as increased beside MAP2K1, KRAS and NRAS and binds MAPK
cascade and ERK1 and ERK2 cascade as increased. The entry carries ARAF there as
a rarer driver: the sequencing study the node cites reports an earlier finding
of an ARAF mutation in 1 of 8 cases, and found none in its own cohort.

## Where the layers agree and disagree

ClinGen classifies ARAF for
<span class="result" data-code="g.clingen_diseases()">0<span class="method"></span></span>
diseases. The KB's ARAF nodes and the ai-gene-review core functions share
<span class="result" data-code="len(g.shared_processes())">1<span class="method"></span></span>
GO process term by exact identifier,
<span class="result" data-compare="names" data-code="g.shared_processes()">MAPK cascade<span class="method"></span></span>,
which the Rosai-Dorfman Disease node binds; the Langerhans Cell Histiocytosis
node binds no GO process.
