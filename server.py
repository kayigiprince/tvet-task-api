from http.server import BaseHTTPRequestHandler, HTTPServer
import json

tasks = [
    {"id": 1, "subject": "GENAM501 - Calculus & Probability", "status": "Completed"},
    {"id": 2, "subject": "GENGP501 - Dynamics & Waves", "status": "In Progress"},
    {"id": 3, "subject": "Duolingo English Mock Test", "status": "Pending"},
]

class TaskAPIHandler(BaseHTTPRequestHandler):
    def _send_json(self, data, status=200):
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode("utf-8"))

    def do_GET(self):
        if self.path == "/api/tasks":
            self._send_json({"count": len(tasks), "tasks": tasks})
        else:
            self._send_json({"error": "Endpoint not found"}, 404)

    def do_POST(self):
        if self.path == "/api/tasks":
            length = int(self.headers.get("Content-Length", 0))
            body = json.loads(self.rfile.read(length))
            new_task = {
                "id": len(tasks) + 1,
                "subject": body.get("subject", "Untitled Task"),
                "status": "Pending",
            }
            tasks.append(new_task)
            self._send_json(new_task, 201)

if __name__ == "__main__":
    server = HTTPServer(("localhost", 8000), TaskAPIHandler)
    print("TVET Study Tracker REST API running on http://localhost:8000/api/tasks")
    server.serve_forever()
