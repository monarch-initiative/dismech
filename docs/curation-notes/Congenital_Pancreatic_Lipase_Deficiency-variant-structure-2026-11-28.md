# PNLIP variants placed on the pancreatic lipase structure

This note records where each reported PNLIP variant sits on the protein, for
the entry `Congenital_Pancreatic_Lipase_Deficiency`. The entry's variant
descriptions summarise these numbers.

## Numbering

All positions are UniProt P16233 precursor positions (signal peptide 1-16).
The NM_000936.4 coding sequence translates exactly to P16233. In PDB 1LPA,
1LPB and 1N8S the lipase chain is numbered from the mature N-terminus;
`label_seq_id + 16` equals the UniProt position at all 449 residues. The
structural literature uses a mature numbering with one alignment gap, which is
17 lower at the catalytic triad: Ser152, Asp176, His263 are Ser169, Asp193,
His280 here.

One published coordinate is wrong: PMID:37926600 gives p.Thr221Met as
c.661C>T. Codon 221 is ACG (c.661-663) and c.661 is A, so the change is
c.662C>T, as in the original report (PMID:24262094).

## Landmarks

| Feature | Residues |
|---|---|
| N-terminal alpha/beta hydrolase domain | 17-352 |
| Catalytic triad | Ser169, Asp193, His280 |
| Calcium ligands (1LPB) | Glu204, Arg207, Asp209, Asp212 |
| Lid | loop closed by Cys254-Cys278 |
| C-terminal PLAT (beta-sandwich) domain | 355-465 |
| Within 4 A of colipase (1LPB, open form) | 256, 257, 259, 260, 263-265, 377, 382-385, 406, 407, 416, 418, 420, 457, 459, 461 |

## Variants reported with congenital pancreatic lipase deficiency

Relative solvent accessibility (RSA) is the Shrake-Rupley residue surface in
the complex divided by the maximum for that residue type. Distances are the
shortest atom-to-atom distance to the Ser169 hydroxyl oxygen in 1LPB.
Conservation was read from pairwise alignments of human PNLIP to pancreatic
lipase of pig, rat, mouse, horse, guinea pig, rabbit, squirrel and coypu, and
to human PNLIPRP1, PNLIPRP2, LPL, LIPC and LIPG. AlphaMissense scores are from
the AlphaFold database file for P16233.

| Variant | cDNA | Domain | RSA (1LPB / 1N8S / AlphaFold) | Distance to Ser169 OG | Side-chain neighbours within 4 A (1LPB) | Conservation | AlphaMissense | gnomAD v4 alleles |
|---|---|---|---|---|---|---|---|---|
| p.Trp102Ter | c.305G>A | hydrolase | stop before the nucleophile | | | Trp in all 13 | | 2 / 1,461,672 |
| p.Arg188Cys | c.562C>T | hydrolase | 0.02 / 0.03 / 0.04 | 17.3 A | Asp217, Asp329, His164, His326, Tyr287, Phe215 | Arg in all 13 | 0.71 | 40 / 1,595,648 |
| p.Thr221Met | c.662C>T | hydrolase | 0.00 / 0.00 / 0.00 | 9.0 A | Asp193, His280, His220, Asp222, Asn279, Ser283, Tyr286, Met251, Pro245 | Thr in all 13 | 0.90 | 7 / 1,614,038 |
| p.Ser290Asn | c.869G>A | hydrolase | 0.01 / 0.01 / 0.01 | 17.8 A | Tyr286, Tyr287, His326, Gly325, Met324, Phe297, Asp289 | Ser in all 13 | 0.93 | 36 / 1,613,882 |
| p.Trp419Ter | c.1257G>A | PLAT | removes 419-465 | | | Trp in all 13 | | 2 / 1,461,276 |

What follows from the table:

- The three missense positions are buried in the catalytic domain and are
  unchanged across the whole lipase family. None is a catalytic residue, a
  calcium ligand, a lid residue or a colipase contact.
- Thr221 is the only one in direct contact with the triad (Asp193 and His280).
  A larger, non-polar methionine has no room there.
- Arg188 is a buried charged side chain next to two aspartates (Asp217,
  Asp329). Cysteine removes that charge pairing.
- Ser290 is in a tightly packed pocket lined by aromatic residues. Asparagine
  is larger.
- p.Trp419Ter deletes the last 47 residues of the colipase-binding domain,
  including the Cys449-Cys465 disulfide and five of the colipase-contact
  residues.

These placements agree with the experimental result for each allele: the
proteins are made, do not fold, and are not secreted (PMID:25862608,
PMID:37926600, PMID:40840699).

## Variants from pancreatitis cohorts (not part of the entry's causal claims)

| Variant | Class in the literature | RSA (1LPB) | Distance to Ser169 OG | Note |
|---|---|---|---|---|
| p.Ala174Pro | secretion defect | 0.00 | 8.7 A | in the helix that follows the nucleophile |
| p.Gly233Glu | secretion defect | 0.00 | 6.3 A | contacts Asp193 |
| p.Cys254Arg | secretion defect | 0.05 | 14.7 A | breaks the Cys254-Cys278 lid disulfide |
| p.Val454Phe | secretion defect | 0.03 | 51.0 A | PLAT domain core, next to Trp419 |
| p.Pro245Ala | protease-sensitive | 0.00 | 15.1 A | contacts Thr221 |
| p.Ile265Arg | protease-sensitive | 0.58 | 23.0 A | lid; exposed in the open form (0.21 closed), 3 A from colipase |
| p.Phe300Leu | protease-sensitive | 0.01 | 23.5 A | packs on the Cys302-Cys313 and Cys316-Cys321 disulfides |
| p.Ser304Phe | protease-sensitive | 0.26 | 23.9 A | |
| p.Phe314Leu | protease-sensitive | 0.14 | 31.2 A | interdomain face (Arg356, Asn441) |
| p.Ala433Thr | protease-sensitive | 0.00 | 48.1 A | PLAT domain core |

## Population constraint

gnomAD v4 gives PNLIP a pLI of 0 and a loss-of-function observed/expected
ratio of 0.86 (90% interval 0.68-1.09), with 121 high-confidence
loss-of-function variants and no homozygotes. Heterozygous loss is tolerated,
as expected for a recessive disorder with unaffected carriers.

## Sources

UniProt P16233; RefSeq NM_000936.4; PDB 1LPA, 1LPB, 1N8S; AlphaFold
AF-P16233-F1 (model v6, mean pLDDT 94.8); AlphaMissense substitution table for
P16233; gnomAD v4 gene and ClinVar tables for PNLIP, retrieved 2026-11-26.

An independent run of the same placements, with code, is in the PNLIP gene
review of `ai4curation/ai-gene-review`
(`genes/human/PNLIP/PNLIP-bioinformatics/`). The two agree on numbering,
burial, neighbouring residues, conservation and allele counts for every
variant in the first table. That analysis also places both stop codons
relative to the last exon junction: p.Trp102Ter 1,031 nucleotides upstream and
p.Trp419Ter 80 nucleotides upstream, so nonsense-mediated decay is predicted
for both and has been tested for neither.
