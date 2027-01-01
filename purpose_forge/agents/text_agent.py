"""Text agent built on the existing PurposeForgeAI conversation core."""

from typing import Optional

from ..core import PurposeForgeAI
from ..memory import ConversationMemory


class TextAgent:
    """Handle text conversations using the existing, transparent rule engine.

    This agent deliberately does not claim to be a trained language model.
    A future language-model provider can be added behind this interface.
    """

    def __init__(
        self,
        assistant: Optional[PurposeForgeAI] = None,
        memory: Optional[ConversationMemory] = None,
    ) -> None:
        if assistant is not None and memory is not None:
            raise ValueError("Pass either assistant or memory, not both.")
        self.assistant = assistant or PurposeForgeAI(memory=memory)

    def respond(self, message: str) -> str:
        """Return a text response and retain it in the assistant's session memory."""
        if not isinstance(message, str):
            raise TypeError("message must be a string")
        return self.assistant.reply(message)
