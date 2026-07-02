"""This module defines tests for the GymManager class."""

import pytest

from services.exceptions import (
    ClientNotFoundError,
    SessionNotFoundError,
    TrainerNotFoundError,
)


@pytest.mark.parametrize(
    "client_id, expected_value",
    [
        (1, "John"),
        (2, "Sarah"),
        (3, "Mike"),
    ],
)
def test_find_client_returns_correct_client(
    populated_manager, client_id, expected_value
):
    """Verify that find_client() returns the correct client."""

    # Act
    client = populated_manager.find_client(client_id)
    result = client.name

    # Assert
    assert client is not None
    assert result == expected_value


@pytest.mark.parametrize(
    "session_id, expected_value",
    [
        (1, "Legs"),
        (2, "Push"),
        (3, "Pull"),
    ],
)
def test_find_session_returns_correct_session(
    populated_manager, session_id, expected_value
):
    """Verify that find_session() returns the correct session."""

    # Act
    session = populated_manager.find_session(session_id)
    result = session.title

    # Assert
    assert session is not None
    assert result == expected_value


@pytest.mark.parametrize(
    "client_id",
    [99, 100, 999],
)
def test_find_client_raises_exception_for_missing_client(populated_manager, client_id):
    """Verify that find_client() raises ClientNotFoundError if client does not exist."""

    # Act / Assert
    with pytest.raises(ClientNotFoundError, match="Client not found."):
        populated_manager.find_client(client_id)


@pytest.mark.parametrize("session_id", [99, 100, 999])
def test_find_session_raises_exception_for_missing_session(
    populated_manager, session_id
):
    """Verify that find_session() raises SessionNotFoundError if session does not exist."""

    # Act / Assert
    with pytest.raises(SessionNotFoundError, match="Session not found."):
        populated_manager.find_session(session_id)


@pytest.mark.parametrize(
    "trainer_id, expected_value",
    [
        (1, "Coach JB"),
        (2, "Coach Eva"),
        (3, "Coach Marcia"),
    ],
)
def test_find_trainer_returns_correct_trainer(
    populated_manager, trainer_id, expected_value
):
    """Verify the find_trainer() returns the correct Trainer instance."""

    # Act
    trainer = populated_manager.find_trainer(trainer_id)
    result = trainer.name

    # Assert
    assert trainer is not None
    assert result == expected_value


@pytest.mark.parametrize(
    "trainer_id",
    [99, 100, 999],
)
def test_find_trainer_raises_exception_for_missing_trainer(
    populated_manager, trainer_id
):
    """Verify that find_trainer() raises TrainerNotFoundError if trainer does not exist."""

    # Act / Assert
    with pytest.raises(TrainerNotFoundError, match="Trainer not found."):
        populated_manager.find_trainer(trainer_id)


def test_completed_session_count_returns_correct_count(populated_manager):
    """Verify that completed_session_count() returns the correct count for sessions."""

    # Arrange
    leg_session = populated_manager.find_session(1)
    push_session = populated_manager.find_session(2)
    expected_completed_session_count = 2

    # Act
    leg_session.complete()
    push_session.complete()
    completed_session_count = populated_manager.completed_session_count()

    # Assert
    assert completed_session_count == expected_completed_session_count


def test_client_count_returns_correct_count(populated_manager):
    """Verify that client_count() returns the correct count for clients."""

    # Arrange
    expected_value = 3

    # Act
    client_count = populated_manager.client_count()

    # Assert
    assert client_count == expected_value


def test_completed_session_count_increases_after_assignment(
    manager, make_session, make_client
):
    """Verify that completed_session_count() increases after a session is assigned then marked complete."""

    # Arrange
    manager.add_session(make_session(1, "Cardio"))

    manager.add_client(make_client(1, "John"))
    expected_count_before = 0
    expected_count_after = 1

    # Act
    manager.assign_session(1, 1)
    session = manager.find_session(1)
    completed_session_count_before = manager.completed_session_count()
    session.complete()
    completed_session_count_after = manager.completed_session_count()

    # Assert
    assert completed_session_count_before == expected_count_before
    assert completed_session_count_after == expected_count_after
