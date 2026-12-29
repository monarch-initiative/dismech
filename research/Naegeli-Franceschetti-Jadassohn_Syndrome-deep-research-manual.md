---
provider: manual_pubmed_review
model: n/a
cached: false
start_time: '2026-12-17T11:49:47Z'
end_time: '2026-12-17T11:51:16Z'
duration_seconds: 89.0
citation_count: 25
notes: >
  No automated deep-research provider was available in this environment (no
  provider API keys were configured and the claude CLI was not signed in, so
  the claude_code provider could not run). This review was compiled by direct
  PubMed literature search (PubMed E-utilities esearch/esummary for
  "Naegeli-Franceschetti-Jadassohn", "Naegeli syndrome" and KRT14 head-domain
  terms, plus abstract and open PMC full-text retrieval through the repository's
  reference fetcher) and reading of the retrieved abstracts and full texts.
  Several key primary reports (PMID:30968399, PMID:32282935, PMID:20587992,
  PMID:20180888, PMID:21734713) have no abstract or open full text in
  PubMed/PMC; for these only the title was available and statements about them
  are restricted to what the title says. No GeneReviews chapter specific to
  NFJS was found; ClinicalTrials.gov could not be searched from this
  environment and no trial was mentioned in the literature. Every PMID cited
  below was retrieved during this session.
---

## Question

Provide a disease-level review of Naegeli-Franceschetti-Jadassohn syndrome
(NFJS; Naegeli syndrome; MONDO:0008059; OMIM 161000) suitable for dismech
curation: disease framing and lump/split (especially against dermatopathia
pigmentosa reticularis and KRT14 epidermolysis bullosa simplex), etiology and
genetics, mechanism, histopathology, phenotypes with frequencies, subtypes,
diagnosis and biomarkers, epidemiology, treatments and trials, natural
history.

## Output

# Naegeli-Franceschetti-Jadassohn Syndrome (NFJS)

## 1. Disease framing, nomenclature and lump/split

NFJS is a rare autosomal dominant ectodermal dysplasia first described by
Naegeli in 1927 in a Swiss family that was re-examined by Franceschetti and
Jadassohn in 1954 and again 65 years after the first description by Itin and
colleagues [PMID:8496458; PMID:31148864]. Its core features are reticulate
hyperpigmentation that begins in early childhood and fades after puberty,
absent dermatoglyphics, hypohidrosis, palmoplantar keratoderma, nail
dystrophy and dental (enamel) anomalies [PMID:16960809; PMID:18049449;
PMID:8496458].

Lump/split:

- **Dermatopathia pigmentosa reticularis (DPR; MONDO:0007445; OMIM 125595)**
  is allelic: both are caused by heterozygous truncating KRT14 head-domain
  variants [PMID:16960809]. DPR is distinguished by lifelong persistence of
  pigmentation, diffuse alopecia and absence of dental anomalies
  [PMID:12230514; PMID:40093016]. Some authors regard the two as forms of one
  disorder ("NFJS/DPR") [PMID:26753140], and one report describes
  intrafamilial overlap of the two phenotypes with the same KRT14 frameshift
  (title only available) [PMID:30968399]. MONDO and OMIM keep them as separate
  diseases, and dismech already carries a separate DPR entry whose notes state
  NFJS is curated separately. A separate DISEASE entry for NFJS that keeps the
  DPR boundary explicit is therefore appropriate.
- **KRT14 epidermolysis bullosa simplex (EBS)** is caused by variants in the
  central alpha-helical rod domain acting dominant-negatively; NFJS/DPR
  variants lie in the non-helical head (E1/V1) domain and truncate very early
  [PMID:16960809; PMID:10971341]. These are mechanistically distinct
  disorders of the same gene.
- Phenocopies: patients with an NFJS-like phenotype plus growth retardation,
  microcephaly and developmental delay had no KRT14 variant and may represent
  a separate entity [PMID:21252004]; a family with reticulate pigmentation,
  milia and normal sweating was proposed as a special form of NFJS or a new
  entity [PMID:8548993]. Differential diagnoses include dyskeratosis
  congenita, poikiloderma Clericuzio type, Dowling-Degos disease and other
  hereditary reticulate pigmentary disorders [PMID:21252004; PMID:39139099;
  PMID:37372478].

## 2. Etiology and genetics

- Linkage: a British family mapped NFJS to 17q21 (two-point LOD 4.166 at
  D17S1787), within a 26.97 cM interval containing the type I keratin cluster
  [PMID:10998145]. The original Swiss family narrowed the interval to 6 cM
  (maximum multipoint LOD 2.7 at D17S800); 18 candidate genes were excluded
  [PMID:12230514].
- Gene identification: combined multipoint LOD 8.3 at D17S800; heterozygous
  nonsense or frameshift KRT14 variants segregated with disease in one DPR and
  four NFJS families, all in the region encoding the non-helical head (E1/V1)
  domain and predicted to terminate translation very early [PMID:16960809].
- Further NFJS variants of the same class were reported and shown to cause
  haploinsufficiency for keratin 14 [PMID:18049449]. A recurrent c.54C>A
  (p.Cys18*) nonsense variant was found in two families with shared haplotypes
  (summarised from the founder-mutation letter in the systematic review
  [PMID:40093016]; the letter itself, PMID:32282935, has no abstract).
- Inheritance is autosomal dominant [PMID:16960809]; the systematic review
  of 33 published patients classified 90% as autosomal dominant
  [PMID:40093016]. ClinGen has no gene-disease validity curation for KRT14 and
  MONDO:0008059 in the repository's snapshot.
- Missense KRT14 variant with a DPR/NFJS phenotype: reported (title only)
  [PMID:20180888].

## 3. Mechanism

1. Heterozygous truncating variant in the KRT14 E1/V1 head-domain region
   produces a premature termination codon close to the start of translation
   [PMID:16960809; PMID:40093016].
2. The result is haploinsufficiency for keratin 14 (reduced K14 rather than a
   dominant-negative mutant protein) [PMID:18049449].
3. Reduced KRT14 expression increases keratinocyte susceptibility to
   TNF-alpha-induced apoptosis in a HaCaT model; the effect was not seen with
   doxycycline, a negative regulator of TNF-alpha pro-apoptotic signalling
   [PMID:18049449]. Type I keratins (K18 and K14) bind TRADD, and K18 binding
   attenuates TNF-induced apoptosis [PMID:11684708]; in EBS models mutant K14
   has reduced affinity for TRADD [PMID:14660619]. The N-terminal part of
   keratins has been shown to protect against pro-apoptotic signals
   [PMID:16960809].
4. Patient skin shows increased apoptotic activity in the KRT14-expressing
   basal cell layer [PMID:16960809].
5. Apoptosis and basal-layer damage are proposed to underlie the skin and
   nail anomalies, and KRT14 is proposed to act in the ontogenesis of
   dermatoglyphics and sweat glands [PMID:16960809; PMID:40093016]. Pigment
   incontinence with dermal melanophages and colloid-amyloid bodies in the
   superficial dermis is the histological substrate of the reticulate
   pigmentation [PMID:8219417; PMID:40093016].
6. Caveats: complete K14 loss (homozygous truncation) causes recessive EBS
   with blistering and absent basal keratin filaments rather than NFJS
   [PMID:7525407; PMID:10971341], and carrier parents of recessive K14-null
   EBS are unaffected [PMID:10971341]; one report explicitly questions the
   haploinsufficiency model of NFJS on these grounds (title only)
   [PMID:21734713]. Why haploinsufficiency for head-domain alleles gives an
   ectodermal dysplasia while heterozygous null carriers are reported
   unaffected remains unresolved.

## 4. Histopathology

Pigment incontinence in the upper dermis, hyperpigmentation of the basal
layer, melanophages in the papillary dermis; epidermal atrophy, vacuolar
degeneration, dyskeratotic cells and basal-cell apoptosis in 18.2% of
reported biopsies; diffuse pigmentation and pigment incontinence in 36.4%
[PMID:40093016; PMID:26753140; PMID:31148864]. Colloid-amyloid bodies in the
superficial dermis and around sweat glands in the original family
[PMID:8219417]. Eccrine glands appear histologically normal in number and
structure [PMID:37372478].

## 5. Phenotypes with frequencies

From the 2025 systematic review of 33 published patients [PMID:40093016]:

| Feature | Frequency |
|---|---|
| Reticulate hyperpigmentation (neck, trunk, flexures, proximal limbs) | 30/33 (90.9%) |
| Nail dystrophy, onycholysis, subungual hyperkeratosis | 27/33 (81.8%) |
| Palmoplantar keratoderma / keratosis | 27/33 (81.8%) |
| Dental anomalies (enamel defects, yellow discolouration) | 25/33 (75.8%) |
| Hypohidrosis | 24/33 (72%) |
| Hypoplastic or absent dermatoglyphics | 11/33 (32.4%, likely under-reported) |
| Pigmentary dilution of hair with brown patches | 3/33 |

In the original family all patients lacked dermatoglyphics, teeth were always
severely affected with early total loss, hypohidrosis was the main problem and
constant, palmoplantar keratoderma could coexist with punctate keratoses, and
four patients had congenital malalignment of the great toenails
[PMID:8496458]. Hypohidrosis reflects a marked reduction in activated sweat
gland density on starch-iodine testing, although thermoregulation under
moderate heat stress was preserved in two patients [PMID:8219418]. Heat
intolerance is described [PMID:12230514; PMID:37372478]. Neonatal blistering
or occasional skin blistering is reported in some patients [PMID:40093016].
Oral findings: tongue pigmentation, carious and missing teeth, retained teeth
[PMID:31148864; PMID:40469827]. Atrophic skin over the dorsal hands and feet
[PMID:26753140; PMID:24261749].

## 6. Subtypes

None defined in MONDO or OMIM. The NFJS/DPR overlap and reported phenocopies
are discussed above.

## 7. Diagnosis and biomarkers

Diagnosis is clinical (reticulate pigmentation of childhood onset with absent
dermatoglyphics, hypohidrosis, keratoderma and dental anomalies), supported by
skin histology and confirmed by sequencing KRT14 for a heterozygous
head-domain truncating variant [PMID:16960809; PMID:40093016]. Absent
fingerprints can be the presenting finding, as in a man discovered at a
military application [PMID:24261749]. A diagnostic algorithm for hereditary
reticulate pigmentary disorders is available [PMID:39139099]. No GeneReviews
chapter for NFJS exists.

## 8. Epidemiology

Estimated incidence one in 2-4 million [PMID:31148864; PMID:26753140;
PMID:40469827]; only three families were known by 1993 [PMID:8496458]; 33
published patients were pooled in 2025 [PMID:40093016]. No racial
predilection [PMID:37372478].

## 9. Treatment, management and trials

No established treatment protocol; management is symptomatic
[PMID:40093016]. Reported measures: photoprotection, dental care, avoidance of
strenuous activity, hydration, topical emollients [PMID:26753140];
multidisciplinary dental and dermatological supportive care
[PMID:40469827]. Doxycycline blocked the increased TNF-alpha-induced
apoptosis in KRT14-deficient keratinocytes in vitro and is proposed but
untested clinically [PMID:18049449; PMID:40093016]. No clinical trials found.

## 10. Natural history

Pigmentation begins at about age 2 years without a preceding inflammatory
stage, fades after puberty and may disappear completely in old age
[PMID:8496458; PMID:40093016]; spontaneous fading is also documented (title
only) [PMID:20587992]. Hypohidrosis and keratoderma are lifelong; dental
disease leads to early tooth loss [PMID:8496458]. Life expectancy is not
reported to be reduced.

## 11. Open questions

- Reconciling haploinsufficiency with unaffected heterozygous carriers of
  recessive K14-null EBS alleles [PMID:10971341; PMID:21734713].
- What separates NFJS from DPR with the same variant class [PMID:30968399].
- Mechanism of pigment fading after puberty.

## References

See the citations sidecar.
