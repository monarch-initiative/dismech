---
hgnc_id: hgnc:823
symbol: ATP5F1A
status: DRAFT
---

# ATP5F1A across dismech

<details>
<summary>Claim setup</summary>

<pre><code>
from dismech.genes.claims import gene
g = gene("hgnc:823")
</code></pre>

</details>

**<span class="result" data-code="g.symbol()">ATP5F1A<span class="method"></span></span>**
(<span class="result" data-code="g.name()">ATP synthase F1 subunit alpha<span class="method"></span></span>;
previous symbol ATP5A1) is named by disorder entries including
<span class="result" data-compare="names" data-code="g.includes('Mitochondrial Complex V (ATP Synthase) Deficiency, Nuclear Type 4A', 'Mitochondrial Complex V (ATP Synthase) Deficiency, Nuclear Type 4B')">Mitochondrial Complex V (ATP Synthase) Deficiency, Nuclear Type 4A; Mitochondrial Complex V (ATP Synthase) Deficiency, Nuclear Type 4B<span class="method"></span></span>,
the dominant and the recessive disorder of the gene.

## Normal function

ai-gene-review gives ATP5F1A's core molecular function as
<span class="result" data-compare="names" data-code="g.core_function_terms('molecular_function')">ATP binding<span class="method"></span></span>.
The alpha subunit is the non-catalytic partner in the F1 head of the
<span class="result" data-compare="names" data-code="g.core_function_terms('in_complex')">proton-transporting ATP synthase complex<span class="method"></span></span>:
three alpha subunits alternate with three catalytic beta subunits, and alpha
binds nucleotides at non-catalytic sites, so the review records it as
contributing to, not enabling,
<span class="result" data-compare="names" data-code="g.core_function_terms('contributes_to_molecular_function')">proton-transporting ATP synthase activity, rotational mechanism<span class="method"></span></span>.
It acts in
<span class="result" data-compare="names" data-code="g.core_function_terms('directly_involved_in')">proton motive force-driven mitochondrial ATP synthesis<span class="method"></span></span>
in the
<span class="result" data-compare="names" data-code="g.core_function_terms('locations')">mitochondrial matrix<span class="method"></span></span>.

## Nuclear type 4A

Mitochondrial Complex V (ATP Synthase) Deficiency, Nuclear Type 4A types
ATP5F1A as
<span class="result" data-code="g.relationship('Mitochondrial Complex V (ATP Synthase) Deficiency, Nuclear Type 4A')">causative<span class="method"></span></span>,
with variant origin
<span class="result" data-code="g.variant_origin('Mitochondrial Complex V (ATP Synthase) Deficiency, Nuclear Type 4A')">germline<span class="method"></span></span>,
on heterozygous variants. The entry splits the alleles over three nodes, which
between them record a
<span class="result" data-code="g.functional_impact('Mitochondrial Complex V (ATP Synthase) Deficiency, Nuclear Type 4A')">dominant negative and loss of function and unknown<span class="method"></span></span>
impact:

- <span class="result" data-code="g.node('Mitochondrial Complex V (ATP Synthase) Deficiency, Nuclear Type 4A', 'Dominant-Negative ATP5F1A Interface Missense Variants')">Dominant-Negative ATP5F1A Interface Missense Variants<span class="method"></span></span>,
  for the missense variants at the alpha-beta and alpha-gamma contacts that
  behave as dominant negatives in the C. elegans orthologue;
- <span class="result" data-code="g.node('Mitochondrial Complex V (ATP Synthase) Deficiency, Nuclear Type 4A', 'Heterozygous ATP5F1A Frameshift Loss of Function')">Heterozygous ATP5F1A Frameshift Loss of Function<span class="method"></span></span>,
  for a frameshift allele with reduced ATP5F1A mRNA and protein;
- <span class="result" data-code="g.node('Mitochondrial Complex V (ATP Synthase) Deficiency, Nuclear Type 4A', 'Other ATP5F1A Missense Variants with Unresolved Mechanism')">Other ATP5F1A Missense Variants with Unresolved Mechanism<span class="method"></span></span>,
  for the recurrent p.Arg207His and for p.Gly418Arg, whose mechanism is not
  settled.

The record's notes leave one disagreement open: one 2025 study argues from
ATP5F1A's tolerance of loss-of-function variants that haploinsufficiency is
unlikely, while another concludes that heterozygous loss-of-function alleles can
cause the dystonic form. The frameshift node carries both statements as
evidence.

## Nuclear type 4B

Mitochondrial Complex V (ATP Synthase) Deficiency, Nuclear Type 4B types
ATP5F1A as
<span class="result" data-code="g.relationship('Mitochondrial Complex V (ATP Synthase) Deficiency, Nuclear Type 4B')">unknown<span class="method"></span></span>,
with variant origin
<span class="result" data-code="g.variant_origin('Mitochondrial Complex V (ATP Synthase) Deficiency, Nuclear Type 4B')">germline<span class="method"></span></span>,
because it rests on a single family, even though wild-type ATP5F1A restored
complex V in the patients' fibroblasts. The gene sits on
<span class="result" data-code="g.node('Mitochondrial Complex V (ATP Synthase) Deficiency, Nuclear Type 4B', 'ATP5F1A p.Arg329Cys with a Silenced Second Allele')">ATP5F1A p.Arg329Cys with a Silenced Second Allele<span class="method"></span></span>,
with a
<span class="result" data-code="g.functional_impact('Mitochondrial Complex V (ATP Synthase) Deficiency, Nuclear Type 4B')">loss of function<span class="method"></span></span>
impact: only the missense allele is expressed, and the mutant subunit disturbs
the alpha-beta interaction and destabilises the enzyme.

All four ATP5F1A nodes bind proton-transporting ATP synthase activity,
rotational mechanism as decreased, written as the alpha subunit's contribution
to the rotary activity, and through them the gene reaches the mechanism module
<span class="result" data-compare="names" data-code="g.modules()">primary_oxphos_deficiency<span class="method"></span></span>.

## Where the layers agree and disagree

The KB binds the complex-level activity that the review lists as one ATP5F1A
contributes to, not the review's own core function, ATP binding, which no KB
node carries. The nodes carrying the gene bind no process term, so the layers
share
<span class="result" data-code="len(g.shared_processes())">0<span class="method"></span></span>
GO process terms by exact identifier.

## ClinGen

ClinGen classifies ATP5F1A for
<span class="result" data-code="g.clingen_diseases()">0<span class="method"></span></span>
diseases; both records note that ClinGen has no gene-disease validity record
for the gene.
