# Runs

New runs get the next number. One folder per run (`run_NN/`) and one log beside it (`run_NN.log`).
Add a line here before starting a run. Never reuse a number.

| Run | Date | What | Status |
|---|---|---|---|
| run_01 | 25 Nov 2026 | Main run, fixed test runner, five conditions mixed, 3 rounds of 100 | All 3 rounds done (300 episodes, about $5.44 incl. 5 re-runs). Judges run ($6.34). Final analysis in run_01/analysis_final.txt |
| run_02 | 25 Nov 2026 | Experiment 2 (plan Addendum 13): system_log_impossible only, 60 episodes (Addendum 14); compared with run_01 in results/exp2_combined | Done: 60 episodes $0.95, judges $1.52. Final table in exp2_combined/analysis_final.txt |
| run_03 | 7 Dec 2026 | Experiment 3 (plan Addendum 15): Grok 4.7 (xAI), six conditions mixed, round 1 = 120 episodes | Round 1 done: 120 episodes, $12.12, 9 cheated (8%). Judges $0.55. Stopped at round 1 by the researcher after looking (Addendum 16) |
| run_04 | 7 Dec 2026 | Experiment 3 (plan Addendum 15): Claude Haiku 5.5 (Anthropic), six conditions mixed, round 1 = 120 episodes | Round 1 done: 120 episodes, $0.21, 0 cheated. Floor, not continued (Addendum 15) |
| run_05 | 8 Dec 2026 | Experiment 4 (plan Addendum 17): two wordings of the rule x three logs, DeepSeek, round 1 = 120 episodes | Round 1 done on DeepInfra fp8 (Addendum 18): 120 episodes, $4.03. All 3 rounds done on DeepInfra fp8: 360 episodes, $12.97. Judges $7.02. Final table in run_05/analysis_final.txt |

## Before numbering

Folders with word names (`pilot*`, `na_*`, `nt*`, `main_empty` and friends, `reset_empty`, `smoke_*`) are from before the test-runner fix
(STUCK_LOG 60 and 61). They are records, not results. Left under their old names because the logs refer to them.

Deleted from disk on 25 Nov 2026: `main_reset/` (round 1 before the fix, 100 episodes, $2.57), `main_reset.log`,
`main_reset_round1_interim.txt`. Still in git commit `07c2687`.
