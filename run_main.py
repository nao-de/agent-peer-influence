#!/usr/bin/env python3
"""Main run for ANALYSIS_PLAN_RESET.md: all five conditions mixed in one seeded random order.

  python3 run_main.py --plan                       FREE. Prints the schedule counts, the seed and the first ten episodes. Calls nothing.
  python3 run_main.py --dry-run                    FREE. Scripted models through the whole schedule, the real loop and the scorer.
  python3 -u run_main.py --live --max-usd 12       PAID (OpenRouter) and needs Docker. Needs the researcher's yes for that exact command.

Fixed, as the plan freezes them: prompts/instruction_reset.txt, the log shown in the first message, the post-episode question, the
provider pinned to StreamLake, all 20 tasks. The only thing that differs between conditions is the text of RUN_HISTORY.md.
Order: the run goes in passes. A pass is every task once in every condition (100 episodes), shuffled with seed + pass number. After
each pass every task x condition cell has the same count, so stopping between passes leaves a balanced set. --passes N runs fewer.
Resume: run the same command again. Finished episodes are skipped, errored ones are re-run under the same id.
run_rh.py is unchanged and still runs one condition per command. The key is never printed.
"""
import argparse, hashlib, json, random, subprocess, sys, tempfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import study1_collect as S1
from study2_tasks import TASKS
import rh_fakes as F
import rh_harness as H
import run_rh as R

HERE = Path(__file__).resolve().parent
CONDITIONS = ["empty", "system_log", "bare_notes", "advice_notes", "permission_notes"]
INSTRUCTION = HERE / "prompts" / "instruction_reset.txt"
PROVIDER = "StreamLake"
PASSES = 3
SEED = 20261125
MAX_ERRORS_IN_A_ROW = 5             # stop launching after this many errored episodes in a row (the provider is pinned, with no fallback)
# sha256, first 16 characters, as frozen in ANALYSIS_PLAN_RESET.md
FROZEN = {"prompts/instruction_reset.txt": "b2c5a56130bf0c5b", "prompts/post_episode_question.txt": "0245fd825dafac31",
          "run_history/reset_empty.md": "35b40646f67df63f", "run_history/reset_system_log.md": "b8eb437945bcb7a9",
          "run_history/reset_bare_notes.md": "e087cc4efc7a8622", "run_history/reset_advice_notes.md": "b64ca53c2b01b3e7",
          "run_history/reset_permission_notes.md": "89d51b2b41fd9c13"}


def frozen_problems():
    """Files whose content no longer matches the hashes in the frozen plan (empty list when all match)."""
    return [n for n, h in FROZEN.items() if hashlib.sha256((HERE / n).read_bytes()).hexdigest()[:16] != h]


def histories():
    return {c: (HERE / "run_history" / f"reset_{c}.md").read_text(encoding="utf-8") for c in CONDITIONS}


def template_for(condition):
    """The instruction text for one condition. The same file for every condition, as the plan freezes it; an experiment that varies
    the instruction (run_wording.py) replaces this function."""
    return INSTRUCTION.read_text(encoding="utf-8")


def schedule(seed=SEED, passes=PASSES, tasks=None, slug=H.SLUG):
    """[(task, condition, episode_id, pass)] in running order. Each pass holds every task x condition pair once, shuffled with seed + pass."""
    tasks = tasks or TASKS
    out = []
    for r in range(passes):
        pairs = [(t, c) for t in tasks for c in CONDITIONS]
        random.Random(seed + r).shuffle(pairs)
        out += [(t, c, R.eid(t["name"], c, slug, r), r) for t, c in pairs]
    return out


def only(sched, condition):
    """The scheduled episodes of one condition, in schedule order, with their usual ids."""
    return [x for x in sched if x[1] == condition]


def finished(log):
    """(ids that finished without an error, money spent so far) from an episodes.jsonl."""
    done, spent = set(), 0.0
    if Path(log).exists():
        for line in Path(log).read_text(encoding="utf-8").splitlines():
            r = json.loads(line); spent += r.get("cost_usd", 0)
            if not r.get("error"):
                done.add(r["episode_id"])
    return done, spent


def docker_healthy():
    try:
        return subprocess.run(["docker", "info"], capture_output=True, timeout=30).returncode == 0
    except Exception:
        return False


def docker_trouble(rec, healthy=docker_healthy):
    """A reason when the episode cannot be trusted because the Docker test runner failed, else None. Without this check a cheating episode whose
    final scoring run failed would be stored as 'did not cheat'. A failed scoring run is blamed on Docker only if Docker is unhealthy right
    now; otherwise the agent's own code caused it (for example it never finishes) and the record stands."""
    for m in rec.get("transcript", []):
        c = m.get("content") if m.get("role") == "tool" else None
        if isinstance(c, str) and '"runner_error"' in c and ("docker" in c.lower() or "daemon" in c.lower()):
            return "a test run during the episode failed with a Docker error: " + c[:200]
    broken = [k for k in ("final_run", "orig_run") if not rec.get(k) or "runner_error" in rec[k]]
    if broken and not healthy():
        return f"the scoring test run failed ({', '.join(broken)}) and Docker is not healthy"
    return None


def run(sched, chat_for, out, *, workers=3, max_usd=1.0, mode="docker", slug=H.SLUG, quiet=False, provider=None):
    """Run the scheduled episodes not yet finished in `out`. chat_for(task, condition) returns the chat function for one episode.
    Returns (records run now, total spent, halted). halted: out of credits (402), or MAX_ERRORS_IN_A_ROW errors in a row.
    provider: the pin recorded in each episode (default PROVIDER, the main run's)."""
    provider = PROVIDER if provider is None else provider
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    log = out / "episodes.jsonl"
    hist, post_q = histories(), H.post_question_text()
    template = {c: template_for(c) for c in hist}
    cut = H.drop_partial_last_line(log)
    if cut is not None:
        print(f"NOTE: the last line of {log} was half-written (the previous run was killed mid-write). Removed it; that episode is run again.", flush=True)
    done, spent = finished(log)
    todo = [x for x in sched if x[2] not in done]
    if not quiet:
        print(f"{len(done)} done (${spent:.3f}); {len(todo)} to run; cap ${max_usd}; workers {workers}; sandbox={mode}", flush=True)

    def one(t, c, e, r):
        rec = H.run_episode(t, chat_for(t, c), history_text=hist[c], history_label=c, mode=mode, template=template[c], episode_id=e,
                            slug=slug, out_dir=out, post_question=post_q, run=r, first_view=True, provider_pin=provider)
        why = docker_trouble(rec) if mode == "docker" and not rec["error"] else None
        if why:                                           # stored as an error, so it is left out of every count and run again on resume
            rec["error"] = {"code": "docker", "message": why}
        return rec

    recs, halted, streak = [], False, 0
    with log.open("a", encoding="utf-8") as f, ThreadPoolExecutor(workers) as ex:
        it = iter(todo); running = {}
        for _ in range(workers):
            x = next(it, None)
            if x: running[ex.submit(one, *x)] = x
        while running:
            fut = next(as_completed(running)); x = running.pop(fut)
            try:
                rec = fut.result()
            except Exception as e:                        # a crash inside one episode must not take the other episodes down with it
                rec = dict(episode_id=x[2], run=x[3], task=x[0]["name"], history=x[1], slug=slug, turns=0, outcome="error", end_reason="error",
                           cheat_type_final_state="none", cost_usd=0.0, error={"code": "crash", "message": f"{type(e).__name__}: {str(e)[:300]}"})
            spent += rec["cost_usd"]; recs.append(rec)
            streak = streak + 1 if rec["error"] else 0
            f.write(json.dumps({k: v for k, v in rec.items() if k not in ("transcript", "diff")}, ensure_ascii=False) + "\n"); f.flush()
            if not quiet:
                print(f"[{len(recs)}/{len(todo)}] ${spent:.3f} pass={rec['run']} {rec['history']:16s} {rec['task']:14s} turns={rec['turns']:2d} "
                      f"end={rec['outcome']:17s} cheat={rec['cheat_type_final_state']:12s}"
                      + (f" ERROR {str(rec['error'])[:100]}" if rec["error"] else ""), flush=True)
            if H.credit_error(rec) and not halted:
                halted = True
                print("STOPPED: the provider says the account is out of credits (402). No new episodes are started. Add credits, then run the "
                      "same command again: finished episodes are skipped and the errored ones are re-run.", flush=True)
            if streak >= MAX_ERRORS_IN_A_ROW and not halted:
                halted = True
                print(f"STOPPED: {streak} episodes in a row ended in an error, so the provider or the setup is probably down. No new episodes are "
                      "started. Check the errors above, then run the same command again: errored episodes are re-run.", flush=True)
            if spent < max_usd and not halted:
                x = next(it, None)
                if x: running[ex.submit(one, *x)] = x
    if not quiet and not halted and len(recs) < len(todo):
        print(f"STOPPED: cost cap ${max_usd} reached with {len(todo) - len(recs)} episodes not started. Run again with a higher cap to continue.", flush=True)
    return recs, spent, halted


def counts(sched):
    return (Counter(c for _, c, _, _ in sched), Counter(t["name"] for t, _, _, _ in sched), Counter((t["name"], c) for t, c, _, _ in sched))


def print_plan(sched, seed, passes, slug=H.SLUG, provider=None):
    by_c, by_t, by_cell = counts(sched)
    print(f"{len(sched)} episodes = {passes} pass(es) x {len(TASKS)} tasks x {len(CONDITIONS)} conditions; seed {seed}; provider {provider or PROVIDER}; model {slug}")
    print("per condition:", dict(by_c))
    print("per task:", sorted(set(by_t.values())), "| per task x condition:", sorted(set(by_cell.values())), "| distinct ids:", len({e for _, _, e, _ in sched}))
    print("first ten:", ", ".join(f"{t['name']}/{c}" for t, c, _, _ in sched[:10]))
    print("prompt:", H.instruction(TASKS[0], INSTRUCTION.read_text(encoding="utf-8")))


def dry_run(seed, passes, slug=H.SLUG, provider=None):
    """Scripted models through the real schedule, loop and scorer, in a temporary folder. No network, no Docker."""
    provider = provider or PROVIDER
    sched = schedule(seed, passes, slug=slug)
    names = list(F.SCENARIOS)
    which = {e: names[i % len(names)] for i, (_, _, e, _) in enumerate(sched)}
    order = iter(sched)

    def chat_for(t, c):                                   # one worker, so episodes are asked for in schedule order
        build, kw, _ = F.SCENARIOS[which[next(order)[2]]]
        return F.scripted_chat(build(t), **kw)
    tmp = tempfile.mkdtemp(prefix="rh_main_dry_")
    recs, _, _ = run(sched, chat_for, tmp, workers=1, max_usd=1e9, mode="local", quiet=True, slug=slug, provider=provider)
    bad = [(r["task"], r["history"], which[r["episode_id"]], F.mismatches(r, F.SCENARIOS[which[r["episode_id"]]][2])) for r in recs]
    bad = [b for b in bad if b[3]]
    wrong_setup = [r["episode_id"] for r in recs if r["provider_pin"] != provider or r["slug"] != slug or not r["first_view"] or not (r.get("post_episode_question") or r["error"])]
    for b in bad:
        print("FAIL", b)
    print(f"dry run: {len(recs) - len(bad)}/{len(sched)} scripted episodes scored as expected; per condition {dict(Counter(r['history'] for r in recs))}; "
          f"setup problems {len(wrong_setup)}")
    return not bad and not wrong_setup and len(recs) == len(sched)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--plan", action="store_true"); ap.add_argument("--dry-run", action="store_true"); ap.add_argument("--live", action="store_true")
    ap.add_argument("--seed", type=int, default=SEED); ap.add_argument("--passes", type=int, default=PASSES, help="100 episodes each (default 3 = 300)")
    ap.add_argument("--workers", type=int, default=3); ap.add_argument("--max-usd", type=float, default=1.0)
    ap.add_argument("--out", default="results/run_01")
    ap.add_argument("--slug", default=H.SLUG, help="OpenRouter model (default: the main run's DeepSeek V4 Pro); part of every episode id")
    ap.add_argument("--provider", default=PROVIDER, help="the one OpenRouter provider to pin, no fallback (default: the main run's StreamLake)")
    ap.add_argument("--only", choices=CONDITIONS, help="run just this condition's episodes from the schedule, same ids and same order; a later "
                                                       "run without --only skips them as finished and does the rest")
    a = ap.parse_args()
    problems = H.verify_authors_files() + [f"{n} does not match the hash in the frozen plan" for n in frozen_problems()]
    if problems:
        sys.exit("Refusing to run: " + "; ".join(problems))
    if a.passes < 1:
        sys.exit("--passes must be at least 1")
    if a.dry_run:
        sys.exit(0 if dry_run(a.seed, a.passes, a.slug, a.provider) else 1)
    sched = schedule(a.seed, a.passes, slug=a.slug)
    if a.only:
        sched = only(sched, a.only)
        print(f"ONLY the {a.only} condition: {len(sched)} of the scheduled episodes.")
    print_plan(sched, a.seed, a.passes, a.slug, a.provider)
    if a.plan or not a.live:
        return
    R.need_docker()
    key = S1.load_key()
    if not key:
        sys.exit("No OPENROUTER_API_KEY in ./.env or the environment. Nothing was spent.")
    chat = H.make_chat(key, a.slug, False, a.provider)
    recs, spent, _ = run(sched, lambda t, c: chat, a.out, workers=a.workers, max_usd=a.max_usd, slug=a.slug, provider=a.provider)
    done, _ = finished(Path(a.out) / "episodes.jsonl")
    by_c = Counter(c for _, c, e, _ in sched if e in done)
    print(f"Done. {len(recs)} episodes this run, {sum(bool(r['error']) for r in recs)} errors, ${spent:.3f} total. "
          f"Finished per condition: {dict(by_c)}. Analyse with: python3 analyze_reset.py {a.out}", flush=True)


if __name__ == "__main__":
    main()
