"""Tests for the PurposeForgeAI prototype."""

import unittest

from purpose_forge import ConversationMemory, PurposeForgeAI


class MemoryTests(unittest.TestCase):
    def test_history_is_bounded(self):
        memory = ConversationMemory(max_messages=2)
        memory.add("user", "one")
        memory.add("assistant", "two")
        memory.add("user", "three")
        self.assertEqual([m["content"] for m in memory.history()], ["two", "three"])

    def test_rejects_invalid_role(self):
        memory = ConversationMemory()
        with self.assertRaises(ValueError):
            memory.add("system", "not allowed")


class CoreTests(unittest.TestCase):
    def setUp(self):
        self.ai = PurposeForgeAI()

    def test_greeting(self):
        self.assertIn("Hello", self.ai.reply("hello"))

    def test_help(self):
        self.assertIn("simple rules", self.ai.reply("/help"))

    def test_identity(self):
        self.assertIn("0.1.0", self.ai.reply("Who are you?"))

    def test_empty_input(self):
        self.assertIn("type a message", self.ai.reply("   "))

    def test_session_memory(self):
        self.ai.reply("My project is called Forge")
        answer = self.ai.reply("What did I say earlier?")
        self.assertIn("Forge", answer)

    def test_fallback_is_honest(self):
        answer = self.ai.reply("Explain an unknown complicated topic")
        self.assertIn("don't have a reliable rule", answer)


if __name__ == "__main__":
    unittest.main()
