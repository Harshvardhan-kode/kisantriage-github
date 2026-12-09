"""Local demo API. Not a production server; no authentication or durable storage."""
import json, os, secrets, threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from engine import create_session

sessions = {}
lock = threading.RLock()
MAX_BODY = 8192

class Handler(BaseHTTPRequestHandler):
    def respond(self, status, data):
        raw = json.dumps(data).encode()
        self.send_response(status)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(raw)))
        self.send_header('Cache-Control', 'no-store')
        self.end_headers(); self.wfile.write(raw)

    def do_GET(self):
        if self.path == '/api/health': return self.respond(200, {'status': 'ok', 'mode': 'demo'})
        parts = self.path.strip('/').split('/')
        if len(parts) == 4 and parts[:2] == ['api', 'sessions'] and parts[3] == 'next':
            with lock:
                session = sessions.get(parts[2])
                if session: return self.respond(200, session.next_step())
            return self.respond(404, {'error': 'Session not found'})
        self.respond(404, {'error': 'Not found'})

    def do_POST(self):
        try:
            length = int(self.headers.get('Content-Length', '0'))
            if length < 1 or length > MAX_BODY: return self.respond(413, {'error': 'Invalid body size'})
            data = json.loads(self.rfile.read(length))
            if not isinstance(data, dict): raise ValueError('JSON object required')
            if self.path == '/api/sessions':
                session = create_session(data.get('lang', 'en'))
                session_id = secrets.token_urlsafe(24)
                with lock: sessions[session_id] = session
                return self.respond(201, {'session_id': session_id, 'next': session.next_step()})
            parts = self.path.strip('/').split('/')
            if len(parts) == 4 and parts[:2] == ['api', 'sessions'] and parts[3] == 'answer':
                with lock:
                    session = sessions.get(parts[2])
                    if not session: return self.respond(404, {'error': 'Session not found'})
                    return self.respond(200, session.answer(data))
            self.respond(404, {'error': 'Not found'})
        except (ValueError, TypeError, json.JSONDecodeError):
            self.respond(400, {'error': 'Invalid request for current state'})

    def log_message(self, format, *args):
        pass  # Avoid logging session tokens and request paths.

if __name__ == '__main__':
    ThreadingHTTPServer(('0.0.0.0', int(os.environ.get('PORT', '8001'))), Handler).serve_forever()

