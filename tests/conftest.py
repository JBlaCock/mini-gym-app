"""This module defines fixtures for testing the GymManager class."""

import pytest
from models.client import Client
from models.session import Session
from models.trainer import Trainer

from services.gym_manager import GymManager


@pytest.fixture
def make_client():
    """Return a factory fixture for creating multiple Client instances."""

    def _create_client(client_id: int, name: str):
        return Client(client_id, name)

    return _create_client


@pytest.fixture
def make_session():
    """Return a factory fixture for creating multiple Session instances."""

    def _create_session(session_id: int, title: str, completed=False):
        return Session(session_id, title, completed)

    return _create_session


@pytest.fixture
def make_trainer():
    """Return a factory fixture for creating multiple Trainer instances."""

    def _create_trainer(trainer_id: int, name: str):
        return Trainer(trainer_id, name)

    return _create_trainer


@pytest.fixture
def manager():
    """Return unpopulated GymManager instance for testing."""

    return GymManager()


@pytest.fixture
def populated_manager(make_client, make_session, make_trainer):
    """Return a populated GymManager instance for testing."""

    manager = GymManager()

    manager.add_client(make_client(1, "John"))
    manager.add_client(make_client(2, "Sarah"))
    manager.add_client(make_client(3, "Mike"))

    manager.add_session(make_session(1, "Legs"))
    manager.add_session(make_session(2, "Push"))
    manager.add_session(make_session(3, "Pull"))

    manager.assign_session_to_client(1, 1)
    manager.assign_session_to_client(2, 2)
    manager.assign_session_to_client(3, 3)

    manager.add_trainer(make_trainer(1, "Coach JB"))
    manager.add_trainer(make_trainer(2, "Coach Eva"))
    manager.add_trainer(make_trainer(3, "Coach Marcia"))

    return manager
