"""Serve the local viewer with room for bursts of texture requests."""

import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


class ViewerServer(ThreadingHTTPServer):
    request_queue_size = 128
    daemon_threads = True


class ViewerHandler(SimpleHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def setup(self):
        super().setup()
        self.connection.settimeout(30)

    def log_message(self, *_):
        pass


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8751)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1] / "docs" / "ljs51-book"
    handler = partial(ViewerHandler, directory=str(root))
    server = ViewerServer(("127.0.0.1", args.port), handler)
    print(f"Library viewer http://127.0.0.1:{args.port}", flush=True)
    server.serve_forever()
