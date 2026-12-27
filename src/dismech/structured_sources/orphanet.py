"""Orphanet structured-database source.

Ingests the public Orphadata XML products (CC-BY 4.0) and emits one
``ORPHA_<code>.md`` cache file per disorder. The body is a deterministic,
line-oriented rendering inspired by UniProt's flat-file format so curators
can quote individual rows as evidence ``snippet:`` values.

Products merged:

    en_product1.xml       — names, synonyms, definitions, external xrefs
    en_product4.xml       — HPO phenotype associations + frequency
    en_product6.xml       — gene-disease associations
    en_product9_prev.xml  — prevalence / epidemiology
    en_product9_ages.xml  — age of onset, inheritance, age of death

Filtering: only ``DisorderGroup ∈ {"Disorder", "Subtype of disorder"}`` is
emitted. Pure ontology scaffolding (``DisorderType = "Category"``) and
parent grouping nodes (``Group of disorders``) are skipped.

Two XML layouts are read. Releases up to mid-2026 have the root element
``JDBOR``; the release dated 2026-12-14 has ``NJDBOR model="legacy"`` and
renames most of the elements below ``Disorder`` (``Gene/Symbol`` became
``Gene/Smb``, ``PrevalenceList`` became ``DisorderPrevalenceAssociationList``,
and so on). Each field is looked up under both names.

A renamed element does not raise in ElementTree: ``find`` returns ``None`` and
the field reads as empty, which is how a rebuild once wrote records with their
definition, phenotypes and epidemiology gone (#22121). So every product file is
checked before any record is built, and :class:`UnrecognisedBulkDataError`
stops the rebuild when a file does not have the structure this module was
written for. See :func:`_check_structure` and :class:`_FieldYield` for what is
checked.
"""

from __future__ import annotations

import logging
import re
import xml.etree.ElementTree as ET
from collections import Counter
from collections.abc import Iterable, Iterator
from dataclasses import dataclass, field
from pathlib import Path
from typing import ClassVar

from dismech.structured_sources.base import (
    BulkFile,
    MissingBulkDataError,
    ReferenceCacheEntry,
    StructuredSource,
    _sha256_of,
)

logger = logging.getLogger(__name__)


# Every record merges all five products, and the ``## Source`` footer says so.
# A missing product is an error rather than an empty section: a record built
# without en_product4.xml has no ``## Phenotypes`` block, and nothing in it says
# the block was dropped rather than absent upstream (#13941).
_PRODUCT_FILES = (
    "en_product1.xml",
    "en_product4.xml",
    "en_product6.xml",
    "en_product9_prev.xml",
    "en_product9_ages.xml",
)

# Root element of each layout. ``_ROOT_CURRENT`` also carries a ``model``
# attribute, which must be one of ``_KNOWN_MODELS``.
_ROOT_PRE_2026_12 = "JDBOR"
_ROOT_CURRENT = "NJDBOR"
_KNOWN_MODELS = frozenset({"legacy"})

# The structure of the current layout, as observed in the complete 2026-12-14
# product files: for each element, the child elements it may have. An element
# that is not a key here has no children. `_check_structure` refuses a file in
# which any element below a ``Disorder`` has a child that is not listed, so a
# rename shows up as an unknown element instead of an empty field.
#
# When Orphanet adds an element, the rebuild stops and names it. Decide whether
# the record should carry it, then list it here.
_CURRENT_CHILDREN: dict[str, frozenset[str]] = {
    tag: frozenset(children)
    for tag, children in {
        # shared by all five products
        "DisorderType": ["Name", "OrphaNumber"],
        "DisorderGroup": ["Name", "OrphaNumber"],
        "ExpertLinkList": ["ExpertLink"],
        "ExternalReferenceSource": ["Source"],
        # en_product1.xml
        "SynonymList": ["Synonym"],
        "DisorderAttributeList": ["DisorderAttribute"],
        "DisorderAttribute": ["Name"],
        "ReasonForInactivity": ["Name"],
        "TextAutoList": ["InfoList"],
        "InfoList": ["Info"],
        "DisorderSummaryInformationAssociationList": [
            "DisorderSummaryInformationAssociation"
        ],
        "DisorderSummaryInformationAssociation": ["SummaryInformation"],
        "SummaryInformation": [
            "LanguageOfName",
            "SummaryInformationTextSectionAssociationList",
        ],
        "LanguageOfName": ["Name"],
        "SummaryInformationTextSectionAssociationList": [
            "SummaryInformationTextSectionAssociation"
        ],
        "SummaryInformationTextSectionAssociation": ["TextSection"],
        "TextSection": ["Contents", "TextSectionType"],
        "TextSectionType": ["Name", "OrphaNumber"],
        "DisorderExternalReferenceSourceAssociationList": [
            "DisorderExternalReferenceSourceAssociation"
        ],
        "DisorderExternalReferenceSourceAssociation": [
            "DisorderMappingICD11RefUri",
            "DisorderMappingICDRefExtCode",
            "DisorderMappingICDRefUrl",
            "DisorderMappingICDSpecificityRelationship",
            "DisorderMappingProximityRelationship",
            "ExternalReferenceSource",
            "Reference",
        ],
        "DisorderMappingICDSpecificityRelationship": ["Name", "OrphaNumber"],
        "DisorderMappingProximityRelationship": ["Name", "OrphaNumber"],
        "DisorderDisorderAssociationList": ["DisorderDisorderAssociation"],
        "DisorderDisorderAssociation": ["RootDisorder", "TargetDisorder", "Type"],
        "RootDisorder": ["Name", "OrphaCode"],
        "TargetDisorder": ["Name", "OrphaCode"],
        # ``Type`` is the association type in product1 and product6.
        "Type": ["Name", "OrphaNumber"],
        # en_product4.xml
        "HpoDisorderAnnotation": [
            "HpoDisorderExternalReferenceSourceAssociationList",
            "ValidationDate",
        ],
        "HpoDisorderExternalReferenceSourceAssociationList": [
            "HpoDisorderExternalReferenceSourceAssociation"
        ],
        "HpoDisorderExternalReferenceSourceAssociation": [
            "ExternalReferenceSource",
            "Reference",
        ],
        "HpoDisorderAssociationList": ["HpoDisorderAssociation"],
        "HpoDisorderAssociation": [
            "DataVersion",
            "Hpo",
            "HpoCriteriaList",
            "HpoFrequency",
        ],
        "Hpo": ["HpoId", "HpoTerm"],
        "HpoCriteriaList": ["HpoCriteria"],
        "HpoCriteria": ["Name"],
        "HpoFrequency": ["Name"],
        # en_product6.xml
        "DisorderGeneAssociationList": ["DisorderGeneAssociation"],
        "DisorderGeneAssociation": ["Gene", "SourceOfValidation", "Type"],
        "Gene": [
            "GeneExternalReferenceSourceAssociationList",
            "GeneType",
            "Locus",
            "Name",
            "OrphaNumber",
            "PreviousNameList",
            "PreviousSymbolList",
            "Smb",
            "SynonymNameList",
            "SynonymSymbolList",
        ],
        "GeneExternalReferenceSourceAssociationList": [
            "GeneExternalReferenceSourceAssociation"
        ],
        "GeneExternalReferenceSourceAssociation": [
            "ExternalReferenceSource",
            "Reference",
        ],
        "GeneType": ["Name"],
        "Locus": ["Name"],
        # PreviousSymbolList and SynonymSymbolList are present and empty on
        # every gene of the 2026-12-14 release, so their item name is unknown.
        "PreviousNameList": ["PreviousName"],
        "SynonymNameList": ["SynonymName"],
        # en_product9_prev.xml
        "DisorderPrevalenceAssociationList": ["DisorderPrevalenceAssociation"],
        "DisorderPrevalenceAssociation": ["Prevalence"],
        "Prevalence": [
            "AverageValue",
            "CaseNumber",
            "Country",
            "ExpertValidation",
            "FamilyNumber",
            "OrphanetCalculation",
            "PrevalenceClass",
            "PrevalenceContinent",
            "PrevalenceExternalReferenceSourceAssociationList",
            "PrevalenceType",
        ],
        "Country": ["Name"],
        "PrevalenceClass": ["Name"],
        "PrevalenceContinent": ["Name"],
        "PrevalenceType": ["Name"],
        "PrevalenceExternalReferenceSourceAssociationList": [
            "PrevalenceExternalReferenceSourceAssociation"
        ],
        "PrevalenceExternalReferenceSourceAssociation": [
            "ExternalReferenceSource",
            "Reference",
        ],
        # en_product9_ages.xml
        "DisorderAverageAgeOfOnsetAssociationList": [
            "DisorderAverageAgeOfOnsetAssociation"
        ],
        "DisorderAverageAgeOfOnsetAssociation": ["AverageAgeOfOnset"],
        "AverageAgeOfOnset": ["Name"],
        "DisorderTypeOfInheritanceAssociationList": [
            "DisorderTypeOfInheritanceAssociation"
        ],
        "DisorderTypeOfInheritanceAssociation": ["TypeOfInheritance"],
        "TypeOfInheritance": ["Name"],
    }.items()
}

# Children every ``Disorder`` has in every product of the current layout.
_CURRENT_DISORDER_COMMON = frozenset(
    {"OrphaCode", "Name", "DisorderType", "DisorderGroup", "ExpertLinkList"}
)

# Per product: the children a ``Disorder`` always has beyond the common ones,
# and the ones it only sometimes has. A product whose ``Disorder`` lacks an
# "always" child has lost the list this module reads from it.
_CURRENT_DISORDER_CHILDREN: dict[str, tuple[frozenset[str], frozenset[str]]] = {
    "en_product1.xml": (
        frozenset(
            {
                "Active",
                "DisorderAttributeList",
                "DisorderDisorderAssociationList",
                "DisorderExternalReferenceSourceAssociationList",
                "DisorderSummaryInformationAssociationList",
                "SynonymList",
            }
        ),
        frozenset({"ReasonForInactivity", "TextAutoList"}),
    ),
    "en_product4.xml": (
        frozenset({"HpoDisorderAssociationList", "HpoDisorderAnnotation"}),
        frozenset(),
    ),
    "en_product6.xml": (frozenset({"DisorderGeneAssociationList"}), frozenset()),
    "en_product9_prev.xml": (
        frozenset({"DisorderPrevalenceAssociationList"}),
        frozenset(),
    ),
    "en_product9_ages.xml": (
        frozenset(
            {
                "DisorderAverageAgeOfOnsetAssociationList",
                "DisorderTypeOfInheritanceAssociationList",
            }
        ),
        frozenset(),
    ),
}

# Disorder buckets we emit cache files for.
_LEAF_GROUPS = frozenset({"Disorder", "Subtype of disorder"})

# Mapping-relation short codes seen in product1.
# (Letters in parens come from Orphadata's relation labels.)
_MAPPING_RELATION_SHORT = {
    "E (Exact mapping: the two concepts are equivalent)": "E",
    "NTBT (ORPHAcode is narrower than the targeted code used to represent it)": "NTBT",
    "BTNT (ORPHAcode is broader than the targeted code used to represent it)": "BTNT",
    "ND (Not yet decided/unable to decide)": "ND",
    "W (ORPHAcode is wrongly used to represent the targeted code)": "W",
}

# Curator-friendly labels for the short codes above. Used by the renderer so
# the cross-reference block reads as English ("Exact"/"Narrower"/...) rather
# than as cryptic acronyms.
_RELATION_LABEL = {
    "E": "Exact",
    "NTBT": "Narrower",
    "BTNT": "Broader",
    "ND": "Not yet decided",
    "W": "Wrong",
    "": "",
}

# External-ref source -> CURIE prefix used in our XREF lines.
# Where Orphanet's "Source" string already matches the CURIE prefix, we leave it.
_XREF_PREFIX = {
    "ICD-10": "ICD-10",
    "ICD-11": "ICD-11",
    "OMIM": "OMIM",
    "MONDO": "MONDO",
    "UMLS": "UMLS",
    "MeSH": "MeSH",
    "MedDRA": "MedDRA",
    "GARD": "GARD",
    "SNOMEDCT": "SNOMEDCT",
}


class UnrecognisedBulkDataError(ValueError):
    """A product file does not have the structure this module reads.

    Raised while the index is built, before any cache file is written. The
    message names the file, what was found and what was expected.
    """

    def __init__(self, *, product: str, found: str, expected: str):
        self.product = product
        self.found = found
        self.expected = expected
        super().__init__(
            f"Orphadata {product} is not in a layout this parser reads: {found}. "
            f"Expected {expected}.\n"
            "No cache file was written. Orphanet has probably changed its XML "
            "export; a record built from it would be missing sections. Update "
            "src/dismech/structured_sources/orphanet.py for the new layout "
            "before rebuilding (see docs/orphanet-xml-layout.md)."
        )


def _check_root(product: str, root: ET.Element) -> bool:
    """Check the root element; return True for the current (strict) layout."""
    if root.tag == _ROOT_PRE_2026_12:
        return False
    if root.tag != _ROOT_CURRENT:
        raise UnrecognisedBulkDataError(
            product=product,
            found=f"root element <{root.tag}>",
            expected=f"<{_ROOT_PRE_2026_12}> or <{_ROOT_CURRENT}>",
        )
    model = root.attrib.get("model", "")
    if model not in _KNOWN_MODELS:
        raise UnrecognisedBulkDataError(
            product=product,
            found=f'root element <{root.tag} model="{model}">',
            expected="model=" + " or ".join(f'"{m}"' for m in sorted(_KNOWN_MODELS)),
        )
    return True


def _check_structure(product: str, root: ET.Element) -> None:
    """Refuse a current-layout file with any element this module does not know.

    Checked for every ``Disorder``: its children are the ones listed for this
    product and none of the always-present ones is missing; below it, every
    element's children are the ones `_CURRENT_CHILDREN` lists; and an element
    with a ``count`` attribute has that many children.

    Not applied to the ``JDBOR`` layout. That layout is no longer published, so
    it cannot change again, and no complete file is left to list its elements
    from.
    """
    disorder_list = root.find("DisorderList")
    if disorder_list is None:
        raise UnrecognisedBulkDataError(
            product=product,
            found=f"no <DisorderList> below <{root.tag}>",
            expected=f"<{root.tag}><DisorderList><Disorder>...",
        )
    _check_count(product, disorder_list)
    always, sometimes = _CURRENT_DISORDER_CHILDREN[product]
    always = always | _CURRENT_DISORDER_COMMON
    allowed = always | sometimes
    for disorder in disorder_list:
        if disorder.tag != "Disorder":
            raise UnrecognisedBulkDataError(
                product=product,
                found=f"<{disorder.tag}> below <DisorderList>",
                expected="only <Disorder> elements there",
            )
        present = {child.tag for child in disorder}
        where = f"ORPHA:{_text(disorder.find('OrphaCode')) or '?'}"
        if present - allowed:
            raise UnrecognisedBulkDataError(
                product=product,
                found=(
                    f"unknown element <{min(present - allowed)}> "
                    f"below <Disorder> ({where})"
                ),
                expected="one of " + ", ".join(f"<{t}>" for t in sorted(allowed)),
            )
        if always - present:
            raise UnrecognisedBulkDataError(
                product=product,
                found=(
                    f"<Disorder> ({where}) has no "
                    f"<{min(always - present)}>"
                ),
                expected="every <Disorder> to have "
                + ", ".join(f"<{t}>" for t in sorted(always)),
            )
        for child in disorder:
            _check_children(product, child, where)


def _check_children(product: str, el: ET.Element, where: str) -> None:
    allowed = _CURRENT_CHILDREN.get(el.tag, frozenset())
    _check_count(product, el, where)
    for child in el:
        if child.tag not in allowed:
            raise UnrecognisedBulkDataError(
                product=product,
                found=f"unknown element <{child.tag}> below <{el.tag}> ({where})",
                expected=(
                    "one of " + ", ".join(f"<{t}>" for t in sorted(allowed))
                    if allowed
                    else f"<{el.tag}> to have no child elements"
                ),
            )
        _check_children(product, child, where)


def _check_count(product: str, el: ET.Element, where: str = "") -> None:
    declared = el.attrib.get("count")
    if declared is None or declared == str(len(el)):
        return
    raise UnrecognisedBulkDataError(
        product=product,
        found=(
            f'<{el.tag} count="{declared}"> with {len(el)} child element(s)'
            + (f" ({where})" if where else "")
        ),
        expected="as many child elements as the count attribute says",
    )


class _FieldYield:
    """Count, per field, how many items were read and how many had a value.

    A field that is read from many items and found in none of them was almost
    certainly renamed, not left empty by Orphanet: every gene in the 2026-12-14
    product6 had a symbol, and the parser found none. `require` turns that
    into an error. A field missing from only some items is ordinary data and
    passes, as does a file with no items at all.
    """

    def __init__(self, product: str) -> None:
        self.product = product
        self.seen: Counter[str] = Counter()
        self.found: Counter[str] = Counter()
        self.looked_in: dict[str, str] = {}

    def note(self, label: str, value: object, looked_in: str) -> None:
        self.seen[label] += 1
        if value:
            self.found[label] += 1
        self.looked_in[label] = looked_in

    def require(self) -> None:
        for label, seen in self.seen.items():
            if self.found[label]:
                continue
            raise UnrecognisedBulkDataError(
                product=self.product,
                found=f"{label}: read {seen} and found a value in none",
                expected=f"a value at {self.looked_in[label]}",
            )


@dataclass
class _DisorderRecord:
    """Aggregated data for one ORPHA disorder across all five products."""

    orpha_code: str
    name: str
    expert_link: str = ""
    disorder_type: str = ""
    disorder_group: str = ""
    synonyms: list[str] = field(default_factory=list)
    definition: str = ""
    xrefs: list[tuple[str, str, str]] = field(default_factory=list)
    # phenotypes: list of (hpo_id, hpo_label, frequency_label, diagnostic_criteria)
    phenotypes: list[tuple[str, str, str, str]] = field(default_factory=list)
    # genes: list of (symbol, name, hgnc_id, association_type, source_of_validation)
    genes: list[tuple[str, str, str, str, str]] = field(default_factory=list)
    # prevalence: list of (type, qualification, val_class, geographic, source);
    # source is already in its rendered form (see `_clean_source`).
    prevalence: list[tuple[str, str, str, str, str]] = field(default_factory=list)
    # inheritance modes
    inheritance: list[str] = field(default_factory=list)
    # age of onset categories
    age_of_onset: list[str] = field(default_factory=list)
    # age of death categories
    age_of_death: list[str] = field(default_factory=list)
    # disorder-disorder associations (e.g. deprecation/merge relations):
    # list of (root_code, root_name, relation, target_code, target_name)
    related_disorders: list[tuple[str, str, str, str, str]] = field(
        default_factory=list
    )
    # non-empty-label disorder flags (e.g. "Deprecated entity", "Inactive")
    status_flags: list[str] = field(default_factory=list)


class OrphanetSource(StructuredSource):
    """Structured-database source for Orphanet rare-disease records."""

    prefix: ClassVar[str] = "ORPHA"
    id_pattern: ClassVar[re.Pattern] = re.compile(r"^\d+$")

    # The canonical pin lives in `data/orphadata/MANIFEST.yaml`; ``bulk_files``
    # is populated lazily via :meth:`load_manifest`.
    bulk_files: ClassVar[tuple[BulkFile, ...]] = ()

    @classmethod
    def load_manifest(cls, manifest_path: Path) -> None:
        """Populate ``bulk_files`` and ``snapshot_date`` from a manifest YAML."""
        from ruamel.yaml import YAML

        yaml = YAML(typ="safe")
        data = yaml.load(manifest_path)
        bf = tuple(
            BulkFile(
                name=entry["name"],
                url=entry["url"],
                sha256=entry.get("sha256", ""),
                description=entry.get("description", ""),
            )
            for entry in data.get("bulk_files", [])
        )
        cls.bulk_files = bf
        cls._manifest_snapshot_date = str(data.get("snapshot_date", ""))

    # ----- indexing -----

    def build_index(self) -> dict[str, _DisorderRecord]:
        missing = [n for n in _PRODUCT_FILES if not (self.data_dir / n).exists()]
        if missing:
            raise MissingBulkDataError(
                source="Orphadata",
                data_dir=self.data_dir,
                missing=missing,
                remedy="just refresh-orphadata",
            )
        records: dict[str, _DisorderRecord] = {}
        snapshot = self._load_product1(records)
        self._snapshot_date = snapshot
        self._load_product4(records)
        self._load_product6(records)
        self._load_product9_prev(records)
        self._load_product9_ages(records)
        # Filter: keep only leaf-shape disorders.
        return {
            code: rec
            for code, rec in records.items()
            if rec.disorder_group in _LEAF_GROUPS
        }

    def identifiers(self) -> Iterable[str]:
        return sorted(self.index().keys(), key=lambda c: int(c))

    @property
    def snapshot_date(self) -> str:
        """Date of the Orphadata release the records were built from.

        The manifest's ``snapshot_date`` is used only while every bulk file on
        disk matches its pin. Otherwise it describes a release that was not
        read, so the product1 root ``date`` attribute is used instead, as the
        ClinGen source stamps its export's own date (#13575, #10798).
        """
        if not getattr(self, "_snapshot_date", None):
            self.index()
        manifest_date = getattr(type(self), "_manifest_snapshot_date", "")
        if manifest_date and self._files_match_pin():
            return manifest_date
        return self._snapshot_date or ""

    def _files_match_pin(self) -> bool:
        """Whether every pinned bulk file on disk has its pinned sha256."""
        cached = getattr(self, "_pin_matches", None)
        if cached is not None:
            return cached
        drifted = [
            bf.name
            for bf in type(self).bulk_files
            if bf.sha256 and _sha256_of(self.data_dir / bf.name) != bf.sha256
        ]
        if drifted:
            logger.warning(
                "Orphadata files differ from the manifest pin (%s); cache files are "
                "stamped with the release date in en_product1.xml (%s), not the "
                "pin's snapshot_date (%s).",
                ", ".join(drifted),
                self._snapshot_date or "unknown",
                getattr(type(self), "_manifest_snapshot_date", ""),
            )
        self._pin_matches = not drifted
        return self._pin_matches

    # ----- product loaders -----

    def _parse(self, product: str) -> ET.Element:
        """Parse one product file and check that its layout is one we read."""
        root = ET.parse(self.data_dir / product).getroot()
        if _check_root(product, root):
            _check_structure(product, root)
        return root

    def _load_product1(self, records: dict[str, _DisorderRecord]) -> str:
        product = "en_product1.xml"
        root = self._parse(product)
        y = _FieldYield(product)
        snapshot = root.attrib.get("date", "").split(" ")[0]  # YYYY-MM-DD
        for d in root.iter("Disorder"):
            code = _text(d.find("OrphaCode"))
            y.note("disorder OrphaCode", code, "Disorder/OrphaCode")
            if not code:
                continue
            rec = records.setdefault(
                code,
                _DisorderRecord(orpha_code=code, name=_text(d.find("Name"))),
            )
            rec.name = _text(d.find("Name")) or rec.name
            rec.expert_link = _text(_first(d, "ExpertLink", "ExpertLinkList/ExpertLink"))
            rec.disorder_type = _text(d.find("DisorderType/Name"))
            rec.disorder_group = _text(d.find("DisorderGroup/Name"))
            y.note("disorder name", rec.name, "Disorder/Name")
            y.note("disorder type", rec.disorder_type, "Disorder/DisorderType/Name")
            y.note("disorder group", rec.disorder_group, "Disorder/DisorderGroup/Name")
            rec.synonyms = [
                s for s in (_text(syn) for syn in d.findall("SynonymList/Synonym")) if s
            ]
            # definition
            for ts in _findall(d, *_TEXT_SECTION_PATHS):
                tt = _text(ts.find("TextSectionType/Name"))
                contents = _normalize_whitespace(_text(ts.find("Contents")))
                y.note(
                    "summary text section type",
                    tt,
                    "TextSection/TextSectionType/Name",
                )
                y.note("summary text section contents", contents, "TextSection/Contents")
                if tt == "Definition" and not rec.definition:
                    rec.definition = contents
            # external refs
            xrefs: list[tuple[str, str, str]] = []
            for x in _findall(d, *_DISORDER_XREF_PATHS):
                source = _text(_first(x, "Source", "ExternalReferenceSource/Source"))
                ref = _text(x.find("Reference"))
                relation_label = _text(
                    _first(
                        x,
                        "DisorderMappingRelation/Name",
                        "DisorderMappingProximityRelationship/Name",
                    )
                )
                y.note(
                    "cross-reference source",
                    source,
                    "Source or ExternalReferenceSource/Source",
                )
                y.note("cross-reference identifier", ref, "Reference")
                y.note(
                    "cross-reference mapping relation",
                    relation_label,
                    "DisorderMappingRelation/Name or "
                    "DisorderMappingProximityRelationship/Name",
                )
                if not source or not ref:
                    continue
                relation_short = _MAPPING_RELATION_SHORT.get(
                    relation_label, relation_label.split(" ", 1)[0] if relation_label else ""
                )
                xrefs.append((source, ref, relation_short))
            rec.xrefs = xrefs
            # disorder-disorder associations (e.g. "Moved to" deprecation/merge
            # relations). One side of each association is this record itself,
            # marked with cycle="true" and carrying no OrphaCode/Name children.
            related: list[tuple[str, str, str, str, str]] = []
            for assoc in d.findall(
                "DisorderDisorderAssociationList/DisorderDisorderAssociation"
            ):
                root_el = assoc.find("RootDisorder")
                target_el = assoc.find("TargetDisorder")
                rel_type = _text(
                    _first(assoc, "DisorderDisorderAssociationType/Name", "Type/Name")
                )
                y.note(
                    "disorder-disorder association type",
                    rel_type,
                    "DisorderDisorderAssociationType/Name or Type/Name",
                )
                y.note(
                    "disorder-disorder association sides",
                    root_el is not None and target_el is not None,
                    "RootDisorder and TargetDisorder",
                )
                if root_el is None or target_el is None or not rel_type:
                    continue
                if root_el.attrib.get("cycle") == "true":
                    root_code, root_name = code, rec.name
                else:
                    root_code = _text(root_el.find("OrphaCode"))
                    root_name = _text(root_el.find("Name"))
                if target_el.attrib.get("cycle") == "true":
                    target_code, target_name = code, rec.name
                else:
                    target_code = _text(target_el.find("OrphaCode"))
                    target_name = _text(target_el.find("Name"))
                if not root_code or not target_code:
                    continue
                related.append((root_code, root_name, rel_type, target_code, target_name))
            rec.related_disorders = related
            rec.status_flags = _status_flags(d)
        if not records:
            raise UnrecognisedBulkDataError(
                product=product,
                found="no <Disorder> with an <OrphaCode>",
                expected="one <Disorder> per ORPHA code below <DisorderList>",
            )
        y.require()
        return snapshot

    def _load_product4(self, records: dict[str, _DisorderRecord]) -> None:
        product = "en_product4.xml"
        root = self._parse(product)
        y = _FieldYield(product)
        for d in root.iter("Disorder"):
            code = _text(d.find("OrphaCode"))
            y.note("disorder OrphaCode", code, "Disorder/OrphaCode")
            rec = records.get(code)
            phens: list[tuple[str, str, str, str]] = []
            for assoc in _findall(
                d,
                "HPODisorderAssociationList/HPODisorderAssociation",
                "HpoDisorderAssociationList/HpoDisorderAssociation",
            ):
                hpo_id = _text(_first(assoc, "HPO/HPOId", "Hpo/HpoId"))
                hpo_label = _text(_first(assoc, "HPO/HPOTerm", "Hpo/HpoTerm"))
                freq = _text(_first(assoc, "HPOFrequency/Name", "HpoFrequency/Name"))
                diag = _text(
                    _first(assoc, "DiagnosticCriteria", "HpoCriteriaList/HpoCriteria/Name")
                )
                y.note("phenotype HPO id", hpo_id, "HPO/HPOId or Hpo/HpoId")
                y.note("phenotype HPO term", hpo_label, "HPO/HPOTerm or Hpo/HpoTerm")
                y.note(
                    "phenotype frequency",
                    freq,
                    "HPOFrequency/Name or HpoFrequency/Name",
                )
                if hpo_id:
                    phens.append((hpo_id, hpo_label, freq, diag))
            if rec is not None:
                rec.phenotypes = phens
        y.require()

    def _load_product6(self, records: dict[str, _DisorderRecord]) -> None:
        product = "en_product6.xml"
        root = self._parse(product)
        y = _FieldYield(product)
        for d in root.iter("Disorder"):
            code = _text(d.find("OrphaCode"))
            y.note("disorder OrphaCode", code, "Disorder/OrphaCode")
            rec = records.get(code)
            genes: list[tuple[str, str, str, str, str]] = []
            for assoc in d.findall(
                "DisorderGeneAssociationList/DisorderGeneAssociation"
            ):
                gene = assoc.find("Gene")
                y.note("gene association gene", gene is not None, "Gene")
                if gene is None:
                    continue
                symbol = _text(_first(gene, "Symbol", "Smb"))
                name = _text(gene.find("Name"))
                hgnc = ""
                gene_xrefs = _findall(gene, *_GENE_XREF_PATHS)
                for x in gene_xrefs:
                    x_source = _text(_first(x, "Source", "ExternalReferenceSource/Source"))
                    if x_source == "HGNC":
                        hgnc = _text(x.find("Reference"))
                        break
                assoc_type = _text(
                    _first(assoc, "DisorderGeneAssociationType/Name", "Type/Name")
                )
                source_val = _text(assoc.find("SourceOfValidation"))
                y.note("gene symbol", symbol, "Gene/Symbol or Gene/Smb")
                y.note("gene name", name, "Gene/Name")
                y.note(
                    "gene association type",
                    assoc_type,
                    "DisorderGeneAssociationType/Name or Type/Name",
                )
                if gene_xrefs:
                    y.note(
                        "gene HGNC identifier",
                        hgnc,
                        "a gene external reference whose Source is HGNC",
                    )
                genes.append((symbol, name, hgnc, assoc_type, source_val))
            if rec is not None:
                rec.genes = genes
        y.require()

    def _load_product9_prev(self, records: dict[str, _DisorderRecord]) -> None:
        product = "en_product9_prev.xml"
        root = self._parse(product)
        y = _FieldYield(product)
        for d in root.iter("Disorder"):
            code = _text(d.find("OrphaCode"))
            y.note("disorder OrphaCode", code, "Disorder/OrphaCode")
            rec = records.get(code)
            prevs: list[tuple[str, str, str, str, str]] = []
            for p in d.findall("PrevalenceList/Prevalence"):
                ptype = _text(p.find("PrevalenceType/Name"))
                qual = _text(p.find("PrevalenceQualification/Name"))
                pclass = _text(p.find("PrevalenceClass/Name"))
                geog = _text(p.find("PrevalenceGeographic/Name"))
                source = _text(p.find("Source"))
                prevs.append(
                    (ptype, qual, pclass, geog, _clean_source(source) if source else "")
                )
            for p in d.findall(
                "DisorderPrevalenceAssociationList/DisorderPrevalenceAssociation/Prevalence"
            ):
                ptype, qual = _current_prevalence_type(_text(p.find("PrevalenceType/Name")))
                pclass = _text(p.find("PrevalenceClass/Name"))
                geog = _country_label(_text(p.find("Country/Name"))) or _text(
                    p.find("PrevalenceContinent/Name")
                )
                prevs.append((ptype, qual, pclass, geog, _current_prevalence_source(p)))
            for ptype, _qual, pclass, geog, source in prevs:
                y.note("prevalence type", ptype, "PrevalenceType/Name")
                y.note("prevalence class", pclass, "PrevalenceClass/Name")
                y.note(
                    "prevalence region",
                    geog,
                    "PrevalenceGeographic/Name, or Country/Name or "
                    "PrevalenceContinent/Name",
                )
                y.note(
                    "prevalence source",
                    source,
                    "Source, or ExpertValidation, OrphanetCalculation and "
                    "PrevalenceExternalReferenceSourceAssociationList",
                )
            if rec is not None:
                rec.prevalence = prevs
        y.require()

    def _load_product9_ages(self, records: dict[str, _DisorderRecord]) -> None:
        product = "en_product9_ages.xml"
        root = self._parse(product)
        y = _FieldYield(product)
        for d in root.iter("Disorder"):
            code = _text(d.find("OrphaCode"))
            y.note("disorder OrphaCode", code, "Disorder/OrphaCode")
            rec = records.get(code)
            lists: dict[str, list[str]] = {}
            for label, paths in _AGES_PATHS.items():
                names = [_text(a.find("Name")) for a in _findall(d, *paths)]
                for name in names:
                    y.note(label, name, " or ".join(f"{p}/Name" for p in paths))
                lists[label] = sorted({n for n in names if n})
            if rec is not None:
                rec.age_of_onset = lists["age of onset"]
                rec.age_of_death = lists["age of death"]
                rec.inheritance = lists["type of inheritance"]
        y.require()

    # ----- serialization -----

    def serialize(self, identifier: str) -> ReferenceCacheEntry:
        # Accept "ORPHA:558", "Orphanet:558", or bare "558". `removeprefix`
        # is used because `lstrip` removes a *character set*, not a literal
        # prefix — e.g. `"Orphanet:558".lstrip("ORPHA:")` would yield
        # `"rphanet:558"` (stops at lowercase `r`).
        for _prefix in ("ORPHA:", "Orphanet:"):
            if identifier.startswith(_prefix):
                identifier = identifier[len(_prefix):]
                break
        rec = self.index().get(identifier)
        if rec is None:
            raise KeyError(f"ORPHA:{identifier} not found in Orphanet index")

        body = "\n".join(self._render_body(rec)) + "\n"
        return ReferenceCacheEntry(
            reference_id=f"ORPHA:{rec.orpha_code}",
            title=rec.name,
            body=body,
            content_type="structured_record",
            extra_frontmatter={"database": "Orphanet"},
        )

    def _render_body(self, rec: _DisorderRecord) -> Iterator[str]:
        """Render a mixed body: markdown prose + bullets for short lists,
        markdown tables for tabular data.

        Tables use a literal ``|`` separator so curator-quoted snippets
        stay readable in YAML — no fragile column padding to type. A
        single row like ``HP:0001166 | Arachnodactyly | Very frequent
        (99-80%)`` is a stable substring of the cached body.
        """
        yield f"# ORPHA:{rec.orpha_code}  {rec.name}"
        yield ""

        # Identification line — short prose, no fence needed.
        type_str = rec.disorder_type or "?"
        group_str = rec.disorder_group or "?"
        yield f"**ORPHA:{rec.orpha_code}** — {rec.name} ({type_str}, {group_str})"
        yield ""

        if rec.status_flags:
            yield f"**Status:** {'; '.join(rec.status_flags)}"
            yield ""

        # Synonyms — bullets are friendlier than a table for short lists.
        if rec.synonyms:
            yield "## Synonyms"
            yield ""
            for syn in sorted(rec.synonyms):
                yield f"- {syn}"
            yield ""

        # Definition — paragraph prose; the most-quoted block.
        if rec.definition:
            yield "## Definition"
            yield ""
            yield rec.definition
            yield ""

        # Inheritance — bullets.
        if rec.inheritance:
            yield "## Inheritance"
            yield ""
            for inh in rec.inheritance:
                yield f"- {inh}"
            yield ""

        # Age of onset / death — bullets.
        if rec.age_of_onset or rec.age_of_death:
            yield "## Natural history"
            yield ""
            for a in rec.age_of_onset:
                yield f"- Age of onset: {a}"
            for a in rec.age_of_death:
                yield f"- Age of death: {a}"
            yield ""

        # Epidemiology — markdown table.
        if rec.prevalence:
            yield "## Epidemiology"
            yield ""
            rows = sorted(
                rec.prevalence,
                key=lambda p: (p[3] or "", p[0] or "", p[2] or "", p[4] or ""),
            )
            data_rows = [
                (
                    pclass or "-",
                    geog or "-",
                    ptype or "-",
                    source or "-",
                )
                for ptype, _qual, pclass, geog, source in rows
            ]
            yield from _md_table(["Class", "Region", "Type", "Source"], data_rows)
            yield ""

        # Genes — markdown table.
        if rec.genes:
            yield "## Genes"
            yield ""
            rows_g = sorted(rec.genes, key=lambda g: (g[0] or "", g[3] or ""))
            data_rows = [
                (sym or "-", name or "-", _hgnc(hgnc), assoc or "-")
                for sym, name, hgnc, assoc, _src in rows_g
            ]
            yield from _md_table(
                ["Symbol", "Name", "HGNC", "Association"], data_rows
            )
            yield ""

        # Phenotypes — markdown table.
        if rec.phenotypes:
            yield "## Phenotypes"
            yield ""
            rows_p = sorted(rec.phenotypes, key=lambda p: (p[0] or ""))
            data_rows = [
                (hpo_id, label or "-", freq or "-")
                for hpo_id, label, freq, _diag in rows_p
            ]
            yield from _md_table(["HPO ID", "Phenotype", "Frequency"], data_rows)
            yield ""

        # Cross-references — markdown table.
        if rec.xrefs:
            yield "## Cross-references"
            yield ""
            seen: set[tuple[str, str, str]] = set()
            rows_x: list[tuple[str, str]] = []
            for source, ref, relation in sorted(rec.xrefs):
                key = (source, ref, relation)
                if key in seen:
                    continue
                seen.add(key)
                prefix = _XREF_PREFIX.get(source, source)
                rows_x.append(
                    (f"{prefix}:{ref}", _RELATION_LABEL.get(relation, relation) or "-")
                )
            yield from _md_table(["Reference", "Mapping"], rows_x)
            yield ""

        # Related disorders — markdown table. Captures Orphanet's
        # disorder-disorder associations, notably "Moved to" deprecation/merge
        # relations (e.g. a deprecated entity moved into a surviving concept).
        if rec.related_disorders:
            yield "## Related disorders"
            yield ""
            rows_r = sorted(
                rec.related_disorders, key=lambda r: (r[2], int(r[0]), int(r[3]))
            )
            data_rows = [
                (f"ORPHA:{root_code}", root_name or "-", rel, f"ORPHA:{target_code}", target_name or "-")
                for root_code, root_name, rel, target_code, target_name in rows_r
            ]
            yield from _md_table(
                ["Root", "Root Disorder", "Relation", "Target", "Target Disorder"],
                data_rows,
            )
            yield ""

        # Provenance footer — prose.
        yield "## Source"
        yield ""
        yield (
            f"Orphadata snapshot **{self.snapshot_date or 'unknown'}** "
            f"(`en_product1+4+6+9_prev+9_ages`). "
            "Licensed under "
            "[CC-BY 4.0](https://creativecommons.org/licenses/by/4.0/)."
        )
        if rec.expert_link:
            yield ""
            yield f"[Orpha.net entry]({rec.expert_link})"


# ----- helpers -----

# Each tuple lists one path per layout: pre-2026-12 first, current second.
_TEXT_SECTION_PATHS = (
    "SummaryInformationList/SummaryInformation/TextSectionList/TextSection",
    ("DisorderSummaryInformationAssociationList/DisorderSummaryInformationAssociation"
    "/SummaryInformation/SummaryInformationTextSectionAssociationList"
    "/SummaryInformationTextSectionAssociation/TextSection"),
)
_DISORDER_XREF_PATHS = (
    "ExternalReferenceList/ExternalReference",
    ("DisorderExternalReferenceSourceAssociationList"
    "/DisorderExternalReferenceSourceAssociation"),
)
_GENE_XREF_PATHS = (
    "ExternalReferenceList/ExternalReference",
    "GeneExternalReferenceSourceAssociationList/GeneExternalReferenceSourceAssociation",
)
# The 2026-12-14 release has no age-of-death element under any name; the path
# given for it is the pre-2026-12 one only.
_AGES_PATHS = {
    "age of onset": (
        "AverageAgeOfOnsetList/AverageAgeOfOnset",
        ("DisorderAverageAgeOfOnsetAssociationList"
        "/DisorderAverageAgeOfOnsetAssociation/AverageAgeOfOnset"),
    ),
    "age of death": ("AverageAgeOfDeathList/AverageAgeOfDeath",),
    "type of inheritance": (
        "TypeOfInheritanceList/TypeOfInheritance",
        ("DisorderTypeOfInheritanceAssociationList"
        "/DisorderTypeOfInheritanceAssociation/TypeOfInheritance"),
    ),
}


def _first(el: ET.Element, *paths: str) -> ET.Element | None:
    """The first element found at any of ``paths`` (one per layout)."""
    for path in paths:
        found = el.find(path)
        if found is not None:
            return found
    return None


def _findall(el: ET.Element, *paths: str) -> list[ET.Element]:
    """Every element at any of ``paths`` (one per layout)."""
    return [found for path in paths for found in el.findall(path)]


def _status_flags(d: ET.Element) -> list[str]:
    """Deprecation and inactivation markers of a product1 ``Disorder``.

    Before 2026-12 these were the labelled entries of ``DisorderFlagList``.
    The current layout spreads the same labels over three elements: ``Active``
    (``false`` is the old "Inactive" flag), ``ReasonForInactivity`` and
    ``DisorderAttributeList``.
    """
    flags = {_text(fl.find("Label")) for fl in d.findall("DisorderFlagList/DisorderFlag")}
    if _text(d.find("Active")) == "false":
        flags.add("Inactive")
    flags.add(_text(d.find("ReasonForInactivity/Name")))
    flags.update(
        _text(a.find("Name")) for a in d.findall("DisorderAttributeList/DisorderAttribute")
    )
    return sorted(flag for flag in flags if flag)

# Before 2026-12 a prevalence row had a type ("Point prevalence", ...,
# "Cases/families") and a ``PrevalenceQualification`` that, for the last type,
# said which of the two it was. The current layout has no qualification element
# and puts that distinction in the type itself. The Type column keeps the
# earlier wording, which is what existing records and the rows quoted from them
# show; the finer value goes where the qualification used to.
_CURRENT_CASE_TYPES = frozenset({"Case(s)", "Family(ies)"})

# Words left in lower case when a country name is taken out of capitals.
_COUNTRY_SMALL_WORDS = frozenset({"of", "and", "the"})


def _current_prevalence_type(ptype: str) -> tuple[str, str]:
    """(type, qualification) for a current-layout ``PrevalenceType`` name."""
    if ptype in _CURRENT_CASE_TYPES:
        return "Cases/families", ptype
    return ptype, ""


def _country_label(name: str) -> str:
    """Country name as records have always shown it.

    The current layout prints countries in capitals ("KOREA, REPUBLIC OF");
    earlier releases printed "Korea, Republic of". Only the case changes.
    """
    if not name.isupper():
        return name
    words = [
        word if word in _COUNTRY_SMALL_WORDS else word[:1].upper() + word[1:]
        for word in name.lower().split(" ")
    ]
    return " ".join(words)


def _current_prevalence_source(p: ET.Element) -> str:
    """The Source cell for a current-layout ``Prevalence``.

    Before 2026-12 the source was one string such as
    ``8151638[PMID]_ [EXPERT]``. The current layout holds the same facts in
    three places: a list of references, ``ExpertValidation`` and
    ``OrphanetCalculation``. A reference with source ``PMID`` or ``DOI`` is
    shown with its identifier; any other reference is shown as ``OTHER``, as
    before. ``EXPERT`` follows when the row is expert-validated; the earlier
    string sometimes put it first, and nothing now says where it stood. A row that has
    neither and is marked as calculated by Orphanet is ``ORPHANET``, which is
    what such rows read in records built from the 2026-06 release.
    """
    tokens: list[str] = []
    assocs = p.findall(
        "PrevalenceExternalReferenceSourceAssociationList"
        "/PrevalenceExternalReferenceSourceAssociation"
    )
    # The file lists references in no stable order. Their ``id`` attributes
    # ascend in the order the 2026-06 source string gave them, so sort on that.
    for assoc in sorted(assocs, key=_numeric_id):
        source = _text(assoc.find("ExternalReferenceSource/Source"))
        ref = _text(assoc.find("Reference")).replace(" ", "")
        if source in {"PMID", "DOI"} and ref:
            tokens.append(f"{source}:{ref}")
        elif source:
            tokens.append(source.upper())
    if _text(p.find("ExpertValidation")) == "true":
        tokens.append("EXPERT")
    if not tokens and _text(p.find("OrphanetCalculation")) == "true":
        tokens.append("ORPHANET")
    return ",".join(tokens)


def _numeric_id(el: ET.Element) -> int:
    """The number in an ``id=":367159"`` attribute; 0 when there is none."""
    digits = re.sub(r"\D", "", el.attrib.get("id", ""))
    return int(digits) if digits else 0


def _md_table(headers: list[str], rows: list[tuple[str, ...]]) -> Iterator[str]:
    """Emit a markdown table.

    Cell values containing a literal pipe are escaped (``\\|``) so the
    table renders correctly. Curators quoting a row in YAML can write the
    natural ``X | Y | Z`` form without worrying about column widths.
    """
    def _esc(cell: str) -> str:
        return cell.replace("|", "\\|") if cell else "-"

    yield "| " + " | ".join(headers) + " |"
    yield "|" + "|".join(["---"] * len(headers)) + "|"
    for row in rows:
        yield "| " + " | ".join(_esc(cell) for cell in row) + " |"


def _text(el) -> str:
    if el is None:
        return ""
    return (el.text or "").strip()


def _normalize_whitespace(s: str) -> str:
    """Collapse interior whitespace so the definition is a single line."""
    return re.sub(r"\s+", " ", s).strip()


def _clean_source(s: str) -> str:
    """Compact the Orphadata 'Source' string for prevalence rows."""
    # Common pattern: "11389160[PMID]_9689990[PMID]_ [EXPERT]"
    parts = re.findall(r"(\d+)\[(\w+)\]|\[(\w+)\]", s)
    out: list[str] = []
    for pmid, kind, bare in parts:
        if pmid:
            out.append(f"PMID:{pmid}")
        elif bare:
            out.append(bare.upper())
    if not out:
        return s.strip().replace(" ", "")
    return ",".join(out)


def _hgnc(hgnc_id: str) -> str:
    if not hgnc_id:
        return "-"
    return f"hgnc:{hgnc_id}"
