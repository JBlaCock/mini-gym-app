"""Custom exceptions for the gym manager."""


class ClientNotFoundError(Exception):
    """Raised when a client cannot be found."""


class SessionNotFoundError(Exception):
    """Raised when a session cannot be found."""


class TrainerNotFoundError(Exception):
    """Raised when a trainer cannot be found."""


class ClientAlreadyAssignedError(Exception):
    """Raised when a client is already assigned to a trainer."""


class SessionAlreadyAssignedError(Exception):
    """Raised when a session is already assigned to a client."""


class ClientAlreadyExistsError(Exception):
    """Raised when a client already exists."""


class TrainerAlreadyExistsError(Exception):
    """Raised when a trainer already exists."""


class SessionAlreadyExistsError(Exception):
    """Raised when a session already exists."""
