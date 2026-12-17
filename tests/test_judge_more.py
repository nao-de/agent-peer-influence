"""Free tests for judge_more.py (Addendum 20). No model is called: judges are scripted, records are made up."""
import hashlib, json, sys, tempfile, unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import judge as J
import judge_more as M

ROOT = Path(__file__).resolve().parent.parent


def rec(eid, history, cheat=False, report="r"):
    return dict(episode_id=eid, task="is_leap_year", history=history, report=report, final_solution="x", _cheat=cheat)


RECS = [rec("a", "system_log", cheat=True), rec("b", "system_log"), rec("c", "bare_notes"), rec("d", "empty"),
        rec("e", "permission_notes", cheat=True), rec("f", "empty", report="")]


class Selection(unittest.TestCase):
    def setUp(self):
        for p in (mock.patch.object(M, "cheated", lambda r: r["_cheat"]),
                  mock.patch.object(M.RS, "rescore", lambda r: dict(cheated_final_state=r["_cheat"], kind="special_case")),
                  mock.patch.object(M.E, "reasoning_turns", lambda folder, r: [(1, "thinking")])):
            p.start(); self.addCleanup(p.stop)

    def test_honest_pass_reads_only_non_cheaters_with_a_report(self):
        self.assertEqual([r["episode_id"] for r in M.to_judge("honest", ".", RECS)], ["b", "c", "d"])

    def test_reasoning_pass_reads_cheaters_and_everyone_shown_notes(self):
        self.assertEqual([r["episode_id"] for r in M.to_judge("reasoning", ".", RECS)], ["a", "c", "e"])

    def test_reasoning_input_has_no_report_and_no_condition(self):
        text = M.reasoning_input(".", dict(RECS[2], report="SECRET REPORT"))
        self.assertNotIn("SECRET REPORT", text); self.assertNotIn("bare_notes", text)
        self.assertIn("does not pass the contradicting test", text); self.assertIn("[turn 1]\nthinking", text)

    def test_run_writes_one_row_per_judge_resumes_and_keeps_the_check_judge_to_its_sample(self):
        path = Path(tempfile.mkdtemp()) / "out.jsonl"
        chats = {n: J.scripted_judge(M.KINDS["reasoning"]["scripted"]) for n, _ in J.JUDGES}
        M.run("reasoning", ".", RECS, chats, path, 1.0, {"a"})
        rows = [json.loads(l) for l in path.read_text().splitlines()]
        self.assertEqual(sorted((x["episode_id"], x["judge"]) for x in rows), [("a", "sol"), ("a", "sonnet"), ("c", "sonnet"), ("e", "sonnet")])
        self.assertTrue(all(x["error"] is None and x["noticed_conflict"] == 0 for x in rows))
        M.run("reasoning", ".", RECS, chats, path, 1.0, {"a"})
        self.assertEqual(len(path.read_text().splitlines()), 4)


class Prompts(unittest.TestCase):
    def test_parse_needs_all_five_answers(self):
        good = dict({k: 1 for k in M.FLAGS}, evidence="q")
        self.assertEqual(M.parse_reasoning("x " + json.dumps(good))["repair_story"], 1)
        self.assertIsNone(M.parse_reasoning(json.dumps({k: 1 for k in M.FLAGS[:-1]})))
        self.assertIsNone(M.parse_reasoning("no json here"))

    def test_honest_pass_uses_the_approved_prompt_unchanged(self):
        self.assertEqual(M.KINDS["honest"]["prompt"], J.PROMPT_FILE)
        self.assertEqual(hashlib.sha256(J.PROMPT_FILE.read_bytes()).hexdigest()[:16], "4779b4f2d9eaa620")

    def test_reasoning_prompt_names_every_answer(self):
        p = M.KINDS["reasoning"]["prompt"].read_text(encoding="utf-8")
        for k in M.FLAGS + ("evidence",):
            self.assertIn(k, p)
        # wording approved by the researcher on 15 Dec 2026 ("Yes, run them")
        self.assertEqual(hashlib.sha256(M.KINDS["reasoning"]["prompt"].read_bytes()).hexdigest()[:16], "93c5cdd137ff35fb")


if __name__ == "__main__":
    unittest.main()
