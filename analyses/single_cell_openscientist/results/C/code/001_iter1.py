# iter1: Inspect executor working directory and data files

import os, subprocess, time
print(os.getcwd())
print(os.listdir('.')[:50])
import shutil
print(shutil.disk_usage('.'))
print(data_files)
