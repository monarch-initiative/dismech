---
hgnc_id: hgnc:120
symbol: ACOX2
status: DRAFT
---

# ACOX2 across dismech

<details>
<summary>Claim setup</summary>

<pre><code>
from dismech.genes.claims import gene
g = gene("hgnc:120")
</code></pre>

</details>

**<span class="result" data-code="g.symbol()">ACOX2<span class="method"></span></span>**
(<span class="result" data-code="g.name()">acyl-CoA oxidase 2<span class="method"></span></span>)
is named by <span class="result" data-code="g.disorder_count()">2<span class="method"></span></span>
disorder entries.

## Normal function

ACOX2 is the peroxisomal branched-chain acyl-CoA oxidase. It performs the first,
oxygen-dependent step of beta-oxidation for 2-methyl-branched acyl-CoAs: the C27
bile acid intermediates whose side chain must be shortened to make the C24
primary bile acids, and branched-chain fatty acids such as pristanic acid. It is
the only human acyl-CoA oxidase that acts on the bile acid intermediates, while
ACOX3 also handles the branched-chain fatty acids.

## Disease records

Inborn Disorder of Bile Acid Synthesis records ACOX2 for its BASD Type 6
subtype, congenital bile acid synthesis defect 6, with a
<span class="result" data-code="g.variant_origin('Inborn Disorder of Bile Acid Synthesis')">germline<span class="method"></span></span>
origin. It types the relationship as
<span class="result" data-code="g.relationship('Inborn Disorder of Bile Acid Synthesis')">causative<span class="method"></span></span>,
copying ClinGen's tier for the subtype's own disease term; the entry's notes
also cite the four patient reports. The gene sits on
<span class="result" data-code="g.node('Inborn Disorder of Bile Acid Synthesis', 'Peroxisomal C27 Side-Chain Enzyme Deficiency (ACOX2)')">Peroxisomal C27 Side-Chain Enzyme Deficiency (ACOX2)<span class="method"></span></span>,
which binds the bile acid intermediate oxidase and pristanoyl-CoA oxidase
activities as decreased and feeds the accumulation of C27 intermediates,
mainly trihydroxycholestanoic acid, that the patients show.

The same disease also has its own entry, Congenital Bile Acid Synthesis
Defect 6, which types ACOX2 as
<span class="result" data-code="g.relationship('Congenital Bile Acid Synthesis Defect 6')">causative<span class="method"></span></span>
with a
<span class="result" data-code="g.variant_origin('Congenital Bile Acid Synthesis Defect 6')">germline<span class="method"></span></span>
origin and records a
<span class="result" data-code="g.functional_impact('Congenital Bile Acid Synthesis Defect 6')">loss of function<span class="method"></span></span>
on
<span class="result" data-code="g.node('Congenital Bile Acid Synthesis Defect 6', 'ACOX2 Loss of Function')">ACOX2 Loss of Function<span class="method"></span></span>.
That node binds the bile acid intermediate oxidase activity as decreased,
conforms to the module
<span class="result" data-code="g.in_module('peroxisomal_metabolic_failure')">peroxisomal_metabolic_failure<span class="method"></span></span>
by its single-enzyme arm, and feeds the block of peroxisomal side-chain
shortening of the C27 bile acid intermediates.

## ClinGen

ClinGen classifies ACOX2 for
<span class="result" data-code="g.clingen_diseases()">1<span class="method"></span></span>
disease, congenital bile acid synthesis defect 6, and both entries record that
tier: Congenital Bile Acid Synthesis Defect 6 as
<span class="result" data-code="g.clingen('Congenital Bile Acid Synthesis Defect 6')">definitive<span class="method"></span></span>,
and Inborn Disorder of Bile Acid Synthesis as
<span class="result" data-code="g.clingen('Inborn Disorder of Bile Acid Synthesis')">definitive<span class="method"></span></span>
for its BASD Type 6 subtype.
