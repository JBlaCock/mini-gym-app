"""This module defines tests for the GymManager class."""

import pytest
import logging

from services.exceptions import (
    ClientNotFoundError,
    SessionNotFoundError,
    TrainerNotFoundError,
    ClientAlreadyAssignedError,
    SessionAlreadyAssignedError,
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
    manager.assign_session_to_client(1, 1)
    session = manager.find_session(1)
    completed_session_count_before = manager.completed_session_count()
    session.complete()
    completed_session_count_after = manager.completed_session_count()

    # Assert
    assert completed_session_count_before == expected_count_before
    assert completed_session_count_after == expected_count_after


def test_assign_session_to_client_adds_session_to_client_record(
    manager, make_client, make_session
):
    """Verify that assign_session_to_client() correctly adds a Session instance to the client's session record."""

    # Arrange
    manager.add_client(make_client(1, "John"))
    manager.add_session(make_session(1, "Legs"))
    expected_value = "Legs"

    # Act
    manager.assign_session_to_client(1, 1)
    client = manager.find_client(1)
    client_session = client.sessions[0]
    result = client_session.title

    # Assert
    assert len(client.sessions) == 1
    assert result == expected_value


@pytest.mark.parametrize(
    "client_id, session_id",
    [
        (99, 1),
        (500, 2),
        (999, 3),
    ],
)
def test_assign_session_to_client_propagates_client_not_found_error(
    populated_manager, client_id, session_id
):
    """Verify that assign_session_to_client() propagates ClientNotFoundError if client cannot be found."""

    # Act / Assert
    with pytest.raises(ClientNotFoundError, match="Client not found."):
        populated_manager.assign_session_to_client(client_id, session_id)


@pytest.mark.parametrize(
    "client_id, session_id",
    [
        (1, 99),
        (2, 500),
        (3, 999),
    ],
)
def test_assign_session_to_client_propagates_session_not_found_error(
    populated_manager, client_id, session_id
):
    """Verify that assign_session_to_client() propagates SessionNotFoundError if session cannot be found."""

    # Act / Assert
    with pytest.raises(SessionNotFoundError, match="Session not found."):
        populated_manager.assign_session_to_client(client_id, session_id)


def test_assign_client_to_trainer_adds_client_to_trainer(populated_manager):
    """Verify that assign_client_to_trainer() adds client to trainer's clients record."""

    # Arrange
    expected_value = "John"

    # Act
    populated_manager.assign_client_to_trainer(1, 1)
    trainer = populated_manager.find_trainer(1)
    client = trainer.clients[0]
    client_name = client.name

    # Assert
    assert len(trainer.clients) == 1
    assert client_name == expected_value
    assert client.trainer is trainer


def test_assign_client_to_trainer_propagates_exception_for_missing_client(
    populated_manager,
):
    """Verify that assign_client_to_trainer() propagates ClientNotFoundError if client cannot be found."""

    # Act / Assert
    with pytest.raises(ClientNotFoundError):
        populated_manager.assign_client_to_trainer(99, 1)


def test_assign_client_to_trainer_propagates_exception_for_missing_trainer(
    populated_manager,
):
    """Verify that assign_client_to_trainer() propagates TrainerNotFoundError if trainer cannot be found."""

    # Act / Assert
    with pytest.raises(TrainerNotFoundError):
        populated_manager.assign_client_to_trainer(1, 99)


def test_assign_client_to_trainer_logs_info(caplog, populated_manager):
    """Verify that assign_client_to_trainer() writes an INFO log."""

    # Arrange
    caplog.set_level(logging.INFO)
    client_id = 1
    trainer_id = 1
    expected_value = f"Assigned client {client_id} to trainer {trainer_id}."

    # Act
    populated_manager.assign_client_to_trainer(client_id, trainer_id)

    # Assert
    assert expected_value in caplog.text


def test_find_trainer_logs_warning_for_missing_trainer(caplog, populated_manager):
    """Verify that find_trainer() writes a WARNING log if trainer cannot be found."""

    # Arrange
    caplog.set_level(logging.WARNING)
    trainer_id = 99
    expected_value = f"Trainer with ID {trainer_id} was not found."

    # Act
    with pytest.raises(TrainerNotFoundError):
        populated_manager.find_trainer(trainer_id)

    # Assert
    assert expected_value in caplog.text


def test_assign_client_to_trainer_raises_client_already_assigned_error(
    manager, make_client, make_trainer
):
    """Verify that assign_client_to_trainer() raises ClientAlreadyAssignedError if the client is already assigned."""

    # Arrange
    manager.add_client(make_client(1, "John"))
    manager.add_trainer(make_trainer(1, "Coach JB"))
    manager.add_trainer(make_trainer(2, "Coach Marcia"))

    # Act
    manager.assign_client_to_trainer(1, 1)

    # Assert
    with pytest.raises(
        ClientAlreadyAssignedError,
        match="Client already assigned to a trainer.",
    ):
        manager.assign_client_to_trainer(1, 2)


def test_assign_session_to_client_raises_exception_for_already_assigned_session(
    manager, make_session, make_client
):
    """Verify that assign_session_to_client() raises SessionAlreadyAssignedError for already assigned session."""

    # Arrange
    manager.add_session(make_session(1, "Legs"))
    manager.add_client(make_client(1, "John"))

    # Act
    manager.assign_session_to_client(1, 1)

    # Assert
    with pytest.raises(
        SessionAlreadyAssignedError,
        match="Session already assigned to client.",
    ):
        manager.assign_session_to_client(1, 1)
