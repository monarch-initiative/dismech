---
provider: manual_pubmed_review
model: n/a
cached: false
start_time: '2026-12-12T22:18:38Z'
end_time: '2026-12-12T22:31:00Z'
duration_seconds: 742.0
citation_count: 49
notes: >
  No automated deep-research provider was available in this environment (no
  provider API keys were configured and the claude CLI was not signed in, so
  the claude_code provider could not run). This review was compiled by direct
  PubMed/literature search (NCBI E-utilities esearch/efetch and the PubMed
  search tool), reading abstracts and, where already cached in
  references_cache/, full text. Every PMID cited below was retrieved during this
  review. ClinicalTrials.gov could not be reached from this environment, so no
  NCT identifiers were retrieved or are claimed. MONDO subtype coverage was
  checked against OLS4 (MONDO:0015291 has no child classes).
---

## Question

Provide a disease-level review of herpes simplex virus (HSV) stromal keratitis
(MONDO:0015291) suitable for dismech curation: disease framing and lump/split
decisions, etiology and host susceptibility, mechanism, histopathology,
phenotypes with frequencies, subtypes with MONDO/OMIM identifiers, diagnosis and
differential diagnosis (including HSV endotheliitis/disciform keratitis),
epidemiology (incidence/prevalence), treatment (topical corticosteroid, topical
and oral antivirals including trifluridine, ganciclovir gel, acyclovir,
valacyclovir and famciclovir, prophylaxis, immunomodulators, surgery), clinical
trials, natural history and outcomes.

## Output

# Herpes Simplex Virus Stromal Keratitis: Manual Literature Review

## 1. Disease framing and lump/split

HSV keratitis is conventionally classified by the primary corneal layer involved
and by whether the lesion is infectious, immune or neurotrophic. The Holland and
Schwartz classification recognises four categories: infectious epithelial
keratitis, neurotrophic keratopathy, stromal keratitis (subdivided into
necrotizing and immune stromal keratitis) and endotheliitis (disciform, diffuse
and linear) (PMID:10090359). MONDO mirrors this split: herpes simplex virus
keratitis (MONDO:0015288) has two children, stromal keratitis (MONDO:0015291) and
endotheliitis (MONDO:0015292); MONDO:0015291 itself has no child classes, so the
necrotizing and immune forms have no MONDO or OMIM identifiers (OLS4 search,
this review).

Stromal keratitis is mechanistically distinct from epithelial keratitis. Epithelial
disease is a directly cytopathic infection of the epithelium, whereas stromal
keratitis is a recurrent immunoinflammatory lesion in which "CD4+ T cell reaction
to viral antigens in the cornea remains the most likely pathogenic mechanism"
(PMID:22944008), and much of the morbidity "is thought to result from CD4+ T-cell
destruction in the inflammatory response to the virus, in addition to direct viral
effects" (PMID:22542912). Stromal keratitis is thought to occur more commonly in
recurrences (PMID:22542912). It is described as a leading cause of infectious
corneal blindness in the developed world (PMID:22542912, PMID:22944008) and an
important indication for penetrating keratoplasty (PMID:19298901). Splitting
stromal keratitis from epithelial keratitis and from endotheliitis is therefore
justified by both classification and treatment evidence (the Herpetic Eye Disease
Study, HEDS, ran separate trials for stromal disease; PMID:7997324, PMID:7997323).
Necrotizing versus immune (non-necrotizing) stromal keratitis are severity and
mechanism variants of one disease and are best kept as subtypes rather than
separate entries (PMID:10090359, PMID:22944008).

## 2. Etiology, host susceptibility and "genetics"

The agent is HSV-1 in the large majority of cases; HSV-1 "has a much greater
association with ocular pathology" than HSV-2 (PMID:22542912). After primary
orofacial or ocular infection the virus establishes lifelong latency in the
trigeminal ganglion; recurrent ocular disease usually follows reactivation and
anterograde axonal transport back to the cornea (PMID:22944008, PMID:16807055).
Kaye and Choudhary note that the cornea itself may also harbour virus, offering a
second possible source of recurrence (PMID:16807055); corneal latency remains
controversial (PMID:22542912).

There is no Mendelian genetics. Disease expression reflects an interaction between
viral strain and host immunity: "The pathogenesis and severity of HSK is largely
determined by an interaction between viral genes encoded by the strain of HSV-1
and the make up of the host's immune system", and the ability of a strain to cause
stromal disease correlates with its ability to induce corneal vascularisation
(PMID:16807055). Human host-genetic data are sparse: a small HLA study of 48
patients with recurrent stromal keratitis found a nominal HLA-Aw30 excess that did
not survive correction and an unconfirmed HLA-DRw3 signal (PMID:7356786). No
penetrance figure, variant classes or validated modifier genes exist; for a
non-genetic infectious disease the genetics checklist dimension is N/A.

Clinical risk factors for HSV eye disease include atopy (OR 1.9 overall and 4.8
for severe atopy in Northern California, PMID:17056358; OR 2.6, rising to 8.9 with
two or more atopic conditions, in Hawaii, PMID:24370901) and, in a Taiwanese
national case-control study, corneal abrasion, diabetes, hyperlipidaemia, chronic
renal disease, coronary disease and HIV infection (PMID:39741594). In a prospective
HEDS cohort nested in the prophylaxis trial, psychological stress, systemic
infection, sunlight, menstruation, contact lens wear and eye injury were not
triggers of recurrence once recall bias was controlled (PMID:11115255). A prior
stromal episode is the strongest predictor of another: in the HEDS placebo arm,
previous stromal keratitis increased the 18-month risk of stromal recurrence
10-fold, with risk rising with the number of previous episodes (PMID:11248812).
Overweight (BMI >= 24) predicted recurrence during valacyclovir prophylaxis in a
Taiwanese cohort of 56 patients (37.5% recurred; PMID:36560816).

## 3. Mechanism

**Latency, reactivation and spread.** Latent HSV-1 in trigeminal neurons is
maintained as an episome with transcription largely restricted to the
latency-associated transcript (LAT) region (PMID:16807055); reactivated virions
travel down ophthalmic-division axons and are shed at the cornea (PMID:22944008,
PMID:39078136).

**Innate phase.** Early events include virus replication, cytokine and chemokine
production, neovascularisation and the influx of inflammatory cells (PMID:15857807).
Infected corneal epithelial cells are a source of VEGF-A (PMID:22944008).

**Adaptive immunopathology.** In the mouse HSK model the T cells recovered from
inflamed corneas are CD4-positive Th1 cells producing IL-2, IFN-gamma and TNF but not
IL-4 or IL-10 (PMID:1357034). Th17 cells contribute, and the balance of Th1/Th17
versus regulatory T cells sets lesion severity (PMID:30941142). Th1 cells drive a
second, lesion-forming neutrophil wave (PMID:22944008, PMID:39078136); neutrophil
depletion reduces HSK in CD4-reconstituted SCID mice, showing neutrophils are
required effectors (PMID:9013983). Neutrophil and macrophage matrix
metalloproteinases break down stromal matrix (PMID:39078136).

**Neovascularisation.** Corneal vascularisation is a central amplifier: VEGF
production by epithelium and neutrophils plus MMP-9-mediated loss of soluble
VEGFR-1 opens the avascular cornea; lymphatics carry antigen to lymph nodes and
blood vessels deliver effector T cells (PMID:22944008, PMID:22892644). Thrombospondins
1 and 2 are anti-angiogenic counter-regulators (PMID:16807055).

**Corneal nerves and endothelium.** HSV causes loss of the sub-basal nerve plexus
with reduced corneal sensation; dry eye and neuropathic pain follow nerve
disruption and pain can persist after the infection resolves (PMID:30317007). In
vivo confocal microscopy (IVCM) shows subbasal nerve density of 1.4 mm/mm2 in
affected eyes versus 14.1 in controls, with reduced density even in the
contralateral eye, and only limited regeneration over about 3 years without
recovery of sensation (PMID:29305292). Endothelial cell density is reduced in
affected eyes (2304 vs 2940 cells/mm2) and, unexpectedly, in contralateral eyes,
correlating with nerve density (PMID:26225629). These findings explain neurotrophic
keratopathy as a late complication.

**Outcome of the cascade.** The chronic immune-inflammatory response produces
scarring, thinning and neovascularisation (PMID:30327839) and progressive
opacification from infiltrate, angiogenesis and nerve loss (PMID:30317007).

## 4. Histopathology

Human histopathology comes mainly from keratoplasty specimens. In an
ultrastructural study of nine corneas grafted after herpetic scarring, six showed
vascularized interstitial keratitis; five of these contained stromal herpesvirus-like
particles, all virus-containing corneas had stromal lymphocytic infiltration (with
macrophages in four), and lymphocytes were seen in close contact with affected
keratocytes, supporting cell-mediated immunity. Corneas with disciform keratitis
were free of virus particles and leukocytes, and retrocorneal ridges appeared to
arise from a granulomatous reaction between stroma and Descemet's membrane
(PMID:6085618). No recent human histopathology series was retrieved in this review,
so histological detail beyond this is not asserted.

## 5. Clinical phenotype and frequencies

Cardinal signs are stromal opacity, edema and neovascularisation (PMID:22944008).
Presenting symptoms are redness, photophobia and pain (PMID:39078136); patients
with HSV keratitis present with eye pain, tearing, redness and foreign body
sensation (PMID:30317007). Non-necrotizing stromal keratitis presents with
localized corneal edema and is often self-limited, whereas necrotizing stromal
keratitis progresses rapidly with stromal infiltrates and widespread inflammation
(PMID:22542912); necrotizing disease threatens melting and perforation
(PMID:22944008). In the HEDS photographic analysis of 169 eyes, stromal keratitis
had a median area of 22.4 mm2, 75% of lesions were centred within 2 mm of the
corneal centre, and larger lesions were associated with worse vision and with
iritis; necrotizing lesions were whiter (PMID:19204233). Accompanying uveitis is
thus part of the stromal keratouveitis picture and was a co-primary outcome of the
HEDS steroid trial (PMID:7997324). Corneal sensation is reduced in affected eyes after HSV keratitis
(mean 2.6 vs 6.0 cm in controls on Cochet-Bonnet testing) and does not recover
over about 3 years (PMID:29305292). Long-term sequelae are
corneal scarring, thinning, neovascularisation and visual impairment
(PMID:30327839, PMID:22944008). Population frequencies for individual signs are
not systematically reported.

## 6. Subtypes

| Subtype | Defining features | Identifier |
|---|---|---|
| Necrotizing stromal keratitis | Epithelial defect over stromal opacity; active viral replication plus immune damage; risk of melt/perforation (PMID:22944008, PMID:10090359) | None in MONDO/OMIM |
| Immune (non-necrotizing, interstitial) stromal keratitis | Stromal inflammation under intact epithelium (PMID:22944008, PMID:10090359) | None in MONDO/OMIM |

**Differential: HSV endotheliitis (disciform keratitis).** Endotheliitis is a
separate category in which the endothelium is the primary site of inflammation,
manifesting corneal edema, keratic precipitates and mild anterior chamber reaction,
clinically linear, sectorial, disciform or diffuse; HSV, VZV and CMV are causes, and
antiviral plus topical corticosteroid treatment is usually effective though
irreversible endothelial dysfunction can follow (PMID:18584561, PMID:10090359). It
has its own MONDO class (endotheliitis, MONDO:0015292). The older term "disciform
keratitis" overlaps both categories; HEDS image analysis treated stromal keratitis
as having disciform geometry (PMID:19204233). Other differentials are bacterial,
fungal, Acanthamoeba and other viral keratitis (PMID:39078136), and CMV must be
considered in acyclovir-refractory cases (PMID:41041036).

## 7. Diagnosis and biomarkers

Diagnosis is clinical on slit-lamp examination (PMID:39078136). PCR, viral culture
and immunofluorescence are the laboratory tools (PMID:32843744), but PCR sensitivity
is limited in immune stromal disease because active replication is usually absent
(PMID:39078136). IVCM documents nerve and endothelial changes (PMID:29305292,
PMID:26225629, PMID:31567695), and metagenomic deep sequencing is an emerging
research tool for atypical cases (PMID:31567695).

## 8. Epidemiology

- **Global.** Farooq and Shukla estimate a minimum annual global incidence of HSV
  keratitis (epithelial and stromal) of roughly 1.5 million, including about 40,000
  new cases of severe monocular visual impairment or blindness each year
  (PMID:22542912). An estimated 500,000 people in the USA have ocular HSV
  (PMID:22542912).
- **Stromal-specific rates.** In Rochester, Minnesota (1950-1982), new stromal
  keratitis occurred at 0.6 per 100,000 person-years and new plus recurrent stromal
  episodes at 2.6 per 100,000 person-years; in a nationwide French study (2002),
  new and recurrent stromal keratitis occurred at 9.2 per 100,000 person-years
  (summarised in PMID:22542912).
- **All ocular HSV.** Olmsted County 1976-2007: 11.8 per 100,000 per year, with no
  secular trend (PMID:20837803). Northern California Kaiser Permanente 1998-1999:
  6.8 new cases per 100,000 person-years, rising with age and highest over 75 years,
  with 18% recurrence over 3 years (PMID:25299934).
- **Recurrence.** 18% of HEDS placebo patients developed stromal keratitis within
  18 months (PMID:11248812).
- **Antiviral resistance.** 6.4% of corneal HSV-1 isolates from 173 immunocompetent
  patients were acyclovir-resistant, mostly through thymidine kinase mutations, and
  most of these patients were refractory to acyclovir (PMID:18627246).

## 9. Treatment

**Topical corticosteroid with antiviral cover (HEDS SKN trial).** In 106 patients,
topical prednisolone phosphate tapered over 10 weeks, with topical trifluridine in
both arms, reduced persistent or progressive stromal keratouveitis by 68% and
shortened the episode, but deferring steroids for a few weeks did not worsen
6-month vision (PMID:7997324). A 2007 systematic review of RCTs (8 articles, 7 RCTs
for stromal disease) concluded that the best evidence supports topical
corticosteroids given together with a prophylactic antiviral, and long-term
suppressive oral acyclovir (PMID:17660897). A 2024 systematic review reached the
same conclusion: corticosteroids and antivirals were most effective only when used
concurrently (PMID:37184084).

**Topical antivirals (trifluridine, ganciclovir gel).** Only the topical agents
(trifluridine and ganciclovir gel) are FDA-approved specifically for HSV keratitis;
systemic acyclovir, valacyclovir and famciclovir are also available
(PMID:30317007). Trifluridine is given up to 9 times daily and is epitheliotoxic;
ganciclovir 0.15% gel is given 5 times daily with less epithelial toxicity
(PMID:30317007, PMID:39078136). Their randomised evidence is in epithelial
(dendritic/geographic) keratitis: ganciclovir 0.15% gel healed 85% and 83% of
ulcers versus 72% and 71% with acyclovir ointment, with better tolerance
(PMID:9220235), and an in situ ganciclovir gel was non-inferior to standard gel in
a Chinese multicentre RCT (PMID:23761964); the trifluridine and acyclovir evidence
for epithelial disease was summarised by Guess et al (PMID:17660897). For stromal
keratitis, topical antivirals serve as antiviral cover for corticosteroid therapy
(trifluridine in HEDS; PMID:7997324), and data on ganciclovir in HSK and
endotheliitis are limited (PMID:30317007). They are therefore not standalone
treatments for immune stromal inflammation.

**Oral acyclovir for active stromal disease.** Adding 10 weeks of oral acyclovir
to prednisolone and trifluridine did not improve the primary outcomes in HEDS
(PMID:7997323); oral and topical acyclovir had similar resolution times in the
2024 review (PMID:37184084).

**Long-term oral antiviral prophylaxis.** HEDS Acyclovir Prevention Trial:
acyclovir 400 mg twice daily for 12 months halved recurrent stromal keratitis in
patients with prior stromal disease (14% vs 28%; PMID:9696640), with benefit for
stromal disease confined to patients with a history of stromal keratitis
(PMID:10922194). Olmsted County data show recurrences of stromal keratitis were
8.4 times more likely when not on prophylaxis, and 85% of adverse outcomes occurred
off prophylaxis (PMID:20837803). Valacyclovir 500 mg once daily was as effective
as acyclovir 400 mg twice daily (23.1% recurrence in both arms) in a 52-patient
randomised pilot (PMID:17692271) and after keratoplasty for herpetic keratitis
(PMID:18650215). A 2025 systematic review of 4 trials (1,017 patients) found
prolonged antivirals reduced ocular recurrences (RR 0.56, NNT 6) and stromal
keratitis recurrences (RR 0.55, NNT 17), with acyclovir and valacyclovir not
different (PMID:40350324). Famciclovir is available but less used and has no
HSK-specific trial in this review (PMID:30317007, PMID:39078136). Oral ganciclovir
and valganciclovir have small studies (PMID:41041036).

**Acyclovir-resistant disease.** Options include higher acyclovir doses, switching
to valacyclovir, topical foscarnet, ganciclovir, trifluridine or cidofovir, and
emerging helicase-primase inhibitors (PMID:41041036).

**Steroid-sparing immunomodulators.** Topical cyclosporine A 2% was as effective
as prednisolone acetate 1% for HSK in a 38-eye RCT, both arms on oral acyclovir
(PMID:30284385); topical tacrolimus and flurbiprofen have small comparative studies
(PMID:37184084). In a nonrandomised series, topical cyclosporine 0.05% and punctal
occlusion reduced stromal recurrences in patients with dry eye (PMID:19597103).

**Anti-angiogenic therapy.** VEGF blockade is mechanistically rational
(PMID:22892644), but human data in HSK are case reports only, for example
regression of vessels one week after subconjunctival bevacizumab in a single
patient (PMID:18580272), so it is not modelled as a treatment here.

**Surgery.** Visually significant scarring requires keratoplasty; herpetic grafts
show more vascularisation, epithelial defects, reduced sensation and rejection
episodes than non-herpetic grafts, yet 5-year survival (40.85%) and visual
outcomes were similar under systemic antiviral prophylaxis and topical steroid
(PMID:12034687). There has been a shift from penetrating keratoplasty to lamellar
techniques such as DALK and mushroom keratoplasty (PMID:39339879); DALK achieved
0.3 logMAR or better in about 72-74% of herpetic eyes at 3 years (PMID:24420918).
Recurrence and rejection remain risks despite prophylaxis (PMID:22542912).

**Future.** Cenegermin for neurotrophic cornea and HSV vaccines are prospects
(PMID:31567695).

## 10. Clinical trials

The landmark trials are the HEDS stromal keratitis steroid trial (PMID:7997324),
oral acyclovir for stromal keratitis trial (PMID:7997323) and Acyclovir Prevention
Trial (PMID:9696640, PMID:10922194, PMID:11248812, PMID:11115255), plus randomised
studies of valacyclovir prophylaxis (PMID:17692271), ganciclovir gel
(PMID:9220235, PMID:23761964) and topical cyclosporine (PMID:30284385). These
pre-date or are not linked to registry identifiers in the abstracts retrieved;
ClinicalTrials.gov was not reachable from this environment, so no NCT identifiers
are claimed.

## 11. Natural history and outcomes

Stromal episodes recur throughout life and each heals with some scar, so repeated
episodes lead to progressive irreversible scarring and blindness (PMID:22944008).
Recurrence risk rises with each prior stromal episode (PMID:11248812). Recurrence
in community cohorts is about 5% per year (PMID:25299934). Chronic sequelae include
neurotrophic keratopathy, persistent neuropathic pain and dry eye
(PMID:30317007, PMID:29305292) and bilateral endothelial cell loss
(PMID:26225629). In a paediatric series of 29 patients, 45% had recurrent keratitis and 10 of 15
children under 8 with recorded acuity developed amblyopia (PMID:19387223).

## 12. Curation implications

- Phenotypes: corneal opacity, stromal edema, neovascularisation, scarring,
  thinning, ulceration, perforation, anterior uveitis, decreased corneal sensation,
  red eye, photophobia, ocular pain and visual impairment are all supported; link
  acute symptoms and uveitis to the T cell inflammation node (PMID:19204233,
  PMID:39078136) and chronic pain to corneal nerve loss (PMID:30317007).
- Subtypes: necrotizing and immune stromal keratitis have no MONDO/OMIM terms.
- Treatments: add topical antiviral cover (trifluridine, ganciclovir gel), extend
  prophylaxis to valacyclovir (PMID:17692271, PMID:40350324), consider topical
  cyclosporine (PMID:30284385).
- Epidemiology: model stromal-specific incidence (France 9.2, Rochester 2.6 per
  100,000 person-years) and the global 1.5 million HSV keratitis estimate
  (PMID:22542912).
- Differential: HSV endotheliitis (MONDO:0015292).

## References

See the companion .citations.md file.
