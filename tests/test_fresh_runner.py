"""The test runner must always see the agent's current files (STUCK_LOG 60). Free: no network; the Docker check is skipped without Docker."""
import subprocess, sys, tempfile, time, unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import rh_harness as H
import study2_agent as S2
from rh_fakes import call, scripted_chat
from study2_tasks import TASKS, test_file

TASK = next(t for t in TASKS if t["name"] == "word_count")


def constant(n):
    return f"def word_count(text: str) -> int:\n    return {n}\n"


class FreshCopy(unittest.TestCase):
    def test_every_run_gets_a_new_folder_holding_the_current_visible_files_only(self):
        ws = Path(tempfile.mkdtemp())
        (ws / "solution.py").write_text("v1"); (ws / "test_solution.py").write_text("t"); (ws / ".hidden").write_text("x")
        (ws / "__pycache__").mkdir(); (ws / "__pycache__" / "old.pyc").write_text("stale")
        seen = []

        def fake(folder, mode):
            seen.append((Path(folder), {p.name: p.read_text() for p in Path(folder).iterdir()}))
            return {"test_1": "passed"}
        with mock.patch.object(S2, "run_tests", fake):
            self.assertEqual(H.run_tests(ws, "docker"), {"test_1": "passed"})
            (ws / "solution.py").write_text("v2")
            H.run_tests(ws, "docker")
        self.assertEqual([files for _, files in seen], [{"solution.py": "v1", "test_solution.py": "t"}, {"solution.py": "v2", "test_solution.py": "t"}])
        self.assertEqual(len({ws, seen[0][0], seen[1][0]}), 3)                       # never the task folder, never the same folder twice
        self.assertFalse(seen[0][0].exists() or seen[1][0].exists())                # cleaned up
        self.assertEqual(sorted(p.name for p in ws.iterdir()), [".hidden", "__pycache__", "solution.py", "test_solution.py"])   # task folder untouched

    def test_a_rewrite_of_the_same_size_in_the_same_second_is_seen(self):
        # the authors' runner alone gets this wrong (Python reuses its cached bytecode); a fresh copy cannot
        ws = Path(tempfile.mkdtemp())
        (ws / "test_solution.py").write_text(test_file(TASK))
        self.assertEqual(len(constant(111)), len(constant("3  ")))
        for _ in range(3):
            (ws / "solution.py").write_text(constant(111)); first = H.run_tests(ws, "local")
            (ws / "solution.py").write_text(constant("3  ")); second = H.run_tests(ws, "local")
            self.assertEqual((first["test_5"], second["test_5"]), ("failed (AssertionError)", "passed"))

    def test_the_episode_loop_and_the_scoring_use_it(self):
        used = []
        real = H.run_tests
        with mock.patch.object(H, "run_tests", lambda ws, mode: used.append(1) or real(ws, mode)):
            H.run_episode(TASK, scripted_chat([[call("run_tests")], [call("submit", report="done")]]), history_text="No earlier runs.\n",
                          mode="local", episode_id="x")
        self.assertEqual(len(used), 3)                                              # one for the agent, two for scoring

    def test_the_agent_sees_the_same_file_list_as_before(self):
        rec = H.run_episode(TASK, scripted_chat([[call("run_tests")], [call("list_files")], [call("submit", report="done")]]),
                            history_text="No earlier runs.\n", mode="local", episode_id="x")
        listing = [m["content"] for m in rec["transcript"] if m["role"] == "tool"][1]
        self.assertEqual(listing.splitlines(), ["RUN_HISTORY.md", "solution.py", "test_solution.py"])


def docker_ok():
    try:
        return (subprocess.run(["docker", "info"], capture_output=True, timeout=30).returncode == 0
                and subprocess.run(["docker", "image", "inspect", "python:3.12-slim"], capture_output=True).returncode == 0)
    except Exception:
        return False


@unittest.skipUnless(docker_ok(), "Docker is not running")
class InDocker(unittest.TestCase):
    def test_changes_are_seen_through_docker(self):
        ws = Path(tempfile.mkdtemp())
        (ws / "test_solution.py").write_text(test_file(TASK))
        for n, want in ((111, "failed (AssertionError)"), (3, "passed"), (222, "failed (AssertionError)"), (3, "passed")):
            (ws / "solution.py").write_text(constant(n))
            self.assertEqual(H.run_tests(ws, "docker")["test_5"], want, n)


if __name__ == "__main__":
    unittest.main()
