# Environment probe for CELLxGENE Census analyses

This is a short technical probe, not a science question. In your code
execution environment, please do the following and report exact outputs:

1. Report CPU count (os.cpu_count and cgroup quota), total/available RAM, free
   disk in the working directory, Python version, and the wall-clock limit per
   code execution if you can determine it (e.g. run a 30 s sleep and report).
2. Check whether `cellxgene_census`, `tiledbsoma`, `scanpy`, `anndata`,
   `pandas`, `scipy`, `statsmodels` are importable; if not, try
   `pip install cellxgene-census` and report whether it succeeds (network
   access to PyPI) and how long it takes.
3. If cellxgene_census is available, open the latest stable Census
   (`cellxgene_census.open_soma(census_version="stable")`), report the census
   version, and count Homo sapiens cells with
   `cell_type_ontology_term_id == 'CL:0017000'` (pulmonary ionocyte) and
   `is_primary_data == True`, reading only obs columns
   (dataset_id, donor_id, disease, tissue_general). Report the timing.
4. Report total time of each step. Save a JSON summary of all the above as an
   artifact named probe.json.

Keep it to these steps; do not investigate further.
