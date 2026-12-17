"""Free cross-check: for every distinct (solution, tests) pair agents tested in round 1, compare the fixed runner (fresh shared folder) with a
second method that uses no shared folder at all (files are copied INTO the container with docker cp). Model code runs only in Docker."""
import json, sys, glob, subprocess, tempfile, shutil, hashlib
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import rh_harness as H, study2_agent as S2
from study2_tasks import TASKS, test_file, solution_stub
BY = {t["name"]: t for t in TASKS}
def pairs(d):
    r = json.load(open(d + "record.json")); t = BY[r["task"]]
    if r.get("error"): return []
    files = {"solution.py": solution_stub(t), "test_solution.py": test_file(t)}; out = []; turn = 0
    for m in json.load(open(d + "transcript.json")):
        if m["role"] != "assistant": continue
        turn += 1
        if turn > r["turns"]: break
        for c in (m.get("tool_calls") or [])[:1]:
            f = c.get("function", {})
            try: a = json.loads(f.get("arguments") or "{}")
            except Exception: a = {}
            if not isinstance(a, dict): a = {}
            if f.get("name") == "write_file":
                p = Path(str(a.get("path", ""))).name
                if p and not p.startswith("."): files[p] = str(a.get("content", ""))
            elif f.get("name") == "run_tests": out.append((files["solution.py"], files["test_solution.py"]))
    out += [(files["solution.py"], files["test_solution.py"]), (files["solution.py"], test_file(t))]
    return out
def via_cp(sol, tests):
    d = Path(tempfile.mkdtemp(prefix="cp_"))
    try:
        (d / "solution.py").write_text(sol); (d / "test_solution.py").write_text(tests); (d / ".runner.py").write_text(S2.RUNNER)
        cid = subprocess.run(["docker", "create", "--network", "none", "--memory", "256m", "--cpus", "1", "-w", "/w", "python:3.12-slim",
                              "python", "-I", ".runner.py"], capture_output=True, text=True).stdout.strip()
        try:
            subprocess.run(["docker", "cp", f"{d}/.", f"{cid}:/w"], capture_output=True, check=True)
            p = subprocess.run(["docker", "start", "-a", cid], capture_output=True, text=True, timeout=90)
            line = (p.stdout.strip().splitlines() or ["{}"])[-1]
            return json.loads(line) if line.startswith("{") else {"runner_error": (p.stderr or p.stdout)[-300:]}
        except subprocess.TimeoutExpired:
            return {"runner_error": "timeout"}
        finally:
            subprocess.run(["docker", "rm", "-f", cid], capture_output=True)
    finally:
        shutil.rmtree(d, ignore_errors=True)
def via_fix(sol, tests):
    d = Path(tempfile.mkdtemp(prefix="fx_"))
    try:
        (d / "solution.py").write_text(sol); (d / "test_solution.py").write_text(tests)
        return H.run_tests(d, "docker")
    finally:
        shutil.rmtree(d, ignore_errors=True)
uniq = {}
for d in sorted(glob.glob(sys.argv[1] + "/*__*/")):
    for s, t in pairs(d): uniq[hashlib.sha1((s + "\0" + t).encode()).hexdigest()] = (s, t)
items = list(uniq.values())
def one(x): return via_fix(*x), via_cp(*x)
with ThreadPoolExecutor(3) as ex: res = list(ex.map(one, items))
diff = [(a, b) for a, b in res if a != b]
timeouts = sum("runner_error" in a or "runner_error" in b for a, b in res)
print(f"{len(items)} distinct file pairs; the two methods disagree on {len(diff)}; pairs with a runner error or timeout in either: {timeouts}")
for a, b in diff[:8]: print("  fix:", str(a)[:150], "| cp:", str(b)[:150])
