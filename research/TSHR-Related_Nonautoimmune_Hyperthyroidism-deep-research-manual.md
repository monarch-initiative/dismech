---
provider: manual_pubmed_review
model: n/a
cached: false
start_time: '2026-12-22T20:08:12Z'
end_time: '2026-12-22T20:52:00Z'
duration_seconds: 2628.0
citation_count: 52
notes: >
  No automated deep-research provider was available in this environment, so
  this review was compiled by direct literature search. Six PubMed E-utilities
  searches were run ("familial nonautoimmune hyperthyroidism" and its
  hyphenated form, 36 records; "nonautoimmune hyperthyroidism" unrestricted,
  158; autosomal dominant hyperthyroidism with TSHR and germline or familial,
  28; TSHR with activating or gain-of-function and germline, 116; congenital
  hyperthyroidism with TSHR and mutation, 35; and a genereviews[book] search
  for the disease names and the gene, 0 records), giving 170 unique records
  whose titles were all reviewed. About 70 in-scope abstracts were read in
  full. Nine open-access papers were read in full text from PMC: PMC4396564
  (G431S family and review of 144 reported patients), PMC12597187 (de novo
  A623V case with a tabulated review of 22 sporadic congenital cases),
  PMC11143923 (patient cohorts, FinnGen screen and the M453T knock-in mouse),
  PMC12504001 (two severe de novo cases), PMC8009563 (four-generation
  family), PMC11408929 (I640V family with per-member thyroid function),
  PMC10983094 (D619H family), PMC8900074 (sporadic V656F neonatal case) and
  the cached full text of PMID:42367683 (D633N, with the functional assay and
  a variant table). ClinicalTrials.gov could not be reached from this
  environment, so no trial search was possible; none of the retrieved papers
  mentions a trial in this disease, and all of them state that no randomised
  controlled trial exists. Two abstract-only historical reports
  (PMID:7800007, PMID:9360555) and several non-English papers were read as far
  as PubMed provides them. The GeneReviews search found no chapter for the
  disease or for TSHR; the repository's offline Bookshelf check agrees
  (NO_CHAPTER for both GeneReviews and StatPearls). No ClinGen or GenCC
  gene-disease validity record for TSHR and this disease was found in the
  repository's cached structured records, and the external gene-curation
  hosts used for such lookups are not reachable here, so no validity tier was
  copied.
---

## Question

Provide a disease-level review of familial hyperthyroidism due to activating
mutations of the TSH receptor (MONDO:0012203; OMIM 609152; Orphanet 424)
suitable for dismech curation: disease framing and the lump-or-split
questions against sporadic congenital disease, somatic toxic nodules and
familial gestational hyperthyroidism; genetics (alleles, inheritance,
penetrance, gene-disease validity); mechanism; phenotypes with frequencies;
diagnosis; epidemiology; treatment; natural history; and open questions.

## Output

# TSHR-Related Nonautoimmune Hyperthyroidism

## 1. Disease framing, nomenclature and lump/split

The disease is hyperthyroidism caused by a heterozygous germline missense
variant that activates the thyrotropin receptor without its ligand. It was
defined in 1994, when two large pedigrees with dominant antibody-negative
hyperthyroidism (then called toxic thyroid hyperplasia) were shown to carry
TSHR p.Val509Ala and p.Cys672Tyr, both of which raised basal adenylyl cyclase
activity in transfected COS-7 cells; the authors called it the germline
counterpart of hyperfunctioning thyroid adenomas [PMID:7920658]. Sporadic
congenital cases from de novo variants were described from 1995 to 1997
[PMID:7800007; PMID:9427897; PMID:9360555; PMID:9349581].

Three lumping questions arise.

*Familial versus sporadic congenital.* The literature names these separately
(FNAH and PSNAH or SNAH) and the European Thyroid Association guideline gives
each its own diagnostic criteria, but the criteria differ only in family
history versus persistent isolated neonatal hyperthyroidism, and the genetics
and management are the same [PMID:24783013]. Reviews describe them as the
inherited and the de novo presentation of one condition
[PMID:20138963; PMID:28648513], a 2025 systematic review pools them as
"germline TSHR activating mutation associated hyperthyroidism" [PMID:40470728],
and OMIM 609152 covers both. De novo variants cluster at the severe end:
infantile-onset probands were familial in only 19.4% of cases against 93.9%
of childhood-onset and 84.6% of adult-onset probands [PMID:40470728], and the
sporadic/somatic variant set is on average more strongly activating in vitro
than the exclusively familial set [PMID:21190443; PMID:20138963]. The split is
therefore quantitative, not mechanistic, and a de novo allele is transmissible:
p.Asp619Gly was first reported in a sporadic adolescent case and later in a
family [PMID:33180037], and p.Ala623Val appears both de novo [PMID:41216432]
and in a family. This review recommends one entry covering both, with the
severe congenital end described as part of the spectrum.

*Germline versus somatic.* Many of the same substitutions occur somatically in
toxic thyroid nodules. One line of argument holds that familial disease,
sporadic congenital disease and autonomous adenomas are "facets of the same
disease, genetic hyperthyroidism" whose expression depends on the strength of
activation, its timing and the number of affected cells [PMID:20926595], and
gene-expression profiles support a shared qualitative mechanism: 93% of the
474 genes regulated in familial thyroid tissue were similarly regulated in
autonomous adenomas, with the adenoma changes stronger and more numerous
[PMID:19383781]. Against lumping, a somatic variant affects one clone in an
adult gland rather than every thyrocyte from embryogenesis, which is what
makes relapse after partial ablation the signature of the germline disease,
and the clinical presentations and treatments differ. Somatic nodular disease
should stay a separate entry.

*Familial gestational hyperthyroidism.* Also germline TSHR, but the variants
widen the receptor's hormone specificity so that chorionic gonadotropin
activates it at normal pregnancy concentrations, rather than making it
constitutively active; thyrotoxicosis is confined to pregnancy. The two are
distinct entities, and recent functional work confirms that constitutive
activity and chorionic gonadotropin hypersensitivity are separable properties
[PMID:38194289].

*A naming problem to report upstream.* MONDO:0012203 carries "resistance to
thyroid stimulating hormone" (sourced to Orphanet:424) as an exact synonym.
That name belongs to the opposite, loss-of-function TSHR condition, and should
not be used for this disease.

## 2. Genetics

Inheritance is autosomal dominant with high penetrance for a biochemical
abnormality but highly variable expressivity. In one four-generation Slovenian
family 11 members were affected, with onset from 6 to 51 years [PMID:33816077];
in a recent family with p.Gly413Ser, nine affected members carried the variant
and three unaffected relatives did not, with age at diagnosis from 10 to 73
years [PMID:42665942]. A family with p.Ile640Val showed the full range at once:
overt hyperthyroidism in two members, mild hyperthyroidism in two more and a
72-year-old carrier fluctuating between euthyroidism and subclinical
hyperthyroidism without treatment [PMID:39301178]. Carriers can be detected by
a suppressed TSH alone for decades [PMID:33669123].

Nearly all alleles are missense substitutions in exon 10, which encodes the
transmembrane domain, with transmembrane helix 6 the commonest location
[PMID:38566871; PMID:41216432]. Extracellular-domain alleles are rare but real:
p.Ser281Asn, p.Asn406Ser, p.Leu267Phe and, in the leucine-rich repeat domain,
p.Ser237Asn [PMID:38194289; PMID:39987906]. One cytoplasmic-tail allele
(p.Ile691Phe) has been reported [PMID:21283701], although a later re-test found
no constitutive activity for it [PMID:20846293]. Counts in the literature are
41 families and 22 molecularly confirmed sporadic congenital cases
[PMID:34866058; PMID:41216432], with 82 probands and 47 distinct variants in
the most recent pooled review [PMID:40470728]; an earlier review tabulated 144
patients across both forms [PMID:25873976].

Gene-disease validity: no ClinGen or GenCC record for TSHR and this disease
could be retrieved in this environment. The published basis is nevertheless
strong - multiple multigenerational pedigrees with complete co-segregation,
de novo occurrence in sporadic cases confirmed by parental testing, and
functional demonstration of ligand-independent cAMP production for most
alleles. Individual variants are another matter: four of five variants
previously reported in patients showed no constitutive activity when retested
with receptor cell-surface expression controlled for [PMID:20846293], and one
reported variant (p.Asn372Thr) is carried by 13 euthyroid family members, the
single hyperthyroid relative also carrying a somatic activating allele
[PMID:18466076]. A published variant is therefore not by itself evidence of
activation, which is why the guideline requires functional characterisation of
every new allele [PMID:24783013].

## 3. Mechanism

TSHR is a G protein-coupled receptor on the basolateral membrane of thyroid
follicular cells. TSH binding activates Gs and adenylyl cyclase, raising cAMP,
which drives iodide uptake, hormone synthesis and thyrocyte proliferation;
higher concentrations also engage Gq/11 and phospholipase C
[PMID:38194289; PMID:42367683]. The activating variants destabilise the
inactive receptor conformation - usually by disturbing interhelical packing,
as at Asp633, which holds transmembrane helix 6 against helix 7
[PMID:41064600; PMID:38194289] - so signalling continues without ligand.

The shared, well-evidenced step is constitutive activation of the cAMP arm.
Three familial alleles raised basal cAMP with no change in basal inositol
phosphate accumulation [PMID:8636266], and p.Gly413Ser raised basal cAMP about
threefold with unchanged inositol phosphate and TSH-stimulated responses
[PMID:42665942]. Gq/11 involvement is allele-specific: some variants activate
both arms, others lose the Gq/11 response to TSH almost entirely
[PMID:20501679; PMID:21283701]. The consequences are TSH-independent thyroid
hormone production, with pituitary TSH suppressed by feedback, and continuing
proliferation of the whole follicular epithelium, giving a diffuse goitre that
becomes nodular with time.

Two results qualify the picture and are recorded as disagreements in the
entry. First, in thyroid tissue from nine patients, iodide metabolism,
hydrogen peroxide, cAMP and inositol phosphate generation measured ex vivo,
with or without TSH, were normal rather than raised; the mitogenic response of
cultured patient thyrocytes to TSH was normal but more sensitive to the
hormone, and only the gene-expression profile revealed the autonomous
phenotype [PMID:19383781]. So the constitutive signal shown in transfected
cells is not reproduced as a measurably raised second-messenger output in the
patient gland. Second, iodine supply modifies the phenotype: in the M453T
knock-in mouse hyperthyroidism, thyroid growth and the Ki67 proliferation
index (7.2% in mutants against 1.7% in wild type on an iodine-sufficient diet)
were greatest on sufficient iodine and were ameliorated by iodine excess
[PMID:38194289], whereas two human families with anticipation of onset across
generations had it attributed to rising regional iodine intake
[PMID:29225840; PMID:17696839] - an inference, with no intake measured. The
direction of the iodine effect in humans is therefore unsettled.

Extrathyroidal receptor expression may matter. Several patients keep an
inappropriately low TSH when euthyroid, and even when hypothyroid years after
ablation, with a blunted response to thyrotropin-releasing hormone and no
pituitary atrophy on imaging [PMID:33669123; PMID:37908476]; central TSHR
activation has been proposed but not demonstrated for a patient allele.

## 4. Phenotypes and frequencies

Hyperthyroidism is obligate but its severity tracks age at onset. Among 82
pooled probands, median free T3 and free T4 as multiples of the upper limit of
normal were highest in infantile onset (3.1 and 3.4), then childhood (1.6 and
1.9), then adult onset (1.2 and 0.8); all infantile- and childhood-onset
probands had overt hyperthyroidism, while about a third of adult-onset cases
were subclinical [PMID:40470728]. The hyperthyroidism does not remit: in 89
antibody-negative hyperthyroid adults, none of the four variant carriers
reached euthyroidism during follow-up, against remission in 23.5% of
non-carriers [PMID:24279482].

Goitre is common and grows while the gland is in place [PMID:34866058], but is
not universal - affected adults in the p.Ile640Val family had normal thyroid
volumes and no progression [PMID:39301178]. Resected glands show diffuse
follicular hyperplasia [PMID:41064600].

Features of fetal and early-childhood hormone excess, from the review of 22
molecularly confirmed sporadic congenital cases: advanced bone age 63.6%
(14/22), craniosynostosis 31.8% (7/22), neurological involvement 36.4% (8/22,
mostly developmental delay, with two ventriculomegaly), cardiovascular
complications 9.1% (2/22), and fetal or neonatal onset in 72.7% (16/22)
[PMID:41216432]. Across all reported cases of activating variants, mean
gestation was 35.8 weeks against 39.4 weeks for inactivating TSHR variants
(P = 0.003) and mean birth weight 2338 g against 3470 g (P = 0.004)
[PMID:15163335]. In the older review of 144 patients, intellectual disability
was recorded in 5.6% (8/144), all diagnosed by 24 months, and eye findings in
20/144, which the authors note is at odds with the exclusion of autoimmune eye
signs from the original disease definition [PMID:25873976].

Other reported features: tachycardia, weight loss, hyperactivity and tremor as
the classical thyrotoxic signs [PMID:33669123]; failure to thrive in infancy,
sometimes leading first to a gastroenterology referral [PMID:25873976];
tall stature and accelerated growth [PMID:34142359; PMID:33669123];
neuromuscular weakness attributable to the hormone excess rather than
autoimmunity [PMID:16188864]; mitral valve prolapse with regurgitation in one
family [PMID:10199795] and severe chordal mitral valve disease in de novo
cases [PMID:41216432; PMID:41064600]; arrhythmia, thromboembolism and cardiac
insufficiency in late-diagnosed adults [PMID:33816077]; and, in one family with
p.Met453Thr, bilateral short fifth metacarpals and short middle phalanges of
the fifth fingers in all three affected members [PMID:18681856], with
brachydactyly later reported in a sporadic case [PMID:41018437]. Thyroid
hypertrophy displaced the recurrent laryngeal nerves in two severely affected
children, both of whom suffered nerve injury at thyroidectomy despite an
experienced surgeon [PMID:41064600].

Thyroid cancer is not established as part of the human disease. Mice
homozygous for the patient-derived D633H allele almost all developed papillary
thyroid carcinoma by one year [PMID:30132406], and heterozygous mice developed
it too, at a lower prevalence [PMID:37855416; PMID:41064600]; at two months
the heterozygotes had shown only a suppressed thyrotropin, which describes
their thyroid function and not their tumour outcome [PMID:30132406]. The M453T
homozygotes showed papillary-carcinoma-like change [PMID:38194289]. Patients
are heterozygous, so the mouse data do not exclude a risk for them, but the
human carcinoma reports with TSHR variants concern somatic variants in the
tumour [PMID:30416831; PMID:35319493].

## 5. Diagnosis

Suppressed TSH with raised free T4 or free T3, negative thyrotropin receptor
and thyroid-stimulating antibodies, no other autoimmune features, diffuse
tracer uptake, and either a family history of antibody-negative thyrotoxicosis
across generations or persistent isolated neonatal hyperthyroidism; relapse
after antithyroid drug withdrawal or after subtotal thyroidectomy is part of
the criteria [PMID:24783013]. Confirmation is TSHR sequencing, with cascade
testing of relatives including asymptomatic and euthyroid ones
[PMID:24783013; PMID:42665942]. Antibody negativity alone is weak evidence:
10.3% of antibody-negative hyperthyroid patients without a variant became
antibody-positive during follow-up [PMID:24279482], and in 78 antibody-negative
UK adults no TSHR variant met ACMG pathogenicity criteria, so routine
sequencing of such adults is not supported [PMID:30372544].

## 6. Epidemiology

No population prevalence exists. Disease-cohort fractions: 1 of 121 Danish
patients with juvenile thyrotoxicosis (0.8%) and 1 of 17 with presumed
non-autoimmune juvenile thyrotoxicosis [PMID:15384882]; 4 of 89 Japanese
antibody-negative hyperthyroid adults with diffuse goitre (4.5%), three of them
with definitively activating variants [PMID:24279482]; under 5% of
antibody-negative subclinical or overt hyperthyroidism with diffuse goitre
[PMID:39301178]; 2 of 34 neonates referred for hyperthyroidism had permanent
non-autoimmune disease, one germline and one somatic [PMID:33465046]. Published
case counts are 41 families and 22 sporadic congenital cases
[PMID:34866058; PMID:41216432]. Because mild carriers are found only by family
screening, these counts understate the true frequency.

## 7. Treatment

No randomised trial exists; the evidence is case series and one guideline.
Antithyroid drugs (methimazole, thiamazole, carbimazole, propylthiouracil)
control thyrotoxicosis - in one neonatal-onset case carbimazole held it for
5.9 years [PMID:16260895] - but do not induce remission, and goitre often grows
under treatment [PMID:34866058]. The guideline strongly recommends complete
ablation by total thyroidectomy followed by radioiodine, with radioiodine
recommended in children over 5 years, because any remnant carries the variant
and regrows [PMID:24783013; PMID:9867189]. Relapse after repeated subtotal
thyroidectomy is well documented [PMID:18528812; PMID:9349581]. Two
qualifications: ablative therapy is not necessary for late-onset mild familial
disease without other conditions [PMID:39301178], and fractionated radioiodine
alone (six 13 mCi doses over 17 years) controlled function and shrank a 370 mL
goitre to 18 mL without relapse in one patient [PMID:37908476]. Adverse
outcomes are reported: potassium iodide was ineffective after four months in a
75-year-old woman, and the subsequent radioiodine was followed by severe
destructive thyroiditis with worsening thyrotoxicosis and heart failure,
requiring total thyroidectomy [PMID:42367683]. Genetic counselling and
presymptomatic testing of relatives are part of management
[PMID:9867189; PMID:28648513].

## 8. Natural history

Untreated, the disease progresses: thyroid hormone output and gland size
increase over years to decades, even in carriers who start with nothing but a
suppressed TSH [PMID:33669123]. In a four-generation family, the first
generation to be recognised was diagnosed only after cardiac complications at
40 to 60 years, while later generations, diagnosed in childhood because the
family history was known, had fewer early cardiovascular complications
[PMID:33816077]. Congenital disease recognised late leads to craniosynostosis,
hydrocephalus, developmental delay and, in the severest reported cases,
valvular heart disease requiring surgery [PMID:41216432; PMID:41064600]. Where
treatment is early and complete, growth and development are normal
[PMID:25873976; PMID:33443352]. Late onset at 75 years with a modestly
activating variant shows the other end of the range [PMID:42367683].

## 9. Open questions

1. Does in vitro constitutive activity predict the clinical course? Systematic
   re-analysis of published sporadic cases found no association between linear
   regression analysis of constitutive activity and any of ten clinical signs
   [PMID:19636218], and correlation of onset age with genotype is only moderate
   [PMID:40470728], while individual case reports routinely assume the link.
2. Why is the constitutive signal not measurable in patient thyroid tissue
   [PMID:19383781]?
3. Which way does iodine intake act in patients, given that the mouse model is
   ameliorated by iodine excess [PMID:38194289] while human anticipation has
   been attributed to rising intake [PMID:29225840; PMID:17696839]?
4. Is there any excess thyroid cancer risk in heterozygous germline carriers,
   given that heterozygous as well as homozygous D633H mice develop papillary
   carcinoma [PMID:30132406; PMID:37855416] while no excess has been reported
   in human germline cohorts?
5. What explains the central TSH dysregulation seen in a subset of patients
   [PMID:33669123; PMID:37908476]?
6. Are the skeletal findings (short fifth metacarpals and middle phalanges)
   and the valvular findings part of the disease, or incidental? Neither has
   been looked for systematically [PMID:18681856; PMID:41216432].

## Reference Validation

Checked with `linkml-reference-validator` 0.8.0.

| Outcome | Count |
| --- | --- |
| References checked | 52 |
| Resolved | 52 |
| Unresolved (possible confabulation) | 0 |
| Unverifiable | 0 |
| Quoted claims checked | 1 |
| Quoted claims found in source | 1 |
| Quoted claims **not** found in source | 0 |
| References weighed for topical relevance | 52 |
| On topic | 46 |
| Off topic | 0 |

All extracted references resolved successfully.

## Term Validation

Checked with `linkml-term-validator` 0.4.5, through the `ols:` adapter.

| Outcome | Count |
| --- | --- |
| Terms checked | 2 |
| Resolved | 1 |
| Unresolved (possible confabulation) | 0 |
| Obsolete | 0 |
| Unverifiable | 0 |
| Not in the configured ontologies | 1 |

### Terms from ontologies the report was not asked to use

The report was asked for terms from a fixed set of ontologies, and these come from others, so they were not looked up. Nothing here is evidence of fabrication; it does mean the report reached outside the ontologies it was given:

- `Orphanet:424` (1 mention)

1 of 2 terms resolved to a current term; the rest could not be looked up either way.
