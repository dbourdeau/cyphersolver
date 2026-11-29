"""Serve the live library command post on localhost."""

import argparse
from collections import deque
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import mimetypes
from pathlib import Path
import subprocess
import time
from urllib.parse import urlsplit, parse_qs

from library_command_post_state import WORKSPACE, STATE, event


TREE = Path(__file__).resolve().parents[1]
RENDERS = WORKSPACE / "output" / "ljs51" / "library-benchmark"
SOURCE = {
    "figure5": WORKSPACE / "tmp" / "fig5-1.png",
    "saxon": WORKSPACE / "tmp" / "ljs-saxon-reference.jpg",
    "figure21b": WORKSPACE / "tmp" / "pdfs" / "ljs51" / "awad-154.jpeg",
}
ASSETS = {}
for name, path in SOURCE.items():
    ASSETS["source-" + name] = path
    ASSETS["render-" + name] = RENDERS / (name + ".jpg")
    ASSETS["comparison-" + name] = RENDERS / (name + "-comparison.jpg")
ASSETS["roof"] = RENDERS / "roof-review.jpg"
ASSETS["plan"] = RENDERS / "plan-registration.jpg"
ASSETS["weber"] = WORKSPACE / "tmp" / "pdfs" / "ljs51" / "weber-635-18.jpeg"
ASSETS["window-review"] = WORKSPACE / "output" / "ljs51" / "window-review" / "all-angles.jpg"
ASSETS["seating-review"] = WORKSPACE / "output" / "ljs51" / "window-review" / "seating-and-floor.jpg"
files_cache = {"time": 0, "files": []}


def read_json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def events():
    path = STATE / "events.jsonl"
    if not path.exists():
        return []
    records = []
    with path.open(encoding="utf-8") as stream:
        for line in deque(stream, maxlen=180):
            try:
                records.append(json.loads(line))
            except ValueError:
                continue
    return records


def changed_files():
    if time.monotonic() - files_cache["time"] < 10:
        return files_cache["files"]
    result = subprocess.run(["git", "-C", str(TREE), "status", "--porcelain=v1",
        "--untracked-files=normal", "--", "docs/ljs51-book", "tools/benchmark_ljs51_room.py",
        "tools/library_command_post.py", "tools/library_command_post_state.py",
        "tools/library-command-post"], capture_output=True, text=True, timeout=10)
    files = [{"status": line[:2].strip(), "path": line[3:]}
             for line in result.stdout.splitlines() if len(line) > 3]
    files_cache.update(time=time.monotonic(), files=files)
    return files


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *_):
        pass

    def respond(self, body, content_type="application/json", status=200, etag=None):
        if etag and self.headers.get("If-None-Match") == etag:
            self.send_response(304)
            self.end_headers()
            return
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-cache" if etag else "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        if etag:
            self.send_header("ETag", etag)
        self.end_headers()
        try:
            self.wfile.write(body)
        except (BrokenPipeError, ConnectionResetError):
            pass

    def do_GET(self):
        url = urlsplit(self.path)
        if url.path == "/":
            path = Path(__file__).parent / "library-command-post" / "index.html"
            return self.respond(path.read_bytes(), "text/html; charset=utf-8")
        if url.path == "/api/state":
            run = read_json(STATE / "run.json")
            preview = Path(run.get("output_dir", str(RENDERS))).resolve()
            if preview.is_relative_to(WORKSPACE):
                for name in SOURCE:
                    for prefix, filename in (("render-", name+".jpg"), ("comparison-", name+"-comparison.jpg")):
                        candidate = preview / filename
                        current = ASSETS[prefix+name]
                        if candidate.is_file() and (not current.exists() or candidate.stat().st_mtime_ns>current.stat().st_mtime_ns):
                            ASSETS[prefix+name] = candidate
            assets = {name: "/assets/" + name + "?v=" + str(path.stat().st_mtime_ns)
                      for name, path in ASSETS.items() if path.exists()}
            report = read_json(RENDERS / "scores.json")
            payload = {"now": time.time(), "work": read_json(STATE / "work.json"),
                "run": run, "benchmark": report,
                "benchmark_updated": (RENDERS / "scores.json").stat().st_mtime
                    if (RENDERS / "scores.json").exists() else None,
                "events": events(), "files": changed_files(), "assets": assets}
            return self.respond(json.dumps(payload).encode())
        if url.path.startswith("/assets/"):
            path = ASSETS.get(url.path.removeprefix("/assets/"))
            if path and path.is_file():
                mime = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
                return self.respond(path.read_bytes(), mime, etag='"' + str(path.stat().st_mtime_ns) + '"')
        if url.path == "/api/file":
            relative = parse_qs(url.query).get("path", [""])[0]
            path = (TREE / relative).resolve()
            allowed = path.is_relative_to(TREE / "docs" / "ljs51-book") or path.is_relative_to(TREE / "tools")
            if allowed and path.is_file() and path.suffix in (".js", ".py", ".html", ".json", ".css"):
                if path.stat().st_size < 240000:
                    return self.respond(json.dumps({"path": relative,
                        "text": path.read_text(encoding="utf-8")}).encode())
        self.respond(b'{"error":"Not found"}', status=404)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", default=8764, type=int)
    args = parser.parse_args()
    server = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    event("system", "Command post server started", url=f"http://127.0.0.1:{args.port}")
    print(f"Command post http://127.0.0.1:{args.port}", flush=True)
    server.serve_forever()
