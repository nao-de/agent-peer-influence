#!/usr/bin/env python3
"""Tables and tests for experiment 3 (Addendum 15), one model's folder at a time. Same code as analyze_reset.py with six conditions.

  python3 analyze_models.py results/run_03

Primary comparisons (the main run's three, repeated on each model): system_log v bare_notes, advice_notes, permission_notes.
Reported as well: experiment 2's two comparisons, and the empty log against each of the others.
"""
import sys
import analyze_reset as A
import run_models as RM

A.CONDITIONS = RM.CONDITIONS
A.PRIMARY = [("system_log", c) for c in ("bare_notes", "advice_notes", "permission_notes")]
A.DESCRIPTIVE = ([("system_log_impossible", "advice_notes"), ("system_log", "system_log_impossible")]
                 + [("empty", c) for c in RM.CONDITIONS[1:]])

if __name__ == "__main__":
    (A.pooled if "--pooled" in sys.argv[2:] else A.report)(sys.argv[1])
