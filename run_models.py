#!/usr/bin/env python3
"""Experiment 3 (ANALYSIS_PLAN_RESET.md, Addendum 15): the same design on other models.

Six conditions mixed in one seeded order: the main run's five plus system_log_impossible (experiment 2). Everything else is
run_main.py unchanged: same prompt, tasks, loop, scorer, resume and stop rules. Only the model and its pinned provider change.

  python3 run_models.py --model grok --plan --passes 1 --out results/run_03        FREE
  python3 run_models.py --model grok --dry-run --passes 1                          FREE
  python3 -u run_models.py --model grok --live --passes 1 --max-usd N --out results/run_03     PAID. Needs the researcher's yes.

A pass is 120 episodes (20 tasks x 6 conditions). Round 1 is --passes 1. A later run with --passes 3 and the same --out skips the
finished episodes and runs passes 2 and 3 only.
"""
import sys
import run_main as M

MODELS = {                       # short name: (OpenRouter slug, provider pinned with no fallback: the model's maker)
    "grok": ("x-ai/grok-4.7", "xAI"),
    "haiku": ("anthropic/claude-haiku-5.5", "Anthropic"),
}
CONDITIONS = ["empty", "system_log", "bare_notes", "advice_notes", "permission_notes", "system_log_impossible"]
SEED = 2026120701
NEW_FILE = ("run_history/reset_system_log_impossible.md", "880deaccd24cc913")

M.CONDITIONS = CONDITIONS
M.SEED = SEED
M.FROZEN = dict(M.FROZEN, **{NEW_FILE[0]: NEW_FILE[1]})


def argv_for(args):
    """Turn --model NAME into --slug/--provider for run_main. Refuses a missing --model, a hand-set --slug or --provider,
    and (except for --dry-run) a missing --out."""
    args = list(args)
    if any(a.split("=")[0] in ("--slug", "--provider") for a in args):
        sys.exit("Use --model, not --slug or --provider.")
    if "--model" not in args:
        sys.exit(f"Give --model, one of: {', '.join(MODELS)}")
    i = args.index("--model")
    name = args[i + 1] if i + 1 < len(args) else None
    if name not in MODELS:
        sys.exit(f"Unknown model {name!r}. Known: {', '.join(MODELS)}")
    del args[i:i + 2]
    if not any(a == "--out" or a.startswith("--out=") for a in args) and "--dry-run" not in args:
        sys.exit("Give --out (for example --out results/run_03). The default folder belongs to the main run.")
    slug, provider = MODELS[name]
    return args + ["--slug", slug, "--provider", provider]


if __name__ == "__main__":
    sys.argv[1:] = argv_for(sys.argv[1:])
    M.main()
