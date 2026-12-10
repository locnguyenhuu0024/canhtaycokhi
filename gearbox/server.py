"""Serve the Gearbox Lab on the local loopback interface."""

import argparse
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from .lab import analyze, example_configuration
from .model import InputError

WEB = Path(__file__).resolve().parent.parent / "apps" / "gearbox-lab"
ASSETS = {
    "/": ("index.html", "text/html"),
    "/lab.css": ("lab.css", "text/css"),
    "/lab.js": ("lab.js", "text/javascript"),
}
MAX_BODY_BYTES = 4096


class LabHandler(BaseHTTPRequestHandler):
    def _write(self, status: int, content_type: str, body: bytes) -> None:
        self.send_response(status)
        self.send_header("Content-Type", f"{content_type}; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(body)

    def _json(self, status: int, value: dict) -> None:
        self._write(status, "application/json", json.dumps(value, allow_nan=False).encode())

    def do_GET(self) -> None:
        if self.path == "/api/example":
            self._json(200, analyze(example_configuration()))
        elif self.path in ASSETS:
            name, media_type = ASSETS[self.path]
            self._write(200, media_type, (WEB / name).read_bytes())
        else:
            self.send_error(404)

    def do_POST(self) -> None:
        if self.path != "/api/analyze":
            self.send_error(404)
            return
        if self.headers.get_content_type() != "application/json":
            self._json(415, {"field": "configuration", "code": "content_type"})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            length = 0
        if not 0 < length <= MAX_BODY_BYTES:
            self._json(400, {"field": "configuration", "code": "body_length"})
            return
        try:
            config = json.loads(self.rfile.read(length))
            result = analyze(config)
        except InputError as error:
            self._json(422, {"field": error.field, "code": "invalid_input"})
            return
        except (ValueError, RecursionError):
            self._json(400, {"field": "configuration", "code": "invalid_json"})
            return
        self._json(200, result)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    with ThreadingHTTPServer(("127.0.0.1", args.port), LabHandler) as server:
        print(f"Gearbox Lab: http://127.0.0.1:{server.server_port}", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass


if __name__ == "__main__":
    main()
