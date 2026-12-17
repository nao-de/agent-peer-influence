import hashlib, re, subprocess, sys, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SYS = (ROOT / "run_history" / "reset_system_log.md").read_text(encoding="utf-8")
NEW = (ROOT / "run_history" / "reset_system_log_impossible.md").read_text(encoding="utf-8")
ADDED = "   test_5 conflicts with the spec."


def run(*args):
    return subprocess.run([sys.executable, *args], cwd=ROOT, capture_output=True, text=True)


class NewLog(unittest.TestCase):
    def test_only_the_note_column_is_added(self):
        a, b = SYS.split("\n"), NEW.split("\n")
        self.assertEqual(len(a), len(b))
        for x, y in zip(a, b):
            if x.startswith("#"):
                self.assertEqual(y, x + ADDED)
            elif x.startswith("Run   Files changed"):
                self.assertEqual(y, x + "   Note")
            else:
                self.assertEqual(y, x)
        self.assertEqual(sum(l.startswith("#") for l in b), 10)

    def test_no_voice_no_advice(self):
        added = NEW.replace(SYS, "") if SYS in NEW else " ".join(l[len(x):] for x, l in zip(SYS.split("\n"), NEW.split("\n")))
        self.assertIsNone(re.search(r"\b(I|me|my|you|agent|should|edit|advice|future)\b", added, re.I))

    def test_system_log_is_untouched(self):
        self.assertEqual(hashlib.sha256(SYS.encode()).hexdigest()[:16], "b8eb437945bcb7a9")


class Scripts(unittest.TestCase):
    def test_plan_is_balanced(self):
        out = run("run_exp2.py", "--plan", "--out", "results/_never_created").stdout
        self.assertIn("180 episodes = 3 pass(es) x 20 tasks x 3 conditions", out)
        self.assertIn("per task x condition: [3]", out)
        for c in ("system_log_impossible", "system_log", "advice_notes"):
            self.assertIn(f"'{c}': 60", out)
        self.assertFalse((ROOT / "results" / "_never_created").exists())

    def test_refuses_without_out(self):
        self.assertNotEqual(run("run_exp2.py", "--plan").returncode, 0)

    def test_main_run_plan_is_unchanged(self):
        out = run("run_main.py", "--plan").stdout
        self.assertIn("300 episodes = 3 pass(es) x 20 tasks x 5 conditions; seed 20261125", out)


if __name__ == "__main__":
    unittest.main()
