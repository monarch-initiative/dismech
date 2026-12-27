"""What an animal-evidence worklist gets wrong when it is taken the easy way.

`animal_evidence_without_model` (issue #22095) answers "which entries cite
animal evidence that no model record accounts for". Three things make a
plausible-looking wrong answer, and each has a test here.

**A reference the model record cites is not unmodelled.** The whole point of
the report is to separate "the animal is in the entry only as a quote" from
"the animal is curated and this is a second citation of its paper". A walk that
only looks at `animal_models[].publication` misses a reference cited on a
`modeled_mechanisms` link or on one of its readouts -- the two evidence layers
CLAUDE.md asks to keep separate -- and reports a curated model's own paper as
unmodelled. Netherton syndrome after #22101 is the natural fixture.

**MeSH does not spell organisms the way curators do.** `model_taxon_census`
owns the species-to-clade mapping and was written for the free-text `species`
strings in `animal_models`, so it knows "mouse" and not MeSH's "Mice". Reusing
it without bridging that spelling reports every mouse paper in the corpus as
naming no organism, which is the most common case there is.

**An absent signal is not a negative one.** A reference with no cached record,
or one PubMed has not indexed, says nothing about the organism. Reporting it as
"no animal named" would turn missing data into a finding.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

import animal_evidence_without_model as aew
from animal_evidence_without_model import (
    SpeciesFacts,
    band_of,
    references_cited_by_models,
    sample,
    scan_entry,
)

# An entry shaped like Netherton syndrome after #22101: one paper cited as
# `MODEL_ORGANISM` evidence on a pathophysiology node *and* carried by a
# curated animal model, plus a second animal paper that no model mentions.
CURATED_ENTRY = {
    "name": "Netherton syndrome",
    "pathophysiology": [
        {
            "name": "Unchecked epidermal kallikrein protease activity",
            "evidence": [
                {
                    "reference": "DOI:10.1038/s42003-024-05780-y",
                    "snippet": "19-fold higher trypsin-like activity",
                    "evidence_source": "MODEL_ORGANISM",
                }
            ],
        },
        {
            "name": "Hair shaft structural fragility",
            "evidence": [
                {
                    "reference": "PMID:11111111",
                    "snippet": "a quote from a paper no model cites",
                    "evidence_source": "MODEL_ORGANISM",
                },
                {
                    "reference": "PMID:22222222",
                    "snippet": "a human clinical quote",
                    "evidence_source": "HUMAN_CLINICAL",
                },
            ],
        },
    ],
    "animal_models": [
        {
            "name": "Spink5 conditional knock-out mouse",
            "species": "Mouse (Mus musculus)",
            "publication": "DOI:10.1038/s42003-024-05780-y",
            "modeled_mechanisms": [
                {
                    "target": "Unchecked epidermal kallikrein protease activity",
                    "relationship": "RECAPITULATES",
                    "readouts": [
                        {
                            "name": "Trypsin-like activity in situ",
                            "target": "Unchecked epidermal kallikrein protease activity",
                            "evidence": [
                                {
                                    "reference": "PMID:33333333",
                                    "snippet": "a readout-level citation",
                                    "evidence_source": "MODEL_ORGANISM",
                                }
                            ],
                        }
                    ],
                }
            ],
        }
    ],
}

# An entry in the state the issue counts: animal evidence, no model sections.
BARE_ENTRY = {
    "name": "Some disease",
    "pathophysiology": [
        {
            "name": "A node",
            "evidence": [
                {
                    "reference": "PMID:44444444",
                    "snippet": "a mouse result",
                    "evidence_source": "MODEL_ORGANISM",
                }
            ],
        }
    ],
}


class StubSpecies:
    """Species facts without touching `references_cache/`."""

    def __init__(self, facts: dict[str, SpeciesFacts] | None = None) -> None:
        self._facts = facts or {}

    def facts(self, reference: str) -> SpeciesFacts:
        return self._facts.get(reference, SpeciesFacts(signal="no_cached_record"))


class TestWhatCountsAsModelled:
    def test_a_reference_on_the_model_publication_is_modelled(self):
        row = scan_entry(
            "kb/disorders/Netherton_Syndrome.yaml", CURATED_ENTRY, StubSpecies()
        )
        modelled = {r.reference: r.modelled for r in row.references}
        assert modelled["DOI:10.1038/s42003-024-05780-y"] is True

    def test_a_reference_only_on_a_readout_is_still_modelled(self):
        """A link's readout evidence is the model's citation too."""
        assert "PMID:33333333" in references_cited_by_models(CURATED_ENTRY)

    def test_a_reference_no_model_mentions_is_unmodelled(self):
        row = scan_entry(
            "kb/disorders/Netherton_Syndrome.yaml", CURATED_ENTRY, StubSpecies()
        )
        assert [r.reference for r in row.unmodelled] == ["PMID:11111111"]

    def test_only_model_organism_items_are_counted(self):
        """The grade is the only signal; a human item is not animal evidence."""
        row = scan_entry(
            "kb/disorders/Netherton_Syndrome.yaml", CURATED_ENTRY, StubSpecies()
        )
        assert "PMID:22222222" not in {r.reference for r in row.references}

    def test_an_entry_with_no_animal_evidence_is_not_a_row(self):
        assert scan_entry("kb/disorders/X.yaml", {"name": "X"}, StubSpecies()) is None

    def test_the_model_sections_an_entry_declares_are_recorded(self):
        curated = scan_entry("kb/disorders/N.yaml", CURATED_ENTRY, StubSpecies())
        bare = scan_entry("kb/disorders/S.yaml", BARE_ENTRY, StubSpecies())
        assert curated.has_animal_models is True
        assert bare.has_animal_models is False
        assert bare.has_experimental_models is False


class TestModelledElsewhere:
    """The 1,227-vs-1,197 gap, and why it is a lead rather than a verdict."""

    def test_which_section_cites_a_reference_is_recorded(self):
        sections = references_cited_by_models(CURATED_ENTRY)
        assert sections["DOI:10.1038/s42003-024-05780-y"] == {"animal_models"}

    def test_a_non_animal_model_record_does_not_count_as_modelled(self):
        """A whole-organism model filed in `experimental_models` is the
        #8199 workaround, so it is surfaced rather than treated as curated."""
        doc = {
            "name": "Auditory neuropathy",
            "pathophysiology": [
                {
                    "name": "A node",
                    "evidence": [
                        {
                            "reference": "PMID:55555555",
                            "snippet": "a mouse result",
                            "evidence_source": "MODEL_ORGANISM",
                        }
                    ],
                }
            ],
            "experimental_models": [
                {
                    "name": "Otoferlin-deficient mouse models",
                    "experimental_model_type": "OTHER",
                    "publication": "PMID:55555555",
                }
            ],
        }
        row = scan_entry("kb/disorders/A.yaml", doc, StubSpecies())
        assert [r.status for r in row.references] == ["MODELLED_ELSEWHERE"]
        assert [r.reference for r in row.modelled_elsewhere] == ["PMID:55555555"]
        # Not in the promotion worklist, and not sampled, because something
        # does account for it -- but not silently dropped either.
        assert row.unmodelled == []
        assert sample([row], 5) == []


def write_cache(cache_dir: Path, reference: str, keywords: list[str]) -> None:
    """A `references_cache/` file shaped the way the real ones are."""
    stem = reference.replace(":", "_")
    body = "\n".join(f"- {keyword}" for keyword in keywords)
    (cache_dir / f"{stem}.md").write_text(
        f"---\nreference_id: {reference}\ntitle: A paper\nkeywords:\n{body}\n"
        "content_type: abstract_only\n---\n\nAn abstract.\n",
        encoding="utf-8",
    )


class TestSpeciesSignal:
    """Read from the cited paper, since an evidence item cannot say (#13120)."""

    def test_a_strain_only_record_still_names_its_organism(self, tmp_path):
        """PubMed often indexes `Mice, Inbred C57BL` with no bare `Mice`.

        Looking the bridge up by the exact descriptor missed every strain
        form, which was 74 of the 75 references the first run of this report
        filed as naming an organism no clade covers.
        """
        write_cache(
            tmp_path,
            "PMID:27559680",
            ["Mice, Inbred C57BL", "Animals", "Disease Models, Animal"],
        )
        facts = aew.ReferenceSpecies(tmp_path).facts("PMID:27559680")
        assert facts.clades == ["mammal"]
        assert facts.signal == "clade"

    def test_other_inverted_animals_forms_name_no_organism(self, tmp_path):
        """`Animals, Wild` and `Animals, Zoo` are unspecific, not unmapped."""
        write_cache(tmp_path, "PMID:26013374", ["Animals, Wild", "Animals"])
        facts = aew.ReferenceSpecies(tmp_path).facts("PMID:26013374")
        assert facts.clades == []
        assert facts.signal == "animal_unspecified"

    def test_mesh_spellings_are_bridged_to_the_clade_mapping(self):
        """ "Mice" is how MeSH says it; `model_taxon_census` says "mouse"."""
        for descriptor in ("Mice", "Cricetinae", "Birds"):
            assert aew.clade_of(descriptor) == "unclassified", descriptor
            assert aew.clade_for_descriptor(descriptor) != "unclassified", descriptor

    def test_the_bridge_does_not_invent_a_clade(self):
        """It maps a spelling to a word `classify` knows, nothing more."""
        for descriptor, word in aew.DESCRIPTOR_SPELLINGS.items():
            assert aew.clade_of(word) == aew.clade_of(word.lower())
            assert descriptor != word

    def test_an_unspecific_descriptor_carries_no_clade(self):
        """ "Animals" says an animal was used, not which one."""
        for descriptor in (
            "Animals",
            "Animals, Genetically Modified",
            "Animals, Newborn",
            "Animals, Wild",
            "Disease Models, Animal",
            "Models, Animal",
        ):
            assert aew.is_unspecific_descriptor(descriptor), descriptor
            assert aew.clade_for_descriptor(descriptor) == "unclassified", descriptor

    def test_absent_data_is_not_a_negative_finding(self, tmp_path):
        """Three different silences, none of them "no animal"."""
        species = aew.ReferenceSpecies(tmp_path)
        assert species.facts("PMID:00000001").signal == "no_cached_record"

        write_cache(tmp_path, "PMID:00000002", [])
        assert species.facts("PMID:00000002").signal == "not_mesh_indexed"

        write_cache(tmp_path, "PMID:00000003", ["Humans", "Crystallography, X-Ray"])
        no_animal = species.facts("PMID:00000003")
        assert no_animal.signal == "no_animal_mesh"
        assert no_animal.clades == []
        assert no_animal.descriptors == []

    def test_humans_indexed_is_its_own_axis(self, tmp_path):
        """A paper indexed with both is not a weaker animal paper."""
        write_cache(tmp_path, "PMID:00000004", ["Mice", "Animals", "Humans"])
        facts = aew.ReferenceSpecies(tmp_path).facts("PMID:00000004")
        assert facts.signal == "clade"
        assert facts.clades == ["mammal"]
        assert facts.humans_indexed is True


class TestBandsAndSample:
    def test_bands_match_the_issue(self):
        assert [band_of(n) for n in (1, 2, 4, 5, 9, 10, 59)] == [
            "1",
            "2-4",
            "2-4",
            "5-9",
            "5-9",
            "10+",
            "10+",
        ]

    def _pool(self, count: int) -> list:
        rows = []
        for index in range(count):
            doc = {
                "name": f"Disease {index}",
                "pathophysiology": [
                    {
                        "name": "A node",
                        "evidence": [
                            {
                                "reference": f"PMID:{index:08d}",
                                "snippet": "x",
                                "evidence_source": "MODEL_ORGANISM",
                            }
                        ],
                    }
                ],
            }
            rows.append(scan_entry(f"kb/disorders/D{index}.yaml", doc, StubSpecies()))
        return rows

    def test_the_sample_is_reproducible_from_its_seed(self):
        pool = self._pool(40)
        assert [e.file for e in sample(pool, 5, "22095")] == [
            e.file for e in sample(pool, 5, "22095")
        ]

    def test_a_different_seed_draws_differently(self):
        pool = self._pool(40)
        assert [e.file for e in sample(pool, 5, "22095")] != [
            e.file for e in sample(pool, 5, "other")
        ]

    def test_an_entry_that_already_has_animal_models_is_not_sampled(self):
        curated = scan_entry("kb/disorders/N.yaml", CURATED_ENTRY, StubSpecies())
        bare = scan_entry("kb/disorders/S.yaml", BARE_ENTRY, StubSpecies())
        assert [e.file for e in sample([curated, bare], 5)] == ["kb/disorders/S.yaml"]

    def test_the_sample_spreads_across_strata(self):
        """A band of four must not be crowded out by a band of hundreds."""
        pool = self._pool(30)
        big = scan_entry(
            "kb/disorders/Big.yaml",
            {
                "name": "Big",
                "pathophysiology": [
                    {
                        "name": "A node",
                        "evidence": [
                            {
                                "reference": f"PMID:9{n:07d}",
                                "snippet": "x",
                                "evidence_source": "MODEL_ORGANISM",
                            }
                            for n in range(12)
                        ],
                    }
                ],
            },
            StubSpecies(),
        )
        picked = sample([*pool, big], 4)
        assert "kb/disorders/Big.yaml" in {e.file for e in picked}
