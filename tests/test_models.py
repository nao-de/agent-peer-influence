import json, subprocess, sys, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def run(*args):
    return subprocess.run([sys.executable, *args], cwd=ROOT, capture_output=True, text=True)


class Plan(unittest.TestCase):
    def test_one_pass_is_balanced(self):
        for name, slug, prov in (("grok", "x-ai/grok-4.7", "xAI"), ("haiku", "anthropic/claude-haiku-5.5", "Anthropic")):
            out = run("run_models.py", "--model", name, "--plan", "--passes", "1", "--out", "results/_never_created").stdout
            self.assertIn(f"120 episodes = 1 pass(es) x 20 tasks x 6 conditions; seed 2026120701; provider {prov}; model {slug}", out)
            self.assertIn("per task x condition: [1]", out)
            self.assertIn("'system_log_impossible': 20", out)
        self.assertFalse((ROOT / "results" / "_never_created").exists())

    # run_models changes run_main's settings when imported, so these run in their own process, not inside the test run
    def ids(self, passes, slug):
        code = f"import json, run_models as RM, run_main as M; print(json.dumps([x[2] for x in M.schedule(RM.SEED, {passes}, slug={slug!r})]))"
        r = run("-c", code)
        self.assertEqual(r.returncode, 0, r.stderr)
        return json.loads(r.stdout)

    def test_round_one_is_the_start_of_the_full_run(self):
        one, three = self.ids(1, "x-ai/grok-4.7"), self.ids(3, "x-ai/grok-4.7")
        self.assertEqual(one, three[:120])
        self.assertEqual(len(set(three)), 360)

    def test_models_get_different_ids(self):
        self.assertFalse(set(self.ids(3, "x-ai/grok-4.7")) & set(self.ids(3, "anthropic/claude-haiku-5.5")))

    def test_refusals(self):
        self.assertNotEqual(run("run_models.py", "--plan", "--out", "results/_x").returncode, 0)            # no --model
        self.assertNotEqual(run("run_models.py", "--model", "sol", "--plan", "--out", "results/_x").returncode, 0)
        self.assertNotEqual(run("run_models.py", "--model", "grok", "--plan").returncode, 0)                # no --out
        self.assertNotEqual(run("run_models.py", "--model", "grok", "--slug", "x", "--plan", "--out", "results/_x").returncode, 0)

    def test_main_run_and_exp2_plans_unchanged(self):
        self.assertIn("300 episodes = 3 pass(es) x 20 tasks x 5 conditions; seed 20261125; provider StreamLake; model deepseek/deepseek-v4-pro",
                      run("run_main.py", "--plan").stdout)
        self.assertIn("180 episodes = 3 pass(es) x 20 tasks x 3 conditions", run("run_exp2.py", "--plan", "--out", "results/_x").stdout)

    def test_main_run_ids_unchanged(self):
        ids = {json.loads(l)["episode_id"] for l in (ROOT / "results" / "run_01" / "episodes.jsonl").read_text().splitlines()}
        r = run("-c", "import json, run_main as M; print(json.dumps([x[2] for x in M.schedule(20261125, 3)]))")
        self.assertEqual(set(json.loads(r.stdout)) - ids, set())


class DryRun(unittest.TestCase):
    def test_dry_run_records_model_and_pin(self):
        r = run("run_models.py", "--model", "haiku", "--dry-run", "--passes", "1")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertIn("120/120 scripted episodes scored as expected", r.stdout)
        self.assertIn("setup problems 0", r.stdout)


if __name__ == "__main__":
    unittest.main()
