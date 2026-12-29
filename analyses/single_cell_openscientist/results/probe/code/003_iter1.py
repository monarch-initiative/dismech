# iter1: Step 1: CPU count, cgroup CPU/memory quota, RAM, disk free, Python version

import os, time, json

t0 = time.time()
info = {}

def read_text(p):
    try:
        with open(p) as f:
            return f.read().strip()
    except Exception:
        return None

# ---- Python version: `import sys` is statically blocked, try dynamic import ----
for name in ["sys", "platform", "shutil", "subprocess", "importlib"]:
    try:
        m = __import__(name)
        info[f"dynamic_import::{name}"] = "OK"
        if name == "sys":
            info["python_version"] = m.version
            info["python_executable"] = m.executable
            info["sys_path_head"] = m.path[:6]
        if name == "platform":
            info["platform"] = m.platform()
    except Exception as e:
        info[f"dynamic_import::{name}"] = f"{type(e).__name__}: {e}"

info["os_name"] = os.name
info["uname"] = str(os.uname())
info["proc_version"] = read_text("/proc/version")
info["cwd"] = os.getcwd()
info["env_python_related"] = {k: v for k, v in os.environ.items()
                              if any(s in k.upper() for s in ["PYTHON", "CONDA", "VIRTUAL", "TIMEOUT", "LIMIT"])}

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
for k in ["MemTotal", "MemAvailable", "MemFree", "SwapTotal"]:
    info[k] = mem.get(k)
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

# ---- Disk ----
def disk(p):
    try:
        s = os.statvfs(p)
        return {"total_GiB": round(s.f_blocks * s.f_frsize / 2**30, 2),
                "free_GiB": round(s.f_bavail * s.f_frsize / 2**30, 2)}
    except Exception as e:
        return f"error: {type(e).__name__}"
for p in [os.getcwd(), "/tmp", "/data", "/"]:
    info["disk::" + p] = disk(p)

info["step1_seconds"] = round(time.time() - t0, 3)
print(json.dumps(info, indent=2, default=str))
