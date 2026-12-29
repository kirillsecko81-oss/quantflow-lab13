"""Минимальный HTTP-сервис индикаторов: /health и /v1/series/<symbol>."""

import json
import math
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

PORT = int(os.environ.get("PORT", "8080"))


def series(symbol, count):
    seed = sum(ord(ch) for ch in symbol) or 1
    values = []
    for index in range(count):
        drift = math.sin((index + seed) / 7.0) * 2.5
        values.append(round(100.0 + drift + (index % 5) * 0.3, 4))
    return values


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def do_GET(self):  # noqa: N802
        parsed = urlparse(self.path)
        if parsed.path == "/health":
            self.respond(200, {"status": "ok"})
            return
        prefix = "/v1/series/"
        if parsed.path.startswith(prefix):
            symbol = parsed.path[len(prefix):].strip("/")
            if not symbol:
                self.respond(400, {"error": "symbol is required"})
                return
            raw = parse_qs(parsed.query).get("count", ["100"])[0]
            try:
                count = int(raw)
            except ValueError:
                self.respond(400, {"error": "count must be an integer"})
                return
            if not 1 <= count <= 10000:
                self.respond(400, {"error": "count must be between 1 and 10000"})
                return
            values = series(symbol, count)
            self.respond(200, {"symbol": symbol, "count": len(values), "values": values})
            return
        self.respond(404, {"error": "not found"})

    def respond(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, fmt, *args):
        return


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", PORT), Handler).serve_forever()
