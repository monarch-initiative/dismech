---
hgnc_id: hgnc:837
symbol: ATP5F1D
status: DRAFT
---

# ATP5F1D across dismech

<details>
<summary>Claim setup</summary>

<pre><code>
from dismech.genes.claims import gene
g = gene("hgnc:837")
</code></pre>

</details>

**<span class="result" data-code="g.symbol()">ATP5F1D<span class="method"></span></span>**
(<span class="result" data-code="g.name()">ATP synthase F1 subunit delta<span class="method"></span></span>;
previous symbol ATP5D) is named by disorder entries including
<span class="result" data-compare="names" data-code="g.includes('Mitochondrial Complex V (ATP Synthase) Deficiency, Nuclear Type 5')">Mitochondrial Complex V (ATP Synthase) Deficiency, Nuclear Type 5<span class="method"></span></span>.

## Normal function

ai-gene-review gives ATP5F1D's core molecular function as
<span class="result" data-compare="names" data-code="g.core_function_terms('molecular_function')">structural molecule activity<span class="method"></span></span>:
the delta subunit is a non-catalytic part of the central stalk of the
<span class="result" data-compare="names" data-code="g.core_function_terms('in_complex')">proton-transporting ATP synthase complex<span class="method"></span></span>,
which links the rotor to the F1 catalytic head. As part of the assembled complex
it contributes to
<span class="result" data-compare="names" data-code="g.core_function_terms('contributes_to_molecular_function')">proton-transporting ATP synthase activity, rotational mechanism<span class="method"></span></span>,
and it acts in
<span class="result" data-compare="names" data-code="g.core_function_terms('directly_involved_in')">mitochondrial proton-transporting ATP synthase complex assembly; and proton motive force-driven mitochondrial ATP synthesis<span class="method"></span></span>.
The entry describes the same role, coupling proton translocation to ATP
production.

## Disease record

Mitochondrial Complex V (ATP Synthase) Deficiency, Nuclear Type 5 types ATP5F1D
as
<span class="result" data-code="g.relationship('Mitochondrial Complex V (ATP Synthase) Deficiency, Nuclear Type 5')">unknown<span class="method"></span></span>,
with variant origin
<span class="result" data-code="g.variant_origin('Mitochondrial Complex V (ATP Synthase) Deficiency, Nuclear Type 5')">germline<span class="method"></span></span>;
its notes give the reason as two reported patients, each homozygous for a
different missense variant, although fibroblast and Drosophila studies support
both. The gene sits on
<span class="result" data-code="g.node('Mitochondrial Complex V (ATP Synthase) Deficiency, Nuclear Type 5', 'Biallelic Hypomorphic ATP5F1D Missense Variants')">Biallelic Hypomorphic ATP5F1D Missense Variants<span class="method"></span></span>,
with a
<span class="result" data-code="g.functional_impact('Mitochondrial Complex V (ATP Synthase) Deficiency, Nuclear Type 5')">partial loss of function<span class="method"></span></span>
impact: in Drosophila both variants rescue the head loss caused by knocking down
the delta orthologue, as wild-type human ATP5F1D does, but leave eye and
antenna defects. The node binds proton-transporting ATP synthase activity,
rotational mechanism as decreased, written as the delta subunit's coupling of
proton translocation to ATP synthesis, and leads to impaired ATP synthase
assembly. Through it the gene reaches the mechanism module
<span class="result" data-compare="names" data-code="g.modules()">primary_oxphos_deficiency<span class="method"></span></span>.

## Where the layers agree and disagree

The KB node binds the complex-level rotary activity that the review lists as
one ATP5F1D contributes to, rather than the review's own core function,
structural molecule activity. The node carrying the gene binds no process term,
so the layers share
<span class="result" data-code="len(g.shared_processes())">0<span class="method"></span></span>
GO process terms by exact identifier, although the downstream nodes carry both
of the review's core processes: ATP synthase complex assembly on the assembly
node and proton motive force-driven mitochondrial ATP synthesis on the node for
impaired ATP synthesis.

## ClinGen

ClinGen classifies ATP5F1D for
<span class="result" data-code="g.clingen_diseases()">1<span class="method"></span></span>
disease,
<span class="result" data-compare="names" data-code="g.clingen_without_entry()">mitochondrial disease<span class="method"></span></span>,
at the Limited tier. That is a lumped term with no dismech entry, so the tier is
not copied onto Nuclear Type 5.
