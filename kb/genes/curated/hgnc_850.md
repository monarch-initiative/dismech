---
hgnc_id: hgnc:850
symbol: ATP5PO
status: DRAFT
---

# ATP5PO across dismech

<details>
<summary>Claim setup</summary>

<pre><code>
from dismech.genes.claims import gene
g = gene("hgnc:850")
</code></pre>

</details>

**<span class="result" data-code="g.symbol()">ATP5PO<span class="method"></span></span>**
(<span class="result" data-code="g.name()">ATP synthase peripheral stalk subunit OSCP<span class="method"></span></span>;
previous symbol ATP5O) is named by disorder entries including
<span class="result" data-compare="names" data-code="g.includes('Mitochondrial Complex V (ATP Synthase) Deficiency, Nuclear Type 7')">Mitochondrial Complex V (ATP Synthase) Deficiency, Nuclear Type 7<span class="method"></span></span>.

## Normal function

ATP5PO encodes the oligomycin sensitivity conferring protein (OSCP).
ai-gene-review gives its core molecular function as
<span class="result" data-compare="names" data-code="g.core_function_terms('molecular_function')">structural molecule activity<span class="method"></span></span>:
OSCP is a stator subunit of the peripheral stalk of the
<span class="result" data-compare="names" data-code="g.core_function_terms('in_complex')">proton-transporting ATP synthase complex<span class="method"></span></span>
that caps the F1 catalytic head and, with the other stalk subunits, holds the
alpha3beta3 hexamer still against the rotating central stalk, coupling proton
flow through Fo to ATP synthesis. Its core process is
<span class="result" data-compare="names" data-code="g.core_function_terms('directly_involved_in')">proton motive force-driven mitochondrial ATP synthesis<span class="method"></span></span>,
and the review lists
<span class="result" data-code="len(g.core_function_terms('contributes_to_molecular_function'))">0<span class="method"></span></span>
activities that OSCP contributes to. The entry describes the same coupling role.

## Disease record

Mitochondrial Complex V (ATP Synthase) Deficiency, Nuclear Type 7 types ATP5PO
as
<span class="result" data-code="g.relationship('Mitochondrial Complex V (ATP Synthase) Deficiency, Nuclear Type 7')">causative<span class="method"></span></span>,
with variant origin
<span class="result" data-code="g.variant_origin('Mitochondrial Complex V (ATP Synthase) Deficiency, Nuclear Type 7')">germline<span class="method"></span></span>;
its notes rest the causative type on four unrelated families with biallelic
variants, fibroblast assembly and activity studies, and a yeast complementation
test. Three of the families are homozygous for the same splice-region variant,
c.87+3A>G, which skips exon 2 and removes part of the mitochondrial targeting
sequence.

The gene sits on
<span class="result" data-code="g.node('Mitochondrial Complex V (ATP Synthase) Deficiency, Nuclear Type 7', 'Biallelic Hypomorphic Loss of ATP5PO (OSCP)')">Biallelic Hypomorphic Loss of ATP5PO (OSCP)<span class="method"></span></span>,
with a
<span class="result" data-code="g.functional_impact('Mitochondrial Complex V (ATP Synthase) Deficiency, Nuclear Type 7')">partial loss of function<span class="method"></span></span>
impact, because the c.87+3A>G allele leaves some normal transcript and reduces
rather than abolishes OSCP and complex V activity. The node binds
proton-transporting ATP synthase activity, rotational mechanism as decreased,
written as OSCP's contribution through peripheral stalk coupling of F1 to Fo,
and leads to failure of peripheral stalk assembly, with the enzyme stopping at
F1 intermediates. Through it the gene reaches the mechanism module
<span class="result" data-compare="names" data-code="g.modules()">primary_oxphos_deficiency<span class="method"></span></span>.

## Where the layers agree and disagree

The two layers describe the same coupling role but bind it differently: the KB
node binds the complex-level rotary activity, while the review gives OSCP only
structural molecule activity and no contributed activity. The node carrying the
gene binds no process term, so the layers share
<span class="result" data-code="len(g.shared_processes())">0<span class="method"></span></span>
GO process terms by exact identifier, although the review's core process, proton
motive force-driven mitochondrial ATP synthesis, appears on the entry's
downstream node for impaired ATP synthesis.

## ClinGen

ClinGen classifies ATP5PO for
<span class="result" data-code="g.clingen_diseases()">1<span class="method"></span></span>
disease,
<span class="result" data-compare="names" data-code="g.clingen_without_entry()">mitochondrial disease<span class="method"></span></span>,
at the Strong tier. That is a lumped term with no dismech entry, so the tier is
not copied onto Nuclear Type 7; the causative type rests on the entry's own
evidence.
