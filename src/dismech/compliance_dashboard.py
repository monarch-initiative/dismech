"""The curation dashboard front page: which entries most need further curation.

``dashboard/index.html`` used to be written by ``linkml-data-qc --dashboard-dir``,
a generic multi-file comparison: one chart of the four recommended slot *names*
with a file-name legend, ten per-file charts that drew satisfied slots beside
missing ones, and a single table of every entry. This module replaces that page
with one built around the question a curator brings to it.

The unit is a **check**: one recommended slot at one normalized data path, such
as ``pathophysiology[].downstream[].evidence``. The schema has only a handful of
recommended slot names (``term``, ``evidence``, ``datasets``, ``creation_date``),
so the slot name alone says almost nothing; the path says which part of an entry
is thin. Three graph-derived checks from ``dismech.qc_plugins`` (phenotypes no
causal edge reaches, causal genes not wired to a mechanism, wired genes landing
on no molecular function) ride along, as ``conf/qc_config.yaml`` already weights
them.

Entries are ranked by a **priority score**: a weighted aggregate of seven
measures, each scaled by where the entry stands among all entries on it (see
``PRIORITY_COMPONENTS`` and ``score_entries``). Two of the seven are not
compliance figures: when the entry last had a substantive curation pass, read
from ``history/`` through ``dismech.last_pass``, and how many distinct references
it cites. The page shows each entry's seven parts beside its score, and every
single measure remains available as a ranking of its own.

Outputs, all under the dashboard directory:

``index.html``
    Self-contained page (data embedded, no network fetch, works from ``file://``).
``reports.json``
    One row per entry. The six keys the old file carried are unchanged; ``name``,
    ``page``, ``open_gaps``, ``gaps``, ``present_sections`` and ``absent_sections``
    are new (the section inventory is issue #7519), as are ``priority_score``,
    ``priority_components``, ``references_cited``, ``last_pass`` and
    ``weighted_compliance_slots_only`` (the weighted score before the graph
    metrics, which is what ``just compliance-weighted`` prints).

The legacy ``comparison.png`` and ``detail_N.png`` charts are deleted when found.
"""

from __future__ import annotations

import argparse
import bisect
import json
import re
import sys
from collections.abc import Iterable, Sequence
from dataclasses import dataclass, field
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from jinja2 import Environment, FileSystemLoader, select_autoescape
from linkml_data_qc.analyzer import ComplianceAnalyzer
from linkml_data_qc.config import QCConfig
from linkml_data_qc.models import ComplianceReport
from markupsafe import Markup, escape

from dismech import kb_cache
from dismech.export.utils import discover_disorder_files, slugify
from dismech.last_pass import (
    DEFAULT_BULK_THRESHOLD,
    KB_KINDS,
    _parse_timestamp,
    detect_bulk_summaries,
    is_substantive,
    load_events,
)
from dismech.qc_dashboard import (
    CAPABILITY_BLOCK_END,
    CAPABILITY_BLOCK_START,
    SECTION_COVERAGE_FIELDS,
    UNCURATED_BLOCK_END,
    UNCURATED_BLOCK_START,
    _section_item_count,
)
from dismech.qc_plugins import DEFAULT_PLUGINS, QCMetricPlugin, augment_report

# The markers the phenotype-systems and MONDO-priority generators look for when
# they fill in their own link. Kept as literals so this module does not import
# those generators (and, through them, oaklib) for four strings;
# ``tests/test_compliance_dashboard.py`` pins them to the originals.
PHENOTYPE_SYSTEMS_BLOCK_START = "<!-- PHENOTYPE_SYSTEMS_START -->"
PHENOTYPE_SYSTEMS_BLOCK_END = "<!-- PHENOTYPE_SYSTEMS_END -->"
PRIORITY_BLOCK_START = "<!-- DISMECH-PRIORITY-START -->"
PRIORITY_BLOCK_END = "<!-- DISMECH-PRIORITY-END -->"

TEMPLATE_DIR = Path(__file__).parent / "templates" / "dashboard"
TEMPLATE_NAME = "compliance.html.j2"

DEFAULT_PAGE_PREFIX = "../pages/disorders/"
DEFAULT_SOURCE_PREFIX = (
    "https://github.com/monarch-initiative/dismech/blob/main/kb/disorders/"
)

#: Charts the upstream generator wrote and nothing regenerates any more.
LEGACY_CHART_PATTERNS = ("comparison.png", "detail_*.png")

#: Rows of the corpus chart shown before "show all".
CHART_ROWS_SHOWN = 12


@dataclass(frozen=True)
class PriorityComponent:
    """One measure in the priority score."""

    key: str
    label: str
    weight: int
    #: What makes an entry rank high on this measure.
    neediest: str


#: The measures behind the priority score, most heavily weighted first. The
#: order is the one the score was asked for in; the weights are a plain
#: descending ladder (7 down to 1, so 25.0% down to 3.6% of the score), chosen
#: to keep that order and nothing more. Change a weight here and the page, the
#: documentation table on it and ``reports.json`` all follow.
PRIORITY_COMPONENTS: tuple[PriorityComponent, ...] = (
    PriorityComponent(
        "largest_gap",
        "Largest single gap",
        7,
        "most values missing in any one check",
    ),
    PriorityComponent(
        "below_threshold",
        "Checks below threshold",
        6,
        "most checks under their configured minimum",
    ),
    PriorityComponent(
        "weighted_score", "Weighted score", 5, "lowest weighted compliance score"
    ),
    PriorityComponent(
        "open_gaps", "Open gaps", 4, "most recommended values missing in all"
    ),
    PriorityComponent(
        "sections", "Sections present", 3, "fewest top-level sections with content"
    ),
    PriorityComponent(
        "last_pass",
        "Last curation pass",
        2,
        "longest since a substantive curation pass",
    ),
    PriorityComponent(
        "references_cited", "References cited", 1, "fewest distinct references cited"
    ),
)

_INDEX_RE = re.compile(r"\[\d+\]")
_ROOT_PATH = "(root)"

#: Plain-language reading of a check, keyed on its final segment.
_GRAPH_CHECK_HINTS = {
    "causal_inlink": "phenotypes that no causal edge points at",
    "mechanism_outlink": "causal genes not wired to a mechanism node",
    "mechanism_activity_grounding": (
        "wired genes that reach no node naming a molecular function"
    ),
}
_SLOT_HINTS = {
    "term": "no ontology term bound",
    "evidence": "no evidence cited",
    "datasets": "no datasets listed",
    "creation_date": "no creation date",
}


@dataclass(frozen=True)
class Check:
    """One recommended slot, or graph metric, at one normalized path of one entry."""

    key: str
    populated: int
    total: int
    below_threshold: bool = False
    #: Computed from the causal graph by a ``qc_plugins`` metric, not a schema slot.
    computed: bool = False

    @property
    def missing(self) -> int:
        return self.total - self.populated


@dataclass
class EntryReport:
    """Everything the dashboard shows about one entry."""

    file: str
    name: str
    global_compliance: float
    weighted_compliance: float
    total_checks: int
    total_populated: int
    violations: int
    checks: list[Check] = field(default_factory=list)
    present_sections: list[str] = field(default_factory=list)
    absent_sections: list[str] = field(default_factory=list)
    #: Weighted compliance over recommended slots alone, as the analyzer and
    #: ``just compliance-weighted`` report it, before the graph metrics.
    slot_weighted_compliance: float | None = None
    #: Distinct ``reference`` values cited anywhere in the entry.
    references_cited: int = 0
    #: Timestamp of the newest substantive ``history/`` record, if there is one.
    last_pass: str | None = None
    #: Set by ``score_entries``: 0 to 100, higher means more in need of curation.
    priority_score: float = 0.0
    #: Set by ``score_entries``: the entry's standing on each component, 0 to 1.
    priority_ranks: dict[str, float] = field(default_factory=dict)

    @property
    def stem(self) -> str:
        return Path(self.file).stem

    @property
    def largest_gap(self) -> int:
        """Values missing in the entry's worst single check."""
        return max((check.missing for check in self.checks), default=0)

    @property
    def page(self) -> str:
        """The entry's rendered page, named from ``name`` as the renderer does."""
        return f"{slugify(self.name)}.html"

    @property
    def gaps(self) -> list[Check]:
        """Checks with something missing, largest shortfall first."""
        return sorted(
            (check for check in self.checks if check.missing > 0),
            key=lambda check: (-check.missing, check.key),
        )

    @property
    def open_gaps(self) -> int:
        return sum(check.missing for check in self.checks)


@dataclass(frozen=True)
class CheckSummary:
    """One check pooled over every entry that has something at that path."""

    key: str
    hint: str
    populated: int
    total: int
    entries_with_check: int
    entries_with_gap: int
    #: The per-entry minimum the analyzer enforces for this check, if any.
    min_compliance: float | None
    computed: bool = False

    @property
    def missing(self) -> int:
        return self.total - self.populated

    @property
    def percentage(self) -> float:
        return self.populated / self.total * 100 if self.total else 100.0


def check_key(path: str, slot_name: str) -> str:
    """Normalize an analyzer path and slot name to one check key.

    >>> check_key("pathophysiology[3].downstream[0]", "evidence")
    'pathophysiology[].downstream[].evidence'
    >>> check_key("(root)", "creation_date")
    'creation_date'
    >>> check_key("disease_term", "term")
    'disease_term.term'
    """
    normalized = _INDEX_RE.sub("[]", path or "")
    if normalized in ("", _ROOT_PATH):
        return slot_name
    return f"{normalized}.{slot_name}"


def describe_check(key: str) -> str:
    """A short plain-language reading of what a gap on this check means.

    >>> describe_check("phenotypes[].phenotype_term.term")
    'no ontology term bound'
    >>> describe_check("phenotypes[].causal_inlink")
    'phenotypes that no causal edge points at'
    >>> describe_check("some[].unfamiliar_slot")
    'unfamiliar_slot not filled in'
    """
    slot = key.rsplit(".", 1)[-1]
    if slot in _GRAPH_CHECK_HINTS:
        return _GRAPH_CHECK_HINTS[slot]
    if slot in _SLOT_HINTS:
        return _SLOT_HINTS[slot]
    return f"{slot} not filled in"


def section_inventory(data: dict[str, Any]) -> tuple[list[str], list[str]]:
    """Which top-level sections an entry populates, and which it leaves out.

    A factual inventory: nothing here says which sections a given disease is
    expected to have (``transmission`` is absent from most entries for good
    reason), which is why the section count is weighted low in the priority
    score.
    """
    present: list[str] = []
    absent: list[str] = []
    for slot, _label in SECTION_COVERAGE_FIELDS:
        (present if _section_item_count(data.get(slot)) else absent).append(slot)
    return present, absent


def count_references(data: Any) -> int:
    """Distinct ``reference`` values cited anywhere in an entry.

    A paper cited by ten evidence items counts once: the measure is how much
    literature stands behind the entry, not how many times it is quoted.

    >>> count_references({"evidence": [{"reference": "PMID:1"}, {"reference": "PMID:1"}],
    ...                   "phenotypes": [{"evidence": [{"reference": "DOI:10.1/x"}]}]})
    2
    """
    found: set[str] = set()
    stack = [data]
    while stack:
        value = stack.pop()
        if isinstance(value, dict):
            reference = value.get("reference")
            if isinstance(reference, str) and reference.strip():
                found.add(reference.strip())
            stack.extend(value.values())
        elif isinstance(value, list):
            stack.extend(value)
    return len(found)


def last_substantive_passes(history_dir: Path | None) -> dict[str, str]:
    """Timestamp of each disorder entry's newest substantive pass, by file stem.

    "Substantive" is ``dismech.last_pass``'s reading: a history record that
    changed the entry and is not one of a bulk sweep over many entries. Git
    dates and the newest record of any kind would both report a whole-KB slot
    migration as fresh curation. An entry absent from the result has no such
    record.
    """
    if history_dir is None or not history_dir.is_dir():
        return {}
    # Sweeps are detected over every kind of entry, as `just last-pass-report`
    # does by default, so the two cannot disagree about what counts as one.
    events, summary_slugs, _unreadable = load_events(history_dir, tuple(KB_KINDS))
    bulk = detect_bulk_summaries(summary_slugs, DEFAULT_BULK_THRESHOLD)
    newest: dict[str, Any] = {}
    for event in events:
        if event.kind != "disorder" or not is_substantive(event, bulk):
            continue
        # A record whose timestamp will not parse cannot date anything.
        if _parse_timestamp(event.timestamp) is None:
            continue
        current = newest.get(event.slug)
        if current is None or event.moment > current.moment:
            newest[event.slug] = event
    return {slug: event.timestamp for slug, event in newest.items()}


def build_entry_report(
    report: ComplianceReport,
    data: dict[str, Any],
    config: QCConfig,
    plugins: Sequence[QCMetricPlugin] = DEFAULT_PLUGINS,
) -> EntryReport:
    """Fold one analyzer report and its parsed entry into an ``EntryReport``.

    ``global_compliance``, ``total_checks``, ``total_populated`` and the
    violation count are the analyzer's recommended-slot figures, untouched.
    ``weighted_compliance`` includes the graph metrics, exactly as
    ``qc_plugins.augment_report`` computes it.

    A graph metric never flags an entry as below threshold. The one floor
    configured for them (``phenotypes[].causal_inlink``) is documented in
    ``conf/qc_config.yaml`` as a ratchet on the KB-wide aggregate that no single
    entry can trip, so reading it per entry would misstate it.
    """
    pooled: dict[str, list[int]] = {}
    for path_score in report.path_scores:
        for slot_score in path_score.slot_scores:
            if not slot_score.total:
                continue
            bucket = pooled.setdefault(
                check_key(path_score.path, slot_score.slot_name), [0, 0]
            )
            bucket[0] += slot_score.populated
            bucket[1] += slot_score.total

    violating = {violation.path for violation in report.threshold_violations}
    violation_count = len(report.threshold_violations)
    slot_weighted = report.weighted_compliance

    base_score_count = len(report.aggregated_scores)
    computed: set[str] = set()
    if plugins:
        augment_report(report, data, config, tuple(plugins))
    for score in report.aggregated_scores[base_score_count:]:
        if score.total:
            key = check_key(score.path, score.slot_name)
            pooled[key] = [score.populated, score.total]
            computed.add(key)

    checks = [
        Check(
            key=key,
            populated=populated,
            total=total,
            below_threshold=key in violating and key not in computed,
            computed=key in computed,
        )
        for key, (populated, total) in sorted(pooled.items())
    ]
    present, absent = section_inventory(data)
    name = data.get("name")
    return EntryReport(
        file=Path(report.file_path).name,
        name=name
        if isinstance(name, str) and name.strip()
        else Path(report.file_path).stem,
        global_compliance=report.global_compliance,
        weighted_compliance=report.weighted_compliance,
        total_checks=report.total_checks,
        total_populated=report.total_populated,
        violations=violation_count,
        checks=checks,
        present_sections=present,
        absent_sections=absent,
        slot_weighted_compliance=slot_weighted,
        references_cited=count_references(data),
    )


def analyze_entries(
    files: Iterable[Path],
    schema_path: Path,
    config_path: Path | None,
    *,
    target_class: str = "Disease",
    plugins: Sequence[QCMetricPlugin] = DEFAULT_PLUGINS,
) -> list[EntryReport]:
    """Run the compliance analyzer and the graph metrics over each entry."""
    if config_path is not None and config_path.exists():
        config = QCConfig.from_yaml(config_path)
    else:
        config = QCConfig.default()
    analyzer = ComplianceAnalyzer(str(schema_path), config)

    entries: list[EntryReport] = []
    for path in files:
        data = kb_cache.load_document(path)
        if not isinstance(data, dict):
            continue
        report = analyzer.analyze_file(str(path), target_class)
        entries.append(build_entry_report(report, data, config, plugins))
    return entries


def summarize_checks(
    entries: Iterable[EntryReport], config: QCConfig | None = None
) -> list[CheckSummary]:
    """Pool every check over the corpus, most missing values first."""
    pooled: dict[str, list[int]] = {}
    computed: set[str] = set()
    for entry in entries:
        for check in entry.checks:
            bucket = pooled.setdefault(check.key, [0, 0, 0, 0])
            bucket[0] += check.populated
            bucket[1] += check.total
            bucket[2] += 1
            bucket[3] += 1 if check.missing else 0
            if check.computed:
                computed.add(check.key)

    summaries = []
    for key, (populated, total, with_check, with_gap) in pooled.items():
        path, _, slot = key.rpartition(".")
        # The analyzer checks a threshold only on list paths, and a graph
        # metric's floor is a corpus-level one (see build_entry_report).
        enforced = config is not None and "[]" in path and key not in computed
        min_compliance = config.get_min_compliance(path, slot) if enforced else None
        summaries.append(
            CheckSummary(
                key=key,
                hint=describe_check(key),
                populated=populated,
                total=total,
                entries_with_check=with_check,
                entries_with_gap=with_gap,
                min_compliance=min_compliance,
                computed=key in computed,
            )
        )
    return sorted(
        summaries, key=lambda item: (-item.missing, item.percentage, item.key)
    )


def _need_values(entries: Sequence[EntryReport]) -> dict[str, list[float]]:
    """Each component as a number where larger means more in need of curation."""
    passes = [_parse_timestamp(entry.last_pass) for entry in entries]
    return {
        "largest_gap": [float(entry.largest_gap) for entry in entries],
        "below_threshold": [float(entry.violations) for entry in entries],
        "weighted_score": [-entry.weighted_compliance for entry in entries],
        "open_gaps": [float(entry.open_gaps) for entry in entries],
        "sections": [-float(len(entry.present_sections)) for entry in entries],
        # No substantive pass on record is staler than any dated one.
        "last_pass": [
            float("inf") if moment is None else -moment.timestamp() for moment in passes
        ],
        "references_cited": [-float(entry.references_cited) for entry in entries],
    }


def standing(values: Sequence[float]) -> list[float]:
    """Each value's standing among the others: the share that are strictly lower.

    Runs from 0 (nothing is lower) towards 1 (everything else is lower). Tied
    values share a standing, so entries that are equal on a measure get equal
    credit for it, and when every value is the same the measure contributes
    nothing. A rank is used in place of the raw value because the counts are
    heavy-tailed: scaled by the maximum, one entry with several hundred gaps
    would flatten the measure for every other entry.

    >>> standing([0, 0, 5, 10, 10])
    [0.0, 0.0, 0.5, 0.75, 0.75]
    >>> standing([3, 3, 3])
    [0.0, 0.0, 0.0]
    """
    if len(values) < 2:
        return [0.0 for _ in values]
    ordered = sorted(values)
    return [bisect.bisect_left(ordered, value) / (len(values) - 1) for value in values]


def score_entries(entries: Sequence[EntryReport]) -> None:
    """Set ``priority_score`` and ``priority_ranks`` on every entry, in place.

    The score is the weighted mean of the entry's standing on each of
    ``PRIORITY_COMPONENTS``, times 100. It is relative to the entries scored
    together, so it says where an entry sits in the current KB, not how complete
    it is in absolute terms, and it moves when other entries change.
    """
    total_weight = sum(component.weight for component in PRIORITY_COMPONENTS)
    needs = _need_values(entries)
    standings = {
        component.key: standing(needs[component.key])
        for component in PRIORITY_COMPONENTS
    }
    for index, entry in enumerate(entries):
        entry.priority_ranks = {
            component.key: standings[component.key][index]
            for component in PRIORITY_COMPONENTS
        }
        entry.priority_score = (
            100
            * sum(
                component.weight * entry.priority_ranks[component.key]
                for component in PRIORITY_COMPONENTS
            )
            / total_weight
        )


def rank_entries(entries: Iterable[EntryReport]) -> list[EntryReport]:
    """Highest priority score first; ties go to the lower weighted score."""
    return sorted(
        entries,
        key=lambda entry: (
            -entry.priority_score,
            entry.weighted_compliance,
            -entry.open_gaps,
            entry.file,
        ),
    )


def build_reports_rows(entries: Iterable[EntryReport]) -> list[dict[str, Any]]:
    """Rows of ``reports.json``, in the old file's order (lowest global first)."""
    ordered = sorted(entries, key=lambda entry: (entry.global_compliance, entry.file))
    return [
        {
            "file": entry.file,
            "global_compliance": entry.global_compliance,
            "weighted_compliance": entry.weighted_compliance,
            "total_checks": entry.total_checks,
            "total_populated": entry.total_populated,
            "violations": entry.violations,
            "name": entry.name,
            "page": entry.page,
            "open_gaps": entry.open_gaps,
            "gaps": [
                {
                    "check": gap.key,
                    "populated": gap.populated,
                    "total": gap.total,
                    **({"below_threshold": True} if gap.below_threshold else {}),
                }
                for gap in entry.gaps
            ],
            "present_sections": entry.present_sections,
            "absent_sections": entry.absent_sections,
            "priority_score": round(entry.priority_score, 1),
            "priority_components": {
                key: round(value, 3) for key, value in entry.priority_ranks.items()
            },
            "references_cited": entry.references_cited,
            "last_pass": entry.last_pass,
            "weighted_compliance_slots_only": entry.slot_weighted_compliance,
        }
        for entry in ordered
    ]


def format_reports_json(rows: Sequence[dict[str, Any]]) -> str:
    """One compact row per line, so a rebuild's diff is the entries that moved."""
    if not rows:
        return "[]\n"
    body = ",\n".join(json.dumps(row, separators=(",", ":")) for row in rows)
    return f"[\n{body}\n]\n"


def build_page_payload(
    entries: Sequence[EntryReport], summaries: Sequence[CheckSummary]
) -> dict[str, Any]:
    """The data the page's script reads, kept compact because it is inlined.

    ``checks`` is the lookup table; each entry row refers to a check by its
    index there. Entry row layout::

        [stem, name, weighted, global, total_checks, total_populated,
         violations, [[check_index, populated, total, below_threshold], ...],
         [absent_section_index, ...], page, priority_score,
         [standing per PRIORITY_COMPONENTS, 0-1000], references_cited, last_pass]

    ``page`` is the rendered page's filename, which follows the entry's ``name``
    and so often differs from the YAML stem; it is ``None`` when ``stem + ".html"``
    is already right. ``last_pass`` is a ``YYYY-MM-DD`` date or ``None``.
    """
    check_index = {summary.key: index for index, summary in enumerate(summaries)}
    section_index = {
        slot: index for index, (slot, _) in enumerate(SECTION_COVERAGE_FIELDS)
    }
    rows = []
    for entry in rank_entries(entries):
        rows.append(
            [
                entry.stem,
                entry.name,
                round(entry.weighted_compliance, 1),
                round(entry.global_compliance, 1),
                entry.total_checks,
                entry.total_populated,
                entry.violations,
                [
                    [
                        check_index[gap.key],
                        gap.populated,
                        gap.total,
                        int(gap.below_threshold),
                    ]
                    for gap in entry.gaps
                ],
                [section_index[slot] for slot in entry.absent_sections],
                None if entry.page == f"{entry.stem}.html" else entry.page,
                round(entry.priority_score, 1),
                [
                    round(entry.priority_ranks.get(component.key, 0.0) * 1000)
                    for component in PRIORITY_COMPONENTS
                ],
                entry.references_cited,
                entry.last_pass[:10] if entry.last_pass else None,
            ]
        )
    total_weight = sum(component.weight for component in PRIORITY_COMPONENTS)
    return {
        "priority": [
            {
                "key": component.key,
                "label": component.label,
                "share": round(component.weight / total_weight * 100, 1),
            }
            for component in PRIORITY_COMPONENTS
        ],
        "checks": [
            {"key": summary.key, "hint": summary.hint, "min": summary.min_compliance}
            for summary in summaries
        ],
        "sections": [[slot, label] for slot, label in SECTION_COVERAGE_FIELDS],
        "entries": rows,
    }


def build_summary(
    entries: Sequence[EntryReport], summaries: Sequence[CheckSummary]
) -> dict[str, Any]:
    """Headline figures for the tiles at the top of the page."""
    count = len(entries)
    total = sum(summary.total for summary in summaries)
    populated = sum(summary.populated for summary in summaries)
    return {
        "entries": count,
        "average_weighted": (
            sum(entry.weighted_compliance for entry in entries) / count
            if count
            else None
        ),
        "open_gaps": total - populated,
        "values_checked": total,
        "filled_percent": populated / total * 100 if total else None,
        "entries_below_threshold": sum(1 for entry in entries if entry.violations),
        "checks_with_gaps": sum(1 for summary in summaries if summary.missing),
        "checks_satisfied": sum(1 for summary in summaries if not summary.missing),
    }


def breakable(key: str) -> Markup:
    """Let a long check path wrap after a dot, without adding characters to it."""
    return Markup("<wbr>").join(
        escape(part + ("." if index < key.count(".") else ""))
        for index, part in enumerate(key.split("."))
    )


def _embed_json(payload: Any) -> str:
    """Serialize for a ``<script type="application/json">`` block."""
    text = json.dumps(payload, separators=(",", ":"), ensure_ascii=False)
    return text.replace("</", "<\\/").replace("<!--", "<\\!--")


def render_index(
    entries: Sequence[EntryReport],
    summaries: Sequence[CheckSummary],
    *,
    generated_at: str,
    page_prefix: str = DEFAULT_PAGE_PREFIX,
    source_prefix: str = DEFAULT_SOURCE_PREFIX,
) -> str:
    """Render the dashboard front page."""
    env = Environment(
        loader=FileSystemLoader(str(TEMPLATE_DIR)),
        autoescape=select_autoescape(["html", "j2"]),
        trim_blocks=True,
        lstrip_blocks=True,
    )
    env.filters["breakable"] = breakable
    total_weight = sum(component.weight for component in PRIORITY_COMPONENTS)
    gap_checks = [summary for summary in summaries if summary.missing]
    max_missing = max((summary.missing for summary in gap_checks), default=0)
    chart_rows = [
        {
            "index": index,
            "key": summary.key,
            "hint": summary.hint,
            "missing": summary.missing,
            "total": summary.total,
            "percentage": summary.percentage,
            "entries_with_gap": summary.entries_with_gap,
            "min_compliance": summary.min_compliance,
            "computed": summary.computed,
            "width": summary.missing / max_missing * 100 if max_missing else 0,
        }
        for index, summary in enumerate(summaries)
        if summary.missing
    ]
    return env.get_template(TEMPLATE_NAME).render(
        generated_at=generated_at,
        summary=build_summary(entries, summaries),
        chart_rows=chart_rows,
        chart_rows_shown=CHART_ROWS_SHOWN,
        priority_components=[
            {
                "label": component.label,
                "neediest": component.neediest,
                "weight": component.weight,
                "share": component.weight / total_weight * 100,
            }
            for component in PRIORITY_COMPONENTS
        ],
        satisfied_checks=[summary for summary in summaries if not summary.missing],
        payload_json=_embed_json(build_page_payload(entries, summaries)),
        page_prefix=page_prefix,
        source_prefix=source_prefix,
        report_blocks=[
            (CAPABILITY_BLOCK_START, CAPABILITY_BLOCK_END),
            (UNCURATED_BLOCK_START, UNCURATED_BLOCK_END),
            (PHENOTYPE_SYSTEMS_BLOCK_START, PHENOTYPE_SYSTEMS_BLOCK_END),
            (PRIORITY_BLOCK_START, PRIORITY_BLOCK_END),
        ],
    )


def remove_legacy_charts(dashboard_dir: Path) -> list[Path]:
    """Delete the PNG charts the previous generator wrote into the dashboard."""
    removed = []
    for pattern in LEGACY_CHART_PATTERNS:
        for path in sorted(dashboard_dir.glob(pattern)):
            path.unlink()
            removed.append(path)
    return removed


def generate_compliance_dashboard(
    kb_dir: Path,
    dashboard_dir: Path,
    schema_path: Path,
    config_path: Path | None,
    *,
    files: Sequence[Path] | None = None,
    plugins: Sequence[QCMetricPlugin] = DEFAULT_PLUGINS,
    history_dir: Path | None = None,
    page_prefix: str = DEFAULT_PAGE_PREFIX,
    source_prefix: str = DEFAULT_SOURCE_PREFIX,
) -> dict[str, Any]:
    """Analyze the KB and write ``index.html`` and ``reports.json``.

    ``history_dir`` is the ``history/`` ledger the last-pass dates are read
    from. Without one no entry has a date, every entry ties on that measure,
    and it adds nothing to any score.
    """
    entry_files = list(files) if files is not None else discover_disorder_files(kb_dir)
    entries = analyze_entries(entry_files, schema_path, config_path, plugins=plugins)
    passes = last_substantive_passes(history_dir)
    for entry in entries:
        entry.last_pass = passes.get(entry.stem)
    score_entries(entries)
    config = (
        QCConfig.from_yaml(config_path)
        if config_path is not None and config_path.exists()
        else QCConfig.default()
    )
    summaries = summarize_checks(entries, config)
    generated_at = datetime.now(UTC).strftime("%Y-%m-%d %H:%M UTC")

    dashboard_dir.mkdir(parents=True, exist_ok=True)
    index_path = dashboard_dir / "index.html"
    reports_path = dashboard_dir / "reports.json"
    index_path.write_text(
        render_index(
            entries,
            summaries,
            generated_at=generated_at,
            page_prefix=page_prefix,
            source_prefix=source_prefix,
        ),
        encoding="utf-8",
    )
    reports_path.write_text(
        format_reports_json(build_reports_rows(entries)), encoding="utf-8"
    )
    return {
        "index_path": index_path,
        "reports_path": reports_path,
        "summary": build_summary(entries, summaries),
        "removed_charts": remove_legacy_charts(dashboard_dir),
    }


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Generate the curation dashboard front page (dashboard/index.html) "
            "and dashboard/reports.json from recommended-field compliance and "
            "the pathograph-wiring metrics."
        )
    )
    parser.add_argument("--kb-dir", default="kb/disorders", type=Path)
    parser.add_argument("--dashboard-dir", default="dashboard", type=Path)
    parser.add_argument(
        "--schema", default="src/dismech/schema/dismech.yaml", type=Path
    )
    parser.add_argument("--config", default="conf/qc_config.yaml", type=Path)
    parser.add_argument(
        "--history-dir",
        default="history",
        type=Path,
        help="The history/ ledger that last-curation-pass dates are read from.",
    )
    parser.add_argument(
        "--no-graph-metrics",
        action="store_true",
        help=(
            "Score recommended slots only, leaving out the pathograph-wiring "
            "metrics from dismech.qc_plugins."
        ),
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=None,
        help=(
            "Analyze only the first N entries, for a quick local preview. The "
            "output then covers those entries alone, so point --dashboard-dir "
            "somewhere other than the real dashboard."
        ),
    )
    args = parser.parse_args(argv)

    # One walk over the corpus, so the parsed-KB cache would be pure cost.
    kb_cache.default_off()

    files = discover_disorder_files(args.kb_dir)
    if not files:
        parser.error(f"no disorder YAML files found in {args.kb_dir}")
    if args.limit is not None:
        print(
            f"--limit {args.limit}: {args.dashboard_dir} will hold a partial "
            f"dashboard covering {min(args.limit, len(files))} of {len(files)} "
            "entries, with scores relative to those entries only.",
            file=sys.stderr,
        )
        files = files[: args.limit]

    result = generate_compliance_dashboard(
        kb_dir=args.kb_dir,
        dashboard_dir=args.dashboard_dir,
        schema_path=args.schema,
        config_path=args.config,
        files=files,
        plugins=() if args.no_graph_metrics else DEFAULT_PLUGINS,
        history_dir=args.history_dir,
    )
    summary = result["summary"]
    print(f"Wrote {result['index_path']}")
    print(f"Wrote {result['reports_path']}")
    print(
        f"{summary['entries']} entries, {summary['open_gaps']} open gaps across "
        f"{summary['checks_with_gaps']} checks; "
        f"{summary['entries_below_threshold']} entries below a threshold."
    )
    for path in result["removed_charts"]:
        print(f"Removed legacy chart {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
