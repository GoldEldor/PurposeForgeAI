"""Tests for the Railway WSGI application."""
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import web_app


class WebAppTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.workspace = Path(self.temp.name)
        self.agent = web_app.FileMakingAgent(self.workspace)
        self.text = web_app.TextAgent()
        self.client = web_app.application
        self.responses = []
        self.stack = patch.multiple(web_app, WORKSPACE=self.workspace, file_agent=self.agent, text_agent=self.text)
        self.stack.start()

    def tearDown(self):
        self.stack.stop()
        self.temp.cleanup()

    def request(self, method, path, payload=None):
        raw = json.dumps(payload or {}).encode()
        environ = {
            "REQUEST_METHOD": method,
            "PATH_INFO": path,
            "CONTENT_LENGTH": str(len(raw)),
            "wsgi.input": io.BytesIO(raw),
        }
        result = {}
        def start_response(status, headers):
            result["status"] = status
            result["headers"] = dict(headers)
        body = b"".join(self.client(environ, start_response))
        return result, body

    def test_homepage_serves_html(self):
        result, body = self.request("GET", "/")
        self.assertEqual(result["status"], "200 OK")
        self.assertIn(b"PurposeForgeAI", body)

    def test_chat_endpoint_returns_reply(self):
        result, body = self.request("POST", "/api/chat", {"message": "hello"})
        self.assertEqual(result["status"], "200 OK")
        self.assertIn("reply", json.loads(body))

    def test_file_endpoint_creates_downloadable_file(self):
        result, body = self.request("POST", "/api/files", {"filename": "hello.txt", "content": "hello"})
        self.assertEqual(result["status"], "201 Created")
        data = json.loads(body)
        self.assertEqual((self.workspace / "hello.txt").read_text(), "hello")
        download, contents = self.request("GET", data["download_url"])
        self.assertEqual(download["status"], "200 OK")
        self.assertEqual(contents, b"hello")

    def test_unsupported_extension_is_rejected(self):
        result, body = self.request("POST", "/api/files", {"filename": "bad.exe", "content": "no"})
        self.assertEqual(result["status"], "400 Bad Request")
        self.assertFalse((self.workspace / "bad.exe").exists())

    def test_existing_file_is_not_overwritten(self):
        (self.workspace / "keep.txt").write_text("original")
        result, _ = self.request("POST", "/api/files", {"filename": "keep.txt", "content": "changed"})
        self.assertEqual(result["status"], "409 Conflict")
        self.assertEqual((self.workspace / "keep.txt").read_text(), "original")


if __name__ == "__main__":
    unittest.main()
