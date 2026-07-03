"""Client model."""


class Client:
    """Represent a gym client."""

    def __init__(self, client_id, name, trainer=None):
        """Initialize a client."""
        self.client_id = client_id
        self.name = name
        self.trainer = trainer
        self.sessions = []

    def add_session(self, session):
        """Add a session."""
        self.sessions.append(session)

    def session_count(self):
        """Return the number of sessions."""
        return len(self.sessions)

    def to_dict(self):
        """Transform a Client instance into a dictionary."""
        return {
            "client_id": self.client_id,
            "name": self.name,
            "trainer_id": self.trainer.trainer_id if self.trainer else None,
            "sessions": [session.session_id for session in self.sessions],
        }

    # from_dict()
    @staticmethod
    def from_dict(client_data):
        """Transfrom a client dictionary into a Client instance."""

        client = Client(
            client_data["client_id"],
            client_data["name"],
        )

        client.trainer = client_data["trainer_id"]
        client.sessions = client_data["sessions"]

        return client
