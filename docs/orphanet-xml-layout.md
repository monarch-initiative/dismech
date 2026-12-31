# Orphanet records and the Orphadata XML layout

Every `references_cache/ORPHA_<n>.md` record is built from five Orphadata XML
product files by `src/dismech/structured_sources/orphanet.py`. Orphadata serves
those files at unversioned URLs and has changed their element names without
notice. This page says which layouts the parser reads, what it does when a file
is in neither, and how the current layout is mapped onto the record a curator
quotes.

Orphadata is published by Orphanet under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## The two layouts

| | Up to mid-2026 | Release dated 2026-12-14 |
|---|---|---|
| Root element | `JDBOR` | `NJDBOR model="legacy"` |
| Gene symbol | `Gene/Symbol` | `Gene/Smb` |
| Gene HGNC identifier | `Gene/ExternalReferenceList/ExternalReference` | `Gene/GeneExternalReferenceSourceAssociationList/GeneExternalReferenceSourceAssociation`, source under `ExternalReferenceSource/Source` |
| Gene association type | `DisorderGeneAssociationType/Name` | `Type/Name` |
| Definition | `SummaryInformationList/SummaryInformation/TextSectionList/TextSection` | `DisorderSummaryInformationAssociationList/.../SummaryInformationTextSectionAssociation/TextSection` |
| Cross-references | `ExternalReferenceList/ExternalReference`, relation in `DisorderMappingRelation` | `DisorderExternalReferenceSourceAssociationList/DisorderExternalReferenceSourceAssociation`, relation in `DisorderMappingProximityRelationship` |
| Related disorders | `DisorderDisorderAssociationType/Name` | `Type/Name` |
| Status | labelled entries of `DisorderFlagList` | `Active`, `ReasonForInactivity`, `DisorderAttributeList` |
| Link to orpha.net | `ExpertLink` | `ExpertLinkList/ExpertLink` |
| Phenotypes | `HPODisorderAssociationList`, `HPO/HPOId`, `HPOFrequency` | `HpoDisorderAssociationList`, `Hpo/HpoId`, `HpoFrequency` |
| Prevalence | `PrevalenceList/Prevalence` | `DisorderPrevalenceAssociationList/DisorderPrevalenceAssociation/Prevalence` |
| Onset, inheritance | `AverageAgeOfOnsetList`, `TypeOfInheritanceList` | `DisorderAverageAgeOfOnsetAssociationList`, `DisorderTypeOfInheritanceAssociationList` |
| Age of death | `AverageAgeOfDeathList` | not in the release |

The parser reads each field under both names, so a checkout that still holds
files of the earlier layout rebuilds as before. The rows for the earlier layout
come from the parser as it stood and from its tests: the earlier files can no
longer be downloaded, so that column was not checked against a complete file.

## What happens when a file is in neither layout

A rename does not raise an error by itself. Looking up an element that is not
there returns nothing, the field reads as empty, and an empty section is left
out of the record. In December 2026 that produced records with no definition,
phenotypes or epidemiology, and gene rows made of dashes
([#22121](https://github.com/monarch-initiative/dismech/issues/22121)).

The rebuild now checks every product file before it writes anything. If a check
fails it prints the file, what it found and what it expected, exits 1, and
writes no cache file:

```
Orphadata en_product6.xml is not in a layout this parser reads: unknown element
<GeneSymbol> below <Gene> (ORPHA:2108). Expected one of <GeneType>, <Locus>, ...
No cache file was written. ...
```

`just fetch-reference ORPHA:<n>` goes through the same rebuild, so a curator
sees the same message. It is not a problem with the disease entry being
curated: do not edit the entry to work around it, and do not commit an
`ORPHA_*.md` file built some other way. Report it; the fix is in the parser.

The checks, and their limits:

| Check | Catches | Applies to |
|---|---|---|
| Root element is `JDBOR`, or `NJDBOR` with `model="legacy"` | a new model announced in the root | both layouts |
| Every element below a `Disorder` is one the December release had at that place | an element renamed, moved or added, at any depth | current layout |
| Every `Disorder` has the lists the parser reads | a list dropped from a product | current layout |
| An element with a `count` attribute has that many children | list items renamed or lost | current layout |
| A field read from at least one item is found in at least one | a field renamed so that it is found nowhere in the file | both layouts |
| `en_product1.xml` has at least one disorder | `Disorder` or `DisorderList` renamed | both layouts |

Not caught:

- A change in what a value says. Between the two releases Orphanet reworded
  the 100% frequency from "Obligate" to "Always present", and that passes.
- A field that is missing from some items and present in others. That is
  ordinary data: many disorders have no definition.
- An optional element dropped from the whole release, where the parser does
  not need it on every item. `PrevalenceQualification` and the age of death
  went this way.
- Anything in the earlier layout beyond the last two rows of the table. No
  complete file of it is left to list its elements from, and it will not
  change again.

A disorder for which Orphanet has no phenotypes, prevalence or genes still
builds; its record leaves those sections out, as before.

### When Orphanet adds an element

The element check also stops on an element that is merely new. That is on
purpose: a new element is how a moved field first shows up. Look at what it
holds, decide whether the record should carry it, and list it in
`_CURRENT_CHILDREN` (or `_CURRENT_DISORDER_CHILDREN`) in `orphanet.py`. If the
root `model` changes, read the whole file before adding the value to
`_KNOWN_MODELS`.

## How the December layout maps onto the Epidemiology table

The table has kept its four columns, `Class | Region | Type | Source`. Three
of them are now put together from differently shaped data.

**Type.** The earlier layout had a type `Cases/families` and a separate
`PrevalenceQualification` saying which of the two it was. The December layout
has no qualification element and uses `Case(s)` and `Family(ies)` as types.
Both are shown as `Cases/families`, as before. `PrevalenceQualification` also
held "Value and class" or "Class only" for the other types; the record never
showed it, and the December release does not carry it under any name.

**Region.** A row has a `Country`, a `PrevalenceContinent` (which includes
"Worldwide"), or neither. Countries are printed in capitals in the file
(`KOREA, REPUBLIC OF`) and are shown as before (`Korea, Republic of`). Rows
with neither element were labelled `Specific population` in the earlier
release. The December release has no such label, so the Region cell of those
rows is `-`.

**Source.** The earlier layout gave one string, such as
`8151638[PMID]_[EXPERT]`. The December layout gives a list of references, each
with its own source, plus two flags.

| In the file | In the Source cell |
|---|---|
| a reference with source `PMID` | `PMID:<id>` |
| a reference with source `DOI` | `DOI:<id>` |
| a reference with any other source | `OTHER` |
| `ExpertValidation` is `true` | `EXPERT`, after the references |
| no reference, not expert-validated, `OrphanetCalculation` is `true` | `ORPHANET` |

References are ordered by their `id` attribute, which reproduces the order of
the earlier string in every row where the two releases could be compared.
Where the earlier string put `EXPERT` before a PMID, it now comes after.

One difference is a correction. For the earlier layout the parser puts `PMID:`
in front of any number followed by a bracketed tag, so
`European Medicines Agency 2012[OTHER]` became `PMID:2012`
([#7518](https://github.com/monarch-initiative/dismech/issues/7518)). In the
December layout the source of each reference is its own element, and such a
row reads `OTHER`.
