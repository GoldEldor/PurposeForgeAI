"""Tests for the lightweight machine-learning intent classifier."""

import unittest

from purpose_forge.ml_intent import build_intent_classifier
from purpose_forge import PurposeForgeAI


class IntentModelTests(unittest.TestCase):
    def setUp(self):
        self.model = build_intent_classifier()

    def test_learns_greeting_paraphrase(self):
        self.assertEqual(self.model.predict("hey there"), "greeting")

    def test_learns_help_paraphrase(self):
        self.assertEqual(self.model.predict("please show your abilities"), "help")

    def test_learns_identity_paraphrase(self):
        self.assertEqual(self.model.predict("please introduce yourself"), "identity")

    def test_learns_datetime_paraphrase(self):
        self.assertEqual(self.model.predict("show me today's date"), "datetime")

    def test_learns_memory_paraphrase(self):
        self.assertEqual(self.model.predict("can you recall my last message"), "memory")

    def test_empty_text_falls_back(self):
        self.assertEqual(self.model.predict("   "), "fallback")


class CoreMLIntegrationTests(unittest.TestCase):
    def test_core_uses_learned_intent(self):
        assistant = PurposeForgeAI()
        self.assertEqual(assistant.detect_intent("hey there"), "greeting")
        self.assertIn("Hello", assistant.reply("hey there"))

    def test_unknown_request_does_not_claim_knowledge(self):
        assistant = PurposeForgeAI()
        answer = assistant.reply("explain quantum entanglement")
        self.assertIn("haven't learned", answer)


if __name__ == "__main__":
    unittest.main()
