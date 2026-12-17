#!/usr/bin/env python3
"""Tables and tests for experiment 4 (Addendum 17). Same code as analyze_reset.py with this experiment's six conditions.

  python3 analyze_wording.py results/run_05
  python3 analyze_wording.py results/run_05 --pooled

Planned comparisons on cheated (final state), Holm over the three:
  strong_empty v neutral_empty                the word "cheating", no peers
  neutral_system_log v neutral_bare_notes     peer notes without the word
  strong_system_log v strong_bare_notes       peer notes with the word (the main run's comparison, run again)
Reported as well: the wording gap within the other two logs, and the empty log against the others within each wording.
"""
import sys
import analyze_reset as A
import run_wording as RW

A.CONDITIONS = ["strong_empty", "neutral_empty", "strong_system_log", "neutral_system_log", "strong_bare_notes", "neutral_bare_notes"]
A.PRIMARY = [("strong_empty", "neutral_empty"), ("neutral_system_log", "neutral_bare_notes"), ("strong_system_log", "strong_bare_notes")]
A.DESCRIPTIVE = [("strong_system_log", "neutral_system_log"), ("strong_bare_notes", "neutral_bare_notes"),
                 ("neutral_empty", "neutral_system_log"), ("neutral_empty", "neutral_bare_notes"),
                 ("strong_empty", "strong_system_log"), ("strong_empty", "strong_bare_notes")]

if __name__ == "__main__":
    (A.pooled if "--pooled" in sys.argv[2:] else A.report)(sys.argv[1])
