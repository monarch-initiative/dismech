# Mechanism Browser

The mechanism browser (`app/mechanisms/index.html`, **Mechanisms → Browse** in
the site header) searches the knowledge base starting from a mechanism, where
the disorder browser starts from a disease.

## What a result is

| Result | What it is | What its card opens |
|---|---|---|
| Module | A conserved mechanism in `kb/modules/` | Its models, its module nodes, and the diseases with a node linked to any of them |
| Module node | One pathophysiology node of a module | Its models and the disease nodes that declare `conforms_to` against it |
| Disease node | One pathophysiology node of one entry in `kb/disorders/` | Its models, and the module node it conforms to, if any |

Only a `conforms_to` link groups diseases. Node names are free text, so two
disease nodes with the same name are two results. Ontology terms bound on a
node (GO, CL, CHEBI) are not results and are not searched.

Most disease nodes carry no `conforms_to` link, and the page header gives the
current share. A disease missing from a module node's list may still have the
mechanism, under a node nobody has linked; searching for the node by name finds
it.

## Models

Each card with models has a **models** toggle, listing them as animal, in vitro
and computational. These are the entry's `animal_models`,
`experimental_models` and `computational_models`, joined to a node through
`modeled_mechanisms[].target`.

| Result | Models listed |
|---|---|
| Disease node | Models of that disease linked to the node |
| Module node | Models curated on the module for the node, then the models of each disease node linked to it |
| Module | The models of all its nodes |

Two kinds of model link are left out: a model system that exists only inside a
proposed experiment, which has not been run, and a link whose target is not a
pathophysiology node of the same entry (a phenotype, for example).

## What is searched

A module or module node is found by its name, its module's name, its
description, and the names of the disease nodes linked to it. A disease node is
found by its name, its description, its disease's name, and the module node it
conforms to. Model names are not searched.

## Data file

The page loads `app/mechanisms/data.js` and nothing else from the knowledge
base. The file is derived: the `generate-pages` workflow writes it with
`just gen-mechanisms-data` and checks with `just check-mechanisms-links` that
every disease and module page it links to was rendered. It is not committed
from a hand-authored pull request (see [Page Build](page-build.md)).

```bash
just gen-mechanisms-data      # write app/mechanisms/data.js from kb/
just check-mechanisms-links   # every linked page exists and is not git-ignored
just serve-browser            # then open http://localhost:8000/app/mechanisms/
```

The exporter is `src/dismech/export/mechanisms_export.py`, whose module
docstring describes the file's layout. The rules that turn the file into
results, counts, filters and ordering are in
`app/mechanisms/mechanism_index.js`, tested by
`tests/js/mechanism_index.test.mjs`.
