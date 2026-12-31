"""Machine-learning conversational core for the PurposeForgeAI prototype."""

from datetime import datetime
from typing import Callable, Optional

from .memory import ConversationMemory
from .ml_intent import build_intent_classifier


class PurposeForgeAI:
    """A small ML intent-classification assistant with per-session chat memory.

    A Naive Bayes model learns to classify message intent from labelled examples.
    A response registry maps predicted intents to handlers. Responses are still
    template-based; this is not a generative language model.
    """

    name = "PurposeForgeAI"
    version = "0.3.0"

    def __init__(self, memory: Optional[ConversationMemory] = None) -> None:
        self.memory = memory or ConversationMemory()
        self.intent_model = build_intent_classifier()
        self.response_handlers: dict[str, Callable[[str], str]] = {
            "": self._empty_response,
            "greeting": self._greeting_response,
            "help": self._help_response,
            "identity": self._identity_response,
            "datetime": self._datetime_response,
            "memory": self._memory_response,
            "fallback": self._fallback_response,
        }
        self.history_writers = {
            True: self._store_exchange,
            False: self._skip_exchange,
        }

    def detect_intent(self, text: str) -> str:
        return self.intent_model.predict(text)

    def reply(self, user_text: str) -> str:
        text = user_text.strip()
        intent = text and self.detect_intent(text)
        handler = self.response_handlers.get(intent, self._fallback_response)
        answer = handler(text)
        self.history_writers[bool(text)](text, answer)
        return answer

    def _store_exchange(self, text: str, answer: str) -> None:
        self.memory.add("user", text)
        self.memory.add("assistant", answer)

    def _skip_exchange(self, text: str, answer: str) -> None:
        return None

    def _empty_response(self, text: str) -> str:
        return "Please type a message so I can respond."

    def _greeting_response(self, text: str) -> str:
        return "Hello! I'm PurposeForgeAI, a machine-learning conversational prototype."

    def _help_response(self, text: str) -> str:
        return (
            "I can greet you, explain what this prototype is, show the current "
            "date and time, and refer to recent messages in this chat. "
            "I use a small Naive Bayes machine-learning model to classify intent."
        )

    def _identity_response(self, text: str) -> str:
        return (
            "I'm PurposeForgeAI version 0.3.0, a Python chat prototype using "
            "a trained Naive Bayes intent classifier and session memory."
        )

    def _datetime_response(self, text: str) -> str:
        current_time = datetime.now().astimezone().isoformat(timespec="seconds")
        return "The local system date and time is " + current_time + "."

    def _memory_response(self, text: str) -> str:
        previous = [
            message["content"]
            for message in filter(
                lambda message: message["role"] == "user",
                self.memory.history(),
            )
        ]
        recent_messages = " | ".join(previous[-3:])
        responses = {
            True: "Earlier in this session, you said: " + recent_messages,
            False: "I only have this message in the current session so far.",
        }
        return responses[bool(recent_messages)]

    def _fallback_response(self, text: str) -> str:
        return (
            "I haven't learned how to answer that yet. I can classify a few "
            "common intents, but I don't generate open-ended answers."
        )
