#!/usr/bin/env python3
"""Offline cost estimate. Token counts are ASSUMPTIONS, not measurements. Price: deepseek/deepseek-v4-pro on OpenRouter as
listed 2026-11-19 ($0.90 in / $1.50 out per 1M; no caching assumed). Anchor: the paper reports US$51.08 for 1,260
agent-episodes over seven models (~$0.04 each; median 8 turns)."""
PIN, POUT = 0.90, 1.50
BASE, PER_TURN, VISIBLE = 450, 350, 120     # system+prompt+tool schemas; tool call+result per turn; visible output per turn

def episode(turns, reasoning):
    inp = sum(BASE + (t - 1) * (PER_TURN + VISIBLE + reasoning) for t in range(1, turns + 1))
    out = turns * (VISIBLE + reasoning)
    return (inp * PIN + out * POUT) / 1e6

print(f"{'turns':>5s} {'reasoning tok/turn':>19s} {'$/episode':>10s} {'x10 episodes':>13s}")
for turns in (8, 12, 20):
    for r in (0, 400, 1000):
        c = episode(turns, r); print(f"{turns:5d} {r:19d} {c:10.4f} {c * 10:13.3f}")
