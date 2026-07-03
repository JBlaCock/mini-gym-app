"""Client model."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from models.trainer import Trainer
    from models.session import Session


class Client:
    """Represent a gym client."""

    def __init__(
        self, client_id: int, name: str, trainer: Trainer | None = None
    ) -> None:
        """Initialize a client."""
        self.client_id: int = client_id
        self.name: str = name
        self.trainer: Trainer | None = trainer
        self.sessions: list[Session] = []

    def add_session(self, session: Session) -> None:
        """Add a session."""
        self.sessions.append(session)

    def session_count(self) -> int:
        """Return the number of sessions."""
        return len(self.sessions)

    def to_dict(self) -> dict[str, Any]:
        """Transform a Client instance into a dictionary."""
        return {
            "client_id": self.client_id,
            "name": self.name,
            "trainer_id": self.trainer.trainer_id if self.trainer else None,
            "sessions": [session.session_id for session in self.sessions],
        }

    # from_dict()
    @staticmethod
    def from_dict(client_data: dict[str, Any]) -> Client:
        """Transfrom a client dictionary into a Client instance."""

        client = Client(
            client_data["client_id"],
            client_data["name"],
        )

        client.trainer = client_data["trainer_id"]
        client.sessions = client_data["sessions"]

        return client
