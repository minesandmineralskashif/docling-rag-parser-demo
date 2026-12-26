#!/usr/bin/env python3
"""Serve the interactive light-mode Docling RAG Parser Inspector UI on http://127.0.0.1:8785."""
import http.server
import socketserver
from pathlib import Path

ROOT = Path(__file__).parent
PORT = 8785

class ReusableTCPServer(socketserver.TCPServer):
    allow_reuse_address = True

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)
    def do_GET(self):
        if self.path in ("/", "/index.html"):
            self.path = "/web/index.html"
        return super().do_GET()
    def log_message(self, format, *args):
        pass

if __name__ == "__main__":
    with ReusableTCPServer(("127.0.0.1", PORT), Handler) as httpd:
        print(f"Docling Inspector UI running at http://127.0.0.1:{PORT}")
        httpd.serve_forever()
