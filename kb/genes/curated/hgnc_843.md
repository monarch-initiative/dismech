---
hgnc_id: hgnc:843
symbol: ATP5MC3
status: DRAFT
---

# ATP5MC3 across dismech

<details>
<summary>Claim setup</summary>

<pre><code>
from dismech.genes.claims import gene
g = gene("hgnc:843")
</code></pre>

</details>

**<span class="result" data-code="g.symbol()">ATP5MC3<span class="method"></span></span>**
(<span class="result" data-code="g.name()">ATP synthase membrane subunit c locus 3<span class="method"></span></span>;
previous symbol ATP5G3) is named by disorder entries including
<span class="result" data-compare="names" data-code="g.includes('Dystonia, Early-Onset, and/or Spastic Paraplegia')">Dystonia, Early-Onset, and/or Spastic Paraplegia<span class="method"></span></span>.

## Normal function

ATP5MC3 is one of three nuclear genes, with ATP5MC1 and ATP5MC2, that encode
subunit c of ATP synthase. ai-gene-review gives its core molecular functions as
<span class="result" data-compare="names" data-code="g.core_function_terms('molecular_function')">lipid binding; and proton transmembrane transporter activity<span class="method"></span></span>:
c subunits form the membrane rotor ring of the
<span class="result" data-compare="names" data-code="g.core_function_terms('in_complex')">proton-transporting two-sector ATPase complex, proton-transporting domain<span class="method"></span></span>,
which binds and releases protons to drive rotation, and they bind cardiolipin to
stabilise the ring. The core processes are
<span class="result" data-compare="names" data-code="g.core_function_terms('directly_involved_in')">proton motive force-driven ATP synthesis; and proton transmembrane transport<span class="method"></span></span>.

## Disease record

Dystonia, Early-Onset, and/or Spastic Paraplegia types ATP5MC3 as
<span class="result" data-code="g.relationship('Dystonia, Early-Onset, and/or Spastic Paraplegia')">unknown<span class="method"></span></span>,
with variant origin
<span class="result" data-code="g.variant_origin('Dystonia, Early-Onset, and/or Spastic Paraplegia')">germline<span class="method"></span></span>,
on heterozygous missense variants. Its notes tie the unknown type to ClinGen's
Limited classification, although segregation in one large family, recurrence of
the same variant in an unrelated patient, and fibroblast and Drosophila studies
support the association. The gene sits on
<span class="result" data-code="g.node('Dystonia, Early-Onset, and/or Spastic Paraplegia', 'Heterozygous ATP5MC3 Subunit c Missense Variants')">Heterozygous ATP5MC3 Subunit c Missense Variants<span class="method"></span></span>,
which binds proton transmembrane transporter activity as decreased, written as
c-ring proton translocation, and leads to reduced complex V activity. The
functional impact is recorded as
<span class="result" data-code="g.functional_impact('Dystonia, Early-Onset, and/or Spastic Paraplegia')">unknown<span class="method"></span></span>:
whether a mutant subunit built into rings alongside the products of the two
paralogous genes acts as a dominant negative has not been tested. Through the
node the gene reaches the mechanism module
<span class="result" data-compare="names" data-code="g.modules()">primary_oxphos_deficiency<span class="method"></span></span>.

## Where the layers agree and disagree

The layers agree on the molecular function: the KB node binds the proton
transmembrane transporter activity the review gives as core. The review's second
core function, cardiolipin binding, has no counterpart in the KB. The node
carrying the gene binds no process term, so the layers share
<span class="result" data-code="len(g.shared_processes())">0<span class="method"></span></span>
GO process terms by exact identifier.

## ClinGen

ClinGen classifies ATP5MC3 for
<span class="result" data-code="g.clingen_diseases()">1<span class="method"></span></span>
disease,
<span class="result" data-compare="names" data-code="g.clingen_without_entry()">mitochondrial disease<span class="method"></span></span>,
at the Limited tier with autosomal dominant inheritance. That is a lumped term
with no dismech entry, so the tier is not copied onto this entry.
