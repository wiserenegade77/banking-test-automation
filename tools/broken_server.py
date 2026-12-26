import json
from http.server import BaseHTTPRequestHandler, HTTPServer


class Broken(BaseHTTPRequestHandler):
    def reply(self):
        size = int(self.headers.get("Content-Length") or 0)
        sent = self.rfile.read(size).decode()
        kind = self.headers.get("Content-Type", "no body")
        print(f"{self.command} {self.path} [{kind}] {sent}", flush=True)

        body = json.dumps({"error": "server is broken"}).encode()
        self.send_response(500)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    do_GET = do_POST = do_PUT = do_PATCH = do_DELETE = reply

    def log_message(self, *args):
        pass


print("Broken server running at http://127.0.0.1:8765 (Ctrl+C stops it)", flush=True)
HTTPServer(("127.0.0.1", 8765), Broken).serve_forever()
