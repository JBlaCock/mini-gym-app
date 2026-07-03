"""Session model."""

from __future__ import annotations

from typing import Any


class Session:
    """Represent a training session."""

    def __init__(self, session_id: int, title: str, completed: bool = False) -> None:
        """Initialize a session."""
        self.session_id: int = session_id
        self.title: str = title
        self.completed: bool = completed

    def complete(self) -> None:
        """Mark the session complete."""
        self.completed = True

    def to_dict(self) -> dict[str, Any]:
        """Transform a session object into a dictionary."""

        return {
            "session_id": self.session_id,
            "title": self.title,
            "completed": self.completed,
        }

    @staticmethod
    def from_dict(session_data: dict[str, Any]) -> Session:
        """Transfrom a session dictionary into a Session instance"""

        return Session(
            session_data["session_id"], session_data["title"], session_data["completed"]
        )
