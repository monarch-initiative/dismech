---
hgnc_id: hgnc:186
symbol: ADA
status: DRAFT
---

# ADA across dismech

<details>
<summary>Claim setup</summary>

<pre><code>
from dismech.genes.claims import gene
g = gene("hgnc:186")
</code></pre>

</details>

**<span class="result" data-code="g.symbol()">ADA<span class="method"></span></span>**
(<span class="result" data-code="g.name()">adenosine deaminase<span class="method"></span></span>)
is named by <span class="result" data-code="g.disorder_count()">4<span class="method"></span></span>
disorder entries.

## Normal function

ai-gene-review gives ADA's core molecular functions as
<span class="result" data-compare="names" data-code="g.core_function_terms('molecular_function')">2'-deoxyadenosine deaminase activity; and adenosine deaminase activity<span class="method"></span></span>,
acting in
<span class="result" data-compare="names" data-code="g.core_function_terms('directly_involved_in')">adenosine catabolic process; and deoxyadenosine catabolic process<span class="method"></span></span>.
The enzyme deaminates adenosine and 2'-deoxyadenosine, the two nucleosides
whose accumulation the KB records as lymphotoxic.

## Causative records

The entries typing ADA as causative include
<span class="result" data-compare="names" data-code="g.includes('Hemolytic Anemia Due to Erythrocyte Adenosine Deaminase Overproduction', 'Omenn Syndrome', 'Severe Combined Immunodeficiency', relationship='causative')">Hemolytic Anemia Due to Erythrocyte Adenosine Deaminase Overproduction; Omenn Syndrome; and Severe Combined Immunodeficiency<span class="method"></span></span>.

The Severe Combined Immunodeficiency entry types ADA
<span class="result" data-code="g.relationship('Severe Combined Immunodeficiency')">causative<span class="method"></span></span>
with a
<span class="result" data-code="g.variant_origin('Severe Combined Immunodeficiency')">germline<span class="method"></span></span>
origin for its ADA deficiency subtype. ClinGen rates the gene
<span class="result" data-code="g.clingen('Severe Combined Immunodeficiency')">definitive<span class="method"></span></span>
for ADA-deficient T-B-NK- SCID, the subtype's own MONDO term.

There the gene sits on
<span class="result" data-code="g.node('Severe Combined Immunodeficiency', 'Toxic purine metabolite accumulation')">Toxic purine metabolite accumulation<span class="method"></span></span>,
which marks both deaminase activities as decreased. The SCID it causes is
metabolic rather than a defect of a lymphocyte receptor or signalling protein:
adenosine and above all deoxyadenosine, with intracellular dATP, accumulate and
are toxic to every lymphoid lineage, which is why ADA deficiency gives a
T-B-NK- immunophenotype.

In Omenn Syndrome the record is for biallelic hypomorphic variants and leaves
the variant origin
<span class="result" data-code="g.variant_origin('Omenn Syndrome')">unrecorded<span class="method"></span></span>.
The gene sits on the shared node
<span class="result" data-code="g.node('Omenn Syndrome', 'Hypomorphic SCID-Gene Variants')">Hypomorphic SCID-Gene Variants<span class="method"></span></span>
with RAG1, RAG2, DCLRE1C, IL7R, IL2RG, LIG4 and RMRP, which binds no molecular
function or process. For the genes acting outside V(D)J recombination, ADA
purine salvage among them, the entry records that partial-function alleles
leave lymphocyte development impaired but not abolished, while null alleles
give typical SCID instead.

Hemolytic Anemia Due to Erythrocyte Adenosine Deaminase Overproduction scopes
its record to the autosomal dominant ADA overproduction subtype and leaves the
variant origin
<span class="result" data-code="g.variant_origin('Hemolytic Anemia Due to Erythrocyte Adenosine Deaminase Overproduction')">unrecorded<span class="method"></span></span>.
Its notes say the causal lesion has not been identified: overexpression of
normal ADA mRNA segregates with an ADA-linked haplotype, consistent with a
cis-acting regulatory mutation, and loss-of-function ADA variants cause severe
combined immunodeficiency instead. The gene sits on
<span class="result" data-code="g.node('Hemolytic Anemia Due to Erythrocyte Adenosine Deaminase Overproduction', 'Erythroid-Specific ADA Overexpression')">Erythroid-Specific ADA Overexpression<span class="method"></span></span>,
which binds adenosine deaminase activity as increased in the erythrocyte and
leads through red-cell ATP depletion to chronic nonspherocytic hemolysis.

## Susceptibility record

Talaromycosis types ADA as
<span class="result" data-code="g.relationship('Talaromycosis')">susceptibility<span class="method"></span></span>,
leaves the variant origin
<span class="result" data-code="g.variant_origin('Talaromycosis')">unrecorded<span class="method"></span></span>,
and places the gene on
<span class="result" data-code="len(g.nodes('Talaromycosis'))">0<span class="method"></span></span>
pathophysiology nodes. The record's notes list ADA deficiency among the inborn
errors of immunity reported with disseminated talaromycosis, from one case in
a literature review.

## Where the layers agree

The SCID node and the review share
<span class="result" data-compare="names" data-code="g.shared_processes()">adenosine catabolic process; and deoxyadenosine catabolic process<span class="method"></span></span>
by exact GO identifier, and that node's two decreased activities are the
review's two core molecular functions. The overproduction node binds one of
them, adenosine deaminase activity, as increased.
