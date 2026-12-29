"""Deliberately vulnerable practice app. Listens on 127.0.0.1 only."""
from html import escape
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlsplit, parse_qs

class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def do_GET(self):
        p = urlsplit(self.path)
        q = parse_qs(p.query).get("q", [""])[0]
        if p.path == "/search":
            body = f"<p>Results for {q}</p>"            # vulnerable on purpose
        elif p.path == "/safe":
            body = f"<p>Results for {escape(q)}</p>"    # the fix: output encoding
        else:
            body = '<form action="/search"><input name="q"></form><a href="/safe?q=a">safe</a>'
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(body.encode())

HTTPServer(("127.0.0.1", 8002), H).serve_forever()
