"""This module defines tests for JSON persistence."""

from models.session import Session
from services.storage import save_gym, load_gym, manager_to_dict
from services.gym_manager import GymManager


def test_save_and_load_gym_restores_data(populated_manager, tmp_path):
    """Verify that saved gym data can be reloaded correctly."""

    # Arrange
    test_path = tmp_path / "gym.json"

    expected_client_count = 3
    expected_session_count = 3
    expected_trainer_count = 3

    expected_loaded_session_title = "Legs"

    # Act
    save_gym(populated_manager, test_path)
    loaded_manager = load_gym(test_path)

    client_count = len(loaded_manager.clients)
    session_count = len(loaded_manager.sessions)
    trainer_count = len(loaded_manager.trainers)

    loaded_client = loaded_manager.clients[0]
    loaded_session = loaded_client.sessions[0]

    # Assert
    assert client_count == expected_client_count
    assert session_count == expected_session_count
    assert isinstance(loaded_session, Session)
    assert loaded_session.title == expected_loaded_session_title
    assert trainer_count == expected_trainer_count


def test_load_gym_missing_file_returns_empty_manager(tmp_path):
    """Verify that load_gym() returns an empty GymManager when the file is missing."""

    # Arrange
    missing_path = tmp_path / "missing_gym.json"
    expected_client_count = 0
    expected_session_count = 0
    expected_trainer_count = 0

    # Act
    empty_manager = load_gym(missing_path)

    client_count = len(empty_manager.clients)
    session_count = len(empty_manager.sessions)
    trainer_count = len(empty_manager.trainers)

    # Assert
    assert client_count == expected_client_count
    assert session_count == expected_session_count
    assert trainer_count == expected_trainer_count


def test_manager_to_dict_returns_dict_correctly(populated_manager):
    """Verify that manager_to_dict() returns the full dictionary correctly."""

    # Arrange
    expected_value = {
        "clients": [client.to_dict() for client in populated_manager.clients],
        "sessions": [session.to_dict() for session in populated_manager.sessions],
        "trainers": [trainer.to_dict() for trainer in populated_manager.trainers],
    }

    # Act
    result = manager_to_dict(populated_manager)

    # Assert
    assert result == expected_value


def test_save_gym_creates_missing_parent_directories(populated_manager, tmp_path):
    """Verify that save_gym() creates missing parent directories."""

    # Arrange
    test_path = tmp_path / "exports" / "backups" / "gym.json"

    expected_client_count = 3
    expected_session_count = 3
    expected_trainer_count = 3

    expected_loaded_session_title = "Legs"

    # Act
    save_gym(populated_manager, test_path)
    loaded_manager = load_gym(test_path)

    client_count = len(loaded_manager.clients)
    session_count = len(loaded_manager.sessions)
    trainer_count = len(loaded_manager.trainers)

    loaded_client = loaded_manager.clients[0]
    loaded_session = loaded_client.sessions[0]

    # Assert
    assert test_path.exists()
    assert client_count == expected_client_count
    assert session_count == expected_session_count
    assert isinstance(loaded_session, Session)
    assert loaded_session.title == expected_loaded_session_title
    assert trainer_count == expected_trainer_count


def test_save_and_load_gym_restores_assigned_client(
    manager, make_client, make_trainer, tmp_path
):
    """Verify that save_gym() and load_gym() restores assigned client correctly."""

    # Arrange
    manager.add_client(make_client(1, "John"))
    manager.add_trainer(make_trainer(1, "Coach JB"))
    expected_client_name = "John"
    expected_coach_name = "Coach JB"

    test_path = tmp_path / "gym.json"

    # Act
    manager.assign_client_to_trainer(1, 1)
    save_gym(manager, test_path)
    loaded_manager = load_gym(test_path)
    loaded_client = loaded_manager.trainers[0].clients[0]
    client = loaded_manager.find_client(1)
    trainer = loaded_manager.find_trainer(1)

    # Assert
    assert loaded_client.name == expected_client_name
    assert loaded_client.trainer.name == expected_coach_name
    assert client.trainer is trainer
    assert trainer.clients[0] is client


def test_load_gym_returns_empty_manager_for_invalid_json(tmp_path):
    """Verify that load_gym() returns an empty GymManager instance for invalid JSON file."""

    # Arrange
    invalid_json_file = tmp_path / "broken_gym.json"
    invalid_json_file.write_text("{ this is not valid json : [ }")

    # Act
    manager = load_gym(invalid_json_file)

    # Assert
    assert isinstance(manager, GymManager)
    assert manager.clients == []
    assert manager.sessions == []
    assert manager.trainers == []
