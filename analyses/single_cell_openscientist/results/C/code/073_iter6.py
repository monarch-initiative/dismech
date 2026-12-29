# iter6: Inspect psoriasis h5ad structure

import h5py, pandas as pd, numpy as np
f = h5py.File('psor.h5ad','r')
def keys(g, p=''):
    out=[]
    for k in g: out.append(p+k)
    return out
print('top:', keys(f))
print('obs:', keys(f['obs']))
print('raw?', 'raw' in f, 'layers:', keys(f['layers']) if 'layers' in f else None)
print('X attrs:', dict(f['X'].attrs) if hasattr(f['X'],'attrs') else None)
if 'raw' in f: print('raw/X attrs:', dict(f['raw/X'].attrs))
print('var:', keys(f['var']), 'raw var:', keys(f['raw/var']) if 'raw' in f else None)
