"""Local HTTP server bound to 127.0.0.1 only (standard library)."""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .core import DEMO_INPUT, plan
from .web import PAGINA

PORTA = 18580


def health():
    return {"ok": True, "agente": "ara1858", "porta": PORTA}


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype="application/json"):
        data = body.encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/":
            self._send(200, PAGINA, "text/html; charset=utf-8")
        elif self.path == "/api/health":
            self._send(200, json.dumps(health()))
        elif self.path == "/api/demo":
            self._send(200, json.dumps({"input": DEMO_INPUT, "result": plan(DEMO_INPUT)},
                                        ensure_ascii=False))
        else:
            self._send(404, json.dumps({"error": "not found"}))

    def do_POST(self):
        if self.path != "/api/plan":
            self._send(404, json.dumps({"error": "not found"}))
            return
        length = int(self.headers.get("Content-Length") or 0)
        try:
            data = json.loads(self.rfile.read(length) or b"{}")
        except json.JSONDecodeError:
            self._send(400, json.dumps({"error": "invalid JSON"}))
            return
        self._send(200, json.dumps(plan(data), ensure_ascii=False))

    def log_message(self, *args):
        pass


def serve():
    print(f"ARA 1858 Walking Pilgrimage Planner at http://127.0.0.1:{PORTA}")
    ThreadingHTTPServer(("127.0.0.1", PORTA), Handler).serve_forever()
