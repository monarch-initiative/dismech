# Tuberculosis: the early disease states — literature sweep

- **Searched by:** Claude Code (own PubMed/PMC sweep; the repository's deep-research providers are unavailable in this environment)
- **Date:** 2027-01-02
- **Entry:** `kb/disorders/Tuberculosis.yaml`, the `progression:` block

## 1. How this sweep started, and what it turned into

It began as the curation of `MONDO:0040753` latent tuberculosis infection, offered by
`just next-unclaimed`. **That concept was already dispositioned**: PR #24167 (issue #24148, merged
2027-01-01) recorded it on `Tuberculosis.yaml` as a `skos:narrowMatch` mapping and deleted the stub,
on the reading that a phase of an infection is never its own entry (design decisions §3e). The local
stub queue was a day stale, which is why it was offered. No new entry is needed and none is proposed
here.

Reading the entry to confirm that disposition is what produced this sweep: the phase the mapping
points at does not say what the current literature says, and the states between it and active
disease are missing. That is what this report is about.

## 2. What the entry holds today

- `progression:` — two phases, `Latent` and `Active`.
- `diagnosis:` — `Tuberculin Skin Test (TST)` and `Interferon-Gamma Release Assay (IGRA)`.
- `treatments:` — `Latent TB Treatment` (isoniazid, isoniazid-rifapentine), three citations.
- `mappings.mondo_mappings` — `MONDO:0040753`, `skos:narrowMatch`, added by PR #24167.

## 3. Where the existing coverage is wrong or thin

This is the part worth curating. Reading the current `Latent` phase against the current literature
turns up three problems.

### 3a. The phase calls the bacteria "inactive", and its own cited sources disagree with each other

The phase `notes` read: *"Non-contagious stage where the bacteria are present in the body but
inactive."* Two of the four evidence items under it point in opposite directions:

- PMID:23460007 — "the bacilli are relatively inactive metabolically" (supports the claim, with a
  hedge the entry drops).
- PMID:30021818 — "Human TB infection, from latent infection to active disease, exists within a
  continuous spectrum of metabolic bacterial activity and antagonistic immunological responses."

The entry carries both and reconciles neither. "Inactive" is the older binary reading; the spectrum
reading is what the field now works from.

### 3b. The 2024 international consensus retired the binary the phase is built on

PMID:38527485 (Coussens et al., *Lancet Respir Med* 2024) is the ICE-TB Delphi consensus of 64
experts. Its opening line: *"The current active-latent paradigm of tuberculosis largely neglects the
documented spectrum of disease."* It replaces the binary with **five conceptual states — one
non-disease and four disease**, built on three dimensions (macroscopic pathology, infectiousness,
symptoms or signs):

| Consensus state | Defining combination |
|---|---|
| Mtb infection (non-disease) | viable Mtb, host response, **no** macroscopic pathology, non-infectious, no symptoms |
| Subclinical non-infectious TB | pathology present, not infectious, symptoms absent or not acted on |
| Subclinical infectious TB | pathology present, **infectious**, symptoms absent or not acted on |
| Clinical non-infectious TB | symptoms sufficient to seek care, not infectious |
| Clinical infectious TB | symptoms sufficient to seek care, infectious — the classic "active TB" |

Quotable definitions:

- Mtb infection: "Conceptually a non-disease state, where viable Mtb exist in the host but are
  effectively contained by the immune response."
- Subclinical non-infectious TB: "In this disease state, macroscopic pathology is present, but the
  individual is not infectious, and symptoms or signs, if present, are not recognised or not
  acknowledged by the individual, or are insufficient to seek care."
- Subclinical infectious TB: "Individuals with subclinical, infectious TB are capable of
  transmitting Mtb with macroscopic pathology present, but symptoms, if present, are not recognised
  or not acknowledged by the individual, or are insufficient to seek care."

Two consequences for the entry. First, the subclinical states are **missing** from `progression:`,
and they are not a rarity: "Contemporary prevalence surveys have shown that this state represents
around half of individuals with prevalent infectious pulmonary disease." Second, the consensus
subdivides the entry's single `Active` phase by infectiousness.

**"Incipient TB" must not be added as a phase.** The consensus considered and rejected it: "The
consensus was to not include this conceptual state in the framework, since it represented a
trajectory rather than a state". This matters because PMID:30021818 — already cited in the entry —
is titled for incipient and subclinical TB, so the obvious move from the entry's own citation list
is the one the field decided against.

Supporting evidence on the subclinical state's own character, from a scoping review and
meta-analysis of 29 prevalence surveys and 71 other studies (PMID:38719737): "People with subclinical
TB showed less extensive radiographic abnormalities, higher treatment success rates and lower
mortality, although studies were few." The same review found the definitions themselves inconsistent
across the literature, which is the gap ICE-TB set out to close.

### 3c. Neither the risk of progression nor its timing is recorded, and the two common figures disagree

The phase records `duration: Variable` and nothing else. Two figures are in circulation and they are
not the same claim:

- The WHO framing, quoted inside PMID:30139910: "On average, 5-10% of those who are infected will
  develop active TB disease over their lifetime."
- Behr, Edelstein and Ramakrishnan's re-reading of the pre-antibiotic longitudinal studies and of
  molecularly confirmed contact series (PMID:30139910): "the typical incubation period of TB disease
  has not changed and remains a few months to two years", with "The probabilities of developing
  disease within one, two, and five years were 45%, 62%, and 83%, respectively" in Borgdorff's
  fingerprinted contact series. They accept that late disease happens — a genome-confirmed
  father-to-son case 33 years after infection — but argue there is "no evidence or epidemiological
  basis for a bimodal curve differentiating primary progressive TB from reactivation TB".

A third finding bears directly on what the phase *is*. The same group (PMID:31649096) argues that
immunoreactivity does not establish persistent infection: "So TB immunoreactivity is not a marker for
the presence of continued TB infection", and from the immunosuppression cohorts, "between 1% and 11%
of people with TB immunoreactivity continue to harbour viable bacteria capable of causing disease".
The 2024 consensus has absorbed this: "While Mtb infection was assumed to be lifelong in the classic
framework, evidence now suggests that a substantial proportion of individuals self-clear infection."

This is the evidence-metadata point of the sweep: TST and IGRA are the **only** tests the entry
carries for the latent phase, and both measure immune memory rather than live bacteria. The state
the entry calls `Latent` is diagnosed by a proxy whose relationship to the thing it stands for is
itself contested, and nothing in the entry says so.

## 4. What this sweep supports curating

1. Rewrite the `Latent` phase so it states what the state is (viable organism contained, no
   macroscopic pathology, non-infectious, asymptomatic) instead of asserting that the bacteria are
   inactive, and record the spectrum reading and the self-clearance finding with their sources.
2. Add the two subclinical phases, cited to the consensus, and record on `Active` that the consensus
   subdivides it by infectiousness.
3. Record the risk of progression and its timing, with the WHO lifetime figure and the
   incubation-period re-reading side by side rather than picking one.
4. Note on the phase that TST and IGRA — the entry's only tests for it — detect immunoreactivity,
   not viable organisms.

Not proposed: a new entry, a `has_subtypes` row, or an `incipient` phase. The first two are ruled
out by §3e and by PR #24167; the third was considered and rejected by the consensus itself.

## 5. References read

| Reference | What it is | Used for |
|---|---|---|
| PMID:38527485 | ICE-TB international Delphi consensus, *Lancet Respir Med* 2024 (full text) | the five-state framework, the state definitions, self-clearance, the rejection of "incipient" |
| PMID:30139910 | Behr, Edelstein, Ramakrishnan, *BMJ* 2018 analysis (full text) | incubation period, the WHO 5-10% framing, the 45/62/83% series |
| PMID:31649096 | Behr et al., *BMJ* 2019 analysis (full text) | immunoreactivity is not persistent infection; 1-11% still harbour viable bacteria |
| PMID:38719737 | Scoping review and meta-analysis of subclinical TB, *Eur Respir Rev* 2024 | subclinical TB's radiographic and outcome profile; inconsistent definitions |
| PMID:30021818 | *Clin Microbiol Rev* 2018 review (already cited in the entry) | the continuous-spectrum reading |
| PMID:23460007 | Treatment of latent tuberculosis infection (already cited) | the "relatively inactive metabolically" reading |
| PMID:34984431 | Zambian national prevalence survey analysis | identified in the search for the subclinical prevalence question; its abstract was not needed once PMID:38719737 covered that ground, and it is not cited |
| PMID:32766718 | Bayesian estimation of natural recovery and mortality rates | identified in the search; from its title and abstract summary it concerns untreated active disease rather than the early states, so it was not pursued and is not cited |

Only the four references in the first four rows were read in full and are cited in the entry;
PMID:30021818 and PMID:23460007 were already cited there and were re-read in the cache.
