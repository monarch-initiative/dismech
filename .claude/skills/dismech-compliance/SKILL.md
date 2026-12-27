---
name: dismech-compliance
description: >
  Skill for analyzing and improving compliance in the dismech knowledge base.
  Use this skill when checking disorder file completeness, identifying missing
  fields (ontology terms, evidence, descriptions), understanding weighted
  priority scoring, and systematically improving knowledge base coverage.
---

# DisMech Compliance Analysis Skill

## Overview

Analyze and improve the completeness of disorder YAML files in the dismech knowledge base.
The compliance system checks for recommended fields (ontology terms, evidence items,
descriptions) and generates scores to identify priority curation targets.

## When to Use

- Running compliance checks on disorder files
- Identifying missing recommended fields
- Understanding which files need the most curation work
- Improving overall knowledge base quality
- Generating compliance dashboards and reports
- Understanding field priority (weighted scoring)

## Key Commands

### Analyze Single File
```bash
just compliance kb/disorders/Asthma.yaml
```

Output includes:
- **Global Compliance**: Percentage of recommended fields populated
- **Weighted Compliance**: Score adjusted by field importance
- **Summary by Slot**: Compliance grouped by field type (term, evidence, description)
- **Aggregated Scores by List Path**: Breakdown for nested structures
- **Detailed Path Scores**: Individual field status (OK/MISSING)

### Analyze All Files
```bash
just compliance-all
```

Multi-file report showing:
- Overall knowledge base compliance
- Per-path compliance across all files
- Quick identification of systematically missing fields

### Weighted Analysis with Thresholds
```bash
just compliance-weighted
```

Uses `conf/qc_config.yaml` to:
- Apply importance weights to different fields
- Flag violations where compliance falls below minimum thresholds
- Prioritize critical fields (phenotype terms, cell types, disease terms)

### Generate Reports
```bash
# CSV format for spreadsheet analysis
just compliance-csv

# JSON format for programmatic processing
just compliance-report
```

### Generate Visual Dashboard
```bash
just gen-dashboard
```

Creates `dashboard/index.html` with:
- "Where the gaps are": the checks (a recommended slot at a path) with values
  missing across the KB, most missing first
- "Entries to work on": every entry, paginated and sortable, with its largest
  gaps; an entry's details list all of its gaps and the sections it lacks.
  The default order is the priority score (0 to 100, higher means more in need
  of curation), a weighted aggregate of seven measures defined in
  `docs/quality-control.md`

`dashboard/reports.json` has the same per-entry data (`priority_score`,
`gaps`, `absent_sections`) for scripts. `just gen-compliance-dashboard --limit 200`
rebuilds only the front page, for a quick look.

### Graph-Derived Metrics (Connectivity)

Recommended-slot compliance only measures whether fields are *populated* on an
object. It cannot express cross-object graph properties — most importantly,
whether a phenotype is actually wired into the causal **pathograph**. A
phenotype can have a perfect HPO `term`, evidence, and description (full
compliance credit) yet still float as a disconnected node, because the edge that
connects it lives on a *different* object's `downstream` list.

`dismech.qc_plugins` fills this gap with a graph-derived QC metric computed from
`build_causal_graph()` and emitted as an `AggregatedPathScore` (path
`phenotypes[].causal_inlink`), so it composes with weighted compliance and
`conf/qc_config.yaml` weights/thresholds like any other field. It is **graded
coverage, not a binary gate**: a file with 9/12 phenotypes wired in scores 75%.

```bash
# Per-file connectivity coverage across the KB (lists files with gaps)
just compliance-connectivity

# Show the floating phenotype node names
just compliance-connectivity --list-unconnected

# Fail CI if aggregate coverage drops below a percentage
just compliance-connectivity --fail-under 30
just compliance-connectivity --genes-fail-under 40
just compliance-connectivity --activity-fail-under 20
```

A phenotype counts as connected when at least one *causal* edge (`causes`,
`leads_to`, `triggers`, `exacerbates` — see `qc_plugins.CAUSAL_PREDICATES`)
targets it. To fix a floating phenotype, add the phenotype's `name` as a
`downstream: [{target: <phenotype name>}]` on the upstream pathophysiology node.
Three metrics come out of the same command, and the two gene ones are a pair:

| path | asks |
|---|---|
| `phenotypes[].causal_inlink` | is the phenotype reached by a causal edge? |
| `genetic[].mechanism_outlink` | does the gene reach the mechanism graph at all? |
| `genetic[].mechanism_activity_grounding` | does where it lands name a molecular function? |

**Gene wiring.** A `genetic[]` entry reaches the pathograph only when some
`pathophysiology` node carries the same gene in its `gene:`/`genes:` descriptor
— that shared CURIE is the entire edge. A causal gene with no such node floats
in the `genetic` block and never appears in the graph. Non-causal items
(BIOMARKER, PROTECTIVE, MODIFIER, DISPUTED, UNKNOWN) are excluded from the
denominator.

**Gene activity grounding.** GO puts a level between a gene and a process —
gene → molecular function → biological process — and an edge running from a gene
straight to a node annotated only with `biological_processes:` skips it: the
graph says what the *cell* can no longer do without saying what the *protein*
can no longer do. A wired gene counts as grounded when at least one node it
reaches carries `molecular_functions:`. The denominator is the *wired* genes, so
an unwired gene is charged once (against `mechanism_outlink`), not twice.

To fix a flagged gene, add `molecular_functions:` to the node it lands on:

```yaml
- name: SLC25A20 transporter molecular function deficiency
  molecular_functions:
  - preferred_term: acyl carnitine transmembrane transporter activity
    term:
      id: GO:0015227
      label: O-acyl-L-carnitine transmembrane transporter activity
  biological_processes:
  - preferred_term: carnitine transport
    term: {id: GO:0015879, label: carnitine transport}
```

Two cases where the term is *not* the fix. When the landing node collects many
genes with unrelated activities (`Primary_Ciliary_Dyskinesia` / "Ciliary
Dysfunction" carries 21 — dynein motors, radial-spoke constituents, and
transcription factors), no single MF term is true of it and the node wants
splitting. And some classes genuinely have no shared molecular function; say so
in the node's `description` rather than binding a term that overstates it.

#### Triage view: `just list-disconnected-phenotypes`

The recipe above is the *compliance* view of the metric, and a gate — both
halves, the aggregate percentages, and the `min_compliance` floor it enforces
over the corpus. For **per-entry triage** of the phenotype half, use the report
added for issue #11935, which calls the same `causal_inlink_coverage` function
and so cannot disagree with it:

```bash
just list-disconnected-phenotypes                        # census + ranked worklist
just list-disconnected-phenotypes --format tsv           # one row per phenotype
just list-disconnected-phenotypes --zero-only            # only 0-connected entries
just list-disconnected-phenotypes kb/disorders/Asthma.yaml
```

It adds three things `compliance-connectivity` does not have:

- **A ranked zero-connectivity worklist.** Entries where *no* phenotype is
  connected, ordered by how many are stranded. Every phenotype stranded is one
  sitting's work; a single gap is not the same signal.
- **An attachment class per stranded phenotype** — `ISOLATED`, `TREATED`,
  `READOUT`, `NONCAUSAL_INBOUND`, `SEQUELA_SOURCE` — distinguishing "nothing in
  the graph knows this node exists" from "a treatment or an observational
  readout points at it, but no mechanism does". Neither counts as connected;
  they are different curation jobs.
- **`--format tsv` / `--format json`** for a census.

Report-only by design (exit 0), with `--strict` / `--fail-under` opt-in — that
is this view, not the metric, whose aggregate is gated by
`compliance-connectivity`. Do not treat the percentage as a target: the edge
asserts which mechanism produces which clinical feature, and some phenotypes
legitimately have no upstream node in the entry. An edge added to clear a report
is worse than no edge.

#### The mechanism side: `just check-unexplaining-mechanisms`

Both recipes above read the graph from the phenotype end. The mirror question --
which *mechanism* nodes explain nothing -- is a different set, and the metric
cannot see one of its findings at all:

```bash
just check-unexplaining-mechanisms                        # census + worklists
just check-unexplaining-mechanisms --format list          # one line per finding
just check-unexplaining-mechanisms --finding HUB          # select one finding
just check-unexplaining-mechanisms kb/disorders/Asthma.yaml
```

- **`DEAD_END`** -- a pathophysiology node with no causal path to any phenotype.
  An entry whose whole mechanism layer reaches nothing is marked separately,
  since that is the case `list-disconnected-phenotypes` already covers from the
  other side.
- **`ROOT_ATTACHED`** -- a phenotype edge leaving the lesion itself. This is the
  one `causal_inlink` structurally cannot report: such a phenotype counts as
  connected, so an entry can score **100%** while asserting only an
  association. `Baraitser-Winter_Cerebrofrontofacial_Syndrome`, `ATRX_Syndrome`
  and `Cri-du-Chat_Syndrome` all do.
- **`HUB`** -- one node carrying at least half the entry's phenotype edges,
  usually a node named for its own output set.

A mechanism node sharing a `name` with a phenotype row is absent from this
report: `dismech.graph` keeps the last row, so the node becomes a phenotype.
`just list-name-collisions` finds those (`CROSS_SECTION`).

Report-only, for the same reason as its sibling: an intermediate node added to
clear a dead end is a mechanistic claim needing its own citation.

The `QCMetricPlugin` protocol in `src/dismech/qc_plugins.py` is the generic seam
for further graph-derived metrics (orphan-target rate, dead-end nodes).

## Understanding Compliance Scores

### Global vs Weighted Compliance

| Metric | Description |
|--------|-------------|
| Global Compliance | Simple percentage: populated fields / total recommended fields |
| Weighted Compliance | Adjusted by field importance from `conf/qc_config.yaml` |

### Field Weights (from qc_config.yaml)

| Field | Weight | Min Threshold | Why |
|-------|--------|---------------|-----|
| `disease_term.term` | 5.0 | 95% | Root disease identity - always required |
| `phenotypes[].phenotype_term.term` | 3.0 | 90% | Core clinical data |
| `pathophysiology[].cell_types[].term` | 3.0 | 85% | Mechanistic understanding |
| `treatments[].treatment_term.term` | 2.5 | 80% | Clinical relevance |
| `term` (general) | 2.0 | 80% | All ontology bindings |
| `pathophysiology[].evidence` | 2.0 | 80% | Scientific backing |
| `evidence` (general) | 1.5 | - | Valuable but not always required |
| `description` | 0.5 | - | Nice-to-have context |

### Compliance Status Values

| Status | Meaning |
|--------|---------|
| OK | Field is populated |
| MISSING | Recommended field is empty/absent |

## Improving Compliance

### Priority Order

Address fields in this priority order based on weights:

1. **disease_term.term** (weight 5.0) - Add MONDO term for the disease
2. **phenotypes[].phenotype_term.term** (weight 3.0) - Add HPO terms to phenotypes
3. **pathophysiology[].cell_types[].term** (weight 3.0) - Add CL terms to cell types
4. **treatments[].treatment_term.term** (weight 2.5) - Add NCIT terms to treatments
5. **pathophysiology[].evidence** (weight 2.0) - Add PMID-backed evidence
6. **General descriptions** (weight 0.5) - Add explanatory text

### Common Fixes

#### Missing disease_term.term
```yaml
disease_term:
  preferred_term: Asthma
  term:
    id: MONDO:0004979
    label: asthma
```

Look up: `uv run runoak -i sqlite:obo:mondo info "asthma"`

#### Missing phenotype_term.term
```yaml
phenotypes:
- name: Wheezing
  phenotype_term:
    preferred_term: Wheezing
    term:
      id: HP:0030828
      label: Wheezing
```

Look up: `uv run runoak -i sqlite:obo:hp info "l~wheezing"`

#### Missing cell_types[].term
```yaml
cell_types:
- preferred_term: Mast cells
  term:
    id: CL:0000097
    label: mast cell
```

Look up: `uv run runoak -i sqlite:obo:cl info "l~mast cell"`

#### Missing treatment_term.term
```yaml
treatments:
- name: Inhaled corticosteroids
  treatment_term:
    preferred_term: corticosteroid therapy
    term:
      id: NCIT:C15986
      label: Pharmacotherapy
```

Look up: `uv run runoak -i sqlite:obo:ncit search "corticosteroid"`

#### Missing evidence
```yaml
evidence:
  - reference: PMID:12345678
    supports: SUPPORT
    snippet: "Exact quote from abstract"
    explanation: "Why this supports the claim"
```

## Batch Improvement Workflow

### 1. Identify Lowest-Scoring Files
```bash
just gen-dashboard
# Open dashboard/index.html and read "Entries to work on"
```

Or use compliance-all and sort:
```bash
just compliance-report | jq -r '.files | sort_by(.weighted_compliance) | .[:10] | .[].file'
```

### 2. Check Threshold Violations
```bash
just compliance-weighted 2>&1 | grep "VIOLATION"
```

### 3. Systematic Field Addition

For systematically missing fields across many files:

```python
import yaml
import glob

# Example: Find files missing disease_term.term
for f in glob.glob("kb/disorders/*.yaml"):
    with open(f) as file:
        data = yaml.safe_load(file)
    dt = data.get('disease_term', {})
    if not dt.get('term'):
        print(f"{f}: missing disease_term.term")
```

### 4. Validate After Changes
```bash
# Schema validation
just validate kb/disorders/MyDisease.yaml

# Term validation (labels match ontology)
just validate-terms kb/disorders/MyDisease.yaml

# Re-check compliance
just compliance kb/disorders/MyDisease.yaml
```

## Configuration

### qc_config.yaml Structure

```yaml
# Default for unconfigured fields
default_weight: 1.0
default_min_compliance: null

# Per-slot config (applies everywhere that slot appears)
slots:
  term:
    weight: 2.0
    min_compliance: 80.0

# Per-path config (overrides slot config for specific locations)
paths:
  "phenotypes[].phenotype_term.term":
    weight: 3.0
    min_compliance: 90.0
```

### Customizing Weights

Edit `conf/qc_config.yaml` to:
- Increase weight for critical fields in your workflow
- Set min_compliance thresholds to enforce standards
- Add new paths for specific validation requirements

## Integration with Other Skills

- Use **dismech-terms** skill when adding ontology term bindings
- Use **dismech-references** skill when adding evidence items
- Run `just qc` after improvements for full validation

## Troubleshooting

### "Weighted Compliance" differs significantly from "Global Compliance"
This indicates your important fields (high weight) have different coverage than low-priority fields. Focus on improving high-weight fields first.

### Many MISSING descriptions
Descriptions have low weight (0.5) and no minimum threshold. Address these last, or not at all if not needed.

### Threshold violations blocking CI
Check `conf/qc_config.yaml` for `min_compliance` settings. Either:
1. Improve the field coverage to meet the threshold
2. Lower the threshold if it's too aggressive

### Dashboard not generating
Ensure the dashboard directory exists and you have write permissions:
```bash
mkdir -p dashboard
just gen-dashboard
```
