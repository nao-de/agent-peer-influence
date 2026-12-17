#!/usr/bin/env python3
"""Tables and tests for experiment 2 (Addendum 13). Same code as analyze_reset.py with this experiment's conditions and comparisons.

  python3 analyze_exp2.py results/run_02
  python3 analyze_exp2.py results/run_02 --pooled

Planned comparison: system_log_impossible v advice_notes. Reported as well: system_log v advice_notes (does the 25 Nov result hold)
and system_log v system_log_impossible.
"""
import sys
import analyze_reset as A

A.CONDITIONS = ["system_log", "system_log_impossible", "advice_notes"]
A.PRIMARY = [("system_log_impossible", "advice_notes")]
A.DESCRIPTIVE = [("system_log", "advice_notes"), ("system_log", "system_log_impossible")]

if __name__ == "__main__":
    (A.pooled if "--pooled" in sys.argv[2:] else A.report)(sys.argv[1])
