import os
from http.server import BaseHTTPRequestHandler, HTTPServer
import redis

class H(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            r = redis.Redis(host=os.environ["REDIS_HOST"],
                            port=6379, socket_connect_timeout=3)
            info = r.info()
            msg = "db ok: redis " + info.get("redis_version", "?")
        except Exception as e:
            msg = "db error: " + str(e)
        b = (msg + "\n").encode()
        self.send_response(200)
        self.send_header("Content-Length", str(len(b)))
        self.end_headers()
        self.wfile.write(b)

HTTPServer(("0.0.0.0", 8000), H).serve_forever()