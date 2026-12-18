"""Local HTTP server: 127.0.0.1:20060 only, standard library."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

from .core import DEMO, compute
from .web import PAGE


def make_server(port=20060):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def _send(self, code, ctype, body):
            data = body.encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self):
            if self.path == "/api/health":
                self._send(200, "application/json", json.dumps({"ok": True, "agente": "ara2006", "porta": 20060}))
            elif self.path == "/api/demo":
                self._send(200, "application/json", json.dumps(compute(DEMO)))
            elif self.path in ("/", "/index.html"):
                self._send(200, "text/html; charset=utf-8", PAGE)
            else:
                self._send(404, "application/json", json.dumps({"error": "not found"}))

        def do_POST(self):
            if self.path != "/api/fuse":
                self._send(404, "application/json", json.dumps({"error": "not found"}))
                return
            try:
                length = int(self.headers.get("Content-Length") or 0)
                raw = self.rfile.read(length) if length else b"{}"
                data = {**DEMO, **json.loads(raw or b"{}")}
                self._send(200, "application/json", json.dumps(compute(data)))
            except Exception as exc:  # noqa: BLE001 - report to client
                self._send(400, "application/json", json.dumps({"error": str(exc)}))

    return HTTPServer(("127.0.0.1", port), Handler)


def serve():
    print("ARA 2006 Self-Driving Sensor Lab at http://127.0.0.1:20060")
    make_server().serve_forever()
