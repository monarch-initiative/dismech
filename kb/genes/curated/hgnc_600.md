---
hgnc_id: hgnc:600
symbol: APOA1
status: DRAFT
---

# APOA1 across dismech

<details>
<summary>Claim setup</summary>

<pre><code>
from dismech.genes.claims import gene
g = gene("hgnc:600")
</code></pre>

</details>

**<span class="result" data-code="g.symbol()">APOA1<span class="method"></span></span>**
(<span class="result" data-code="g.name()">apolipoprotein A1<span class="method"></span></span>)
is named by <span class="result" data-code="g.disorder_count()">3<span class="method"></span></span>
disorder entries. It encodes apoA-I, the principal structural protein of HDL.

## Normal function

ai-gene-review has no completed review for APOA1
(<span class="result" data-code="len(g.core_function_terms())">0<span class="method"></span></span> core-function terms).

## Causative record

Familial Visceral Amyloidosis types APOA1 as
<span class="result" data-code="g.relationship('Familial Visceral Amyloidosis')">causative<span class="method"></span></span>,
with a
<span class="result" data-code="g.variant_origin('Familial Visceral Amyloidosis')">germline<span class="method"></span></span>
origin, for its apolipoprotein A-I amyloidosis subtype. The gene sits on the
shared precursor node
<span class="result" data-code="g.node('Familial Visceral Amyloidosis', 'Variant Plasma Protein Amyloidogenic Precursor')">Variant Plasma Protein Amyloidogenic Precursor<span class="method"></span></span>,
which records abnormal protein folding and binds no molecular function: the
amyloidogenic variants give the protein a tendency to aggregate rather than
removing one of its normal activities.

## Susceptibility record

Infantile Hypertrophic Pyloric Stenosis types APOA1 as
<span class="result" data-code="g.relationship('Infantile Hypertrophic Pyloric Stenosis')">susceptibility<span class="method"></span></span>
for the APOA1 region at 11q23.3, which the entry lists as a GWAS risk locus,
and leaves the variant origin
<span class="result" data-code="g.variant_origin('Infantile Hypertrophic Pyloric Stenosis')">unrecorded<span class="method"></span></span>.
The record's notes say that the cholesterol-lowering alleles at the locus
increase the risk of pyloric stenosis, suggesting an inverse relation with
neonatal cholesterol that has not been tested directly. The entry places APOA1
on
<span class="result" data-code="len(g.nodes('Infantile Hypertrophic Pyloric Stenosis'))">0<span class="method"></span></span>
pathophysiology nodes: an open knowledge-gap discussion records that none of
the GWAS loci has an identified causal gene or a shown effect on pyloric
innervation, interstitial cells of Cajal or smooth muscle growth, so they are
not wired into the pathograph.

## A record without a genetic claim

Alzheimer Disease names APOA1 with
<span class="result" data-code="g.relationship('Alzheimer Disease')">no genetic record<span class="method"></span></span>,
on two nodes in sequence. The protein is made outside the brain, and the
entry's claim, from a mouse model, is that less of it crosses the blood-brain
barrier
(<span class="result" data-code="g.node('Alzheimer Disease', 'Loss of APOA1 Delivery Across the Blood-Brain Barrier via SR-B1')">Loss of APOA1 Delivery Across the Blood-Brain Barrier via SR-B1<span class="method"></span></span>)
and so less reaches the astrocytes, whose cholesterol efflux through ABCA1 then
fails
(<span class="result" data-code="g.node('Alzheimer Disease', 'Astrocytic ABCA1-Dependent Cholesterol Efflux Failure')">Astrocytic ABCA1-Dependent Cholesterol Efflux Failure<span class="method"></span></span>).

## ClinGen

ClinGen has classified APOA1 for
<span class="result" data-code="g.clingen_diseases()">0<span class="method"></span></span>
diseases.
