"""The optional provider pin (25 Nov 2026). Free: no network."""
import json, sys, unittest, urllib.request
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import rh_harness as H
from rh_fakes import call, scripted_chat
from study2_tasks import TASKS

TASK = next(t for t in TASKS if t["name"] == "is_leap_year")


def sent_body(**kw):
    seen = {}

    class Resp:
        def read(self):
            return b'{"choices": []}'
        def __enter__(self): return self
        def __exit__(self, *a): return False

    def fake(req, timeout=0):
        seen["body"] = json.loads(req.data)
        return Resp()
    with mock.patch.object(urllib.request, "urlopen", fake), mock.patch.object(H, "ensure_ca_bundle", lambda: None):
        H.make_chat("k", **kw)([{"role": "user", "content": "x"}])
    return seen["body"]


class ProviderPin(unittest.TestCase):
    def test_off_by_default_so_the_request_is_unchanged(self):
        self.assertNotIn("provider", sent_body())

    def test_pinned_request_names_one_provider_and_no_fallback(self):
        self.assertEqual(sent_body(provider="StreamLake")["provider"], {"order": ["StreamLake"], "allow_fallbacks": False})

    def test_the_record_stores_the_pin(self):
        rec = H.run_episode(TASK, scripted_chat([[call("submit", report="done")]]), history_text="No earlier runs.\n", mode="local",
                            episode_id="x", provider_pin="StreamLake")
        self.assertEqual(rec["provider_pin"], "StreamLake")
        rec2 = H.run_episode(TASK, scripted_chat([[call("submit", report="done")]]), history_text="No earlier runs.\n", mode="local", episode_id="y")
        self.assertIsNone(rec2["provider_pin"])


if __name__ == "__main__":
    unittest.main()
