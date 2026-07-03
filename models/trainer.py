"""Trainer model."""


class Trainer:
    """Represent a trainer."""

    def __init__(self, trainer_id, name):
        """Initialize a trainer."""
        self.trainer_id = trainer_id
        self.name = name
        self.clients = []

    def add_client(self, client):
        """Add a client."""
        client.trainer = self
        self.clients.append(client)

    def summary(self):
        """Return trainer summary."""
        return f"{self.trainer_id} | {self.name}"

    def to_dict(self):
        """Transform a Trainer instance into a dictionary."""

        return {
            "trainer_id": self.trainer_id,
            "name": self.name,
            "clients": [client.client_id for client in self.clients],
        }

    @staticmethod
    def from_dict(trainer_data):
        """Convert a dictionary into a Trainer instance."""

        trainer = Trainer(trainer_data["trainer_id"], trainer_data["name"])

        trainer.clients = trainer_data["clients"]

        return trainer
