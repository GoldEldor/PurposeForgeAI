"""Railway-ready WSGI web app for PurposeForgeAI.

Run with: python web_app.py
The app uses only the Python standard library.
"""
import json
import mimetypes
import os
from pathlib import Path
from urllib.parse import unquote
from wsgiref.simple_server import make_server

from purpose_forge.agents import FileMakingAgent, TextAgent

ROOT = Path(__file__).resolve().parent
WEB_DIR = ROOT / "web"
WORKSPACE = Path(os.environ.get("PURPOSEFORGE_WORKSPACE", "/tmp/purposeforge-workspace"))
text_agent = TextAgent()
file_agent = FileMakingAgent(WORKSPACE)
MAX_BODY = 128 * 1024


def _response(start_response, status, body, content_type="application/json; charset=utf-8"):
    data = body.encode("utf-8") if isinstance(body, str) else body
    start_response(status, [("Content-Type", content_type), ("Content-Length", str(len(data))), ("X-Content-Type-Options", "nosniff")])
    return [data]


def _json(start_response, status, payload):
    return _response(start_response, status, json.dumps(payload), "application/json; charset=utf-8")


def application(environ, start_response):
    method = environ.get("REQUEST_METHOD", "GET").upper()
    path = unquote(environ.get("PATH_INFO", "/"))

    if method == "GET" and path in {"/", "/index.html"}:
        page = (WEB_DIR / "index.html").read_text(encoding="utf-8")
        return _response(start_response, "200 OK", page, "text/html; charset=utf-8")

    if method == "GET" and path.startswith("/api/files/"):
        name = path.removeprefix("/api/files/")
        try:
            target = (WORKSPACE / name).resolve()
            if not target.is_relative_to(WORKSPACE) or not target.is_file():
                raise FileNotFoundError
            data = target.read_bytes()
        except (OSError, ValueError):
            return _json(start_response, "404 Not Found", {"error": "File not found."})
        content_type = mimetypes.guess_type(target.name)[0] or "text/plain"
        start_response("200 OK", [("Content-Type", content_type), ("Content-Length", str(len(data))), ("Content-Disposition", f'attachment; filename="{target.name}"'), ("X-Content-Type-Options", "nosniff")])
        return [data]

    if method == "POST" and path in {"/api/chat", "/api/files"}:
        try:
            length = int(environ.get("CONTENT_LENGTH") or "0")
            if length < 0 or length > MAX_BODY:
                return _json(start_response, "413 Payload Too Large", {"error": "Request is too large."})
            raw = environ["wsgi.input"].read(length)
            payload = json.loads(raw.decode("utf-8"))
            if not isinstance(payload, dict):
                raise ValueError("Request must be a JSON object.")
        except (ValueError, UnicodeDecodeError, json.JSONDecodeError):
            return _json(start_response, "400 Bad Request", {"error": "Please send valid JSON."})

        if path == "/api/chat":
            message = payload.get("message")
            if not isinstance(message, str) or not message.strip():
                return _json(start_response, "400 Bad Request", {"error": "Enter a message first."})
            return _json(start_response, "200 OK", {"reply": text_agent.respond(message)})

        filename, content = payload.get("filename"), payload.get("content")
        if not isinstance(filename, str) or not isinstance(content, str):
            return _json(start_response, "400 Bad Request", {"error": "A filename and text content are required."})
        if Path(filename).suffix.lower() not in {".txt", ".md", ".py"}:
            return _json(start_response, "400 Bad Request", {"error": "Supported formats: .txt, .md, and .py."})
        try:
            created = file_agent.create_file(filename, content)
        except FileExistsError:
            return _json(start_response, "409 Conflict", {"error": "That file already exists. Choose another name."})
        except (ValueError, OSError) as exc:
            return _json(start_response, "400 Bad Request", {"error": str(exc)})
        return _json(start_response, "201 Created", {"filename": created.name, "download_url": "/api/files/" + created.name})

    return _json(start_response, "404 Not Found", {"error": "Not found."})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8080"))
    with make_server("0.0.0.0", port, application) as server:
        print(f"PurposeForgeAI web app listening on port {port}")
        server.serve_forever()
