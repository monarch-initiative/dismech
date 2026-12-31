"""Top-level CLI entry points for dismech utilities."""

from __future__ import annotations

from pathlib import Path

import typer

from dismech.claims import (
    default_claim_input_paths,
    extract_claim_rows_from_files,
    write_claim_rows,
)
from dismech.compare.support import default_kb_dir
from dismech.fba.cli import app as fba_app

app = typer.Typer(help="dismech command-line tools.")
app.add_typer(fba_app, name="fba")


@app.callback()
def app_callback() -> None:
    """Top-level dismech CLI group."""


@app.command("extract-claims")
def extract_claims_command(
    disorder_yaml: Path | None = typer.Argument(
        None,
        exists=True,
        dir_okay=False,
        readable=True,
        resolve_path=True,
        help="Path to a disorder YAML file.",
    ),
    all_: bool = typer.Option(
        False,
        "--all",
        help="Extract claims from every disorder YAML in the knowledge base.",
    ),
    out: Path | None = typer.Option(
        None,
        "--out",
        "-o",
        resolve_path=True,
        help="Write CSV output to this path instead of stdout.",
    ),
    kb_dir: Path = typer.Option(
        ...,
        "--kb-dir",
        default_factory=default_kb_dir,
        exists=True,
        file_okay=False,
        dir_okay=True,
        resolve_path=True,
        help="Directory containing disorder YAML files for --all mode.",
    ),
) -> None:
    """Extract disease claims and their evidence as flat CSV rows."""
    if all_ == (disorder_yaml is not None):
        raise typer.BadParameter("Provide either a disorder YAML path or --all.")

    paths = default_claim_input_paths(kb_dir) if all_ else [disorder_yaml]
    rows = extract_claim_rows_from_files([path for path in paths if path is not None])

    if out is None:
        write_claim_rows(rows, typer.get_text_stream("stdout"))
        return

    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8", newline="") as stream:
        write_claim_rows(rows, stream)


@app.command("pathograph-thumbnail")
def pathograph_thumbnail_command(
    disorder_yaml: Path = typer.Argument(
        ...,
        exists=True,
        dir_okay=False,
        readable=True,
        resolve_path=True,
        help="Path to a disorder YAML file.",
    ),
    out: Path | None = typer.Option(
        None,
        "--out",
        "-o",
        resolve_path=True,
        help="Write the SVG to this path instead of stdout.",
    ),
) -> None:
    """Draw a disorder's pathograph as a label-free SVG thumbnail."""
    from dismech.graph import build_causal_graph
    from dismech.pathograph_thumbnail import render_thumbnail
    from dismech.yaml_io import safe_load_path

    thumbnail = render_thumbnail(build_causal_graph(safe_load_path(disorder_yaml)))
    if out is None:
        typer.echo(thumbnail.svg)
    else:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(thumbnail.svg, encoding="utf-8")
    typer.echo(
        f"{thumbnail.edges} causal edges, "
        f"{thumbnail.phenotypes_connected}/{thumbnail.phenotypes} phenotypes connected, "
        f"{thumbnail.unconnected} unconnected outcomes",
        err=True,
    )


@app.command("hdruk-definition")
def hdruk_definition_command(
    phenotype_ids: list[str] = typer.Argument(
        ..., help="HDR UK phenotype ids, e.g. PH304 or HDRUK:PH304."
    ),
    detail_json: Path | None = typer.Option(
        None,
        "--detail-json",
        exists=True,
        dir_okay=False,
        help="Offline: a saved detail payload (one id only).",
    ),
    codes_json: Path | None = typer.Option(
        None,
        "--codes-json",
        exists=True,
        dir_okay=False,
        help="Offline: a saved codes-export payload (one id only).",
    ),
    write_cache: bool = typer.Option(
        True,
        "--write-cache/--no-write-cache",
        help="Also write references_cache/HDRUK_<id>.md.",
    ),
    exclude_code_system: list[str] = typer.Option(
        [],
        "--exclude-code-system",
        help=(
            "Leave out every code of this CodeSystemEnum value (e.g. SNOMEDCT), "
            "from both the definition and the cache file; repeatable. The "
            "omission is recorded in each."
        ),
    ),
    disorder: Path | None = typer.Option(
        None,
        "--disorder",
        exists=True,
        dir_okay=False,
        help=(
            "Append the definitions to this KB entry instead of printing them. "
            "A record already cited there is skipped, as is one whose MONDO tag "
            "names a different disease or that has no transcribable codes."
        ),
    ),
) -> None:
    """Draft dismech `definitions:` for HDR UK phenotype(s).

    Fetches each record from the HDR UK Phenotype Library API (or reads the
    saved payloads), writes its HDRUK: reference cache file so the evidence and
    code lists verify, and prints the fragment as YAML, or with --disorder
    appends it to that entry.
    """
    import json

    import yaml

    from dismech.computable_phenotypes import (
        append_definitions,
        cited_references,
        definition_from_hdruk,
        mondo_tag_conflict,
        transcribable_codes,
    )
    from dismech.repo_root import repo_root
    from dismech.structured_sources.hdruk import (
        HDRUKSource,
        entry_for,
        omit_code_systems,
        parse_record,
    )
    from dismech.yaml_io import safe_load_path

    if (detail_json is None) != (codes_json is None):
        raise typer.BadParameter("--detail-json and --codes-json go together.")
    if detail_json is not None and len(phenotype_ids) != 1:
        raise typer.BadParameter("Saved payloads describe one phenotype; give one id.")
    cache_dir = repo_root() / "references_cache"
    source = HDRUKSource(repo_root() / "data" / "hdruk", cache_dir=cache_dir)
    definitions = []
    for phenotype_id in phenotype_ids:
        if detail_json is not None and codes_json is not None:
            record = parse_record(
                json.loads(detail_json.read_text(encoding="utf-8")),
                json.loads(codes_json.read_text(encoding="utf-8")),
            )
        else:
            record = source.fetch(phenotype_id)
        record = omit_code_systems(record, set(exclude_code_system))
        if not transcribable_codes(record):
            typer.echo(f"SKIP {record.phenotype_id}: no transcribable codes", err=True)
            continue
        if disorder is not None:
            entry_doc = safe_load_path(disorder)
            if f"HDRUK:{record.phenotype_id}" in cited_references(entry_doc):
                typer.echo(f"SKIP {record.phenotype_id}: already cited", err=True)
                continue
            conflict = mondo_tag_conflict(record, entry_doc)
            if conflict:
                typer.echo(f"SKIP {record.phenotype_id}: {conflict}", err=True)
                continue
        if write_cache:
            entry = entry_for(record)
            cache_dir.mkdir(parents=True, exist_ok=True)
            (cache_dir / entry.filename()).write_text(entry.render(), encoding="utf-8")
        definitions.append(definition_from_hdruk(record))
    if disorder is not None:
        added = append_definitions(disorder, definitions)
        typer.echo(f"{disorder}: added {len(added)} definition(s)", err=True)
        return
    typer.echo(
        yaml.safe_dump(
            {"definitions": definitions}, sort_keys=False, allow_unicode=True, width=100
        ),
        nl=False,
    )


@app.command("check-codelists")
def check_codelists_command(
    paths: list[Path] | None = typer.Argument(
        None, help="KB files to check; default: every file under kb/."
    ),
) -> None:
    """Check every CodeList in the KB against its code system and cached source.

    Fails (exit 1) when a code's prefix is not its list's code_system, a code
    is malformed for its system, a code or its label is absent from the cited
    source_reference, or that source is not cached.
    """
    from dismech import kb_cache
    from dismech.computable_phenotypes import check_document, iter_code_lists
    from dismech.repo_root import repo_root

    root = repo_root()
    if paths:
        files = list(paths)
    else:
        kb_cache.default_off()
        # Only a file that spells the slot can hold a code list; skipping the
        # rest avoids parsing the whole corpus (~25 s -> ~1 s).
        files = [
            p
            for p in sorted((root / "kb").rglob("*.yaml"))
            if "code_lists:" in p.read_text(encoding="utf-8")
        ]
    findings = []
    lists = 0
    for path in files:
        doc = kb_cache.load_document(path)
        file_findings = check_document(
            doc, path, root / "references_cache", root / "cache"
        )
        findings.extend(file_findings)
        lists += sum(1 for _ in iter_code_lists(doc))
    for finding in findings:
        typer.echo(finding.format())
    typer.echo(
        f"{len(files)} files scanned, {lists} code lists, {len(findings)} findings",
        err=True,
    )
    if findings:
        raise typer.Exit(code=1)


@app.command("partition-entries")
def partition_entries_command(
    people: str = typer.Option(
        ...,
        "--people",
        "-p",
        help="A count N (labels participant-1..N), a file with one label per line, or a comma-separated list of labels.",
    ),
    by: str = typer.Option(
        "omim-ps",
        "--by",
        help="Grouping criterion (registry: dismech.partition.CRITERIA), or 'omimps': "
        "one unit per OMIM phenotypic series in cache/omimps/series_members.tsv, "
        "whether or not dismech has an entry for it.",
    ),
    weight: str | None = typer.Option(
        None,
        "--weight",
        help="Unit weight function (registry: dismech.partition.WEIGHTS). "
        "Default: omim-members with --by omimps, else entries.",
    ),
    seed: int = typer.Option(0, "--seed", help="Seed for tie-breaking."),
    out: Path | None = typer.Option(
        None,
        "--out",
        "-o",
        resolve_path=True,
        help="Write the assignment TSV here instead of stdout.",
    ),
    series_dir: Path | None = typer.Option(
        None,
        "--series-dir",
        resolve_path=True,
        help="Write one <participant>.txt per participant listing its series (group) names.",
    ),
    links: bool = typer.Option(
        False,
        "--links",
        help="With --series-dir, also write <participant>.links.md: one prefilled Claude Code on the web session link per series. "
        "With --by dismech-series or omimps each prompt embeds the series context (see --max-link-length); "
        "with --by omimps also <series-dir>/_sheet.tsv, one row per series with its counts, prompt and link.",
    ),
    max_link_length: int = typer.Option(
        8000,
        "--max-link-length",
        help="With --links --by dismech-series or omimps: longest link written. The full series context is "
        "embedded when it fits, else a compact table, else a truncated one; lengths and modes go "
        "to <series-dir>/_links.tsv.",
    ),
    thematic: str = typer.Option(
        "exclude",
        "--thematic",
        help="With --by dismech-series: 'exclude' (default) or 'include' thematic series "
        "(see dismech.series_context.classify_series).",
    ),
    thematic_out: Path | None = typer.Option(
        None,
        "--thematic-out",
        resolve_path=True,
        help="Write the thematic series (name, reason, entries) here; defaults to "
        "<series-dir>/_thematic-series.tsv when --series-dir is given.",
    ),
    unassigned: Path | None = typer.Option(
        None,
        "--unassigned",
        resolve_path=True,
        help="Write the names of entries with no group key here, one per line.",
    ),
    summary: Path | None = typer.Option(
        None,
        "--summary",
        resolve_path=True,
        help="Also write the summary table to this path.",
    ),
) -> None:
    """Partition disorder entries among people in balanced, unsplit groups.

    Entries are grouped by a criterion (omim-ps: OMIM phenotypic series;
    dismech-series: subtyped entries and series-like groupings); a group is
    never split. Groups are dealt heaviest first to whoever carries
    the least weight. Entries with no group key are excluded and counted.
    """
    from dismech import kb_cache
    from dismech import partition as part
    from dismech.repo_root import repo_root

    if by not in part.CRITERIA and by not in part.UNIT_SOURCES:
        raise typer.BadParameter(
            f"unknown criterion {by!r}; choose from "
            f"{sorted(part.CRITERIA) + sorted(part.UNIT_SOURCES)}",
            param_hint="--by",
        )
    if weight is None:
        weight = part.UNIT_SOURCES.get(by, "entries")
    if weight not in part.WEIGHTS:
        raise typer.BadParameter(
            f"unknown weight {weight!r}; choose from {sorted(part.WEIGHTS)}",
            param_hint="--weight",
        )
    names = part.parse_people(people)
    if not names:
        raise typer.BadParameter("no names given", param_hint="--people")
    if len(set(names)) != len(names):
        raise typer.BadParameter(
            "duplicate names in people list", param_hint="--people"
        )

    if links and series_dir is None:
        raise typer.BadParameter("--links needs --series-dir", param_hint="--links")
    if series_dir is not None:
        try:
            part.participant_filenames(names)
        except ValueError as err:
            raise typer.BadParameter(str(err), param_hint="--people") from err

    if thematic not in ("exclude", "include"):
        raise typer.BadParameter(
            "choose 'exclude' or 'include'", param_hint="--thematic"
        )

    kb_cache.default_off()
    root = repo_root()
    kb = part.load_kb(root)
    thematic_kinds = []
    contexts = {}
    if by == "omimps":
        from dismech import series_context as sc

        sx = part.build_series_index(kb)
        omimps = sc.load_members(root)
        kb_index = sc.kb_mondo_index(kb.entries, root)
        model_index = sc.omimps_model_index(kb, omimps)
        contexts = {
            sid: sc.build_omimps_context(
                sid, kb, omimps, sx, root, kb_index, model_index
            )
            for sid in omimps.series
        }
        units = sc.omimps_units(contexts, omimps)
        unkeyed = []
    else:
        criterion = part.CRITERIA[by](kb)
    if by == "dismech-series":
        from dismech import series_context as sc

        sx = part.build_series_index(kb)
        omimps = sc.load_members(root)
        kinds = {node: sc.classify_series(node, sx, omimps) for node in sx.series}
        thematic_kinds = sorted(
            (k for k in kinds.values() if k.kind == "thematic"), key=lambda k: k.name
        )
        if thematic == "exclude":
            # A Mendelian series nested inside a thematic one is kept, keyed on
            # its own (see build_dismech_series_criterion).
            keep = {node for node, k in kinds.items() if k.kind == "mendelian"}
            criterion = part.build_dismech_series_criterion(kb, keep)
        if thematic_out is None and series_dir is not None:
            thematic_out = series_dir / "_thematic-series.tsv"
    if by != "omimps":
        units, unkeyed = part.build_units(kb.entries, criterion)
    assignment = part.partition(units, names, part.WEIGHTS[weight], seed=seed)

    if out is None:
        part.write_assignments(assignment, typer.get_text_stream("stdout"))
    else:
        out.parent.mkdir(parents=True, exist_ok=True)
        with out.open("w", encoding="utf-8", newline="") as stream:
            part.write_assignments(assignment, stream)
    if by == "omimps":
        unmodelled = sum(1 for u in units if not u.entries)
        counted = (
            f"{len(units)} OMIM phenotypic series ({sum(u.members for u in units)} "
            f"OMIM members) assigned to {len(names)} people; {unmodelled} series "
            "have no dismech entry modelling them"
        )
    else:
        counted = (
            f"{len(units)} units, {sum(len(u.entries) for u in units)} entries "
            f"assigned to {len(names)} people; {len(unkeyed)} of "
            f"{len(kb.entries)} entries have no {by} key and are excluded"
        )
    report = "\n".join(
        [
            f"criterion: {by}; weight: {weight}; seed: {seed}",
            counted,
            part.summary_table(assignment),
        ]
    )
    if thematic_kinds:
        verb = "excluded" if thematic == "exclude" else "included"
        report += (
            f"\n{len(thematic_kinds)} thematic series {verb} "
            f"({sum(k.entries for k in thematic_kinds)} entries under them"
            + (
                "; Mendelian series nested inside them are kept"
                if thematic == "exclude"
                else ""
            )
            + ")"
            + (f"; listed in {thematic_out}" if thematic_out else "")
        )
    link = part.session_link
    if links and by in ("dismech-series", "omimps"):
        if by == "dismech-series":
            kb_index = sc.kb_mondo_index(kb.entries, root)
            contexts = {
                name: sc.build_context(name, kb, omimps, sx, root, kb_index)
                for units_ in assignment.values()
                for name in part.series_names(units_)
            }
        else:
            contexts = {ctx.name: ctx for ctx in contexts.values()}
        fitted = {
            name: sc.fit_link(ctx, max_link_length) for name, ctx in contexts.items()
        }

        def link(name: str) -> str:
            return fitted[name].url

        report += "\n" + sc.link_report(list(fitted.values()), max_link_length)
        series_dir.mkdir(parents=True, exist_ok=True)
        (series_dir / "_links.tsv").write_text(
            "series\tmode\tlength\n"
            + "".join(
                f"{f.series}\t{f.mode}\t{len(f.url)}\n"
                for f in sorted(fitted.values(), key=lambda f: f.series)
            ),
            encoding="utf-8",
        )
        if by == "omimps":
            with (series_dir / "_sheet.tsv").open(
                "w", encoding="utf-8", newline=""
            ) as stream:
                sc.write_sheet(assignment, contexts, fitted, stream)
    typer.echo(report, err=True)
    if series_dir is not None:
        part.write_series_lists(assignment, series_dir, links=links, link=link)
    if thematic_out is not None and thematic_kinds:
        thematic_out.parent.mkdir(parents=True, exist_ok=True)
        thematic_out.write_text(
            "series\treason\tentries\n"
            + "".join(f"{k.name}\t{k.reason}\t{k.entries}\n" for k in thematic_kinds),
            encoding="utf-8",
        )
    if unassigned is not None:
        unassigned.parent.mkdir(parents=True, exist_ok=True)
        unassigned.write_text(
            "".join(f"{e.name}\n" for e in sorted(unkeyed, key=lambda e: e.name)),
            encoding="utf-8",
        )
    if summary is not None:
        summary.parent.mkdir(parents=True, exist_ok=True)
        summary.write_text(report + "\n", encoding="utf-8")


@app.command("series-context")
def series_context_command(
    name: str = typer.Argument(
        ...,
        help="A dismech series name, an OMIMPS id, or an OMIM phenotypic-series "
        "label, as in a partition-entries series list.",
    ),
) -> None:
    """Print one series' OMIM phenotypic-series members and their dismech match.

    An OMIMPS id (or a name containing one) is reported as that OMIM
    phenotypic series, with the dismech entries and groupings modelling it.
    Otherwise a dismech series of that name wins, then an OMIM series label.

    Lists every OMIM member of the series' phenotypic series (OMIM id, title,
    causal genes, MONDO class) with the dismech entry or subtype row that covers
    it, or "no dismech entry yet"; then the dismech entries and subtype rows
    that match no OMIM member. Reads cache/omimps/series_members.tsv; offline.
    """
    from dismech import kb_cache
    from dismech import partition as part
    from dismech import series_context as sc
    from dismech.repo_root import repo_root

    kb_cache.default_off()
    root = repo_root()
    kb = part.load_kb(root)
    try:
        text = sc.series_context(name, kb, sc.load_members(root), root=root)
    except KeyError as err:
        raise typer.BadParameter(str(err.args[0]), param_hint="NAME") from err
    typer.echo(text, nl=False)


@app.command("build-omimps-series-members")
def build_omimps_series_members_command(
    out: Path | None = typer.Option(
        None,
        "--out",
        "-o",
        resolve_path=True,
        help="Output path (default: cache/omimps/series_members.tsv).",
    ),
) -> None:
    """Rebuild the OMIM phenotypic-series membership table from local OAK builds.

    Needs the sqlite:obo:omim and sqlite:obo:mondo builds on disk
    (`just fetch-ontology-dbs omim mondo`); never downloads them itself.
    """
    from dismech import series_context as sc
    from dismech.oak_db import local_build_path
    from dismech.repo_root import repo_root

    builds = {n: local_build_path(n) for n in ("omim", "mondo")}
    missing = [n for n, p in builds.items() if not p.is_file()]
    if missing:
        typer.echo(
            f"missing local build(s): {', '.join(missing)}; run "
            f"`just fetch-ontology-dbs {' '.join(missing)}`",
            err=True,
        )
        raise typer.Exit(code=2)
    series, versions = sc.build_members(builds["omim"], builds["mondo"])
    path = out or sc.members_path(repo_root())
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as stream:
        rows = sc.write_members(series, versions, stream)
    typer.echo(f"{len(series)} series, {rows} members -> {path}", err=True)


def main() -> None:
    app()


if __name__ == "__main__":
    main()
