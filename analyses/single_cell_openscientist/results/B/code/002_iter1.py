# iter1: Install cellxgene-census and deps into ./pylibs

import os, subprocess
os.environ["TMPDIR"]="/agent/jobs/f1aa4f7b-b25f-4685-9f40-d91b984f4976/provenance/tmp"
os.environ["PIP_CACHE_DIR"]="/agent/jobs/f1aa4f7b-b25f-4685-9f40-d91b984f4976/provenance/pipcache"
os.makedirs(os.environ["TMPDIR"], exist_ok=True)
cmd1 = ("pip install -q --no-input --no-deps --disable-pip-version-check --target ./pylibs "
        "cellxgene-census tiledbsoma somacore s3fs fsspec aiobotocore aioitertools botocore "
        "jmespath more-itertools pyarrow-hotfix shapely")
cmd2 = ("pip install -q --no-input --no-deps --disable-pip-version-check --upgrade --target ./pylibs somacore==1.0.29")
for c in (cmd1, cmd2):
    r = subprocess.run(c, shell=True, capture_output=True, text=True, cwd=os.getcwd())
    print(r.returncode, r.stdout[-800:], r.stderr[-800:])
print(sorted(os.listdir("./pylibs"))[:40])
