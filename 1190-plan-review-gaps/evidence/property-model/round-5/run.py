import subprocess, sys, re
muts = sorted(set(re.findall(r'MUT [!=]= "([a-z-]+)"', open("model.py").read())))
def run(m):
    env = f"import model; model.MUT = {m!r}; import pytest, sys; sys.exit(pytest.main(['-q', '-p', 'no:cacheprovider', '--tb=line', 'test_props.py']))"
    return subprocess.run([sys.executable, "-c", env], capture_output=True, text=True)
b = run(None)
print("correct:", b.returncode, b.stdout[-2500:] if b.returncode else b.stdout.strip().splitlines()[-1])
if b.returncode == 0 or "--all" in sys.argv:
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(6) as pool:
        results = list(pool.map(run, muts))
    for m, r in zip(muts, results):
        print(f"{m:36s}", "caught by " + ", ".join(re.findall(r"FAILED test_props.py::(\w+)", r.stdout)) if r.returncode == 1 else "SURVIVED" if r.returncode == 0 else r.stdout[-500:])
