"""Development-only health gateway. Based on UltimaPress by Mr Web:
https://github.com/mrwebtv/ultimapress
No website, customer, database or publishing access.
"""
import hmac
import json
import re
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
import argparse

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--token-file", required=True)
    args = parser.parse_args()
    token = Path(args.token_file).read_text().strip()
    if not re.fullmatch(r"[0-9a-f]{64}", token):
        raise SystemExit("Expected a 32-byte hex token")
    expected = ("Bearer " + token).encode("ascii")

    class Handler(BaseHTTPRequestHandler):
        def setup(self):
            super().setup()
            self.connection.settimeout(3)

        def log_message(self, *args):
            pass

        def reply(self, status, data):
            body = json.dumps(data).encode()
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Connection", "close")
            self.end_headers()
            self.wfile.write(body)
            self.close_connection = True

        def do_GET(self):
            if self.path != "/v1/health":
                return self.reply(404, {"error": "not_found"})
            headers = self.headers.get_all("Authorization") or []
            if len(headers) != 1 or not hmac.compare_digest(headers[0].encode("utf-8"), expected):
                return self.reply(401, {"error": "unauthorized"})
            return self.reply(200, {"service": "sv-engine-gateway", "version": 1,
                                    "mode": "development", "productionReady": False,
                                    "capabilities": ["health"]})

    HTTPServer(("127.0.0.1", 8787), Handler).serve_forever()

if __name__ == "__main__":
    main()
