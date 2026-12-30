---
provider: manual_pubmed_review
model: n/a
cached: false
start_time: '2026-12-12T22:18:00Z'
end_time: '2026-12-13T01:30:00Z'
duration_seconds: 11520.0
citation_count: 63
notes: >
  No automated deep-research provider was available in this environment: there
  were no provider API keys, and the claude CLI was not signed in, so
  `just research-disorder` could not run with any provider. This review was
  compiled by direct literature search (PubMed esearch/efetch, the PubMed
  abstracts and PMC full texts cached under references_cache/, the
  clinical-trial registry entry for NCT05305040 as mirrored by a trial-site
  listing, and the sponsor's December 2023 announcement on the posoleucel
  phase 3 programme), and an OLS search of MONDO for subtype terms. Every PMID
  cited below was retrieved in that search. It was written after the YAML had
  been curated and is used as the cross-check input for the content-completeness
  review of kb/disorders/HHV-6_Encephalitis.yaml (MONDO:0027029). The review
  was drafted in one session that was interrupted, and was checked and
  completed in a second session (every cited PMID re-resolved against PubMed,
  the posoleucel phase 3 discontinuation re-confirmed against the sponsor's
  22 December 2023 release), so start_time and end_time span both sessions
  and duration_seconds includes the gap between them.
---

## Question

Provide a disease-level review of HHV-6 encephalitis (MONDO:0027029) suitable
for dismech curation: disease framing and lump/split decisions, the causal
agent and host susceptibility (including chromosomally integrated HHV-6 as a
diagnostic confounder), mechanism and histopathology, phenotypes with
frequencies, clinical subtypes with MONDO/OMIM identifiers, diagnosis and
biomarkers, epidemiology (incidence by transplant setting), treatment
(antivirals, combination therapy, antiseizure therapy, prophylaxis/pre-emption,
cellular therapy) with any clinical trials and NCT identifiers, and natural
history and outcomes.

## Output

# HHV-6 Encephalitis: Disease-Level Review

## 1. Disease framing and lump/split

HHV-6 encephalitis is acute encephalitis caused by human herpesvirus 6. Two
species exist, HHV-6A and HHV-6B; no disease has been firmly linked to HHV-6A,
whereas HHV-6B causes encephalitis (PMID:24792343). When the species is
identified in encephalitis after allogeneic hematopoietic cell transplantation
(HCT) it is almost invariably HHV-6B, and the few reported HHV-6A cases were
atypical or had unrecognised chromosomal integration (PMID:31467131).

The literature describes two clinical settings that share one pathogenic
sequence (HHV-6B replication in brain tissue, viral protein in astrocytes and
neurons, neuronal loss, seizures, amnesia) but differ in host and in
localisation (PMID:24792343; PMID:29582466):

1. **Reactivation encephalitis after allogeneic HCT** - the dominant,
   best-characterised form, usually presenting as post-transplant acute limbic
   encephalitis (PALE) 2-6 weeks after transplant (PMID:22564265;
   PMID:17620548; PMID:25915811). HHV-6B is the most frequent infectious cause
   of encephalitis after HCT (PMID:38675841; PMID:40461849).
2. **Encephalitis/encephalopathy complicating primary HHV-6B infection** in
   infants and young children, commonly reported from Japan and rarely
   elsewhere, which has been taken to suggest a host genetic predisposition
   (PMID:24792343; PMID:19818937). In Japanese national surveillance HHV-6 is
   the second commonest pathogen preceding paediatric acute encephalopathy and
   is specifically associated with the syndrome of acute encephalopathy with
   biphasic seizures and late reduced diffusion (AESD) (PMID:21924570;
   PMID:32360071; PMID:36503814). Outside Japan, AESD is rarely reported and
   HHV-6 is not the dominant trigger (PMID:41345333).

Reactivation outside allogeneic HCT is reported after autologous HCT
(PMID:40021435), CAR T-cell therapy (PMID:42114297; PMID:37938768), solid organ
transplantation (PMID:28650593) and in other immunocompromised hosts
(PMID:35349121). Reports of HHV-6 encephalitis in immunocompetent older
children and adults are heterogeneous (PMID:39301106; PMID:25239996;
PMID:38846028) and many are most likely explained by chromosomal integration
rather than active infection (PMID:24792343; PMID:33587722).

**Lump/split recommendation.** One disease entry with two clinical-setting
subtypes (post-transplant reactivation; primary infection in children) is
supported. Myelitis after HCT (PMID:28207973; PMID:20685258) is a rarer
spinal-cord expression of the same reactivation disease and is best captured
as a phenotype rather than a separate entry. The HHV-6-associated delirium and
neurocognitive decline seen in HCT recipients with reactivation but without
encephalitis (PMID:21389320) lies at the edge of the disease definition.

**MONDO.** An OLS search of MONDO (December 2026) returns MONDO:0027029 "HHV-6
encephalitis" with no children; its synonyms include "Variant A or HHV-6A" and
"Variant B or HHV-6B". MONDO:0015595 "posttransplant acute limbic encephalitis"
names the PALE syndrome by setting without restricting its cause to HHV-6, and
MONDO:0018198 "acute encephalopathy with biphasic seizures and late reduced
diffusion" names AESD without restricting its trigger to HHV-6. MONDO therefore
has no HHV-6-specific term for either clinical-setting subtype. No OMIM entry
exists for this acquired infection.

## 2. Agent, latency and host factors (etiology)

HHV-6B is acquired in infancy through saliva shared within families
(PMID:17196254); primary infection accounts for about 10% of febrile emergency
visits in children under three and a third of febrile seizures up to age two
(PMID:8035839). The virus enters cells through CD134 (PMID:23674671), persists
latently (monocytes/macrophages are one reservoir; PMID:1646280) and
reactivates when T-cell immunity is lost. In haploidentical
CD4-rich manipulated grafts, donor CD4+ T cells were shown to be a reservoir,
and very early HHV-6 DNAemia was universal in two paediatric cohorts, 24% of
whom developed symptomatic disease (PMID:30067953).

**This is an acquired viral disease; there is no Mendelian disease gene.** The
genetic dimension relevant to curation is **inherited chromosomally integrated
HHV-6 (iciHHV-6)**: the whole viral genome integrated into a telomere of every
nucleated cell and transmitted in Mendelian fashion. It is present in about 1%
of people (PMID:25762531); among 4319 HCT donor-recipient pairs it was found in
1.4% of recipients and 0.9% of donors (PMID:28596425). iciHHV-6 gives
persistently high HHV-6 DNA in whole blood (above 5.5 log10 copies/mL strongly
suggests it) and in cell-free samples including CSF, and can be misread as
active infection (PMID:22052666; PMID:31467131). In one series 10.5% of
allo-HCT patients with elevated blood HHV-6 loads had ciHHV-6, integrated in
the donor rather than the recipient (PMID:35389547); another found ciHHV-6 in
4% of HHV-6-positive recipients (PMID:26518057). iciHHV-6 in donor or
recipient was associated with more grade 2-4 acute GVHD and CMV viremia but
not with mortality (PMID:28596425). A possible host genetic predisposition to
primary-infection encephalitis in Japanese children is inferred from geography
but no gene has been identified (PMID:24792343; PMID:41345333).

## 3. Risk factors for post-transplant disease

- **Cord blood transplantation (CBT)**: aHR 20.0 in a 1344-patient cohort
  (PMID:22564265); relative risk 11.09 in the Japanese registry of 6593
  recipients (PMID:28783148); pooled encephalitis prevalence 8.3% after CBT
  versus 0.5% with other sources in a meta-analysis of 19 studies
  (PMID:23000642); HR 2.90 in a 7985-patient registry (PMID:38796633).
- **HLA-mismatched unrelated donors** (RR 9.48; PMID:28783148), adult
  mismatched donors (PMID:22564265), haploidentical T-cell-manipulated grafts
  (PMID:30067953).
- **Acute GVHD grades II-IV and systemic corticosteroids** (aHR 7.5,
  PMID:22564265; HR 2.42, PMID:38796633); high cumulative steroid dose after
  CBT (28.6% vs 7.1%, PMID:41358680).
- **GVHD prophylaxis**: mycophenolate mofetil (PMID:28207973; PMID:30414316),
  calcineurin inhibitor alone (PMID:28783148), and post-transplant
  cyclophosphamide, which increases HHV-6 reactivation (PMID:38726832;
  PMID:40409689); alemtuzumab-based conditioning gave 11.6% encephalitis in one
  series (PMID:17401392).
- **Repeat transplantation** (11.9% vs 3.6%; 28.6% after a second CBT;
  PMID:20685258), engraftment syndrome (PMID:28207973), male sex
  (PMID:28783148).
- **Impaired T-cell reconstitution**: PT-Cy and steroids associated with
  clinically relevant HHV-6 infection, higher CD3+ counts protective
  (PMID:37067947); slower CD8+ recovery in HHV-6-infected recipients
  (PMID:26518057).
- **Letermovir era**: replacing broad-spectrum anti-CMV drugs with letermovir
  did not increase HHV-6 encephalitis in a 738-patient cohort (0.5% vs 0.6%;
  PMID:37532126); paradoxically, broad-spectrum antiviral prophylaxis was
  itself associated with more encephalitis in a Japanese registry (HR 1.91),
  probably confounding by indication (PMID:38796633).

## 4. Mechanism and histopathology

High-level reactivation is the proximal driver: in a prospective multicentre
study none of 144 patients without high-level reactivation developed
encephalitis, versus 7 of 86 with it, and CNS symptoms coincided with peak
plasma load (PMID:23723198). Reactivation occurs in about half of allo-HCT
recipients in the first weeks (PMID:31467131) and in 72% of CBT recipients in
pooled data (PMID:23000642). In the brain, HHV-6 P41/P101 antigens are found
in hippocampal astrocytes and neurons (PMID:11706967), read as local
reactivation (PMID:31467131); autopsy shows limbic gliosis and profound
neuronal loss in amygdala and hippocampus (PMID:17620548), and survivors
develop hippocampal sclerosis (PMID:11706967). Infected astrocytes lose EAAT-2
glutamate-transporter expression, a proposed excitotoxic route to temporal
lobe seizures (PMID:17535102; PMID:18627418). In an infant autopsy after
primary infection, HHV-6B was concentrated 4-5-fold in the hippocampus,
infecting endothelial cells, neurons and oligodendrocytes, with frontal
white-matter injury (PMID:29582466). Excitotoxic injury with delayed neuronal death is considered a possible
pathogenesis of AESD (PMID:33966937), and MR spectroscopy has shown a
transient glutamine rise in some children with unclassified acute
encephalopathy (PMID:28131171). In CAR T-cell
products, rare HHV-6B "super-expressor" CD4+ T cells reactivate latent virus,
suggesting the product itself can seed lytic infection (PMID:37938768).

## 5. Phenotypes and frequencies (post-transplant form unless stated)

- **Anterograde amnesia / short-term memory loss**: consistent in the defining
  series (PMID:17620548); most patients in a 19-case series (PMID:22564265).
- **Encephalopathy / altered mental status, confusion**: 7/7 immunocompromised
  patients (PMID:33587722); a defining criterion (PMID:31467131); confusion in
  all 5 alemtuzumab-associated cases (PMID:17401392).
- **Seizures**: 5/11 paediatric PALE (PMID:30256500); 3/7 adults
  (PMID:33587722); temporal lobe seizures "relatively frequent", focal deficits
  rare (PMID:31467131); subclinical seizures on extended EEG (PMID:11706967).
- **Hyponatraemia/SIADH**: reported in 30-100% of post-HCT cases and precedes
  or coincides with onset in 94% of 34 documented cases (PMID:32028025); the
  ASTCT guideline states that SIADH-related hyponatraemia frequently precedes
  encephalitis (PMID:40409689).
- **EEG abnormality**: usually diffusely abnormal (PMID:31467131); 80% of
  children with seizures (PMID:30256500).
- **CSF**: bland; pleocytosis in a minority (PMID:22564265), 7.5% in
  primary-infection encephalitis with normal protein (PMID:19818937).
- **Myelitis** (dysesthesia/pruritus mimicking calcineurin-inhibitor pain
  syndrome): 0.8% of a 253-patient cohort (PMID:28207973; PMID:20685258).
- **Autonomic dysregulation** (hypothermia, hyperhidrosis) is reported as a
  rare sequela (PMID:32224590; PMID:35349121).
- **Sequelae**: memory impairment and epilepsy (PMID:25915811); 57% of 121
  evaluated patients had neuropsychological sequelae (PMID:28783148); ~80% of
  survivors in the systematic-review literature (PMID:32028025); hippocampal
  atrophy (PMID:21296175); post-PALE epileptic encephalopathy in children
  (PMID:23535036).
- **Primary-infection form**: seizures or mild encephalopathy in infants
  (PMID:33587722); biphasic seizures, late reduced diffusion and
  neuroregression in AESD (PMID:41345333); coma predicts severe sequelae
  (PMID:36503814).

## 6. Diagnosis and biomarkers

The ECIL case definition requires HHV-6 DNA in CSF with acute-onset altered
mental status, short-term memory loss or seizures, with quantitative PCR that
distinguishes HHV-6A from HHV-6B (PMID:31467131). High-level plasma HHV-6 DNA
coinciding with CNS dysfunction supports the diagnosis (PMID:23723198). MRI
shows bilateral limbic T2/FLAIR/DWI hyperintensity (PMID:17620548) but may be
normal early, with temporal lobe changes in ~60% (PMID:31467131) and often only
on repeat imaging at 14-28 days (PMID:30256500). A CSF/blood viral-load ratio
>1 was specific for encephalitis in immunocompromised patients, whereas all
immunocompetent patients had ratios <1 (PMID:33587722). Pitfalls:
iciHHV-6 (above; confirm by one viral copy per cell, hair/nail DNA or FISH,
PMID:31467131); inter-platform discordance in CSF testing in 55% of instances
(PMID:33548682); most HHV-6 detections on the multiplex
meningitis/encephalitis panel do not represent encephalitis (PMID:29635334).
Routine screening for pre-emptive therapy is not recommended by ECIL
(PMID:31467131) or ASTCT (PMID:40409689). After CAR-T therapy HHV-6
encephalitis may be indistinguishable from ICANS (PMID:40409689).

## 7. Epidemiology (incidence)

- Single-centre cohort: 1.4% overall; 9.9% after CBT vs 0.7% adult-donor
  (PMID:22564265).
- Prospective multicentre: cumulative incidence 3.0% by day 70; 7.9% CBT vs
  1.2% other sources (PMID:23723198).
- Meta-analysis (19 studies): 8.3% CBT vs 0.5% non-CB (PMID:23000642).
- Japanese registry (TRUMP, n=6593): 2.3% at day 100; 1.6% BM/PBSC, 5.0% CBT
  (PMID:28783148). Later Japanese registry (n=7985, 2019-2021): 3.6% at day
  100 (PMID:38796633).
- EBMT registry (2005-2014): 0.45% after first allo-HCT; 2.14% after CBT,
  0.06% sibling donors (PMID:40461849), likely an underestimate from voluntary
  reporting.
- Letermovir-era single-cohort comparison: 0.5-0.6% (PMID:37532126).
- CAR-T recipients: HHV-6 infection/reactivation in 3.0% of 728 with 10
  encephalitis cases (PMID:42114297).
- Primary-infection form: about 62 exanthem subitum-associated encephalitis
  cases per year in Japan (PMID:19818937).

## 8. Treatment

No antiviral is licensed for this indication and no randomised trial has been
done (PMID:40409689; PMID:38675841).

- **Foscarnet** (180 mg/kg/day) or **ganciclovir** (10 mg/kg/day) IV are
  recommended, for at least 3 weeks and until DNA clears from blood and if
  possible CSF (PMID:31467131; PMID:40409689). Full-dose therapy gave better
  response rates than lower doses (foscarnet 93% vs 74%; ganciclovir 84% vs
  58%; PMID:28783148). Foscarnet is often preferred early after HCT because
  ganciclovir is myelosuppressive (PMID:22564265).
- **Combination foscarnet + ganciclovir**: less death or sequelae (37.5% vs
  55-64% with monotherapy) without a mortality difference in 123 aggregated
  cases (PMID:32786154); ECIL rates it CIII (PMID:31467131).
- **Cidofovir**: active in vitro but limited CNS penetration; used as second-
  or third-line or in combination (CIII) (PMID:40409689).
- **Brincidofovir**: high in vitro activity; in an exploratory analysis of the
  phase 3 CMV-prevention trial HHV-6B DNAemia was reduced versus placebo; an
  intravenous formulation is in development (PMID:40409689). No encephalitis
  outcome data.
- **Antiseizure therapy** (levetiracetam) for seizures and prophylaxis
  (PMID:22564265; PMID:30256500; PMID:17620548).
- **Prophylaxis/pre-emption**: prophylactic foscarnet after CBT suppressed
  high-level reactivation (18.3% vs 57.3%) but did not prevent encephalitis
  (PMID:29454651); pre-emptive foscarnet was safe but could not keep pace with
  abrupt pre-engraftment DNAemia (PMID:20838386); in a 156-patient CBT cohort
  prophylaxis did not reduce overall incidence, though a benefit was seen in
  the low-steroid subgroup (PMID:41358680). Neither guideline recommends
  prophylaxis or screening-based pre-emption (PMID:31467131; PMID:40409689).
- **Virus-specific T cells (VSTs)**: in a phase II trial of banked third-party
  multivirus-specific T cells (Viralym-M, later posoleucel) for drug-refractory
  infections after HSCT, the response rate for HHV-6 was 67% (n=3)
  (PMID:28783452). In a phase 2 prevention trial of posoleucel (NCT04693637,
  n=26 high-risk recipients) there were no HHV-6 clinically significant
  infections despite HHV-6 detection in 23% (PMID:38593233). The
  placebo-controlled phase 3 multivirus prevention trial (NCT05305040), which
  included HHV-6 among its six target viruses, was discontinued in December
  2023 together with the other two posoleucel phase 3 trials after interim
  futility analyses (sponsor announcement, 22 December 2023). VSTs remain
  investigational (PMID:40409689; PMID:38675841).
- Immunomodulation (steroids, IVIG, rituximab) did not help the post-PALE
  epileptic encephalopathy (PMID:23535036). In a reported infant with HHV-6 AESD and a high CSF viral load, recovery
  was complete with supportive and neuroprotective care and no antiviral
  (PMID:33966937).

## 9. Natural history and outcomes

Onset after HCT is typically 2-6 weeks (PMID:25915811), median 31 days in the
EBMT registry (range 16-317, PMID:40461849), 32 days after CBT vs 20 days after
adult-donor HCT (PMID:22564265). Mortality is high: 50% attributable mortality
after CBT vs none after adult-donor HCT (PMID:22564265); day-100 overall
survival 58.3% vs 80.5% without encephalitis (PMID:28783148); 5-year overall
survival 24.7%, with 61% of deaths within 90 days of diagnosis
(PMID:40461849). Among survivors, neuropsychological sequelae are common
(57%, PMID:28783148), with anterograde amnesia, seizures and hippocampal
atrophy (PMID:21296175), and a refractory paediatric post-PALE epileptic
encephalopathy months later (PMID:23535036). For primary-infection
encephalitis in Japan, 46.9% had neurologic sequelae and 2.5% died
(PMID:19818937). HHV-6 reactivation without encephalitis is itself associated
with delirium (aOR 2.5) and neurocognitive decline (aOR 2.6) by day 84
(PMID:21389320).

## 10. Gaps and items for curation

- MONDO has no HHV-6-specific subtype terms; both subtype rows should stay
  unbound with the search recorded.
- No RCT exists for treatment; the only phase 3 trial touching HHV-6
  (posoleucel prevention, NCT05305040) stopped for futility.
- Registry incidence estimates differ about tenfold between voluntary
  (EBMT) and mandatory or prospective reporting.
- Primary-infection encephalitis outside Japan is poorly characterised.
