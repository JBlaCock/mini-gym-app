"""Session model."""


class Session:
    """Represent a training session."""

    def __init__(self, session_id, title, completed=False):
        """Initialize a session."""
        self.session_id = session_id
        self.title = title
        self.completed = completed

    def complete(self):
        """Mark the session complete."""
        self.completed = True

    def to_dict(self):
        """Transform a session object into a dictionary."""

        return {
            "session_id": self.session_id,
            "title": self.title,
            "completed": self.completed,
        }

    @staticmethod
    def from_dict(session_data):
        """Transfrom a session dictionary into a Session instance"""

        return Session(
            session_data["session_id"], session_data["title"], session_data["completed"]
        )
