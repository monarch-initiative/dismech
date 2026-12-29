# iter6: Locate checkpoint files from previous iterations

import os, glob
for root in [".", "/tmp", os.getcwd()]:
    try:
        print("ROOT", os.path.abspath(root))
        for f in sorted(os.listdir(root))[:60]:
            p=os.path.join(root,f)
            print("  ", f, os.path.getsize(p) if os.path.isfile(p) else "<dir>")
    except Exception as e:
        print(e)
print("---glob parquet/csv/npz---")
for pat in ["**/*.parquet","**/*.csv","**/*.npz"]:
    print(pat, glob.glob(pat, recursive=True)[:40])
