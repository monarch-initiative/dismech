# iter1: Step 1: CPU count, cgroup quota, RAM, disk free, Python version

import os, sys, json, time, platform, shutil, subprocess, textwrap

t0 = time.time()
info = {}

info["python_version"] = sys.version
info["python_version_short"] = platform.python_version()
info["platform"] = platform.platform()
info["machine"] = platform.machine()
info["cwd"] = os.getcwd()

# CPU
info["os_cpu_count"] = os.cpu_count()
try:
    info["sched_getaffinity_len"] = len(os.sched_getaffinity(0))
except Exception as e:
    info["sched_getaffinity_len"] = f"error: {e}"

def read_text(p):
    try:
        with open(p) as f:
            return f.read().strip()
    except Exception as e:
        return None

# cgroup v2
cg = {}
cg["v2_cpu_max"] = read_text("/sys/fs/cgroup/cpu.max")
cg["v1_cfs_quota_us"] = read_text("/sys/fs/cgroup/cpu/cpu.cfs_quota_us")
cg["v1_cfs_period_us"] = read_text("/sys/fs/cgroup/cpu/cpu.cfs_period_us")
cg["v2_memory_max"] = read_text("/sys/fs/cgroup/memory.max")
cg["v2_memory_current"] = read_text("/sys/fs/cgroup/memory.current")
cg["v1_memory_limit_in_bytes"] = read_text("/sys/fs/cgroup/memory/memory.limit_in_bytes")
cg["v1_memory_usage_in_bytes"] = read_text("/sys/fs/cgroup/memory/memory.usage_in_bytes")
info["cgroup_raw"] = cg

# Derived CPU quota
quota_cores = None
if cg["v2_cpu_max"]:
    parts = cg["v2_cpu_max"].split()
    if parts[0] != "max":
        quota_cores = int(parts[0]) / int(parts[1])
    else:
        quota_cores = "max (no quota)"
elif cg["v1_cfs_quota_us"] and cg["v1_cfs_quota_us"] != "-1":
    quota_cores = int(cg["v1_cfs_quota_us"]) / int(cg["v1_cfs_period_us"])
info["cgroup_cpu_quota_cores"] = quota_cores

# RAM from /proc/meminfo
mem = {}
mi = read_text("/proc/meminfo")
if mi:
    for line in mi.splitlines():
        k, v = line.split(":", 1)
        mem[k] = v.strip()
info["meminfo_total"] = mem.get("MemTotal")
info["meminfo_available"] = mem.get("MemAvailable")
info["meminfo_free"] = mem.get("MemFree")
info["meminfo_total_GiB"] = round(int(mem["MemTotal"].split()[0]) / 1048576, 2) if "MemTotal" in mem else None
info["meminfo_available_GiB"] = round(int(mem["MemAvailable"].split()[0]) / 1048576, 2) if "MemAvailable" in mem else None

# cgroup memory limit in GiB
def to_gib(x):
    try:
        v = int(x)
        if v > 2**60:  # effectively unlimited
            return "unlimited"
        return round(v / 2**30, 2)
    except Exception:
        return None
info["cgroup_memory_max_GiB"] = to_gib(cg["v2_memory_max"]) or to_gib(cg["v1_memory_limit_in_bytes"])
info["cgroup_memory_current_GiB"] = to_gib(cg["v2_memory_current"]) or to_gib(cg["v1_memory_usage_in_bytes"])

# Disk
du = shutil.disk_usage(os.getcwd())
info["disk_cwd"] = {"total_GiB": round(du.total/2**30,2), "used_GiB": round(du.used/2**30,2), "free_GiB": round(du.free/2**30,2)}
for p in ["/tmp", "/data", "/"]:
    try:
        d = shutil.disk_usage(p)
        info[f"disk_{p}"] = {"total_GiB": round(d.total/2**30,2), "free_GiB": round(d.free/2**30,2)}
    except Exception as e:
        info[f"disk_{p}"] = f"error: {e}"

info["step1_seconds"] = round(time.time() - t0, 3)
print(json.dumps(info, indent=2, default=str))
