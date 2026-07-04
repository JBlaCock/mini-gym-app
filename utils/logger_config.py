"""This module defines the logger for the mini gym app."""

import logging


def setup_logger() -> logging.Logger:
    """Configure the logger."""

    logging.basicConfig(
        level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
    )

    return logging.getLogger("mini_gym_app")
