# iter1: Install cellxgene-census via __import__ subprocess

sys = __import__("sys")
sp = __import__("subprocess")
import os
print(sys.version, sys.executable)
os.environ["TMPDIR"]=os.getcwd()+"/tmp"
os.environ["PIP_CACHE_DIR"]=os.getcwd()+"/pipcache"
os.makedirs(os.environ["TMPDIR"], exist_ok=True)
cmd1 = (f"{sys.executable} -m pip install -q --no-input --no-deps --disable-pip-version-check --target ./pylibs "
        "cellxgene-census tiledbsoma somacore s3fs fsspec aiobotocore aioitertools botocore "
        "jmespath more-itertools pyarrow-hotfix shapely")
cmd2 = (f"{sys.executable} -m pip install -q --no-input --no-deps --disable-pip-version-check --upgrade --target ./pylibs somacore==1.0.29")
for c in (cmd1, cmd2):
    r = sp.run(c, shell=True, capture_output=True, text=True, cwd=os.getcwd())
    print(r.returncode, r.stdout[-500:], r.stderr[-500:])
print(sorted(os.listdir("./pylibs"))[:50])
