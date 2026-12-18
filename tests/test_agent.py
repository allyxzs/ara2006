import json
import os
import sys
import threading
import unittest
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from ara2006_pkg.core import DEMO, chart_svg, compute  # noqa: E402
from ara2006_pkg.server import make_server  # noqa: E402
from ara2006_pkg.web import I18N, PAGE  # noqa: E402

ROOT = os.path.join(os.path.dirname(__file__), "..")


class CoreTest(unittest.TestCase):
    def test_demo(self):
        r = compute(DEMO)
        self.assertEqual(r["verdict"], "degraded")
        self.assertEqual(len(r["metrics"]), 6)
        self.assertAlmostEqual(r["metrics"][0]["value"], 106.41, delta=0.011)

    def test_invalid(self):
        with self.assertRaises(ValueError):
            compute({**DEMO, "lidar_m": 0})

    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(), chart_svg())


class I18nTest(unittest.TestCase):
    def test_keys_match(self):
        self.assertEqual(set(I18N["en"]), set(I18N["pt"]))
        self.assertEqual(set(I18N["en"]), set(I18N["es"]))
        for want in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"', "localStorage"):
            self.assertIn(want, PAGE)

    def test_readmes_link(self):
        for name in ("README.md", "README.pt-BR.md", "README.es.md"):
            with open(os.path.join(ROOT, name), encoding="utf-8") as fh:
                body = fh.read()
            self.assertIn("README.pt-BR.md", body)
            self.assertIn("README.es.md", body)


class ServerTest(unittest.TestCase):
    def test_endpoints(self):
        server = make_server(0)
        port = server.server_address[1]
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health", timeout=5) as resp:
                health = json.load(resp)
            self.assertEqual(health["agente"], "ara2006")
            self.assertEqual(health["porta"], 20060)
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo", timeout=5) as resp:
                self.assertTrue(json.load(resp)["metrics"])
            req = urllib.request.Request(f"http://127.0.0.1:{port}/api/fuse",
                                         data=b"{}", headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=5) as resp:
                self.assertEqual(resp.status, 200)
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/", timeout=5) as resp:
                self.assertIn("ARA 2006", resp.read().decode("utf-8"))
        finally:
            server.shutdown()
            server.server_close()


if __name__ == "__main__":
    unittest.main()
