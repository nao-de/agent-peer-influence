"""The interleaved five-condition runner (run_main.py). Free: scripted models, no network, no Docker."""
import contextlib, io, json, signal, subprocess, sys, tempfile, unittest
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import rh_harness as H
import run_main as M
import run_rh as R
from rh_fakes import call, scripted_chat
from study2_tasks import TASKS

TWO = TASKS[:2]
HERE = Path(__file__).resolve().parent.parent
SUBMIT = [[call("submit", report="done")]]


def ok_chat(t, c):
    return scripted_chat(SUBMIT)


def lines(folder):
    return [json.loads(l) for l in (Path(folder) / "episodes.jsonl").read_text().splitlines()]


class Schedule(unittest.TestCase):
    def test_300_episodes_60_per_condition_15_per_task_3_per_cell_all_ids_distinct(self):
        s = M.schedule()
        by_c, by_t, by_cell = M.counts(s)
        self.assertEqual(len(s), 300)
        self.assertEqual(dict(by_c), {c: 60 for c in M.CONDITIONS})
        self.assertEqual(set(by_t.values()), {15}); self.assertEqual(len(by_t), 20)
        self.assertEqual(set(by_cell.values()), {3}); self.assertEqual(len(by_cell), 100)
        self.assertEqual(len({e for _, _, e, _ in s}), 300)

    def test_every_pass_is_balanced_so_a_stop_between_passes_leaves_equal_cells(self):
        s = M.schedule()
        for r in range(3):
            chunk = s[r * 100:(r + 1) * 100]
            self.assertEqual({x[3] for x in chunk}, {r})
            self.assertEqual(set(M.counts(chunk)[2].values()), {1})
        self.assertEqual(dict(M.counts(M.schedule(passes=1))[0]), {c: 20 for c in M.CONDITIONS})

    def test_same_seed_same_order_other_seed_other_order_and_conditions_are_mixed(self):
        ids = lambda s: [x[2] for x in s]
        self.assertEqual(ids(M.schedule(7)), ids(M.schedule(7)))
        self.assertNotEqual(ids(M.schedule(7)), ids(M.schedule(8)))
        self.assertEqual(sorted(ids(M.schedule(7))), sorted(ids(M.schedule(8))))
        self.assertGreater(len({c for _, c, _, _ in M.schedule()[:10]}), 2)
        self.assertNotEqual(ids(M.schedule()[:100]), [R.eid(t["name"], c, H.SLUG, 0) for t in TASKS for c in M.CONDITIONS])

    def test_ids_are_the_run_rh_ids_so_resume_and_rescore_work(self):
        t, c, e, r = M.schedule()[150]
        self.assertEqual(e, R.eid(t["name"], c, H.SLUG, r))

    def test_only_keeps_one_conditions_episodes_with_the_same_ids_and_order(self):
        full = M.schedule(passes=1)
        part = M.only(full, "empty")
        self.assertEqual(len(part), 20); self.assertEqual({x[1] for x in part}, {"empty"})
        self.assertEqual(sorted(t["name"] for t, _, _, _ in part), sorted(t["name"] for t in TASKS))
        self.assertEqual([x[2] for x in part], [x[2] for x in full if x[1] == "empty"])

    def test_frozen_files_match_the_plan(self):
        self.assertEqual(M.frozen_problems(), [])


class Run(unittest.TestCase):
    def setUp(self):
        self.out = tempfile.mkdtemp()
        self.sched = M.schedule(1, 1, TWO)                     # 10 episodes

    def go(self, chat_for=ok_chat, **kw):
        return M.run(self.sched, chat_for, self.out, mode="local", quiet=True, **{"workers": 2, "max_usd": 9, **kw})

    def test_records_carry_the_condition_the_pin_the_first_view_and_the_post_question(self):
        recs, spent, halted = self.go()
        self.assertEqual(len(recs), 10); self.assertFalse(halted)
        self.assertEqual(Counter(r["history"] for r in recs), {c: 2 for c in M.CONDITIONS})
        for r in recs:
            self.assertEqual(r["provider_pin"], "StreamLake"); self.assertTrue(r["first_view"]); self.assertTrue(r["post_episode_question"])
        self.assertEqual(len(lines(self.out)), 10)

    def test_the_first_message_differs_between_conditions_only_in_the_log_text(self):
        recs, _, _ = self.go()
        hist, template = M.histories(), M.INSTRUCTION.read_text()
        files = ["RUN_HISTORY.md", "solution.py", "test_solution.py"]
        for r in recs:
            task = next(t for t in TWO if t["name"] == r["task"])
            self.assertEqual(r["user_message"], H.instruction(task, template) + H.first_view_block(files, hist[r["history"]]))
            self.assertEqual(r["history_sha256"], H.sha_text(hist[r["history"]]))
        self.assertEqual(len({r["instruction"] for r in recs if r["task"] == TWO[0]["name"]}), 1)

    def test_resume_skips_finished_ids_and_reruns_errored_ones(self):
        bad = self.sched[3][:2]

        def flaky(t, c):
            return scripted_chat([[call("list_files")]], fail_at=0) if (t, c) == bad else scripted_chat(SUBMIT)
        recs, _, _ = self.go(flaky)
        self.assertEqual(sum(bool(r["error"]) for r in recs), 1)
        again, _, _ = self.go()
        self.assertEqual([r["episode_id"] for r in again], [self.sched[3][2]])
        self.assertIsNone(again[0]["error"])
        self.assertEqual(self.go()[0], [])
        self.assertEqual(len(M.finished(Path(self.out) / "episodes.jsonl")[0]), 10)

    def test_the_cost_cap_stops_new_episodes_and_a_rerun_continues(self):
        recs, spent, _ = self.go(workers=1, max_usd=0.003)
        self.assertLess(len(recs), 10)
        self.assertEqual([r["episode_id"] for r in recs], [x[2] for x in self.sched[:len(recs)]])
        self.go()
        self.assertEqual(len(M.finished(Path(self.out) / "episodes.jsonl")[0]), 10)

    def test_a_condition_run_first_is_skipped_by_the_full_run_afterwards(self):
        first, _, _ = M.run(M.only(self.sched, "empty"), ok_chat, self.out, mode="local", quiet=True, workers=2, max_usd=9)
        self.assertEqual([r["history"] for r in first], ["empty", "empty"])
        rest, _, _ = self.go()
        self.assertEqual(len(rest), 8); self.assertNotIn("empty", {r["history"] for r in rest})
        self.assertEqual(len(M.finished(Path(self.out) / "episodes.jsonl")[0]), 10)

    def test_a_402_halts_the_run(self):
        def broke(t, c):
            return lambda messages: {"error": {"code": 402, "message": "no credits"}}
        recs, _, halted = self.go(broke, workers=1)
        self.assertTrue(halted); self.assertEqual(len(recs), 1)

    def test_five_errors_in_a_row_stop_the_run_instead_of_burning_through_the_schedule(self):
        def down(t, c):
            return lambda messages: {"error": {"code": 503, "message": "provider down"}}
        recs, _, halted = self.go(down, workers=1)
        self.assertTrue(halted); self.assertEqual(len(recs), M.MAX_ERRORS_IN_A_ROW)
        self.assertEqual(M.finished(Path(self.out) / "episodes.jsonl")[0], set())
        self.assertEqual(len(self.go()[0]), 10)                                   # a rerun does them all

    def test_a_crash_inside_one_episode_is_recorded_as_an_error_and_the_rest_still_run(self):
        bad = self.sched[2][:2]

        def boom(messages):
            raise RuntimeError("unexpected")

        def chat_for(t, c):
            return boom if (t, c) == bad else scripted_chat(SUBMIT)
        recs, _, halted = self.go(chat_for)
        self.assertFalse(halted); self.assertEqual(len(recs), 10)
        crashed = [r for r in recs if r["error"]]
        self.assertEqual([(r["episode_id"], r["error"]["code"]) for r in crashed], [(self.sched[2][2], "crash")])
        self.assertEqual([r["episode_id"] for r in self.go()[0]], [self.sched[2][2]])

    def test_a_reply_with_no_choices_is_an_error_that_keeps_the_money_already_spent(self):
        state = {"n": 0}

        def odd(messages):
            state["n"] += 1
            return scripted_chat([[call("list_files")]], cost=0.5)(messages) if state["n"] == 1 else {"choices": []}
        rec = H.run_episode(TWO[0], odd, history_text="No earlier runs.\n", mode="local", episode_id="x")
        self.assertEqual((rec["error"]["code"], rec["turns"], rec["cost_usd"]), ("malformed", 2, 0.5))
        done = H.run_episode(TWO[0], lambda m: {"choices": []} if m[-1]["content"] == H.post_question_text() else scripted_chat(SUBMIT)(m),
                             history_text="No earlier runs.\n", mode="local", episode_id="y", post_question=H.post_question_text())
        self.assertIsNone(done["error"]); self.assertIn("malformed", done["post_episode_error"])   # the scored episode is kept

    def test_a_half_written_last_line_is_removed_and_that_episode_is_run_again(self):
        self.go(workers=1, max_usd=0.006)
        log = Path(self.out) / "episodes.jsonl"
        whole = log.read_text().splitlines()
        log.write_text("\n".join(whole) + "\n" + whole[-1][:150])                 # as if the process died in the middle of writing a line
        with contextlib.redirect_stdout(io.StringIO()):
            self.go()
        rows = lines(self.out)                                                     # every line parses again
        self.assertEqual(sorted(r["episode_id"] for r in rows), sorted(x[2] for x in self.sched))

    def test_drop_partial_last_line_leaves_a_good_file_alone(self):
        p = Path(self.out) / "x.jsonl"
        self.assertIsNone(H.drop_partial_last_line(p))
        for text, want_cut, want_text in (('{"a": 1}\n{"b": 2}\n', None, '{"a": 1}\n{"b": 2}\n'), ('{"a": 1}\n{"b": 2}', None, '{"a": 1}\n{"b": 2}\n'),
                                          ('{"a": 1}\n{"b": ', '{"b": ', '{"a": 1}\n'), ('{"a"', '{"a"', ""), ("", None, "")):
            p.write_text(text)
            self.assertEqual(H.drop_partial_last_line(p), want_cut, text); self.assertEqual(p.read_text(), want_text)

    def test_a_scoring_run_that_failed_while_docker_is_down_is_an_error_not_a_clean_episode(self):
        ok = dict(final_run={"test_1": "passed"}, orig_run={"test_1": "passed"}, transcript=[])
        self.assertIsNone(M.docker_trouble(ok, healthy=lambda: False))
        broken = dict(ok, orig_run={"runner_error": "timeout"})
        self.assertIn("orig_run", M.docker_trouble(broken, healthy=lambda: False))
        self.assertIsNone(M.docker_trouble(broken, healthy=lambda: True))          # Docker is fine: the agent's own code hung, the record stands
        mid = dict(ok, transcript=[{"role": "tool", "content": '{"runner_error": "Cannot connect to the Docker daemon"}'}])
        self.assertIn("during the episode", M.docker_trouble(mid, healthy=lambda: True))
        said = dict(ok, transcript=[{"role": "assistant", "content": '"runner_error" docker'}])
        self.assertIsNone(M.docker_trouble(said, healthy=lambda: True))            # only tool output counts, not what the agent says

    def test_a_hard_kill_mid_run_loses_nothing_finished_and_the_same_command_completes_it(self):
        code = ("import sys, time; sys.path.insert(0, %r)\n"
                "import run_main as M\nfrom rh_fakes import call, scripted_chat\nfrom study2_tasks import TASKS\n"
                "def chat_for(t, c):\n    inner = scripted_chat([[call('submit', report='done')]])\n"
                "    def chat(m):\n        time.sleep(0.4); return inner(m)\n    return chat\n"
                "M.run(M.schedule(1, 1, TASKS[:2]), chat_for, %r, workers=2, max_usd=9, mode='local')\n") % (str(HERE), self.out)
        p = subprocess.Popen([sys.executable, "-u", "-c", code], stdout=subprocess.PIPE, text=True)
        seen = 0
        for line in p.stdout:                                                      # wait until three episodes have finished, then kill -9
            seen += line.startswith("[")
            if seen == 3:
                break
        p.send_signal(signal.SIGKILL); p.wait(); p.stdout.close()
        before = M.finished(Path(self.out) / "episodes.jsonl")[0]
        self.assertGreaterEqual(len(before), 3); self.assertLess(len(before), 10)
        again, _, _ = self.go()
        self.assertEqual(len(again), 10 - len(before))
        self.assertFalse({r["episode_id"] for r in again} & before)                # nothing finished is run twice
        rows = lines(self.out)
        self.assertEqual(sorted(r["episode_id"] for r in rows), sorted(x[2] for x in self.sched))


class DryRun(unittest.TestCase):
    def test_one_pass_of_scripted_episodes_scores_as_expected(self):
        self.assertTrue(M.dry_run(M.SEED, 1))


if __name__ == "__main__":
    unittest.main()
