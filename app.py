"""Application entry point for the mini gym app."""

from models.session import Session
from models.client import Client
from models.trainer import Trainer

from services.gym_manager import GymManager
from services.storage import save_gym, load_gym

from utils.logger_config import setup_logger


def main() -> None:
    """Run the mini gym application."""

    logger = setup_logger()

    logger.info("Starting Mini Gym App.")

    file_path: str = "data/gym.json"

    session = Session(1, "Legs")
    client = Client(1, "John")
    client.add_session(session)

    manager = GymManager()
    manager.add_client(client)
    manager.add_session(session)

    save_gym(manager, file_path)
    logger.info("Gym data saved.")

    loaded_manager = load_gym(file_path)
    logger.info("Gym data loaded.")

    print(f"Client count: {len(loaded_manager.clients)}")
    print(f"Session count: {len(loaded_manager.sessions)}")

    trainer = Trainer(1, "Coach Mike")
    trainer_dict = trainer.to_dict()
    trainer_obj = Trainer.from_dict(trainer_dict)
    print(trainer_obj.summary())

    empty_manager = load_gym("does_not_exist.json")

    print(f"Empty manager client count: {len(empty_manager.clients)}")
    print(f"Empty manager session count: {len(empty_manager.sessions)}")


if __name__ == "__main__":
    main()
