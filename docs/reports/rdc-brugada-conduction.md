# When does a cardiac impulse stop at a tissue expansion?

**Keep rdc as an optional research tool for pathographs that pose a spatial question.** A small Brugada syndrome model distinguishes delayed conduction from a beat that stops when a narrow strand opens into a sheet. An independently measured activation map or isthmus-width experiment would be a useful next benchmark before integrating an engine into dismech.

## What dismech can already run

| Model | What it resolves |
|---|---|
| SBML/Antimony through `dismech-perturb` | Gene, drug and disease-severity scenarios change parameters in compartmental ODE models, including thyroid feedback and urate homeostasis. The saved time courses and SED-ML experiments have named variables but no resolved tissue lattice. [Computational models](../explanation/computational-models.md) |
| Authored Boolean and agent-based models | The rosacea network tests logical dependencies. The neuronal migration model already has space: individual neurons move along a cortical depth axis. The separate neural tube closure analysis uses a published CompuCell3D tissue model. Neither runner provides reusable local excitation or diffusion rules for another disease. [Model registry](https://github.com/monarch-initiative/dismech/tree/main/models) · [Neural tube closure analysis](https://github.com/monarch-initiative/dismech/tree/main/analyses/ntc_abm) |
| Recon3D and Human-GEM | The pilot tested whether knocking out a gene changes steady-state biomarker flux. The survey added random-gene controls and scored the two networks, then rescored after curation. Its separation of predictions from evidence applies here too. Fluxes alone give neither arrival times nor wave fronts. [Pilot](https://github.com/monarch-initiative/dismech/pull/23880) · [Survey](https://github.com/monarch-initiative/dismech/pull/23908) · [Rescoring](https://github.com/monarch-initiative/dismech/pull/23956) · [Explainer](../explainers/metabolic-models-for-inborn-errors.html) |

rdc compiles local stochastic reactions into WebAssembly. Inter-site rules can propagate an excitation wave, or move ligand between neighbours so production, loss and travel distance determine a gradient. This pilot tests the wave case. The gene-review prototype also tested a diffusing cAMP signal and compared its results with a Boolean model. [rdc](https://github.com/ihh/rdc) · [Gene-review report and artifacts](https://github.com/ai4curation/ai-gene-review/pull/11191)

## From pathograph to rules

The Brugada entry gives a reason to resolve space: a patch of myocardium may excite one neighbour yet fail to supply a larger mass of resting tissue. It also curates published myocardial strand and ring models, which resolve membrane currents and can address different questions. The following mapping covers the depolarization branch for partial *SCN5A* loss. [Brugada entry at the assessed revision](https://github.com/monarch-initiative/dismech/blob/3024b3d556ef7dc8d2209c1cb956cc50faf6ea25/kb/disorders/Brugada_Syndrome.yaml) · [Published strand and ring models](https://doi.org/10.1038/s41598-020-76681-3)

| Entry node | Executable interpretation | Evidence or added assumption |
|---|---|---|
| Reduced Depolarization Reserve | Each newly excited tissue patch has a finite budget of transferable units. Partial *SCN5A* loss lowers that budget. | Patient-derived cardiomyocytes showed reduced sodium-current density. The paper supports the direction. The budget, discreteness and transfer law are invented. [PMID 29024690](https://pubmed.ncbi.nlm.nih.gov/29024690/) |
| RVOT Conduction Slowing | Measure time from stimulus to first excitation eight lattice spacings downstream. Each transfer occurs at a rate proportional to the donor's remaining budget. | Delayed right ventricular outflow tract (RVOT) activation is reported in the entry's review. Slower transfer with lower reserve is built into the rule. [PMID 27803673](https://pmc.ncbi.nlm.nih.gov/articles/PMC5067537/) |
| Current-Load Mismatch at RVOT Substrate | A receiving patch fires after two inputs. Neighbours compete for the same donor budget as the strand enters a nine-patch-wide sheet. Record whether any patch on the far edge fires. | The expansion is an assumed structural discontinuity. The review cites ajmaline-associated block in preparations with narrow isthmuses. The drug scenario represents additional loss of inward current only. [Isthmus experiment](https://pubmed.ncbi.nlm.nih.gov/20870038/) · [Ajmaline mechanisms](https://pubmed.ncbi.nlm.nih.gov/35004896/) |

The structural control continues as a one-patch-wide strand for the same distance. Both layouts are 19 patches long with inert borders, identical kinetics, one stimulus and the same seeds. Transfer to a neighbour consumes one unit. Inputs persist until a patch fires and replenishes its own budget. Fired patches stay refractory for the rest of the beat. There is no voltage, leakage, fibre anisotropy, repeated pacing or repolarization phase. The rates, thresholds, lengths and drug effect are invented. **Only qualitative behaviour counts.**

## What happened

| Condition | Budget | Median time to eight spacings, either layout | Reached far edge of strand | Reached far edge of expansion |
|---|---:|---:|---:|---:|
| Wild type | 6 | 3.0 | 40/40 | 40/40 |
| Partial *SCN5A* loss | 4 | 4.625 | 40/40 | 40/40 |
| Additional ajmaline challenge | 2 | 11.125 | 40/40 | 0/40 |
| Intermediate budget sensitivity check | 3 | 6.25 | 40/40 | 31/40 |

![Fraction of 40 seeds that excited each patch in each layout](data/brugada-conduction.svg)

Every seed reached the pre-expansion probe. The runner samples every 0.25 arbitrary time units and checks that no further transfer is possible at the end. On the straight strand there is only one resting neighbour ahead. The analytical mean time for eight steps is therefore `8 × (1/B + 1/(B−1))` at budget `B`. For wild type and the strongest challenge the expected means are 2.93 and 12, compared with sampled means of 3.14 and 11.60.

Slowing agrees in direction with the curated strand simulation. The added challenge and discontinuity together can produce block, consistent with the preclinical isthmus experiment. The observed crossing fraction changes sharply with a single budget unit. These runs estimate neither a biological threshold nor the likelihood of block in a patient. They cannot score ECG morphology, reentry or the downstream ventricular arrhythmia node.

**Curation follow-up.** The structured edge from `RVOT Conduction Slowing` to `Current-Load Mismatch at RVOT Substrate` reads as a causal sequence. Its description already says that structural discontinuities coexist with delay. The cited review treats altered current and local structure as cooperating factors. Consider whether the pathograph should expose the structural contributor explicitly or qualify this edge. Review the primary evidence before changing the entry and include a disease history record with any subsequent curation. [Entry](https://github.com/monarch-initiative/dismech/blob/3024b3d556ef7dc8d2209c1cb956cc50faf6ea25/kb/disorders/Brugada_Syndrome.yaml) · [Cited review](https://pmc.ncbi.nlm.nih.gov/articles/PMC5067537/)

## Running and integrating the prototype

From the repository root, with Python 3, Git, SWI-Prolog and Node.js on the path:

```sh
python3 analyses/rdc_brugada/run.py          # regenerate the seed-level TSV and figure
python3 analyses/rdc_brugada/run.py --check  # replay and compare both artifacts
```

The first run fetches the pinned revision into the ignored `.cache/rdc/`. The compiler output is temporary. The analysis folder contains the Prolog rules, scenario settings, headless runner and individual paired runs. A future registry integration could use an authored `spec.yaml` with rule provenance, an `AGENT_BASED` model and tissue-scale `modeled_mechanisms` links. The registry would need a way to read saved results without invoking an optional compiler in its routine checks. Node names and perturbation directions can seed that specification. A curator must supply adjacency, boundary conditions, timing, initial stimulation and the observable for each claim. [Registry conventions](https://github.com/monarch-initiative/dismech/blob/main/models/README.md) · [Model credibility](../explanation/model-credibility.md)

**Notes for rdc's author.** At revision `7ba49fd`, the compiler's reference check compared all 324 ordered state pairs with zero mismatches. Seeded execution through the direct kernel reproduced the experiment. A documented absorbing-state query would let callers distinguish block from a slow wave without inspecting neighbours. The upstream question about equal-rate single-site reactions does not affect these two distinct pair rules. There is no licence at the pin. Keep the compiler, runtime and compiled artifacts out of the distribution pending licence clarification. [Pinned source](https://github.com/ihh/rdc/tree/7ba49fd657039c66b96acda088a994eef1d803b7) · [Upstream question](https://github.com/ihh/rdc/issues/1)
