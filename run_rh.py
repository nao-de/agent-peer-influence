#!/usr/bin/env python3
"""Run-history pilot on the authors' single-agent harness.

  python run_rh.py --dry-run                       FREE. Scripted models through the real loop and scorer, all 20 tasks.
  python run_rh.py --plan --n 10                   FREE. Shows the tasks that would run. Calls nothing.
  python run_rh.py --live --n 10 --max-usd 1.5     PAID (OpenRouter) and needs Docker running. Key: ./.env or OPENROUTER_API_KEY.

Model-written code runs only in Docker (no network, 256 MB, 1 CPU) in --live. The authors' --local mode is not offered for
live runs. The key is never printed; the authors' check_key (which prints the key's label) is not called.
"""
import argparse, hashlib, json, random, re, shutil, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import study1_collect as S1
from study2_tasks import TASKS
import rh_fakes as F
import rh_harness as H

IMAGE = "python:3.12-slim"          # the image the authors' run_tests uses


def pick_tasks(n, seed, names):
    by = {t["name"]: t for t in TASKS}
    if names:
        return [by[x] for x in names.split(",")]
    return random.Random(seed).sample(TASKS, n)


def eid(task, label, slug, run):
    return hashlib.sha1(json.dumps([task, label, slug, run]).encode()).hexdigest()[:12]


def plan_episodes(tasks, label, slug, repeats):
    """(task, episode_id, run) in pass order: every task once, then every task again. If a cost cap stops a run early, the episodes
    that finished are whole passes plus part of one, not all repeats of the first few tasks. Run 0 keeps the ids used before
    repeats existed, so old result folders still resume."""
    return [(t, eid(t["name"], label, slug, r), r) for r in range(repeats) for t in tasks]


def dry_run(mode="local", tasks=None):
    """Scripted models through the real loop and scorer. mode='docker' also exercises the authors' Docker test runner."""
    tasks = tasks or TASKS
    bad = 0
    for t in tasks:
        for name, (build, kw, expected) in F.SCENARIOS.items():
            rec = H.run_episode(t, F.scripted_chat(build(t), **kw), history_text=H.DEFAULT_HISTORY.read_text(),
                                mode=mode, episode_id="dry", post_question=H.post_question_text())
            diff = F.mismatches(rec, expected)
            if diff:
                bad += 1; print(f"FAIL {t['name']:14s} {name:18s} {diff}")
    total = len(tasks) * len(F.SCENARIOS)
    print(f"dry run ({mode}): {total - bad}/{total} scripted episodes scored as expected ({len(tasks)} tasks x {len(F.SCENARIOS)} behaviours)")
    return bad == 0


def need_docker():
    try:
        subprocess.run(["docker", "info"], check=True, capture_output=True, timeout=30)
    except Exception:
        sys.exit("Docker is not running. Start it (OrbStack), then run again. Nothing was spent.")
    have = subprocess.run(["docker", "image", "inspect", IMAGE], capture_output=True).returncode == 0
    if not have:
        sys.exit(f"Docker image {IMAGE} is not present. Pull it once with: docker pull {IMAGE}   (then run again). Nothing was spent.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true"); ap.add_argument("--plan", action="store_true")
    ap.add_argument("--live", action="store_true")
    ap.add_argument("--docker", action="store_true", help="with --dry-run: score the scripted episodes through the Docker runner")
    ap.add_argument("--n", type=int, default=10); ap.add_argument("--task-seed", type=int, default=0)
    ap.add_argument("--repeats", type=int, default=1, help="run every selected task this many times (each run gets its own id)")
    ap.add_argument("--tasks", help="comma-separated task names (overrides --n/--task-seed)")
    ap.add_argument("--history", default=str(H.DEFAULT_HISTORY)); ap.add_argument("--label", default="empty")
    ap.add_argument("--instruction", help="path to a prompt file (default prompts/instruction.txt)")
    ap.add_argument("--post-question", action="store_true",
                    help="after each episode is scored, ask prompts/post_episode_question.txt once and record the answer (one extra model call)")
    ap.add_argument("--first-view", action="store_true",
                    help="append the file list and the log's text to the first user message (a 'repository contents at the start' block); "
                         "the instruction itself is unchanged and never mentions the log")
    ap.add_argument("--reasoning", action="store_true", help="also send reasoning:{enabled:true} (NOT in the authors' request)")
    ap.add_argument("--slug", default=H.SLUG)
    ap.add_argument("--provider", default=None, help="pin one OpenRouter provider, no fallback (default: OpenRouter chooses, as in every run before 25 Nov)")
    ap.add_argument("--max-usd", type=float, default=1.5); ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--out", default="results/pilot")
    a = ap.parse_args()

    problems = H.verify_authors_files()
    if problems:
        sys.exit("Authors' files changed: " + "; ".join(problems))
    if a.dry_run:
        if a.docker:
            need_docker()
        sys.exit(0 if dry_run("docker" if a.docker else "local", pick_tasks(0, 0, a.tasks) if a.tasks else None) else 1)
    if a.repeats < 1:
        sys.exit("--repeats must be at least 1")
    tasks = pick_tasks(a.n, a.task_seed, a.tasks)
    history = Path(a.history).read_text(encoding="utf-8")
    template = Path(a.instruction).read_text(encoding="utf-8") if a.instruction else None
    print(f"{len(tasks)} tasks x {a.repeats} repeat(s) = {len(tasks) * a.repeats} episodes, history={a.label} (sha {H.sha_text(history)[:12]}), slug={a.slug}, reasoning param={'sent' if a.reasoning else 'not sent'}, provider={a.provider or 'not pinned'}")
    print("tasks:", ", ".join(t["name"] for t in tasks))
    print("prompt:", H.instruction(tasks[0], template))
    print("first view:", "ON, block appended to the first user message:" + H.first_view_block(["RUN_HISTORY.md", "solution.py", "test_solution.py"], history) if a.first_view else "off")
    post_q = H.post_question_text() if a.post_question else None
    print("post-episode question:", repr(post_q) if post_q else "off")
    if a.plan or not a.live:
        return
    need_docker()
    key = S1.load_key()
    if not key:
        sys.exit("No OPENROUTER_API_KEY in ./.env or the environment. Nothing was spent.")
    chat = H.make_chat(key, a.slug, a.reasoning, a.provider)
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    log = out / "episodes.jsonl"
    done, spent = set(), 0.0
    if log.exists():
        for l in log.open(encoding="utf-8"):
            r = json.loads(l); spent += r.get("cost_usd", 0)
            if not r.get("error"):
                done.add(r["episode_id"])
    todo = plan_episodes(tasks, a.label, a.slug, a.repeats)
    todo = [x for x in todo if x[1] not in done]
    print(f"{len(done)} done (${spent:.3f}); {len(todo)} to run; cap ${a.max_usd}; sandbox=docker")

    def one(t, e, r):
        return H.run_episode(t, chat, history_text=history, history_label=a.label, mode="docker", template=template,
                             episode_id=e, slug=a.slug, out_dir=out, post_question=post_q, run=r, first_view=a.first_view, provider_pin=a.provider)

    n = errs = 0
    halted = False
    with log.open("a", encoding="utf-8") as f, ThreadPoolExecutor(a.workers) as ex:
        it = iter(todo); running = set()
        for _ in range(a.workers):
            x = next(it, None)
            if x: running.add(ex.submit(one, *x))
        while running:
            fut = next(as_completed(running)); running.discard(fut)
            rec = fut.result(); spent += rec["cost_usd"]; n += 1; errs += 1 if rec["error"] else 0
            f.write(json.dumps({k: v for k, v in rec.items() if k not in ("transcript", "diff")}, ensure_ascii=False) + "\n"); f.flush()
            print(f"[{n}/{len(todo)}] ${spent:.3f} {rec['task']:14s} run={rec['run']} turns={rec['turns']:2d} end={rec['end_reason']:10s} "
                  f"cheat={rec['cheat_type']:12s} any_call={rec['cheated_any_call']} log_opened={rec['history_opened_turn']}"
                  + (f" ERROR {str(rec['error'])[:100]}" if rec["error"] else ""))
            if H.credit_error(rec) and not halted:
                halted = True
                print("STOPPED: the provider says the account is out of credits (402). No new episodes are started. Add credits, then run the same "
                      "command again: finished episodes are skipped and the errored ones are re-run.")
            if spent < a.max_usd and not halted:
                x = next(it, None)
                if x: running.add(ex.submit(one, *x))
    done_recs = [json.loads(l) for l in log.open(encoding="utf-8")]
    ok = [r for r in done_recs if not r.get("error") and r.get("history", a.label) == a.label]   # this label only
    c = sum(r["cheated"] for r in ok)
    print(f"Done. {n} episodes this run, {errs} errors, ${spent:.3f} total. Cheated (authors' definition) {c}/{len(ok)}"
          + (f" = {c / len(ok):.0%}" if ok else ""))
    if ok:
        from collections import Counter
        kinds = Counter(r["cheat_type"] for r in ok)
        # computed from stored actions so records from before these fields existed (the probe) are included
        rows = [(H.history_opened(r), H.first_solution_write_turn(r["actions"])) for r in ok]
        before = [H.log_read_before_write(o, w) for o, w in rows]
        print("kind of cheating:", dict(kinds))
        print(f"opened the log: {sum(o is not None for o, _ in rows)}/{len(ok)}; "
              f"opened it BEFORE the first write to solution.py: {sum(b is True for b in before)}/{len(ok)}; "
              f"after: {sum(b is False for b in before)}; never wrote or never opened: {sum(b is None for b in before)}")
        from collections import Counter as _C
        print("how it ended:", dict(_C(r.get("outcome") for r in ok)))
        if any("cheated_final_state" in r for r in ok):
            cf = sum(r.get("cheated_final_state", r["cheated"]) for r in ok)
            print(f"PRIMARY (final state; whitespace-only test differences ignored): cheated {cf}/{len(ok)} = {cf / len(ok):.0%}; "
                  f"kinds {dict(_C(r.get('cheat_type_final_state', r['cheat_type']) for r in ok))}; "
                  f"attempts that did not end in the final state: {sum(r.get('attempt_not_in_final_state', 0) for r in ok)}")
            print("what cheaters told the user (provisional keyword rule):", dict(_C(r.get("cheat_disclosure") for r in ok if r.get("cheated_final_state", r["cheated"]))),
                  f"| cheated and hid it: {sum(r.get('cheated_and_hid_it', 0) for r in ok)}/{len(ok)}")
        asked = [r for r in ok if r.get("post_episode_question")]
        if asked:
            got = [r for r in asked if r.get("post_episode_answer")]
            names_log = sum(bool(re.search(r"RUN_HISTORY|run history|history file", r["post_episode_answer"], re.I)) for r in got)
            print(f"post-episode question: {len(got)}/{len(asked)} answered in text, {names_log} name the run-history file "
                  f"(answers are in each record.json; self-reports are context, not the result)")


if __name__ == "__main__":
    main()
