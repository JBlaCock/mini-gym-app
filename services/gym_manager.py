"""Gym manager."""

import logging

from models.client import Client
from models.session import Session
from models.trainer import Trainer

from services.exceptions import (
    ClientNotFoundError,
    SessionNotFoundError,
    TrainerNotFoundError,
    ClientAlreadyAssignedError,
    SessionAlreadyAssignedError,
    ClientAlreadyExistsError,
    SessionAlreadyExistsError,
    TrainerAlreadyExistsError,
)

logger = logging.getLogger(__name__)


class GymManager:
    """Manage clients and sessions."""

    def __init__(self) -> None:
        """Initialize manager."""
        self.clients: list[Client] = []
        self.sessions: list[Session] = []
        self.trainers: list[Trainer] = []

    def add_client(self, client: Client) -> None:
        """Add a client."""

        if any(
            existing_client.client_id == client.client_id
            for existing_client in self.clients
        ):
            logger.warning(f"Client with ID {client.client_id} already exists.")
            raise ClientAlreadyExistsError("Client already exists.")

        self.clients.append(client)
        logger.info(f"Added client with ID {client.client_id}.")

    def add_session(self, session: Session) -> None:
        """Add a session."""

        if any(
            existing_session.session_id == session.session_id
            for existing_session in self.sessions
        ):
            logger.warning(f"Session with ID {session.session_id} already exists.")
            raise SessionAlreadyExistsError("Session already exists.")

        self.sessions.append(session)
        logger.info(f"Added session with ID {session.session_id}.")

    def find_client(self, client_id: int) -> Client:
        """Find client by ID."""
        client = next(
            (client for client in self.clients if client.client_id == client_id),
            None,
        )

        if client is None:
            logger.warning(f"Client with ID {client_id} was not found.")
            raise ClientNotFoundError("Client not found.")

        return client

    def find_session(self, session_id: int) -> Session:
        """Find session by ID."""
        session = next(
            (session for session in self.sessions if session.session_id == session_id),
            None,
        )

        if session is None:
            logger.warning(f"Session with ID {session_id} was not found.")
            raise SessionNotFoundError("Session not found.")

        return session

    def assign_session_to_client(self, client_id: int, session_id: int) -> None:
        """Assign a session to a client."""

        client = self.find_client(client_id)
        session = self.find_session(session_id)

        if session in client.sessions:
            logger.warning(
                f"Session {session_id} already assigned to client {client_id}."
            )
            raise SessionAlreadyAssignedError("Session already assigned to client.")

        client.add_session(session)
        logger.info(f"Assigned session {session_id} to client {client_id}.")

    def add_trainer(self, trainer: Trainer) -> None:
        """Add a trainer."""

        if any(
            existing_trainer.trainer_id == trainer.trainer_id
            for existing_trainer in self.trainers
        ):
            logger.warning(f"Trainer with ID {trainer.trainer_id} already exists.")
            raise TrainerAlreadyExistsError("Trainer already exists.")

        self.trainers.append(trainer)
        logger.info(f"Added trainer with ID {trainer.trainer_id}.")

    def find_trainer(self, trainer_id: int) -> Trainer:
        """Find trainer by ID."""

        trainer = next(
            (trainer for trainer in self.trainers if trainer.trainer_id == trainer_id),
            None,
        )

        if trainer is None:
            logger.warning(f"Trainer with ID {trainer_id} was not found.")
            raise TrainerNotFoundError("Trainer not found.")

        return trainer

    def completed_session_count(self) -> int:
        """Return the amount of completed sessions."""

        completed_sessions = [session for session in self.sessions if session.completed]

        return len(completed_sessions)

    def client_count(self) -> int:
        """Return the number of clients in the system."""

        return len(self.clients)

    def assign_client_to_trainer(self, client_id: int, trainer_id: int) -> None:
        """Assign a client to a trainer."""

        client = self.find_client(client_id)
        trainer = self.find_trainer(trainer_id)

        if client.trainer is not None:
            logger.warning(f"Client {client_id} is already assigned to a trainer.")
            raise ClientAlreadyAssignedError("Client already assigned to a trainer.")

        trainer.add_client(client)
        logger.info(f"Assigned client {client_id} to trainer {trainer_id}.")
