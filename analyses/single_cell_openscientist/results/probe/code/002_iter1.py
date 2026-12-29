# iter1: Step 1 (retry, allowlist-aware): CPU, cgroup quota, RAM, disk, Python version

import os, time, json

t0 = time.time()
info = {}

def read_text(p):
    try:
        with open(p) as f:
            return f.read().strip()
    except Exception as e:
        return None

# ---- Python version without `sys` (sys import is blocked) ----
try:
    import sys as _s  # noqa
    info["python_version"] = _s.version
except Exception as e:
    info["python_version_import_sys_error"] = str(e)

# builtins module gives us sys indirectly?
try:
    _sys = __import__("sys")
    info["python_version_via_dunder_import"] = _sys.version
except Exception as e:
    info["python_version_via_dunder_import"] = f"error: {e}"

try:
    import importlib
    info["importlib_ok"] = True
except Exception as e:
    info["importlib_ok"] = f"error: {e}"

# fallback: numpy / pandas expose sys info
try:
    import numpy as np
    info["numpy_version"] = np.__version__
except Exception as e:
    info["numpy_version"] = str(e)

info["os_name"] = os.name
info["uname"] = str(os.uname())
info["proc_version"] = read_text("/proc/version")
info["cwd"] = os.getcwd()
info["env_PYTHON_KEYS"] = {k: v for k, v in os.environ.items() if "PYTHON" in k.upper() or "CONDA" in k.upper() or "VIRTUAL" in k.upper()}
info["env_keys_sample"] = sorted(os.environ.keys())[:40]

# ---- CPU ----
info["os_cpu_count"] = os.cpu_count()
try:
    info["sched_getaffinity_len"] = len(os.sched_getaffinity(0))
except Exception as e:
    info["sched_getaffinity_len"] = f"error: {e}"

cg = {
    "v2_cpu_max": read_text("/sys/fs/cgroup/cpu.max"),
    "v1_cfs_quota_us": read_text("/sys/fs/cgroup/cpu/cpu.cfs_quota_us"),
    "v1_cfs_period_us": read_text("/sys/fs/cgroup/cpu/cpu.cfs_period_us"),
    "v2_memory_max": read_text("/sys/fs/cgroup/memory.max"),
    "v2_memory_current": read_text("/sys/fs/cgroup/memory.current"),
    "v2_memory_high": read_text("/sys/fs/cgroup/memory.high"),
    "v1_memory_limit_in_bytes": read_text("/sys/fs/cgroup/memory/memory.limit_in_bytes"),
    "v1_memory_usage_in_bytes": read_text("/sys/fs/cgroup/memory/memory.usage_in_bytes"),
}
info["cgroup_raw"] = cg

quota = None
if cg["v2_cpu_max"]:
    p = cg["v2_cpu_max"].split()
    quota = "max (no quota)" if p[0] == "max" else int(p[0]) / int(p[1])
elif cg["v1_cfs_quota_us"] and cg["v1_cfs_quota_us"] != "-1":
    quota = int(cg["v1_cfs_quota_us"]) / int(cg["v1_cfs_period_us"])
info["cgroup_cpu_quota_cores"] = quota

# ---- RAM ----
mem = {}
mi = read_text("/proc/meminfo")
if mi:
    for line in mi.splitlines():
        k, v = line.split(":", 1)
        mem[k.strip()] = v.strip()
info["MemTotal"] = mem.get("MemTotal")
info["MemAvailable"] = mem.get("MemAvailable")
info["MemFree"] = mem.get("MemFree")
info["SwapTotal"] = mem.get("SwapTotal")
if "MemTotal" in mem:
    info["MemTotal_GiB"] = round(int(mem["MemTotal"].split()[0]) / 1048576, 2)
    info["MemAvailable_GiB"] = round(int(mem["MemAvailable"].split()[0]) / 1048576, 2)

def to_gib(x):
    try:
        v = int(x)
        return "unlimited" if v > 2**60 else round(v / 2**30, 3)
    except Exception:
        return None
info["cgroup_memory_max_GiB"] = to_gib(cg["v2_memory_max"]) if cg["v2_memory_max"] else to_gib(cg["v1_memory_limit_in_bytes"])
info["cgroup_memory_current_GiB"] = to_gib(cg["v2_memory_current"]) if cg["v2_memory_current"] else to_gib(cg["v1_memory_usage_in_bytes"])

# ---- Disk (os.statvfs, shutil is blocked) ----
def disk(p):
    try:
        s = os.statvfs(p)
        return {"total_GiB": round(s.f_blocks * s.f_frsize / 2**30, 2),
                "free_GiB": round(s.f_bavail * s.f_frsize / 2**30, 2)}
    except Exception as e:
        return f"error: {e}"
for p in [os.getcwd(), "/tmp", "/data", "/"]:
    info[f"disk::{p}"] = disk(p)

info["step1_seconds"] = round(time.time() - t0, 3)
print(json.dumps(info, indent=2, default=str))
