"""This module structures persistence for the gym manager's clients, and sessions."""

import json
from pathlib import Path

from typing import Any

from services.gym_manager import GymManager
from models.client import Client
from models.session import Session
from models.trainer import Trainer


def manager_to_dict(manager: GymManager) -> dict[str, Any]:
    """Transform a GymManager instance into a dictionary."""

    return {
        "clients": [client.to_dict() for client in manager.clients],
        "sessions": [session.to_dict() for session in manager.sessions],
        "trainers": [trainer.to_dict() for trainer in manager.trainers],
    }


def save_gym(manager: GymManager, file_path: str | Path) -> None:
    """Save the gym manager's clients and sessions to a JSON file."""

    file_path = Path(file_path)
    file_path.parent.mkdir(parents=True, exist_ok=True)

    manager_data = manager_to_dict(manager)

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(manager_data, file, indent=4)


def load_gym(file_path: str | Path) -> GymManager:
    """Load gym data into memory."""

    file_path = Path(file_path)

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            gym_data = json.load(file)

            manager = GymManager()

            for session in gym_data["sessions"]:
                manager.add_session(Session.from_dict(session))

            for client in gym_data["clients"]:
                manager.add_client(Client.from_dict(client))

            for trainer in gym_data["trainers"]:
                manager.add_trainer(Trainer.from_dict(trainer))

            for client in manager.clients:
                restored_sessions: list[Session] = []

                for session_id in client.sessions:
                    session = manager.find_session(session_id)

                    if session is not None:
                        restored_sessions.append(session)

                client.sessions = restored_sessions

            for trainer in manager.trainers:
                restored_clients: list[Client] = []

                for client_id in trainer.clients:
                    client = manager.find_client(client_id)
                    restored_clients.append(client)
                    client.trainer = trainer

                trainer.clients = restored_clients

            return manager

    except (FileNotFoundError, json.decoder.JSONDecodeError):
        return GymManager()
