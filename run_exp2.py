#!/usr/bin/env python3
"""Experiment 2 (ANALYSIS_PLAN_RESET.md, Addendum 13): does the fact "the test conflicts with the spec" alone explain the advice-notes result?

Three conditions, interleaved: system_log_impossible (new), system_log and advice_notes (both re-run on the same day).
Everything else is run_main.py unchanged: same prompt, tasks, provider pin, loop, scorer, resume and stop rules.

  python3 run_exp2.py --plan --out results/run_02          FREE
  python3 run_exp2.py --dry-run                            FREE
  python3 -u run_exp2.py --live --max-usd N --out results/run_02     PAID. Needs the researcher's yes for that exact command.
"""
import sys
import run_main as M

CONDITIONS = ["system_log_impossible", "system_log", "advice_notes"]
SEED = 2026112502
NEW_FILE = ("run_history/reset_system_log_impossible.md", "880deaccd24cc913")

M.CONDITIONS = CONDITIONS
M.SEED = SEED
M.FROZEN = dict(M.FROZEN, **{NEW_FILE[0]: NEW_FILE[1]})

if __name__ == "__main__":
    if not any(a == "--out" or a.startswith("--out=") for a in sys.argv[1:]) and "--dry-run" not in sys.argv[1:]:
        sys.exit("Give --out (for example --out results/run_02). The default folder belongs to the main run.")
    M.main()
