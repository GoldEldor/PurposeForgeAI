"""Deterministic conversational core for the PurposeForgeAI prototype."""

from datetime import datetime
from typing import Optional

from .memory import ConversationMemory


class PurposeForgeAI:
    """A small rule-based assistant prototype with per-instance chat memory.

    This class is intentionally transparent: it routes a few common intents and
    uses a fallback response for everything else. It is not an LLM.
    """

    name = "PurposeForgeAI"
    version = "0.1.0"

    def __init__(self, memory: Optional[ConversationMemory] = None) -> None:
        self.memory = memory or ConversationMemory()

    @staticmethod
    def detect_intent(text: str) -> str:
        cleaned = " ".join(text.lower().strip().split())
        if not cleaned:
            return "empty"
        if any(word in cleaned.split() for word in ("hello", "hi", "hey")):
            return "greeting"
        if cleaned in {"help", "/help", "what can you do?"}:
            return "help"
        if "your name" in cleaned or "who are you" in cleaned:
            return "identity"
        if "time" in cleaned or "date" in cleaned:
            return "datetime"
        if "remember" in cleaned or "what did i say" in cleaned:
            return "memory"
        return "fallback"

    def reply(self, user_text: str) -> str:
        text = user_text.strip()
        if not text:
            return "Please type a message so I can respond."

        intent = self.detect_intent(text)
        if intent == "greeting":
            answer = "Hello! I'm PurposeForgeAI, a small conversational prototype."
        elif intent == "help":
            answer = (
                "I can greet you, explain what this prototype is, show the current "
                "date and time, and refer to recent messages in this chat. "
                "I use simple rules rather than a trained language model."
            )
        elif intent == "identity":
            answer = (
                "I'm PurposeForgeAI version 0.1.0, an experimental Python "
                "chat prototype with simple intent handling and session memory."
            )
        elif intent == "datetime":
            answer = "The local system date and time is " + datetime.now().astimezone().isoformat(timespec="seconds") + "."
        elif intent == "memory":
            previous = [m["content"] for m in self.memory.history() if m["role"] == "user"]
            if len(previous) == 0:
                answer = "I only have this message in the current session so far."
            else:
                answer = "Earlier in this session, you said: " + " | ".join(previous[:-1][-3:])
        else:
            answer = (
                "I don't have a reliable rule for that yet. I can still keep the "
                "message in this session, but I won't pretend to know an answer."
            )

        self.memory.add("user", text)
        self.memory.add("assistant", answer)
        return answer
