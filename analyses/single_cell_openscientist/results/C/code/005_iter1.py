# iter1: Finish install and verify Census import

import os, time
sp = __import__("subprocess")
BASE = "/agent/jobs/a451ba9b-b601-4233-bd55-bb0664f17748/provenance"
os.environ["TMPDIR"] = BASE + "/tmp"; os.environ["PIP_CACHE_DIR"] = BASE + "/pipcache"
r = sp.run(["python","-m","pip","install","-q","--no-input","--no-deps","--disable-pip-version-check","--upgrade","--target",BASE+"/pylibs","somacore==1.0.29"],
           capture_output=True, text=True, cwd=BASE)
print(r.returncode, r.stderr[-2000:])
__import__("sys").path.insert(0, BASE+"/pylibs")
t=time.time()
import tiledbsoma, cellxgene_census
print(tiledbsoma.__version__, cellxgene_census.__version__, time.time()-t)
print(cellxgene_census.get_census_version_description("stable")["release_build"])
