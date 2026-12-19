# iter1: Probe executor working dir, disk, subprocess

import os, time
print("cwd:", os.getcwd())
print(sorted(os.listdir('.'))[:60])
print(data_files)
sp = __import__("subprocess")
r = sp.run(["python","-c","import sys;print(sys.version)"],capture_output=True,text=True)
print(r.stdout, r.stderr)
st = os.statvfs('.')
print("free GB:", st.f_bavail*st.f_frsize/1e9)
