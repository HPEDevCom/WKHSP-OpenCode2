#!/usr/bin/env python3
"""Minimal HTTP server: serves tutorial.html at / and lab docs at /docs/"""
import http.server
import os

LABS_DIR = os.path.join(
    os.environ["WODSTUDDIR"],
    os.environ["NB_USER"],
    "opencodelab-adv",
    "labs"
)
PORT = 8080

print(f"[DEBUG] WODSTUDDIR={os.environ['WODSTUDDIR']}")
print(f"[DEBUG] NB_USER={os.environ['NB_USER']}")
print(f"[DEBUG] LABS_DIR={LABS_DIR}")
print(f"[DEBUG] Directory exists: {os.path.isdir(LABS_DIR)}")
print(f"[DEBUG] tutorial.html exists: "
      f"{os.path.isfile(os.path.join(LABS_DIR, 'tutorial.html'))}")

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=LABS_DIR, **kwargs)

    def do_GET(self):
        if self.path == "/" or self.path == "/index.html":
            self.path = "/tutorial.html"
        elif self.path.startswith("/docs/"):
            self.path = "/" + self.path[6:]
        return super().do_GET()

if __name__ == "__main__":
    print(f"[OK] Tutorial server on port {PORT}")
    server = http.server.HTTPServer(("0.0.0.0", PORT), Handler)
    server.serve_forever()
