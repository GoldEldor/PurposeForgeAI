"""Machine-learning conversational core for the PurposeForgeAI prototype."""

from datetime import datetime
from typing import Optional

from .memory import ConversationMemory
from .ml_intent import build_intent_classifier


class PurposeForgeAI:
    """A small ML intent-classification assistant with per-session chat memory.

    A Naive Bayes model learns to classify message intent from labelled examples.
    Responses are still template-based; this is not a generative language model.
    """

    name = "PurposeForgeAI"
    version = "0.2.0"

    def __init__(self, memory: Optional[ConversationMemory] = None) -> None:
        self.memory = memory or ConversationMemory()
        self.intent_model = build_intent_classifier()

    def detect_intent(self, text: str) -> str:
        return self.intent_model.predict(text)

    def reply(self, user_text: str) -> str:
        text = user_text.strip()
        if not text:
            return "Please type a message so I can respond."

        intent = self.detect_intent(text)
        if intent == "greeting":
            answer = "Hello! I'm PurposeForgeAI, a machine-learning conversational prototype."
        elif intent == "help":
            answer = (
                "I can greet you, explain what this prototype is, show the current "
                "date and time, and refer to recent messages in this chat. "
                "I use a small Naive Bayes machine-learning model to classify intent."
            )
        elif intent == "identity":
            answer = (
                "I'm PurposeForgeAI version 0.2.0, a Python chat prototype using "
                "a trained Naive Bayes intent classifier and session memory."
            )
        elif intent == "datetime":
            answer = "The local system date and time is " + datetime.now().astimezone().isoformat(timespec="seconds") + "."
        elif intent == "memory":
            previous = [m["content"] for m in self.memory.history() if m["role"] == "user"]
            if not previous:
                answer = "I only have this message in the current session so far."
            else:
                answer = "Earlier in this session, you said: " + " | ".join(previous[-3:])
        else:
            answer = (
                "I haven't learned how to answer that yet. I can classify a few "
                "common intents, but I don't generate open-ended answers."
            )

        self.memory.add("user", text)
        self.memory.add("assistant", answer)
        return answer
