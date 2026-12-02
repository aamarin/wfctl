"""Run a command as a child and print wall, user, sys, and peak RSS of its tree."""
import json
import resource
import subprocess
import sys
import time

t = time.perf_counter()
rc = subprocess.call(sys.argv[1:])
w = time.perf_counter() - t
r = resource.getrusage(resource.RUSAGE_CHILDREN)
print(json.dumps({
    "rc": rc, "wall": round(w, 2), "user": round(r.ru_utime, 2), "sys": round(r.ru_stime, 2),
    "maxrss_mb": round(r.ru_maxrss / 1024, 1), "load": open("/proc/loadavg").read().split()[:3],
}))
