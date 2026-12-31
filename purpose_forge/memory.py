"""Small in-memory conversation history with a configurable limit."""

from collections import deque
from dataclasses import dataclass
from typing import Deque, Dict, List


@dataclass(frozen=True)
class Message:
    role: str
    content: str


class ConversationMemory:
    """Stores recent messages for one chat session; nothing is written to disk."""

    def __init__(self, max_messages: int = 20) -> None:
        if max_messages < 1:
            raise ValueError("max_messages must be at least 1")
        self._messages: Deque[Message] = deque(maxlen=max_messages)

    def add(self, role: str, content: str) -> None:
        if role not in {"user", "assistant"}:
            raise ValueError("role must be 'user' or 'assistant'")
        self._messages.append(Message(role=role, content=content.strip()))

    def history(self) -> List[Dict[str, str]]:
        return [{"role": item.role, "content": item.content} for item in self._messages]

    def clear(self) -> None:
        self._messages.clear()

    def __len__(self) -> int:
        return len(self._messages)
