"""Constraint-based (flux balance) models of inborn errors of metabolism.

One genome-scale model is shared by many disorders. ``models/<model_id>/fba.yaml``
says which gene to knock out, on which diet, and which biomarkers to read, each
citing the KB record it comes from. See ``docs/flux-balance-models.md``.

* :mod:`dismech.fba.recon` - the pinned model file and an index over it
* :mod:`dismech.fba.gold_standard` - gene, biomarker, direction rows from ``kb/``
* :mod:`dismech.fba.biomarkers` - the knockout predictions (needs COBRApy)
* :mod:`dismech.fba.cli` - ``dismech fba ...``
"""
