# Spatial conduction in Brugada syndrome

The [report](../../docs/reports/rdc-brugada-conduction.md) maps the two rules in [conduction.pl](conduction.pl) to the disease entry and compares the outputs with its cited evidence.

Run `python3 analyses/rdc_brugada/run.py` from the repository root. Git fetches the pinned rdc into the ignored cache on first use. SWI-Prolog compiles the rules and Node.js runs each seed and geometry in [scenarios.json](scenarios.json). No package installation is required. Pass `--check` to replay and compare the committed [seed-level results](results.tsv) and [figure](../../docs/reports/data/brugada-conduction.svg).
