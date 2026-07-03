"""Trainer model."""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from models.client import Client


class Trainer:
    """Represent a trainer."""

    def __init__(self, trainer_id: int, name: str) -> None:
        """Initialize a trainer."""
        self.trainer_id: int = trainer_id
        self.name: str = name
        self.clients: list[Client] = []

    def add_client(self, client: Client) -> None:
        """Add a client."""
        client.trainer = self
        self.clients.append(client)

    def summary(self) -> str:
        """Return trainer summary."""
        return f"{self.trainer_id} | {self.name}"

    def to_dict(self) -> dict[str, Any]:
        """Transform a Trainer instance into a dictionary."""

        return {
            "trainer_id": self.trainer_id,
            "name": self.name,
            "clients": [client.client_id for client in self.clients],
        }

    @staticmethod
    def from_dict(trainer_data: dict[str, Any]) -> Trainer:
        """Convert a dictionary into a Trainer instance."""

        trainer = Trainer(trainer_data["trainer_id"], trainer_data["name"])

        trainer.clients = trainer_data["clients"]

        return trainer
