Warning: fs was declared with const; use let for reassignable variables.
﻿from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

HOST = "127.0.0.1"
PORT = 8000
WEB_ROOT = Path(__file__).resolve().parent

class WebHandler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(WEB_ROOT), **kwargs)

    def log_message(self, format, *args):
        print(f"[{self.log_date_time_string()}] {self.address_string()} - {format % args}")

if __name__ == "__main__":
    server = ThreadingHTTPServer((HOST, PORT), WebHandler)
    print(f"Serving {WEB_ROOT} at http://{HOST}:{PORT}/ (press Ctrl+C to stop)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping webserver...")
    finally:
        server.server_close()
