## Add your own just recipes here. This is imported by the main justfile.

# Default schema path
schema_path := "src/dismech/schema/dismech.yaml"
history_schema_path := "src/dismech/schema/history.yaml"
synthesis_schema_path := "src/dismech/schema/research_synthesis.yaml"
phenodist_schema_path := "src/dismech/schema/phenotype_distribution.yaml"
phenodist_dir := "kb/phenotype_distributions"
phenodist_examples_dir := "examples/phenotype_distributions"
kb_dir := "kb/disorders"
modules_dir := "kb/modules"
comorbidity_dir := "kb/comorbidities"
history_dir := "history"
groupings_dir := "kb/groupings"
module_collections_dir := "kb/module_collections"
ref_validator_config := "conf/reference_validator_config.yaml"
mondo_db := env_var_or_default("MONDO_DB_PATH", x'${HOME}/.data/oaklib/mondo.db')
# Wrapper script that patches linkml-reference-validator for network resilience
ref_validator := "scripts/run_reference_validator.sh"
# Wrapper script that applies the SAME patches to deep-research-client, which
# since 0.2.9 calls linkml-reference-validator in-process to check a report's
# references -- so it too reads and writes references_cache/ and must not run
# unpatched. Notably it needs the issue #7697 delimiter-aware frontmatter read:
# a truncated read surfaces as a false "unresolved reference", and curators are
# told not to cite those.
dr_client := "scripts/run_deep_research_client.sh"
# Wrapper script that enforces warning-fail behavior for term validation
term_validator := "scripts/run_term_validator.sh"

# Validate all disorder YAML files (schema + terms + references)
# Runs each validator once over all files so in-memory schema, ontology, and
# reference caches are reused within that phase.
[group('QC')]
validate-all:
    #!/usr/bin/env bash
    set -u
    just check-enum-cache-offline

    if command -v rg >/dev/null 2>&1; then
        mapfile -t files < <(rg --files -g '*.yaml' -g '!*.history.yaml' --no-ignore {{kb_dir}} | sort)
    else
        mapfile -t files < <(find {{kb_dir}} -maxdepth 1 -type f -name '*.yaml' ! -name '*.history.yaml' | sort)
    fi
    if [ ${#files[@]} -eq 0 ]; then
        echo "No disorder YAML files found in {{kb_dir}} (after excluding *.history.yaml)."
        exit 1
    fi

    just fix-references-cache "${files[@]}"

    mkdir -p tmp
    cache_stamp=$(mktemp tmp/dismech_cache_stamp.XXXXXX)
    trap 'rm -f "$cache_stamp"' EXIT

    exit_code=0
    echo "Validating ${#files[@]} disorder files (batched)..."
    echo "Schema validation (batch)..."
    uv run linkml-validate --schema {{schema_path}} --target-class Disease "${files[@]}" || exit_code=1
    echo ""

    echo "Term validation (batch)..."
    {{term_validator}} validate-data "${files[@]}" -s {{schema_path}} -t Disease --labels -c {{oak_config}} || exit_code=1
    echo ""

    echo "Reference validation (batch)..."
    {{ref_validator}} validate data "${files[@]}" --schema {{schema_path}} --target-class Disease --config {{ref_validator_config}} || exit_code=1
    echo ""

    just _normalize-cache-if-changed "$cache_stamp" || exit_code=1
    if [ $exit_code -ne 0 ]; then
        echo "✗ Validation completed with errors (see above)"
        exit $exit_code
    fi
    echo "✓ All files validated successfully!"

# Full validation of a single disorder file (schema + terms + references)
# Note: default validation runs only the offline enum-cache structural check.
# The full OAK-backed `check-enum-cache` audit re-derives membership for EVERY
# cached CURIE one at a time (see scan_enum_cache_dir -> is_value_in_enum), so
# run it explicitly only when refreshing/auditing enum cache membership.
#
# Cost, now that the ontologies are on `ols:`: that is 13,870 CURIEs across
# cache/enums/*.csv, each costing at least one OLS ancestors round trip at
# roughly 1.5-2 s, i.e. the better part of a day serialized. Note this audit was
# ALREADY mostly remote before the HP/CL/CHEBI/ENVO/FOODON migration — 8,138 of
# those CURIEs (59%) belong to enums backed by MONDO/GO/UBERON/NCIT/NCBITaxon,
# which moved to OLS in #5160. The migration took it from 59% to 99.3% remote
# (only 99 CURIEs, ECTO/XCO/OPL/ICD, still resolve locally); it made an already
# impractical full audit somewhat slower rather than newly expensive.
#
# If you genuinely need a fast full re-derivation, point the relevant prefixes
# at `sqlite:obo:*` in conf/oak_config.yaml for the duration and restore the
# file afterwards — the same escape hatch the note at the bottom of that file
# documents for OLS timeouts. Membership results are adapter-independent
# (verified before each migration), so the audit is equally valid either way.
[group('QC')]
validate file:
    #!/usr/bin/env bash
    set -e
    mkdir -p tmp
    cache_stamp=$(mktemp tmp/dismech_cache_stamp.XXXXXX)
    trap 'rm -f "$cache_stamp"' EXIT
    echo "Schema validation..."
    lv_config=$(just _linkml-validate-config Disease)
    uv run linkml-validate --config "$lv_config" {{file}}
    echo "Term validation..."
    {{term_validator}} validate-data {{file}} -s {{schema_path}} -t Disease --labels -c {{oak_config}}
    echo "Reference validation..."
    just fix-references-cache "{{file}}"
    {{ref_validator}} validate data {{file}} --schema {{schema_path}} --target-class Disease --config {{ref_validator_config}}
    just _normalize-cache-if-changed "$cache_stamp"
    uv run python -m dismech.full_text_requests --check {{file}} || true
    echo "✓ All validations passed for {{file}}"

# Fast, non-mutating validation of a single disorder file, for the pre-edit hook
# (.claude/hooks/validate_disorder_hook.py). This runs on EVERY Edit/Write to
# kb/disorders, so it differs from `validate` in two deliberate ways (#8542):
#
# 1. It does not rewrite the caches. No `fix-references-cache`, no
#    `normalize-cache`, and `--no-full-text` so reference validation neither
#    downloads PDFs nor writes `full_text_attempted` back into cached records.
#    Cache normalization is a curator/CI step; an editor keystroke should not
#    leave the curator's worktree dirty. Measured on kb/disorders/Asthma.yaml
#    (193 snippets) at the time: `validate` took ~8m25s and left 106 modified
#    references_cache/ files behind; this took ~22s and left none. (`validate`
#    no longer modifies tracked caches either -- `trust_cached_entries` in
#    conf/reference_validator_config.yaml and #9963 -- but it still
#    normalizes term caches and fetches newly cited references.) Keep it
#    that way — a step added here must not modify tracked files. (Validating a
#    newly cited reference still *creates* its cache record, which is wanted:
#    that is a new untracked file the curator should commit, not churn.)
#
# 2. Only schema and term validation are blocking. Those are deterministic and
#    offline, and cover what the hook exists to stop: malformed structure and
#    hallucinated ontology IDs. Snippet verification depends on what the cache
#    happens to hold — a quote from a paywalled paper's body is reported as
#    unverified, not wrong — so failing an in-progress edit on it strands the
#    curator mid-file. It is reported here as advisory and enforced for real by
#    `just validate`, `just qc`, and CI before anything merges.
#
#    Term validation is offline only for terms already in the cache. An
#    uncached CURIE is looked up over the network (OLS for most prefixes), and
#    when that lookup times out the term has not been checked at all. That case
#    warns instead of blocking (dismech#12634), after rechecking the terms the
#    cache does hold (dismech#12658); see the comment in the recipe.
[group('QC')]
validate-pre-edit file:
    #!/usr/bin/env bash
    set -e
    echo "Schema validation..."
    lv_config=$(just _linkml-validate-config Disease)
    uv run linkml-validate --config "$lv_config" {{file}}
    echo "Term validation..."
    # Exit 75 from the wrapper means the ontology service did not answer, so an
    # uncached term could not be looked up. That is an outage, not a bad term,
    # and blocking the edit on it only teaches agents to write around the hook
    # (dismech#12634). Warn and continue; a wrong CURIE, label or enum member
    # still exits 1 and still blocks. `just validate` and `validate-disorders`
    # are not relaxed, so CI still checks the terms before merge.
    #
    # The online run gives up on the whole file at the first lookup that times
    # out, so on exit 75 nothing was checked, cached terms included. Rerun with
    # --offline, which checks everything the local cache can answer for, and
    # block only on real errors there, such as a wrong label on a cached CURIE.
    # Terms the cache cannot answer for are listed as "not checked"
    # (dismech#12658; see scripts/classify_offline_term_results.py).
    #
    # No outage retries here: the hook runs on every edit, and an outage only
    # warns, so waiting for the service would slow each edit for nothing.
    export DISMECH_TERM_OUTAGE_RETRIES=0
    term_rc=0
    {{term_validator}} validate-data {{file}} -s {{schema_path}} -t Disease --labels -c {{oak_config}} || term_rc=$?
    if [ "$term_rc" -eq 75 ]; then
        echo "⚠ TERMS NOT CHECKED: ontology service unavailable. Rechecking against the local cache only..." >&2
        offline_rc=0
        offline_out=$({{term_validator}} validate-data {{file}} -s {{schema_path}} -t Disease --labels -c {{oak_config}} --offline 2>&1) || offline_rc=$?
        if ! printf '%s\n' "$offline_out" | uv run python scripts/classify_offline_term_results.py --exit-code "$offline_rc"; then
            exit 1
        fi
        echo "Edit allowed; run \`just validate-terms\` on the edited file once the service answers." >&2
    elif [ "$term_rc" -ne 0 ]; then
        exit "$term_rc"
    fi
    echo "Reference validation (advisory, cache-bound)..."
    if ! {{ref_validator}} validate data {{file}} --schema {{schema_path}} --target-class Disease --config {{ref_validator_config}} --no-full-text; then
        echo "⚠ Reference validation reported issues (advisory here; run \`just validate\` before committing)"
    fi
    echo "✓ Pre-edit validation passed for {{file}}"

# Run the per-entry structural tests in tests/test_data.py (test_disorder_file,
# test_module_file, test_comorbidity_file) on the given KB files only. These
# are the `kb_data` checks the merge queue runs over the whole KB; CI runs this
# on the entries a curation PR changes, so an entry-local failure shows up on
# the PR rather than in the queue (#18313). Deleted files are skipped.
#   just test-kb-files kb/disorders/Asthma.yaml kb/modules/fibrotic_response.yaml
[group('QC')]
test-kb-files *files: gen-python
    uv run python scripts/run_changed_kb_entry_tests.py "$@"

# Full validation of one or more disorder files, batched by validator phase.
# This is intended for CI changed-file validation, where a PR may touch hundreds
# of disorder YAMLs but still should avoid full-corpus validation. Reference
# validation stays cache-bound (`--no-full-text`) so CI does not expand the
# reference cache or download PDFs.
[group('QC')]
validate-disorders *files:
    #!/usr/bin/env bash
    set -u
    existing=()
    # Iterate real positional args (see `set positional-arguments` in justfile) so
    # filenames with shell metacharacters (e.g. Bell's_Palsy.yaml) are safe (#5525).
    for f in "$@"; do
        if [[ "$f" == {{kb_dir}}/*.yaml && "$f" != *.history.yaml && -f "$f" ]]; then
            existing+=("$f")
        elif [[ ! -f "$f" ]]; then
            echo "Skipping deleted/missing file: $f"
        else
            echo "Skipping non-disorder file: $f"
        fi
    done
    if [ ${#existing[@]} -eq 0 ]; then
        echo "No existing disorder YAML files to validate."
        exit 0
    fi

    mkdir -p tmp
    cache_stamp=$(mktemp tmp/dismech_cache_stamp.XXXXXX)
    trap 'rm -f "$cache_stamp"' EXIT

    exit_code=0
    echo "Validating ${#existing[@]} disorder file(s) (batched)..."
    echo "Schema validation (batch)..."
    uv run linkml-validate --schema {{schema_path}} --target-class Disease "${existing[@]}" || exit_code=1
    echo ""

    echo "Term validation (batch)..."
    {{term_validator}} validate-data "${existing[@]}" -s {{schema_path}} -t Disease --labels -c {{oak_config}} || exit_code=1
    echo ""

    echo "Reference validation (batch)..."
    just fix-references-cache "${existing[@]}"
    {{ref_validator}} validate data "${existing[@]}" --schema {{schema_path}} --target-class Disease --config {{ref_validator_config}} --no-full-text || exit_code=1
    echo ""

    just _normalize-cache-if-changed "$cache_stamp" || exit_code=1
    # Advisory: report full-text requests, including those now resolved.
    uv run python -m dismech.full_text_requests --check "${existing[@]}" || true
    if [ $exit_code -ne 0 ]; then
        echo "✗ Validation failed for one or more disorder files (see above)"
        exit $exit_code
    fi
    echo "✓ All ${#existing[@]} disorder file(s) passed validation."

# Schema-only validation (fast, structure check)
[group('QC')]
validate-schema file:
    #!/usr/bin/env bash
    set -e
    lv_config=$(just _linkml-validate-config Disease)
    uv run linkml-validate --config "$lv_config" {{file}}

# Print the path of a `linkml-validate --config` file that points at a
# pre-generated JSON Schema for `target_class`.
#
# Generating the JSON Schema from dismech.yaml is about a third of a single-file
# `linkml-validate` call (~0.7 s of ~2.2 s) and produces the same document every
# time, so it is generated once into tmp/linkml-validate/ and regenerated only
# when something under the schema directory, or uv.lock (which pins the
# generator), is newer than the cached copy. The cached document is byte-identical
# to what `JsonschemaValidationPlugin(closed=True)` builds in memory, so results
# do not change. Used by the single-file recipes, where the per-call cost is felt;
# the batched recipes pay it once per run and keep the plain form. (#11005)
#
# Two things about the generated config are load-bearing. It must not carry a
# `data_sources` key: linkml-validate lets the config override the command line,
# so that key would make it ignore its file arguments and report "No issues
# found" for everything. And `closed: true` is documentary only: with
# `json_schema_path` set the plugin takes the document's own openness, which is
# closed because it was generated with --closed. Callers should assign the
# printed path to a variable before use so a generation failure aborts there
# rather than as a confusing empty `--config`.
[private]
_linkml-validate-config target_class="Disease":
    #!/usr/bin/env bash
    set -e
    dir=tmp/linkml-validate
    json="$dir/{{target_class}}.closed.json"
    cfg="$dir/{{target_class}}.yaml"
    mkdir -p "$dir"
    if [ ! -s "$json" ] || [ ! -s "$cfg" ] \
       || [ -n "$(find {{parent_directory(schema_path)}} uv.lock -newer "$json" -print -quit)" ]; then
        echo "Regenerating cached JSON Schema for {{target_class}} -> $json" >&2
        # Private temp name: two concurrent runs (the pre-edit hook can overlap)
        # must not truncate each other's half-written document into place.
        tmp_json=$(mktemp "$dir/{{target_class}}.closed.json.XXXXXX")
        uv run gen-json-schema --closed --top-class {{target_class}} --include-range-class-descendants --indent 0 {{schema_path}} > "$tmp_json"
        mv "$tmp_json" "$json"
        printf 'schema: %s\ntarget_class: %s\nplugins:\n  JsonschemaValidationPlugin:\n    closed: true\n    json_schema_path: %s\n' "{{schema_path}}" "{{target_class}}" "$json" > "$cfg"
    fi
    echo "$cfg"

# Scaffold a new append-only history record (pass-through to scripts/new_history.py).
# Run `just new-history --help` for all options. Prints the created path.
# Example:
#   just new-history --kind disorder --slug Asthma --event CREATE --outcome changed \
#     --summary "Create: Asthma" --agent-tool claude-code --pr 5123 --details "..."
#
# Args are forwarded as real positional arguments ("$@"), NOT via `{{ARGS}}` text
# interpolation (see `set positional-arguments` in the root justfile). This matters
# because `--summary` and `--details` take free prose: `{{ARGS}}` pastes the raw
# argument text into the generated shell line, so quoting is lost and the shell
# re-splits it. That made a multi-word value ("Create: Asthma") arrive as two
# arguments, an apostrophe ("Bell's Palsy") a fatal "unterminated quoted string",
# and a `$VAR` or backtick in prose subject to expansion. Issues #9784, #10148, #10159.
[group('QC')]
new-history *ARGS:
    uv run python scripts/new_history.py "$@"

# Report when each KB entry last had a *substantive* curation pass, derived from
# history/ with bulk sweeps (one summary recurring across many entries) excluded.
# Ordered stalest-first, so the output is a re-pass worklist. Issue #5334.
#   just last-pass-report                       # summary + stalest 25
#   just last-pass-report --status PASSED       # oldest genuine passes
#   just last-pass-report --status NO_HISTORY   # entries with no history record
#   just last-pass-report --model sonnet-4      # re-pass everything an old model did
#   just last-pass-report --list-bulk           # audit the sweep classification
#   just last-pass-report --format tsv --limit 0
[group('Analysis')]
last-pass-report *args="":
    uv run python -m dismech.last_pass {{args}}

# Validate schema, lifecycle and artifact integrity of ontology proposals
[group('QC')]
validate-ontology-changes:
    uv run python -m dismech.ontology_changes validate

# Query proposals or emit a reviewable Markdown request; never publishes
[group('Analysis')]
ontology-changes *ARGS:
    uv run python -m dismech.ontology_changes "$@"

# Validate a single history record
[group('QC')]
validate-history file:
    uv run linkml-validate --schema {{history_schema_path}} --target-class HistoryRecord {{file}}

# Validate all history records
[group('QC')]
validate-history-all:
    uv run python scripts/validate_schema_all.py history "{{history_dir}}" "{{history_schema_path}}"

# Validate a single cross-provider research synthesis (research/*-research-synthesis.yaml)
[group('QC')]
validate-synthesis file:
    uv run linkml-validate --schema {{synthesis_schema_path}} --target-class ResearchSynthesis {{file}}
    uv run python -m dismech.research_synthesis {{file}}

# Validate all cross-provider research syntheses
[group('QC')]
validate-synthesis-all:
    #!/usr/bin/env bash
    set -e
    if [[ ! -d "{{research_dir}}" ]]; then
        echo "No research directory found."
        exit 0
    fi
    files=()
    while IFS= read -r f; do
        files+=("$f")
    done < <(find "{{research_dir}}" -type f -name '*-research-synthesis.yaml' | sort)
    if [ ${#files[@]} -eq 0 ]; then
        echo "No research synthesis YAML files found in {{research_dir}}."
        exit 0
    fi
    printf 'Validating %s research synthesis file(s).\n' "${#files[@]}"
    uv run linkml-validate --schema {{synthesis_schema_path}} --target-class ResearchSynthesis "${files[@]}"
    uv run python -m dismech.research_synthesis "${files[@]}"

# Validate a single phenotype profile set
[group('QC')]
validate-phenotype-distribution file:
    #!/usr/bin/env bash
    set -e
    uv run linkml-validate --schema {{phenodist_schema_path}} --target-class ProfileSet {{file}}
    uv run python -m dismech.phenotype_distribution --check-terms {{file}}

# Validate all phenotype profile sets (kb + examples)
[group('QC')]
validate-phenotype-distributions:
    #!/usr/bin/env bash
    set -e
    shopt -s nullglob
    files=({{phenodist_dir}}/*.yaml {{phenodist_examples_dir}}/*.yaml)
    if [ ${#files[@]} -eq 0 ]; then
        echo "No phenotype profile sets found."
        exit 0
    fi
    printf 'Validating %s phenotype profile set(s).\n' "${#files[@]}"
    for f in "${files[@]}"; do
        uv run linkml-validate --schema {{phenodist_schema_path}} --target-class ProfileSet "$f"
    done
    uv run python -m dismech.phenotype_distribution --check-terms "${files[@]}"

# Regenerate references_cache/PHENODIST_*.md for curated (kb/) profile sets.
# Examples are deliberately excluded: they are demonstrations and must not
# become citable. NEVER hand-write these cache files.
[group('Data')]
phenodist-rebuild:
    #!/usr/bin/env bash
    set -e
    # Pass the directory, not a file glob: a full rebuild must still prune when
    # the directory is empty or absent, which is exactly the case where stale
    # citable cache files would otherwise be left behind.
    uv run python -m dismech.phenotype_distribution --write-cache {{phenodist_dir}}

# Schema validation for all files in bounded batches (safe as the corpus grows)
[group('QC')]
validate-schema-all:
    uv run python scripts/validate_schema_all.py disorders "{{kb_dir}}" "{{schema_path}}"

# Schema validation for all comorbidity YAML files
[group('QC')]
validate-comorbidities:
    #!/usr/bin/env bash
    set -e
    shopt -s nullglob
    files=({{comorbidity_dir}}/*.yaml)
    if [ ${#files[@]} -eq 0 ]; then
        echo "No comorbidity files found in {{comorbidity_dir}}"
        exit 0
    fi
    for f in "${files[@]}"; do
        echo "Validating comorbidity: $f"
        uv run linkml-validate --schema {{schema_path}} --target-class ComorbidityAssociation "$f"
    done

# Full validation of a single comorbidity file (schema + terms + references)
# Skips `check-enum-cache` (whole-cache OAK re-derivation); see `validate`.
[group('QC')]
validate-comorbidity file:
    #!/usr/bin/env bash
    set -e
    echo "Schema validation..."
    uv run linkml-validate --schema {{schema_path}} --target-class ComorbidityAssociation {{file}}
    echo "Term validation..."
    {{term_validator}} validate-data {{file}} -s {{schema_path}} -t ComorbidityAssociation --labels -c {{oak_config}}
    echo "Reference validation..."
    just fix-references-cache "{{file}}"
    {{ref_validator}} validate data {{file}} --schema {{schema_path}} --target-class ComorbidityAssociation --config {{ref_validator_config}}
    echo "✓ All validations passed for {{file}}"

# Full validation of one or more comorbidity files, batched by validator phase.
# This is intended for CI changed-file validation. Reference validation stays
# cache-bound (`--no-full-text`) so CI does not expand the reference cache or
# download PDFs.
[group('QC')]
validate-comorbidity-batch *files:
    #!/usr/bin/env bash
    set -u
    existing=()
    # Use real positional args rather than interpolating {{files}} as shell text.
    for f in "$@"; do
        if [[ "$f" == {{comorbidity_dir}}/*.yaml && -f "$f" ]]; then
            existing+=("$f")
        elif [[ ! -f "$f" ]]; then
            echo "Skipping deleted/missing file: $f"
        else
            echo "Skipping non-comorbidity file: $f"
        fi
    done
    if [ ${#existing[@]} -eq 0 ]; then
        echo "No existing comorbidity YAML files to validate."
        exit 0
    fi

    exit_code=0
    echo "Validating ${#existing[@]} comorbidity file(s) (batched)..."
    echo "Schema validation (batch)..."
    uv run linkml-validate --schema {{schema_path}} --target-class ComorbidityAssociation "${existing[@]}" || exit_code=1
    echo ""

    echo "Term validation (batch)..."
    {{term_validator}} validate-data "${existing[@]}" -s {{schema_path}} -t ComorbidityAssociation --labels -c {{oak_config}} || exit_code=1
    echo ""

    echo "Reference validation (batch)..."
    just fix-references-cache "${existing[@]}" || exit_code=1
    {{ref_validator}} validate data "${existing[@]}" --schema {{schema_path}} --target-class ComorbidityAssociation --config {{ref_validator_config}} --no-full-text || exit_code=1
    echo ""

    if [ $exit_code -ne 0 ]; then
        echo "✗ Validation failed for one or more comorbidity files (see above)"
        exit $exit_code
    fi
    echo "✓ All ${#existing[@]} comorbidity file(s) passed validation."

# Full validation of all comorbidity YAML files (schema + terms + references)
[group('QC')]
validate-comorbidities-all:
    #!/usr/bin/env bash
    shopt -s nullglob
    files=({{comorbidity_dir}}/*.yaml)
    if [ ${#files[@]} -eq 0 ]; then
        echo "No comorbidity files found in {{comorbidity_dir}}"
        exit 0
    fi
    just fix-references-cache "${files[@]}"
    just check-enum-cache-offline
    # One validator call per file: retrying each would multiply an outage's delay.
    export DISMECH_TERM_OUTAGE_RETRIES=0
    failed_files=()
    echo "Validating all comorbidity files..."
    for f in "${files[@]}"; do
        echo "=== $(basename $f) ==="
        errors=""
        # Schema validation
        if ! uv run linkml-validate --schema {{schema_path}} --target-class ComorbidityAssociation "$f" 2>&1 | grep -q "No issues found"; then
            errors+="  [SCHEMA] $(uv run linkml-validate --schema {{schema_path}} --target-class ComorbidityAssociation "$f" 2>&1 | grep -v "^$")\n"
        fi
        # Term validation
        term_output=$({{term_validator}} validate-data "$f" -s {{schema_path}} -t ComorbidityAssociation --labels -c {{oak_config}} 2>&1 || true)
        if ! echo "$term_output" | grep -q "Validation passed"; then
            errors+="  [TERMS] $term_output\n"
        fi
        # Reference validation
        ref_output=$({{ref_validator}} validate data "$f" --schema {{schema_path}} --target-class ComorbidityAssociation --config {{ref_validator_config}} 2>&1 || true)
        if echo "$ref_output" | grep -q "\[ERROR\]"; then
            errors+="  [REFERENCES]\n$(echo "$ref_output" | grep -A2 "\[ERROR\]")\n"
        elif ! echo "$ref_output" | grep -q "All validations passed"; then
            errors+="  [REFERENCES] $ref_output\n"
        fi
        if [ -n "$errors" ]; then
            failed_files+=("$f")
            echo -e "$errors"
        else
            # Surface the wrapper's affirmative snippet count (issue #7252):
            # without it this loop prints a wall of "✓ OK" that is
            # indistinguishable from having checked nothing.
            snippet_line=$(echo "$ref_output" | grep -o 'Snippets checked:.*' || true)
            echo "  ✓ OK${snippet_line:+ ($snippet_line)}"
        fi
    done
    echo ""
    echo "================================"
    if [ ${#failed_files[@]} -eq 0 ]; then
        echo "✓ All comorbidity files validated successfully!"
    else
        echo "✗ ${#failed_files[@]} comorbidity file(s) with errors:"
        for f in "${failed_files[@]}"; do
            echo "  - $f"
        done
        exit 1
    fi

# Validate all surrogate endpoint collection YAML files
[group('QC')]
validate-surrogate-endpoints:
    #!/usr/bin/env bash
    set -e
    shopt -s nullglob
    files=(kb/surrogate_endpoints/*.yaml)
    if [ ${#files[@]} -eq 0 ]; then
        echo "No surrogate endpoint collection files found."
        exit 0
    fi
    for f in "${files[@]}"; do
        echo "=== $(basename "$f") ==="
        uv run linkml-validate --schema {{schema_path}} --target-class FDASurrogateEndpointCollection "$f"
    done

# Validate all mechanism module YAML files (schema + terms + references).
# Same gate as CI's changed-module step: modules validate against the Disease
# class and get exactly the checks `validate-disorders` applies, including
# abstract-only (--no-full-text) snippet matching.
[group('QC')]
validate-modules:
    #!/usr/bin/env bash
    set -u
    shopt -s nullglob
    files=({{modules_dir}}/*.yaml)
    if [ ${#files[@]} -eq 0 ]; then
        echo "No module files found in {{modules_dir}}"
        exit 0
    fi
    just check-enum-cache-offline
    just validate-module-batch "${files[@]}"

# Validate the given mechanism module files (schema + terms + references),
# batched like `validate-disorders` so each validator process is reused across
# files. Exit status, not grepped output, decides pass/fail. CI runs this over
# the module files a PR changes.
[group('QC')]
validate-module-batch *files:
    #!/usr/bin/env bash
    set -u
    existing=()
    # Iterate real positional args (see `set positional-arguments` in justfile).
    for f in "$@"; do
        if [[ "$f" == {{modules_dir}}/*.yaml && -f "$f" ]]; then
            existing+=("$f")
        elif [[ ! -f "$f" ]]; then
            echo "Skipping deleted/missing file: $f"
        else
            echo "Skipping non-module file: $f"
        fi
    done
    if [ ${#existing[@]} -eq 0 ]; then
        echo "No existing module YAML files to validate."
        exit 0
    fi

    mkdir -p tmp
    cache_stamp=$(mktemp tmp/dismech_cache_stamp.XXXXXX)
    trap 'rm -f "$cache_stamp"' EXIT

    exit_code=0
    echo "Validating ${#existing[@]} module file(s) (batched)..."
    echo "Schema validation (batch)..."
    uv run linkml-validate --schema {{schema_path}} --target-class Disease "${existing[@]}" || exit_code=1
    echo ""

    echo "Term validation (batch)..."
    {{term_validator}} validate-data "${existing[@]}" -s {{schema_path}} -t Disease --labels -c {{oak_config}} || exit_code=1
    echo ""

    echo "Reference validation (batch)..."
    just fix-references-cache "${existing[@]}" || exit_code=1
    {{ref_validator}} validate data "${existing[@]}" --schema {{schema_path}} --target-class Disease --config {{ref_validator_config}} --no-full-text || exit_code=1
    echo ""

    just _normalize-cache-if-changed "$cache_stamp" || exit_code=1
    if [ $exit_code -ne 0 ]; then
        echo "✗ Validation failed for one or more module files (see above)"
        exit $exit_code
    fi
    echo "✓ All ${#existing[@]} module file(s) passed validation."

# Validate a single mechanism module file
# Skips `check-enum-cache` (whole-cache OAK re-derivation); see `validate`.
[group('QC')]
validate-module file:
    #!/usr/bin/env bash
    set -e
    mkdir -p tmp
    cache_stamp=$(mktemp tmp/dismech_cache_stamp.XXXXXX)
    trap 'rm -f "$cache_stamp"' EXIT
    echo "Schema validation..."
    lv_config=$(just _linkml-validate-config Disease)
    uv run linkml-validate --config "$lv_config" {{file}}
    echo "Term validation..."
    {{term_validator}} validate-data {{file}} -s {{schema_path}} -t Disease --labels -c {{oak_config}}
    echo "Reference validation..."
    just fix-references-cache "{{file}}"
    {{ref_validator}} validate data {{file}} --schema {{schema_path}} --target-class Disease --config {{ref_validator_config}}
    just _normalize-cache-if-changed "$cache_stamp"
    echo "✓ All validations passed for {{file}}"

# ModuleCollection currently has no ontology-bound slots, so term validation
# adds no coverage here; module/child foreign keys are enforced in pytest.
# Validate a single module collection (schema + references).
[group('QC')]
validate-module-collection file:
    #!/usr/bin/env bash
    set -e
    echo "Schema validation..."
    uv run linkml-validate --schema {{schema_path}} --target-class ModuleCollection {{file}}
    echo "Reference validation..."
    just fix-references-cache "{{file}}"
    {{ref_validator}} validate data {{file}} --schema {{schema_path}} --target-class ModuleCollection --config {{ref_validator_config}}
    echo "✓ All validations passed for {{file}}"

# Validate every curated module collection.
[group('QC')]
validate-module-collections:
    #!/usr/bin/env bash
    set -e
    shopt -s nullglob
    files=({{module_collections_dir}}/*.yaml)
    if [ ${#files[@]} -eq 0 ]; then
        echo "No module collection files found in {{module_collections_dir}}"
        exit 0
    fi
    for f in "${files[@]}"; do
        just validate-module-collection "$f"
    done

# Validate a single disease grouping file (schema + terms + references)
# Skips `check-enum-cache` (whole-cache OAK re-derivation); see `validate`.
[group('QC')]
validate-grouping file:
    #!/usr/bin/env bash
    set -e
    echo "Schema validation..."
    uv run linkml-validate --schema {{schema_path}} --target-class Grouping {{file}}
    echo "Term validation..."
    {{term_validator}} validate-data {{file}} -s {{schema_path}} -t Grouping --labels -c {{oak_config}}
    echo "Reference validation..."
    just fix-references-cache "{{file}}"
    {{ref_validator}} validate data {{file}} --schema {{schema_path}} --target-class Grouping --config {{ref_validator_config}}
    echo "✓ All validations passed for {{file}}"

# Validate all disease grouping files (schema + terms + references)
[group('QC')]
validate-groupings:
    #!/usr/bin/env bash
    shopt -s nullglob
    files=({{groupings_dir}}/*.yaml)
    if [ ${#files[@]} -eq 0 ]; then
        echo "No grouping files found in {{groupings_dir}}"
        exit 0
    fi
    just fix-references-cache "${files[@]}"
    just check-enum-cache-offline
    # One validator call per file: retrying each would multiply an outage's delay.
    export DISMECH_TERM_OUTAGE_RETRIES=0
    failed_files=()
    echo "Validating all disease grouping files..."
    for f in "${files[@]}"; do
        echo "=== $(basename $f) ==="
        errors=""
        # Schema validation (groupings use the Grouping class)
        if ! uv run linkml-validate --schema {{schema_path}} --target-class Grouping "$f" 2>&1 | grep -q "No issues found"; then
            errors+="  [SCHEMA] $(uv run linkml-validate --schema {{schema_path}} --target-class Grouping "$f" 2>&1 | grep -v "^$")\n"
        fi
        # Term validation
        term_output=$({{term_validator}} validate-data "$f" -s {{schema_path}} -t Grouping --labels -c {{oak_config}} 2>&1)
        if ! echo "$term_output" | grep -q "Validation passed"; then
            errors+="  [TERMS] $term_output\n"
        fi
        # Reference validation
        ref_output=$({{ref_validator}} validate data "$f" --schema {{schema_path}} --target-class Grouping --config {{ref_validator_config}} 2>&1)
        if echo "$ref_output" | grep -q "\[ERROR\]"; then
            errors+="  [REFERENCES]\n$(echo "$ref_output" | grep -A2 "\[ERROR\]")\n"
        fi
        if [ -n "$errors" ]; then
            failed_files+=("$f")
            echo -e "$errors"
        else
            # Surface the wrapper's affirmative snippet count (issue #7252):
            # without it this loop prints a wall of "✓ OK" that is
            # indistinguishable from having checked nothing.
            snippet_line=$(echo "$ref_output" | grep -o 'Snippets checked:.*' || true)
            echo "  ✓ OK${snippet_line:+ ($snippet_line)}"
        fi
    done
    echo ""
    echo "================================"
    if [ ${#failed_files[@]} -eq 0 ]; then
        echo "✓ All grouping files validated successfully!"
    else
        echo "✗ ${#failed_files[@]} grouping file(s) with errors:"
        for f in "${failed_files[@]}"; do
            echo "  - $f"
        done
        exit 1
    fi

# Lint and audit disease grouping membership criteria (structural + advisory).
# Structure and foreign keys always report; the membership audit evaluates
# whether listed members satisfy NECESSARY criteria over the committed HP/GO
# closure cache (cache/closure/). Pass a file to scope to one grouping;
# --strict to gate on structure, dangling keys, uncached criterion terms,
# NOT_SATISFIED members and criteria that conflict; --offline to never contact
# an ontology (what CI runs).
# Use `--overlaps` to report all pairwise disease-member overlaps.
[group('QC')]
check-groupings *args="":
    uv run python -m dismech.groupings {{args}}

# Builds formal/grouping_logic/ (needs Lean 4), then runs the model and the code
# on every small criterion and on the whole KB. Run it after changing how
# criteria, members or candidates are evaluated. Not part of `just qc`.
# Check the Lean model of the grouping logic against src/dismech/groupings.py
[group('QC')]
check-grouping-logic:
    cd formal/grouping_logic && lake build
    uv run python formal/grouping_logic/crosscheck.py

# Populate cache/closure/<prefix>.csv with the is_a/part_of closure of every
# HP/GO term cited by grouping membership criteria. Append-only like the term
# caches: only uncached terms are fetched (from OLS, so this needs network).
# The cache is a snapshot: a member annotated with an HP/GO term added to the
# ontology after the last build reads NOT_SATISFIED until `--refresh` re-fetches
# every cited term. `--prune` drops terms no grouping cites and is refused with
# explicit paths. Commit the result; the audit and CI read it offline.
[group('QC')]
build-grouping-closure-cache *args="":
    uv run python -m dismech.groupings --build-closure-cache {{args}}

# Batched, CI-shaped validation of changed grouping files: schema, terms,
# references, then the strict offline structural/membership audit. Mirrors
# `validate-disorders`, which is what a grouping-only PR previously got none
# of -- kb/groupings/ was in no CI path filter and every grouping pytest is
# under the `kb_data` marker (schema-change lane only).
[group('QC')]
validate-grouping-batch *files:
    #!/usr/bin/env bash
    set -u
    existing=()
    for f in "$@"; do
        if [[ "$f" == {{groupings_dir}}/*.yaml && -f "$f" ]]; then
            existing+=("$f")
        elif [[ ! -f "$f" ]]; then
            echo "Skipping deleted/missing file: $f"
        else
            echo "Skipping non-grouping file: $f"
        fi
    done
    if [ ${#existing[@]} -eq 0 ]; then
        echo "No existing grouping YAML files to validate."
        exit 0
    fi

    mkdir -p tmp
    cache_stamp=$(mktemp tmp/dismech_cache_stamp.XXXXXX)
    trap 'rm -f "$cache_stamp"' EXIT

    exit_code=0
    echo "Validating ${#existing[@]} grouping file(s) (batched)..."
    echo "Schema validation (batch)..."
    uv run linkml-validate --schema {{schema_path}} --target-class Grouping "${existing[@]}" || exit_code=1
    echo ""

    echo "Term validation (batch)..."
    {{term_validator}} validate-data "${existing[@]}" -s {{schema_path}} -t Grouping --labels -c {{oak_config}} || exit_code=1
    echo ""

    echo "Reference validation (batch)..."
    just fix-references-cache "${existing[@]}" || exit_code=1
    {{ref_validator}} validate data "${existing[@]}" --schema {{schema_path}} --target-class Grouping --config {{ref_validator_config}} --no-full-text || exit_code=1
    echo ""

    echo "Structural lint, foreign keys and membership audit (strict, offline)..."
    uv run python -m dismech.groupings --strict --offline "${existing[@]}" || exit_code=1
    echo ""

    just _normalize-cache-if-changed "$cache_stamp" || exit_code=1
    if [ $exit_code -ne 0 ]; then
        echo "✗ Validation failed for one or more grouping files (see above)"
        exit $exit_code
    fi
    echo "✓ All ${#existing[@]} grouping file(s) passed validation."

# Measure the CONFORMS_TO_MODULE `#Node` anchor gap (dismech#9403): how many
# (member, criterion) pairs match on the module stem but not at the node the
# criterion names, and how many of those would change a block verdict.
# Report-only; `--format tsv` for machine-readable output.
[group('QC')]
grouping-anchor-audit *args="":
    uv run python scripts/grouping_module_anchor_audit.py {{args}}

# Check each grouping's MONDO mapping predicate against its own members, by
# resolving every member's MONDO term to its ANCESTORS and looking the mapped
# class up in that set (dismech#11299 territory, but no local build needed).
# This is the inverted form of the descendant-closure check: bounded by the
# member list rather than by the ontology, and the OLS REST endpoint serves
# ancestors even though the ols:mondo OAK adapter serves neither direction.
# Needs network. Report-only; --strict exits 1 when a grouping declares
# exactMatch/narrowMatch while holding members outside the mapped class.
# Distinct from scripts/grouping_mondo_gaps.py, which finds MONDO descendants
# with NO dismech entry -- irreducibly a descendant query, still needs the
# ~588 MB local MONDO build.
[group('QC')]
grouping-mondo-consistency *args="":
    uv run python scripts/grouping_mondo_consistency.py {{args}}

# For each grouping with a MONDO mapping, fetch the mapped term's MONDO
# descendant closure and report which descendants a dismech entry already
# covers and which are curation gaps. By default only exactMatch mappings
# drive gaps (an exact mapping says the two concepts are the same, so a
# missing descendant is a real gap); --include-inexact also reports the
# narrow/broad/related mappings as a diagnostic. Needs the ~588 MB local MONDO
# build (`just fetch-ontology-dbs mondo`) -- this is the descendant-closure
# direction grouping-mondo-consistency deliberately avoids. Report-only.
[group('QC')]
grouping-mondo-gaps *args="":
    uv run python scripts/grouping_mondo_gaps.py {{args}}

# Local, deterministic census of every disorder's MONDO anchoring: primary
# disease_term state (missing/obsolete/label-drift via OAK), whether an
# unanchored entry mentions MONDO elsewhere (promote vs. new-term candidate),
# the mondo_mappings skos-predicate breakdown (narrow/broad granularity
# mismatch, read subject to object with the dismech entry as the subject),
# and shared primary anchors (the same MONDO id as >1 entry's disease_term --
# see check-shared-disease-terms for the gate on that). Needs the local MONDO
# OAK build. Report-only; --tsv also writes a machine-readable worklist.
[group('QC')]
mondo-anchor-audit *args="":
    uv run python scripts/mondo_anchor_audit.py {{args}}

# For every grouping with a HAS_MOLECULAR_FUNCTION criterion, check that each
# member's causal genes carry an activity under the criterion's GO roots in
# GO's own annotations (QuickGO) or in the gene's ai-gene-review core functions
# (pinned ingest table), not just in the entry's curated terms. Needs network.
# Report-only; --strict exits 1 when no causal gene of a member is supported.
[group('QC')]
grouping-gene-go-audit *args="":
    uv run python scripts/grouping_gene_go_audit.py {{args}}

# Report the declared grouping-of-grouping tree plus undeclared member-set
# containments between groupings (advisory; a containment is a lead, not a ruling)
[group('QC')]
grouping-nesting-audit *args="":
    uv run python -m dismech.groupings --nesting {{args}}

# Run term validation on schema (checks dynamic enum definitions)
[group('QC')]
validate-terms-schema *flags:
    @echo "Validating schema term references..."
    uv run linkml-term-validator validate-schema {{schema_path}} -c {{oak_config}} {{flags}}

# OAK config for ontology adapters
oak_config := "conf/oak_config.yaml"

# Run term validation on all data files (checks IDs exist and labels match)
# Uses linkml-term-validator with recursive binding validation
# Note: Requires local dev version from ../linkml-term-validator with recursive fix
[group('QC')]
validate-terms-all:
    #!/usr/bin/env bash
    set -e
    just check-enum-cache-offline
    if command -v rg >/dev/null 2>&1; then
        mapfile -t files < <(rg --files -g '*.yaml' -g '!*.history.yaml' --no-ignore {{kb_dir}})
    else
        mapfile -t files < <(find {{kb_dir}} -maxdepth 1 -type f -name '*.yaml' ! -name '*.history.yaml' | sort)
    fi
    if [ ${#files[@]} -eq 0 ]; then
        echo "No disorder YAML files found in {{kb_dir}} (after excluding *.history.yaml)."
        exit 1
    fi
    echo "Validating terms in ${#files[@]} disorder files (batched)..."
    {{term_validator}} validate-data "${files[@]}" -s {{schema_path}} -t Disease --labels -c {{oak_config}}

# Validate the LOINC codes in KB files against the Monarch KG and write their
# rows into cache/loinc/terms.csv. TEMPORARY: overlays the oaklib fix from
# INCATools/ontology-access-kit#920 in an ephemeral env because the pinned
# release returns no label for LOINC codes; delete once the pin carries the fix
# and conf/oak_config.yaml routes LOINC. See scripts/seed_loinc_cache.sh.
[group('QC')]
loinc-seed-cache +files:
    scripts/seed_loinc_cache.sh {{files}}

# Rebuild cache/loinc/external_copyright_{codes,notices}.csv from the Tuva LOINC
# table pinned in data/loinc/MANIFEST.yaml (LOINC's EXTERNAL_COPYRIGHT_NOTICE field,
# which the Monarch KG does not carry). --repin accepts a changed download.
[group('QC')]
loinc-copyright-notices *flags:
    uv run python scripts/build_loinc_copyright_notices.py {{flags}}

# Validate terms in a single file
# Skips `check-enum-cache` (whole-cache OAK re-derivation); see `validate`.
[group('QC')]
validate-terms file:
    {{term_validator}} validate-data {{file}} -s {{schema_path}} -t Disease --labels -c {{oak_config}}

# Run legacy custom term validation (faster, but less thorough)
[group('QC')]
validate-terms-legacy:
    uv run python scripts/validate_terms.py

# Validate causal graph integrity for all disorders
[group('QC')]
validate-graphs:
    uv run python -m dismech.graph --validate {{kb_dir}}

# Report graph-derived pathograph-wiring coverage (QC metrics): phenotype
# causal-connectivity (fraction of phenotype nodes reached by a causal edge) and
# gene-to-mechanism wiring (fraction of causal genes wired into a mechanism).
# Pass --list-unconnected to see floating phenotype / unwired gene names per file.
#
# GATING: exits non-zero when the KB-wide aggregate falls below the
# `min_compliance` set for the metric in conf/qc_config.yaml -- currently 50.0
# for `phenotypes[].causal_inlink`, and unset (advisory) for
# `genetic[].mechanism_outlink`. `--fail-under` / `--genes-fail-under` override
# per invocation. Runs in `just qc` and as an ungated whole-KB CI step, for the
# reason check-duplicate-keys and check-causal-targets do: the aggregate moves
# when an entry is added anywhere, so a changed-path filter would miss it.
#
# This is the complement of check-causal-targets, not a duplicate of it. That
# one asks whether a declared target RESOLVES; this asks whether a phenotype is
# REACHED at all. An entry can pass the first perfectly with every phenotype
# floating, which is what Schizophrenia did -- one dangling target, six
# phenotypes simply never wired.
[group('QC')]
compliance-connectivity *ARGS:
    uv run python -m dismech.qc_plugins {{kb_dir}} -c conf/qc_config.yaml {{ARGS}}

# Validate dynamic enum membership caches against current schema definitions.
# Re-derives every dynamic enum from OAK, so it may pull large sqlite:obo:* DBs
# (run `just fetch-ontology-dbs` first in constrained environments).
[group('QC')]
check-enum-cache:
    uv run python -m dismech.enum_cache --schema {{schema_path}} --cache-dir cache --oak-config {{oak_config}}

# Offline structural check of the enum caches (no OAK / no downloads): catches
# stale files, malformed headers, and duplicate rows while trusting the
# committed cache/*.csv for membership. Use in network-constrained environments.
[group('QC')]
check-enum-cache-offline:
    uv run python -m dismech.enum_cache --schema {{schema_path}} --cache-dir cache --oak-config {{oak_config}} --offline

# Gate: every cache/enums/*.csv and cache/*/terms.csv must be in canonical
# (codepoint) CURIE order -- the order `just normalize-cache` writes. Read-only,
# offline, sub-second; exits 1 on an out-of-order row. Runs in `just qc` and as
# an ungated whole-tree CI step, because appended-at-end rows arrive in
# kb/-only curation PRs and by merge (#7753). Fix with `just normalize-cache`.
[group('QC')]
check-cache-order:
    uv run python -m dismech.enum_cache --cache-dir cache --check-order --strict-order

# Pre-provision the sqlite:obo:* ontology DBs (with resume/retry) that term
# validation needs, so a flaky/blocked download does not abort validation
# mid-run. Fetch all, or only the named ontologies:
#   just fetch-ontology-dbs
#   just fetch-ontology-dbs hgnc geno
[group('QC')]
fetch-ontology-dbs *names="":
    OAK_CONFIG={{oak_config}} bash scripts/fetch_ontology_dbs.sh {{names}}

# Rebuild the committed ICD10CM/NCIT ancestor-path cache the renderer reads for
# mapping breadcrumbs (cache/<prefix>/hierarchy.csv). Walking these live costs
# ~75 s per rendered page against the local OAK SQLite builds (#11186); the
# cache turns that into a dict lookup. Needs the local sqlite:obo:* DB for each
# prefix, so run `just fetch-ontology-dbs icd10cm ncit` first if they are absent.
# Rebuild all, or only the named prefixes:
#   just build-hierarchy-cache
#   just build-hierarchy-cache NCIT
[group('QC')]
build-hierarchy-cache *prefixes="":
    uv run python scripts/build_hierarchy_cache.py {{prefixes}}

# Report mapped ICD10CM/NCIT CURIEs that are missing from the hierarchy cache.
# Advisory: a miss costs render time, never a wrong page, so this is not in `qc`
# and does not gate a curation PR. It exits 1 when anything is missing, and runs
# as a non-blocking step in the nightly sweep, which is where the drift that
# actually happens shows up -- a curator adds a mapping and nobody rebuilds.
[group('QC')]
check-hierarchy-cache:
    uv run python scripts/build_hierarchy_cache.py --check

# --- Curation stub queue (stubs/) ------------------------------------------
# The outstanding curation queue: one YAML per disease we intend to curate but
# have not. Anyone can add, re-prioritize, or retire a stub by pull request; a
# curation PR deletes the stub and adds the kb/ entry. See docs/curation-stubs.md.

# Gates only on a malformed file: unparsable YAML, a bad MONDO ID, a duplicate,
# a bad enum value. Staleness (the disease got curated elsewhere, the term was
# retired) is an advisory and never gates — stubs are informative, not curated
# content, and an unrelated curation PR must not turn stub PRs red.
# Check that each stub file is well formed
[group('Curation')]
check-stubs *args="":
    uv run dismech-stubs check {{args}}

# Deletes stubs whose disease has since been curated, and stubs naming a MONDO
# term that has since been retired. Leaves possible_kb_duplicate advisories
# alone — those are a judgement call between two MONDO IDs. Run periodically.
# Sweep stale stubs out of the queue (--apply to delete)
[group('Curation')]
tidy-stubs *args="":
    uv run dismech-stubs tidy {{args}}

# Schema-validate every stub file against the CurationStub class.
[group('Curation')]
validate-stubs:
    uv run linkml-validate -s src/dismech/schema/curation_stub.yaml -C CurationStub stubs/*.yaml

# Ordering is the hand-set priority band, then an arbitrary but stable spread —
# not a computed score. Pick one you know something about, not the first row.
# Show the next stub(s) to curate
[group('Curation')]
next-stubs count="5" *args="":
    uv run dismech-stubs next {{count}} {{args}}

# Summarize the queue by status, entry type, and priority.
[group('Curation')]
stub-stats:
    uv run dismech-stubs stats

# Where `fetch-claims` writes the open claim issues and the recipes below read them.
claims_file := "tmp/claims.json"

# Fetch every open claim issue from the list API (immediately consistent,
# unlike a search) and write it where the other recipes can read it. Tries
# `gh issue list` (GraphQL, which reports linked PRs) and falls back to the
# REST API when GraphQL is refused, as in Claude Code cloud sessions (#15854)
# or on gh older than v2.73.0 (#11814). A failed fetch exits non-zero and
# leaves the existing file untouched.
# Fetch the open curation claims
[group('Curation')]
fetch-claims out=claims_file:
    uv run dismech-stubs fetch-claims --out {{out}}

# Reports double-claims, claims with no MONDO ID in the title (they lock
# nothing), and stale claims — old with no PR. An open PR is never stale.
# The claims path is optional even before a flag: a first argument starting
# with `--` is passed through as a flag and the default path is used, so
# `just check-claims --stale-days 30` works (#10180).
# Cross-check open claim issues against the stub queue
[group('Curation')]
check-claims claims=claims_file *args="":
    uv run dismech-stubs claims {{ if claims =~ '^--' { claims_file + " " + claims } else { claims } }} {{args}}

# The two-phase pick: open claim issues, then the stub queue.
# As with check-claims, a flag in the claims position is passed through and
# the default path is used, so `just next-unclaimed 20 --json` works (#10180);
# `just next-unclaimed 20 path/to/claims.json --json` still names a file.
# Show the next unclaimed stub(s) to curate
[group('Curation')]
next-unclaimed count="5" claims=claims_file *args="":
    uv run dismech-stubs next {{count}} --claims {{ if claims =~ '^--' { claims_file + " " + claims } else { claims } }} {{args}}

# Run this as the LAST step before opening a curation PR. It re-checks the MONDO
# ID against open claim issues AND open PRs (the creation-time guard only sees
# claims at open time; this catches a sibling that pulled ahead into a PR while
# you curated — the #16098 -> PR #16142 failure, issue #16202). Pass
# --self-issue / --self-branch to exclude your own; exits non-zero on a competitor
[group('Curation')]
preflight-claim-conflict mondo *args="":
    uv run python scripts/preflight_claim_conflict.py {{mondo}} {{args}}

# Run this immediately AFTER filing a claim issue, before curating (issue #16202).
# It re-reads the open claims for this MONDO off the immediately-consistent list
# endpoint and applies the lowest-issue-number keeper rule the workflow guard uses.
# exit 0 = your claim is the keeper, proceed; exit 3 = you lost the race, stand
# down and close your claim as a duplicate of the printed KEEPER; exit 2 = error.
[group('Curation')]
claim-self-check mondo *args="":
    uv run python scripts/claim_self_check.py {{mondo}} {{args}}

# Writes one snapshot to tmp/issues.json; --from tmp/issues.json re-sorts it.
# Every excluded issue is counted under a reason code. Read-only.
# Shortlist existing open issues of any kind (N picks, or --list)
[group('Curation')]
select-issues *args="":
    uv run python -m dismech.issue_queue.cli select {{args}}

# From GitHub's link and cross-reference records, never the `#N` text search,
# which also matches `ORPHA:N`. Prints state/relation for each PR.
# Show the PRs attached to one or more issues
[group('Curation')]
issue-prs +issues:
    uv run python -m dismech.issue_queue.cli prs {{issues}}

# A label listed here never routes an issue, so issues carrying only such
# labels land in the GENERAL lane. Report-only.
# List repository labels that no issue-lane rule reads
[group('Curation')]
check-issue-lanes:
    uv run python -m dismech.issue_queue.cli lanes

# Assigns the issue, creates a worktree, and opens a tmux window running
# `claude`. Run only for an issue the user named; --dry-run changes nothing.
# Open one named issue as its own interactive Claude Code session
[group('Curation')]
launch-issue-session issue *args="":
    uv run python -m dismech.issue_queue.launch {{issue}} {{args}}

# Never overwrites an existing stub. Default source format is the Monarch
# rare-disease-identification prioritised list.
# Add stubs for nominated diseases that are neither curated nor already stubbed
[group('Curation')]
seed-stubs source *args="":
    uv run dismech-stubs seed {{source}} {{args}}

# Adds MONDO parents, subclass descendants (+ total), causal genes, and
# retirement status to each stub, so the lump/split call can be made from the
# file. Needs the MONDO database (`just fetch-ontology-dbs mondo`). Idempotent;
# preserves hand edits.
# Add MONDO context to the stub files
[group('Curation')]
enrich-stubs *args="":
    uv run python scripts/enrich_curation_stubs.py {{args}}

# Asks MONDO directly which stub terms it has retired (`owl:deprecated`, with
# `term_replaced_by`) or decided to retire (its `obsoletion_candidate` subset).
# The exact version of the signal `check-stubs` reads out of the committed stub
# files. Needs the MONDO database; without it this says so and exits 0 — a
# census for a person, never a gate.
# Report stub terms MONDO has retired or scheduled for retirement
[group('Curation')]
stub-obsolescence *args="":
    uv run dismech-stubs obsolescence {{args}}

# Run all QC checks (cache contracts + validation + modules + deep-research report checks)
[group('QC')]
qc: validate-ontology-changes check-stubs check-skill-files check-explainers check-case-collisions check-unsuccessful-research check-reference-cache-nul-bytes check-reference-cache-welded-headings check-duplicate-keys check-block-scalar-comments check-enum-values check-hypothesis-links check-delivery-system check-exposure-routes check-treatment-effects check-model-mappings check-model-alleles check-gene-namespaces check-entity-refs check-logical-rules check-causal-targets check-causal-edge-evidence check-name-collisions check-shared-disease-terms compliance-connectivity check-gene-activity-grounding check-cancer-origin check-granularity check-knowledge-gap-targets check-qualifier-terms check-codelists check-coarse-phenotypes check-source-defect-claims check-snippet-boundaries check-reference-cache-frontmatter check-term-cache-integrity check-cache-order check-not4curation check-folded-hyphens check-folded-yaml check-snippet-length check-title-snippets check-reference-titles check-reference-titles-present check-snippet-grading check-retired-support-prose check-empty-snippets check-table-sign-cells check-environmental-evidence validate-all validate-modules validate-module-collections validate-groupings validate-synthesis-all validate-phenotype-distributions validate-hypothesis-assessment-all validate-hypothesis-reconciliation-all qc-deep-research
    @echo "All QC checks passed!"

# Deep research QC: provider coverage + citation/reference coverage
[group('QC')]
qc-deep-research *args="":
    uv run python scripts/qc_deep_research.py {{args}}

# Strict deep research QC (non-zero on provider/ref coverage gaps)
[group('QC')]
qc-deep-research-strict:
    uv run python scripts/qc_deep_research.py \
      --fail-on-second-provider \
      --fail-on-missing-reference \
      --fail-on-unresolved-cache \
      --fail-on-holder-bucket

# Census of ECTO/XCO exposure_term coverage on environmental[] entries, with the
# pathograph-linked ones (influences_mechanisms) called out as the priority gap.
# Advisory by default; --strict exits non-zero on any linked-but-unbound entry.
# --format tsv writes a per-entry table carrying reuse candidates. See #8430.
[group('QC')]
environmental-term-audit *args="":
    uv run python scripts/environmental_exposure_term_audit.py {{args}}

# For one drug or environmental factor: which diseases carry it, in which role
# (therapy, exposure, mechanism node, analyte, ...), and which pathograph nodes
# it acts on, with direction and link type. Also reports whether it acts as both
# a drug and an exposure, asked across the KB and within a single entry -- the
# two bind different CURIEs, so "both" is usually true of the term and false of
# any one entry. Report-only, exits 0.
# See docs/searching_drugs_and_exposures_in_dismech.md.
#   just drug-exposure-query --term levodopa
#   just drug-exposure-query --term levodopa --curie CHEBI:15765 --curie NCIT:C611
#   just drug-exposure-query --term levodopa --format tsv --out /tmp/levodopa.tsv
[group('QC')]
drug-exposure-query *args="":
    uv run python scripts/drug_exposure_query.py {{args}}

# Inventory of every nested ontology binding in the KB by schema path, role and
# prefix: which terms are multi-role, and a reverse lookup from CURIE to the
# entries binding it. Cover all the vocabularies, since a chemical absent from
# one is not absent from the KB. Does not read the exposure_classifications enum
# axes, which carry no CURIE. Report-only, exits 0.
#   just chemical-binding-inventory --prefix CHEBI --prefix NCIT --prefix ECTO
#   just chemical-binding-inventory --prefix ECTO --curie ECTO:0000530
[group('QC')]
chemical-binding-inventory *args="":
    uv run python scripts/chemical_binding_inventory.py {{args}}

# Inventory of every assay in the KB by the route that reaches it: the five
# `assays:` routes (dismech#15354), the distinct assay names, and a reverse
# lookup from an assay name to the entries recording it. An assay on a proposed
# experiment is a measurement somebody suggested, not one that was made, so the
# routes are never summed into a single figure. Also reports names that differ
# only mechanically, and separately flags names one of which contains the
# other, which only a curator can resolve. Report-only, exits 0.
#   just assay-inventory
#   just assay-inventory --assay "multielectrode array recording"
#   just assay-inventory --format tsv --out docs/reports/data/assays-<date>.tsv
[group('QC')]
assay-inventory *args="":
    uv run python scripts/assay_inventory.py {{args}}

# Inventory of the three model sections and every ModelMechanismLink reaching
# the pathograph, counted by relationship, fidelity, model_scale and the detail
# each link carries. Walks all four homes of a link through
# `dismech.model_links`, including the model systems of a proposed experiment
# (dismech#13427); `--curated-only` drops those. A missing fidelity or scale is
# reported as not recorded, never as a verdict. For species normalised into
# clades use `just model-taxon-census`, and for the scale comparison itself use
# `just model-scale-audit`. Report-only, exits 0.
#   just model-inventory
#   just model-inventory --node "Neuronal Hyperexcitability"
#   just model-inventory --format tsv --table models
[group('QC')]
model-inventory *args="":
    uv run python scripts/model_inventory.py {{args}}

# Entries citing MODEL_ORGANISM evidence that no model record accounts for: the
# animal is in the entry only inside a snippet, so no mechanism node knows it
# exists. The worklist for dismech#22095, which counted 1,227 such entries.
# A count here is NOT a defect count: a cited animal paper may be a model of the
# disease (promote it to `animal_models` with a link), animal work that is not a
# model of this disease (leave it as evidence), or evidence whose grading is
# itself wrong (regrade it, add no model). Nothing in the report decides which,
# so it is report-only and exits 0, for the reason
# `just list-disconnected-phenotypes` is -- a model record added to clear a
# report is worse than none. A reference a model record already cites is not in
# the worklist. Species comes from the cited paper's animal MeSH descriptors,
# since an evidence item cannot say which organism produced it (dismech#13120);
# an uncached or unindexed reference carries no species signal rather than none.
# `--sample N` draws the reproducible hand-read worklist, spread across file
# kind and reference-count band. --format summary/list/tsv/sample, --seed,
# --all-references, --out.
#   just animal-evidence-without-model
#   just animal-evidence-without-model --sample 20
#   just animal-evidence-without-model kb/disorders/Netherton_Syndrome.yaml --format list
[group('QC')]
animal-evidence-without-model *args="":
    uv run python scripts/animal_evidence_without_model.py {{args}}

# Filter `computational_models` for quantitative medicine (QM) candidates: one
# step per part of FDA's definition (mechanistic, rerunnable, outputs mapped to
# a LOINC test or HPO phenotype, tied to a treatment target or an FDA surrogate
# endpoint), then the survivors' decision links with relationship, fidelity and
# typed divergences. Counts each step; ranks nothing, since a link is "not a
# quality score" (docs/explanation/model-credibility.md). Report-only, exits 0.
#   just model-qm-candidates
#   just model-qm-candidates --format tsv --out tmp/qm_candidates.tsv
[group('QC')]
model-qm-candidates *args="":
    uv run python scripts/model_qm_candidates.py {{args}}

# For a named entity, the schema path of every string match, whether the holding
# object carries a bound term, and whether the mention is identity, prose or
# citation metadata. Run it when grep finds a name that drug-exposure-query does
# not, to tell a real binding from prose in a description or a citation title.
# Report-only, exits 0.
#   just entity-path-locator --term levodopa --term trifluralin
[group('QC')]
entity-path-locator *args="":
    uv run python scripts/entity_path_locator.py {{args}}

# Census of KNOWLEDGE_GAP discussion completeness: unanchored gaps, missing
# status, proposed experiments with no way to tell a supporting result from a
# refuting one, and bare-name experiment targets that no other check sees.
# Report-only by default (most states are pre-existing backlog); --strict exits
# non-zero on the two states that are breakage rather than backlog.
[group('QC')]
knowledge-gap-audit *args="":
    uv run python scripts/knowledge_gap_discussion_audit.py {{args}}

# The gating half of knowledge-gap-audit. Both strict states are at zero, which
# is the condition CLAUDE.md sets for promoting a reported state to a hard gate
# (as check-environmental-evidence was once #8296 reached zero). Ungated and
# whole-KB in CI for the reason its neighbours are: a bare experiment target is
# written by a curation PR, and a curation PR touches only kb/, so it matches
# neither pytest path filter.
[group('QC')]
check-knowledge-gap-targets *files:
    uv run python scripts/knowledge_gap_discussion_audit.py --strict --quiet "$@"

# Census of how far estrogen signalling is curated, in six tiers from "mentions
# estrogen anywhere" down to "binds ESR1/ESR2 on a pathophysiology node". The
# gap it measures is between binding GO:0030520 on a node and putting the
# receptor driving it on that node. Offline, report-only, exits 0. See #12925.
#   just estrogen-census
#   just estrogen-census --format tsv
#   just estrogen-census --out docs/reports/estrogen-signalling-coverage-census-<date>.md
[group('QC')]
estrogen-census *args="":
    uv run python scripts/estrogen_signalling_census.py "$@"

# Census of has_subtypes usage (how many subtypes are ever referenced by a
# subtype: foreign key) plus the deterministic subtype-gene wiring check: a
# gene named in has_subtypes[].genes that no pathophysiology node carries and
# no genetic: node links into the mechanism chain is reported as
# GENETIC_UNWIRED or ABSENT. Advisory by default; --strict exits non-zero.
#   just subtype-usage-audit
#   just subtype-usage-audit --format list --status ABSENT
#   just subtype-usage-audit --format tsv --out /tmp/subtypes.tsv
[group('QC')]
subtype-usage-audit *args="":
    uv run python scripts/subtype_usage_audit.py {{args}}

# Compare each model->mechanism link's `model_scale` against its target node's
# `biological_scale`. Reports upward extrapolation (model below its target's
# scale -- it cannot observe the outcome it is cited for) separately from the
# benign reverse direction. Advisory by default; --strict exits non-zero on an
# upward-extrapolating link carrying no `limitations`.
#   just model-scale-audit
#   just model-scale-audit --format list --verdict MODEL_BELOW_TARGET
[group('QC')]
model-scale-audit *args="":
    uv run python scripts/model_scale_audit.py {{args}}

# Find quantitative figures (percentages, 1-in-N, rates, N-fold) written into
# description:/notes: prose that do NOT appear in the references cited beside
# them. Every other anti-hallucination check reads evidence[].snippet, so a
# claim that never becomes a snippet is checked by nothing (#7791).
# ADVISORY and heuristic -- deliberately not in `just qc` and not gated in CI.
# --dr-only limits to entries with a deep-research report in research/.
[group('QC')]
prose-figure-audit *args="":
    uv run python scripts/prose_figure_audit.py {{args}}

# Census of how diet is represented, on its two INDEPENDENT tracks: causal
# (environmental[] food_source/exposure_term -> influences_mechanisms) and
# intervention (treatments[] dietary_modifications -> target_mechanisms). The
# headline is not binding coverage but the evidence-backed entries that are OFF
# the pathograph, since a diet annotation earns a mechanism edge only when the
# evidence supports one. FREE_TEXT is reported as a state to review, never an
# error -- food components and dietary patterns have no home in FoodTerm.
# Advisory by default; --strict exits non-zero on a linked-but-uncited entry.
[group('QC')]
diet-audit *args="":
    uv run python scripts/diet_audit.py {{args}}

# Census of how antigens on B and T cells are represented across immune entries.
# Report-only, offline, never a gate. --format tsv gives a per-entry table;
# --entry <stem> audits one file. See
# docs/reports/immune-antigen-representation-gap-analysis-2026-09-03.md
[group('QC')]
immune-antigen-audit *args="":
    uv run python scripts/immune_antigen_audit.py {{args}}

# Census of Mendelian entries (single-locus inheritance + CAUSATIVE gene) that
# carry no structured variant mechanism -- no
# `GeneticContext.functional_impact_category` anywhere in the file. Advisory;
# always exits 0. `--format list` ranks the gap by how many cited cached
# references already contain a quotable mechanism sentence.
#   just variant-mechanism-audit
#   just variant-mechanism-audit --format list --single-gene --with-cached-hits
#   just variant-mechanism-audit --format tsv --out /tmp/gap.tsv
[group('QC')]
variant-mechanism-audit *args="":
    uv run python scripts/audit_variant_mechanism.py {{args}}

# Ratchet on genetic[].mechanism_activity_grounding: a gene wired into the
# pathograph whose landing node names no molecular function. CI grandfathers
# against origin/<base> (--against-ref). Locally, with no ref, it uses the
# merge base of HEAD and origin/main, so a clean checkout passes; only when
# that is missing (shallow clone) does it fall back to the committed, possibly
# stale tests/gene_activity_grounding_baseline.txt, and it says so (#15446).
# The merge-base run rescans kb/ at that commit (git archive), so it is
# slower than reading the committed file.
# Fail on genes newly landing on a node with no molecular_functions
[group('QC')]
check-gene-activity-grounding *args="":
    uv run python scripts/check_gene_activity_grounding.py {{args}}

# Only ever to REMOVE fixed entries, or to grandfather a node that genuinely
# has no single molecular function -- say which in the PR.
# Rewrite tests/gene_activity_grounding_baseline.txt from the current tree
[group('QC')]
update-gene-activity-baseline:
    uv run python scripts/check_gene_activity_grounding.py --update-baseline

# Analyze recommended field compliance for all disorder files
[group('QC')]
compliance-all:
    #!/usr/bin/env bash
    set -e
    if command -v rg >/dev/null 2>&1; then
        mapfile -t files < <(rg --files -g '*.yaml' -g '!*.history.yaml' --no-ignore {{kb_dir}})
    else
        mapfile -t files < <(find {{kb_dir}} -maxdepth 1 -type f -name '*.yaml' ! -name '*.history.yaml' | sort)
    fi
    if [ ${#files[@]} -eq 0 ]; then
        echo "No disorder YAML files found in {{kb_dir}} (after excluding *.history.yaml)."
        exit 1
    fi
    uv run linkml-data-qc "${files[@]}" -s {{schema_path}} -t Disease -f text

# Analyze compliance for a single file
[group('QC')]
compliance file:
    uv run linkml-data-qc {{file}} -s {{schema_path}} -t Disease -f text

# Generate compliance report as JSON
[group('QC')]
compliance-report:
    #!/usr/bin/env bash
    set -e
    if command -v rg >/dev/null 2>&1; then
        mapfile -t files < <(rg --files -g '*.yaml' -g '!*.history.yaml' --no-ignore {{kb_dir}})
    else
        mapfile -t files < <(find {{kb_dir}} -maxdepth 1 -type f -name '*.yaml' ! -name '*.history.yaml' | sort)
    fi
    if [ ${#files[@]} -eq 0 ]; then
        echo "No disorder YAML files found in {{kb_dir}} (after excluding *.history.yaml)."
        exit 1
    fi
    uv run linkml-data-qc "${files[@]}" -s {{schema_path}} -t Disease -f json -o compliance_report.json

# Generate compliance report as CSV
[group('QC')]
compliance-csv:
    #!/usr/bin/env bash
    set -e
    if command -v rg >/dev/null 2>&1; then
        mapfile -t files < <(rg --files -g '*.yaml' -g '!*.history.yaml' --no-ignore {{kb_dir}})
    else
        mapfile -t files < <(find {{kb_dir}} -maxdepth 1 -type f -name '*.yaml' ! -name '*.history.yaml' | sort)
    fi
    if [ ${#files[@]} -eq 0 ]; then
        echo "No disorder YAML files found in {{kb_dir}} (after excluding *.history.yaml)."
        exit 1
    fi
    uv run linkml-data-qc "${files[@]}" -s {{schema_path}} -t Disease -f csv -o compliance_report.csv

# Analyze compliance with config file (weighted scoring and thresholds)
[group('QC')]
compliance-weighted:
    #!/usr/bin/env bash
    set -e
    if command -v rg >/dev/null 2>&1; then
        mapfile -t files < <(rg --files -g '*.yaml' -g '!*.history.yaml' --no-ignore {{kb_dir}})
    else
        mapfile -t files < <(find {{kb_dir}} -maxdepth 1 -type f -name '*.yaml' ! -name '*.history.yaml' | sort)
    fi
    if [ ${#files[@]} -eq 0 ]; then
        echo "No disorder YAML files found in {{kb_dir}} (after excluding *.history.yaml)."
        exit 1
    fi
    uv run linkml-data-qc "${files[@]}" -s {{schema_path}} -t Disease -c conf/qc_config.yaml -f text

# The front page (dashboard/index.html, reports.json) is written by
# dismech.compliance_dashboard, which ranks entries by what they are missing;
# the other steps add their own report pages and fill the "More reports" links.
# `just gen-compliance-dashboard` rebuilds the front page alone.
#
# Generate the curation dashboard (front page plus the other report pages)
[group('QC')]
gen-dashboard:
    #!/usr/bin/env bash
    set -e
    just gen-compliance-dashboard
    uv run python scripts/qc_uncurated_disease_links.py --kb-dir {{kb_dir}} --dashboard-dir dashboard/ --dashboard-index dashboard/index.html
    just gen-phenotype-systems
    just gen-priority-dashboard
    echo "Dashboard generated in dashboard/"

# Entries ranked by missing recommended values and pathograph wiring, each with
# its own gaps; rewrites dashboard/index.html, so the other reports' links are
# only restored by the full `just gen-dashboard`. --limit N for a quick preview.
#
# Generate the dashboard front page only (dashboard/index.html, reports.json)
[group('QC')]
gen-compliance-dashboard *args="":
    uv run python -m dismech.compliance_dashboard --kb-dir {{kb_dir}} --schema {{schema_path}} --config conf/qc_config.yaml --dashboard-dir dashboard/ {{args}}

# Generate the phenotype-systems dashboard page (needs app/hpo_category_cache.json from `just gen-browser-data`)
[group('QC')]
gen-phenotype-systems:
    uv run python -m dismech.phenotype_systems --kb-dir {{kb_dir}} --dashboard-dir dashboard/ --dashboard-index dashboard/index.html

# Generate MONDO curation priority dashboard
[group('QC')]
gen-priority-dashboard candidates='tmp/mondo_priority_candidates_full.tsv' config='conf/mondo_prioritizer.yaml':
    #!/usr/bin/env bash
    set -euo pipefail
    candidates="{{candidates}}"
    if [ "$candidates" = "tmp/mondo_priority_candidates_full.tsv" ] || [ ! -f "$candidates" ]; then
        mkdir -p "$(dirname "$candidates")"
        uv run python scripts/export_mondo_priority_candidates.py --mondo-db {{mondo_db}} --output "$candidates" --kb-dir {{kb_dir}}
    fi
    uv run python scripts/generate_priority_dashboard.py --candidates "$candidates" --kb-dir {{kb_dir}} --config {{config}} --dashboard-dir dashboard/ --dashboard-index dashboard/index.html
    echo "Priority dashboard generated in dashboard/"

# Generate a local-only all-MONDO priority dashboard under tmp/ (gitignored)
[group('QC')]
gen-priority-dashboard-all-mondo:
    #!/usr/bin/env bash
    set -e
    out_dir="tmp/priority-dashboard-all-mondo"
    mkdir -p "$out_dir"
    uv run python scripts/export_mondo_priority_candidates.py --mondo-db {{mondo_db}} --output "$out_dir"/all_mondo_candidates.tsv --kb-dir {{kb_dir}}
    uv run python scripts/generate_priority_dashboard.py --candidates "$out_dir"/all_mondo_candidates.tsv --kb-dir {{kb_dir}} --config conf/mondo_prioritizer.yaml --dashboard-dir "$out_dir" --dashboard-index "$out_dir"/index.html
    echo "Local-only all-MONDO priority dashboard generated at $out_dir/priority.html"
    echo "Outputs are under tmp/ and are gitignored; do not commit them."

# Reconcile Epic #1079 checkboxes against kb/disorders/ (root + has_subtypes + mondo_mappings).
# Marks curated diseases as [x] and updates per-section counts.
# Pass --dry-run to preview changes without writing to GitHub.
[group('Dashboard')]
sync-epic-checkboxes *args:
    uv run python scripts/sync_epic_checkboxes.py --kb-dir {{kb_dir}} {{args}}

# "kb" is in the name to keep this apart from the deep-research side (#8841):
#   just validate-kb-references kb/disorders/Foo.yaml   # KB entry: snippet in cited paper?
#   just validate-research-reference research/Foo-deep-research-falcon.md
#                                                       # DR report: do its citations exist?
# Both run linkml-reference-validator, but on different files asking different
# questions, and a green run of one says nothing about the other -- see
# docs/deep-research-reference-validation.md ("What this does not replace").
# The deep-research-client subcommand the research recipes call is itself
# named `validate-references`, which is the ambiguity the rename removes.
#
# Note: First run fetches from PubMed and caches; subsequent runs use cache
# Note: linkml-reference-validator's "Total checks: 0" counts *issues found*, not
# checks performed (issue #7252) -- read the "Snippets checked: N/N verified"
# line the wrapper appends for the affirmative count.
# Note: slow (full-text download attempts); in the curation loop prefer
# `just count-verified-snippets`, and before a PR `just validate-disorders`.
#
# Validate ONE KB entry's evidence snippets against the papers they cite (not a research report)
[group('QC')]
validate-kb-references file:
    @just fix-references-cache "{{file}}"
    {{ref_validator}} validate data {{file}} --schema {{schema_path}} --target-class Disease --config {{ref_validator_config}}

# Former name of `validate-kb-references`, kept so the hundreds of history
# records, KB notes, and older docs that name it keep resolving (#8841).
alias validate-references := validate-kb-references

# Count reference/snippet pairs and re-verify each against references_cache/,
# without running the (network-touching) validator. Advisory only: it reports
# "Snippets checked: N/N verified" and never gates. Pass --strict to exit 1 on a
# snippet that is not present in its cached reference text. See issue #7252.
[group('QC')]
count-verified-snippets *args:
    uv run python -m dismech.reference_snippet_audit --schema {{schema_path}} --config {{ref_validator_config}} {{args}}

# Sync signed fair-use excerpts from the PRIVATE monarch-initiative/claimstore
# repo into signed_excerpts/. Needs read access to claimstore and a local clone,
# at ../claimstore by default or wherever CLAIMSTORE_DIR points. Selection
# (target_repo, referenced_in, prune) lives in conf/reference_validator_config.yaml.
# Pass --check to report drift without writing. Commit the changed
# signed_excerpts/*.yaml with the disorder files that quote them; CI validates
# against the committed copy and never needs claimstore.
[group('Research')]
sync-signed-excerpts *args:
    #!/usr/bin/env bash
    set -euo pipefail
    src="${CLAIMSTORE_DIR:-../claimstore}/signed_excerpts"
    if [ ! -d "$src" ]; then
        echo "claimstore not found at $src" >&2
        echo "Clone the private repo (needs read access) and/or set CLAIMSTORE_DIR:" >&2
        echo "  git clone git@github.com:monarch-initiative/claimstore.git ../claimstore" >&2
        exit 2
    fi
    if ! uv run linkml-reference-validator excerpts --help >/dev/null 2>&1; then
        echo "linkml-reference-validator has no 'excerpts sync' command; upgrade to >=0.7.0" >&2
        exit 2
    fi
    uv run linkml-reference-validator excerpts sync --config {{ref_validator_config}} --source "$src" {{args}}

# Collect every `full_text_request` on an evidence item, join each with its
# reference cache entry (OA status, licence, DOI, year, journal), and do as much
# as the caller's access allows: (1) anyone -- triage, and re-fetch open-access
# references with no cached full text; (2) claimstore read -- sync signed
# excerpts and report which requested references claimstore holds in full;
# (3) claimstore write plus a Zotero library, with --deposit -- hand the requests
# to claimstore's `just ingest-requests`, validate, push, and open a dismech PR
# with the synced signed excerpts. Reports each tier it skipped and why. Pass
# --dry-run to change nothing, --check for states only. Full texts never enter
# this repository. See docs/full-text-requests.md.
[group('Research')]
full-text-requests *args:
    uv run python -m dismech.full_text_requests {{args}}

# Audit curated `clinical_trials` status/phase against live ClinicalTrials.gov.
# A trial's `status:`/`phase:` are a snapshot taken at curation time and nothing
# re-checks them: the trial registry is the one live-API reference source with no
# `*-refresh` recipe, and its cache records carry no retrieval timestamp, so drift
# is not measurable offline. Reports only -- never edits the KB, since a trial
# moving to COMPLETED/TERMINATED usually wants its description/evidence revisited
# too. Network-dependent and therefore advisory: deliberately NOT part of `just qc`.
# Pass --strict to gate, --only-drift for just the worklist, --format json|markdown.
# See docs/clinical-trial-status.md.
[group('QC')]
clinicaltrials-status-audit *args:
    uv run python -m dismech.clinical_trial_status {{args}}

# Deterministically validate reference cache frontmatter against the
# linkml-reference-validator cache contract before the heavier data validators.
[group('QC')]
check-reference-cache-frontmatter:
    uv run python -m dismech.reference_cache_frontmatter references_cache

# List reference caches fetched with no quotable text (`content_type:
# unavailable` in the frontmatter), grouped by identifier prefix and split by
# whether the full-text route was tried (`full_text_attempted: true`) or never
# retried under it (a `--force` refetch may recover text). Also counts how many
# are cited in kb/ and flags any cited by an evidence item with a snippet.
# Read-only, offline, exit 0: a triage view, not a gate. An empty fetch is often
# transient, so this is a refetch worklist, not a list of unquotable papers.
# See issue #9825.
#   just list-empty-reference-caches                 # summary (parses kb/, ~35s)
#   just list-empty-reference-caches --format tsv    # one row per record
#   just list-empty-reference-caches --no-kb         # skip the kb/ lookup (fast)
#
# Reference caches with no quotable text (content_type: unavailable), exit 0.
[group('QC')]
list-empty-reference-caches *args="":
    uv run python -m dismech.reference_cache_frontmatter list-empty {{args}}

# Catches the ad-hoc-seeding corruption in #7682: a row built by string
# concatenation whose label contains a comma parses to >3 fields and is
# silently truncated at that comma, and a later "repair" pass cements the
# truncation as clean-looking data that `just validate-terms` then reports as
# ontology truth. Also covers cache/enums/*.csv, the dynamic-enum membership
# caches, which stand in for an authority the same way. Structural facts only
# -- it does NOT re-derive labels from OAK, so `just validate-terms` remains
# the last line of defence. Runs in `qc` before the heavier data validators.
# Deterministically validate the structure of cache/*/terms.csv + enums (#7682).
[group('QC')]
check-term-cache-integrity:
    uv run python -m dismech.term_cache_integrity cache

# Guard against binding a term its own ontology flags `Not4Curation` (#8472).
# RGD ontologies (XCO and siblings) mark terms they keep for hierarchy but do
# not want annotated with a related synonym reading `Not4Curation`. That is a
# synonym, not an obsoletion axiom, so such a term exists, matches its label and
# is reachable from its enum roots -- it passes every check `just validate-terms`
# performs. Three reached the #8430 tranches on exactly that basis. Checks the
# prefixes with a LOCAL (sqlite:) adapter, which answer an alias query per term
# offline; OLS-served prefixes are reported as skipped rather than silently
# dropped (`--include-remote` opts in, at one network round trip per term).
# Also reports, as a non-gating note, flagged CURIEs sitting in cache/ but
# unused -- do NOT hand-delete those rows; the gate is the fix.
# Reject ontology bindings flagged Not4Curation by their own ontology (#8472).
[group('QC')]
check-not4curation *args:
    uv run python scripts/not4curation_audit.py "$@"

# Apply the candidate node-class tree across kb/ (the executable half of the
# pathograph node-classification design). `--format summary` reports coverage;
# `tsv` emits per-node assignments; `debundle` lists nodes whose own GO
# annotations span two classes -- each one a node making two claims; and
# `conformance` compares every conforms_to edge's two sides, which is an
# INDEPENDENT check on the classes because conforming pairs are curated as
# "same kind of thing" by an unrelated process. Conformance is gated on both
# sides being curated or HIGH confidence by default -- letting the GO MF, CHEBI
# and gene/CL/UBERON rules in multiplies the mismatch rate several times over;
# pass --include-low to see the rest, or `--format conformance-gates` for the
# current rate at each confidence level.
# Read-only: the tree and seed table under kb/node_classes/ are inputs.
[group('QC')]
node-class-scan *args:
    uv run python -m dismech.node_class_scan {{args}}

# Audit the free-text pathophysiology `role` slot against what the graph
# already says (step 1 of the node-classification design's next-step list).
# Each normalised value is mapped to the facet it answers -- causal POSITION
# (checked against downstream in/out-degree), therapeutic/biomarker INTERFACE
# (checked against the linking slots), or a kind-of-thing claim that no
# computation recovers. `summary` sizes the curated residue; `casing` lists
# spellings that collapse; `crosstab` is role x computed position; `residue`
# is the per-node worklist; `tsv` is everything. Read-only -- writes nothing
# to kb/.
[group('QC')]
node-role-audit *args:
    uv run python -m dismech.node_role_audit {{args}}

# Parse and check the compact pathograph node-class tree
# (kb/node_classes/pathograph_node_classes.txt). The tree is curated content
# whose classes are also the values of Pathophysiology.node_class; its leaves
# are real (node, disease) pairs, and a tree whose leaves have drifted from the
# KB is worse than no tree because it still looks grounded. Bare invocation
# checks the grammar only (instant); --verify-kb also resolves every cited leaf
# against kb/ and checks each :split_from (slow: parses the whole KB);
# --check-definitions verifies every `=` line's term labels against the caches
# (--online: against OLS); --evaluate runs each logical definition over its own
# examples and the whole KB, taking the GO is_a closure from --go-obo <file> or
# the local OAK GO sqlite (never downloaded implicitly). --format
# yaml|json|text emits the tree, `text` being a stable round-trip of the
# compact form; --format linkml-enum prints the generated node_class enum.
[group('QC')]
node-classes *args:
    uv run python -m dismech.node_classes {{args}}

# Regenerate src/dismech/schema/pathograph_node_class.yaml, the enum behind
# Pathophysiology.node_class, from the node-class tree. Run it after changing a
# class or gloss in kb/node_classes/pathograph_node_classes.txt, bump the
# tree's VERSION line by its VERSIONING rules, and commit both files together;
# tests/test_node_classes.py fails while they disagree.
[group('Schema')]
gen-node-class-enum:
    uv run python -m dismech.node_classes --write-enum

# Validate the Claude Code skill files under .claude/skills/ (#11758). A skill
# whose SKILL.md is missing or miscased is simply never loaded -- no error, and
# the only symptom is a skill that never triggers, which is indistinguishable
# from one nobody needed. `microbiome-curation` sat that way for close to a
# month. Ungated and whole-tree for the same reason check-duplicate-keys is:
# skill files ride into the repo on PRs about something else (this one arrived
# in a curation PR adding CMT disorder entries), so a changed-path check is
# skipped by exactly the changes that break it. Offline, well under a second.
[group('QC')]
check-skill-files:
    uv run python scripts/check_skill_files.py

# Gate the standalone HTML explainers in docs/explainers/: each a single
# self-contained full document under 300 KB, with no large data: URIs, no
# external images, only pinned CDN scripts, and an entry on
# docs/explainers/index.md. Ungated in CI for the same reason as
# check-skill-files: explainers arrive in docs/-only PRs. Offline, instant.
[group('QC')]
check-explainers:
    uv run python scripts/check_explainers.py

# Rebuild the disease trading cards in docs/explainers/cards/ from their
# entries. A card quotes its entry, so the build stops when the entry no longer
# contains a quoted phrase. Offline; run `just check-explainers` afterwards.
# Rebuild the disease cards (docs/explainers/cards/) from their kb entries
[group('Pages')]
gen-disease-cards:
    uv run python scripts/make_disease_cards.py

# Rewrite the shared site header into the hand-written pages (index.html,
# app/, details/) from src/dismech/templates/_site_nav.html.j2, which every
# Jinja template includes. Run after editing the partial; --check reports only.
# tests/test_site_nav.py fails while any copy is stale (issue #14022).
# Copy the shared site header into the hand-written site pages.
[group('QC')]
sync-site-nav *args:
    uv run python scripts/sync_site_nav.py {{args}}

# Census of every skill and its description length, exit 0.
[group('QC')]
list-skill-files:
    uv run python scripts/check_skill_files.py --list

# Guard against duplicated mapping keys anywhere in kb/ (#8623). PyYAML keeps
# the last value silently, so a duplicate is invisible to every test and
# renderer here, while the ruamel-based reference validator rejects the file
# outright. Duplicates arrive by MERGE -- two concurrent curation PRs adding the
# same block at different points in one file merge without a git conflict -- so
# this sweeps the whole KB rather than only the files a PR changed.
[group('QC')]
check-duplicate-keys *files:
    uv run python scripts/check_duplicate_yaml_keys.py "$@"

# Detect the fingerprint left by older yamlfix hooks inside block scalars (#12101).
# Also fails on a plain scalar cut short by an unquoted ' #' (#12094).
[group('QC')]
check-block-scalar-comments *files:
    uv run python scripts/check_block_scalar_comments.py "$@"

# Guard against tracked paths that differ only in letter case (#11204). On the
# macOS/Windows default case-insensitive filesystem only one file of such a pair
# can exist, so one path shows as modified forever and `git rebase` refuses to
# run. Linux CI sees nothing wrong, which is how 17 DOI cache pairs accumulated.
# Ungated and whole-repo for the same reason as check-duplicate-keys: the PRs
# that add a collision touch only kb/ and references_cache/. <1s, offline.
[group('QC')]
check-case-collisions:
    uv run python scripts/check_case_collisions.py

# deep-research-client 0.2.14 marks a run that produced no report -- a from-memory
# answer, a refusal, a self-declared incomplete draft -- answer_status: unsuccessful
# and exits 4, but the file still lands in research/. Ungated and whole-tree
# because the PRs that add one touch only research/ and kb/. ~2s, offline.
# Fail when research/ holds a deep-research run marked answer_status: unsuccessful
[group('QC')]
check-unsuccessful-research *args="":
    uv run python scripts/check_unsuccessful_research.py {{args}}

# PDF text extraction emits an unmapped glyph -- usually an fi/fl ligature -- as
# U+0000, and one NUL makes grep treat the whole file as binary and silently drop
# it from its output. Repair with scripts/repair_reference_cache_nuls.py --apply.
# Ungated and whole-tree for the same reason as check-case-collisions. ~2s, offline.
# Guard against NUL bytes in references_cache/ (#12543)
[group('QC')]
check-reference-cache-nul-bytes:
    uv run python scripts/check_reference_cache_nul_bytes.py

# Ungated and whole-tree for the same reason as check-case-collisions. ~3s, offline.
# Fails on a cache file whose abstract heading is welded onto the next word
# ("AbstractCastleman"), which breaks whole-word quote matching; fix with
# `just fetch-reference --force <ID>`. Pass --update-baseline to shrink the
# grandfathered list, --strict to see every finding.
# Guard against welded abstract headings in references_cache/ (#16621)
[group('QC')]
check-reference-cache-welded-headings *args:
    uv run python scripts/check_reference_cache_welded_headings.py {{ args }}

# Guard against KB values that are not permissible in their slot's enum (#10061).
# The schema-narrowing twin of check-duplicate-keys: #10003 narrowed
# EvidenceItemSupportEnum while ~15 curation PRs carrying the retired PARTIAL
# were already open, each green against the base it branched from. Neither side
# could see the collision -- only the merge result holds both -- so this sweeps
# the whole KB, ungated, rather than only the files a PR changed. Checks one
# constraint rather than conformance, which is what makes it cheap enough
# (~21s, offline, no codegen) to run where `just test-kb` cannot.
[group('QC')]
check-enum-values *files:
    uv run python scripts/check_enum_values.py "$@"

# Keep a treatment's carrier facts (delivery_platform, targeting ligand) consistent
# across their two homes: the Treatment-level `delivery_system` block and the older
# copy nested in `oligonucleotide_details`. Gates on a genuine defect -- the same
# fact with two different values, an empty block, or a targeting_receptor alongside
# targeting_ligand: UNCONJUGATED. The nested-only records are the migration
# worklist and are reported, never gated; --format list shows them.
#   just check-delivery-system
#   just check-delivery-system --format list
#   just check-delivery-system kb/disorders/ATTR_Amyloidosis.yaml
[group('QC')]
check-delivery-system *args:
    uv run python scripts/check_delivery_system.py {{args}}

# Compare an environmental exposure's route as composed into its ECTO term label
# ("... via ingestion") with its exposure_route values (#21368). Flags only when
# the composed route is absent from the declared set. Report-only; --strict exits
# 1 on a disagreement, --format list adds the label-only worklist.
#   just check-exposure-routes
#   just check-exposure-routes --format list kb/disorders/Lead_Poisoning.yaml
[group('QC')]
check-exposure-routes *args:
    uv run python scripts/check_exposure_routes.py "$@"

# A target_mechanisms link whose prose or evidence denies its typed
# treatment_effect draws an arrow the entry itself rejects (#10048, #10151). Gates
# on one class: NO_EFFECT or EXACERBATES with no evidence on the link. The rest are
# leads for a curator and never fail.
#
#   just check-treatment-effects kb/disorders/Asthma.yaml
#
# Check that treatment effects agree with their link's prose and evidence
[group('QC')]
check-treatment-effects *files:
    uv run python scripts/check_treatment_effects.py "$@"

# Every treatment-effect finding, including the reported classes (triage view)
[group('QC')]
list-treatment-effects *files:
    uv run python scripts/check_treatment_effects.py --format list "$@"


# Check the gene namespace of every model and dataset gene, and that its
# identifier is real. Non-human genes (Alliance MODs: MGI, RGD, ZFIN, Xenbase,
# FB, WB, SGD, and PomBase; then NCBIGene, UniProtKB) are admitted only on the genes of
# animal_models, experimental_models and datasets; a model organism's gene must
# use its MOD; a MOD or NCBIGene binding must be cached in cache/<prefix>/terms.csv
# with the official symbol as its label. Offline, whole-KB. `--format list` also
# prints the advisory rows (hgnc: genes on a MOD-organism record).
#   just check-gene-namespaces
#   just check-gene-namespaces kb/disorders/TMEM165-Congenital_Disorder_of_Glycosylation.yaml
#   Gate model and dataset gene namespaces (MOD first, then NCBIGene/UniProtKB)
[group('QC')]
check-gene-namespaces *args:
    uv run python scripts/check_gene_namespaces.py {{args}}

# Like check-gene-namespaces, but first resolves every uncached MOD identifier
# through the Alliance API (PomBase's through its own gene-name file) and every uncached NCBIGene one through NCBI
# E-utilities, writing their cache rows, and checks every UniProtKB accession's
# species with UniProt. Rejects retired records, human genes (which are hgnc:),
# and NCBIGene/UniProtKB records for a species that has a MOD. Run it after
# adding a non-human gene binding, and commit the cache rows with it. The term
# validator cannot check MOD or NCBIGene labels; this is the only check that
# does. Set NCBI_API_KEY to lift the 3 requests/second limit.
#   Resolve new MOD/NCBIGene identifiers, then run the gene-namespace gate
[group('QC')]
check-gene-namespaces-online *args:
    uv run python scripts/check_gene_namespaces.py --online {{args}}

# Check `animal_models[].model_mappings` (MGI genotype / ZFIN fish / RGD strain
# links, #15395) against cache/mod_models/genotypes.csv: the record must be a
# genotype, not a gene that shares its ID space, and `term.label` must be the
# normalized label. Offline; in `just qc`. A new record fails as UNCACHED until
# `just check-model-mappings-online` has fetched it -- commit the cache row.
[group('QC')]
check-model-mappings *files:
    uv run python scripts/check_model_mappings.py "$@"

# Fetch uncached MOD records from the Monarch KG entity API into the cache,
# then run the same check. Needs network.
[group('QC')]
check-model-mappings-online *files:
    uv run python scripts/check_model_mappings.py --resolve "$@"

# Check every animal model's `allele_terms` and `repository_stocks`: each allele
# term must be an allele record (not a gene or genotype sharing its ID space)
# with the normalized label, and each stock must carry one of the model's
# alleles per IMSR. Offline; in `just qc`. New records fail as UNCACHED until
# `just check-model-alleles-online` has fetched them -- commit the cache rows.
[group('QC')]
check-model-alleles *files:
    uv run python scripts/check_model_alleles.py "$@"

# Fetch uncached allele records (Monarch KG) and repository stocks (IMSR) into
# cache/mod_models/, then run the same check. Needs network.
[group('QC')]
check-model-alleles-online *files:
    uv run python scripts/check_model_alleles.py --resolve "$@"

# Resolve every `<kind>#<name>` entity reference in kb/ (#9473). The same rules
# run in `check_entity_ref_foreign_keys`, but that test is selected by the
# `python`/`schema` path filters, so a curation PR -- which touches only kb/ --
# skips it entirely. This lane is ungated in CI for the same reason
# check-duplicate-keys is: the PRs that break the invariant are exactly the ones
# no src/ or tests/ filter fires on. ~13-17s over 2,532 files, offline.
[group('QC')]
check-entity-refs *files:
    uv run python scripts/check_entity_refs.py "$@"

# Check that a pathophysiology node's cell types and biological processes are
# consistent WITH EACH OTHER (#9905). Every other gate validates one binding at
# a time, so `CL:0000057 fibroblast` alongside `GO:0001837 epithelial to
# mesenchymal transition` is green everywhere while claiming a fibroblast --
# which is not epithelium -- undergoes the epithelial transition.
#
# Report-only by default, like check-source-defect-claims: CL's is_a graph
# cannot express every exception, so a finding is a question for a curator. A
# node judged correct records why in `review_notes`, not in a baseline file.
# Pass --strict to gate. ~25s over the whole KB, offline.
[group('QC')]
check-logical-rules *files:
    uv run python scripts/check_logical_rules.py "$@"

# Regenerate cache/rule_closure/*.csv, the committed is_a closures the rules read.
# Network-bound (OLS, via conf/oak_config.yaml) and slow; run it only after
# editing conf/logical_rules.yaml, and commit the diff.
[group('QC')]
refresh-logical-rule-closures *args:
    uv run python scripts/refresh_logical_rule_closures.py "$@"

# Resolve every BARE-name pathograph target in kb/ (#10112, #9697). Distinct from
# check-entity-refs: `downstream[].target`, `sequelae[].target`,
# `reports_on[].target` and `target_mechanisms[].target` hold a plain node name
# matched verbatim by `dismech.graph`, NOT the `<kind>#<name>` grammar. A broken
# one is completely silent -- the entry validates and the page renders, while the
# pathograph gains a phantom duplicate node and loses the real one. Ungated and
# whole-KB for the same reason as the two lanes above: a rename severs edges the
# PR never touched.
[group('QC')]
check-causal-targets *files:
    uv run python scripts/check_causal_targets.py "$@"

# Full census of pathograph target findings (prefixed / dangling / self), exit 0.
[group('QC')]
list-causal-targets *files:
    uv run python scripts/check_causal_targets.py --report "$@"

# Every `pathophysiology[].downstream[]` entry (a CausalEdge) must carry at
# least one edge-level `evidence` item (dismech#21833): a corpus scan found
# 49.8% of 80,575 downstream edges cited nothing, across 3,246 entries. Not a
# schema constraint -- `linkml-validate` has no notion of a grandfathered
# record, and the backlog is too large to turn into a hard failure overnight.
# Ungated, whole-KB and offline, same shape as check-causal-targets right
# above: the pre-existing backlog is grandfathered in
# tests/causal_edge_evidence_baseline.txt (shrink-only); a new edge, or a new
# disorder file, gets no grandfathering at all.
[group('QC')]
check-causal-edge-evidence *files:
    uv run python scripts/check_causal_edge_evidence.py "$@"

# Full census of downstream edges with no edge-level evidence, exit 0.
[group('QC')]
list-causal-edge-evidence *files:
    uv run python scripts/check_causal_edge_evidence.py --report "$@"

# Regenerate the grandfathered no-evidence-edge baseline. Only ever to REMOVE
# rows as the backlog is burned down -- never to admit a newly introduced
# uncited edge.
[group('QC')]
update-causal-edge-evidence-baseline:
    uv run python scripts/check_causal_edge_evidence.py --update-baseline

# Rows sharing a pathograph node name collapse into ONE node, silently: the
# graph keys nodes on `name` and the last row wins (#15443). Gates only the
# UNSTRATIFIED class -- same-section rows not told apart by distinct `subtype:`
# values -- with the existing backlog grandfathered in
# tests/name_collision_baseline.txt (shrink-only). Offline, whole KB by default.
[group('QC')]
check-name-collisions *files:
    uv run python scripts/check_name_collisions.py "$@"

# Census of every name collision (UNSTRATIFIED / STRATIFIED / CROSS_SECTION),
# exit 0. Pass `--format tsv` for one row per collision.
[group('QC')]
list-name-collisions *args:
    uv run python scripts/check_name_collisions.py --report "$@"

# Drop baseline rows that no longer collide. Never adds a row.
[group('QC')]
update-name-collision-baseline:
    uv run python scripts/check_name_collisions.py --update-baseline

# What a `conforms_to` link claims but nothing checks: whether the conforming
# node carries the module node's content. The anchor itself IS a foreign key
# (groupings.module_node_names resolves it), so what is missing is CLAUDE.md's
# own contract -- "should include the expected biological processes and causal
# edges from the module" -- under which a node can name an anchor it shares
# nothing with and pass every gate. Report-only and NOT in `just qc`: a
# conformer binding the specific process where the module binds the generic one
# is the substitution the primer asks for, not a defect, and telling those
# apart needs a GO closure this deliberately runs without. Read the per-module
# ranking, not the corpus total. `--strict` gates a subset for whoever wants it.
[group('QC')]
check-conformance-content *args:
    uv run python scripts/check_conformance_content.py "$@"

# One line per conformance-content finding (anchor, node, what diverged).
[group('QC')]
list-conformance-content *args:
    uv run python scripts/check_conformance_content.py --format list "$@"

# Resolve every hypothesis exploration directory to its kb entry. A directory
# under kb/hypotheses/ reaches the disease page through two verbatim name
# matches in render.collect_hypothesis_research_links -- <slug> against the
# entry's filename stem, and <hypothesis_id> against a declared
# mechanistic_hypotheses[].hypothesis_group_id -- plus one fallback in
# render_disorder, which retries the first lookup with slugify(entry name) when
# it comes back empty. A mismatch surviving all of that is silent everywhere
# else: reports, sidecars, entry and page all validate. A slug miss makes every
# report under it INVISIBLE; an id miss renders it detached with no status.
# Only genuinely unreachable directories fail: one that renders solely through
# the fallback is reported as advisory, because several hundred entries have
# slugify(name) != file stem and failing those would make this gate stricter
# than the renderer it guards. Ungated and whole-KB because the PR that breaks
# it -- renaming an entry, folding it into a parent per design decisions
# section 3a, renaming a hypothesis id -- never opens kb/hypotheses/ at all.
[group('QC')]
check-hypothesis-links:
    uv run python scripts/check_hypothesis_links.py

# Census of disconnected hypothesis directories, exit 0.
[group('QC')]
list-hypothesis-links:
    uv run python scripts/check_hypothesis_links.py --report

# Census of AOP-derivable causal chains: how many entries hold a run of nodes
# that is measured at every node, cited at every edge, or both. Backs
# docs/reports/aop-derivable-measurable-chains-2026-09-10.md -- run this rather
# than trusting the numbers there, which move with every curation PR.
# Example: just aop-chain-census --list-joint 3
[group('QC')]
aop-chain-census *args:
    uv run python scripts/aop_chain_census.py "$@"

# Taxonomic census of animal models: which entries are modelled only in
# mammals. `species` on AnimalModel is free text, so this normalises it into
# clades rather than grepping. Generates the `existing_models` and
# `mechanism_nodes` blocks of an alternative-model research prompt, so run this
# rather than trusting a report's figures, which move with every curation PR.
# Report-only, exits 0.
# Example: just model-taxon-census --entry Testicular_Dysgenesis_Syndrome
[group('QC')]
model-taxon-census *args:
    uv run python scripts/model_taxon_census.py "$@"

# Check that a deep-research report's block quotes are verbatim in the abstracts
# they cite: it catches a paraphrase presented as a quote, or a quote attributed
# to the wrong PMID. Reads abstracts only, so a quote taken from a full text
# shows as NOT_IN_ABSTRACT rather than as a failure, and the default run reports
# without exiting non-zero. `--strict` makes it a gate, failing on a quote with
# no PMID or an unresolvable one. `just validate-research-reference` asks the
# same question with full text behind it; this one is fast and needs no cache.
# Examples:
#   just check-report-quotes research/Some_Entry-alternative-models-deep-research-openscientist.md
#   just check-report-quotes research/Some_Entry-alternative-models-deep-research-openscientist.md --strict
[group('QC')]
check-report-quotes *args:
    uv run python scripts/check_report_quotes.py "$@"

# Census of toxicokinetic (ADME) pathophysiology nodes: where exposures land,
# what binds an absorption/distribution/metabolism/excretion node, and which
# sit at ORGANISM scale on a molecular term. Backs the toxicokinetic sections
# of projects/AOP_EMOD_ALIGNMENT.md -- run this rather than trusting the
# figures there. Report-only, exits 0.
# Example: just tk-node-census --format list
[group('QC')]
tk-node-census *args:
    uv run python scripts/toxicokinetic_node_census.py "$@"

# Regenerate the grandfathered dangling-target baseline. Only ever to REMOVE
# entries as the backlog is burned down -- never to admit a new break.
[group('QC')]
update-causal-target-baseline:
    uv run python scripts/check_causal_targets.py --update-baseline

# Two disorder entries sharing one disease_term must each record it in
# mappings.mondo_mappings as skos:exactMatch (at most one entry) or
# skos:narrowMatch (design decisions section 3a). Nothing else notices two
# curators claiming one MONDO class under different filenames (#10113, #9618).
# Ungated and whole-KB because the PR that creates a collision touches only kb/,
# and the other entry in the pair is one it never opened. The backlog is
# grandfathered per member in tests/shared_disease_term_baseline.txt, so a new
# entry joining a grandfathered group still fails. ~30s, offline.
# Gate: entries sharing a disease_term must record exactMatch/narrowMatch to it.
[group('QC')]
check-shared-disease-terms:
    uv run python scripts/check_shared_disease_terms.py

# Every disease_term shared by two or more disorder entries, with each member's
# recorded predicate and finding. Exit 0.
# Worklist: every shared disease_term group with each member's predicate (#10113).
[group('QC')]
list-shared-disease-terms:
    uv run python scripts/check_shared_disease_terms.py --report

# Only ever to REMOVE rows as the backlog is repaired -- never to admit a new
# collision.
# Regenerate the shared disease_term baseline (shrink only).
[group('QC')]
update-shared-disease-term-baseline:
    uv run python scripts/check_shared_disease_terms.py --update-baseline

# The complement of check-causal-targets: phenotypes that NO causal edge
# explains. That check finds edges whose target resolves to nothing; this finds
# phenotype nodes nothing points at, which is invisible to it -- an entry whose
# every edge resolves cleanly can still leave every one of its phenotypes as a
# disconnected island beside the pathophysiology layer. Reuses
# `dismech.qc_plugins.causal_inlink_coverage`, the metric behind the
# `phenotypes[].causal_inlink` compliance score, so the recipe and the score
# cannot disagree. This is the triage view of that metric, not a replacement for
# `just compliance-connectivity`, which stays the compliance view AND the gate
# (phenotype inlink + gene outlink, enforcing the corpus `min_compliance` floor)
# and has no per-entry ranking, tsv output, or attachment classes. The floor is
# corpus-level so no single entry trips it; this is the per-entry worklist, which
# is why it stays report-only and exit 0: connecting a phenotype is real curation
# (which mechanism produces which feature), so an edge added to clear a report is
# worse than no edge. The useful output is the
# per-entry triage --
# entries where NOTHING is connected, ranked by phenotypes stranded -- not the
# corpus percentage. --format tsv/json, --zero-only, --strict, --fail-under.
# See issue #11935.
#
# Phenotypes no causal edge explains: per-entry triage, exit 0.
[group('QC')]
list-disconnected-phenotypes *args="":
    uv run python scripts/check_disconnected_phenotypes.py {{args}}

# Report-only (exit 0): evidence is `recommended`, and each row needs its own
# judgement, so do not autofill. --with-frequency, --format list/tsv. #22288.
#
# Phenotype rows with no evidence: per-entry ranking, exit 0.
[group('QC')]
list-unevidenced-phenotypes *args="":
    uv run python scripts/check_unevidenced_phenotypes.py {{args}}

# The mirror of list-disconnected-phenotypes: mechanism nodes that explain no
# phenotype (DEAD_END), phenotype edges leaving the lesion itself rather than a
# mechanism (ROOT_ATTACHED), and one node carrying most of an entry's phenotype
# edges (HUB). All three are invisible to the connectivity metric, which counts
# a phenotype wired to the root as connected. Report-only, exit 0; --strict
# gates a selected finding, --format list/tsv/json, --finding to filter,
# --hub-share to move the threshold. Read the per-entry share rather than the
# corpus total: an entry with a long chain and few phenotype rows reports most
# of its nodes as dead ends by construction.
#
# Mechanism nodes that explain no phenotype: per-entry triage, exit 0.
[group('QC')]
list-unexplaining-mechanisms *args="":
    uv run python scripts/check_unexplaining_mechanisms.py {{args}}

# Causal edges to a phenotype whose only evidence is an annotation-table
# frequency row (`| HP:0002616 | Aortic root aneurysm | Very frequent (99-80%) |`).
# Such a row says a feature occurs and how often; it cannot support a causal
# step at all, and `DIRECT` claims direct causal influence at the current
# graph granularity on top of that.
# Nothing else sees it: the reference resolves, the snippet is exact, the term
# is valid. FREQUENCY_ONLY_DIRECT is the worklist. The edge-level half of
# issue #22248. Report-only, exit 0; --strict gates a selected finding.
#
# Causal edges evidenced only by a frequency row: exit 0.
[group('QC')]
list-frequency-only-edges *args="":
    uv run python scripts/check_frequency_only_edges.py {{args}}

# Infectious-disease entries against the granularity ladder (design decisions
# §3e, issue #10115): deterministic classes (missing/unbound agent, missing
# transmission, rung-0 anchor, double modelling, shared anchor, pathotype
# collapse, dangling `curated_in` pointer) and advisory ones (undecided lumps,
# unbound subtypes, no progression, lifecycle prompts). Report-only, exit 0;
# `--strict` gates the deterministic classes, `--scope all` runs the
# cross-entry classes KB-wide. See docs/quality-control.md.
[group('QC')]
check-granularity *args="":
    uv run python scripts/check_granularity.py {{args}}

# Derive each neoplasm entry's cell of origin from its own pathograph, and
# report where the derivation fails. There is no `cell_of_origin:` slot: a node
# carrying `genetic_context.variant_origin: SOMATIC` is where the transforming
# lesion happened, and that node's `cell_types` are the cell it happened in.
# Advisory -- most of the corpus is unmarked, so this reports rather than gates.
# The finding worth reading is MULTI_ORIGIN_CELL: more than one derived cell of
# origin is the lump/split signal (grouping vs. cell-of-origin subtypes vs. an
# unsettled origin). See docs/cancer-cell-of-origin.md.
[group('QC')]
check-cancer-origin *args="":
    uv run python scripts/check_cancer_origin.py {{args}}

# Full census: every neoplasm entry, the rule that identified its origin node,
# and the cell of origin derived from it. --format tsv/json for machine use.
[group('QC')]
list-cancer-origin *args="":
    uv run python scripts/check_cancer_origin.py --format list {{args}}

# Propose (and with --apply, write) the somatic-origin marking on neoplasm
# entries whose prose already states the lesion. Marks only nodes whose NAME
# says mutation/fusion/translocation/amplification/inactivation, never a pathway
# state, a germline variant, a microenvironment node, or an acquired-resistance
# node. --bind-single-cell also copies the entry's cell type onto the lesion node
# when the entry names exactly one. Re-validate the changed files afterwards.
[group('QC')]
backfill-cancer-origin *args="":
    uv run python scripts/backfill_cancer_origin.py {{args}}

# Require a stated reason for phenotypes bound to a COARSE HPO term: the 23
# organ-system roots (the PhenotypeCategoryEnum meanings, which also drive the
# browser's "Phenotype Systems" facet) plus the 33 hand-curated terms below them
# in CoarsePhenotypeTermEnum that still name a system, organ or body region.
# Such a term names a bucket, not a finding. Three legitimate reasons exist -- a
# pleiotropic spectrum, a source that says no more, a claim narrower than any HP
# term -- and the KB already carries all three as prose nothing can read; this
# makes them `coarse_binding_basis` instead, leaving the unexplained binding as
# the only thing that fails. NOT a specificity metric: no depth, no information
# content, nothing that would pressure a curator into a narrower term than the
# source supports. Ungated and whole-KB for the same reason as the lanes above.
[group('QC')]
check-coarse-phenotypes *files:
    uv run python scripts/check_coarse_phenotypes.py "$@"

# Census of coarse phenotype bindings: which terms, which files, which bases are
# already declared. Exit 0.
[group('QC')]
list-coarse-phenotypes *files:
    uv run python scripts/check_coarse_phenotypes.py --report "$@"

# Regenerate the grandfathered coarse-binding baseline. Only ever to REMOVE
# entries as curators decide a basis -- never to admit a new unexplained one.
[group('QC')]
update-coarse-phenotype-baseline:
    uv run python scripts/check_coarse_phenotypes.py --update-baseline

# Check computable-phenotype code lists (`CodeList` on a definition's criteria).
# Every code must carry its list's code_system prefix and syntax, and when the
# list names a cached `source_reference` (HDRUK:, PHEKB:) every code and its
# label must appear in that record. Offline; nothing else validates these codes,
# because `codes` is not bound to an ontology enum. See docs/computable-phenotypes.md.
[group('QC')]
check-codelists *files:
    uv run dismech check-codelists "$@"

# Partition disorder entries among N participants (or any labels) in balanced groups
# that are never split. Default criterion `omim-ps`: one group per OMIM
# phenotypic series plus every entry tied to it (by its own omimps_mappings or
# a grouping's); entries with no series are excluded and counted. Writes a TSV
# (person, group_id, group_label, entry_name, weight) and a summary to stderr.
#   just partition-entries --people tmp/people.txt --by omim-ps -o tmp/assignments.tsv
# `--by dismech-series` groups by dismech's own series instead (entries with
# >=2 subtypes, and groupings that cross-cut no other grouping); add
# `--series-dir DIR` for one series-name list per participant, and `--links`
# for a prefilled Claude Code on the web session link per series. See
# docs/partition-entries.md and the comprehensively-curate-phenotypic-series skill.
#   just partition-entries --people 26 --by dismech-series --series-dir tmp/series
# `--by omimps` makes each OMIM phenotypic series (cache/omimps/series_members.tsv)
# one unit, weighted by its OMIM member count, whether or not dismech models it.
#   just partition-entries --people 26 --by omimps --series-dir tmp/omimps --links
#   just partition-entries --people 26 --seed 7    # participant-1..participant-26
#   just partition-entries --people "team-a,team-b,team-c"
[group('Curation')]
partition-entries *args:
    uv run dismech partition-entries "$@"

# Print the context table for one dismech series: every OMIM member of its
# phenotypic series (OMIM id, title, causal genes, MONDO class) with the dismech
# entry or subtype row covering it, or "no dismech entry yet", then the dismech
# entries matching no OMIM member. Offline; reads cache/omimps/series_members.tsv.
# The comprehensively-curate-phenotypic-series skill runs this first. Also takes
# an OMIMPS id or OMIM series label, reporting which entries model that series.
#   just series-context "Bardet-Biedl Syndrome"
#   just series-context OMIMPS:209900
[group('Curation')]
series-context name:
    uv run dismech series-context "$1"

# Rebuild cache/omimps/series_members.tsv (OMIM phenotypic-series membership,
# titles and causal genes) from Mondo's OMIM ingest and the Mondo build. Needs
# both local builds: `just fetch-ontology-dbs omim mondo`. Commit the result.
[group('Curation')]
build-omimps-series-members *args:
    uv run dismech build-omimps-series-members "$@"

# Print a `definitions:` fragment for HDR UK Phenotype Library phenotype(s) and
# cache their HDRUK: reference records. Needs network.
#   just hdruk-definition PH304 PH3021
[group('Research')]
hdruk-definition +ids:
    uv run dismech hdruk-definition "$@"

# Check ontology labels on terms nested inside `qualifiers` (#10197).
# `linkml-term-validator` validates slots bound to ontology-backed dynamic enums;
# `Qualifier.predicate`/`value` are plain Descriptors with no such binding, so
# every term under `qualifiers` is invisible to it -- a fabricated label there
# passes `just validate-terms` outright. Offline, cache-first.
[group('QC')]
check-qualifier-terms *files:
    uv run python scripts/check_qualifier_terms.py "$@"

# Census of qualifier-term coverage, including what nothing can validate yet.
[group('QC')]
list-qualifier-terms *files:
    uv run python scripts/check_qualifier_terms.py --report "$@"

# Also resolve the uncached qualifier CURIEs against OAK. Needs network; run
# when auditing, not in CI.
[group('QC')]
check-qualifier-terms-online *files:
    uv run python scripts/check_qualifier_terms.py --resolve "$@"

# #10179. unsourced / backfill / other_disease / unplaced / overstated / uncached are
# reported; exit 1 only when a recorded ClinGen tier contradicts its CGGV: record.
# Compare Genetic.gene_disease_validity with the ClinGen CGGV: assertions it cites.
[group('QC')]
check-gene-validity *files:
    uv run python scripts/check_gene_validity.py "$@"

# Census of the same, exit 0. `--format tsv --kind backfill` is the worklist.
[group('QC')]
list-gene-validity *args:
    uv run python scripts/check_gene_validity.py --report "$@"

# Report gene bindings whose HGNC label is not the gene the entry names (#10948).
# `validate-terms` checks a `term.id`/`term.label` pair against the ontology and
# against nothing else, so a self-consistent binding to the WRONG gene passes --
# `hgnc:20856` labelled `THAP1` under an entry whose `name` and `preferred_term`
# both say `THAP11` validates clean. This compares the resolved label with that
# free text. Offline, cache-first, and REPORT-ONLY: it exits 0 even with findings
# and is deliberately not in `just qc` while its real rate is being established.
# Pass `--strict` to exit 1 on the confident class only.
[group('QC')]
list-gene-term-mismatches *files:
    uv run python scripts/check_gene_term_identity.py "$@"

# Also ask HGNC about the rows the cache cannot settle. Note this covers MORE
# than `check-qualifier-terms --resolve`, whose `--resolve` means the uncached
# CURIEs only: here it does those AND the advisory rows, which offline cannot be
# told apart -- a previous/alias symbol the OBO build lags on (#10102) is benign
# and is reclassified, while a symbol resolving to a DIFFERENT gene is promoted
# to the confident class. Needs network; run when auditing, not in CI.
[group('QC')]
list-gene-term-mismatches-online *files:
    uv run python scripts/check_gene_term_identity.py --resolve "$@"

# Report ClinGen gene-disease validity rows whose gene is not the causal gene
# MONDO records for the row's disease class (#12941). The worked case pairs
# COQ6 with MONDO:0014754, which MONDO defines by COQ7: a quotable CGGV: row
# that passes every gate. Reads MONDO's RO:0004003 axioms from OLS, cached in
# the gitignored tmp/clingen_mondo_genes.json, so this offline recipe has no
# opinion until the -online one has run once. Disputed/Refuted rows are
# counted separately (ClinGen often curates a gene AGAINST another gene's
# disease on purpose). REPORT-ONLY: exits 0; `--strict` exits 1 on mismatches.
[group('QC')]
list-clingen-mondo-gene-mismatches *args:
    uv run python scripts/list_clingen_mondo_gene_mismatches.py "$@"

# Same, fetching every MONDO class not yet cached from OLS (~2,000 classes,
# a few minutes on a cold cache). Needs network; not for CI.
[group('QC')]
list-clingen-mondo-gene-mismatches-online *args:
    uv run python scripts/list_clingen_mondo_gene_mismatches.py --resolve "$@"

# Adjudicate free-text claims that a *cited source* is defective (#9226) --
# "the cached abstract is truncated", "that record has no abstract", "the
# abstract does not mention X". Every other gate here checks a SNIPPET against
# the cache; nothing checked PROSE, so a false claim of this shape validated
# cleanly indefinitely (it survived two fix rounds across three sites on #9207,
# and four sites in Tetralogy_of_Fallot.yaml before that).
#
# Report-only by design, and it ADJUDICATES rather than pattern-matches: claims
# of this shape are usually true and load-bearing, so a keyword gate would push
# curators to delete accurate provenance to get a build green. A claim the cache
# agrees with is CONFIRMED, a correction note narrating an old false claim is
# NARRATED, and only a claim the cache demonstrably disagrees with is reported.
# Offline, no OAK, no network (~19s over kb/).
[group('QC')]
check-source-defect-claims *files:
    uv run python scripts/check_source_defect_claims.py "$@"

# Every source-defect claim with its verdict, including the confirmed and
# narrated ones the gate stays quiet about (triage view).
[group('QC')]
list-source-defect-claims *files:
    uv run python scripts/check_source_defect_claims.py --all "$@"

# The snippet half of #9226: a quote cut inside a word IS a substring of the
# cached text, so it verifies -- which is exactly what hid the four mid-word
# snippets on #9207 until a reviewer read the cache. Advisory sibling of
# `count-verified-snippets`; strict matches only (a relaxed match strips all
# spaces, so every one is flanked by word characters by construction).
# Advisory, like `count-verified-snippets`: it exits 0 whatever it finds, so it
# reports the backlog rather than gating on it. In `just qc` (~2m over kb/) so
# the 126-snippet backlog stays visible and does not quietly grow; NOT in CI,
# where a 2-minute step that can never fail would be pure cost.
[group('QC')]
check-snippet-boundaries *files:
    uv run python -m dismech.reference_snippet_audit --schema {{schema_path}} \
        --config {{ref_validator_config}} --check-boundaries \
        {{ if files == "" { "kb/disorders/*.yaml kb/modules/*.yaml kb/module_collections/*.yaml kb/comorbidities/*.yaml" } else { files } }}

# A '>-' scalar line ending in 'relapsing-' folds to 'relapsing- remitting',
# silently breaking the compound. The baseline that grandfathered the
# pre-existing backlog was removed once #11760 had repaired it (#12372), so
# there is no way to grandfather a finding and every one fails.
# Gate YAML folded-scalar compound-word splits in kb/ and src/
[group('QC')]
check-folded-hyphens:
    uv run python scripts/check_folded_hyphens.py

# An evidence item inserted inside a '>-' notes scalar parses as prose, so the
# entry validates and count-verified-snippets silently leaves it out (#11230).
# Flags a string value containing a line that opens with a KB key such as
# '- reference:' or 'snippet:'. No baseline: every finding fails.
# Gate YAML structure swallowed into string values in kb/ and src/
[group('QC')]
check-folded-yaml *args:
    uv run python scripts/check_folded_yaml.py {{args}}

# Guard against NEW degenerate evidence snippets in kb/ -- bare terms too short
# to carry a claim (e.g. snippet: 'Strabismus'), which support nothing and are
# usually lifted from a table that never survives text extraction (#7450).
# Pipe-delimited structured-source rows are exempt; the pre-existing backlog is
# grandfathered against origin/main (like CI), so this fails only on new ones.
# resolve_baseline() falls back to the committed baseline if origin/main is not
# present locally, so `just qc` and CI agree.
[group('QC')]
check-snippet-length:
    uv run python scripts/check_snippet_length.py --against-ref origin/main

# List every short snippet, baselined or not (triage view).
[group('QC')]
list-short-snippets:
    uv run python scripts/check_snippet_length.py --all

# Regenerate the short-snippet baseline after intentionally changing the set
# (e.g. fixing backlog entries). Review the diff before committing.
[group('QC')]
update-snippet-length-baseline:
    uv run python scripts/check_snippet_length.py --update-baseline

# Guard against evidence-free `environmental:` exposures in kb/ --
# an entry with no `evidence:` block is an uncited causation claim that
# `just validate`/`validate-terms`/`count-verified-snippets` cannot see, since
# `evidence` is optional on the class (#8296).
# The #8296 backlog was worked to zero, so this is a hard gate rather than a
# ratchet: an exposure that genuinely cannot be cited carries a `review_notes:`
# waiver instead (see `just list-environmental-evidence-waivers`).
[group('QC')]
check-environmental-evidence:
    uv run python scripts/check_environmental_evidence.py

# List every evidence-free `environmental:` exposure (triage view). Waived
# entries are excluded; see `list-environmental-evidence-waivers`.
[group('QC')]
list-environmental-evidence-gaps:
    uv run python scripts/check_environmental_evidence.py --all

# List exposures dispositioned by a `review_notes:` waiver -- a recorded failed
# search rather than an unexamined gap. These are excluded from the gap list
# above, so this is how they stay visible (#8296).
[group('QC')]
list-environmental-evidence-waivers:
    uv run python scripts/check_environmental_evidence.py --waivers

# Guard against evidence snippets that merely quote the cited paper's title,
# which records that a question was examined rather than what was found (#8374).
# Grandfathered against origin/main the same way the length check is.
[group('QC')]
check-title-snippets:
    uv run python scripts/check_title_snippets.py --against-ref origin/main

# List every title-quoting snippet, baselined or not (triage view).
[group('QC')]
list-title-snippets:
    uv run python scripts/check_title_snippets.py --all

# Regenerate the title-snippet baseline after intentionally changing the set.
# Review the diff before committing.
[group('QC')]
update-title-snippet-baseline:
    uv run python scripts/check_title_snippets.py --update-baseline

# PARTIAL and WRONG_STATEMENT left the enum in #7439 and #10003 migrated the
# values, but not the explanations written to justify them (#12805).
# Grandfathered against origin/main; the committed baseline only ever shrinks.
# Fail on new prose arguing for a retired `supports` grade.
[group('QC')]
check-retired-support-prose:
    uv run python scripts/check_retired_support_prose.py --against-ref origin/main

# List every mention of a retired `supports` grade, baselined or not (worklist).
[group('QC')]
list-retired-support-prose:
    uv run python scripts/check_retired_support_prose.py --all

# Shrink the retired-grade prose baseline after fixing backlog entries (never grows).
[group('QC')]
update-retired-support-prose-baseline:
    uv run python scripts/check_retired_support_prose.py --update-baseline

# Guard against one quoted sentence carrying two different `evidence_source`
# values in the same file -- `evidence_source` describes the cited publication,
# not the block the quote was pasted into, so a file that says both is
# self-contradicting (#8184). Also compares the same sentence across files and
# fails on HUMAN_CLINICAL against IN_VITRO/MODEL_ORGANISM/COMPUTATIONAL (#11221).
# Grandfathered against origin/main like the length and title checks.
# Pass kb/ paths to report only on the files you touched; the whole corpus is
# still indexed, because a cross-file pair's other side can be any entry.
[group('QC')]
check-snippet-grading *args="":
    uv run python scripts/check_snippet_grading.py --against-ref origin/main {{ args }}

# List every snippet-grading divergence, baselined or not (triage view).
# `--fields all` adds the `supports` divergences, which are NOT gated -- see the
# script docstring for why (they are overwhelmingly correct curation).
# `--cross-file` lists the same sentence graded differently in two files,
# including the report-only pairs involving OTHER (pending #10273).
[group('QC')]
list-snippet-grading *args="":
    uv run python scripts/check_snippet_grading.py --all {{ args }}

# Regenerate both snippet-grading baselines (per-file and cross-file) after
# intentionally changing the set (e.g. reconciling backlog divergences). Review
# the diff before committing.
[group('QC')]
update-snippet-grading-baseline:
    uv run python scripts/check_snippet_grading.py --update-baseline

# REPORT-ONLY -- no baseline, no gate, and never an autofill; each item is
# decided by reading the sentence. Three tiers: A, deterministic, from NLM
# structured-abstract section labels; B, the MeSH animal-without-Humans
# heuristic, which covers a narrow slice and is a lower bound rather than a
# measure of the problem; C, a recorded `quote_role` that contradicts tier A.
# Pass `--format tsv` for detail, `--tier A` to narrow, or file paths to scan
# only those.
# Worklist for `quote_role`: evidence items whose snippet may not be the cited paper's own finding (#10262).
[group('QC')]
list-background-citations *args="":
    uv run python scripts/check_background_citations.py {{args}}

# Guard against reference titles that name a paper other than the one cited --
# a correct PMID with a verified snippet and an invented `reference_title`,
# which every other gate is structurally blind to because each checks a
# different field (#9138). Compared against the `title:` already in that
# reference's cache frontmatter, so it is offline and needs no network.
# Grandfathered against origin/main the same way the snippet ratchets are.
[group('QC')]
check-reference-titles:
    uv run python scripts/check_reference_titles.py --against-ref origin/main

# List every mismatching reference title, baselined or not (triage view).
[group('QC')]
list-reference-title-mismatches:
    uv run python scripts/check_reference_titles.py --all

# Fail on any evidence item with no `reference_title` (presence; the recipe
# above checks correctness). Holds the backlog at zero ahead of making the slot
# `required` in the schema, so open curation PRs are told now rather than all
# going red when that change merges. No baseline. Fill gaps from the cache with
# `uv run python scripts/backfill_reference_titles.py <file>`. ~30s, offline.
#   just check-reference-titles-present
#   just check-reference-titles-present kb/disorders/Asthma.yaml --details
[group('QC')]
check-reference-titles-present *args:
    uv run python scripts/find_missing_reference_titles.py {{args}}

# Regenerate the reference-title baseline after intentionally changing the set
# (e.g. fixing backlog entries). Review the diff before committing.
[group('QC')]
update-reference-title-baseline:
    uv run python scripts/check_reference_titles.py --update-baseline
# Guard against evidence items with an empty/whitespace-only `snippet`, which
# pass `linkml-reference-validator`/`count-verified-snippets` vacuously
# (#8550). `supports: NO_EVIDENCE` items are exempt (checked, not relevant --
# no baseline needed today, since the repo-wide backlog is zero).
[group('QC')]
check-empty-snippets:
    uv run python scripts/check_empty_snippets.py

# The snippet validator deletes `+` and `−`, so a quoted table row with its
# patient values flipped verifies. This re-compares table-row snippets with
# sign-only cells kept (#16120). Offline, ~20s, no baseline: the KB was clean
# when it landed. Takes KB paths; with none it scans all of kb/.
# Fail a quoted table row whose +/− cells differ from the cited source
[group('QC')]
check-table-sign-cells *ARGS:
    uv run python scripts/check_table_sign_cells.py {{ARGS}}

# List every empty snippet, including NO_EVIDENCE-exempt ones (triage view).
[group('QC')]
list-empty-snippets:
    uv run python scripts/check_empty_snippets.py --all

# Warning: First run may take a while if references are not already cached.
#
# Validate ALL KB entries' evidence snippets against the papers they cite (whole-KB `validate-kb-references`)
[group('QC')]
validate-kb-references-all:
    #!/usr/bin/env bash
    set -e
    if command -v rg >/dev/null 2>&1; then
        mapfile -t files < <(rg --files -g '*.yaml' -g '!*.history.yaml' --no-ignore {{kb_dir}} | sort)
    else
        mapfile -t files < <(find {{kb_dir}} -maxdepth 1 -type f -name '*.yaml' ! -name '*.history.yaml' | sort)
    fi
    if [ ${#files[@]} -eq 0 ]; then
        echo "No disorder YAML files found in {{kb_dir}} (after excluding *.history.yaml)."
        exit 1
    fi
    just fix-references-cache "${files[@]}"
    echo "Validating references in ${#files[@]} disorder files (batched)..."
    {{ref_validator}} validate data "${files[@]}" --schema {{schema_path}} --target-class Disease --config {{ref_validator_config}}

# The nightly half of the PR gate's snippet check: same validator, same options,
# every disorder, module, comorbidity, grouping and module collection, without
# the schema and term phases. Report-only (exit 0 on findings; `--strict` exits
# 1), but exits 2 if any file went unchecked. About 13 minutes for the whole KB;
# pass files to check a few. Unlike `validate-kb-references-all` it does not use
# full text the gate would not, so its findings are the gate's findings (#13958).
#
# Report every KB quote the PR gate would reject today, including in unchanged files
[group('QC')]
sweep-kb-references *args:
    uv run python scripts/sweep_reference_validation.py "$@"

# Former name of `validate-kb-references-all` (#8841).
alias validate-references-all := validate-kb-references-all

# Fix YAML quoting issues in references cache (workaround for upstream bug).
# With data-file arguments, only normalize caches cited by those files. Omit
# arguments only for an explicit whole-cache maintenance pass (issues #7844,
# #8203). The quoting predicate is intentionally a no-op on valid bare CURIEs.
# Line-end whitespace is trimmed only on cache files git does not track yet
# (fresh fetches); a committed record is never rewritten for whitespace, so the
# validate recipes that run this first leave tracked caches alone (#9963).
[group('QC')]
fix-references-cache *files:
    #!/usr/bin/env bash
    set -e
    uv run python -m dismech.reference_cache_quote references_cache "$@"

# Warm the reference cache's full-text-attempt state (stops repeated PDF
# re-downloads during `just validate`). Idempotent + resumable: only touches
# records that still lack `full_text_attempted`, so a bounded LIMIT drains the
# backlog incrementally and steady-state runs only warm newly-added references.
# LIMIT defaults to 0 (no cap); pass a number for a bounded/periodic sweep.
warm-reference-cache limit="0":
    uv run python scripts/warm_reference_cache.py --config {{ref_validator_config}} --limit {{limit}}

# Preview which reference-cache records the warm sweep would process, no network.
warm-reference-cache-preview limit="0":
    uv run python scripts/warm_reference_cache.py --config {{ref_validator_config}} --limit {{limit}} --dry-run

# Run browser search tests (JavaScript, uses Node.js + MiniSearch)
[group('QC')]
test-search:
    node --test tests/js/*.test.mjs

# Run dismech-curator browser-extension tests (pure Node, no dependencies)
[group('QC')]
test-extension:
    node extension/test/run.mjs

# Run pytest tests (with verbose output)
[group('QC')]
pytest-all:
    uv run pytest tests/ -v

# Run a quick validation test
[group('QC')]
quick-test:
    uv run pytest tests/test_data.py -v -k "test_schema_validity or test_disorder_count"

# List all disorders in the KB
[group('KB')]
list-disorders:
    @for f in {{kb_dir}}/*.yaml; do basename "$f" .yaml; done | sort

# List mechanism modules with their node chains (the conformance targets).
# This is the canonical way to discover what modules exist — CLAUDE.md
# deliberately does NOT carry a hand-maintained module list.
# Pass a substring to filter: `just list-modules inflamm`
[group('KB')]
list-modules filter="":
    #!/usr/bin/env -S uv run python
    import pathlib, textwrap, yaml
    filt = {{ quote(filter) }}.lower()
    # A filter is a targeted lookup, so it prints description AND notes in full:
    # since the module registry left CLAUDE.md, those two fields are the only
    # place a module's scope, sibling complementarity, drug-target pattern, key
    # conformance target and curation guardrails live, and truncating them
    # defeats the convention `create-module` now imposes on module authors.
    # The unfiltered census stays clipped so ~130 modules remain scannable.
    def emit(label, text, clip):
        if not text:
            return
        kw = dict(max_lines=4, placeholder=" …") if clip else {}
        print(textwrap.fill(text, 96, initial_indent=label, subsequent_indent="  ", **kw))
    matched = 0
    for path in sorted(pathlib.Path("kb/modules").glob("*.yaml")):
        doc = yaml.safe_load(path.read_text()) or {}
        nodes = [n.get("name", "?") for n in (doc.get("pathophysiology") or [])]
        desc = " ".join((doc.get("description") or "").split())
        notes = " ".join((doc.get("notes") or "").split())
        cats = doc.get("module_categories") or []
        # Categories join the filter haystack so `just list-modules toxicology`
        # answers "which modules would a toxicologist care about?" from the
        # console, the same question the index-page pills answer in the browser.
        hay = f"{path.stem} {desc} {notes} {' '.join(nodes)} {' '.join(cats)}".lower()
        if filt and filt not in hay:
            continue
        matched += 1
        print(f"\n{path.stem}")
        if cats:
            print("  categories: " + ", ".join(cats))
        emit("  ", desc, clip=not filt)
        if filt:
            emit("  notes: ", notes, clip=False)
        for node in nodes:
            print(f"    - {path.stem}#{node}")
    if not filt:
        print(f"\n{matched} modules (descriptions clipped; pass a filter for the "
              f"full description and notes, e.g. `just list-modules inflamm`)")
    elif not matched:
        print(f"no module matches {filt!r}")

# Count disorders
[group('KB')]
count-disorders:
    @echo -n "Number of disorders: "
    @ls -1 {{kb_dir}}/*.yaml 2>/dev/null | wc -l

# Run ai-blame annotation on all disorder YAML files
[group('AI')]
ai-blame-annotate-all:
    #!/usr/bin/env bash
    set +e
    failures=0
    for f in {{kb_dir}}/*.yaml; do
        echo "Annotating: $f"
        if ! uvx ai-blame annotate "$f"; then
            echo "  ! Failed: $f"
            failures=$((failures + 1))
        fi
    done
    if [ "$failures" -gt 0 ]; then
        echo "Completed with $failures failures (ignored)."
    else
        echo "Completed without errors."
    fi

# Lint Python with the pinned ruff -- the same command CI runs (#9964)
[group('QC')]
lint-python *args:
    uv run ruff check . {{args}}

# Lint the schema
[group('QC')]
lint-schema:
    uv run linkml-lint {{schema_path}}

# Generate JSON Schema from LinkML
[group('Schema')]
gen-jsonschema:
    uv run gen-json-schema {{schema_path}} > project/jsonschema/dismech.json

# Generate documentation for the schema
[group('Schema')]
schema-doc:
    uv run gen-doc -d docs/schema {{schema_path}}

# Generate browser data.js from knowledge base
[group('Browser')]
gen-browser-data:
    uv run python -c "from pathlib import Path; from dismech.export import BrowserExporter; files=[p for p in sorted(Path('kb/disorders').glob('*.yaml')) if not p.name.endswith('.history.yaml')]; BrowserExporter().export_to_js(files, Path('app/data.js'))"

# Verify every page_url in app/data.js points at a rendered page (no dead links).
# data.js is always rebuilt from the whole KB while pages may build incrementally,
# so the two can drift apart — this is the gate that catches it (see PR #7903).
[group('Browser')]
check-browser-links:
    uv run python scripts/check_browser_data_links.py

# Same gate for the computational-models index, which generate-pages builds and
# commits alongside app/data.js. Kept as a recipe so a curator can reproduce the
# CI failure with the command CI ran.
[group('Browser')]
check-models-links:
    uv run python scripts/check_browser_data_links.py --data app/models/data.js

# Generate discussions browser data.js from disorder + module discussions
[group('Browser')]
gen-discussions-data:
    uv run python -m dismech.export.discussions_export

# Generate computational-models browser data.js from disorder + module models
[group('Browser')]
gen-models-data:
    uv run python -m dismech.export.models_export

# Generate the mechanism browser's data.js: modules, module nodes and every
# disease pathophysiology node, with the models linked to each (#21191)
[group('Browser')]
gen-mechanisms-data *args:
    uv run python -m dismech.export.mechanisms_export {{args}}

# Same dead-link gate for the mechanism browser's index
[group('Browser')]
check-mechanisms-links:
    uv run python scripts/check_browser_data_links.py --data app/mechanisms/data.js

# Rewrite cache/pathograph_stats.json (KB-wide mean pathograph edge count) read by render
[group('Browser')]
gen-pathograph-stats *args:
    uv run python -m dismech.pathograph_stats {{args}}

# Generate Mondo-keyed pathograph JSON artifact (for runtime embedding, e.g. Monarch pages)
[group('Browser')]
gen-pathographs:
    uv run python -m dismech.export.pathograph_export -i kb/disorders -o pathographs

# Serve the browser app locally
[group('Browser')]
serve-browser: gen-browser-data gen-discussions-data gen-models-data gen-mechanisms-data
    @echo "Starting local server at http://localhost:8000/app/"
    uv run python -m http.server 8000

# Deploy browser (generate data and open)
[group('Browser')]
deploy-browser: gen-browser-data
    @echo "Browser app ready at app/index.html"
    @echo "Data generated with $(find {{kb_dir}} -maxdepth 1 -type f -name '*.yaml' ! -name '*.history.yaml' | wc -l | tr -d ' ') disorders"

# Generate individual HTML pages for all disorders, comorbidities, and modules
# (Grouping pages are intentionally excluded — they re-parse every disorder and
# are generated by their own, less-frequent workflow. Run `just gen-grouping-pages`
# explicitly, or `just gen-all` to include them locally.)
# Being a FULL build, this also prunes pages left behind by renamed/deleted
# entries (issue #7426); the incremental recipes below never prune.
[group('Pages')]
gen-pages:
    uv run python -m dismech.render --all
    @echo "Generated $(ls -1 pages/disorders/*.html 2>/dev/null | wc -l | tr -d ' ') disorder pages, $(ls -1 pages/comorbidities/*.html 2>/dev/null | wc -l | tr -d ' ') comorbidity pages, and $(ls -1 pages/modules/*.html 2>/dev/null | wc -l | tr -d ' ') module pages"

# Incremental page build (issue #5507): render only the given changed
# kb/disorders/*.yaml pages, plus the always-regenerated disorder-dependent
# aggregate/index pages (comorbidities, modules, classification pages). The
# expensive research pass runs only if a research report is among the args. Use
# ONLY when no global input (template, render.py, schema, styles) changed — those
# need a full `just gen-pages`. The generate-pages workflow's classifier decides.
[group('Pages')]
gen-pages-changed *files:
    uv run python -m dismech.render --changed {{files}}

# Incremental page build reading the changed paths from a newline-delimited file
# (robust to any characters in filenames). Used by the generate-pages workflow.
[group('Pages')]
gen-pages-changed-from file:
    uv run python -m dismech.render --changed-from {{file}}

# Generate a single disorder page
[group('Pages')]
gen-page file:
    uv run python -m dismech.render {{file}}

# Generate all shared module pages
[group('Pages')]
gen-module-pages:
    uv run python -m dismech.render --module {{modules_dir}}
    @echo "Generated $(ls -1 pages/modules/*.html 2>/dev/null | wc -l | tr -d ' ') module pages"
    @echo "Generated $(ls -1 pages/module-collections/*.html 2>/dev/null | wc -l | tr -d ' ') module collection pages"

# gen-pages also writes these; this is the fast path when only a model changed (#13123).
# Generate one page per models/<model_id>/ folder, plus pages/models/index.html
[group('Pages')]
gen-model-pages:
    uv run python -m dismech.model_pages

# Generate a single disease grouping page
[group('Pages')]
gen-grouping-page file:
    uv run python -m dismech.render --grouping {{file}}

# Generate all disease grouping pages
[group('Pages')]
gen-grouping-pages:
    uv run python -m dismech.render --grouping {{groupings_dir}}
    @echo "Generated $(ls -1 pages/groupings/*.html 2>/dev/null | wc -l | tr -d ' ') grouping pages"

# Generate deep-research index page plus a standalone page per report
[group('Pages')]
gen-research-index:
    uv run python -m dismech.render --research
    @echo "Generated pages/research/index.html and $(ls -1 pages/research/*.html 2>/dev/null | grep -v '/index.html$' | wc -l | tr -d ' ') per-report pages"

# Regenerate the deep-research provider table in details/index.html from the registry
[group('Pages')]
gen-provider-docs:
    uv run python -m dismech.render --provider-docs

# Generate a single comorbidity page
[group('Pages')]
gen-comorbidity-page file:
    uv run python -m dismech.render --comorbidity {{file}}

# Generate all comorbidity pages
[group('Pages')]
gen-comorbidity-pages:
    uv run python -m dismech.render --comorbidity {{comorbidity_dir}}

# Generate a single curation-project page
[group('Pages')]
gen-project-page file:
    uv run python -m dismech.render --project {{file}}

# A page per gene named by 2+ disorders (or with a curated summary), plus the
# index; re-verifies curated summaries. See docs/gene-pages.md.
# Generate pages/genes/ (gene pages and gene index)
[group('Pages')]
gen-gene-pages *ARGS:
    uv run python -m dismech.genes render {{ARGS}}

# --repin accepts a new upstream release and rewrites the manifest.
# Fetch the pinned HGNC file and ai-gene-review commit into data/
[group('Genes')]
genes-ingest-refresh *ARGS:
    uv run python -m dismech.genes ingest-refresh {{ARGS}}

# Rewrite kb/genes/ingest/*.tsv for every gene the KB names or curates (never hand-edit)
[group('Genes')]
genes-ingest-build:
    uv run python -m dismech.genes ingest-build

# Report-only by default; --strict exits 1 on a stale or refused summary.
# Re-run every provedown claim in kb/genes/curated/*.md against the KB
[group('Genes')]
genes-verify *ARGS:
    uv run python -m dismech.genes verify {{ARGS}}

# Report-only: a lead per pair, never a defect (a Disputed tier argues against typing).
# Entries ClinGen classifies a gene for whose own genetic record does not type it
[group('Genes')]
genes-clingen-gaps *ARGS:
    uv run python -m dismech.genes clingen-gaps {{ARGS}}

# What the KB says about a gene, e.g. `just gene-slice hgnc:9588 --format tsv`
[group('Genes')]
gene-slice *ARGS:
    uv run python -m dismech.genes slice {{ARGS}}

# Generate all curation-project pages plus the project index
[group('Pages')]
gen-project-pages:
    uv run python -m dismech.render --project projects
    @echo "Generated $(ls -1 pages/projects/*.html 2>/dev/null | wc -l | tr -d ' ') project pages"

# Generate the NIH funding-topic coverage summary page (pages/nih-topics/index.html)
[group('Pages')]
gen-nih-topics-page:
    uv run python scripts/gen_nih_topics_summary.py

# Generate static schema docs site via MkDocs (served at /elements/)
#
# SOURCE_DATE_EPOCH pins the build clock (reproducible-builds.org). Without it
# MkDocs stamps every page's `update_date` with *today*, which lands in
# elements/sitemap.xml as ~2,950 <lastmod> lines, so every regeneration on a
# new day rewrites the whole sitemap (3013 insertions / 3013 deletions) in the
# generate-pages PR that commits elements/, even when nothing else changed.
#
# The value is an arbitrary fixed constant, not a real modification time. That
# loses nothing: MkDocs stamps every page with the *build* date, so `lastmod`
# never carried per-page modification info to begin with — it was uniformly
# wrong, and is now uniformly stable. Do not change it to something that varies
# (git commit time, `date`), or that churn comes back.
[group('Pages')]
gen-schema-docs:
    just gen-doc
    # Normalize LinkML-generated mermaid cardinalities (e.g., "* _recommended_")
    # that break Mermaid v11 parsing in class diagrams.
    uv run python scripts/fix_schema_mermaid.py
    SOURCE_DATE_EPOCH=1735689600 uv run mkdocs build --clean
    @echo "Generated schema docs in elements/"

# Generate all pages and browser data
[group('Pages')]
gen-all: gen-browser-data gen-pathographs gen-discussions-data gen-models-data gen-mechanisms-data gen-pages gen-grouping-pages gen-project-pages gen-nih-topics-page gen-schema-docs
    @echo "Generated browser data, pathographs, disorder/comorbidity/grouping/project pages, and schema docs"

# ============== KGX Export ==============

# Generate derived disease-to-ontology context score tables
[group('Export')]
export-context-scores output_dir="output/context_scores":
    mkdir -p {{output_dir}}
    uv run dismech-context-scores -i {{kb_dir}} -o {{output_dir}}

# Generate KGX edges from disorder knowledge base.
# Emits three files: kgx_export_nodes.jsonl, kgx_export_edges.jsonl, and the
# SEPIO evidence sidecar kgx_export_sepio.jsonl (joins to the edges on `id`).
# See docs/sepio-export.md.
[group('Export')]
export-kgx:
    mkdir -p output/kgx
    uv run koza transform src/dismech/export/kgx_export.py -o output/kgx -f jsonl kb/disorders/*.yaml

# Maximal KGX export: the whole KB (disorders, modules, comorbidities,
# groupings) as one graph with entry-local pathograph nodes promoted to
# first-class KG nodes (dismech:<stem>#<node> ids). Experimental; see the
# module docstring for the koza join / report follow-on commands.
[group('Export')]
export-kgx-maximal out_dir="output/maximal_kgx":
    uv run python -m dismech.export.maximal_kgx_export -o {{out_dir}}

# The archives .github/workflows/release-assets.yaml attaches to each release
# (kb.zip, pathographs.zip, pathographs_cx2.zip, dismech_models_omex.zip and
# release_manifest.json), built locally into `out_dir`. About three minutes.
# Build the non-KGX release archives locally.
[group('Export')]
release-assets out_dir="dist":
    uv run python -m dismech.export.release_assets kb-zip -o {{out_dir}}/kb.zip
    uv run python -m dismech.export.release_assets pathographs -o {{out_dir}}/pathographs.zip
    uv run python -m dismech.export.release_assets cx2 -o {{out_dir}}/pathographs_cx2.zip
    uv run python -m dismech.export.release_assets omex -o {{out_dir}}/dismech_models_omex.zip
    uv run python -m dismech.export.release_assets manifest --assets-dir {{out_dir}} -o {{out_dir}}/release_manifest.json

# Project disorder YAMLs to a MONDO-anchored, HPOA-extended TSV plus a disease-disease comorbidity sidecar.
# MONDO-bound subtypes get their own rows: unscoped phenotypes are inherited down to
# them (marked in the `inherited_from` column). Pass --no-subtypes for parents only.
[group('Export')]
export-hpoa *args:
    uv run python -m dismech.export.hpoa_export --kb-dir kb/disorders --out-dir output/hpoa {{args}}

# OMIM-keyed variant of `export-hpoa`, joinable against the HPO release: rows are rekeyed
# through MONDO's SSSOM exactMatch set (downloaded once into output/hpoa; delete it to
# refresh). Writes output/hpoa/phenotype.dismech.omim.hpoa and omim_unmapped.tsv, which
# lists the diseases withheld for having no single exact OMIM match.
[group('Export')]
export-hpoa-omim *args:
    mkdir -p output/hpoa
    test -s output/hpoa/mondo.sssom.tsv || curl --fail -sSL -o output/hpoa/mondo.sssom.tsv http://purl.obolibrary.org/obo/mondo/mappings/mondo.sssom.tsv
    uv run python -m dismech.export.hpoa_export --kb-dir kb/disorders --out-dir output/hpoa --key omim --sssom output/hpoa/mondo.sssom.tsv {{args}}

# Runs `export-hpoa` first (the script reads its output), then downloads the release,
# hp.obo, mondo.obo and MONDO's SSSOM set into `dir` (cached; delete a file to refresh
# it -- `curl --fail` so an HTTP error aborts instead of caching an error page), and
# writes the generated report sections to stdout and the per-disease worklist to
# `dir`/per-disease.tsv. The committed report carries hand-written sections too, so
# merge rather than overwrite it.
# NOTE: the export now includes MONDO-bound subtypes with rows inherited from their
# parent (non-empty `inherited_from`), which the comparison scores like any other
# dismech annotation, so the committed report's figures change on regeneration.
# Compare the HPOA export against the HPO project's phenotype.hpoa release.
[group('Export')]
compare-hpoa-release dir="output/hpoa-compare": export-hpoa
    mkdir -p {{dir}}
    test -s {{dir}}/phenotype.hpoa || curl --fail -sSL -o {{dir}}/phenotype.hpoa https://github.com/obophenotype/human-phenotype-ontology/releases/latest/download/phenotype.hpoa
    test -s {{dir}}/hp.obo || curl --fail -sSL -o {{dir}}/hp.obo https://github.com/obophenotype/human-phenotype-ontology/releases/latest/download/hp.obo
    test -s {{dir}}/mondo.sssom.tsv || curl --fail -sSL -o {{dir}}/mondo.sssom.tsv http://purl.obolibrary.org/obo/mondo/mappings/mondo.sssom.tsv
    test -s {{dir}}/mondo.obo || curl --fail -sSL -o {{dir}}/mondo.obo http://purl.obolibrary.org/obo/mondo.obo
    uv run python scripts/hpoa_release_compare.py \
        --hpo {{dir}}/phenotype.hpoa --sssom {{dir}}/mondo.sssom.tsv \
        --hp-obo {{dir}}/hp.obo --mondo-obo {{dir}}/mondo.obo --out-tsv {{dir}}/per-disease.tsv

# Export a flat CSV census of every disease + subtype and its MONDO mapping (or lack thereof).
[group('Export')]
export-disease-inventory output="output/disease_inventory.csv":
    uv run dismech-disease-inventory -i {{kb_dir}} -o {{output}}

# Generate a Mondo EMC (Externally Managed Content) TSV for downstream Mondo ingest.
# One row per disorder with a MONDO CURIE in disease_term.term.id; columns: mondo_id,
# mondo_label, dismech_url, dismech_definition, dismech_exact_synonyms, dismech_pmids.
# The output is committed to exports/mondo_emc.tsv so Mondo can pin to a release tag.
[group('Export')]
export-mondo-tsv output="exports/mondo_emc.tsv":
    uv run python -m dismech.export.mondo_emc_export --kb-dir {{kb_dir}} --output {{output}}

# ============== CX2 Export ==============

cx2_output_dir := "output/cx2"
ndex_test_host := "https://test.ndexbio.org"

# Export a single disorder pathograph to CX2 JSON for spot-checking.
# Examples:
#   just export-cx2 kb/disorders/Stargardt_Disease.yaml
#   just export-cx2 kb/disorders/Stargardt_Disease.yaml --dot-layout
[group('Export')]
export-cx2 file *args="":
    uv run dismech-cx2 {{file}} {{args}}

# Export all disorder pathographs to CX2 JSON files under output/cx2/.
# Examples:
#   just export-cx2-all
#   just export-cx2-all -o /tmp/cx2
#   just export-cx2-all --output /tmp/cx2 --dot-layout
[group('Export')]
export-cx2-all *args="":
    #!/usr/bin/env bash
    set -euo pipefail
    out_dir="{{cx2_output_dir}}"
    passthrough_args=()
    set -- {{args}}
    while (($#)); do
        case "$1" in
            -o|--output)
                if (($# < 2)); then
                    echo "Missing value for $1" >&2
                    exit 2
                fi
                out_dir="$2"
                shift 2
                ;;
            *)
                passthrough_args+=("$1")
                shift
                ;;
        esac
    done
    mkdir -p "$out_dir"
    shopt -s nullglob
    count=0
    skipped=0
    for f in {{kb_dir}}/*.yaml; do
        if [[ "$f" == *.history.yaml ]]; then
            continue
        fi
        stem="$(basename "$f" .yaml)"
        out="$out_dir/${stem}.cx2.json"
        echo "Exporting: $f -> $out"
        if [[ ${#passthrough_args[@]} -gt 0 ]]; then
            output=$(uv run dismech-cx2 "$f" -o "$out" --skip-empty "${passthrough_args[@]}" 2>&1) && status=0 || status=$?
        else
            output=$(uv run dismech-cx2 "$f" -o "$out" --skip-empty 2>&1) && status=0 || status=$?
        fi
        echo "$output"
        if [[ $status -ne 0 ]]; then
            exit $status
        fi
        if [[ "$output" == Skipping* ]]; then
            skipped=$((skipped + 1))
            continue
        fi
        count=$((count + 1))
    done
    echo "Exported $count CX2 network(s) to $out_dir/"
    if [[ $skipped -gt 0 ]]; then
        echo "Skipped $skipped disorder(s) with no pathograph edges"
    fi

# Upload a single disorder pathograph to the NDEx test server as a private network.
# Requires NDEX_USERNAME and NDEX_PASSWORD to be set.
# Examples:
#   just upload-cx2-test kb/disorders/Stargardt_Disease.yaml
#   just upload-cx2-test kb/disorders/Stargardt_Disease.yaml --dot-layout
[group('Export')]
upload-cx2-test file *args="":
    NDEX_HOST="${NDEX_TEST_HOST:-{{ndex_test_host}}}" uv run dismech-cx2 {{file}} --ndex-upload --ndex-replace-existing {{args}}

# Upload all disorder pathographs to the NDEx test server as private networks.
# Requires NDEX_USERNAME and NDEX_PASSWORD to be set.
# Examples:
#   just upload-cx2-test-all
#   just upload-cx2-test-all --dot-layout
[group('Export')]
upload-cx2-test-all *args="":
    #!/usr/bin/env bash
    set -euo pipefail
    : "${NDEX_USERNAME:?Set NDEX_USERNAME before running upload-cx2-test-all}"
    : "${NDEX_PASSWORD:?Set NDEX_PASSWORD before running upload-cx2-test-all}"
    export NDEX_HOST="${NDEX_TEST_HOST:-{{ndex_test_host}}}"
    shopt -s nullglob
    count=0
    skipped=0
    for f in {{kb_dir}}/*.yaml; do
        if [[ "$f" == *.history.yaml ]]; then
            continue
        fi
        echo "Uploading: $f -> $NDEX_HOST"
        output=$(uv run dismech-cx2 "$f" --ndex-upload --ndex-replace-existing --skip-empty {{args}} 2>&1) && status=0 || status=$?
        echo "$output"
        if [[ $status -ne 0 ]]; then
            exit $status
        fi
        if [[ "$output" == Skipping* ]]; then
            skipped=$((skipped + 1))
            continue
        fi
        count=$((count + 1))
    done
    echo "Uploaded $count CX2 network(s) to $NDEX_HOST"
    if [[ $skipped -gt 0 ]]; then
        echo "Skipped $skipped disorder(s) with no pathograph edges"
    fi

# ============== Deep Research ==============

# Directory for deep research outputs
research_dir := "research"
templates_dir := "templates"

# Reference validation applied to a deep-research report as it is generated
# (needs deep-research-client >= 0.2.10, which pulls in linkml-reference-validator
# through its `validation` extra -- the same library the KB validators use).
# Every PMID/DOI the report cites is resolved against PubMed/Crossref/DataCite,
# and every quote attributed to one of them is checked against that source. Since
# 0.2.10 each resolved reference is also weighed against the report's own
# characteristic vocabulary, flagging citations that exist but look off topic --
# free, since it re-reads records the existence check already fetched, and on by
# default (turn it off with `--validation-no-relevance`). An off-topic flag is a
# clue and not a verdict: it sets `needs_review` in the frontmatter but is
# deliberately NOT a confabulation and does NOT affect the exit code. The
# results are written into the report itself: a `## Reference Validation` section
# at the end of the body, and a `reference_validation:` summary in the YAML
# frontmatter. Lookups are cached into the same `references_cache/` the KB
# validators read, so a reference checked here does not need re-fetching when it
# is later cited from a `kb/` entry. `--validation-trust-cache` (deep-research-client
# >= 0.2.16) makes the run read a reference already in that directory exactly as
# committed, never re-fetching or rewriting it; only new citations write files.
# Without it a run re-fetched cached entries whose extractor stamp was missing and
# rewrote their frontmatter (deep-research-client#122, dismech#9963).
#
# The report is written to disk BEFORE validation runs, so a network failure
# during validation costs you the validation results, never the report. Since
# 0.2.16 the report still records the attempt: its `reference_validation:` block
# reads `status: failed`, with the error and `needs_review: true`, so a failed
# run does not look like one that was never validated.
#
# THEREFORE: a non-zero exit from a research recipe does NOT mean the research
# failed. Validation problems exit 3 with the report already saved. Do not re-run
# the provider (a falcon run is ~20 minutes and costs real money) -- recover with
#   just validate-research-reference <the report that was written>
# The recipe prints that command for you. Once the report is placed in
# research/, it warns for each validation the run asked for that the report does
# not record as done -- no block in the frontmatter, or one reading
# `status: failed` -- and names the report where it now is (#18772). The
# client's own failure section names the staging path, which is gone by then.
#
# To skip it (quick iteration, or no network):
#   just dr_validation='--no-validate-references' research-disorder falcon Marfan_Syndrome
# Not `dr_validation=''`: since deep-research-client 0.2.15 references are
# validated by default, so an empty variable only drops our cache directory and
# the run validates into ~/.deep_research_cache/references instead.
dr_validation := "--validate-references --validation-cache-dir references_cache --validation-trust-cache"

# Ontology term validation applied to a deep-research report as it is generated
# (needs deep-research-client >= 0.2.11 and its `terms` extra, which pulls in
# linkml-term-validator -- the same library `just validate-terms` runs on `kb/`).
#
# Reports suggest ontology terms because the templates ask them to ("Suggest HPO
# terms for each phenotype", "suggest NCIT clinical-intervention terms"). Nothing
# checked those until now, and citation validation does not reach them: the CMTX
# report in issue #9729 validated 26/26 citations and still offered
# MONDO:0010674 -- Hunter syndrome -- as the term for Charcot-Marie-Tooth
# X-linked. Every CURIE is resolved, and the name the report wrote beside it is
# compared with the term's own label, which is what catches that class of error.
#
# Results are written into the report itself: a `## Term Validation` section at
# the end of the body, and a `term_validation:` summary in the YAML frontmatter.
#
# Which ontologies, and how each is looked up, is set in conf/dr_ontologies.yaml
# (deep-research-client >= 0.2.17). `--ontology-config` implies
# `--validate-terms`, so the flag is not repeated here. Passing it also
# appends a section to the research prompt asking for terms from those
# ontologies only, and a CURIE from any other ontology is reported as not
# configured rather than looked up. Prefix matching is case-insensitive, so
# the HGNC entry covers this repo's lowercase `hgnc:` too.
# Two choices in that file worth knowing about, both settled by testing rather
# than taste:
#
#   * NOT conf/oak_config.yaml. That config routes the prefixes reports
#     actually cite (MONDO, HP, GO, CL, UBERON, CHEBI, NCIT) to OLS, which is
#     what the default `ols:` adapter does anyway -- but it also maps
#     HGNC/GENO/ECTO/XCO to `sqlite:obo:`, and passing it made a research run
#     download a 380 MB hgnc.db mid-validation.
#   * HGNC is listed with `""`: named in the prompt, never checked, because
#     gene CURIEs cannot be checked reliably either way. `sqlite:obo:hgnc` holds
#     them under the lowercase `hgnc:` this repo uses, so the uppercase
#     `HGNC:4283` a report writes resolves to nothing and is reported as
#     invented; through `ols:` the same CURIE comes back as "mitochondrial
#     chromosome". Both are false alarms on a real gene (GJB1). The prefix is
#     reported as unverifiable instead.
#
# Like reference validation, this runs AFTER the report is written to disk, and
# is deliberately not gated: a bad CURIE in a provider artifact is information,
# not a reason to discard a 20-minute run. Recover a lost section with
#   just validate-research-terms <the report that was written>
# which the recipe prints, with the placed report's path, when the section is
# missing or failed.
#
# To skip it (quick iteration, or no network):
#   just dr_term_validation='' research-disorder falcon Marfan_Syndrome
dr_term_validation := "--ontology-config conf/dr_ontologies.yaml --term-cache-dir terms_cache"

# Provider fallback (`--fallback`, new in deep-research-client 0.2.11): let
# another provider take the job when the one you asked for has no credentials or
# no credit, rather than losing the run. This is the recurring annoyance it
# fixes -- a brief asks for falcon, no EDISON_API_KEY is set, and the curator
# substitutes claude_code by hand and writes a paragraph about it into the
# history record.
#
# OFF by default, and that is a judgement rather than caution. `just
# research-missing-provider falcon` skips a disorder only when the *falcon*
# report exists, so with fallback always on, a run over 50 disorders with no
# EDISON key would produce 50 claude_code reports and the next run would produce
# 50 more: falcon never becomes present, so nothing is ever skipped. Ask for a
# fallback when you want one:
#
#   just dr_fallback='--fallback' research-disorder falcon Marfan_Syndrome
#   just dr_fallback='--fallback-provider openai --fallback-provider perplexity' \
#       research-disorder falcon Marfan_Syndrome
#
# What makes it safe is the alignment step every recipe runs afterwards. The
# filename encodes the provider (`<Disorder>-deep-research-<provider>.md`) and
# `scripts/deep_research_coverage.py` reads it back out of there, so a report
# that fell back is renamed to the provider named in its own frontmatter, taking
# its citations sidecar and artifacts directory with it and rewriting the
# artifact links. `just research-status` therefore keeps telling the truth, and
# the provider that ran is recorded in the report rather than in hand-written
# history prose.
#
# The alignment step runs whether or not you asked for a fallback -- it is a
# no-op on a report that did not fall back, since it keys on the `fell_back`
# frontmatter flag rather than on the filename disagreeing with the provider.
# It runs on any run that left a report behind, not only a successful one,
# because the client writes the report before validating it and exits 3 when
# validation fails. If the client fails AND alignment then refuses, the recipe
# exits on the alignment error rather than the client's status; both are printed,
# but the exit code is the second one.
# Those disagree routinely and innocently: `research-disorder edison Foo` writes
# `-edison.md` for a report whose provider is `falcon`, and the cyberian-codex
# recipe writes `-cyberian-codex.md` for a run whose provider is `cyberian`.
#
# Each recipe also hands the alignment step, after `--`, the validation flags its
# client run was given (`dr_validation`, `dr_term_validation` and the trailing
# args). Alignment is the step that knows where the report finally lands, so it
# is the one that warns when a validation those flags asked for is missing or
# failed in the placed report. The warning never changes the exit code.
dr_fallback := ""

# Which prompt template `research-disorder` sends. Empty (the default) means the
# full template, except that Asta, Elicit and ToxIndex get their own templates
# unless this names another. Set it only when an endpoint or
# model cannot take the full prompt: `short` for a local model with a small
# context window (Unsloth Studio served phi-4 in 8,192 tokens, and the full
# template is about 6,400 tokens before any source is read, so the run plans,
# fetches, and then fails with "Local model never started producing output"),
# `full` to force the full one, or a path to any other template file.
#   just dr_template=short research-disorder unsloth Sarcoidosis
#   DISMECH_RESEARCH_TEMPLATE=short just research-disorder unsloth Sarcoidosis
dr_template := env_var_or_default("DISMECH_RESEARCH_TEMPLATE", "")
dr_align := "uv run python scripts/align_research_provider.py"

# Where the client writes a run's report, citations and _artifacts/ before they
# are placed into research/ (inside tmp/, which git ignores). The client used to
# write straight onto research/<name>-deep-research-<provider>.md, so re-running
# a provider for a disorder that already had its report overwrote the committed
# one, and a fallback then renamed the wreckage -- with the old run's
# _artifacts/ -- onto the fallback provider's name (#12700). Now
# `scripts/align_research_provider.py --into` moves the run's own files into
# place and never replaces anything: when the name is taken, the new report
# gets the run date appended (`Foo-deep-research-falcon-2026-10-08.md`) and
# sits beside the old one. If placement fails, the run's output is left in the
# staging directory and the error names it, so a paid run is never lost.
dr_staging_dir := "tmp/research-staging"
dr_stamp := "uv run python scripts/template_version.py stamp --quiet"

# Deep research to find public datasets (GEO/SRA/dbGaP/PRIDE/...) for a disorder.
# The report is a source of *candidate* accessions only: every accession it
# returns must be resolved against the repository API with
# `just verify-datasets --accession <acc>` before it is curated into a
# `datasets:` block. See `just discover-datasets` for the deterministic
# NCBI-search-based candidate generator that complements this.
# Examples:
#   just research-datasets openscientist Marfan_Syndrome
#   just research-datasets openscientist Asthma -- --param max_iterations=1
[group('Research')]
research-datasets provider disorder *args="":
    #!/usr/bin/env bash
    set -e
    mkdir -p {{research_dir}}/datasets
    yaml_file="{{kb_dir}}/{{disorder}}.yaml"
    if [ ! -f "$yaml_file" ]; then
        echo "Error: Disorder file not found: $yaml_file"
        exit 1
    fi
    disease_name=$(grep "^name:" "$yaml_file" | head -1 | sed 's/name: *//' | tr '_' ' ')
    category=$(grep "^category:" "$yaml_file" | head -1 | sed 's/category: *//' || echo "")
    mondo_id=$(uv run python -c "import sys,yaml;d=yaml.safe_load(open(sys.argv[1])) or {};t=(d.get('disease_term') or {}).get('term') or {};i=(t.get('id') or '').strip() if isinstance(t,dict) else '';print(i if i.startswith('MONDO:') and i != 'MONDO:0000001' else '')" "$yaml_file" 2>/dev/null || echo "")
    output_file="{{research_dir}}/datasets/{{disorder}}-datasets-{{provider}}.md"
    requested_provider="{{provider}}"
    staging_dir=$(mkdir -p {{dr_staging_dir}} && mktemp -d "{{dr_staging_dir}}/run.XXXXXX")
    staged_file="$staging_dir/$(basename "$output_file")"
    echo "Dataset discovery: $disease_name [${mondo_id:-no MONDO ID}] ({{provider}}) -> $output_file"
    provider_arg=$([[ "{{provider}}" == "cborg" ]] && echo "--use-cborg" || echo "--provider {{provider}}")
    {{dr_client}} research \
        --template {{templates_dir}}/disease_datasets_research.md \
        --var "disease_name=$disease_name" \
        --var "mondo_id=$mondo_id" \
        --var "category=$category" \
        $provider_arg \
        --output "$staged_file" \
        --separate-citations "$staged_file.citations.md" \
        {{dr_validation}} \
        {{dr_term_validation}} \
        {{dr_fallback}} \
        {{args}} || dr_status=$?
    if [ -f "$staged_file" ]; then
        {{dr_stamp}} "$staged_file"
        {{dr_align}} "$staged_file" --requested "$requested_provider" --into "$(dirname "$output_file")" \
            -- {{dr_validation}} {{dr_term_validation}} {{args}}
    fi
    rmdir "$staging_dir" 2>/dev/null || true
    exit ${dr_status:-0}

# Print the prompt `just alternative-models-research` would send for one use
# case in templates/alternative_models/, and stop. Rendered through the client's
# own template processor, so the preview cannot drift from what a run sends.
# Print it first: the prompt is the whole experiment, and a run costs real time
# and credit.
# Example: just alternative-models-prompt mdd_alternative_systems
[group('Research')]
alternative-models-prompt slug:
    uv run python scripts/alternative_models_vars.py {{slug}} --format prompt

# Deep research on which model systems, beyond the ones already curated, could
# support an entry's pathograph nodes. The use case is one YAML in
# templates/alternative_models/: four of the prompt's variables are the search
# plan written there by hand, and existing_models and mechanism_nodes are
# generated from the entry by model_taxon_census.py, so the prompt states the
# record's real current state rather than a remembered one.
# Examples:
#   just alternative-models-prompt mdd_alternative_systems
#   just alternative-models-research openscientist mdd_alternative_systems
[group('Research')]
alternative-models-research provider slug *args="":
    #!/usr/bin/env bash
    set -e
    entry=$(uv run python scripts/alternative_models_vars.py {{slug}} --format entry)
    output_file="{{research_dir}}/$entry-alternative-models-deep-research-{{provider}}.md"
    requested_provider="{{provider}}"
    staging_dir=$(mkdir -p {{dr_staging_dir}} && mktemp -d "{{dr_staging_dir}}/run.XXXXXX")
    staged_file="$staging_dir/$(basename "$output_file")"
    # The variable values are multi-line, so they go through a NUL-separated
    # file: command substitution would drop the separators.
    uv run python scripts/alternative_models_vars.py {{slug}} --format null > "$staging_dir/vars"
    var_args=()
    while IFS= read -r -d '' record; do
        var_args+=(--var "$record")
    done < "$staging_dir/vars"
    rm -f "$staging_dir/vars"
    echo "Alternative models: $entry [{{slug}}] ({{provider}}) -> $output_file"
    provider_arg=$([[ "{{provider}}" == "cborg" ]] && echo "--use-cborg" || echo "--provider {{provider}}")
    {{dr_client}} research \
        --template {{templates_dir}}/disease_alternative_models_research.md \
        "${var_args[@]}" \
        $provider_arg \
        --output "$staged_file" \
        --separate-citations "$staged_file.citations.md" \
        {{dr_validation}} \
        {{dr_term_validation}} \
        {{dr_fallback}} \
        {{args}} || dr_status=$?
    if [ -f "$staged_file" ]; then
        {{dr_stamp}} "$staged_file"
        {{dr_align}} "$staged_file" --requested "$requested_provider" --into "$(dirname "$output_file")" \
            -- {{dr_validation}} {{dr_term_validation}} {{args}}
    fi
    rmdir "$staging_dir" 2>/dev/null || true
    exit ${dr_status:-0}

# Print the prompt `just mmrrc-strain-research` would send for one strain in
# templates/mmrrc_strains/, and stop. Rendered through the client's own
# template processor, so the preview cannot drift from what a run sends.
# Print it first: the prompt is the whole experiment, and a run costs real time
# and credit.
# Example: just mmrrc-strain-prompt 034848_5xfad_b6
[group('Research')]
mmrrc-strain-prompt slug:
    uv run python scripts/mmrrc_strain_vars.py {{slug}} --format prompt

# Deep research on one distributed MMRRC mouse line: which publications are
# actually about that stock rather than about a sibling sub-line, what the
# allele does, which phenotypes have been observed at what age, sex, zygosity
# and background, what was looked for and not found, and which curated
# mechanism nodes a ModelMechanismLink could target.
# The strain is one YAML in templates/mmrrc_strains/: ten of the prompt's
# variables are the search plan written there by hand, because nothing in the
# repository can derive which sub-lines a strain is confused with, or which
# background confounds bear on its readouts. mmrrc_url is derived from the
# stock number, and link_slot_definitions is read out of the schema by
# scripts/nam_mining_vars.py, so this prompt and the NAM-mining one describe
# the link object in the same words.
# Examples:
#   just mmrrc-strain-prompt 034848_5xfad_b6
#   just mmrrc-strain-research openscientist 034848_5xfad_b6
[group('Research')]
mmrrc-strain-research provider slug *args="":
    #!/usr/bin/env bash
    set -e
    entry=$(uv run python scripts/mmrrc_strain_vars.py {{slug}} --format entry)
    output_file="{{research_dir}}/$entry-mmrrc-{{slug}}-deep-research-{{provider}}.md"
    requested_provider="{{provider}}"
    staging_dir=$(mkdir -p {{dr_staging_dir}} && mktemp -d "{{dr_staging_dir}}/run.XXXXXX")
    staged_file="$staging_dir/$(basename "$output_file")"
    # The variable values are multi-line, so they go through a NUL-separated
    # file: command substitution would drop the separators.
    uv run python scripts/mmrrc_strain_vars.py {{slug}} --format null > "$staging_dir/vars"
    var_args=()
    while IFS= read -r -d '' record; do
        var_args+=(--var "$record")
    done < "$staging_dir/vars"
    rm -f "$staging_dir/vars"
    echo "MMRRC strain: $entry [{{slug}}] ({{provider}}) -> $output_file"
    provider_arg=$([[ "{{provider}}" == "cborg" ]] && echo "--use-cborg" || echo "--provider {{provider}}")
    {{dr_client}} research \
        --template {{templates_dir}}/mmrrc_strain_research.md \
        "${var_args[@]}" \
        $provider_arg \
        --output "$staged_file" \
        --separate-citations "$staged_file.citations.md" \
        {{dr_validation}} \
        {{dr_term_validation}} \
        {{dr_fallback}} \
        {{args}} || dr_status=$?
    if [ -f "$staged_file" ]; then
        {{dr_stamp}} "$staged_file"
        {{dr_align}} "$staged_file" --requested "$requested_provider" --into "$(dirname "$output_file")" \
            -- {{dr_validation}} {{dr_term_validation}} {{args}}
    fi
    rmdir "$staging_dir" 2>/dev/null || true
    exit ${dr_status:-0}

# Print the prompt `just claim-confirmation` would send for one use case in
# templates/claim_confirmation/, and stop. Rendered through the client's own
# template processor, so the preview cannot drift from what a run sends.
# Print it first: the claim list is the whole experiment, and a run costs real
# time and credit.
# Example: just claim-confirmation-prompt paul_2023_pesticides
[group('Research')]
claim-confirmation-prompt slug:
    uv run python scripts/claim_confirmation_vars.py {{slug}} --format prompt

# Deep research asking whether each claim drawn from a single source is
# independently confirmed, contradicted, or untested elsewhere. Independent
# excludes the source's own companion papers and papers that merely cite it, so
# the answer separates an established finding from a single-source one.
#
# Unlike its siblings, every variable is hand-written in
# templates/claim_confirmation/<slug>.yaml, because nothing here can derive a
# claim list: which assertions of a source are worth checking is the curator's
# judgement. Committing the spec is what makes a run reproducible rather than
# hand-assembled and lost.
#
# This answers "has anyone else reported this", not "does my quote say what I
# attached it to" -- the second is claim-evidence mismatch (#10609, #12106) and
# needs the cached document, not the literature.
# Examples:
#   just claim-confirmation-prompt paul_2023_pesticides
#   just claim-confirmation openscientist paul_2023_pesticides
[group('Research')]
claim-confirmation provider slug *args="":
    #!/usr/bin/env bash
    set -e
    entry=$(uv run python scripts/claim_confirmation_vars.py {{slug}} --format entry)
    out_dir="{{research_dir}}/claim_confirmation"
    mkdir -p "$out_dir"
    output_file="$out_dir/$entry-claim-confirmation-{{slug}}-deep-research-{{provider}}.md"
    requested_provider="{{provider}}"
    staging_dir=$(mkdir -p {{dr_staging_dir}} && mktemp -d "{{dr_staging_dir}}/run.XXXXXX")
    staged_file="$staging_dir/$(basename "$output_file")"
    # The variable values are multi-line, so they go through a NUL-separated
    # file: command substitution would drop the separators.
    uv run python scripts/claim_confirmation_vars.py {{slug}} --format null > "$staging_dir/vars"
    var_args=()
    while IFS= read -r -d '' record; do
        var_args+=(--var "$record")
    done < "$staging_dir/vars"
    rm -f "$staging_dir/vars"
    echo "Claim confirmation: $entry [{{slug}}] ({{provider}}) -> $output_file"
    provider_arg=$([[ "{{provider}}" == "cborg" ]] && echo "--use-cborg" || echo "--provider {{provider}}")
    {{dr_client}} research \
        --template {{templates_dir}}/claim_confirmation_research.md \
        "${var_args[@]}" \
        $provider_arg \
        --output "$staged_file" \
        --separate-citations "$staged_file.citations.md" \
        {{dr_validation}} \
        {{dr_term_validation}} \
        {{dr_fallback}} \
        {{args}} || dr_status=$?
    if [ -f "$staged_file" ]; then
        {{dr_stamp}} "$staged_file"
        {{dr_align}} "$staged_file" --requested "$requested_provider" --into "$(dirname "$output_file")" \
            -- {{dr_validation}} {{dr_term_validation}} {{args}}
    fi
    rmdir "$staging_dir" 2>/dev/null || true
    exit ${dr_status:-0}

# Print the prompt `just nam-mining` would send for one use case in
# templates/nam_mining/, and stop. Rendered through the client's own template
# processor, so the preview cannot drift from what a run sends.
# Print it first: the systems list and the candidate nodes are the whole
# experiment, and a run costs real time and credit.
# Example: just nam-mining-prompt zheng_2023_hmo_graft
[group('Research')]
nam-mining-prompt slug:
    uv run python scripts/nam_mining_vars.py {{slug}} --format prompt

# Deep research dissecting one paper into its biological systems, then deciding
# for each system which mechanism nodes it bears on, with a relationship verb,
# a fidelity tier, the scale it actually observes, and what it does not model.
# Written for NAM screening, where one paper routinely holds several separable
# systems and a registry record is wanted for each whether or not it anchors to
# a node.
#
# Like claim-confirmation, the per-paper variables are hand-written in
# templates/nam_mining/<slug>.yaml, because nothing here can derive them: which
# systems a paper contains and which nodes are worth testing are the screener's
# judgement. Committing the spec is what makes a run reproducible rather than
# hand-assembled and lost. The `nam-mining-dismech` skill is the procedure for writing
# one, including the triage that decides whether a paper earns a run at all.
#
# The ninth variable is generated from the schema, so the prompt carries the link
# object's own slot definitions rather than a paraphrase free to drift from them.
#
# This answers "what does each system in this paper model, and how faithfully",
# not "is this model valid" -- the second is research-model-validity, which
# takes one named model and searches the whole literature on it.
# Examples:
#   just nam-mining-prompt zheng_2023_hmo_graft
#   just nam-mining openscientist zheng_2023_hmo_graft
[group('Research')]
nam-mining provider slug *args="":
    #!/usr/bin/env bash
    set -e
    entry=$(uv run python scripts/nam_mining_vars.py {{slug}} --format entry)
    out_dir="{{research_dir}}/nam_mining"
    mkdir -p "$out_dir"
    output_file="$out_dir/$entry-nam-mining-{{slug}}-deep-research-{{provider}}.md"
    requested_provider="{{provider}}"
    staging_dir=$(mkdir -p {{dr_staging_dir}} && mktemp -d "{{dr_staging_dir}}/run.XXXXXX")
    staged_file="$staging_dir/$(basename "$output_file")"
    # The variable values are multi-line, so they go through a NUL-separated
    # file: command substitution would drop the separators.
    uv run python scripts/nam_mining_vars.py {{slug}} --format null > "$staging_dir/vars"
    var_args=()
    while IFS= read -r -d '' record; do
        var_args+=(--var "$record")
    done < "$staging_dir/vars"
    rm -f "$staging_dir/vars"
    echo "NAM mining: $entry [{{slug}}] ({{provider}}) -> $output_file"
    provider_arg=$([[ "{{provider}}" == "cborg" ]] && echo "--use-cborg" || echo "--provider {{provider}}")
    {{dr_client}} research \
        --template {{templates_dir}}/nam_mining_research.md \
        "${var_args[@]}" \
        $provider_arg \
        --output "$staged_file" \
        --separate-citations "$staged_file.citations.md" \
        {{dr_validation}} \
        {{dr_term_validation}} \
        {{dr_fallback}} \
        {{args}} || dr_status=$?
    if [ -f "$staged_file" ]; then
        {{dr_stamp}} "$staged_file"
        {{dr_align}} "$staged_file" --requested "$requested_provider" --into "$(dirname "$output_file")" \
            -- {{dr_validation}} {{dr_term_validation}} {{args}}
    fi
    rmdir "$staging_dir" 2>/dev/null || true
    exit ${dr_status:-0}

# Report which revision of a research template produced each report, and how
# many predate the current prompt. A report records `template_file:` as a bare
# path, so the file behind it changes while the reference does not (#10183).
# New reports are stamped with `template_sha` at generation time; older ones are
# resolved from their start_time against the template's commit history, which is
# why no backfill of committed reports is needed.
# `stamped` is what the generator recorded; `inferred` is reconstructed and
# assumes the working tree matched a committed revision. Do not read
# "undetermined" as "stale" -- they are separate rows for that reason.
# Examples:
#   just template-version-audit --stale-only --format list
#   just template-version-audit --template templates/disease_pathophysiology_research.md
#   just template-version-audit
[group('Research')]
template-version-audit *args="":
    @uv run python scripts/template_version.py audit {{args}}

# Report deep-research reports that name a MONDO CURIE for a different disease
# than the one the report is about (#9949). A report's own Term Validation only
# compares a CURIE with a label printed next to it, so the disease's own MONDO
# term, usually printed bare in an identifier list, is never checked there.
# Offline: labels come from cache/mondo/terms.csv only. Report-only, exit 0,
# not part of `just qc`. A MISMATCH row is a lead to read, not a verdict.
# Examples:
#   just dr-mondo-audit
#   just dr-mondo-audit --format tsv --out /tmp/dr_mondo.tsv
#   just dr-mondo-audit research/Achondroplasia-deep-research-falcon.md
[group('Research')]
dr-mondo-audit *args="":
    @uv run python scripts/dr_mondo_audit.py {{args}}

# Verify that datasets[].accession values resolve to real repository records.
# Nothing else in the validation stack checks dataset accessions, so run this
# before committing any new `datasets:` block.
# Examples:
#   just verify-datasets --all
#   just verify-datasets kb/disorders/Asthma.yaml
#   just verify-datasets --accession geo:GSE67472
[group('Research')]
verify-datasets *args="":
    @uv run python scripts/verify_dataset_accessions.py {{args}}

# Deterministically generate candidate datasets for a disorder by searching the
# NCBI GEO DataSets index (and optionally EBI repositories). Every candidate it
# emits is real by construction -- the metadata comes back from the repository.
# Examples:
#   just discover-datasets Asthma
#   just discover-datasets Asthma --limit 10 --json /tmp/asthma.json
[group('Research')]
discover-datasets disorder *args="":
    @uv run python scripts/discover_datasets.py {{disorder}} {{args}}

# Report which KB entries have no datasets yet (the dataset-curation worklist).
[group('Research')]
datasets-coverage *args="":
    @uv run python scripts/discover_datasets.py --coverage {{args}}

# Find EGA studies naming the disease in their own title. EGA holds the
# controlled-access human cohorts GEO cannot index.
#   just discover-ega --refresh
#   just discover-ega Cystic_Fibrosis
[group('Research')]
discover-ega *args="":
    @uv run python scripts/discover_ega.py {{args}}

# Find ArrayExpress NATIVE submissions (E-GEOD GEO re-imports are excluded:
# 73.6% of the collection, and curating them duplicates GEO accessions).
[group('Research')]
discover-arrayexpress *args="":
    @uv run python scripts/discover_arrayexpress.py {{args}}

# Find datasets via OmicsDI, restricted to repositories with no other route
# here (Metabolomics Workbench, MassIVE, dbGaP). 89% of OmicsDI duplicates
# sources already covered and is filtered out.
[group('Research')]
discover-omicsdi *args="":
    @uv run python scripts/discover_omicsdi.py {{args}}

# Find PRIDE (proteomics) and MetaboLights (metabolomics) datasets naming the
# disease in their own title. These assay types matter most for metabolic and
# rare disease, which transcriptomic archives cover poorly.
[group('Research')]
discover-ebi-omics *args="":
    @uv run python scripts/discover_ebi_omics.py {{args}}

# Find dbGaP and ImmPort studies for a disorder, keyed on the MONDO->MeSH
# descriptor xref. These are the two repositories with coded disease indexing
# and no overlap with GEO/ArrayExpress/EGA, queried through their own APIs
# rather than the NIH Dataset Catalog (which returns the same records with more
# incidental-mega-cohort noise and fewer fields).
#   just discover-dbgap-immport Sjogrens_Syndrome
#   just discover-dbgap-immport Asthma --include-subject-only
[group('Research')]
discover-dbgap-immport *args="":
    @uv run python scripts/discover_dbgap_immport.py {{args}}

# Deep research on a disorder using specified provider
# toxindex is a document search, not a deep-research agent, so like asta it gets
# its own template: one short line, `<disease name> pathophysiology`, because the
# search needs every word to match and condenses a longer prompt to 160
# characters. It also runs without the ontology instruction in
# dr_term_validation: that adds an "Ontology terms" section to the prompt,
# which the search folded into its query, and a search result carries no
# ontology terms to check. Its report supplements a deep-research report and
# never replaces one; it needs TOXINDEX_API_KEY, which CI does not have.
# Examples:
#   just research-disorder perplexity Marfan_Syndrome
#   just research-disorder asta Liver_Cirrhosis
#   just research-disorder toxindex Arsenic_Poisoning  # chemical exposures only; needs TOXINDEX_API_KEY
#   just research-disorder elicit Psoriatic_Arthritis  # Elicit report (~5 min, plan quota); needs ELICIT_API_KEY
#   just research-disorder openai Huntingtons_Disease --model gpt-4o
#   just research-disorder cborg Crohn_Disease
#   just research-disorder claude_code Sarcoidosis   # no extra key; reuses Claude Code creds
#   just research-disorder unsloth Sarcoidosis       # local model; needs Unsloth Studio + UNSLOTH_API_KEY
#   just dr_template=short research-disorder unsloth Sarcoidosis   # small context window: short prompt
[group('Research')]
research-disorder provider disorder *args="":
    #!/usr/bin/env bash
    set -e
    mkdir -p {{research_dir}}
    yaml_file="{{kb_dir}}/{{disorder}}.yaml"
    if [ ! -f "$yaml_file" ]; then
        echo "Error: Disorder file not found: $yaml_file"
        for f in {{kb_dir}}/*.yaml; do basename "$f" .yaml; done | sort | head -20
        exit 1
    fi
    disease_name=$(grep "^name:" "$yaml_file" | head -1 | sed 's/name: *//' | tr '_' ' ')
    mondo_id=$(uv run python -c "import sys,yaml;d=yaml.safe_load(open(sys.argv[1])) or {};t=(d.get('disease_term') or {}).get('term') or {};i=(t.get('id') or '').strip() if isinstance(t,dict) else '';print(i if i.startswith('MONDO:') and i != 'MONDO:0000001' else '')" "$yaml_file" 2>/dev/null || echo "")
    category=$(grep "^category:" "$yaml_file" | head -1 | sed 's/category: *//' || echo "")
    # Identity anchors (#14907): MONDO's causal gene(s), OMIM xref and synonyms,
    # so a serial-number name ("... autosomal dominant 64") cannot be researched
    # as a different gene's disease. Offline; "not recorded" when unknown.
    anchor_vars=()
    while IFS= read -r line; do anchor_vars+=(--var "$line"); done < <(uv run python -m dismech.research_anchors "$yaml_file" "$mondo_id" || printf 'causal_genes=not recorded\nomim_id=not recorded\nsynonyms=not recorded\n')
    output_file="{{research_dir}}/{{disorder}}-deep-research-{{provider}}.md"
    requested_provider="{{provider}}"
    # The full template unless dr_template names another (Asta, Elicit and
    # ToxIndex have their own). See dr_template above and dismech.research_templates.
    # Chosen before the staging directory exists, so a bad choice leaves nothing behind.
    template_file=$(uv run python -m dismech.research_templates "{{provider}}" "{{dr_template}}" "{{templates_dir}}")
    staging_dir=$(mkdir -p {{dr_staging_dir}} && mktemp -d "{{dr_staging_dir}}/run.XXXXXX")
    staged_file="$staging_dir/$(basename "$output_file")"
    echo "Researching: $disease_name [${mondo_id:-no MONDO ID}] ({{provider}}) -> $output_file"
    provider_arg=$([[ "{{provider}}" == "cborg" ]] && echo "--use-cborg" || echo "--provider {{provider}}")
    {{dr_client}} research \
        --template "$template_file" \
        --var "disease_name=$disease_name" \
        --var "mondo_id=$mondo_id" \
        --var "category=$category" \
        "${anchor_vars[@]}" \
        $provider_arg \
        --output "$staged_file" \
        --separate-citations "$staged_file.citations.md" \
        {{dr_validation}} \
        $([[ "{{provider}}" == "toxindex" || "{{provider}}" == "elicit" ]] || echo "{{dr_term_validation}}") \
        {{dr_fallback}} \
        {{args}} || dr_status=$?
    if [ -f "$staged_file" ]; then
        {{dr_stamp}} "$staged_file"
        # Say so when the report is not a finished one (answer_status: unsuccessful,
        # or an Unsloth run that cites none of the sources it collected), since the
        # report is placed either way. Warning only: the exit status is unchanged.
        uv run python -c "import sys; from pathlib import Path; from dismech.research_reports import report_unsuccessful_reason as r; reason = r(Path(sys.argv[1])); reason and print(f'WARNING: this is not a finished report ({reason}). Delete it and re-run, or use another provider.', file=sys.stderr)" "$staged_file" || true
        {{dr_align}} "$staged_file" --requested "$requested_provider" --into "$(dirname "$output_file")" \
            -- {{dr_validation}} $([[ "{{provider}}" == "toxindex" || "{{provider}}" == "elicit" ]] || echo "{{dr_term_validation}}") {{args}}
    fi
    rmdir "$staging_dir" 2>/dev/null || true
    exit ${dr_status:-0}

# Deep research on a shared mechanism module using specified provider
# Examples:
#   just research-module falcon meiotic_prophase_failure --param max_tokens=12000
[group('Research')]
research-module provider module *args="":
    #!/usr/bin/env bash
    set -e
    mkdir -p {{research_dir}}/modules
    yaml_file="{{modules_dir}}/{{module}}.yaml"
    if [ ! -f "$yaml_file" ]; then
        echo "Error: Module file not found: $yaml_file"
        for f in {{modules_dir}}/*.yaml; do basename "$f" .yaml; done | sort
        exit 1
    fi
    module_name=$(uv run python - "$yaml_file" <<'PY'
    import sys
    from pathlib import Path
    import yaml

    data = yaml.safe_load(Path(sys.argv[1]).read_text())
    print(data.get("name", ""))
    PY
    )
    category=$(uv run python - "$yaml_file" <<'PY'
    import sys
    from pathlib import Path
    import yaml

    data = yaml.safe_load(Path(sys.argv[1]).read_text())
    print(data.get("category", ""))
    PY
    )
    module_description=$(uv run python - "$yaml_file" <<'PY'
    import sys
    from pathlib import Path
    import yaml

    data = yaml.safe_load(Path(sys.argv[1]).read_text())
    print(" ".join(str(data.get("description", "")).split()))
    PY
    )
    pathophysiology_summary=$(uv run python - "$yaml_file" <<'PY'
    import sys
    from pathlib import Path
    import yaml

    data = yaml.safe_load(Path(sys.argv[1]).read_text())
    for node in data.get("pathophysiology") or []:
        name = node.get("name", "")
        desc = " ".join(str(node.get("description", "")).split())
        print(f"- {name}: {desc}")
    PY
    )
    output_file="{{research_dir}}/modules/{{module}}-deep-research-{{provider}}.md"
    requested_provider="{{provider}}"
    staging_dir=$(mkdir -p {{dr_staging_dir}} && mktemp -d "{{dr_staging_dir}}/run.XXXXXX")
    staged_file="$staging_dir/$(basename "$output_file")"
    template_file="{{templates_dir}}/module_mechanism_research.md"
    echo "Researching module: $module_name ({{provider}}) -> $output_file"
    provider_arg=$([[ "{{provider}}" == "cborg" ]] && echo "--use-cborg" || echo "--provider {{provider}}")
    {{dr_client}} research \
        --template "$template_file" \
        --var "module_name=$module_name" \
        --var "module_slug={{module}}" \
        --var "category=$category" \
        --var "module_description=$module_description" \
        --var "pathophysiology_summary=$pathophysiology_summary" \
        $provider_arg \
        --output "$staged_file" \
        --separate-citations "$staged_file.citations.md" \
        {{dr_validation}} \
        {{dr_term_validation}} \
        {{dr_fallback}} \
        {{args}} || dr_status=$?
    if [ -f "$staged_file" ]; then
        {{dr_stamp}} "$staged_file"
        {{dr_align}} "$staged_file" --requested "$requested_provider" --into "$(dirname "$output_file")" \
            -- {{dr_validation}} {{dr_term_validation}} {{args}}
    fi
    rmdir "$staging_dir" 2>/dev/null || true
    exit ${dr_status:-0}

# Deep research on a comorbidity using specified provider
# Examples:
#   just research-comorbidity perplexity com_Type_2_Diabetes_Mellitus__Lichen_Simplex_Chronicus__Prurigo_Nodularis
#   just research-comorbidity openai com_Type_2_Diabetes_Mellitus__Lichen_Simplex_Chronicus__Prurigo_Nodularis --model gpt-4o
[group('Research')]
research-comorbidity provider comorbidity *args="":
	#!/usr/bin/env bash
	set -e
	mkdir -p {{research_dir}}
	yaml_file="{{comorbidity_dir}}/{{comorbidity}}.yaml"
	if [ ! -f "$yaml_file" ]; then
	    echo "Error: Comorbidity file not found: $yaml_file"
	    ls -1 {{comorbidity_dir}}/*.yaml | xargs -I {} basename {} .yaml | head -20
	    exit 1
	fi
	tmpfile="$(mktemp)"
	uv run python - <<-'PY' > "$tmpfile"
	import yaml
	from pathlib import Path

	data = yaml.safe_load(Path("{{comorbidity_dir}}/{{comorbidity}}.yaml").read_text())

	def fmt_label(d):
	    slug = d.get("slug")
	    if slug:
	        return slug.replace("_", " ")
	    comp = d.get("composition")
	    comps = d.get("components", []) or []
	    comp_slugs = [c.get("slug", "") for c in comps if c.get("slug")]
	    if comp and comp_slugs:
	        return f"{comp.title()} of " + ", ".join(comp_slugs)
	    return "UNKNOWN"

	disease_a = data.get("disease_a", {}) or {}
	disease_b = data.get("disease_b", {}) or {}

	disease_a_label = fmt_label(disease_a)
	disease_b_label = fmt_label(disease_b)

	disease_a_slug = disease_a.get("slug", "")
	disease_b_slug = disease_b.get("slug", "")

	components = disease_b.get("components", []) or []
	component_slugs = [c.get("slug", "") for c in components if c.get("slug")]
	disease_b_components = ", ".join(component_slugs)
	disease_b_composition = disease_b.get("composition", "")

	print("\\t".join([disease_a_label, disease_b_label, disease_a_slug, disease_b_slug, disease_b_components, disease_b_composition]))
	PY
	IFS=$'\\t' read -r disease_a_label disease_b_label disease_a_slug disease_b_slug disease_b_components disease_b_composition < "$tmpfile"
	rm -f "$tmpfile"
	output_file="{{research_dir}}/{{comorbidity}}-deep-research-{{provider}}.md"
	requested_provider="{{provider}}"
	staging_dir=$(mkdir -p {{dr_staging_dir}} && mktemp -d "{{dr_staging_dir}}/run.XXXXXX")
	staged_file="$staging_dir/$(basename "$output_file")"
	echo "Researching: $disease_a_label ↔ $disease_b_label ({{provider}}) -> $output_file"
	provider_arg=$([[ "{{provider}}" == "cborg" ]] && echo "--use-cborg" || echo "--provider {{provider}}")
	{{dr_client}} research \
	    --template {{templates_dir}}/comorbidity_deep_research.md.j2 \
	    --var "disease_a_label=$disease_a_label" \
	    --var "disease_b_label=$disease_b_label" \
	    --var "disease_a_slug=$disease_a_slug" \
	    --var "disease_b_slug=$disease_b_slug" \
	    --var "disease_b_components=$disease_b_components" \
	    --var "disease_b_composition=$disease_b_composition" \
	    $provider_arg \
	    --output "$staged_file" \
	    --separate-citations "$staged_file.citations.md" \
	    {{dr_validation}} \
	    {{dr_term_validation}} \
	    {{dr_fallback}} \
	    {{args}} || dr_status=$?
	if [ -f "$staged_file" ]; then
	    {{dr_stamp}} "$staged_file"
	    {{dr_align}} "$staged_file" --requested "$requested_provider" --into "$(dirname "$output_file")" \
	        -- {{dr_validation}} {{dr_term_validation}} {{args}}
	fi
	rmdir "$staging_dir" 2>/dev/null || true
	exit ${dr_status:-0}

# Deep research on Class A surrogacy evidence for a (disease, surrogate, clinical_outcome) triple.
# Asks the deep-research provider for trial-level R^2, PTE, STE, joint-model,
# regulatory qualification, and negative/refuting evidence linking the surrogate
# to the clinical outcome. Output mirrors research-disorder shape.
# Examples:
#   just research-surrogacy openscientist Chronic_Kidney_Disease "estimated glomerular filtration rate" "end-stage kidney disease"
#   just research-surrogacy perplexity Osteoporosis "bone mineral density" "vertebral fracture"
[group('Research')]
research-surrogacy provider disease surrogate clinical_outcome *args="":
	#!/usr/bin/env bash
	set -e
	mkdir -p {{research_dir}}/surrogacy
	yaml_file="{{kb_dir}}/{{disease}}.yaml"
	if [ ! -f "$yaml_file" ]; then
	    echo "Error: Disorder file not found: $yaml_file"
	    for f in {{kb_dir}}/*.yaml; do basename "$f" .yaml; done | sort | head -20
	    exit 1
	fi
	disease_name=$(grep "^name:" "$yaml_file" | head -1 | sed 's/name: *//' | tr '_' ' ')
	# Filename-safe slug from the surrogate label
	surrogate_slug=$(echo "{{surrogate}}" | tr '[:upper:]' '[:lower:]' | sed -E 's/[^a-z0-9]+/_/g; s/^_+|_+$//g' | cut -c1-60)
	output_file="{{research_dir}}/surrogacy/{{disease}}-surrogacy-${surrogate_slug}-deep-research-{{provider}}.md"
	requested_provider="{{provider}}"
	staging_dir=$(mkdir -p {{dr_staging_dir}} && mktemp -d "{{dr_staging_dir}}/run.XXXXXX")
	staged_file="$staging_dir/$(basename "$output_file")"
	echo "Researching surrogacy: $disease_name | {{surrogate}} -> {{clinical_outcome}} ({{provider}}) -> $output_file"
	provider_arg=$([[ "{{provider}}" == "cborg" ]] && echo "--use-cborg" || echo "--provider {{provider}}")
	{{dr_client}} research \
	    --template {{templates_dir}}/disease_surrogacy_research.md \
	    --var "disease_name=$disease_name" \
	    --var "surrogate={{surrogate}}" \
	    --var "clinical_outcome={{clinical_outcome}}" \
	    $provider_arg \
	    --output "$staged_file" \
	    --separate-citations "$staged_file.citations.md" \
	    {{dr_validation}} \
	    {{dr_term_validation}} \
	    {{dr_fallback}} \
	    {{args}} || dr_status=$?
	if [ -f "$staged_file" ]; then
	    {{dr_stamp}} "$staged_file"
	    {{dr_align}} "$staged_file" --requested "$requested_provider" --into "$(dirname "$output_file")" \
	        -- {{dr_validation}} {{dr_term_validation}} {{args}}
	fi
	rmdir "$staging_dir" 2>/dev/null || true
	exit ${dr_status:-0}

# Deep research on whether a drug's therapeutic mechanism in a disease is established.
# Used by projects/DRUGS_UNKNOWN_MECHANISM.md to decide whether a treatment's
# target_mechanisms edge is settled, one of several candidates, or a knowledge gap.
# <disease> may be a disorder stem or a module stem. The prompt receives the
# entry's `name:`, so for a module it reads e.g. "Deregulated Nutrient Sensing Module".
# Examples:
#   just research-drug-mechanism openscientist Major_Depressive_Disorder ketamine "Excitation-Inhibition Imbalance"
[group('Research')]
research-drug-mechanism provider disease drug asserted_mechanism *args="":
	#!/usr/bin/env bash
	set -e
	mkdir -p {{research_dir}}/drug_mechanism
	yaml_file="{{kb_dir}}/{{disease}}.yaml"
	[ -f "$yaml_file" ] || yaml_file="{{modules_dir}}/{{disease}}.yaml"
	if [ ! -f "$yaml_file" ]; then
	    echo "Error: no disorder or module file for {{disease}}"
	    for f in {{kb_dir}}/*.yaml {{modules_dir}}/*.yaml; do basename "$f" .yaml; done | grep -i -- "$(echo '{{disease}}' | cut -c1-6)" | head -10
	    exit 1
	fi
	disease_name=$(grep "^name:" "$yaml_file" | head -1 | sed 's/name: *//' | tr '_' ' ')
	drug_slug=$(echo "{{drug}}" | tr '[:upper:]' '[:lower:]' | sed -E 's/[^a-z0-9]+/_/g; s/^_+|_+$//g' | cut -c1-40)
	output_file="{{research_dir}}/drug_mechanism/{{disease}}-drug-mechanism-${drug_slug}-deep-research-{{provider}}.md"
	requested_provider="{{provider}}"
	staging_dir=$(mkdir -p {{dr_staging_dir}} && mktemp -d "{{dr_staging_dir}}/run.XXXXXX")
	staged_file="$staging_dir/$(basename "$output_file")"
	echo "Researching drug mechanism: $disease_name | {{drug}} -> {{asserted_mechanism}} ({{provider}}) -> $output_file"
	provider_arg=$([[ "{{provider}}" == "cborg" ]] && echo "--use-cborg" || echo "--provider {{provider}}")
	{{dr_client}} research \
	    --template {{templates_dir}}/drug_mechanism_research.md \
	    --var "disease_name=$disease_name" \
	    --var "drug={{drug}}" \
	    --var "asserted_mechanism={{asserted_mechanism}}" \
	    $provider_arg \
	    --output "$staged_file" \
	    --separate-citations "$staged_file.citations.md" \
	    {{dr_validation}} \
	    {{dr_term_validation}} \
	    {{dr_fallback}} \
	    {{args}} || dr_status=$?
	if [ -f "$staged_file" ]; then
	    {{dr_stamp}} "$staged_file"
	    {{dr_align}} "$staged_file" --requested "$requested_provider" --into "$(dirname "$output_file")" \
	        -- {{dr_validation}} {{dr_term_validation}} {{args}}
	fi
	rmdir "$staging_dir" 2>/dev/null || true
	exit ${dr_status:-0}

# Deep research on the validity of an animal model or paradigm for a disorder:
# what it models, what it does not, the disputes, individual differences, sex,
# and which of the entry's pathophysiology nodes it informs (#14274).
# Examples:
#   just research-model-validity openscientist Major_Depressive_Disorder "chronic social defeat stress"
[group('Research')]
research-model-validity provider disease model *args="":
	#!/usr/bin/env bash
	set -e
	mkdir -p {{research_dir}}/model_validity
	yaml_file="{{kb_dir}}/{{disease}}.yaml"
	if [ ! -f "$yaml_file" ]; then
	    echo "Error: Disorder file not found: $yaml_file"
	    exit 1
	fi
	disease_name=$(grep "^name:" "$yaml_file" | head -1 | sed 's/name: *//' | tr '_' ' ')
	mechanism_nodes=$(uv run python -c "import sys,yaml;d=yaml.safe_load(open(sys.argv[1])) or {};print('; '.join(p['name'] for p in d.get('pathophysiology') or [] if p.get('name')))" "$yaml_file")
	model_slug=$(echo "{{model}}" | tr '[:upper:]' '[:lower:]' | sed -E 's/[^a-z0-9]+/_/g; s/^_+|_+$//g' | cut -c1-40)
	output_file="{{research_dir}}/model_validity/{{disease}}-model-validity-${model_slug}-deep-research-{{provider}}.md"
	requested_provider="{{provider}}"
	staging_dir=$(mkdir -p {{dr_staging_dir}} && mktemp -d "{{dr_staging_dir}}/run.XXXXXX")
	staged_file="$staging_dir/$(basename "$output_file")"
	echo "Researching model validity: $disease_name | {{model}} ({{provider}}) -> $output_file"
	provider_arg=$([[ "{{provider}}" == "cborg" ]] && echo "--use-cborg" || echo "--provider {{provider}}")
	{{dr_client}} research \
	    --template {{templates_dir}}/disease_model_validity_research.md \
	    --var "disease_name=$disease_name" \
	    --var "model={{model}}" \
	    --var "mechanism_nodes=$mechanism_nodes" \
	    $provider_arg \
	    --output "$staged_file" \
	    --separate-citations "$staged_file.citations.md" \
	    {{dr_validation}} \
	    {{dr_term_validation}} \
	    {{dr_fallback}} \
	    {{args}} || dr_status=$?
	if [ -f "$staged_file" ]; then
	    {{dr_stamp}} "$staged_file"
	    {{dr_align}} "$staged_file" --requested "$requested_provider" --into "$(dirname "$output_file")" \
	        -- {{dr_validation}} {{dr_term_validation}} {{args}}
	fi
	rmdir "$staging_dir" 2>/dev/null || true
	exit ${dr_status:-0}

# Deep research on a disorder using cyberian with codex agent
[group('Research')]
research-disorder-cyberian-codex disorder *args="":
    #!/usr/bin/env bash
    set -e
    mkdir -p {{research_dir}}
    yaml_file="{{kb_dir}}/{{disorder}}.yaml"
    if [ ! -f "$yaml_file" ]; then
        echo "Error: Disorder file not found: $yaml_file"
        for f in {{kb_dir}}/*.yaml; do basename "$f" .yaml; done | sort | head -20
        exit 1
    fi
    disease_name=$(grep "^name:" "$yaml_file" | head -1 | sed 's/name: *//' | tr '_' ' ')
    mondo_id=$(uv run python -c "import sys,yaml;d=yaml.safe_load(open(sys.argv[1])) or {};t=(d.get('disease_term') or {}).get('term') or {};i=(t.get('id') or '').strip() if isinstance(t,dict) else '';print(i if i.startswith('MONDO:') and i != 'MONDO:0000001' else '')" "$yaml_file" 2>/dev/null || echo "")
    category=$(grep "^category:" "$yaml_file" | head -1 | sed 's/category: *//' || echo "")
    # Identity anchors (#14907): MONDO's causal gene(s), OMIM xref and synonyms,
    # so a serial-number name ("... autosomal dominant 64") cannot be researched
    # as a different gene's disease. Offline; "not recorded" when unknown.
    anchor_vars=()
    while IFS= read -r line; do anchor_vars+=(--var "$line"); done < <(uv run python -m dismech.research_anchors "$yaml_file" "$mondo_id" || printf 'causal_genes=not recorded\nomim_id=not recorded\nsynonyms=not recorded\n')
    output_file="{{research_dir}}/{{disorder}}-deep-research-cyberian-codex.md"
    requested_provider="cyberian-codex"
    staging_dir=$(mkdir -p {{dr_staging_dir}} && mktemp -d "{{dr_staging_dir}}/run.XXXXXX")
    staged_file="$staging_dir/$(basename "$output_file")"
    echo "Researching: $disease_name [${mondo_id:-no MONDO ID}] (cyberian-codex) -> $output_file"
    {{dr_client}} research \
        --template {{templates_dir}}/disease_pathophysiology_research.md \
        --var "disease_name=$disease_name" \
        --var "mondo_id=$mondo_id" \
        --var "category=$category" \
        "${anchor_vars[@]}" \
        --provider cyberian \
        --param agent_type=codex \
        --output "$staged_file" \
        --separate-citations "$staged_file.citations.md" \
        {{dr_validation}} \
        {{dr_term_validation}} \
        {{dr_fallback}} \
        {{args}} || dr_status=$?
    if [ -f "$staged_file" ]; then
        {{dr_stamp}} "$staged_file"
        {{dr_align}} "$staged_file" --requested "$requested_provider" --into "$(dirname "$output_file")" \
            -- {{dr_validation}} {{dr_term_validation}} {{args}}
    fi
    rmdir "$staging_dir" 2>/dev/null || true
    exit ${dr_status:-0}

# List available research providers
[group('Research')]
research-providers:
    {{dr_client}} providers

# Reference-check a deep-research report that already exists on disk -- the
# retro-fit counterpart of the `dr_validation` flags baked into the recipes
# above, for the reports generated before deep-research-client 0.2.9.
#
# Rewrites each report in place, replacing any previous `## Reference Validation`
# section, so it is safe to re-run. Lookups land in `references_cache/` like every
# other reference fetch; `--trust-cache` leaves the committed files there as they
# are and only adds files for references not yet cached.
#
# NOTE the asymmetry with generation-time validation: this adds the markdown
# section but NOT a `reference_validation:` frontmatter block. Upstream only
# *refreshes* a frontmatter summary that is already there, deliberately, so that
# a tool asked to check citations never reformats a file's frontmatter. On a
# retro-fitted report, read the section at the bottom.
#
# Examples:
#   just validate-research-reference research/Marfan_Syndrome-deep-research-falcon.md
#   # existence checks only, no quote checking (much faster on long bibliographies):
#   just validate-research-reference research/Foo-deep-research-falcon.md --no-check-quotes
#   # non-destructive preview to stdout, or JSON for tooling:
#   scripts/run_deep_research_client.sh validate-references research/Foo.md
#   scripts/run_deep_research_client.sh validate-references research/Foo.md --json out.json
#
# Accepts a glob, but prefer one report at a time, as you come to curate it: a
# tree-wide run rewrites ~1400 committed files and re-resolves tens of thousands
# of references against PubMed for reports nobody is reading today.
#
# Not to be confused with `just validate-kb-references <kb yaml>`, which checks
# the evidence snippets *inside a KB entry* against the papers they cite. This
# recipe checks whether a *report's* citations exist (and, where it quotes
# them, whether the quotes hold up); it never sees the snippet a curator later
# pastes into kb/. See docs/deep-research-reference-validation.md.
#
# Reference-check a deep-research report that already exists on disk (not a KB entry)
[group('Research')]
validate-research-reference +args:
    {{dr_client}} validate-references \
        --cache-dir references_cache \
        --trust-cache \
        --in-place \
        {{args}}

# Term-check a deep-research report that already exists on disk -- the retro-fit
# counterpart of the `dr_term_validation` flags baked into the research recipes,
# for every report generated before deep-research-client 0.2.11.
#
# Rewrites each report in place, replacing any previous `## Term Validation`
# section, so it is safe to re-run. Resolved labels are cached in `terms_cache/`
# (gitignored), so a second run over the same report is offline and instant.
#
# NOTE the same asymmetry `validate-research-reference` has: on a report that
# predates term validation this adds the markdown section but NOT a
# `term_validation:` frontmatter block. Upstream only *refreshes* a frontmatter
# summary that is already there, so that a tool asked to check terms never
# reformats a file's frontmatter. On a retro-fitted report, read the section at
# the bottom.
#
# Examples:
#   just validate-research-terms research/Marfan_Syndrome-deep-research-falcon.md
#   # non-destructive preview to stdout, or JSON for tooling:
#   scripts/run_deep_research_client.sh validate-terms research/Foo.md
#   scripts/run_deep_research_client.sh validate-terms research/Foo.md --json out.json
#   # re-read an already-checked report without touching the network:
#   just validate-research-terms research/Foo.md --offline
#
# Accepts a glob, but prefer one report at a time, as you come to curate it.
#
# Term-check a deep-research report that already exists on disk.
[group('Research')]
validate-research-terms +args:
    {{dr_client}} validate-terms \
        --cache-dir terms_cache \
        --ontology-config conf/dr_ontologies.yaml \
        --in-place \
        {{args}}

# Named Entity Confusion (NEC) preflight: verify a deep-research report is about
# the disease entity you intend to curate, by cross-checking the report's
# gene-mention frequencies and OMIM IDs against the MONDO term's canonical gene
# (issue #3889). Run this BEFORE using any DR content.
# Verdicts: PASS / WARN (contamination or OMIM mismatch) / FAIL (wrong entity —
# discard the report, do not cherry-pick) / SKIP (MONDO records no causal gene).
# Exits non-zero on FAIL, or on WARN too with --strict.
# Reads MONDO from the local build when present, otherwise from OLS (#15436);
# never downloads the build, and exits 2 only when OLS is unreachable too
# (#12687). Without hgnc.db it skips the HGNC lexicon (as --no-hgnc does) rather
# than downloading it; `just fetch-ontology-dbs hgnc` gives the sharper lexicon.
# Examples:
#   just preflight-dr research/Marfan_Syndrome-deep-research-falcon.md MONDO:0007947
#   just preflight-dr research/Foo-deep-research-falcon.md MONDO:0014572 --strict
[group('Research')]
preflight-dr report mondo *args="":
    uv run python -m dismech.preflight_dr "$1" "$2" {{args}}

# One TSV row per disorder summarizing deep-research provider coverage.
# Summary lines are prefixed with "#" so the table stays easy to grep/awk.
# Reports filed under a key that is no disorder slug have no row, so the
# summary lists them as `# unmatched` lines, each classified: another kb
# entry, a respelled slug, a topic pass on an entry, a paper review, a stub,
# or UNKNOWN (#16581). Listing them changes no coverage figure.
# Examples:
#   just research-status
#   just research-status | grep -P '^# unmatched\t'
#   just research-status --provider openscientist
#   just research-status --missing-provider openscientist
[group('Research')]
research-status *args="":
    @uv run python scripts/deep_research_coverage.py status {{args}}

# Tally the reference-validation results already written into research/
# reports (the `reference_validation:` frontmatter that every research recipe
# has emitted since deep-research-client 0.2.9, plus the body-only section a
# retro-fitted `validate-research-reference` run leaves). Offline; reads the
# reports, never the network. Answers "how are the DR providers doing on
# citation hygiene?" (#8841) without re-resolving anything.
# Examples:
#   just dr-validation-census                       # summary + per-provider table
#   just dr-validation-census --format tsv          # one row per validated report
#   just dr-validation-census --needs-review        # list the reports flagged for a look
#
# Tally the reference-validation results recorded in research/ reports (offline)
[group('Research')]
dr-validation-census *args="":
    uv run python scripts/dr_reference_validation_census.py {{args}}

# Launch deep research for every disorder missing the requested provider.
# Use provider slugs from deep-research-client, e.g. falcon or openscientist.
# Examples:
#   just research-missing-provider openscientist --dry-run
#   just research-missing-provider openscientist --max-disorders 5 -- --param max_iterations=1
[group('Research')]
research-missing-provider provider *args="":
    @uv run python scripts/deep_research_coverage.py run-missing {{provider}} {{args}}

# List hypothesis-search coverage for mechanistic_hypotheses in disorder YAML.
# Examples:
#   just research-hypotheses
#   just research-hypotheses --disorder Long_COVID
#   just research-hypotheses --missing-provider openscientist
[group('Research')]
research-hypotheses *args="":
    @uv run python scripts/hypothesis_deep_research.py list {{args}}

# Focused deep research on one mechanistic_hypotheses entry.
# Provider slugs follow deep-research-client; edison is accepted as an alias for falcon.
# Output: kb/hypotheses/<Disorder>/<hypothesis_group_id>/<provider>.md
# Examples:
#   just research-hypothesis openscientist Long_COVID canonical_persistence_immune_model --dry-run
#   just research-hypothesis falcon Long_COVID canonical_persistence_immune_model
#   just research-hypothesis openscientist Long_COVID canonical_persistence_immune_model -- --param max_iterations=1
[group('Research')]
research-hypothesis provider disorder hypothesis_group_id *args="":
    @uv run python scripts/hypothesis_deep_research.py run {{provider}} {{disorder}} {{hypothesis_group_id}} {{args}}

# Run hypothesis-search jobs for hypotheses missing a provider.
# Examples:
#   just research-hypotheses-missing-provider openscientist --disorder Long_COVID --dry-run
#   just research-hypotheses-missing-provider falcon --max-hypotheses 3
[group('Research')]
research-hypotheses-missing-provider provider *args="":
    @uv run python scripts/hypothesis_deep_research.py run-missing {{provider}} {{args}}

# Rehydrate an existing Edison trajectory into a full research report with its
# recovered artifacts and a separate citations file using deep-research-client.
#
# Example:
#   just rehydrate-edison-trajectory 784d73d5-da42-402e-9701-6c5b44beab14 \
#       research/Alcoholic_Liver_Disease-deep-research-falcon.md
[group('Research')]
rehydrate-edison-trajectory trajectory_id output_file:
    #!/usr/bin/env bash
    set -e
    export EDISON_API_KEY="${EDISON_API_KEY:-$(cat edison_tok 2>/dev/null || true)}"
    if [ -z "$EDISON_API_KEY" ]; then
        echo "Error: EDISON_API_KEY is not set and no edison_tok file found." >&2
        exit 1
    fi
    {{dr_client}} edison-trajectory "{{trajectory_id}}" \
        --output "{{output_file}}" \
        --separate-citations "{{output_file}}.citations.md"

# Legacy helper to backfill artifacts into an existing report file while keeping
# the current report body intact.
#
# Examples:
#   just fetch-research-artifacts 0ab9e2d2-7601-4bbe-ba01-e26bfce94cfd \
#       research/Dimethylglycine_Dehydrogenase_Deficiency-deep-research-falcon.md
#   just fetch-research-artifacts <trajectory_id> research/<Disorder>-deep-research-falcon.md
[group('Research')]
fetch-research-artifacts trajectory_id research_file:
    #!/usr/bin/env bash
    set -e
    export EDISON_API_KEY="${EDISON_API_KEY:-$(cat edison_tok 2>/dev/null || true)}"
    if [ -z "$EDISON_API_KEY" ]; then
        echo "Error: EDISON_API_KEY is not set and no edison_tok file found." >&2
        exit 1
    fi
    uv run python scripts/fetch_edison_artifacts.py "{{trajectory_id}}" "{{research_file}}"

# Build an index of all deep-research artifact files across the research/ directory.
# Produces research/artifact_index.yaml and warns about any filename collisions.
[group('Research')]
index-research-artifacts:
    uv run python scripts/index_research_artifacts.py

# Fetch and cache a reference by ID
# This may be a PMID, DOI, or other supported identifier.
#
# Arguments starting with `-` are flags, not identifiers, and are passed to
# `linkml-reference-validator cache reference` (#13185):
#   just fetch-reference PMID:37711075 --force
# `--force` re-fetches a reference that is already cached. Use it only to
# upgrade an `abstract_only` record whose needed content (a phenotype table,
# functional data) is in the PMC full text. A forced re-fetch rewrites the
# frontmatter and can add hundreds of lines of body (#10460, #10736): stage
# only the `references_cache/` file you meant to upgrade, and re-run
# `just count-verified-snippets` afterwards. Structured-source prefixes
# (CGGV:, ORPHA:, ICTRP:, ...) always rebuild, so flags do not apply to them.
[group('Research')]
fetch-reference +identifiers:
    #!/usr/bin/env bash
    flags=()
    ids=()
    for arg in {{identifiers}}; do
        case "$arg" in
            -*) flags+=("$arg") ;;
            *) ids+=("$arg") ;;
        esac
    done
    if [ ${#ids[@]} -eq 0 ]; then
        echo "No reference identifier given (flags: ${flags[*]})." >&2
        exit 2
    fi
    for identifier in "${ids[@]}"; do
        echo "Fetching reference: $identifier"
        case "$identifier" in
            CIViC_EID:*|CIVIC_EID:*|civic_eid:*|CIViC_ASSERTION:*|CIVIC_ASSERTION:*|civic_assertion:*|ICTRP:*|ictrp:*|GCST:*|gcst:*|HDRUK:*|hdruk:*|PHEKB:*|phekb:*|CGGV:*|CGDS:*|ORPHA:*|Orphanet:*|ICEES:*|NCIT:*|OECDTG:*|oecdtg:*|IMPC:*)
                if [ ${#flags[@]} -gt 0 ]; then
                    echo "Note: ${flags[*]} ignored for $identifier; structured-source records are always rebuilt." >&2
                fi
                ;;
        esac
        case "$identifier" in
            CIViC_EID:*|CIVIC_EID:*|civic_eid:*|CIViC_ASSERTION:*|CIVIC_ASSERTION:*|civic_assertion:*)
                if [ ! -f data/civic/accepted_assertion_summaries.tsv ] || [ ! -f data/civic/accepted_clinical_evidence_summaries.tsv ]; then
                    uv run python -m dismech.structured_sources.cli refresh civic
                fi
                uv run python -m dismech.structured_sources.cli rebuild civic --id "$identifier"
                ;;
            ICTRP:*|ictrp:*)
                uv run python -m dismech.structured_sources.cli rebuild ictrp --id "$identifier"
                ;;
            GCST:*|gcst:*)
                uv run python -m dismech.structured_sources.cli rebuild gwas-catalog --id "$identifier"
                ;;
            HDRUK:*|hdruk:*)
                uv run python -m dismech.structured_sources.cli rebuild hdruk --id "$identifier"
                ;;
            PHEKB:*|phekb:*)
                uv run python -m dismech.structured_sources.cli rebuild phekb --id "$identifier"
                ;;
            # Structured-source prefixes have no linkml-reference-validator
            # fetcher, so handing them to `cache reference` only ever printed
            # "No source found" (#13575). Route each to its own rebuild.
            # Prefixes are matched as the serializers spell them (CGGV:, CGDS:,
            # ORPHA:/Orphanet:, ICEES:, NCIT:); a lowercase id would only
            # reach a KeyError. A requested id absent from the export makes
            # the rebuild exit 1, so this recipe fails the way it did when
            # LRV reported "No source found".
            CGGV:*)
                if [ ! -f data/clingen/gene_validity.csv ]; then
                    # A drifted-pin failure still leaves the download on disk
                    # (#10426), which is what we want: the rebuild stamps the
                    # file's own date and warns about the pin.
                    uv run python -m dismech.structured_sources.cli refresh clingen || true
                fi
                uv run python -m dismech.structured_sources.cli rebuild clingen --id "$identifier"
                ;;
            CGDS:*)
                if [ ! -f data/clingen-dosage/gene_dosage.csv ] || [ ! -f data/clingen-dosage/gene_dosage_grch38.tsv ]; then
                    uv run python -m dismech.structured_sources.cli refresh clingen-dosage || true
                fi
                uv run python -m dismech.structured_sources.cli rebuild clingen-dosage --id "$identifier"
                ;;
            ORPHA:*|Orphanet:*)
                # Every record merges five Orphadata products, so all five must
                # be present (#13941). A drifted pin fails the refresh but
                # still downloads every file, so `|| true` lets the rebuild
                # run; it stamps the files' own release date and warns. If the
                # download itself failed, the rebuild names the remedy.
                for orpha_file in en_product1.xml en_product4.xml en_product6.xml en_product9_prev.xml en_product9_ages.xml; do
                    if [ ! -f "data/orphadata/$orpha_file" ]; then
                        uv run python -m dismech.structured_sources.cli refresh orphanet || true
                        break
                    fi
                done
                uv run python -m dismech.structured_sources.cli rebuild orphanet --id "$identifier"
                ;;
            ICEES:*)
                uv run python -m dismech.structured_sources.cli rebuild icees --id "$identifier"
                ;;
            # The paragraph index is committed, so unlike the other structured
            # prefixes there is nothing to refresh and no network call: the
            # rebuild renders `data/oecd_tg/*-paragraphs.json`. The guideline PDF
            # is pinned by sha256 in that manifest and is not needed here.
            OECDTG:*|oecdtg:*)
                uv run python -m dismech.structured_sources.cli rebuild oecd-tg --id "$identifier"
                ;;
            IMPC:*)
                # One record per mouse gene (IMPC:MGI:<n>), built from the
                # three release reports pinned in data/impc/MANIFEST.yaml.
                for impc_file in genotype-phenotype-assertions-ALL.csv.gz procedureCompletenessAndPhenotypeHits.csv.gz viability.csv.gz; do
                    if [ ! -f "data/impc/$impc_file" ]; then
                        uv run python -m dismech.structured_sources.cli refresh impc
                        break
                    fi
                done
                uv run python -m dismech.structured_sources.cli rebuild impc --id "$identifier"
                ;;
            NCIT:*)
                # `rebuild ncit` opens sqlite:obo:ncit, and OAK downloads that
                # multi-hundred-MB build when it is absent (CLAUDE.md, oak_db).
                # Ask first, rather than start a download from a fetch recipe.
                if ! uv run python -c "from dismech.oak_db import local_build_present as p; raise SystemExit(0 if p('sqlite:obo:ncit') else 1)"; then
                    echo "The local NCIT build is not present; run \`just ncit-edges-refresh\` (downloads it), then \`just ncit-edges-rebuild --id $identifier\`." >&2
                    exit 1
                fi
                uv run python -m dismech.structured_sources.cli rebuild ncit --id "$identifier"
                ;;
            *)
                scripts/run_reference_validator.sh cache reference "${flags[@]}" "$identifier"
                ;;
        esac
    done

# Tag top-level PublicationReference entries with authoritative-source labels
# (GeneReviews, StatPearls). Membership is decided from the committed Bookshelf
# index (cache/bookshelf/), falling back to the citation form in the cached
# record for a chapter newer than the snapshot, and writes `tags: [<Tag>]`
# onto the matching reference entry.
# Run after adding new GeneReviews / StatPearls citations or to refresh tags.
#   just tag-references                   # tag all disorder files
#   just tag-references --dry-run         # preview without writing
#   just tag-references kb/disorders/Noonan_Syndrome.yaml
[group('Curation')]
tag-references *args="":
    uv run python scripts/tag_references.py {{args}}

# Semi-deterministic GeneReviews / StatPearls baseline check (offline). Reports,
# per entry and per collection, whether a Bookshelf chapter names the disease
# and whether it is tagged in `references:`. Exact-title and identity findings
# are deterministic; partial title matches are listed as CANDIDATE_CHAPTER for a
# reviewer to judge. Runs inside the automated PR reviewer, which cannot curl.
#   just check-genereviews kb/disorders/Asthma.yaml   # one or more files
#   just check-genereviews                             # whole KB, findings only
#   just check-genereviews --strict FILE               # exit 1 on a GeneReviews gap
#   just check-genereviews --online FILE               # also live PubMed (network)
#   just check-genereviews --format tsv                # census
[group('Curation')]
check-genereviews *args="":
    uv run python scripts/check_genereviews_baseline.py {{args}}

# Rebuild cache/bookshelf/ (every PubMed-indexed GeneReviews and StatPearls
# chapter: PMID, NBK accession, title, date) from PubMed's `<name>[book]`
# field. ~30 throttled E-utilities requests; set NCBI_API_KEY for the faster
# tier. Rows are sorted by PMID with no per-row timestamps, so the diff after a
# refresh is exactly the chapters that appeared, retired, or were renamed.
#   just refresh-bookshelf-index
[group('Curation')]
refresh-bookshelf-index *args="":
    uv run python scripts/build_bookshelf_index.py {{args}}

# Backfill missing publication titles on KB references and evidence items
# (`reference_title` on EvidenceItem, `title` on top-level PublicationReference).
# Titles are read verbatim from references_cache/ frontmatter — nothing is
# fabricated, and references with no cached title are reported, not guessed.
# Fetch any missing cache entry first with `just fetch-reference <ID>`.
#   just backfill-reference-titles                 # all of kb/
#   just backfill-reference-titles --dry-run       # preview without writing
#   just backfill-reference-titles --check         # exit 1 if any title is missing
#   just backfill-reference-titles kb/disorders/Asthma.yaml
[group('Curation')]
backfill-reference-titles *args="":
    uv run python scripts/backfill_reference_titles.py {{args}}

# Re-sync KB publication titles that have DRIFTED from their cached publication
# (the companion to backfill-reference-titles, which fills in a MISSING one).
# Uses linkml-reference-validator's own normalize_text, so cosmetic differences
# lrv tolerates are left alone. It does not consult `skip_prefixes`, so it also
# re-syncs prefixes lrv never fetches (notably DOI:) — stricter than lrv, never
# laxer. Titles are rewritten from references_cache/ frontmatter; nothing is
# invented.
# `reference_title` is lrv-checked, so a failure here is usually a wrong citation.
#   just normalize-reference-titles                 # all of kb/
#   just normalize-reference-titles --dry-run       # preview without writing
#   just normalize-reference-titles --check         # exit 1 if any title has drifted
#   just normalize-reference-titles kb/disorders/Asthma.yaml
[group('Curation')]
normalize-reference-titles *args="":
    uv run python scripts/normalize_reference_titles.py {{args}}

# Generate a COHD-based association_signals YAML block for a concept pair.
# Examples:
#   just cohd-signal --concept-a 436672 --concept-b 80502
#   just cohd-signal --query-a "disorder of copper metabolism" --query-b "osteoporosis" --show-candidates
[group('Research')]
cohd-signal *args="":
    uv run python scripts/cohd_pair_to_signal.py {{args}}

# Add a COHD association signal directly into a comorbidity YAML file.
# Examples:
#   just cohd-add-signal kb/comorbidities/com_Wilsons_Disease__Osteoporosis.yaml --concept-a 436672 --concept-b 80502 --replace-existing
#   just cohd-add-signal kb/comorbidities/com_Wilsons_Disease__Osteoporosis.yaml --query-a "disorder of copper metabolism" --query-b "osteoporosis" --show-candidates
[group('Research')]
cohd-add-signal file *args="":
    uv run python scripts/cohd_add_signal_to_comorbidity.py {{file}} {{args}}

# ============== MMRRC mouse lines ==============

# Fetch MMRRC holdings (via IMSR) and MGI's mouse->HGNC report into data/mmrrc/ (gitignored).
mmrrc-fetch *ARGS:
    uv run python scripts/mmrrc_fetch.py {{ARGS}}

# A lead generator, not curation; see the script docstring.
# Join MMRRC holdings to dismech entries: BIND / ADD / CURATE buckets per line.
mmrrc-join *ARGS:
    uv run python scripts/mmrrc_join.py {{ARGS}}

# ============== Structured-database reference sources ==============
#
# Structured sources (e.g. Orphanet) ingest a knowledge base and emit
# deterministic, line-oriented markdown into references_cache/ so curators
# can cite individual rows as evidence snippets. See
# src/dismech/structured_sources/ for the framework and CLAUDE.md for usage.

# Refresh bulk Orphadata XML files (pinned by data/orphadata/MANIFEST.yaml)
[group('Research')]
refresh-orphadata *ARGS:
    uv run python -m dismech.structured_sources.cli refresh orphanet "$@"

# Refresh ClinGen Gene-Disease Validity CSV (pinned by data/clingen/MANIFEST.yaml)
[group('Research')]
clingen-refresh *ARGS:
    uv run python -m dismech.structured_sources.cli refresh clingen "$@"

# Refresh ClinGen Dosage Sensitivity TSV (pinned by data/clingen-dosage/MANIFEST.yaml)
[group('Research')]
clingen-dosage-refresh *ARGS:
    uv run python -m dismech.structured_sources.cli refresh clingen-dosage "$@"

# Refresh CIViC accepted assertion/evidence TSVs (pinned by data/civic/MANIFEST.yaml)
[group('Research')]
civic-refresh:
    uv run python -m dismech.structured_sources.cli refresh civic

# Refresh curated gene-set GO interpretations + membership (pinned by data/genesets/MANIFEST.yaml)
[group('Research')]
genesets-refresh:
    uv run python -m dismech.structured_sources.cli refresh mygeneset

# Rebuild every references_cache/ORPHA_*.md from current bulk XML
# Use --id to limit to specific ORPHA codes.
[group('Research')]
structured-rebuild-orphanet *args="":
    uv run python -m dismech.structured_sources.cli rebuild orphanet {{args}}

# Enumerate and classify the publications Orphanet *recites* on the
# prevalence/epidemiology rows the KB imports -- a citation that today survives
# only as display text inside `snippet` (#7518). Offline and deterministic;
# regenerates research/orphanet_prevalence_source_audit.md in place.
# Not every recited token is a publication: `_clean_source()` discards Orphadata's
# source tag, so years, ISBNs and DOI fragments reach the cache wearing a `PMID:`
# prefix. Add --format tsv/summary, or --strict to fail on a flagged token.
[group('Research')]
orphanet-prevalence-source-audit *args="":
    uv run python scripts/orphanet_prevalence_source_audit.py {{args}}

# Rebuild every references_cache/CGGV_*.md from current ClinGen CSV
# Use --id to limit to specific CGGV assertion IDs.
[group('Research')]
clingen-rebuild *args="":
    uv run python -m dismech.structured_sources.cli rebuild clingen {{args}}

# Rebuild every references_cache/CGDS_*.md from current ClinGen Dosage TSV
# Use --id to limit to specific CGDS or HGNC identifiers.
[group('Research')]
clingen-dosage-rebuild *args="":
    uv run python -m dismech.structured_sources.cli rebuild clingen-dosage {{args}}

# Rebuild every references_cache/CIVIC_*.md from current CIViC TSVs
# Use --id to limit to specific CIVIC_EID or CIVIC_ASSERTION identifiers.
[group('Research')]
civic-rebuild *args="":
    uv run python -m dismech.structured_sources.cli rebuild civic {{args}}

# Rebuild every references_cache/MYGENESET_*.md from current interpretations + membership
# Use --id to limit to specific gene-set ids (e.g. KEGG_ASTHMA or MYGENESET:KEGG_ASTHMA).
[group('Research')]
genesets-rebuild *args="":
    uv run python -m dismech.structured_sources.cli rebuild mygeneset {{args}}

# List the first N gene-set identifiers available to ingest
[group('Research')]
genesets-list limit="50":
    uv run python -m dismech.structured_sources.cli list mygeneset --limit {{limit}}

# Align a gene set's curated BPs to a disorder's pathograph BPs (hierarchy-aware, role-weighted)
# e.g. `just genesets-align Asthma KEGG_ASTHMA`
[group('Research')]
genesets-align disease gene_set:
    uv run python -m dismech.structured_sources.cli align {{disease}} {{gene_set}}

# Align every disease-context gene set to its dismech disorder (by MONDO) — catalog-wide audit
[group('Research')]
genesets-align-all *args="":
    uv run python -m dismech.structured_sources.cli align-all {{args}}

# Refresh ICEES KG node/edge JSON-Lines (pinned by data/icees-kg/MANIFEST.yaml)
[group('Research')]
icees-refresh:
    uv run python -m dismech.structured_sources.cli refresh icees

# Pre-fetch raw IEMbase browse + per-disease JSON into data/iembase/ (gitignored).
[group('Research')]
iembase-prefetch *args="":
    uv run python scripts/fetch_iembase_diseases.py {{args}}

# Map cached IEMbase disease JSON to local DisMech disease/subtype entries.
[group('Research')]
iembase-map *args="":
    uv run python scripts/map_iembase_to_dismech.py {{args}}

# Rebuild every references_cache/ICEES_*.md from the current ICEES KG snapshot.
# Use --id to limit to a specific ICEES pair id or a "CURIE,CURIE" disease pair.
[group('Research')]
icees-rebuild *args="":
    uv run python -m dismech.structured_sources.cli rebuild icees {{args}}

# List the first N ICEES KG disease-pair identifiers
[group('Research')]
icees-list limit="20":
    uv run python -m dismech.structured_sources.cli list icees --limit {{limit}}

# Download the ZFIN tables pinned in data/zfin/MANIFEST.yaml and verify them.
# ZFIN serves unversioned URLs, so the pin WILL drift at the next ZFIN load;
# --repin accepts the new one and rewrites the checksums. --offline verifies
# what is already on disk.
[group('Research')]
zfin-refresh *ARGS:
    uv run python scripts/zfin_refresh.py {{ARGS}}

# Which ZFIN fish records could a dismech zebrafish animal model map to?
# `model_mappings` wants one of ~56,000 fish; the publication the model already
# cites is what narrows them, so pass --pmid, optionally with --gene.
#   just zfin-fish-candidates --pmid 28681861 --gene mymk
# Reports candidates only; a candidate is a lead, never a mapping.
[group('Research')]
zfin-fish-candidates *ARGS:
    uv run python scripts/zfin_fish_candidates.py {{ARGS}}

# Refresh the IMPC release reports (pinned by data/impc/MANIFEST.yaml).
# --repin records new checksums after the manifest URLs move to a new release.
[group('Research')]
impc-refresh *ARGS:
    uv run python -m dismech.structured_sources.cli refresh impc {{ARGS}}

# Rebuild references_cache/IMPC_MGI_*.md. Pass --id IMPC:MGI:<n> (repeatable);
# with no --id this writes a record for every IMPC gene, which is not what the
# committed cache holds, so rebuild the cited genes only:
#   just impc-rebuild --id IMPC:MGI:1353510
[group('Research')]
impc-rebuild *args="":
    uv run python -m dismech.structured_sources.cli rebuild impc {{args}}

# List the first N IMPC gene identifiers in the pinned release
[group('Research')]
impc-list limit="20":
    uv run python -m dismech.structured_sources.cli list impc --limit {{limit}}

# Refresh STRchive loci JSON (pinned by data/strchive/MANIFEST.yaml)
[group('Research')]
strchive-refresh:
    uv run python -m dismech.structured_sources.cli refresh strchive

# Rebuild every references_cache/STRCHIVE_*.md from the current STRchive snapshot.
# Use --id STRCHIVE:<locus> (e.g. STRCHIVE:SCA3_ATXN3) to limit to one locus.
[group('Research')]
strchive-rebuild *args="":
    uv run python -m dismech.structured_sources.cli rebuild strchive {{args}}

# List the first N STRchive tandem-repeat locus identifiers
[group('Research')]
strchive-list limit="20":
    uv run python -m dismech.structured_sources.cli list strchive --limit {{limit}}
# Fetch WHO ICTRP trial registration record(s) into references_cache/.
# Covers every ICTRP primary registry (ChiCTR, ISRCTN, EUCTR, JPRN, CTRI, ...)
# so a non-ClinicalTrials.gov trial can be cited as ICTRP:<TrialID>.
#   just ictrp-fetch ChiCTR2100045397 ISRCTN67795930
[group('Research')]
ictrp-fetch +identifiers:
    #!/usr/bin/env bash
    set -euo pipefail
    for identifier in "$@"; do
        uv run python -m dismech.structured_sources.cli rebuild ictrp --id "$identifier"
    done

# Refresh every cached references_cache/ICTRP_*.md from the ICTRP portal.
# Use --id to restrict to specific trial identifiers.
[group('Research')]
ictrp-rebuild *args="":
    uv run python -m dismech.structured_sources.cli rebuild ictrp {{args}}

# List the trial identifiers already cached from WHO ICTRP
[group('Research')]
ictrp-list limit="20":
    uv run python -m dismech.structured_sources.cli list ictrp --limit {{limit}}

# Fetch NHGRI-EBI GWAS Catalog study record(s) into references_cache/, so a
# study's association rows can be quoted as evidence citing GCST:<accession>.
# Accepts GCST:GCST90476178, GCST90476178 or a bare number.
#   just gwas-catalog-fetch GCST90476178 GCST90258638
[group('Research')]
gwas-catalog-fetch +identifiers:
    #!/usr/bin/env bash
    set -euo pipefail
    for identifier in "$@"; do
        uv run python -m dismech.structured_sources.cli rebuild gwas-catalog --id "$identifier"
    done

# Refresh every cached references_cache/GCST_*.md from the GWAS Catalog API.
# Use --id to restrict to specific accessions.
[group('Research')]
gwas-catalog-rebuild *args="":
    uv run python -m dismech.structured_sources.cli rebuild gwas-catalog {{args}}

# List the study accessions already cached from the GWAS Catalog
[group('Research')]
gwas-catalog-list limit="20":
    uv run python -m dismech.structured_sources.cli list gwas-catalog --limit {{limit}}

# Fetch EPA's ToxCast/Tox21 assay-endpoint annotations into data/toxcast/.
# These describe what each assay measures — intended gene target, target family,
# biological process, species, tissue, method and signal direction — and are the
# input to the assay-to-pathograph-node mapping work in issue #12858. Chemical
# hit-calls are NOT fetched; those stay with #12682.
# Requires CTX_API_KEY (free, from ccte_api@epa.gov). Pass --force to refetch,
# --summary to describe what is already cached.
[group('Research')]
toxcast-refresh *args="":
    uv run python -m dismech.toxcast_assays {{args}}

# How far ToxCast assay endpoints reach into the pathograph: endpoints whose
# declared gene target is named by a pathophysiology node, counted by node, by
# gene and by disease (issue #12858, projects/TOXCAST.md). A shared gene is a
# candidate, never a mapping. Offline and report-only once `just toxcast-refresh`
# has cached the annotations; exits 2 naming that recipe when it has not.
#
#   just toxcast-coverage
#   just toxcast-coverage --format tsv --table targets   # or nodes, endpoints, diseases
#   just toxcast-coverage --json
#   just toxcast-coverage --check-symbols                # needs the local HGNC build
#   just toxcast-coverage --out docs/reports/toxcast-pathograph-coverage-<date>.md
[group('Research')]
toxcast-coverage *args="":
    uv run python scripts/toxcast_pathograph_coverage.py "$@"

# Turn the Complement-ARIE Landscape Analysis "Q&A-Question Details" download
# into papers.tsv, answers.jsonl and questions.tsv beside it. The download is
# ~128 MB and not committed: fetch it from the dashboard named in
# data/complement-arie/MANIFEST.yaml. The script checks its sha256 against the
# manifest and stops on a mismatch (--no-verify to parse another snapshot).
# See docs/reports/complement-arie-landscape-analysis-2026-10-30.md.
[group('Research')]
complement-arie-parse *args:
    uv run python scripts/complement_arie_landscape.py "$@"

# How far the DNT in vitro battery's endpoints reach into the pathograph: the 17
# distinct processes of DNT-IVB v1.0 and v2.0 (doi:10.3389/ftox.2024.1359507),
# matched against pathophysiology and phenotype node names, counted by node, by
# entry and by whether a model is linked. Lexical matching, never a mapping:
# dismech records no crosswalk to this battery. Offline and report-only.
#
#   just dnt-ivb-coverage
#   just dnt-ivb-coverage --format tsv --table nodes     # or summary
#   just dnt-ivb-coverage --json
#   just dnt-ivb-coverage --check-anchors pages          # needs a rendered pages/ tree
#   just dnt-ivb-coverage --out docs/reports/dnt-ivb-pathograph-coverage-<date>.md
[group('Research')]
dnt-ivb-coverage *args="":
    uv run python scripts/dnt_ivb_coverage.py "$@"

# Report non-ClinicalTrials.gov registry identifiers in the KB and whether each
# is citable as ICTRP:<TrialID>. Add --strict to fail on uncited identifiers.
[group('Research')]
ictrp-audit *args="":
    uv run python -m dismech.ictrp_audit {{args}}

# List the first N ClinGen Gene-Disease Validity assertion IDs
[group('Research')]
clingen-list limit="20":
    uv run python -m dismech.structured_sources.cli list clingen --limit {{limit}}

# List the first N ClinGen Dosage Sensitivity gene IDs
[group('Research')]
clingen-dosage-list limit="20":
    uv run python -m dismech.structured_sources.cli list clingen-dosage --limit {{limit}}

# Audit ClinGen Gene-Disease Validity coverage in disorder YAML
[group('Research')]
clingen-audit-yaml *args="":
    uv run python -m dismech.structured_sources.cli clingen-audit-yaml {{args}}

# List the first N identifiers from a structured source
[group('Research')]
structured-list source="orphanet" limit="20":
    uv run python -m dismech.structured_sources.cli list {{source}} --limit {{limit}}

# Ensure the OAK-managed NCIT SQLite is present and check pinned version
# (data/ncit-edges/MANIFEST.yaml). The .db is downloaded by OAK, never committed.
[group('Research')]
ncit-edges-refresh:
    uv run python -m dismech.structured_sources.cli refresh ncit

# Rebuild every references_cache/NCIT_*.md from selected NCIT predicate edges
# (NCIT:P302 Accepted_Therapeutic_Use_For). Use --id NCIT:Cxxxx to limit.
[group('Research')]
ncit-edges-rebuild *args="":
    uv run python -m dismech.structured_sources.cli rebuild ncit {{args}}

# List the first N NCIT subjects carrying a selected predicate edge
[group('Research')]
ncit-edges-list limit="20":
    uv run python -m dismech.structured_sources.cli list ncit --limit {{limit}}

# Audit NCIT P302 (Accepted_Therapeutic_Use_For) treatment-indication coverage
# against dismech disorders. Writes a TSV; --format summary for a digest.
[group('Research')]
ncit-p302-audit *args="":
    uv run python scripts/ncit_p302_audit.py {{args}}

# Census how many references_cache/PMID_*.md files cached abstract_only are
# actually recoverable full text under the JATS extractor fix from #10876
# (issue #10878). --phase idconv|recoverability|missing-tables|summarize|all;
# missing-tables is offline and fast (the default here) -- idconv/recoverability
# hit PMC/NCBI and are resumable, and recoverability over the full PMC-linked
# set takes several hours without an NCBI_API_KEY. See docs/reports/ for the
# write-up.
[group('Research')]
abstract-only-recovery-census *args="--phase missing-tables":
    uv run python scripts/audit_abstract_only_recovery.py {{args}}

# ============== Classification Schemas ==============

classifications_dir := "src/dismech/schema/classifications"

# Validate all classification schemas (checks ontology term meanings)
[group('QC')]
validate-classifications:
    #!/usr/bin/env bash
    set -e
    echo "Validating classification schemas..."
    for f in {{classifications_dir}}/*.yaml; do
        echo "Validating: $(basename $f)"
        uv run linkml-term-validator validate-schema "$f" -c {{oak_config}}
    done
    echo "✓ All classification schemas valid!"

# Validate a single classification schema
[group('QC')]
validate-classification file:
    uv run linkml-term-validator validate-schema {{file}} -c {{oak_config}}

# Semantic YAML diff between two git refs
# Example: just sdiff main my-branch --dir kb/disorders --summary
[group('QC')]
sdiff ref_old ref_new *args="":
    uv run python -m dismech.diff git {{ref_old}} {{ref_new}} {{args}}

# ============== Epic Issue Sync ==============

# Project files are in projects/ with ALL_CAPS names (e.g., CANCER.md, NTD.md)
projects_dir := "projects"
epic_sync_script := ".claude/skills/projman/scripts/sync_epic.py"

# Push markdown project to GitHub epic issue
# Example: just epic-push NTD
[group('Projects')]
epic-push project:
    python3 {{epic_sync_script}} push {{projects_dir}}/{{project}}.md

# Pull GitHub epic issue state to markdown
# Example: just epic-pull CANCER
[group('Projects')]
epic-pull project:
    python3 {{epic_sync_script}} pull {{projects_dir}}/{{project}}.md

# Show sync status between markdown and GitHub epic
# Example: just epic-status AUTOIMMUNE
[group('Projects')]
epic-status project:
    python3 {{epic_sync_script}} status {{projects_dir}}/{{project}}.md

# List all project files
[group('Projects')]
list-projects:
    @echo "Projects in {{projects_dir}}/:"
    @ls -1 {{projects_dir}}/*.md 2>/dev/null | xargs -I {} basename {} .md | sort

# ============== Embedding Analysis ==============

embed_dir := "cache/embeddings"

# Default groups for parent-based categorization (based on actual parent values in KB)
default_parent_groups := "Autoimmune Disease,Cardiovascular Disease,Gastrointestinal Disease,Neurological Disease,Neurodegenerative Disease,Respiratory Disease,Metabolic Disease,Bacterial Infection,Musculoskeletal Disease,Liver Disease"

# Index all disorders with embeddings (requires OPENAI_API_KEY)
# Install deps first: uv sync --group embeddings
[group('Analysis')]
embed-index recreate="":
    uv run python -m dismech.embed index --output {{embed_dir}} {{ if recreate != "" { "--recreate" } else { "" } }}

# Index with parent-based grouping (for visualization)
[group('Analysis')]
embed-index-grouped:
    uv run python -m dismech.embed index --output {{embed_dir}} --recreate \
        --group-by parents \
        --groups "{{default_parent_groups}}"

# Index with custom grouping
[group('Analysis')]
embed-index-custom group_by groups:
    uv run python -m dismech.embed index --output {{embed_dir}} --recreate \
        --group-by {{group_by}} \
        --groups "{{groups}}"

# Reindex all disorders (recreate from scratch)
[group('Analysis')]
embed-reindex:
    uv run python -m dismech.embed index --output {{embed_dir}} --recreate

# Semantic search for disorders matching a query
[group('Analysis')]
embed-search query space="pathophysiology":
    uv run python -m dismech.embed search "{{query}}" --space {{space}}

# Find disorders similar to a specific disorder
[group('Analysis')]
embed-similar disorder space="pathophysiology":
    uv run python -m dismech.embed similar "{{disorder}}" --space {{space}}

# Compare pathophysiology vs phenotype similarity correlation
[group('Analysis')]
embed-compare:
    uv run python -m dismech.embed compare --output {{embed_dir}}/correlation.json

# Export pathophysiology similarity matrix to CSV
[group('Analysis')]
embed-export:
    uv run python -m dismech.embed export --output {{embed_dir}}/patho_similarities.csv --space pathophysiology

# Export phenotype similarity matrix to CSV
[group('Analysis')]
embed-export-pheno:
    uv run python -m dismech.embed export --output {{embed_dir}}/pheno_similarities.csv --space phenotypes

# Export both similarity matrices
[group('Analysis')]
embed-export-all: embed-export embed-export-pheno
    @echo "Exported similarity matrices to {{embed_dir}}/"

# Interactive UMAP/TSNE plot with proper color coding (uses dismech.embed plotly)
# This handles categorical colors correctly unlike linkml-store's plot command
[group('Analysis')]
embed-plotly method="umap" color_field="_group":
    uv run python -m dismech.embed plotly \
        --space pathophysiology \
        --method {{method}} \
        --color-field {{color_field}} \
        --output {{embed_dir}}/patho_{{method}}_{{color_field}}.html
    @echo "Plot saved to {{embed_dir}}/patho_{{method}}_{{color_field}}.html"

# Interactive UMAP plot using linkml-store (has bug with categorical colors)
# Use color_field="_group" after running embed-index-grouped
[group('Analysis')]
embed-plot method="umap" color_field="_group":
    uv run linkml-store -d {{embed_dir}}/disorders.duckdb plot multi-collection-embeddings \
        -c pathophysiology \
        -i patho_index \
        -m {{method}} \
        --color-field {{color_field}} \
        --hover-fields name,_group,category,parents \
        --width 1400 \
        --height 1000 \
        --n-neighbors 15 \
        --limit-per-collection 500 \
        -o {{embed_dir}}/patho_{{method}}.html
    @echo "Plot saved to {{embed_dir}}/patho_{{method}}.html"

# Interactive phenotype space plot with proper color coding
[group('Analysis')]
embed-plotly-pheno method="umap" color_field="_group":
    uv run python -m dismech.embed plotly \
        --space phenotypes \
        --method {{method}} \
        --color-field {{color_field}} \
        --output {{embed_dir}}/pheno_{{method}}_{{color_field}}.html
    @echo "Plot saved to {{embed_dir}}/pheno_{{method}}_{{color_field}}.html"

# Interactive UMAP plot for phenotype space using linkml-store
[group('Analysis')]
embed-plot-pheno method="umap" color_field="_group":
    uv run linkml-store -d {{embed_dir}}/disorders.duckdb plot multi-collection-embeddings \
        -c phenotypes \
        -i pheno_index \
        -m {{method}} \
        --color-field {{color_field}} \
        --hover-fields name,_group,category \
        --width 1400 \
        --height 1000 \
        --n-neighbors 15 \
        --limit-per-collection 500 \
        -o {{embed_dir}}/pheno_{{method}}.html
    @echo "Plot saved to {{embed_dir}}/pheno_{{method}}.html"

# Plot both spaces side by side
[group('Analysis')]
embed-plot-both method="umap" color_field="_group":
    uv run linkml-store -d {{embed_dir}}/disorders.duckdb plot multi-collection-embeddings \
        -c pathophysiology,phenotypes \
        -m {{method}} \
        --color-field {{color_field}} \
        --hover-fields name,_group,category \
        --width 1600 \
        --height 1000 \
        --n-neighbors 15 \
        --limit-per-collection 500 \
        -o {{embed_dir}}/combined_{{method}}.html
    @echo "Plot saved to {{embed_dir}}/combined_{{method}}.html"

# Open the interactive plot in browser (uses the properly color-coded version)
[group('Analysis')]
embed-view color_field="_group":
    open {{embed_dir}}/patho_umap_{{color_field}}.html

# Generate data for the embedding explorer app (requires embeddings to be indexed first)
[group('Analysis')]
embed-app-data:
    uv run python -m dismech.embed app-data --output app/embeddings/data.js
    @echo "App data generated at app/embeddings/data.js"

# Open the embedding explorer app in browser
[group('Analysis')]
embed-app:
    open app/embeddings/index.html

# Serve the embedding explorer app locally (with live reload)
[group('Analysis')]
embed-serve:
    @echo "Starting local server at http://localhost:8001/app/embeddings/"
    uv run python -m http.server 8001

# Rebuild everything for the embedding explorer app (run when YAML files change)
# Requires OPENAI_API_KEY for embedding generation
[group('Analysis')]
embed-all:
    @echo "=== Rebuilding embedding explorer ==="
    @echo "Step 1: Re-indexing embeddings (this calls OpenAI API)..."
    just embed-index-grouped
    @echo "Step 2: Generating app data..."
    just embed-app-data
    @echo "=== Done! Open app/embeddings/index.html ==="

# Index individual pathophysiology mechanisms (for mechanism comparison browser)
[group('Analysis')]
embed-index-mechanisms:
    uv run python -m dismech.embed index-mechanisms --output {{embed_dir}} --recreate \
        --group-by parents \
        --groups "{{default_parent_groups}}"

# Export data for mechanisms comparison browser
[group('Analysis')]
embed-mechanisms-data:
    uv run python -m dismech.embed mechanisms-data --output app/embeddings/mechanisms_data.js

# Open mechanisms comparison browser
[group('Analysis')]
embed-mechanisms-app:
    @echo "Open app/embeddings/mechanisms.html in your browser"
    @echo "Or start server: just embed-serve"

# Rebuild mechanisms browser (index + export data)
[group('Analysis')]
embed-mechanisms-all:
    @echo "=== Building mechanism comparison browser ==="
    @echo "Step 1: Indexing individual mechanisms..."
    just embed-index-mechanisms
    @echo "Step 2: Generating browser data..."
    just embed-mechanisms-data
    @echo "=== Done! Open app/embeddings/mechanisms.html ==="

# ============== Reactome Pathways ==============

reactome_dir := "pathways/reactome"

# Fetch Reactome disease pathway data for a single disease
# Examples:
#   just reactome-fetch "cystic fibrosis"
#   just reactome-fetch DOID:13636
#   just reactome-fetch "chronic myeloid leukemia" --format md
[group('Reactome')]
reactome-fetch query *args="":
    uv run python scripts/fetch_reactome_disease.py "{{query}}" {{args}}

# Fetch Reactome data for all diseases overlapping with dismech KB
[group('Reactome')]
reactome-fetch-all:
    uv run python scripts/fetch_reactome_disease.py --all-overlap

# List cached Reactome disease files
[group('Reactome')]
reactome-list:
    @echo "Cached Reactome disease pathways:"
    @ls {{reactome_dir}}/*.yaml 2>/dev/null | grep -q . \
      && ls -1 {{reactome_dir}}/*.yaml | xargs -I {} basename {} .yaml | sort \
      || echo "  (none yet — run 'just reactome-fetch-all')"

# Show Reactome summary for a disease (prints to stdout)
[group('Reactome')]
reactome-show query:
    uv run python scripts/fetch_reactome_disease.py "{{query}}" --format md -o /dev/stdout

# Normalize all term and enum cache files for deterministic diffs
# Sorts term caches by CURIE (via linkml-term-validator migrate-cache)
# and sorts enum membership caches by CURIE.
# See: https://github.com/linkml/linkml-term-validator/issues/15
[group('QC')]
normalize-cache:
    #!/usr/bin/env bash
    set -e
    echo "Normalizing term caches..."
    uv run linkml-term-validator migrate-cache --cache-dir cache --sort-only
    echo "Normalizing enum caches..."
    mkdir -p tmp
    tmp_dir=$(mktemp -d tmp/dismech_enum_cache.XXXXXX)
    trap 'rm -rf "$tmp_dir"' EXIT
    for f in cache/enums/*.csv; do
        header=$(head -1 "$f")
        tmp="$tmp_dir/$(basename "$f")"
        tail -n+2 "$f" | grep -E '^[A-Za-z][A-Za-z0-9_.-]*:[A-Za-z0-9_./-]+$' | LC_ALL=C sort -u > "$tmp"
        echo "$header" > "$f"
        cat "$tmp" >> "$f"
    done
    echo "✓ All caches normalized"

# Run `normalize-cache` only if something under cache/ changed since `stamp`
# was created (`mktemp tmp/dismech_cache_stamp.XXXXXX` at the top of the calling
# recipe). The term validator writes to cache/ only when it learns a new term,
# so on a typical single-entry run nothing changed and the ~3 s re-sort of every
# cache file is skipped.
#
# What this gives up: before, every `validate*` run re-sorted the caches whether
# or not it had touched them, which quietly repaired ordering broken some other
# way, most often by a merge of two branches that each appended rows to the same
# cache file. That case is no longer self-healed here. Ordering is gated by
# `check-cache-order`, which is in `qc` and runs whole-tree in CI (#7753);
# `check-term-cache-integrity` checks row structure, not order. Run
# `just normalize-cache` by hand after such a merge. A missing or unreadable
# stamp falls back to normalizing, so a degraded run fails safe. (#11005)
[private]
_normalize-cache-if-changed stamp:
    #!/usr/bin/env bash
    set -e
    if [ ! -f "{{stamp}}" ]; then
        echo "No cache stamp at '{{stamp}}'; normalizing caches to be safe"
        just normalize-cache
    elif [ -n "$(find cache -type f -newer "{{stamp}}" -print -quit)" ]; then
        just normalize-cache
    else
        echo "Caches unchanged since validation started; skipping normalize-cache"
    fi
# Compare dismech phenotypes against OMIM/Orphanet for a single disease
[group('Analysis')]
d2p-compare disease:
    uv run python -m dismech.compare.d2p compare "{{disease}}"

# Compare all diseases in the KB against OMIM/Orphanet
[group('Analysis')]
d2p-compare-all:
    uv run python -m dismech.compare.d2p compare-all

# Compare with JSON output
[group('Analysis')]
d2p-compare-json disease:
    uv run python -m dismech.compare.d2p compare "{{disease}}" --format json

# Audit one disease for source-backed phenotype gaps, evidence gaps, and pathograph-link gaps
[group('Analysis')]
d2p-audit disease:
    uv run python -m dismech.compare.d2p audit "{{disease}}"

# Audit genetic diseases for phenotype completeness; use ARGS for --limit/--audit-dir/--resume/--format/--output
[group('Analysis')]
d2p-audit-genetic *ARGS:
    uv run python -m dismech.compare.d2p audit-all --genetic-only {{ARGS}}

# Compare G2P gene assertions against dismech for a single gene
[group('Analysis')]
g2p-compare gene:
    uv run python -m dismech.compare.g2p compare "{{gene}}"

# Compare multiple G2P genes against dismech
[group('Analysis')]
g2p-compare-all *genes:
    uv run python -m dismech.compare.g2p compare-all {{genes}}

# Compare the full current G2P release against dismech
[group('Analysis')]
g2p-compare-release:
    uv run python -m dismech.compare.g2p compare-all --all-genes

# Export actionable row-level triage for the full current G2P release
[group('Analysis')]
g2p-compare-release-triage:
    uv run python -m dismech.compare.g2p compare-all --all-genes --format tsv --actionable-only

# Compare G2P with JSON output
[group('Analysis')]
g2p-compare-json gene:
    uv run python -m dismech.compare.g2p compare "{{gene}}" --format json

# Run causal perturbation analysis on a disorder
# Examples:
#   just perturb kb/disorders/CKD-Mineral_Bone_Disorder.yaml --gene CASR --effect LoF
#   just perturb kb/disorders/CKD-Mineral_Bone_Disorder.yaml --all
[group('Analysis')]
perturb file *args="":
    uv run python -m dismech.perturb {{file}} {{args}}

# Export dismech-perturb model configs as SED-ML / COMBINE archives, so any
# SED-ML-capable engine (COPASI, tellurium, VCell, runBioSimulations, ...) can
# run a dismech scenario. Writes exports/sedml/<model_id>/ (committed) and,
# with --omex, the zipped exports/sedml/<model_id>.omex (derived, gitignored).
# Examples:
#   just sedml-export
#   just sedml-export --id urate_homeostasis --omex
[group('Analysis')]
sedml-export *args="":
    uv run python -m dismech.perturb.sedml_export {{args}}

# Run every dismech-perturb scenario and persist the results (final observable
# values, fold change vs baseline, and the HP phenotypes the curated thresholds
# activate) to exports/model_runs/<model_id>.json. Derived artifact, committed
# so the disorder pages can render it; regenerate rather than hand-edit.
# Requires tellurium: uv pip install tellurium
[group('Analysis')]
gen-model-results *args="":
    uv run python -m dismech.perturb.results_export {{args}}

# --- Flux-balance models of inborn errors (docs/flux-balance-models.md) ---
# COBRApy needs pandas 2, so it is layered over the environment for the recipes
# that solve a model instead of being locked for everything else.
cobra := "cobra==0.32.1"
highs := "highspy==1.16.1"

# Download the pinned Recon3D and Human-GEM files (gitignored)
[group('Analysis')]
fba-fetch:
    uv run dismech fba fetch

# Count the inborn errors in kb/ and how much of them Recon3D can represent
[group('Analysis')]
fba-coverage *args="":
    uv run dismech fba coverage {{args}}

# Export gene, disease, biomarker, direction and KB reference as a table
[group('Analysis')]
fba-gold-standard *args="":
    uv run dismech fba gold-standard {{args}}

# Predict each pilot gene's biomarkers -> exports/fba_runs/Recon3D.json (~1 min)
#   just fba-run
#   just fba-run --healthy-fraction 0.5     # try a setting; prints, writes nothing
[group('Analysis')]
fba-run *args="":
    uv run --with {{cobra}} dismech fba run {{args}}

# Predict every scorable inborn error on Recon3D and Human-GEM, against random
# genes -> exports/fba_survey/. Tens of thousands of solves: minutes, not seconds.
[group('Analysis')]
fba-survey *args="":
    uv run --with {{highs}} dismech fba survey {{args}}

# Rewrite the leads table after rewording conf/fba_curation_leads.yaml, in seconds.
# A new gene, metabolite or direction needs `just fba-survey` instead.
[group('Analysis')]
fba-refresh-leads:
    uv run dismech fba refresh-leads

# Check that each reviewed curation lead still quotes the reference it cites
[group('Analysis')]
fba-check-leads:
    uv run dismech fba check-leads

# Check that the KB records models/Recon3D/fba.yaml cites still say what it says
[group('Analysis')]
fba-check *args="":
    uv run dismech fba check {{args}}

# Tests and doctests of the flux-balance code, on a toy model; seconds, offline
[group('Analysis')]
test-fba *args="":
    uv run --with {{cobra}} --with {{highs}} pytest --doctest-modules src/dismech/fba tests/test_fba.py tests/test_fba_survey.py {{args}}

# Verify every repository-authored model (models/<id>/spec.yaml + run.py) has
# current committed results: runs each run.py --check. Seconds, offline.
[group('Analysis')]
check-authored-models:
    #!/usr/bin/env bash
    set -euo pipefail
    status=0
    for spec in models/*/spec.yaml; do
        dir=$(dirname "$spec")
        uv run python "$dir/run.py" --check || status=1
    done
    exit $status

# Check the exported archives reproduce dismech-perturb's own numbers by
# running each .omex through tellurium's SED-ML interpreter and diffing.
# Requires tellurium: uv pip install tellurium
[group('Analysis')]
verify-sedml-export *args="":
    uv run python scripts/verify_sedml_export.py {{args}}

# ============== Agent Helper Commands ==============
# These commands help Claude Code agents explore the KB without requiring
# manual permission approvals for common lookup patterns.

# Check if a disorder exists (case-insensitive partial match)
# Example: just find-disorder kleefstra
[group('KB')]
find-disorder pattern:
    @for f in {{kb_dir}}/*.yaml; do basename "$f" .yaml; done | grep -i "{{pattern}}" || echo "No match found for '{{pattern}}'"

# Show how a specific YAML field is used across existing disorder files
# Example: just show-field-pattern genetic gene_term
#          just show-field-pattern treatments treatment_term
[group('KB')]
show-field-pattern section field:
    #!/usr/bin/env bash
    echo "Pattern for '{{field}}' in '{{section}}' section:"
    count=0
    for f in {{kb_dir}}/*.yaml; do
        # Extract lines from the target section (top-level key) then grep within it
        section_text=$(sed -n '/^{{section}}:/,/^[a-z_]*:/{ /^[a-z_]*:/!p; /^{{section}}:/p; }' "$f" 2>/dev/null)
        match=$(echo "$section_text" | grep -FA6 "{{field}}:" 2>/dev/null | head -7)
        if [ -n "$match" ]; then
            echo "--- $(basename $f) ---"
            echo "$match"
            echo ""
            count=$((count+1))
            if [ $count -ge 3 ]; then
                break
            fi
        fi
    done

# Find cached references matching a pattern (PMID, DOI, keyword)
# Example: just find-cached-refs kleefstra
#          just find-cached-refs 16826528
[group('Research')]
find-cached-refs pattern:
    @ls -1 references_cache/*.md 2>/dev/null | grep -i "{{pattern}}" || echo "No cached refs matching '{{pattern}}'"

# Check if deep research exists for a disorder
# Example: just check-research Kleefstra_Syndrome
[group('Research')]
check-research disorder:
    @ls -1 research/{{disorder}}* 2>/dev/null || echo "No research files found for '{{disorder}}'"

# List all available deep research files
[group('Research')]
list-research:
    @for f in research/*-deep-research-*.md; do [ -f "$f" ] && basename "$f"; done | grep -v '\.citations\.md$$' | sort || echo "No research files found"

# Generate a deterministic Europe PMC literature-scan packet for recent papers
[group('Research')]
literature-scan days='7' max_records='100':
    uv run python scripts/literature_scan.py --days {{days}} --max-records {{max_records}}

# Packet of papers indexed recently that cite references KB entries already use.
# Pass entry stems to scan only those, e.g. `just citation-scan 7 Asthma Marfan_Syndrome`
[group('Research')]
citation-scan days='7' *entries:
    uv run python scripts/citation_scan.py --days {{days}} {{entries}}

# Generate a deterministic Europe PMC mechanistic knowledge-gap scan packet
[group('Research')]
knowledge-gap-scan days='7' max_records='200':
    uv run python scripts/knowledge_gap_scan.py --days {{days}} --max-records {{max_records}}

# Generate a mechanistic knowledge-gap scan packet for an explicit publication-date range
[group('Research')]
knowledge-gap-scan-range date_from date_to max_records='200':
    uv run python scripts/knowledge_gap_scan.py --date-from {{date_from}} --date-to {{date_to}} --max-records {{max_records}}

# Generate a disorder review report (markdown + PDF) for expert review
# Example: just disorder-report kb/disorders/Kleefstra_Syndrome.yaml
# Output: Kleefstra_Syndrome_review.md and Kleefstra_Syndrome_review.pdf
[group('Pages')]
disorder-report file:
    #!/usr/bin/env bash
    set -e
    mkdir -p reports
    stem=$(basename "{{file}}" .yaml)
    md_out="reports/${stem}_review.md"
    pdf_out="reports/${stem}_review.pdf"
    echo "Generating review report for {{file}}..."
    uv run python scripts/render_review_pdf.py "{{file}}" --md-only -o "$md_out"
    echo "  Markdown: $md_out"
    if command -v pandoc >/dev/null 2>&1; then
        pandoc "$md_out" -o "$pdf_out" --pdf-engine=xelatex \
            -V geometry:margin=2.5cm -V geometry:bottom=3cm -V fontsize=11pt \
            -V mainfont="Palatino" -V monofont="Menlo" \
            --include-in-header=scripts/pdf_header.tex 2>/dev/null
        echo "  PDF: $pdf_out"
    else
        echo "  (pandoc not found — skipping PDF generation)"
    fi

# ============== Scheduled-workflow cron profiles ==============

# List the available cron cadence profiles and show the active one.
[group('Cron profiles')]
cron-profiles:
    uv run python scripts/apply_cron_profile.py --list

# Show what a profile would change without writing anything.
# Example: just cron-profile-preview fast
[group('Cron profiles')]
cron-profile-preview name:
    uv run python scripts/apply_cron_profile.py {{name}} --dry-run

# Apply a cron cadence profile to the scheduled workflows and commit.
# Example: just cron-profile slow
[group('Cron profiles')]
cron-profile name:
    uv run python scripts/apply_cron_profile.py {{name}}

# ============== Deterministic PR auto-merge (pr-shepherd closing step) ==============

# Report which open PRs the pr-shepherd auto-merge sweep would squash-merge:
# approved, not human-assigned, conflict-free, green, and older than `days`.
# Example: just auto-merge-preview 3
[group('Auto-merge')]
auto-merge-preview days='3':
    uv run --no-project python scripts/auto_merge_ready_prs.py \
        --repo "$(gh repo view --json nameWithOwner -q .nameWithOwner)" \
        --min-age-days {{days}} --dry-run

# Preview failed review Action retries without changing any workflow runs.
[group('Auto-merge')]
review-retry-preview:
    uv run --no-project python scripts/retry_failed_reviews.py \
        --repo "$(gh repo view --json nameWithOwner -q .nameWithOwner)" --dry-run

# ============== Phenoagent: case-to-disease matching ==============

# Step 1 - Deterministic init: build an initial matching YAML from a phenopacket
# and a single dismech disease (slug, MONDO id, name, or YAML path).
# Example: just matching-init tests/phenoagent/data/phenopackets/PMID_35451551_proband.min.json Fanconi_Anemia
[group('Phenoagent')]
matching-init phenopacket disease *flags:
    uv run python -m phenoagent.matching_cli {{phenopacket}} {{disease}} {{flags}}

# Step 2 - Agentic explanation loop: run init, then drive cyberian + Claude to
# fill explanations for every non-exact row (requires cyberian + a running agent
# server on --host/--port). Add --dry-run to print the cyberian command only.
# Example: just matching-agent tests/phenoagent/data/phenopackets/PMID_35451551_proband.min.json Fanconi_Anemia --dry-run
[group('Phenoagent')]
matching-agent phenopacket disease *flags:
    uv run python -m phenoagent.cyberian_wrapper {{phenopacket}} {{disease}} {{flags}}

# Step 3 - Match-aware causal graph: render an HTML report (embedded Mermaid +
# metadata) from a dismech disease model and a matching report YAML.
# Example: just matching-graph Fanconi_Anemia output/matching/<case>__Fanconi_Anemia.yaml
[group('Phenoagent')]
matching-graph disease matching_report *flags:
    uv run python -m phenoagent.match_graph {{disease}} {{matching_report}} {{flags}}

# Step 4 - Deterministic phenopacket match-quality eval against dismech disorders.
# Defaults to the bundled fixtures; pass a phenopacket-store checkout to scale up.
# Example: just phenopacket-eval
# Example: just phenopacket-eval projects/PHENOPACKETS/files/phenopacket-store
[group('Phenoagent')]
phenopacket-eval paths="tests/phenoagent/data/phenopackets":
    uv run python -m phenoagent.eval {{paths}} --json workdirs/eval/phenopacket-eval.json --markdown workdirs/eval/phenopacket-eval.md

# Audit disease assertion/snippet pairs with Jev; CSVs in reports/jev-audit.
# Example: just jev-audit --section phenotypes --limit 20
[positional-arguments]
jev-audit *args:
    uv run python -m dismech.classifier.audit "$@"

# Preview new issues from the latest published Jev queue; no API inference.
[positional-arguments]
plan-eval-issues n="5":
    uv run --no-project --with click --with httpx --with pyyaml python scripts/jev_recuration_issues.py --limit "$1"

# Create up to N issues, skipping diseases with an open or closed intake issue.
[positional-arguments]
enqueue-eval-issues n="5":
    uv run --no-project --with click --with httpx --with pyyaml python scripts/jev_recuration_issues.py --limit "$1" --apply

# Inventory every assertion without paid API calls.
[positional-arguments]
jev-audit-inventory *args:
    uv run python -m dismech.classifier.audit --dry-run --output reports/jev-inventory "$@"

# Regenerate CSVs from saved results, optionally combining CI shards.
[positional-arguments]
jev-audit-report output="reports/jev-audit" *args:
    uv run python -m dismech.classifier.audit_report "$@"

# Import saved assessments and reconcile historical active flags without API calls.
[positional-arguments]
jev-audit-cache *args:
    uv run python -m dismech.classifier.cache "$@"

# ============== Curation-donation schedule (/donate-curation) ==============

# Expand .claude/schedule-config.yaml (or another path) into its UTC cron(s),
# expiry, self-disable flag, and DST-transition dates -- the deterministic core
# of the /donate-curation skill. Pass --now to pin a reference instant.
# Example: just schedule-expand
# Example: just schedule-expand .claude/schedule-config.yaml --now 2026-07-15T09:00:00
[group('Schedule')]
schedule-expand config=".claude/schedule-config.yaml" *flags:
    uv run python -m dismech.schedule --config {{config}} {{flags}}

# ============== OECD Test Guideline extraction (#16338) ==============

# Rebuild the paragraph index for a Test Guideline PDF. The PDF is not committed;
# `data/oecd_tg/MANIFEST.yaml` pins the bytes the committed index was built from.
# Extraction uses pypdf's layout mode: the default mode inserts spaces inside words
# on this document, which would make every quote unusable as a verbatim quote.
extract-oecd-tg pdf out="data/oecd_tg/tg442d-paragraphs.json":
    @uv run python scripts/extract_oecd_tg.py {{pdf}} --out {{out}}

# Each quote must be a real substring of the paragraph it cites. This cannot tell
# whether a quote supports the value it is attached to -- a verbatim quote cited for a
# claim it does not make passes, and that needs a reader. Pass no --records to report
# on the index alone.
# Check extracted Test Guideline facts against the paragraphs they cite
check-tg-extraction *args="":
    @uv run python scripts/check_tg_extraction.py {{args}}

# Rebuild references_cache/OECDTG_*.md from the committed paragraph indexes, so a KB
# entry can cite `OECDTG:442D` and quote a paragraph. Offline and deterministic: the
# index is committed, the PDF is not needed, and re-running changes nothing unless the
# index did. Commit the cache file alongside the entry that cites it.
oecd-tg-rebuild *args="":
    @uv run python -m dismech.structured_sources.cli rebuild oecd-tg {{args}}

# Which Test Guidelines have a quotable record
oecd-tg-list:
    @uv run python -m dismech.structured_sources.cli list oecd-tg
