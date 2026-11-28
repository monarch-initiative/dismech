# Extracted verbatim from executed cells [3, 4, 5, 7, 8, 9, 10, 11] of the OpenScientist run.
# Executor working directory is the job 'provenance/' folder; P = os.getcwd().

# ===== cell 3 (iteration 1, python) =====
# Retrieve Cardoso-Moreira developmental transcriptome (E-MTAB-6814) TPMs and design file from EBI Expression Atlas

import requests, os, json, pandas as pd
os.makedirs("/tmp/work", exist_ok=True)

# Candidate plain-text developmental transcriptome sources (no zip handling available in sandbox)
cands = {
 "E-MTAB-6814_tpms": "https://www.ebi.ac.uk/gxa/experiments-content/E-MTAB-6814/resources/ExperimentDownloadSupplier.RnaSeqBaseline/tpms.tsv",
 "E-MTAB-6814_design": "https://www.ebi.ac.uk/gxa/experiments-content/E-MTAB-6814/resources/ExperimentDesignFile.RnaSeq/experiment-design",
}
for k,u in cands.items():
    try:
        r = requests.get(u, timeout=120, headers={"User-Agent":"openscientist/1.0"})
        print(k, r.status_code, len(r.content))
        if r.status_code==200 and len(r.content)>1000:
            p=f"/tmp/work/{k}.tsv"
            open(p,"wb").write(r.content)
            print("saved", p)
            print(r.text[:600].replace("\t"," | ")[:600])
    except Exception as e:
        print(k,"ERR",type(e).__name__,str(e)[:160])
    print("----")

# also check shell tooling for zip-based fallbacks
print(os.popen("which curl unzip python3; echo ---; df -h /tmp | tail -1").read())


# ===== cell 4 (iteration 1, python) =====
# Locate GXA developmental accession and download BrainSpan developmental transcriptome archive

import os, json, requests, pandas as pd
os.makedirs("/tmp/work", exist_ok=True)

# 1) Find correct GXA accession for a human developmental RNA-seq experiment
try:
    r = requests.get("https://www.ebi.ac.uk/gxa/json/experiments", timeout=120)
    exps = r.json()["experiments"]
    hits = [e for e in exps if e.get("species")=="Homo sapiens" and
            any(k in e.get("experimentDescription","").lower() for k in ["development","developmental"])]
    print("GXA human developmental experiments:", len(hits))
    for e in hits[:12]:
        print(" ", e["experimentAccession"], "|", e["experimentType"], "|", e["experimentDescription"][:110])
except Exception as ex:
    print("GXA ERR", ex)

# 2) BrainSpan developmental transcriptome (RNA-Seq Gencode v10, RPKM, summarized to genes)
url = "https://www.brainspan.org/api/v2/well_known_file_download/267666525"
print(os.popen(f'curl -sL -o /tmp/work/brainspan.zip -w "%{{http_code}} %{{size_download}}" "{url}"').read())
print(os.popen('ls -la /tmp/work/ && file /tmp/work/brainspan.zip 2>/dev/null; python3 -c "import zipfile;z=zipfile.ZipFile(\'/tmp/work/brainspan.zip\');print(z.namelist())"').read())


# ===== cell 5 (iteration 1, python) =====
# Extract BrainSpan archive and inspect gene/sample metadata

import os, pandas as pd, numpy as np, re
print(os.popen('python3 -c "import zipfile;zipfile.ZipFile(\'/tmp/work/brainspan.zip\').extractall(\'/tmp/work/bs\')" && ls -la /tmp/work/bs && md5sum /tmp/work/brainspan.zip').read())

rows = pd.read_csv("/tmp/work/bs/rows_metadata.csv")
cols = pd.read_csv("/tmp/work/bs/columns_metadata.csv")
print(rows.shape, cols.shape)
print(rows.head(3))
print(cols.head(3))
print(sorted(cols.age.unique(), key=str)[:50])
print(cols.structure_acronym.nunique(), sorted(cols.structure_acronym.unique()))


# ===== cell 7 (iteration 1, python) =====
# Check executor working directory and persistence options

import os
print("cwd:", os.getcwd())
print(os.popen("ls -la . | head -20; echo ---; ls -la /tmp; echo ---; ls /data 2>&1 | head").read())
open("persist_probe.txt","w").write("probe")
print("wrote probe in cwd")


# ===== cell 8 (iteration 1, python) =====
# Download and extract BrainSpan developmental transcriptome into persistent provenance directory

import os
cmd = r'''
set -e
cd /agent/jobs/6afb1699-70b5-4c09-8341-a01e4327a9d9/provenance
rm -f persist_probe.txt
if [ ! -s bs.zip ]; then
  curl -sSL --max-time 180 -o bs.zip "https://www.brainspan.org/api/v2/well_known_file_download/267666525"
fi
ls -la bs.zip
md5sum bs.zip
python3 - <<'PY'
import zipfile, os
z = zipfile.ZipFile('bs.zip')
print(z.namelist())
z.extractall('bs')
PY
ls -la bs
'''
print(os.popen(cmd).read())


# ===== cell 9 (iteration 1, python) =====
# Diagnose BrainSpan download payload

import os
print(os.popen(r'''
cd /agent/jobs/6afb1699-70b5-4c09-8341-a01e4327a9d9/provenance
ls -la
echo "=== head of bs.zip ==="
head -c 300 bs.zip | tr -d '\0'
echo
echo "=== size ==="
stat -c %s bs.zip 2>/dev/null
''').read())


# ===== cell 10 (iteration 1, python) =====
# Retry BrainSpan download with validation loop

import os
print(os.popen(r'''
cd /agent/jobs/6afb1699-70b5-4c09-8341-a01e4327a9d9/provenance
rm -f bs.zip
for i in 1 2 3 4 5; do
  curl -sSL --max-time 45 -o bs.zip "https://www.brainspan.org/api/v2/well_known_file_download/267666525" || true
  SZ=$(stat -c %s bs.zip 2>/dev/null || echo 0)
  echo "attempt $i size=$SZ"
  if [ "$SZ" -gt 10000000 ]; then break; fi
  sleep 2
done
ls -la bs.zip; md5sum bs.zip
''').read())


# ===== cell 11 (iteration 1, python) =====
# Extract BrainSpan archive

import os
print(os.popen(r'''
cd /agent/jobs/6afb1699-70b5-4c09-8341-a01e4327a9d9/provenance
python3 - <<'PY'
import zipfile
z=zipfile.ZipFile('bs.zip'); print(z.namelist()); z.extractall('bs')
PY
ls -la bs; wc -l bs/rows_metadata.csv bs/columns_metadata.csv
head -3 bs/rows_metadata.csv; head -3 bs/columns_metadata.csv; head -c 200 bs/readme.txt
''').read())


