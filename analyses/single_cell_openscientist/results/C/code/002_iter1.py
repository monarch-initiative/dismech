# iter1: Inspect executor environment and subprocess availability

import os, shutil
print(os.getcwd())
print(sorted(os.listdir('.'))[:60])
print(shutil.disk_usage('.'))
print(data_files)
sp = __import__("subprocess")
print(sp.run(["python","-c","print('ok')"],capture_output=True,text=True).stdout)
