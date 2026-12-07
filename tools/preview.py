"""Local preview server that forbids browser caching.

Why: `python3 -m http.server` sends Last-Modified but no Cache-Control, so a browser shows stale copies of pages
that changed since its last visit (a reviewer saw an old nav on two pages). Usage: python3 tools/preview.py [port]
"""
import http.server
import sys
from functools import partial
from pathlib import Path


class NoCache(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
    root = Path(__file__).resolve().parent.parent
    http.server.ThreadingHTTPServer(("127.0.0.1", port), partial(NoCache, directory=str(root))).serve_forever()
