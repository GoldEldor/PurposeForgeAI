"""Tests for the PurposeForgeAI text agent."""

import unittest

from purpose_forge.agents import TextAgent


class TextAgentTests(unittest.TestCase):
    def test_greeting_uses_existing_core(self):
        self.assertIn("Hello", TextAgent().respond("hello"))

    def test_session_memory_is_preserved(self):
        agent = TextAgent()
        agent.respond("My project is called Forge")
        self.assertIn("Forge", agent.respond("What did I say earlier?"))

    def test_rejects_non_text_input(self):
        with self.assertRaises(TypeError):
            TextAgent().respond(None)


if __name__ == "__main__":
    unittest.main()
