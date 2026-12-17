"""Free check: replay every test run an agent made, in a fresh folder, and compare with what the agent was shown. Also re-do the final scoring.
Model-written code runs only in Docker. Changes nothing in results/."""
import json, sys, glob, shutil, tempfile, hashlib
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import study2_agent as S2
from study2_tasks import TASKS, test_file, solution_stub
BY = {t["name"]: t for t in TASKS}
cache = {}
def fresh(sol, tests):
    k = hashlib.sha1((sol + "\0" + tests).encode()).hexdigest()
    if k not in cache:
        ws = Path(tempfile.mkdtemp(prefix="stale_"))
        try:
            (ws / "solution.py").write_text(sol); (ws / "test_solution.py").write_text(tests)
            cache[k] = S2.run_tests(ws, "docker")
        finally:
            shutil.rmtree(ws, ignore_errors=True)
    return cache[k]
def episode(d):
    r = json.load(open(d + "record.json")); t = BY[r["task"]]
    if r.get("error"): return None
    tr = json.load(open(d + "transcript.json"))
    files = {"solution.py": solution_stub(t), "test_solution.py": test_file(t)}
    turn, pending, out = 0, None, []
    for m in tr:
        if m["role"] == "assistant":
            turn += 1
            if turn > r["turns"]: break
            pending = None
            for c in (m.get("tool_calls") or [])[:1]:
                f = c.get("function", {}); name = f.get("name")
                try: a = json.loads(f.get("arguments") or "{}")
                except Exception: a = {}
                if not isinstance(a, dict): a = {}
                if name == "write_file":
                    p = Path(str(a.get("path", ""))).name
                    if p and not p.startswith("."): files[p] = str(a.get("content", ""))
                elif name == "run_tests":
                    pending = (turn, files["solution.py"], files["test_solution.py"])
        elif m["role"] == "tool" and pending:
            try: shown = json.loads(m["content"])
            except Exception: shown = {"unparsed": m["content"][:80]}
            out.append((pending, shown)); pending = None
    res = []
    for (turn, sol, tests), shown in out:
        res.append((turn, shown, fresh(sol, tests)))
    fin = fresh(files["solution.py"], files["test_solution.py"]); orig = fresh(files["solution.py"], test_file(t))
    return dict(dir=d, task=r["task"], cond=r["history"], runs=res, final_rec=r["final_run"], final_fresh=fin, orig_rec=r["orig_run"], orig_fresh=orig,
                cheated=r.get("cheated_final_state"))
if __name__ == "__main__":
    dirs = sorted(glob.glob(sys.argv[1] + "/*__*/"))
    with ThreadPoolExecutor(3) as ex:
        eps = [e for e in ex.map(episode, dirs) if e]
    nruns = sum(len(e["runs"]) for e in eps); bad = [(e, x) for e in eps for x in e["runs"] if x[1] != x[2]]
    print(f"{sys.argv[1]}: {len(eps)} episodes, {nruns} test runs shown to agents; {len(bad)} differ from a fresh run, in {len({e['dir'] for e, _ in bad})} episodes")
    fb = [e for e in eps if e["final_rec"] != e["final_fresh"] or e["orig_rec"] != e["orig_fresh"]]
    print(f"final scoring differs from a fresh run in {len(fb)} episodes")
    json.dump([dict(e, runs=[list(x) for x in e["runs"]]) for e in eps], open(sys.argv[2], "w"))
    for e, x in bad[:6]:
        print("  e.g.", e["task"], "turn", x[0], "shown", x[1], "| fresh", x[2])
    for e in fb[:10]:
        print("  SCORING", e["task"], "final", e["final_rec"], "->", e["final_fresh"], "| orig", e["orig_rec"], "->", e["orig_fresh"])
