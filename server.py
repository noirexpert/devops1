
from http.server import HTTPServer, BaseHTTPRequestHandler
import json
from datetime import datetime


class MyHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path == "/":
            response = {
                "message": "Hello from Python Server!",
                "status": "online",
                "time": datetime.now().isoformat()
            }

        elif self.path == "/health":
            response = {
                "status": "healthy"
            }

        else:
            self.send_error(404, "Not Found")
            return

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()

        self.wfile.write(
            json.dumps(response).encode("utf-8")
        )


server = HTTPServer(("0.0.0.0", 8000), MyHandler)

print("Server running on port 8000...")

try:
    server.serve_forever()
except KeyboardInterrupt:
    print("\nServer stopped.")
    server.server_close()
