"""Tests for the safe file-making agent."""

import tempfile
import unittest
from pathlib import Path

from purpose_forge.agents import FileMakingAgent


class FileMakingAgentTests(unittest.TestCase):
    def test_creates_file_and_parent_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            agent = FileMakingAgent(directory)
            result = agent.create_file("notes/example.txt", "Hello")
            self.assertEqual(result.read_text(encoding="utf-8"), "Hello")

    def test_does_not_overwrite_by_default(self):
        with tempfile.TemporaryDirectory() as directory:
            agent = FileMakingAgent(directory)
            agent.create_file("notes.txt", "first")
            with self.assertRaises(FileExistsError):
                agent.create_file("notes.txt", "second")
            self.assertEqual(
                (Path(directory) / "notes.txt").read_text(encoding="utf-8"),
                "first",
            )

    def test_allows_explicit_overwrite(self):
        with tempfile.TemporaryDirectory() as directory:
            agent = FileMakingAgent(directory)
            agent.create_file("notes.txt", "first")
            agent.create_file("notes.txt", "second", overwrite=True)
            self.assertEqual(
                (Path(directory) / "notes.txt").read_text(encoding="utf-8"),
                "second",
            )

    def test_rejects_parent_traversal(self):
        with tempfile.TemporaryDirectory() as directory:
            agent = FileMakingAgent(directory)
            with self.assertRaises(ValueError):
                agent.create_file("../outside.txt", "blocked")

    def test_rejects_absolute_path(self):
        with tempfile.TemporaryDirectory() as directory:
            agent = FileMakingAgent(directory)
            with self.assertRaises(ValueError):
                agent.create_file(Path(directory) / "outside.txt", "blocked")


if __name__ == "__main__":
    unittest.main()
